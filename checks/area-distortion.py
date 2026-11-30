from argparse import ArgumentParser
from fractions import Fraction
from math import prod


def stretch_square(maps):
    sides = (Fraction(1), Fraction(1))
    distance_bound = Fraction(1)
    allowances = []
    for scales in maps:
        factor = max(scales)
        before = prod(sides)
        sides = tuple(side * scale for side, scale in zip(sides, scales, strict=True))
        allowance = (factor**2 - 1) * before
        if prod(sides) > before + allowance:
            raise ArithmeticError("A step exceeded its squared area bound.")
        allowances.append(allowance)
        distance_bound *= factor
    return distance_bound, prod(sides), allowances


def main():
    parser = ArgumentParser(description="Run a two-step model of distance and area distortion.")
    parser.add_argument("--negative-control", action="store_true", help="Use the unsquared distance factor as an area bound.")
    args = parser.parse_args()

    first, second = Fraction(5, 4), Fraction(6, 5)
    distance, uniform_area, allowances = stretch_square(((first, first), (second, second)))
    if args.negative_control:
        if uniform_area <= distance:
            raise ArithmeticError("The false linear area bound unexpectedly held.")
        print(f"Failed control: area {uniform_area} exceeds the linear bound {distance}.")
        return 1

    axis_distance, axis_area, _ = stretch_square(((first, Fraction(1)), (Fraction(1), second)))
    bound = distance**2
    if (
        (distance, uniform_area, bound) != (Fraction(3, 2), Fraction(9, 4), Fraction(9, 4))
        or allowances != [Fraction(9, 16), Fraction(11, 16)]
        or (axis_distance, axis_area) != (distance, Fraction(3, 2))
        or not axis_area < bound
    ):
        raise ArithmeticError("The two exact worked examples disagree with their expected values.")

    print(f"Two distance factors: {first} and {second}. Product: {distance}.")
    print(f"Uniform scaling gives area {uniform_area}, exactly the squared bound {bound}.")
    print(f"The uniform steps allow area increases of {allowances[0]} and {allowances[1]}.")
    print(f"Stretching different axes gives area {axis_area}, below the same bound {bound}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
