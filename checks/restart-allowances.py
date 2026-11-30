from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description="Check the width model with two restart allowances.")
    parser.add_argument("--negative-control", action="store_true", help="Omit both restart allowances.")
    args = parser.parse_args()

    finite = run_path(str(Path(__file__).with_name("finite-restarts.py")))
    start, finish, initial_width = Fraction(1), Fraction(11, 8), Fraction(2)
    restarts = ((Fraction(9, 8), Fraction(1, 4)), (Fraction(5, 4), Fraction(1, 8)))
    steps = list(finite["model_steps"](restarts, start, finish))
    zero = Fraction(0)
    allowances = (zero, Fraction(1, 4), zero, Fraction(1, 8), zero)
    applied = (zero,) * len(steps) if args.negative_control else allowances
    net_steps = [
        (advance, width_change - allowance)
        for (advance, width_change), allowance in zip(steps, applied, strict=True)
    ]

    endpoint = initial_width + sum(change for _, change in steps)
    zero_allowance_bound = initial_width - 4 * (finish - start)
    if args.negative_control:
        if endpoint <= zero_allowance_bound:
            raise ArithmeticError("Omitting the allowances did not produce a false endpoint bound.")
        print(f"False endpoint bound: width {endpoint} exceeds {zero_allowance_bound}.")
        try:
            finite["check_steps"](net_steps)
        except ValueError as error:
            print(f"Failed control: {error}.")
            return 1
        raise ArithmeticError("The zero-allowance check accepted the upward restarts.")

    advance, net_change = finite["check_steps"](net_steps)
    total_allowance = sum(applied)
    bound = initial_width - 4 * advance + total_allowance
    if (
        (start + advance, total_allowance, endpoint, bound)
        != (finish, Fraction(3, 8), Fraction(7, 8), Fraction(7, 8))
        or endpoint != initial_width + net_change + total_allowance
    ):
        raise ArithmeticError("The exact endpoint and allowance calculation disagrees with the worked case.")

    print(f"Checked {len(steps)} steps and {len(restarts)} restarts.")
    print(f"Restart allowances: {applied[1]} and {applied[3]}. Total {total_allowance}.")
    print(f"At x={finish} the width is {endpoint}, equal to the bound with allowances {bound}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
