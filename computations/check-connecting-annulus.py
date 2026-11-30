"""Check the planar area cancellation in exact multiples of pi."""

from argparse import ArgumentParser


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="apply the outer disk rule to the annulus")
    args = parser.parse_args()

    radii_squared = (9, 4)
    elapsed_time = 1
    outer, inner = radii_squared
    final_outer, final_inner = (radius_squared - 2 * elapsed_time for radius_squared in radii_squared)
    initial_annulus = outer - inner
    final_annulus = final_outer - final_inner
    predicted = initial_annulus - 2 * elapsed_time if args.control else initial_annulus

    print(f"Outer disk: {outer} to {final_outer}; inner disk: {inner} to {final_inner} (units of pi).")
    print(f"Annulus: {initial_annulus} to {final_annulus}; predicted endpoint: {predicted}.")
    if predicted != final_annulus:
        raise SystemExit("Rejected: the disk rule omits the inner boundary contribution.")


if __name__ == "__main__":
    main()
