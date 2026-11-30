# Chapter 4. What changes when a neck is cut?

A round three-sphere under Ricci flow shrinks everywhere. A neckpinch can instead threaten a tube while parts of the manifold persist. Perelman’s construction acts before the selected neck becomes singular. It cuts across the middle two-sphere, attaches controlled caps to the retained ends, and restarts smooth flow on the retained components. A cut creates two boundary spheres. The two ends can belong to one retained component or to different ones. [Round example](round-sphere.md) · [Perelman’s surgery preprint](https://arxiv.org/abs/math/0303109) · [Morgan and Tian, Part III](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)

## The cylindrical model

**Computation.** On the unit product cylinder $`S^2\times\mathbb{R}`$, let $`g_2`$ be the unit round two-sphere metric and $`z`$ the axial coordinate. In unnormalized flow the product solution is

```math
g(t)=(1-2t)g_2+dz^2,\qquad 0\le t<1/2.
```

The spherical factor has covariant Ricci tensor $`g_2`$, and the line has zero Ricci curvature. The axial length stays fixed while the spherical factor shrinks. At $`t=1/4`$ the spherical metric scale is $`1/2`$, the tangential sectional curvature is $`2`$, and mixed sectional curvature is $`0`$. In the general construction, estimates must justify that a particular region resembles an eligible neck at the chosen scale and that the capped metric can continue the controlled flow. The exact cylinder supplies the local model. [Topping, Lecture 1](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/papers/parkcity2016.pdf) · [Angenent and Knopf, Theorem 1.1](https://people.math.wisc.edu/~angenent/preprints/MRLrevision2.pdf) · [Liao’s exposition](https://mathdb.com/abs/2611.00062)

## One cut, two cap incidences

| Cut | Retained pieces before capping | Caps per component | Effect of attaching the caps |
| --- | --- | --- | --- |
| Separating neck between the two punctured summands of $`X\mathbin{\#}Y`$ | Two pieces, each with one boundary sphere | $`(1,1)`$ | Restore the ball removed from each summand, recovering $`X`$ and $`Y`$. |
| Nonseparating sphere $`S^2\times\{p\}`$ in $`S^2\times S^1`$ | One cylinder $`S^2\times[0,1]`$ with two boundary spheres | $`(2)`$ | Add a ball to each end. The cylinder with these two balls is $`S^3`$, as seen by removing two open caps from the standard sphere and then replacing them. |

**Computation.** Run `python checks/cut-and-cap.py`. The script counts cut ends on the retained components in these two cases and a third example with an alternate route between the endpoints. It checks three configurations and six cap incidences. This is a connectivity model. The geometric proof also controls the neck scales, the caps, discarded components and the subsequent flow. [Runnable script](checks/cut-and-cap.py) · [Liao’s exposition](https://mathdb.com/abs/2611.00062)

**Failed attempt.** The rule “a neck cut always leaves two components” fails on the cut in $`S^2\times S^1`$. Both boundaries of the cylinder need caps. Run `python checks/cut-and-cap.py --negative-control` to see one component and two caps reported at exit 1.

## A small Lean check

**Computation.** Give each end its own Boolean side label and pair that label with the retained component. Projecting back to the side is a left inverse. Lean uses the previous injectivity implication to keep the two labelled cap incidences distinct even when they share a component label. The declaration `cap_incidences_are_distinct` checks this bookkeeping under its stated definition. Run `lean lean/retract.lean` with Lean 4.8.0. [Lean source](lean/retract.lean) · [The previous retraction example](reconstructing-the-manifold.md)
