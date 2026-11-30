from argparse import ArgumentParser
from fractions import Fraction


def changes_at_restarts(restarts):
    """Return the accumulated change in adjusted width from accepted restarts."""
    position, width = Fraction(1), Fraction(2)
    total_change = Fraction(0)
    for restart, jump in restarts:
        before = width - 4 * (restart - position)
        after = before + jump
        if after > before:
            old_deadline = Fraction(3, 2)
            width_at_deadline = after - 4 * (old_deadline - restart)
            raise ValueError(
                f"upward jump from {before} to {after} at x={restart}; "
                f"width at the old deadline is {width_at_deadline}."
            )
        total_change += jump
        if after != 6 - 4 * restart + total_change:
            raise ArithmeticError("Segment changes and the accumulated change disagree.")
        position, width = restart, after
    return position, width, total_change


def main():
    parser = ArgumentParser(description="Compare exact adjusted widths across restarts.")
    parser.add_argument("--negative-control", action="store_true", help="Plant an upward jump.")
    args = parser.parse_args()

    if args.negative_control:
        try:
            changes_at_restarts(((Fraction(5, 4), Fraction(1)),))
        except ValueError as error:
            print(f"Failed control: {error}")
            return 1
        raise ArithmeticError("The upward jump was accepted.")

    quarter_down = Fraction(-1, 4)
    scenarios = (
        (),
        ((Fraction(5, 4), quarter_down),),
        ((Fraction(9, 8), quarter_down), (Fraction(5, 4), quarter_down)),
    )
    for restarts in scenarios:
        last, width, total_change = changes_at_restarts(restarts)
        zero = last + width / 4
        if 6 - 4 * zero + total_change != 0 or zero > Fraction(3, 2):
            raise ArithmeticError("The crossing did not satisfy the original upper bound.")
        count = len(restarts)
        label = "restart" if count == 1 else "restarts"
        print(f"{count} {label}: zero at x={zero}, t={zero**4 - 1}")

    print("Checked 3 exact crossing times and 3 nonincreasing restart events.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
