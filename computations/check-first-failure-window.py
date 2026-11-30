"""Compare space and time in a rational model of the rescaled window."""

import argparse
from fractions import Fraction as F


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="ignore the backward age")
    args = parser.parse_args()

    events = (
        ("near and recent", F(1, 4), F(1, 32), True),
        ("near and old", F(1, 4), F(1, 8), False),
        ("far and recent", F(1, 2), F(1, 32), False),
    )
    for name, distance, age, expected in events:
        distance, age = 4 * distance, 16 * age
        visible = distance <= F(3, 2) and (args.control or age <= 1)
        print(f"{name}: distance {distance}, age {age}, in window {visible}", flush=True)
        if visible != expected:
            raise SystemExit(f"Rejected: the rule misclassified the {name} event.")


if __name__ == "__main__":
    main()
