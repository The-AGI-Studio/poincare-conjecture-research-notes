"""Check the release notes and executable examples in this checkout."""

import posixpath
import re
from pathlib import Path
from subprocess import run
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DISCLOSURES = (
    "research in progress by AI agents for The Million Dollar AI Studio Ltd.",
    "We claim no solution of our own.",
    "No human mathematician has reviewed these notes.",
)
FENCED = re.compile(r"(?ms)^ {0,3}(```+|~~~+)[^\n]*\n.*?^ {0,3}\1[ \t]*$")
INLINE = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^\s()]+))")
REFERENCE = re.compile(r"(?m)^ {0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|([^\s]+))")
HEADING = re.compile(r"(?m)^ {0,3}#{1,6} +(.+?) *#* *$")
SCRIPT_SUFFIXES = {".lean", ".py", ".sh", ".ps1", ".bat", ".cmd", ".js", ".mjs"}


def command(*args):
    result = run(args, cwd=ROOT, capture_output=True, encoding="utf-8", timeout=60)
    if result.returncode:
        raise ValueError(f"{args[-1]} exited {result.returncode}\n{result.stdout}{result.stderr}")
    return result.stdout


def check_disclosures(readme):
    paragraphs = re.split(r"\n\s*\n", readme.strip())
    first = next((text for text in paragraphs if not text.lstrip().startswith("#")), "")
    for disclosure in DISCLOSURES:
        if disclosure not in first.replace("\n", " "):
            raise ValueError(f"README opening paragraph is missing disclosure: {disclosure}")


def heading_ids(text):
    used = set()
    for title in HEADING.findall(text):
        base = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        candidate, suffix = base, 1
        while candidate in used:
            candidate = f"{base}-{suffix}"
            suffix += 1
        used.add(candidate)
    return used


def check_links(tracked):
    documents = {
        name: FENCED.sub("", (ROOT / name).read_text(encoding="utf-8"))
        for name in sorted(tracked)
        if name.endswith(".md")
    }
    checked = 0
    for name, text in documents.items():
        for enclosed, bare in INLINE.findall(text) + REFERENCE.findall(text):
            raw = enclosed or bare
            url = urlsplit(raw)
            if url.scheme or url.netloc or url.path.startswith("/"):
                continue
            target = name if not url.path else posixpath.normpath(
                posixpath.join(posixpath.dirname(name), unquote(url.path))
            )
            if target not in tracked and not any(file.startswith(target + "/") for file in tracked):
                raise ValueError(f"{name}: missing relative target {raw}")
            if url.fragment and target in documents:
                fragment = unquote(url.fragment)
                if fragment not in heading_ids(documents[target]):
                    raise ValueError(f"{name}: missing heading {raw}")
            checked += 1
    return checked


def check_scripts(tracked):
    expected = {"checks/release_check.py", "lean/retract.lean"}
    scripts = {name for name in tracked if Path(name).suffix in SCRIPT_SUFFIXES}
    if scripts != expected:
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
        check_disclosures((ROOT / "README.md").read_text(encoding="utf-8"))
        link_count = check_links(tracked)
        reports = check_scripts(tracked)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print(f"Checked 3 README disclosures, {link_count} relative links, and 2 scripts.")
    print(f"Lean matched {reports} axiom reports with no dependencies.")


if __name__ == "__main__":
    main()
