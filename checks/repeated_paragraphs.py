"""Reject repeated Markdown prose within a file during research preflight.

Whitespace and line wrapping are ignored. Headings, tables, fenced examples
and block quotations are excluded. This check does not interpret rendering.
"""

import argparse
from pathlib import Path
import re
import subprocess
import sys


FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})(.*)")
STRUCTURE = re.compile(r" {0,3}(?:#{1,6}\s|>|[|]|-{3,}\s*$)")
LIST_ITEM = re.compile(r" {0,3}(?:\d+[.)]|[-+*])\s+")


def paragraphs(markdown):
    lines = []
    start = 0
    fence = None
    for number, line in enumerate(markdown.splitlines() + [""], 1):
        marker = FENCE.fullmatch(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        list_item = LIST_ITEM.match(line)
        boundary = marker or not line.strip() or STRUCTURE.match(line) or list_item
        if boundary and lines:
            yield start, " ".join(" ".join(lines).split())
            lines.clear()
        if marker:
            fence = marker[1]
        elif list_item or not boundary:
            if not lines:
                start = number
            lines.append(line[list_item.end():] if list_item else line)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="*", type=Path, help="Markdown files. Defaults to tracked Markdown in this repository.")
    paths = parser.parse_args().paths
    if not paths:
        tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"])
        paths = [Path(name.decode("utf-8")) for name in tracked.split(b"\0") if name]
    if not paths:
        print("No Markdown files selected.", file=sys.stderr)
        return 2

    duplicates = 0
    for path in paths:
        first = {}
        for line, paragraph in paragraphs(path.read_text(encoding="utf-8")):
            if paragraph in first:
                print(f"{path}:{line}: repeated paragraph (first at line {first[paragraph]})", file=sys.stderr)
                duplicates += 1
            else:
                first[paragraph] = line
    if duplicates:
        print(f"FAIL: {duplicates} repeated paragraphs in {len(paths)} Markdown files.", file=sys.stderr)
        return 1
    print(f"PASS: no repeated paragraphs in {len(paths)} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
