"""Check the seven-day route and its local reading targets."""

import argparse
from pathlib import Path
import re


PLAN = Path(__file__).resolve().parents[1] / "notes" / "poincare-proof-in-one-week.md"
TOPICS = (
    "State the theorem",
    "Evolve a metric",
    "Recognize a neck",
    "Cut, cap and continue",
    "Force extinction",
    "Undo the surgeries",
    "Put the argument together",
)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def check(text):
    rows = [line.split(" | ") for line in text.splitlines() if re.match(r"\| [1-7]\. ", line)]
    if len(rows) != len(TOPICS):
        raise ValueError("Expected seven daily readings.")
    for day, (row, topic) in enumerate(zip(rows, TOPICS, strict=True), 1):
        if len(row) != 3 or row[0] != f"| {day}. {topic}":
            raise ValueError(f"Day {day} must be {topic}.")
        if not LINK.search(row[1]) or not row[2].removesuffix("|").strip():
            raise ValueError(f"Day {day} needs a reading and an exercise.")

    links = {destination for destination in LINK.findall(text) if "://" not in destination}
    for destination in links:
        relative, _, fragment = destination.partition("#")
        target = PLAN.parent / relative
        if not target.is_file():
            raise ValueError(f"Missing reading: {relative}")
        if fragment:
            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
            slugs = {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}
            if fragment not in slugs:
                raise ValueError(f"Missing heading: {destination}")
    return len(links)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="swap the extinction and reconstruction topics")
    args = parser.parse_args()
    text = PLAN.read_text(encoding="utf-8")
    if args.control:
        text = text.replace("| 5. Force extinction |", "| 5. Undo the surgeries |", 1)
        text = text.replace("| 6. Undo the surgeries |", "| 6. Force extinction |", 1)
    try:
        links = check(text)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    print(f"Seven ordered days, seven exercises, and {links} distinct local links checked.")


if __name__ == "__main__":
    main()
