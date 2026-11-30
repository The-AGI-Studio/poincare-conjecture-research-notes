# From loops to Ricci flow and back

## The exact statement

In John Milnor’s official description, the Poincaré conjecture says that every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere. Here closed means compact and without boundary. Simply connected means path connected with every loop contractible through loops in the space. The three-sphere is the set of points at distance one from the origin in four-dimensional Euclidean space, $`S^3 = \{x \in \mathbb{R}^4 : \lVert x \rVert = 1\}`$. A homeomorphism is a continuous bijection whose inverse is continuous. [Milnor’s official description, §1](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf)

## How the proof works

| Step | What it supplies | Source |
| --- | --- | --- |
| 1. Put a smooth metric on the manifold | The three-dimensional smoothing theorem lets the argument start with a smooth manifold. An initial metric supplies the distances and curvatures that will evolve. | [Qin, Liao, Khaitan and Chow, Theorem 1](https://arxiv.org/html/2609.33842v1#S1) · [Formal topological endpoint](https://github.com/qinz1yang/differential-geometry/blob/788efe97894474c032de6dfb1289d515f613d15a/DifferentialGeometry/Topology/ThreeManifold/Poincare.lean) |
| 2. Evolve the metric | Hamilton’s equation $`\partial_t g = -2\,\mathrm{Ric}(g)`$ changes the metric through its Ricci curvature. In 1982 Hamilton proved a convergence theorem for a suitable normalized flow starting with positive Ricci curvature in dimension three. A general initial metric can develop singularities. | [Hamilton, 1982](https://doi.org/10.4310/jdg/1214436922) |
| 3. Control regions of high curvature | Perelman’s first preprint supplies tools including entropy and noncollapsing estimates. These help control rescaled high-curvature regions so that the argument can recognize the local models used for surgery. | [Perelman, 2002](https://arxiv.org/abs/math/0211159) · [Kleiner and Lott, published notes](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) |
| 4. Cut, cap and continue | Where a suitable high-curvature neck appears, one cuts along its sphere cross-section, caps the new boundaries, and resumes flow under controlled conditions. The topological changes and discarded components are recorded. | [Perelman, surgery preprint](https://arxiv.org/abs/math/0303109) · [Morgan and Tian, monograph](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) |
| 5. Show extinction in finite time | For the class of initial manifolds needed here, including the simply connected case, the evolving manifold eventually has no components left. The extinction argument controls a geometric quantity through the flow and surgeries. | [Perelman, extinction preprint](https://arxiv.org/abs/math/0307245) · [Morgan and Tian, Part IV](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) |
| 6. Read the surgery history backward | The recorded changes express the original manifold as a connected sum of spherical space forms and copies of $`S^2 \times S^1`$. Van Kampen’s theorem gives a free product of the factors’ fundamental groups. Each factor injects. A trivial total group excludes the $`S^2 \times S^1`$ factors and forces each spherical quotient to have trivial covering group. The remaining spherical summands are copies of $`S^3`$, which is the identity for connected sum. | [Morgan and Tian](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) · [Liao’s exposition of the formalization](https://mathdb.com/abs/2611.00062) |

Steps 5 and 6 suffice for the Poincaré conclusion. The full geometrization theorem also describes manifolds whose flow need not become extinct in this way. [Clay overview](https://www.claymath.org/millennium/poincare-conjecture/) · [Cao and Zhu’s revised exposition](https://arxiv.org/abs/math/0612069)

## Where to read the details

- **Kleiner and Lott, 2008.** Detailed notes on Perelman’s first two preprints, including noncollapsing, singularity analysis and the construction of surgery. [Geometry & Topology](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf)
- **Morgan and Tian, 2007.** A book-length treatment from the necessary geometry through the three-dimensional flow, surgery and the finite-time extinction argument. [Clay book record](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)
- **Cao and Zhu, 2006.** An account of the wider Hamilton–Perelman argument, including geometrization. [Revised version](https://arxiv.org/abs/math/0612069)

## What Lean already covers

| Artifact | Scope | Evidence |
| --- | --- | --- |
| Qin, Liao, Khaitan and Chow, September 2026 | The authors report Lean 4 formalizations of the smooth theorem via surgery and extinction, a smoothing theorem in dimension three and the resulting topological Poincaré theorem. The pinned source connects surgery existence, reconstruction and smoothing. | [Preprint](https://arxiv.org/abs/2609.33842) · [Topological theorem at release v0.1.4](https://github.com/qinz1yang/differential-geometry/blob/788efe97894474c032de6dfb1289d515f613d15a/DifferentialGeometry/Topology/ThreeManifold/Poincare.lean) |
| MathDB verification of revision `9f65eaf9` | MathDB marks the frozen submission Lean verified. Its target starts from a homotopy equivalence with $`S^3`$. The adapter derives compactness and simple connectivity and calls the general topological theorem. The pinned submission reports `propext`, `Classical.choice` and `Quot.sound` for the entry point. | [MathDB’s verification record](https://mathdb.com/p/316224/poincare-conjecture) · [Adapter at the verified revision](https://github.com/liao9yuan/differential-geometry-mathdb/blob/9f65eaf95b9ff5f1b39cfb2d2d24e51aed891568/Submission.lean) |
| Liao, November 2026 | A later explanation of DifferentialGeometry v0.1.4 identifies declarations for the surgery history, width, extinction and reconstruction. This is a useful second set of reading coordinates for the code. | [Author’s exposition](https://mathdb.com/abs/2611.00062) · [Release v0.1.4](https://github.com/qinz1yang/differential-geometry/releases/tag/v0.1.4) |
| This project, cycle 1 | A small Lean example explains one group-theoretic inference inside step 6. The upstream project and MathDB’s complete verification were outside this cycle’s run. | [Worked example and local check](worked-guide.md) |

Read the [statement comparison](statement-comparison.md) for the precise input and output of each theorem, and the [source audit](sources.md) for dates and evidence types.

The code paths above document the three-dimensional Poincaré theorem. The full geometrization theorem’s machine-checked coverage is outside this survey. [Lean preprint](https://arxiv.org/abs/2609.33842)
