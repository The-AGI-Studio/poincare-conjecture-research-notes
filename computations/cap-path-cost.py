"""Calculate two weighted crossings of the same straight segment."""

import argparse
from fractions import Fraction


def crossing_cost(distance, start_weight, end_weight):
    duration = start_weight**2 - end_weight**2
    speed = distance / duration
    return Fraction(2, 3) * speed**2 * (start_weight**3 - end_weight**3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="reuse the old lower bound at terminal time")
    args = parser.parse_args()

    distance = Fraction(3)
    lower_bound = distance**2 * Fraction(3, 4)
    if args.control:
        cost = crossing_cost(distance, Fraction(1), Fraction(0))
        if cost != 6:
            raise SystemExit(f"Unexpected control cost: {cost}")
        if cost < lower_bound:
            raise SystemExit(f"Rejected transferred floor: {cost} < {lower_bound}")
        raise SystemExit(0)

    cost = crossing_cost(distance, Fraction(5, 4), Fraction(3, 4))
    if cost != Fraction(147, 16) or cost < lower_bound:
        raise SystemExit(f"Unexpected separated-interval cost or lower bound: {cost}, {lower_bound}")
    print(f"Separated crossing: exact cost {cost}, lower bound {lower_bound}")


if __name__ == "__main__":
    main()
