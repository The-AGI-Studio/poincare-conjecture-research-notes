from argparse import ArgumentParser
from fractions import Fraction


def model_sample(x):
    """Sample x = (1 + t)^(1/4), so all quantities stay rational."""
    t = x**4 - 1
    width = x**3 * (6 - 4 * x)
    normalized_width = width / x**3
    # Differentiate 6*x^3 - 4*x^4 in x and divide by dt/dx.
    slope = (18 * x**2 - 16 * x**3) / (4 * x**3)
    if slope != -1 + 3 * width / (4 * (1 + t)):
        raise ValueError(f"Width does not satisfy the model equation at t={t}")
    return t, normalized_width


def main():
    parser = ArgumentParser(description=__doc__ or "An exact width comparison model.")
    parser.add_argument("--negative-control", action="store_true", help="Plant an upward jump.")
    args = parser.parse_args()

    samples = [model_sample(x) for x in (Fraction(1), Fraction(5, 4), Fraction(3, 2), Fraction(7, 4))]
    restart_time, before = samples[1]
    after = before + int(args.negative_control)
    if after > before:
        print(f"Failed control: upward jump from {before} to {after} at t={restart_time}.")
        return 1

    normalized = [width for _, width in samples]
    if normalized != [2, 1, 0, -1]:
        raise ValueError(f"Unexpected exact samples: {normalized}")
    print("normalized widths:", ", ".join(map(str, normalized)))
    print(f"zero at t={samples[2][0]}")
    print(f"Checked {len(samples)} exact samples and 1 nonincreasing restart.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
