from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def model_steps(restarts, start, finish):
    position = start
    for restart, width_change in restarts:
        advance = restart - position
        yield advance, -4 * advance
        yield Fraction(0), width_change
        position = restart
    advance = finish - position
    yield advance, -4 * advance


def check_steps(steps):
    total_advance = total_change = Fraction(0)
    for index, (advance, change) in enumerate(steps, start=1):
        if advance < 0:
            raise ValueError(f"step {index} goes backwards")
        limit = -4 * advance
        if change > limit:
            raise ValueError(f"step {index} has width change {change} and permits at most {limit}")
        total_advance += advance
        total_change += change
        if total_change > -4 * total_advance:
            raise ArithmeticError(f"the cumulative bound fails at step {index}")
    return total_advance, total_change


def main():
    parser = ArgumentParser(description="Check the width comparison over a finite sequence.")
    parser.add_argument("--negative-control", action="store_true", help="Plant one upward restart.")
    args = parser.parse_args()

    start, finish = Fraction(1), Fraction(45, 32)
    initial_width = Fraction(2)
    restarts = (
        (Fraction(17, 16), Fraction(-1, 16)),
        (Fraction(9, 8), Fraction(1 if args.negative_control else -1, 8)),
        (Fraction(19, 16), Fraction(-1, 16)),
        (Fraction(5, 4), Fraction(-1, 8)),
    )
    steps = list(model_steps(restarts, start, finish))
    if args.negative_control:
        endpoint = initial_width + sum(change for _, change in steps)
        bound = initial_width - 4 * (finish - start)
        if endpoint > bound:
            raise ArithmeticError("Control must pass the endpoint comparison.")
        print(f"Endpoint alone passes: width {endpoint} <= bound {bound}.")
        try:
            check_steps(steps)
        except ValueError as error:
            print(f"Failed control: {error}.")
            return 1
        raise ArithmeticError("The upwards restart was accepted.")

    advance, change = check_steps(steps)
    width = initial_width + change
    bound = initial_width - 4 * advance
    if start + advance != finish or width != 0:
        raise ArithmeticError("The worked sequence does not reach zero at its specified endpoint.")

    oracle = run_path(str(Path(__file__).with_name("width-restarts.py")))["changes_at_restarts"]
    last_restart, last_width, _ = oracle(restarts)
    oracle_zero = last_restart + last_width / 4
    if oracle_zero != finish:
        raise ArithmeticError("The earlier piecewise model reaches zero at a different time.")

    print(f"Checked {len(steps)} steps, including {len(restarts)} restarts.")
    print(f"At x={finish} the adjusted width is {width} and the upper bound is {bound}.")
    print(f"Cycle 8 model agrees: zero at x={oracle_zero}, t={oracle_zero**4 - 1}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
