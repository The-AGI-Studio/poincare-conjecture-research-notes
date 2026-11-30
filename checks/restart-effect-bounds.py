from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description="Check both bounds on the combined restart effect.")
    parser.add_argument("--negative-control", action="store_true", help="Try using the sum as a lower bound.")
    args = parser.parse_args()

    directory = Path(__file__).resolve().parent
    cumulative_effect = run_path(str(directory / "cumulative-restart-effects.py"))["cumulative_effect"]
    normalized_trace = run_path(str(directory / "normalized-restarts.py"))["normalized_trace"]
    width_history = run_path(str(directory / "ordered-restarts.py"))["width_history"]
    examples = {
        1: Fraction(1, 2),
        2: Fraction(9, 25),
        4: Fraction(17985, 83521),
        8: Fraction(37169836179969, 318644812890625),
    }

    for count, expected in examples.items():
        square = count * count
        factor = Fraction(square + 1, square)
        effect, total = cumulative_effect([factor] * count)
        lower = total / (1 + total)
        steps = [(factor, Fraction(0))] * count + [(Fraction(1), Fraction(1))]
        _, adjusted = normalized_trace(width_history(Fraction(4), steps), steps)[-1]
        if (
            effect != expected
            or effect != adjusted - 3
            or total != Fraction(count, square + 1)
            or lower != Fraction(count, square + count + 1)
            or not lower <= effect <= total < Fraction(1, count)
        ):
            raise ArithmeticError(f"The bounds or the model replay disagreed at n={count}.")

        if args.negative_control and count == 8:
            if total <= effect:
                raise ArithmeticError("The planted lower bound unexpectedly held.")
            print(f"Failed control: n={count} gives effect {effect}, below the proposed floor {total}.")
            return 1
        if not args.negative_control:
            print(f"n={count}: lower {lower}, effect {effect}, upper {total}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
