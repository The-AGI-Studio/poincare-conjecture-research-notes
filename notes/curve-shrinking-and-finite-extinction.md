# Curve shrinking and the finite-extinction argument

A family of loops can carry information about a three-dimensional space even when each loop can be contracted on its own. Morgan and Tian’s correction shows why controlling both the starting lengths and the starting total curvatures lets the needed estimate hold across a whole family. A scalar example below tests the extra term, while the extinction conclusion comes from their published argument.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## 1. Why a family of loops enters

**Cited.** By this stage of Morgan and Tian’s argument, there is a time after which every surviving component has trivial second homotopy group. They follow a path of components that survives beyond that time and show that it carries a nonzero third homotopy class. Represent this class by a two-sphere of loops in the free loop space. All the individual loops in the family can be contractible even though their two-parameter family represents a nontrivial class. The width of a family records the largest least filling area in that family. The width of the class is the infimum of these widths over representative families, so it is nonnegative. [Morgan and Tian, Proposition 18.9 and §3.1–3.2, arXiv text, printed pp. 406 and 411–414](https://arxiv.org/pdf/math/0607607#page=409) · [Loop family and component argument, pp. 411–414](https://arxiv.org/pdf/math/0607607#page=414) · [Perelman, §1.1, p. 1](https://arxiv.org/pdf/math/0307245#page=1)

**Cited.** On a smooth time interval, the family deformation has to produce a continuous family in the same class under the identification of slices. It must make each final loop either short or as inexpensive to fill as the area comparison prescribes, up to a common error. For positive tolerances chosen small enough, the short loops admit small-area fillings. In the case where the comparison becomes negative, every loop would have to be short. Contract each to its base point along short geodesics, continuously in the parameter. The resulting two-sphere of constant loops is nullhomotopic because the component has trivial second homotopy group. This would contradict the surviving third homotopy class. [Morgan and Tian, Proposition 18.24 and Lemma 18.27, arXiv text, pp. 415–417](https://arxiv.org/pdf/math/0607607#page=418)

## 2. What the correction changes

**Cited.** Moving each loop by ordinary curve shrinking can run into singularities. Perelman uses a regularization that adds a circle direction. Morgan and Tian approximate the family by curves in the product with a short circle, using curves whose unit tangent has positive component in the circle direction. The estimates must be uniform over the family and the small circle sizes used in the approximation. The 2015 correction identifies missing time derivatives of the Levi-Civita connection of the ambient metric. They introduce a term linear in the pointwise curve curvature into the upper bound for the evolution of its square. [Perelman, §1.2, p. 2](https://arxiv.org/pdf/math/0307245#page=2) · [Morgan and Tian, arXiv text, §§4–5, pp. 417–423](https://arxiv.org/pdf/math/0607607#page=420) · [Morgan and Tian, correction, pp. 1 and 6](https://arxiv.org/pdf/1512.00699#page=1)

**Cited estimates and calculation.** Write $`L(t)`$ for length and $`\Theta(t)=\int k\,ds`$ for total curvature, with $`k`$ the magnitude of the curve curvature. Let $`C_1,C_2\geq 0`$ be the constants in the corrected estimates, with $`C_2`$ bounding the ambient Ricci tensor norm. The correction gives

```math
L'(t)\le C_2 L(t),\qquad
\Theta'(t)\le (C_1+C_2)\Theta(t)+C_1L(t).
```

The last term comes from integrating a constant over the curve, which supplies a factor of its length. Add the two inequalities to get $`(\Theta+L)'\le (C_1+C_2)(\Theta+L)`$. Multiplying by $`e^{-(C_1+C_2)t}`$ and integrating gives

```math
\Theta(t)\le \Theta(t)+L(t)
\le \bigl(\Theta(0)+L(0)\bigr)e^{(C_1+C_2)t}.
```

Thus a common bound on the two initial quantities gives a common bound on the sum throughout the chosen interval. The correction also repairs the curvature bound for extending the curves with positive circle component and makes the constants in the published book’s Lemma 19.24 depend on both initial bounds. The authors verify that the approximating families have those uniform initial bounds, including over the short-circle parameter. The [family-deformation note](from-curves-to-a-loop-family.md) follows how the cited proof uses one continuous family, finitely many sample loops and two annulus comparisons. [Morgan and Tian, correction, Lemma 0.4 and its consequences, pp. 7–9](https://arxiv.org/pdf/1512.00699#page=7) · [Morgan and Tian, completion of Proposition 18.24 in the arXiv text, p. 441](https://arxiv.org/pdf/math/0607607#page=444)

## 3. Where extinction follows

**Cited estimates and calculation.** Proposition 18.18 gives the forward upper difference inequality $`D^+W\le -2\pi-\tfrac12 R_{\min}W`$ for the chosen class, continuity between surgeries, and a value no larger than the left limit inferior at surgery. The last comparison uses the almost distance-nonincreasing maps from before to after a surgery. In particular, the factor in the pushed-forward disk area is at most the square of the map’s Lipschitz constant, and the constant can be taken arbitrarily close to one at the time of the cut. For a normalized flow, $`R_{\min}\ge -6/(1+4t)`$. Since width is nonnegative, compare it to the solution $`w`$ of $`w'=-2\pi+3w/(1+4t)`$ starting at the width at some time $`t_0`$ after the second homotopy groups have vanished. [Morgan and Tian, Proposition 18.18, §3.2 and Claim 18.22, arXiv text, pp. 413–414](https://arxiv.org/pdf/math/0607607#page=416)

Multiply the equation for $`w`$ by $`(1+4t)^{-3/4}`$. The derivative of $`(1+4t)^{1/4}`$ is exactly $`(1+4t)^{-3/4}`$. Integration therefore gives

```math
\frac{w(t)}{(1+4t)^{3/4}}
=
\frac{w(t_0)}{(1+4t_0)^{3/4}}
-2\pi\bigl((1+4t)^{1/4}-(1+4t_0)^{1/4}\bigr).
```

The right side eventually turns negative. The nonnegative width cannot obey this comparison for a path of components that lasts that long. There are finitely many components at the common starting time, and every later surviving component descends from one of them. Taking the largest of their bounds gives expiry of all components under Theorem 18.1. [Morgan and Tian, arXiv text, Theorem 18.1, p. 399, and §3.2, pp. 413–414](https://arxiv.org/pdf/math/0607607#page=402) · [Component bounds](https://arxiv.org/pdf/math/0607607#page=416)

## 4. A scalar calculation to check by hand

**Computed model.** Take $`L=2`$, $`C_1=1`$, $`C_2=0`$, and $`\Theta(0)=1`$. Saturating the corrected scalar inequality gives $`\Theta'=\Theta+2`$. With $`z=e^t`$ this has solution $`\Theta=3z-2`$. At $`z=2`$ the value is 4 and the bound from the sum is 6. Dropping the length term suggests the homogeneous bound $`\Theta\le z`$, which would give 2 at the same point and fails even in this scalar model. At $`z=4`$ the same three values are 10, 12 and 4. This calculation checks the role of the length term in the comparison. It assigns no geometric meaning to the chosen constants.

Run the [exact scalar calculation](../computations/loop-family-length-term.py) with `python -B computations/loop-family-length-term.py` from the repository root. Add `--control` to try the false homogeneous bound. For the simultaneous geodesic contraction and its topological hypothesis, see [contracting a family of short loops](contracting-a-family-of-short-loops.md). For the other estimate needed in the reading route, see [transporting a width across a cut](../carrying-width-through-surgery.md).
