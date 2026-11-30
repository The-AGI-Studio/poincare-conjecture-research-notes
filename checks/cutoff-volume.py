"""Compare exact volumes divided by pi for two scales of a product neck."""

import argparse
from fractions import Fraction


def neck_volume_over_pi(scale):
    # The sphere has radius sqrt(2) times scale and the segment has length 3 times scale.
    area_over_pi = 8 * scale**2
    length = 3 * scale
    return area_over_pi * length


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true")
    options = parser.parse_args()
    large, small = Fraction(1, 2), Fraction(1, 4)
    initial, reduced = neck_volume_over_pi(large), neck_volume_over_pi(small)
    if (initial, reduced, reduced / initial) != (3, Fraction(3, 8), Fraction(1, 8)):
        raise SystemExit("Unexpected result for the worked neck segment.")
    if options.negative_control:
        linear = initial * small / large
        if reduced != linear:
            raise SystemExit(f"Failed control: volume divided by pi is {reduced}, not {linear}.")
        raise RuntimeError("The false linear prediction escaped the control.")
    print(f"Volume divided by pi: {initial} at h={large}, {reduced} at h={small}.")
    print(f"Smaller-to-larger volume ratio: {reduced / initial}.")


if __name__ == "__main__":
    main()
