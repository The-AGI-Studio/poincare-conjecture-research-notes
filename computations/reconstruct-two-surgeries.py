"""Count the two-element target images in the two-surgery example."""

import argparse
from itertools import product


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="leave the earlier cap in place")
    args = parser.parse_args()

    factors = ()
    print("After extinction: empty slice")
    factors += ("B", "C")
    print("After reversing the later discard:", " # ".join(factors))
    if not args.control:
        factors = ("A",) + factors

    homomorphisms = sum(1 for _ in product((0, 1), repeat=len(factors)))
    print("Reconstruction:", " # ".join(factors))
    print("Homomorphisms to the group of order two:", homomorphisms)
    if factors != ("A", "B", "C") or homomorphisms != 8:
        raise SystemExit("Rejected: leaving the cap in place loses A and leaves 4 maps.")


if __name__ == "__main__":
    main()
