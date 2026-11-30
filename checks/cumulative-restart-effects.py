from argparse import ArgumentParser
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


def cumulative_effect(factors):
    effects = [1 - 1 / factor for factor in factors]
    return 1 - prod(1 - effect for effect in effects), sum(effects)


def main():
    parser = ArgumentParser(description="Compare an accumulated width gap with the sum of the restart effects.")
    parser.add_argument("--negative-control", action="store_true", help="Try bounding the gap by 1/n.")
    args = parser.parse_args()

    directory = Path(__file__).resolve().parent
    width_history = run_path(str(directory / "ordered-restarts.py"))["width_history"]
    normalized_trace = run_path(str(directory / "normalized-restarts.py"))["normalized_trace"]
    examples = {1: Fraction(1, 2), 2: Fraction(5, 9), 4: Fraction(369, 625),
                8: Fraction(26269505, 43046721)}

    for count, expected in examples.items():
        factor = Fraction(count + 1, count)
        factors = [factor] * count
        product_gap, allowance = cumulative_effect(factors)
        steps = [(value, Fraction(0)) for value in factors] + [(Fraction(1), Fraction(1))]
        widths = width_history(Fraction(4), steps)
        product, adjusted = normalized_trace(widths, steps)[-1]
        gap = adjusted - 3
        if (
            gap != expected
            or gap != product_gap
            or product != factor ** count
            or allowance != Fraction(count, count + 1)
            or not Fraction(1, 2) <= gap <= allowance
        ):
            raise ArithmeticError(f"The independent replays disagree at n={count}.")
        if args.negative_control and count == 8:
            proposed_bound = Fraction(1, count)
            if gap <= proposed_bound:
                raise ArithmeticError("The planted 1/n bound unexpectedly held.")
            print(f"Failed control: n={count} gives gap {gap}, above the proposed bound {proposed_bound}.")
            return 1
        if not args.negative_control:
            print(f"n={count}: factor {factor}, gap {gap}, sum of effects {allowance}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
