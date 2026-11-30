# Chapter 2. How fast does a round three-sphere shrink?

**Computation.** In unnormalized Ricci flow, a round three-sphere of initial radius $`r_0`$ becomes extinct at $`T=r_0^2/4`$. For unit initial radius this gives $`T=1/4`$. The calculation below works in the family of round metrics, where a single scale describes the entire sphere. [Topping’s Ricci-flow notes, Lecture 1](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/papers/parkcity2016.pdf)

## Derive the scale

Let $`g_0`$ be the unit round metric, and write $`g(t)=s(t)g_0`$ with $`s(0)=r_0^2`$. A constant spatial rescaling leaves the Levi-Civita connection and the Ricci tensor as a covariant two-tensor unchanged. In three dimensions the unit round metric has $`\mathrm{Ric}(g_0)=2g_0`$. Equivalently, the rescaled metric has sectional curvature $`1/s`$ and $`\mathrm{Ric}(s g_0)=(2/s)(s g_0)=2g_0`$.

```math
\partial_t g=-2\,\mathrm{Ric}(g)
\quad\Longrightarrow\quad
s'(t)g_0=-4g_0
\quad\Longrightarrow\quad
s(t)=r_0^2-4t.
```

As $`t`$ tends up to $`T`$, the scale goes to zero and the scalar curvature $`6/s(t)`$ diverges. The metric is positive definite for $`0\le t<T`$. The zero-scale slice itself is degenerate.

## Run the numbers

For $`r_0=1`$, at time $`1/8`$ the scale is $`1/2`$, the sectional curvature is $`2`$, and the scalar curvature is $`12`$. At time $`3/16`$ the corresponding values are $`1/4`$, $`4`$ and $`24`$. Run `python checks/round-sphere.py` for three initial radii. For radii $`1`$, $`3/2`$ and $`2`$, the exact extinction times are $`1/4`$, $`9/16`$ and $`1`$. The script checks nine regular slices and rejects the three degenerate boundary slices. It uses rational arithmetic. [Runnable script](checks/round-sphere.py)

**Failed attempt.** Sectional curvature scales by $`1/s`$. Directly applying that multiplier to the covariant Ricci tensor written against $`g_0`$ gives the mistaken equation $`s'=-4/s`$. At scale $`1/2`$ this predicts slope $`-8`$ where the flow equation requires $`-4`$. Run `python checks/round-sphere.py --negative-control` to see the mismatch and exit 1.

## Where the general proof needs surgery

In the round example the same scale shrinks everywhere and there is no surviving region to continue. General initial metrics can concentrate curvature in a neck while other parts persist. Angenent and Knopf constructed such neckpinches on topological spheres. Perelman’s construction identifies suitable nearly cylindrical necks at a controlled scale, cuts across their two-sphere cross-sections, caps the retained boundaries with controlled metrics, and restarts the flow on the retained pieces. The choice of cut and metric estimates are part of the argument. Recording the cuts is what later lets reconstruction identify the original topology. [Angenent and Knopf, Theorem 1.1](https://people.math.wisc.edu/~angenent/preprints/MRLrevision2.pdf) · [Perelman’s surgery preprint](https://arxiv.org/abs/math/0303109) · [Morgan and Tian, Part III](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)

[Continue to Chapter 4 for the worked cut-and-cap example.](neck-surgery.md)

[Replay this calculation in Lean.](lean-replay.md)
