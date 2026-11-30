# Five words for reading Perelman’s proof

We checked five terms against the passages where the proof uses them. The examples show what gets cut, what gets filled in, what keeps enough volume, what area is tracked, and when the flow is over. The examples serve as a reading aid for the cited arguments.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## Neck

A neck is a region that, after choosing the right scale, is close to a round two-sphere carried along a long interval. The exact product of a unit two-sphere and an interval has sectional curvature 1 on the sphere’s tangent plane and 0 on a plane containing the interval direction. Perelman uses this comparison in §§4.3–4.4 of the surgery preprint to find a sufficiently accurate neck at the cutoff scale in each relevant horn and cut through its middle sphere. [Perelman, surgery preprint, pp. 8–9](https://arxiv.org/pdf/math/0303109#page=8) · [How to recognize an eligible neck](../recognizing-an-eligible-neck.md)

## Cap

A surgery cap is a ball-shaped piece with a controlled metric that is glued onto a spherical boundary left by a cut. Filling one end of a cylinder with a three-ball leaves one spherical boundary at the opposite end, which describes the topology of the join. Perelman’s §4.4 prescribes the near-standard cap while preserving the required curvature pinching, and Lemma 4.5 compares its subsequent flow with the standard solution until the stated time or an intervening surgery. [Perelman, surgery preprint, §§4.4–4.5, pp. 8–10](https://arxiv.org/pdf/math/0303109#page=8) · [The cap after a cut](../restart-after-a-cut.md)

## Noncollapsing

In dimension three, metric noncollapsing at a given scale says that an eligible ball of radius $`r`$ has volume at least $`\kappa r^3`$ for one positive constant $`\kappa`$, with eligibility requiring a curvature bound of $`r^{-2}`$ on the ball and a radius within the scale under consideration. A flat product of three circles with lengths 4, 4 and $`1/8`$ has radius-one balls of volume at most $`\pi/8`$, since projection onto the first two circles lands inside a unit disk and the full third circle has length $`1/8`$. Perelman uses the space-time version in Lemma 5.2 of the surgery preprint to keep a volume bound available for the rescaled limit in the first-failure argument of §5.4. [Perelman, entropy preprint, Definition 4.2, p. 10](https://arxiv.org/pdf/math/0211159#page=10) · [Surgery preprint, Lemma 5.2 and §5.4, pp. 11–13](https://arxiv.org/pdf/math/0303109#page=11)

## Width

The loop-family width of a fixed homotopy class is the infimum over representative families of the largest least filling-disk area in each family. If a finite model offers two families with least disk areas $`(2,5,3)`$ and $`(4,4,3)`$, the two worst areas are 5 and 4, so the model width is 4. Morgan and Tian define this width in Definition 18.17 and use Proposition 18.18 to control its change on smooth intervals and at surgery when they derive extinction. [Morgan and Tian, arXiv text, printed pp. 412–414](https://arxiv.org/pdf/math/0607607#page=415) · [How the width reaches extinction](curve-shrinking-and-finite-extinction.md)

## Extinction

Extinction of the flow means that a finite time is reached after which the time-slices are empty because all components have disappeared. A round three-sphere of starting radius 2 has squared radius $`4-4t`$, reaching zero at time 1, which illustrates the disappearance of a single round component. Morgan and Tian’s Theorem 18.1 gives the empty slice for the class of manifolds treated there, and the argument immediately following it uses Corollary 15.4 to recover the topology of the starting manifold from the surgery history. [Morgan and Tian, arXiv text, printed p. 399](https://arxiv.org/pdf/math/0607607#page=402) · [The round sphere calculation](../round-sphere.md)

Run the [five examples](../computations/check-five-ricci-flow-terms.py) with `python -B computations/check-five-ricci-flow-terms.py` from the repository root. Add `--control` to try replacing the worst filling in each family by the cheapest filling. The [reading in proof order](poincare-proof-in-reading-order.md) gives the full route through these terms.
