"""Check the length term in a scalar model of the corrected estimates."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="drop the length term from the bound")
    args = parser.parse_args()

    for z, expected in ((1, 1), (2, 4), (4, 10)):
        total_curvature = 3 * z - 2
        corrected_bound = 3 * z
        homogeneous_bound = z
        if total_curvature != expected or total_curvature > corrected_bound:
            raise SystemExit(f"Scalar calculation differs at exp(t) = {z}.")
        print(f"exp(t) = {z}: curvature {total_curvature}, corrected bound {corrected_bound}, "
              f"homogeneous bound {homogeneous_bound}", flush=True)
        if args.control and total_curvature > homogeneous_bound:
            raise SystemExit(f"Rejected: {total_curvature} > {homogeneous_bound} at exp(t) = {z}.")


if __name__ == "__main__":
    main()
