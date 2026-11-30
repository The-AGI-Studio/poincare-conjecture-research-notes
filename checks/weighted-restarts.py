from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def expand_endpoint(initial, steps):
    product = Fraction(1)
    terms = []
    for multiplier, decrease in reversed(steps):
        terms.append((decrease, product))
        product *= multiplier
    terms.reverse()
    weighted_decrease = sum(decrease * weight for decrease, weight in terms)
    return initial * product - weighted_decrease, product, terms


def main():
    parser = ArgumentParser(description="Check the exact endpoint of a finite width model.")
    parser.add_argument("--negative-control", action="store_true", help="Give every decrease weight one.")
    args = parser.parse_args()

    initial = Fraction(4)
    decreases = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5))
    restarts = (Fraction(5, 4), Fraction(3, 2), Fraction(4, 3))
    steps = (
        (Fraction(1), decreases[0]), (restarts[0], Fraction(0)),
        (Fraction(1), decreases[1]), (restarts[1], Fraction(0)),
        (Fraction(1), decreases[2]), (restarts[2], Fraction(0)),
        (Fraction(1), decreases[3]),
    )
    previous = run_path(str(Path(__file__).with_name("ordered-restarts.py")))
    history = previous["width_history"](initial, steps)
    endpoint, product, terms = expand_endpoint(initial, steps)
    weights = [weight for decrease, weight in terms if decrease]
    if (
        endpoint != history[-1]
        or endpoint != Fraction(151, 20)
        or product != Fraction(5, 2)
        or weights != [Fraction(5, 2), Fraction(2), Fraction(4, 3), Fraction(1)]
    ):
        raise ArithmeticError("The forward history and weighted expansion disagree.")

    if args.negative_control:
        unweighted = initial * product - sum(decreases)
        if unweighted != Fraction(523, 60) or unweighted - endpoint != Fraction(7, 6):
            raise ArithmeticError("The unweighted formula unexpectedly matched the worked endpoint.")
        print(f"Failed control: the unweighted endpoint {unweighted} exceeds {endpoint} by {unweighted - endpoint}.")
        return 1

    print(f"Checked {len(steps)} steps with {len(restarts)} restarts.")
    print("The four decrease weights are", ", ".join(map(str, weights)) + ".")
    print(f"Both calculations give {endpoint}, with multiplier product {product}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
