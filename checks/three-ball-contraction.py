"""Check exact samples of radial contraction in the unit three-ball."""

import argparse
from fractions import Fraction


def squared_length_during_contraction(point, time):
    return sum(((1 - time) * coordinate) ** 2 for coordinate in point)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim-stays-on-sphere", action="store_true")
    args = parser.parse_args()

    points = [(1, 0, 0), (Fraction(3, 5), Fraction(4, 5), 0), (0, 0, -1)]
    times = (Fraction(0), Fraction(1, 2), Fraction(1))
    expected = (Fraction(1), Fraction(1, 4), Fraction(0))
    for point in points:
        values = tuple(squared_length_during_contraction(point, time) for time in times)
        if values != expected:
            raise SystemExit(f"Unexpected squared lengths for {point}: {values}")
        if args.claim_stays_on_sphere and values[1] != 1:
            raise SystemExit(f"The halfway squared length is {values[1]}; on the sphere it must be 1.")

    print("Squared lengths at start, halfway and end: 1, 1/4, 0.")
    print(f"Checked {len(points) * len(times)} exact point-time samples.")


if __name__ == "__main__":
    main()
