from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import re


def main():
    parser = ArgumentParser(description="Check the structure and chapter paths of the explanation map.")
    parser.add_argument("--negative-control", action="store_true", help="Plant a missing chapter in row one.")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    text = (root / "explanation-map.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (\d+)\. [^|]+\| \*\*(Explains|Cites|Models)\.\*\*[^|]+\|([^|]+)\|([^|]+)\|$", text, re.MULTILINE)
    if [int(number) for number, _, _, _ in rows] != list(range(1, 11)):
        parser.exit(1, "Expected ten consecutively numbered explanation-map rows.\n")

    labels = Counter()
    for number, label, chapters, sources in rows:
        paths = re.findall(r"\]\(([^/#:)]+\.md)(?:#[^)]*)?\)", chapters)
        if args.negative_control and number == "1":
            paths = ["missing-chapter-for-control.md"]
        missing = next((path for path in paths if not (root / path).is_file()), None)
        if missing is not None:
            parser.exit(1, f"Row {number} links to missing chapter {missing}.\n")
        if not paths or not re.search(r"\]\(https://[^)]+\)", sources):
            parser.exit(1, f"Row {number} needs a chapter path and a source link.\n")
        labels[label] += 1

    print(f"10 rows: {labels['Explains']} explains, {labels['Cites']} cites, {labels['Models']} models.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
