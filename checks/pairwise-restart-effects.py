from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import prod


def main():
    parser = ArgumentParser(description="Compare the pairwise bound for two and three restarts.")
    parser.add_argument("--negative-control", action="store_true", help="Try equality for three restarts.")
    args = parser.parse_args()

    effects = (Fraction(1, 4), Fraction(1, 5), Fraction(1, 6))
    expected = {
        2: (Fraction(9, 20), Fraction(2, 5), Fraction(1, 20), Fraction(1, 20)),
        3: (Fraction(37, 60), Fraction(1, 2), Fraction(7, 60), Fraction(1, 8)),
    }
    for count, numbers in expected.items():
        sample = effects[:count]
        total = sum(sample)
        combined = 1 - prod(1 - value for value in sample)
        excess = total - combined
        pairwise = sum(left * right for left, right in combinations(sample, 2))

        if (total, combined, excess, pairwise) != numbers:
            raise ArithmeticError(f"The exact values disagree at n={count}.")
        if count == 3 and pairwise - excess != prod(effects):
            raise ArithmeticError("The three-effect remainder does not match the triple product.")
        if args.negative_control and count == 3:
            if pairwise == excess:
                raise ArithmeticError("The planted equality unexpectedly held.")
            print(f"Failed control: n=3 has excess {excess}, below the pairwise sum {pairwise}.")
            return 1
        if not args.negative_control:
            print(f"n={count}: sum {total}, combined {combined}, excess {excess}, pairwise {pairwise}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
