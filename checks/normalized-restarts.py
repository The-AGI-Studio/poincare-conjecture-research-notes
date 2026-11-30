from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def normalized_trace(widths, steps):
    product = Fraction(1)
    trace = [(product, widths[0])]
    for index, ((multiplier, decrease), width) in enumerate(zip(steps, widths[1:], strict=True), start=1):
        product *= multiplier
        if product <= 0:
            raise ValueError(f"step {index} has running product {product}")
        normalized = width / product
        if normalized != trace[-1][1] - decrease / product:
            raise ArithmeticError("The normalized change disagrees with the scaled decrease.")
        trace.append((product, normalized))
    return trace


def main():
    parser = ArgumentParser(description="Divide the exact widths by the running restart product.")
    parser.add_argument("--negative-control", action="store_true", help="Set the first restart multiplier to zero.")
    args = parser.parse_args()

    steps = (
        (Fraction(1), Fraction(1, 2)), (Fraction(0) if args.negative_control else Fraction(5, 4), Fraction(0)),
        (Fraction(1), Fraction(1, 3)), (Fraction(3, 2), Fraction(0)),
        (Fraction(1), Fraction(1, 4)), (Fraction(4, 3), Fraction(0)),
        (Fraction(1), Fraction(1, 5)),
    )
    directory = Path(__file__).resolve().parent
    ordered = run_path(str(directory / "ordered-restarts.py"))
    widths = ordered["width_history"](Fraction(4), steps)

    try:
        trace = normalized_trace(widths, steps)
    except ValueError as error:
        if not args.negative_control or widths[2] != 0 or str(error) != "step 2 has running product 0":
            raise
        print(f"Failed control: {error}. The raw width there is 0, so the quotient is undefined.")
        return 1
    if args.negative_control:
        raise ArithmeticError("The calculation accepted a zero running product.")

    product, endpoint = trace[-1]
    weighted = run_path(str(directory / "weighted-restarts.py"))
    other_endpoint, _, _ = weighted["expand_endpoint"](Fraction(4), steps)
    if (
        (product, endpoint, widths[-1]) != (Fraction(5, 2), Fraction(151, 50), Fraction(151, 20))
        or endpoint * product != other_endpoint
        or any(trace[index][1] != trace[index - 1][1] for index in (2, 4, 6))
    ):
        raise ArithmeticError("The normalized history or reconstructed endpoint disagrees.")

    print("Normalized widths:", " -> ".join(str(width) for _, width in trace))
    print(f"All 3 restarts preserve normalized width. Final product: {product}.")
    print(f"Normalized endpoint {endpoint} reconstructs raw endpoint {other_endpoint}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
