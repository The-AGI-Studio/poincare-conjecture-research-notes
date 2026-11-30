# Cycle 16. From distance stretch to area stretch

We tested what happens to the area of a square when two maps stretch distances. Squaring the combined distance factor gave the exact area when both maps stretched uniformly, and the area was smaller when the maps stretched different axes. This is a model using rectangles, and the papers cited below give the comparisons used in Ricci flow with surgery.

## Why the bound is squared

**Computation.** A distance factor $`L`$ says the distance between any two points after a map is at most $`L`$ times their original distance. In the rectangle model the two perpendicular side lengths can each increase by at most that factor. Multiplying the two side lengths bounds the new area by $`L^2`$ times the old area. For a general smooth map the image of a small unit square is approximated by the parallelogram spanned by two derivative vectors. Its area is at most the product of their lengths, each bounded by $`L`$. The area formula treats the corresponding Jacobian for Lipschitz maps and accounts for multiplicity when images overlap. [Urs Lang, §8, especially Theorem 8.3](https://people.math.ethz.ch/~lang/rect_notes.pdf)

Two maps with factors $`L_1`$ and $`L_2`$ give the distance bound $`L_1L_2`$. Applying the squared area bound at each step gives

```math
A_2\le L_2^2 A_1\le L_2^2L_1^2 A_0=(L_1L_2)^2 A_0.
```

There is also an additive way to express one step. Given a current area $`A`$, its permitted increase is $`(L^2-1)A`$. That quantity depends on the current area. In the [restart allowance model](restart-allowances.md), the amounts were supplied as inputs.

## Two examples you can run

Start from a unit square and use distance factors $`5/4`$ and $`6/5`$. The common upper bound on distance expansion is $`3/2`$, so the squared area bound is $`9/4`$.

| What the two maps stretch | First area | Final area | Squared bound |
| --- | --- | --- | --- |
| Both axes in each step | $`25/16`$ | $`9/4`$ | $`9/4`$ |
| First one axis, then the other | $`5/4`$ | $`3/2`$ | $`9/4`$ |

The uniform case reaches the bound and its two successive area increases are $`9/16`$ and $`11/16`$. Run `python checks/area-distortion.py` to check both examples using exact rational numbers. **Failed attempt.** Run `python checks/area-distortion.py --negative-control` to use the distance factor itself as the area bound. The uniform case gives $`9/4>3/2`$ and the script exits 1. [Runnable example](checks/area-distortion.py)

## What the surgery comparison supplies

For the surviving component in the irreducible case, Perelman uses an almost distance-nonincreasing map. Kleiner and Lott explain that the Lipschitz bound for comparison maps tends to one as the time before surgery approaches the surgery time. Their maps are homotopy equivalences in the setting of Remark 73.6. This controls the geometric input that a rectangle calculation takes as given. [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf)

Colding and Minicozzi use the comparison in their two-sphere sweepout argument. Their width is defined using the maximum energy within a sweepout and an infimum over the given homotopy class. Morgan and Tian separately use a near-distance-preserving homotopy equivalence to obtain their one-sided comparison for loop-and-disk width. These are comparisons of geometric families on the manifolds. The examples above quantify only what supplied factors can do to a rectangular patch. [Colding and Minicozzi, §1.1 and discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Morgan and Tian, Claim 18.22](https://arxiv.org/pdf/math/0607607)
