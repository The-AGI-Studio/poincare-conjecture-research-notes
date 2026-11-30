# Cycle 33. How the proof recognizes a neck that can be cut

We compared an exact shrinking cylinder with a round three-sphere that has a round equator and the same scalar curvature. The rescaled cylinder matched the standard neck, and the equatorial band failed the curvature comparison. These models explain the local shape test, while the cited argument supplies the conditions that make a neck eligible for surgery.

## Read the test in the right order

1. **Control what happens when you zoom in.** A large scalar curvature gives a scale for looking more closely. Perelman’s no-local-collapsing theorem controls volume where curvature is bounded on that scale. Under the pinching and noncollapsing hypotheses in his high-curvature theorem, one rescales about a point of large curvature and compares with an ancient solution, a flow defined arbitrarily far back in time. The pinching estimate makes the negative curvature contribution negligible in the limits used in the argument. [Perelman, entropy preprint §4.1, pp. 10–11, §11.1, pp. 27–28, and §12.1, pp. 32–34](https://arxiv.org/pdf/math/0211159#page=10)
2. **Identify the neighborhood.** Perelman’s next preprint lists standard neighborhoods near singularities, including necks, caps and compact positively curved cases. In his notation, an $`\varepsilon`$-neck is close after rescaling to a round two-sphere times a long interval. The comparison controls the metric and derivatives in those coordinates, so a single round-looking cross-section cannot establish the condition. A *strong* neck also matches the shrinking cylinder through the preceding time interval, which becomes $`[-1,0]`$ after parabolic rescaling. [Perelman, surgery preprint, notation pp. 1–2, §1.5 p. 4 and §3 p. 6](https://arxiv.org/pdf/math/0303109#page=1)
3. **Check the cutoff and the surrounding region.** Perelman fixes a tighter tolerance $`\delta`$ and a cutoff radius $`h`$. In the setting of his §4.3, deep enough in a horn attached to a region that stays at bounded curvature, the appropriate backward neighborhood is a strong $`\delta`$-neck. His procedure in §4.4 selects a neck at the cutoff scale in each relevant horn and cuts along its middle two-sphere. The local cylinder test is one part of this selection. [Perelman, surgery preprint §§4.1 and 4.3–4.4, pp. 7–9](https://arxiv.org/pdf/math/0303109#page=7)

The [bridge from volume control to a canonical neighborhood](notes/poincare-proof-in-reading-order.md#from-volume-control-to-a-canonical-neighborhood) explains what the normalization preserves, how the ancient comparison is obtained, and why a further horn condition is needed to select a neck.

## Work through a shrinking cylinder

**Computation.** Take the exact product solution with metric $`g(t)=(1-2t)g_2+dz^2`$, where $`g_2`$ is the round unit two-sphere metric. At $`t=1/4`$, the sphere has metric scale $`1/2`$ and sectional curvature $`2`$, and the planes containing the axial direction have curvature zero. The scalar curvature is $`Q=4`$. Multiplying the metric by $`Q`$ divides sectional curvature by four. The space scale is $`Q^{-1/2}=1/2`$, and the preceding time window has length $`Q^{-1}=1/4`$. This uses the product solution and the space-time rescaling described by Topping. [Topping, Ricci flow lecture notes §1.2, pp. 6–7](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/papers/parkcity2016.pdf#page=10)

Set $`\tau=4(t-1/4)`$ and $`y=2z`$. The rescaled metric is

```math
g_*(\tau)=2(1-\tau)g_2+dy^2.
```

Its scalar curvature is $`1/(1-\tau)`$, which is $`1/2`$, $`2/3`$ and $`1`$ at the rescaled times $`-1`$, $`-1/2`$ and $`0`$. Restrict this exact product to the prescribed long interval. It then matches the standard evolving neck in Perelman’s definition throughout the preceding time window. The example supplies the local shape, while the preceding cutoff argument supplies the setting for a surgery. [Perelman, surgery preprint, notation pp. 1–2 and §§4.3–4.4, pp. 8–9](https://arxiv.org/pdf/math/0303109#page=1)

## A round equator can look like a neck

**Failed attempt.** Take a thin equatorial band in a round three-sphere of squared radius $`3/2`$. Its equator is a round two-sphere, and the ambient scalar curvature is also $`4`$. For a round three-sphere, all sectional curvatures are the reciprocal of the squared radius. After multiplying both metrics by four, their scalar curvatures agree at one, but their sectional curvatures differ in the tangent and axial directions.

| Rescaled region | Spherical-plane curvature | Curvature of a plane through the axial direction |
| --- | --- | --- |
| Shrinking cylinder at time zero | $`1/2`$ | $`0`$ |
| Round equatorial band | $`1/6`$ | $`1/6`$ |

The round band has the same curvature in every plane. The product cylinder has a flat mixed plane and a positively curved spherical plane. This difference persists at the center, so the round band fails a sufficiently tight comparison that controls second derivatives. The scalar-curvature match alone misses it. [Topping, round spheres, products and rescaling, pp. 6–7](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/papers/parkcity2016.pdf#page=10) · [Perelman, metric closeness in the neck definition, pp. 1–2](https://arxiv.org/pdf/math/0303109#page=1)

Run `python checks/eligible-neck.py` to replay these exact numbers. Run it with `--negative-control` to try accepting the round band from its scalar curvature and see the sectional-curvature check reject it. The script compares the two explicit metrics. [Runnable example](checks/eligible-neck.py) · [Explanation map](explanation-map.md)
