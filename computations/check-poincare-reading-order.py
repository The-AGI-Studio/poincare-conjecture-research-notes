"""Check the ordered reading table and the exact rescaling example."""

import argparse
from fractions import Fraction
from pathlib import Path
import re


NOTE = Path(__file__).resolve().parents[1] / "notes" / "poincare-proof-in-reading-order.md"
LINK = re.compile(r"\]\(([^)\s]+)\)")
STEPS = (
    "State and smooth the manifold",
    "Start the flow",
    "Keep volume at the curvature scale",
    "Recognize a high-curvature neighborhood",
    "Select a neck, cut and cap",
    "Continue between cuts",
    "Follow a family of loops",
    "Carry width through surgery and reach extinction",
    "Reconstruct from the empty slice",
    "Use simple connectivity",
)


def check_route():
    text = NOTE.read_text(encoding="utf-8")
    rows = [line.strip("| ").split(" | ") for line in text.splitlines()
            if re.match(r"\| \d+\. ", line)]
    if len(rows) != len(STEPS):
        raise ValueError("Expected ten steps.")
    for number, (row, step) in enumerate(zip(rows, STEPS, strict=True), 1):
        if len(row) != 4 or row[0] != f"{number}. {step}":
            raise ValueError(f"Step {number} must be {step}.")
        if not LINK.search(row[1]) or "(https://" not in row[2] or not row[3]:
            raise ValueError(f"Step {number} needs a local explanation, a source, and an illustration.")

    links = {link for link in LINK.findall(text) if "://" not in link}
    for link in links:
        destination, _, fragment = link.partition("#")
        target = (NOTE.parent / destination) if destination else NOTE
        if not target.is_file():
            raise ValueError(f"Missing local reading: {link}")
        if fragment:
            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
            slugs = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings}
            if fragment not in slugs:
                raise ValueError(f"Missing heading: {link}")
    return len(rows), len(links)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="multiply radius by 16 instead of 4")
    args = parser.parse_args()
    try:
        steps, links = check_route()
    except ValueError as error:
        raise SystemExit(str(error)) from error
    print(f"{steps} ordered steps and {links} distinct local references checked.")

    radius, volume = Fraction(1, 8), Fraction(3, 4096)
    scaled_radius = radius * (16 if args.control else 4)
    scaled_volume = volume * 64
    before, after = volume / radius**3, scaled_volume / scaled_radius**3
    print(f"Volume-to-radius-cubed ratio: {before} before and {after} after.", flush=True)
    if before != after:
        raise SystemExit("Rejected: the radius rule changed the scale-invariant ratio.")


if __name__ == "__main__":
    main()
