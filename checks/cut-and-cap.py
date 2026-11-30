"""Track cut-end incidences in small examples of spherical neck surgery."""

import argparse


def caps_after_cut(pieces, necks, cut_index):
    components = [{piece} for piece in pieces]
    cut_ends = necks[cut_index]
    for index, (left, right) in enumerate(necks):
        if index == cut_index:
            continue
        left_component = next(part for part in components if left in part)
        right_component = next(part for part in components if right in part)
        if left_component is not right_component:
            left_component.update(right_component)
            components.remove(right_component)
    return tuple(sorted(sum(end in part for end in cut_ends) for part in components))


CASES = (
    ("separating", ("left", "right"), (("left", "right"),), (1, 1)),
    ("nonseparating", ("cylinder",), (("cylinder", "cylinder"),), (2,)),
    ("alternate route", ("left", "right"), (("left", "right"), ("left", "right")), (2,)),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true", help="try the false rule that every neck cut separates")
    args = parser.parse_args()

    for name, pieces, necks, expected in CASES:
        caps = caps_after_cut(pieces, necks, 0)
        if caps != expected or sum(caps) != 2:
            raise SystemExit(f"Unexpected cap count for {name}: {caps}")
        if args.negative_control and len(caps) != 2:
            raise SystemExit(f"Counterexample: {name} cut leaves {len(caps)} component with {sum(caps)} caps.")
        print(f"{name}: {len(caps)} component(s), caps per component {caps}")
    if args.negative_control:
        raise SystemExit("Negative control did not encounter a nonseparating neck.")
    print("Checked 3 cut configurations and 6 cap incidences.")


if __name__ == "__main__":
    main()
