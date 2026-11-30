"""Work with reduced words and projections for the free product C2 * C3."""

import argparse
from itertools import product


ORDERS = {"a": 2, "b": 3}


def normal_form(word):
    syllables = []
    for letter in word:
        exponent = 1
        if syllables and syllables[-1][0] == letter:
            _, previous = syllables.pop()
            exponent = (previous + 1) % ORDERS[letter]
        if exponent:
            syllables.append((letter, exponent))
    return tuple(syllables)


def project(word):
    return tuple(word.count(letter) % order for letter, order in ORDERS.items())


def expand(syllables):
    return "".join(letter * exponent for letter, exponent in syllables)


def display(syllables):
    return " ".join(letter if exponent == 1 else f"{letter}^{exponent}" for letter, exponent in syllables) or "identity"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true", help="test the false claim that the two projections determine the word")
    args = parser.parse_args()

    if args.negative_control:
        left, right = "ab", "ba"
        if project(left) == project(right) and normal_form(left) != normal_form(right):
            raise SystemExit(f"Counterexample: {left} and {right} project to {project(left)} but have different reduced words.")
        raise SystemExit("Negative control did not detect the expected collision.")

    example = "ababba"
    print(f"{example} reduces to {display(normal_form(example))}; projections: {project(example)}")
    words = ["".join(letters) for length in range(5) for letters in product(ORDERS, repeat=length)]
    for word in words:
        if project(word) != project(expand(normal_form(word))):
            raise SystemExit(f"Reduction changed a projection for {word!r}.")
    for left, right in product(words, repeat=2):
        reduced_parts = expand(normal_form(left)) + expand(normal_form(right))
        if normal_form(left + right) != normal_form(reduced_parts):
            raise SystemExit(f"Multiplication differs for {left!r} and {right!r}.")
    print(f"Checked {len(words)} words and {len(words) ** 2} ordered pairs.")


if __name__ == "__main__":
    main()
