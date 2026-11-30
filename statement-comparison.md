# Three versions of the Poincaré statement

Milnor’s official description and the topological theorem in DifferentialGeometry begin with a closed, simply connected three-manifold. MathDB’s public problem overview says the same thing in prose. Its frozen Lean target starts by giving a homotopy equivalence with the sphere. All three end by asking for a homeomorphism to the same $`S^3`$. [Milnor’s description](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf) · [Formalization preprint, Theorem 3](https://arxiv.org/html/2609.33842v1) · [MathDB overview](https://mathdb.com/p/316224/poincare-conjecture) · [Frozen target](https://github.com/mathdb-lean/problems/blob/26876961225fa83db241aa0d8b96f920cbc1c780/problems/millennium-poincare/YPoincare_poincare_conjecture.lean)

## Read the hypotheses side by side

| Feature | Milnor’s official description | DifferentialGeometry v0.1.4 | MathDB’s frozen target |
| --- | --- | --- | --- |
| Topological space | Part of being a topological manifold | Supplies `TopologicalSpace M` | Supplies `TopologicalSpace M` |
| Hausdorff separation | Part of the manifold convention | Supplies `T2Space M` | Supplies `T2Space M` |
| Dimension and boundary | Three dimensions, with no boundary because the manifold is closed | Charts modeled on all of $`\mathbb{R}^3`$ give the boundaryless local model | Euclidean charts in dimension $`n`$, specialized by `ConjectureFor 3` |
| Compactness | Part of being closed | Supplies `CompactSpace M` | The adapter derives it from the Euclidean manifold hypotheses and the homotopy equivalence |
| Connectivity and loops | Simply connected, so path connected and every loop contracts | Supplies `SimplyConnectedSpace M` | The adapter transports simple connectivity from $`S^3`$ across the homotopy equivalence |
| Homotopy equivalence | No equivalence is supplied as an input | No equivalence is supplied as an input | Supplies a homotopy equivalence with $`S^3`$ |
| Smooth structure | The topological statement leaves this to the proof | The topological proof obtains a smooth structure internally through Moise’s theorem | The target is topological and calls the library’s topological theorem through the adapter |
| Lean type universe | A prose statement | Universe-polymorphic `Type u` | Topological `ConjectureFor` quantifies over `Type`, Lean’s base type universe |
| Conclusion | Homeomorphism to the three-sphere | A homeomorphism to the unit sphere in $`\mathbb{R}^4`$ exists | A homeomorphism to that same unit sphere exists |

[Library declaration at the release commit](https://github.com/qinz1yang/differential-geometry/blob/788efe97894474c032de6dfb1289d515f613d15a/DifferentialGeometry/Topology/ThreeManifold/Poincare.lean) · [Frozen declaration](https://github.com/mathdb-lean/problems/blob/26876961225fa83db241aa0d8b96f920cbc1c780/problems/millennium-poincare/YPoincare_poincare_conjecture.lean) · [Pinned adapter](https://github.com/liao9yuan/differential-geometry-mathdb/blob/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/Submission.lean)

## Why the statements meet in dimension three

A homeomorphism is a continuous bijection with a continuous inverse. A homotopy equivalence only requires its two maps to compose to the identity up to continuous deformation. The frozen target gives the latter kind of map and asks for the former kind of existence.

The adapter goes from MathDB’s input to the library’s input in two steps. It transports simple connectivity from the sphere, and it invokes a compactness theorem for a boundaryless Hausdorff manifold homotopy equivalent to the sphere of its own dimension. The compactness step needs the manifold and dimension hypotheses. In general, $`S^3 \times \mathbb{R}`$ is homotopy equivalent to $`S^3`$ by contracting the real coordinate, yet the product is noncompact and has dimension four. [Pinned compactness bridge](https://github.com/liao9yuan/differential-geometry-mathdb/blob/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/DifferentialGeometry/Topology/Homology/Spheres/HomotopySphereCompactness.lean) · [Pinned adapter](https://github.com/liao9yuan/differential-geometry-mathdb/blob/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/Submission.lean)

The reverse comparison uses classical algebraic topology. A closed simply connected three-manifold is orientable, and a triangulation gives it the type of a three-dimensional CW complex. Simple connectivity and Poincaré duality give the homology of a three-sphere. The Hurewicz theorem gives $`\pi_2 = 0`$ and identifies $`\pi_3`$ with the top homology. A map from $`S^3`$ representing a generator is then a homology equivalence. The simply connected form of Whitehead’s theorem upgrades it to a homotopy equivalence. This explains why the formulations describe the same classical problem. The checked adapter is the forward route from the frozen target’s input to the library theorem. [Hatcher’s Algebraic Topology, §§3.3 and 4.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf) · [MathDB overview](https://mathdb.com/p/316224/poincare-conjecture)

## What the verification covers

Qin, Liao, Khaitan and Chow’s September 2026 preprint calls the topological result Theorem 3. MathDB’s Lean-verified label applies to the distinct October submission at `9f65eaf9`, whose `Submission.solution` has exactly the frozen `Problem.Target` type. The submission starts from v0.1.3 with a backport of the compactness bridge. The v0.1.4 source is linked above as a reader reference. We read these signatures and the outside verification record. [Preprint](https://arxiv.org/html/2609.33842v1) · [MathDB verification record](https://mathdb.com/p/316224/poincare-conjecture) · [Pinned submission report](https://github.com/liao9yuan/differential-geometry-mathdb/blob/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/MATHDB_SUBMISSION.md)

**Computation.** Run `python checks/statement-signatures.py` from the repository root. It reads three pinned public files, verifies the frozen target hash recorded by the submitter, and checks that the relevant hypotheses and the adapter call match the table. This is a source check. [Script](checks/statement-signatures.py)

**Failed attempt.** Run `python checks/statement-signatures.py --negative-control`. It removes `[CompactSpace M]` from a temporary copy of the library signature, modeling the mistaken reading that both Lean statements take the same inputs. The expected exit is 1 with `library: expected explicit compactness`.
