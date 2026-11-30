"""Check the exact scale and curvature of a round three-sphere under Ricci flow."""

import argparse
from fractions import Fraction


def extinction_time(radius):
    if radius <= 0:
        raise ValueError("Initial radius must be positive.")
    return radius**2 / 4


def regular_slice(radius, time):
    end = extinction_time(radius)
    if not 0 <= time < end:
        raise ValueError("Time is outside the regular flow interval.")
    scale = 4 * (end - time)
    return scale, 1 / scale, 6 / scale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true", help="try the false scale equation s' = -4/s")
    args = parser.parse_args()

    if args.negative_control:
        scale, _, _ = regular_slice(Fraction(1), Fraction(1, 8))
        observed = -4 / scale
        if observed == -4:
            raise SystemExit("Negative control did not change the proposed slope.")
        raise SystemExit(f"At scale {scale}, the proposed slope is {observed}; the round metric requires -4.")

    radii = (Fraction(1), Fraction(3, 2), Fraction(2))
    for radius in radii:
        end = extinction_time(radius)
        print(f"r0={radius}: extinction time {end}")
        previous = None
        for time in (Fraction(0), end / 2, 3 * end / 4):
            scale, sectional, scalar = regular_slice(radius, time)
            print(f"  t={time}, scale={scale}, K={sectional}, R={scalar}")
            if scale * sectional != 1 or scale * scalar != 6:
                raise SystemExit("Curvature does not match the metric scale.")
            if previous and (scale - previous[1]) / (time - previous[0]) != -4:
                raise SystemExit("Scale does not evolve with the required slope.")
            previous = (time, scale)
        try:
            regular_slice(radius, end)
        except ValueError:
            pass
        else:
            raise SystemExit("An extinction slice was incorrectly treated as regular.")
    print("Checked 3 initial radii, 9 regular slices and 3 extinction boundaries.")


if __name__ == "__main__":
    main()
