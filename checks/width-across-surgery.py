"""An exact area comparison across a cut in the adjusted time variable."""

import argparse
from fractions import Fraction


def after_elapsed_x(width, elapsed_x):
    return width - 4 * elapsed_x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true")
    options = parser.parse_args()
    start, cut = Fraction(1), Fraction(2)
    before = after_elapsed_x(Fraction(6), cut - start)
    after = before - Fraction(1, 2)
    zero = cut + after / 4
    time = zero**4 - 1
    if (before, after, zero, time) != (2, Fraction(3, 2), Fraction(19, 8), Fraction(126225, 4096)):
        raise SystemExit("Unexpected result for the worked area model.")
    if options.negative_control:
        false_after = before + Fraction(1, 2)
        residual = after_elapsed_x(false_after, zero - cut)
        if residual != 1:
            raise RuntimeError("The planted jump did not create the expected residual.")
        raise SystemExit(f"Failed control: the upward jump leaves adjusted width {residual} at t={time}.")
    print(f"At t={cut**4 - 1}, adjusted width goes from {before} to {after}.")
    print(f"The adjusted bound reaches zero at x={zero}, t={time}.")


if __name__ == "__main__":
    main()
