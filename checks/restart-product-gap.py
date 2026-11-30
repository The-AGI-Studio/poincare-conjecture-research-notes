from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description="Compare cumulative and largest-factor restart bounds.")
    parser.add_argument("--negative-control", action="store_true", help="Try using only the largest factor.")
    args = parser.parse_args()

    steps = (
        (Fraction(11, 10), Fraction(0)), (Fraction(1), Fraction(1, 4)),
        (Fraction(11, 10), Fraction(0)), (Fraction(1), Fraction(1, 3)),
        (Fraction(11, 10), Fraction(0)), (Fraction(1), Fraction(1, 2)),
    )
    unit_steps = tuple((Fraction(1), decrease) for _, decrease in steps)
    directory = Path(__file__).resolve().parent
    width_history = run_path(str(directory / "ordered-restarts.py"))["width_history"]
    normalized_trace = run_path(str(directory / "normalized-restarts.py"))["normalized_trace"]

    product, adjusted = normalized_trace(width_history(Fraction(4), steps), steps)[-1]
    baseline = width_history(Fraction(4), unit_steps)[-1]
    total_decrease = sum(decrease for _, decrease in steps)
    gap = adjusted - baseline
    cumulative_bound = total_decrease * (1 - 1 / product)
    largest_factor = max(multiplier for multiplier, _ in steps)
    largest_bound = total_decrease * (1 - 1 / largest_factor)

    if args.negative_control:
        if gap <= largest_bound:
            raise ArithmeticError("The planted largest-factor bound unexpectedly held.")
        print(f"Failed control: gap {gap} exceeds the largest-factor bound {largest_bound}.")
        return 1

    if (
        (product, adjusted, baseline) != (Fraction(1331, 1000), Fraction(24929, 7986), Fraction(35, 12))
        or gap != Fraction(1091, 5324)
        or cumulative_bound != Fraction(4303, 15972)
        or not 0 <= gap <= cumulative_bound
    ):
        raise ArithmeticError("The endpoint comparison disagrees with the exact worked example.")
    print(f"Product {product}. Adjusted endpoint {adjusted}. Unit-factor endpoint {baseline}.")
    print(f"Gap {gap}. Cumulative upper bound {cumulative_bound}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
