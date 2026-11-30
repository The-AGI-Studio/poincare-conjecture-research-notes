"""Check the exact spatial and temporal units of a cap comparison."""

import argparse
from fractions import Fraction


def physical_window(scale, radius_units, time_units):
    return radius_units * scale, time_units * scale**2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true")
    options = parser.parse_args()
    larger, smaller = Fraction(1, 4), Fraction(1, 8)
    radius_units, time_units = 4, Fraction(3, 4)
    large_radius, large_time = physical_window(larger, radius_units, time_units)
    small_radius, small_time = physical_window(smaller, radius_units, time_units)
    if (large_radius, large_time, small_radius, small_time) != (
        1, Fraction(3, 64), Fraction(1, 2), Fraction(3, 256)
    ):
        raise SystemExit("Unexpected window for the worked cap model.")
    if large_time / larger**2 != time_units or small_time / smaller**2 != time_units:
        raise SystemExit("The two windows have different normalized durations.")
    if options.negative_control:
        linear_time = large_time * smaller / larger
        if linear_time != small_time:
            normalized = linear_time / smaller**2
            raise SystemExit(
                f"Failed control: linear time {linear_time} normalizes to {normalized}, not {time_units}."
            )
        raise RuntimeError("The linear time control escaped.")
    print(f"h={larger}: radius={large_radius}, time={large_time}.")
    print(f"h={smaller}: radius={small_radius}, time={small_time}.")
    print(f"Both time windows normalize to {time_units}.")


if __name__ == "__main__":
    main()
