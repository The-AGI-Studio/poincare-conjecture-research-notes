"""Check the oriented sphere chain under two simplicial maps."""

import argparse
from collections import defaultdict
from itertools import product


def boundary(faces):
    edges = defaultdict(int)
    for a, b, c in faces:
        for start, end in ((a, b), (b, c), (c, a)):
            edges[tuple(sorted((start, end)))] += 1 if start < end else -1
    return {edge: value for edge, value in edges.items() if value}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true", help="collapse every vertex")
    args = parser.parse_args()

    faces = []
    for x, y, z in product((1, -1), repeat=3):
        a, b, c = x, 2 * y, 3 * z
        faces.append((a, b, c) if x * y * z == 1 else (a, c, b))
    if len(faces) != 8 or boundary(faces):
        raise SystemExit("The oriented inputs do not form the expected sphere cycle.")

    vertices = {vertex for face in faces for vertex in face}
    image = {vertex: 1 if args.control else vertex for vertex in vertices}
    mapped_faces = [tuple(image[vertex] for vertex in face) for face in faces]
    nondegenerate = [face for face in mapped_faces if len(set(face)) == 3]
    print(f"{len(vertices)} vertices, {len(faces)} oriented faces, zero oriented boundary.")
    print(f"Nondegenerate image faces: {len(nondegenerate)}.", flush=True)
    if nondegenerate != faces:
        raise SystemExit("Rejected: the collapsed map sends the sphere chain to zero.")


if __name__ == "__main__":
    main()
