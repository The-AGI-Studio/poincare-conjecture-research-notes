"""Check how two pinned Lean signatures package the Poincaré hypotheses."""

import argparse
import hashlib
import re
from urllib.request import urlopen


RAW_GITHUB = "https://raw.githubusercontent.com/"
LIBRARY = (
    "qinz1yang/differential-geometry/788efe97894474c032de6dfb1289d515f613d15a/"
    "DifferentialGeometry/Topology/ThreeManifold/Poincare.lean"
)
FROZEN = (
    "mathdb-lean/problems/26876961225fa83db241aa0d8b96f920cbc1c780/"
    "problems/millennium-poincare/YPoincare_poincare_conjecture.lean"
)
ADAPTER = "liao9yuan/differential-geometry-mathdb/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/Submission.lean"
FROZEN_SHA256 = "9609b79bd21353e74225bf0e87777ec0a5da6ba3448846fd0ee07b531a596d91"


def fetch(source):
    with urlopen(RAW_GITHUB + source, timeout=15) as response:
        return response.read()


def declaration(source, pattern):
    match = re.search(pattern, source, flags=re.MULTILINE | re.DOTALL)
    return " ".join(match.group(1).split()) if match else ""


def verify_signatures(library, frozen, adapter):
    library_signature = declaration(library, r"^theorem poincare_conjecture\b(.*?) := by")
    frozen_signature = declaration(frozen, r"^def ConjectureFor\b(.*?)(?=^/--|^abbrev Target)")
    target = declaration(frozen, r"^abbrev Target : Prop :=(.*?)^end Problem")
    adapter_body = declaration(adapter, r"^theorem solution : Problem.Target := by(.*?)^end Submission")

    required = (
        ("library", library_signature, "[TopologicalSpace M]", "topology"),
        ("library", library_signature, "[T2Space M]", "Hausdorffness"),
        ("library", library_signature, "[ChartedSpace (EuclideanSpace ℝ (Fin 3)) M]", "three-dimensional charts"),
        ("library", library_signature, "[CompactSpace M]", "explicit compactness"),
        ("library", library_signature, "[SimplyConnectedSpace M]", "explicit simple connectivity"),
        ("library", library_signature, "Nonempty (M ≃ₜ Metric.sphere (0 : EuclideanSpace ℝ (Fin 4)) 1)", "homeomorphism to the unit sphere"),
        ("frozen target", frozen_signature, "[TopologicalSpace M]", "topology"),
        ("frozen target", frozen_signature, "[T2Space M]", "Hausdorffness"),
        ("frozen target", frozen_signature, "[ChartedSpace (ℝ^n) M]", "Euclidean charts"),
        ("frozen target", frozen_signature, "M ≃ₕ 𝕊ⁿ → Nonempty (M ≃ₜ 𝕊ⁿ)", "a homotopy equivalence as input and a homeomorphism as output"),
        ("adapter", adapter_body, "compactSpace_of_homotopyEquiv_sphere h", "derived compactness"),
        ("adapter", adapter_body, "h.simplyConnectedSpace", "transported simple connectivity"),
        ("adapter", adapter_body, "exact DifferentialGeometry.Topology.poincare_conjecture M", "call to the library theorem"),
    )
    issues = [f"{name}: expected {label}" for name, text, token, label in required if token not in text]
    if target != "ConjectureFor 3":
        issues.append("frozen target: expected dimension three")
    for instance in ("CompactSpace", "SimplyConnectedSpace"):
        if instance in frozen_signature:
            issues.append(f"frozen target: unexpected explicit {instance}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-control", action="store_true", help="remove the library compactness hypothesis in memory")
    args = parser.parse_args()

    library, frozen, adapter = (fetch(source) for source in (LIBRARY, FROZEN, ADAPTER))
    if hashlib.sha256(frozen).hexdigest() != FROZEN_SHA256:
        raise SystemExit("Frozen target hash does not match the submission record.")

    library_text = library.decode("utf-8")
    if args.negative_control:
        library_text = re.sub(
            r"(^theorem poincare_conjecture\b.*?)(\[CompactSpace M\])",
            r"\1",
            library_text,
            count=1,
            flags=re.MULTILINE | re.DOTALL,
        )

    issues = verify_signatures(library_text, frozen.decode("utf-8"), adapter.decode("utf-8"))
    if issues:
        raise SystemExit("\n".join(issues))
    print("3 pinned files matched the statement comparison. The frozen target SHA-256 matched.")


if __name__ == "__main__":
    main()
