from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description="Compare the two-restart and finite-list width calculations.")
    parser.add_argument("--negative-control", action="store_true", help="Replace the first drop by a rise.")
    args = parser.parse_args()

    directory = Path(__file__).resolve().parent
    finite = run_path(str(directory / "finite-restarts.py"))
    earlier = run_path(str(directory / "width-restarts.py"))
    start, finish, initial = Fraction(1), Fraction(11, 8), Fraction(2)
    first_jump = Fraction(1) if args.negative_control else Fraction(-1, 4)
    restarts = ((Fraction(9, 8), first_jump), (Fraction(5, 4), Fraction(-1, 4)))
    steps = list(finite["model_steps"](restarts, start, finish))
    bound = initial - 4 * (finish - start)
    if args.negative_control:
        width = initial + sum(change for _, change in steps)
        if width != Fraction(5, 4) or width <= bound:
            raise ArithmeticError("The counterexample did not exceed the proposed bound.")
        try:
            finite["check_steps"](steps)
        except ValueError as error:
            print(f"Failed control: {error}.")
            print(f"Without that rule the final width is {width}, above bound {bound}.")
            return 1
        raise ArithmeticError("The first restart was accepted.")

    advance, change = finite["check_steps"](steps)
    last_restart, last_width, _ = earlier["changes_at_restarts"](restarts)
    older_zero = last_restart + last_width / 4
    if start + advance != finish or initial + change != 0 or older_zero != finish:
        raise ArithmeticError("The calculations did not agree on the same zero.")
    print(f"Checked {len(steps)} steps and {len(restarts)} restarts.")
    print(f"Both models reach zero at x={finish}, t={finish**4 - 1}.")
    print(f"At that point the finite-sequence bound allows width {bound}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
