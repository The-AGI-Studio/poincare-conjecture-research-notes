"""Check the release notes and executable examples in this checkout."""

import posixpath
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from subprocess import run
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DISCLOSURES = (
    "research in progress by AI agents for The Million Dollar AI Studio Ltd.",
    "We claim no solution of our own.",
    "No human mathematician has reviewed these notes.",
)
FENCED = re.compile(
    r"(?ms)^ {0,3}(?P<fence>(?P<mark>\x60|~)(?P=mark){2,})[^\n]*\n"
    r".*?(?:^ {0,3}(?P=fence)(?P=mark)*[ \t]*(?=\n|\Z)|\Z)"
)
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
CODE_SPAN = re.compile(r"(?s)(?<!\x60)(\x60+)(?!\x60).*?(?<!\x60)\1(?!\x60)")
STRIKE = re.compile(r"(?s)(?<!~)(~~?)(?!~).*?(?<!~)\1(?!~)")
INLINE = re.compile(
    r"(?P<image>!?)\[(?P<label>[^\]\n]*)\]\(\s*"
    r"(?P<target><[^>\n]+>|(?:\\.|[^\s()<>\\]|\((?:\\.|[^()\n\\])*\))+)"
    r"""(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^)\n]*\)))?\s*\)"""
)
REFERENCE = re.compile(r"(?m)^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(?:<([^>\n]+)>|([^\s]+))")
REFERENCE_LINE = re.compile(r"(?m)^ {0,3}\[(?!\^)[^\]\n]+\]:.*$")
REFERENCE_IMAGE = re.compile(r"!\[[^\]\n]*\](?:\[[^\]\n]*\])?")
HEADING = re.compile(r"(?m)^ {0,3}#{1,6} +(.+?) *#* *$")
NON_PARAGRAPH = re.compile(r"(?m)^(?: {4}|\t| {0,3}(?:[>|]|(?:[-*+]|\d+[.)])[ \t]))")
HIDDEN_ELEMENTS = {"blockquote", "code", "details", "pre", "script", "style", "svg", "template", "textarea"}
BLOCK_ELEMENTS = {"article", "div", "li", "main", "ol", "p", "section", "table", "td", "th", "ul"}
VOID_ELEMENTS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
HTML_HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
SCRIPT_SUFFIXES = {".lean", ".py", ".sh", ".ps1", ".bat", ".cmd", ".js", ".mjs"}


def command(*args):
    result = run(args, cwd=ROOT, capture_output=True, encoding="utf-8", timeout=60)
    if result.returncode:
        raise ValueError(f"{args[-1]} exited {result.returncode}\n{result.stdout}{result.stderr}")
    return result.stdout


def markdown_content(source):
    """Discard comments and Markdown examples before checking prose or links."""
    return CODE_SPAN.sub(" ", COMMENT.sub("", FENCED.sub("\n\n", source)))


def hidden_element(tag, attrs):
    if tag in HIDDEN_ELEMENTS or "hidden" in attrs or (attrs.get("aria-hidden") or "").strip().lower() == "true":
        return True
    for declaration in (attrs.get("style") or "").lower().split(";"):
        property_name, _, value = declaration.partition(":")
        value = value.partition("!")[0].strip()
        if (property_name.strip(), value) in {
            ("display", "none"), ("visibility", "hidden"), ("visibility", "collapse"),
            ("content-visibility", "hidden"), ("color", "transparent"), ("opacity", "0"),
        }:
            return True
    return False


class Markup(HTMLParser):
    """Collect HTML link destinations and text eligible for paragraph disclosures."""

    def __init__(self, source):
        super().__init__()
        self.text = []
        self.links = []
        self.hidden = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for name, value in attrs if name == "href" and value is not None)
        if self.hidden or hidden_element(tag, dict(attrs)):
            if tag not in VOID_ELEMENTS:
                self.hidden.append(tag)
            return
        if tag in HTML_HEADINGS:
            self.text.append("\n\n# ")
        elif tag in BLOCK_ELEMENTS:
            self.text.append("\n\n")
        elif tag == "br":
            self.text.append(" ")

    def handle_endtag(self, tag):
        if self.hidden:
            while tag in self.hidden:
                if self.hidden.pop() == tag:
                    break
        elif tag in HTML_HEADINGS or tag in BLOCK_ELEMENTS:
            self.text.append("\n\n")

    def handle_data(self, data):
        if not self.hidden:
            self.text.append(data)


def check_disclosures(readme):
    content = markdown_content(readme)
    content = REFERENCE_LINE.sub("", content)
    content = INLINE.sub(lambda match: " " if match["image"] else match["label"], content)
    content = STRIKE.sub(" ", REFERENCE_IMAGE.sub(" ", content))
    text = "".join(Markup(content).text)
    paragraphs = re.split(r"\n[ \t]*\n", text.strip("\n"))
    first = next((part for part in paragraphs if part.strip() and not part.lstrip().startswith("#")), "")
    visible = " ".join(first.split()) if not NON_PARAGRAPH.search(first) else ""
    for disclosure in DISCLOSURES:
        if disclosure not in visible:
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
        name: markdown_content((ROOT / name).read_text(encoding="utf-8"))
        for name in sorted(tracked)
        if name.endswith(".md")
    }
    checked = 0
    for name, text in documents.items():
        destinations = [
            unescape(match["target"].removeprefix("<").removesuffix(">")) for match in INLINE.finditer(text)
        ]
        destinations.extend(unescape(enclosed or bare) for enclosed, bare in REFERENCE.findall(text))
        destinations.extend(Markup(text).links)
        for raw in destinations:
            url = urlsplit(raw.strip())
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
    expected = {"checks/release_check.py", "checks/test_release_check.py", "lean/retract.lean"}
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
    print(f"Checked 3 README disclosures, {link_count} relative links, and 3 scripts.")
    print(f"Lean matched {reports} axiom reports with no dependencies.")


if __name__ == "__main__":
    main()
