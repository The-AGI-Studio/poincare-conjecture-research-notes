from argparse import ArgumentParser
from fractions import Fraction


def scalar(sectionals):
    return 2 * sum(sectionals)


def rescale(sectionals, scale):
    return tuple(curvature / scale for curvature in sectionals)


def main():
    parser = ArgumentParser(description="Compare the rescaled cylinder with a round equatorial band.")
    parser.add_argument("--negative-control", action="store_true", help="Try accepting the round band.")
    args = parser.parse_args()

    time = Fraction(1, 4)
    cylinder = (1 / (1 - 2 * time), Fraction(0), Fraction(0))
    round_band = (1 / Fraction(3, 2),) * 3
    scale = scalar(cylinder)
    if scale != 4 or scalar(round_band) != scale:
        raise ArithmeticError("The scalar-curvature comparison is incorrect.")

    reference = (Fraction(1, 2), Fraction(0), Fraction(0))
    scaled_band = rescale(round_band, scale)
    if scalar(scaled_band) != 1 or scaled_band != (Fraction(1, 6),) * 3:
        raise ArithmeticError("The round band did not match its exact expected values.")
    if args.negative_control:
        if scaled_band == reference:
            raise ArithmeticError("The planted round band matched the cylinder.")
        print("Failed control: scalar curvature 1, but mixed sectional curvature is 1/6 instead of 0.")
        return 1

    normalized = rescale(cylinder, scale)
    sample_times = (-1, Fraction(-1, 2), 0)
    values = tuple(2 / (scale * (1 - 2 * (time + Fraction(tau) / scale))) for tau in sample_times)
    if normalized != reference or values != (Fraction(1, 2), Fraction(2, 3), Fraction(1)):
        raise ArithmeticError("The cylinder did not match the normalized neck.")
    print("Original scalar curvature 4 for both. Normalized cylindrical sectionals: 1/2, 0, 0.")
    print("Normalized cylinder at times -1, -1/2, 0: scalar curvature 1/2, 2/3, 1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
