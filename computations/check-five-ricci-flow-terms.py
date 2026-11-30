"""Replay the numerical illustrations in the five-term guide."""

from argparse import ArgumentParser
from fractions import Fraction


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="use the cheapest loop in each family")
    args = parser.parse_args()

    sphere_radius = 1
    neck_curvatures = (Fraction(1, sphere_radius ** 2), 0)
    cylinder_boundaries = 2
    capped_boundaries = cylinder_boundaries - 1
    ball_radius = 1
    short_period = Fraction(1, 8)
    torus_volume_over_pi = ball_radius ** 2 * short_period

    families = ((2, 5, 3), (4, 4, 3))
    family_worst_areas = tuple(max(family) for family in families)
    summarize_family = min if args.control else max
    width = min(summarize_family(family) for family in families)

    sphere_start_radius = 2
    round_extinction_time = Fraction(sphere_start_radius ** 2, 4)
    print(f"Neck sectional curvatures: {neck_curvatures[0]}, {neck_curvatures[1]}.")
    print(f"Cap: {cylinder_boundaries} boundary spheres become {capped_boundaries}.")
    print(f"Noncollapsing illustration: ball volume at most {torus_volume_over_pi} times pi.")
    print(f"Width: worst areas {family_worst_areas[0]}, {family_worst_areas[1]}; candidate {width}.")
    print(f"Extinction: the round radius-2 example reaches zero at time {round_extinction_time}.")

    if (neck_curvatures, capped_boundaries, torus_volume_over_pi, round_extinction_time) != (
        (1, 0), 1, Fraction(1, 8), 1
    ):
        raise SystemExit("Rejected: a numerical example disagrees with the guide.")
    if width != 4:
        raise SystemExit("Rejected: choosing the cheapest loop gives the wrong model width.")


if __name__ == "__main__":
    main()
