"""Check the exact costs and lower bounds for two flat-line crossings."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="claim equal costs for both durations")
    args = parser.parse_args()

    distance = Fraction(3)
    results = []
    for root in (Fraction(1), Fraction(1, 2)):
        duration = root**2
        lower_bound = distance**2 / (2 * root)
        cost = Fraction(2, 3) * distance**2 / root
        results.append((duration, lower_bound, cost))

    expected = [(1, Fraction(9, 2), 6), (Fraction(1, 4), 9, 12)]
    if results != expected:
        raise SystemExit(f"Unexpected crossings: {results}")
    for duration, lower_bound, cost in results:
        print(f"Time {duration}: lower bound {lower_bound}, constant-speed cost {cost}")

    if args.control and results[0][2] != results[1][2]:
        raise SystemExit(f"Equal cost rejected: {results[0][2]} != {results[1][2]}")


if __name__ == "__main__":
    main()
