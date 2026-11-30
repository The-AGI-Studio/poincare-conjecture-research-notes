"""Check the rational margins in the two loop-family transfer alternatives."""

import argparse
from fractions import Fraction as F


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="give one area error half the tolerance")
    args = parser.parse_args()

    tolerance = F(1, 2)
    area_ceiling = tolerance / 2 + tolerance / 4 + tolerance / (2 if args.control else 4)
    length_floor = F(3, 4) * F(3, 4) * tolerance
    sample_ceiling = tolerance / 2
    print(f"Area error ceiling: {area_ceiling}; required ceiling: {tolerance}.", flush=True)
    print(f"Length alternative: lower bound {length_floor}; sample ceiling {sample_ceiling}.")
    if area_ceiling > tolerance:
        raise SystemExit("Rejected: the area transfer uses more than the allowed tolerance.")
    if length_floor <= sample_ceiling:
        raise SystemExit("The length comparison does not contradict the sample ceiling.")


if __name__ == "__main__":
    main()
