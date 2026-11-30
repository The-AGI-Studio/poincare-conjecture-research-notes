from argparse import ArgumentParser
from fractions import Fraction


def width_history(initial, steps):
    widths = [initial]
    for multiplier, decrease in steps:
        widths.append(multiplier * widths[-1] - decrease)
    return widths


def main():
    parser = ArgumentParser(description="Compare two orders of width decreases and restart multipliers.")
    parser.add_argument("--negative-control", action="store_true", help="Assert that the swapped endpoint is unchanged.")
    args = parser.parse_args()

    initial = Fraction(2)
    first = Fraction(5, 4)**2
    second = Fraction(6, 5)**2
    decrease = Fraction(1, 2)
    stretch = (Fraction(1), decrease)
    restart1, restart2 = (first, Fraction(0)), (second, Fraction(0))

    prescribed = width_history(initial, (stretch, restart1, stretch, restart2, stretch))
    swapped = width_history(initial, (restart1, stretch, stretch, restart2, stretch))
    endpoint, swapped_endpoint = prescribed[-1], swapped[-1]
    gap = swapped_endpoint - endpoint
    expanded = second * first * initial - second * first * decrease - second * decrease - decrease
    if (
        (endpoint, swapped_endpoint, gap) != (Fraction(431, 200), Fraction(64, 25), Fraction(81, 200))
        or endpoint != expanded
        or gap != second * (first - 1) * decrease
    ):
        raise ArithmeticError("The two histories disagree with the exact endpoint or swap calculation.")

    if args.negative_control:
        if endpoint == swapped_endpoint:
            raise ArithmeticError("The false ordering claim unexpectedly held.")
        print(f"Failed control: the swapped endpoint {swapped_endpoint} differs from {endpoint} by {gap}.")
        return 1

    print("Prescribed widths:", " -> ".join(map(str, prescribed)))
    print("Swapped widths:", " -> ".join(map(str, swapped)))
    print(f"Swapping the first two steps raises the endpoint by {gap}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
