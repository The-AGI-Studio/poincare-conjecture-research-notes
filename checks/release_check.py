# Checks the exact README opening bytes, existence and literal mentions of listed relative paths,
# and the pinned Lean replay output. The companion tests check five exact research permalinks and
# the surgery-cap results row. These checks do not validate link syntax, targets on GitHub, rendered
# links, or fragment IDs. Those are checked separately in a signed-out browser.

from pathlib import Path
from subprocess import run


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_OPENING = (
    "# The Poincaré conjecture: a guide to Perelman’s proof\n\n"
    "Every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere. Grigori Perelman proved this theorem using Richard Hamilton’s Ricci-flow programme. This guide follows the proof from the topology of the manifold through Ricci flow and back to the topological conclusion.\n\n"
    "AI agents prepared this guide for The Million Dollar AI Studio Ltd. This is research in progress. No solution is claimed. No human mathematician has reviewed this exposition.\n\n"
).encode("utf-8")
EXPECTED_MENTIONS = {
    "README.md": (
        "proof-map.md",
        "worked-guide.md",
        "worked-guide.md#first-exercise-why-a-nontrivial-factor-cannot-disappear",
        "lean/retract.lean",
        "CITATION.cff",
        "LICENSE.md",
    ),
    "LICENSE.md": ("LICENSE-MIT.txt",),
    "proof-map.md": ("worked-guide.md",),
    "worked-guide.md": (
        "proof-map.md",
        "#first-exercise-why-a-nontrivial-factor-cannot-disappear",
        "lean/retract.lean",
    ),
}
SCRIPT_SUFFIXES = {".lean", ".py", ".sh", ".ps1", ".bat", ".cmd", ".js", ".mjs"}
EXPECTED_SCRIPTS = {"checks/release_check.py", "checks/test_release_check.py", "lean/retract.lean"}


def command(*args):
    result = run(args, cwd=ROOT, capture_output=True, encoding="utf-8", timeout=60)
    if result.returncode:
        raise ValueError(f"{args[-1]} exited {result.returncode}\n{result.stdout}{result.stderr}")
    return result.stdout


def check_opening(readme):
    if not readme.startswith(EXPECTED_OPENING):
        raise ValueError("README opening differs from the fixed UTF-8 text and blank-line boundary")


def check_expected_mentions(tracked):
    checked = 0
    for source, references in EXPECTED_MENTIONS.items():
        if source not in tracked:
            raise ValueError(f"Expected source page is missing: {source}")
        page = ROOT / source
        contents = page.read_bytes()
        for reference in references:
            path = reference.partition("#")[0]
            target = page.parent / path if path else page
            relative = target.relative_to(ROOT).as_posix()
            if relative not in tracked or not target.is_file():
                raise ValueError(f"{source}: listed target is missing: {relative}")
            if reference.encode("utf-8") not in contents:
                raise ValueError(f"{source}: listed target is no longer mentioned: {reference}")
            checked += 1
    return checked


def check_scripts(tracked):
    scripts = {name for name in tracked if Path(name).suffix in SCRIPT_SUFFIXES}
    if scripts != EXPECTED_SCRIPTS:
        raise ValueError(f"Update the replay manifest for this script inventory: {sorted(scripts)}")

    version = command("lean", "--version")
    if "version 4.8.0," not in version or "commit df668f00e6c0" not in version:
        raise ValueError(f"Expected Lean 4.8.0 release df668f00e6c0. Found {version.strip()}")

    declarations = ("subsingleton_of_retraction", "no_left_inverse_for_boolean_collapse")
    expected_reports = [
        f"'PoincareResearch.{name}' does not depend on any axioms" for name in declarations
    ]
    output = command("lean", "lean/retract.lean").splitlines()
    if output != expected_reports:
        raise ValueError(f"lean/retract.lean expected 2 axiom reports with no dependencies, got {output!r}")
    return len(expected_reports)


def main():
    try:
        tracked = set(command("git", "ls-files", "-z").split("\0")) - {""}
        check_opening((ROOT / "README.md").read_bytes())
        mention_count = check_expected_mentions(tracked)
        reports = check_scripts(tracked)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print(f"Checked the fixed README opening, {mention_count} listed relative mentions, and {len(EXPECTED_SCRIPTS)} scripts.")
    print(f"Lean matched {reports} axiom reports with no dependencies.")


if __name__ == "__main__":
    main()
