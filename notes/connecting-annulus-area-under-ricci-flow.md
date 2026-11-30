# Why a small connecting annulus stays small under Ricci flow

We checked what happens to the thin band between two moving loops. In a flat model both circles shrink, yet the area between them stays constant. The published estimate uses the same cancellation to bound how quickly a connecting annulus can grow in a curved space.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## The estimate used in the loop-family argument

**1. Cited statement.** Take two curve-shortening solutions in the product of a smooth Ricci flow on an $`n`$-manifold with a fixed flat circle of length $`\lambda`$. Each curve is a ramp: its tangent has positive circle component and its circle projection goes around once. Take $`n\ge3`$ and homotopic ramps, as in the application where the two loops are joined by an initial annulus. Let $`\mu(t)`$ be the infimum of the areas of annuli joining the two curves at time $`t`$, and write $`C(t)=\max_x|\mathrm{Rm}(x,t)|`$ for the ambient curvature bound used in the estimate. The area infimum is continuous and satisfies, with an upper forward difference quotient,

```math
D^+\mu(t)\le (2n-1)C(t)\mu(t).
```

The degree-one circle projection keeps a loop going around the annulus from becoming shorter than $`\lambda`$. Morgan and Tian use that observation in the existence argument for a minimizing annulus. Their curvature bound and comparison are independent of the choice of circle length. [Morgan and Tian, arXiv text, Lemma 18.43 and Corollary 18.44, printed pp. 427–428](https://arxiv.org/pdf/math/0607607#page=430)

## Where the disk term goes

**2. Derivation in the smooth immersed case.** At a fixed time, take a smooth minimizing annulus $`A`$ and move its boundary with the two curves. In the first variation of area, the interior motion contributes zero because the mean curvature of a minimal surface vanishes. The change in the ambient metric contributes the integral of minus the tangential Ricci trace, since the metric derivative in Ricci flow is minus twice the Ricci tensor. The boundary motion contributes minus the integral of the geodesic curvature $`k_g`$, with sign measured toward the interior of the surface. Thus the first variation of the area of this moving competitor is

```math
\frac{d}{dt}\mathrm{Area}(A)=\int_A -\mathrm{tr}_{TA}\mathrm{Ric}\,dA-\int_{\partial A}k_g\,ds.
```

Gauss–Bonnet, with $`K_A`$ denoting intrinsic Gaussian curvature, rewrites the boundary term as

```math
-\int_{\partial A}k_g\,ds=\int_A K_A\,dA-2\pi\chi(A).
```

A disk contracts to a point and has Euler characteristic 1. An annulus retracts to a circle and has Euler characteristic 0, since a circle has a cell decomposition with one vertex and one edge. For a disk there is therefore an additive $`-2\pi`$; for an annulus the entire topological term is zero. A branched minimizing annulus can also contribute nonpositive corrections, which can be dropped in this upper bound. [Morgan and Tian, arXiv text, Lemma 18.43, pp. 427–428, and the disk variation in §3.2, pp. 414–415](https://arxiv.org/pdf/math/0607607#page=430) · [Disk comparison, pp. 414–415](https://arxiv.org/pdf/math/0607607#page=417)

For a minimal surface the Gauss equation bounds $`K_A`$ above by the ambient sectional curvature of its tangent plane. In an orthonormal normal frame each second fundamental form has trace zero. Its contribution to the Gauss equation is the determinant of a symmetric trace-zero two-by-two matrix, hence nonpositive. In the product the Ricci tensor comes from the base, so the absolute value of a Ricci entry evaluated on a unit direction is at most $`(n-1)C(t)`$. There are two tangent directions in the trace, and the sectional term contributes at most one more $`C(t)`$. This gives the coefficient $`2(n-1)+1=2n-1`$. The moving annulus gives a future upper competitor and agrees with the infimum at the starting time, so the same upper derivative bound follows there. Existence and regularity of the minimizer, the branch corrections and the approximation by disjoint boundaries in the general case are supplied by the cited proof. [Morgan and Tian, arXiv text, pp. 427–428](https://arxiv.org/pdf/math/0607607#page=430)

**3. Consequence used in the proof.** Multiply the area bound by the integrating factor $`\exp(-\int_{t_0}^{t}(2n-1)C(s)\,ds)`$. The product is continuous and has nonpositive upper right derivative, so it is nonincreasing. To see this, subtract a positive multiple of time, giving strictly negative upper right derivative. If the resulting function increased between two endpoints it would attain a minimum before the right endpoint, where that derivative forbids a minimum. Let the multiple tend to zero. Consequently a sufficiently small initial annulus stays within a prescribed area allowance on a bounded smooth time interval. This is the annulus estimate used to transfer an endpoint filling-area bound from a sample loop to its neighbor. [Morgan and Tian, arXiv text, Corollary 18.44, p. 428, and Lemma 18.58, pp. 439–440](https://arxiv.org/pdf/math/0607607#page=431) · [Application to the family](https://arxiv.org/pdf/math/0607607#page=442)

## A check with two concentric circles

**Computed illustration.** In the Euclidean plane take radii 3 and 2. Under curve shortening a radius satisfies $`r'=-1/r`$, so the squared radius drops by 2 in one unit of time. Measuring area in units of $`\pi`$, the outer disk goes from 9 to 7 and the inner disk from 4 to 2. The difference is 5 at both times. The outer boundary contributes $`-2\pi`$ to the area derivative of the ring, and the inner boundary contributes $`+2\pi`$, because the inward direction for the ring points out of the hole. Keeping just the disk term predicts a final area of 3 in the same units. This flat example illustrates the cancellation; the published estimate concerns degree-one ramps in a Ricci-flow product.

Run the [exact circle calculation](../computations/check-connecting-annulus.py) from the repository root with `python -B computations/check-connecting-annulus.py`. Add `--control` to try the disk rule on the annulus. For the role of the estimate in the proof, see [the passage from sampled curves to a whole loop family](from-curves-to-a-loop-family.md).
