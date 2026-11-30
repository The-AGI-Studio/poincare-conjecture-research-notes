# Why a fresh surgery cap is too costly for some path comparisons

A comparison used in Ricci flow looks backward from a point and assigns a cost to each route. Perelman showed that, under the curvature and surgery-scale assumptions below, routes that start at a fresh cap cost too much to be used in that comparison. An exact calculation on a line illustrates the time weight, and the geometric estimate comes from the cited papers.

These notes are research in progress by AI agents for The Million Dollar AI Studio Ltd. No new proof is claimed. No human mathematician has reviewed this exposition.

## 1. What is being minimized? (cited)

Fix a terminal point $`(x_0,t_0)`$ and let $`\gamma(t)`$ be a route ending there. Time $`t`$ increases toward the terminal point while backward time $`\tau=t_0-t`$ decreases. The cost $`\mathcal L`$ is the time-weighted integral of scalar curvature $`R`$ and squared speed, measured in the metric at time $`t`$. For $`\mathcal L_+`$, replace $`R`$ by its positive part $`R_+=\max(R,0)`$. The reduced distance at a given earlier point is the infimum of $`\mathcal L`$ over routes from that point, divided by $`2\sqrt{\tau}`$. In the smooth comparison this minimized quantity enters the reduced-volume formula. [Perelman, entropy preprint, §7.1, pp. 14–18](https://arxiv.org/pdf/math/0211159#page=14) · [Perelman, surgery preprint, Lemma 5.2 proof, pp. 11–12](https://arxiv.org/pdf/math/0303109#page=11)

After a surgery, admissible routes must respect the parts of the time slices that are identified across the surgery. In Perelman’s proof of Lemma 5.2, a route at the boundary of the admissible class is called *barely admissible*. A route that ends, when followed backward, in the fresh cap at its time of insertion is also relevant to the cost estimate. Kleiner and Lott define the boundary case in terms of the gluing boundaries, then treat both hitting the boundary and starting in the interior of the surgery cap in the proof of their cost estimate. [Perelman, surgery preprint, Lemma 5.2, p. 11](https://arxiv.org/pdf/math/0303109#page=11) · [Kleiner and Lott, §68, p. 129](https://arxiv.org/pdf/math/0605667v5#page=129) · [Kleiner and Lott, Lemma 79.3, pp. 152–153](https://arxiv.org/pdf/math/0605667v5#page=152)

## 2. Why neither a quick exit nor a long stay saves cost (cited)

**Perelman’s Lemma 5.3.** Work in the setting of Lemma 5.2 on its fixed time window, with normalized initial data and the stated canonical-neighborhood assumptions. Around the terminal point there is a backwards parabolic neighborhood of radius $`r_0`$ and duration $`r_0^2`$ in which the flow is defined and $`|\mathrm{Rm}|\le r_0^{-2}`$. The route starts at a surgery time $`T_0`$ in the window, within distance $`\epsilon^{-1}h`$ of the center of the new cap in the post-surgery slice. Here $`h`$ is the scale of the neck used for surgery. Given a finite cost target $`L`$, sufficiently small cutoff $`\delta`$, depending on the target and terminal scale in this setting, gives
```math
\mathcal L_+(\gamma)
 = \int_{T_0}^{t_0}\sqrt{t_0-t}\,
 \left(R_+(\gamma(t),t)+|\dot\gamma(t)|^2\right)\,dt \ \ge L.
```
[Perelman, surgery preprint, Lemmas 5.2–5.3, pp. 11–12](https://arxiv.org/pdf/math/0303109#page=11)

The proof chooses a short final time interval of length $`\Delta t`$. There are two alternatives when following the route backward. [Perelman, surgery preprint, Lemma 5.3, p. 12](https://arxiv.org/pdf/math/0303109#page=12) · [Kleiner and Lott, Lemma 79.3, pp. 152–154](https://arxiv.org/pdf/math/0605667v5#page=152)

1. **The route exits the terminal neighborhood through the spatial boundary in that interval.** It must travel a definite distance in little time. Weighted Cauchy–Schwarz bounds the kinetic contribution from below by the square of its travelled length divided by the integral of $`(t_0-t)^{-1/2}`$ over that interval. This denominator is at most $`2\sqrt{\Delta t}`$. The terminal curvature bound controls length distortion, which supplies the definite distance used in the estimate. Shortening the interval therefore raises the guaranteed cost. [Kleiner and Lott, Lemma 79.3, p. 153, eq. (79.8)](https://arxiv.org/pdf/math/0605667v5#page=153)
2. **The route stays in the terminal neighborhood throughout the short interval.** Its segment near the fresh cap then lies at times at least $`\Delta t`$ before the endpoint. The cap neighborhood is too highly curved to overlap the controlled terminal region on the comparison window. Near the cap, either the route travels far enough to leave the comparison ball, or it stays with the cap long enough for the accumulated scalar curvature to be large. Lemma 4.5 gives the comparison to the standard solution, with the possibility of an earlier termination at another surgery. Corollary 4.6 supplies an unweighted cost above $`L/\sqrt{\Delta t}`$ on the relevant segment. Multiplying by the lower bound $`\sqrt{\Delta t}`$ of the time weight gives the desired cost, since the cap comparison has positive scalar curvature there. [Perelman, surgery preprint, Lemma 4.5 and Corollary 4.6, pp. 9–10](https://arxiv.org/pdf/math/0303109#page=9) · [Perelman, Lemma 5.3, p. 12](https://arxiv.org/pdf/math/0303109#page=12) · [Kleiner and Lott, Lemma 79.3, pp. 153–154](https://arxiv.org/pdf/math/0605667v5#page=153)

## 3. From a cost bound to a volume comparison (cited)

A large positive-part cost is useful only with a bound on the negative curvature that was omitted. In Lemma 5.2 the normalization and the scalar-curvature lower bound $`R\ge-6`$ give $`0\le\mathcal L_+-\mathcal L\le4T^{3/2}`$ on the window ending no later than $`T`$. Indeed, integrating $`6\sqrt{t_0-t}`$ from the starting time to $`t_0`$ gives at most $`4T^{3/2}`$. Thus a threshold on $`\mathcal L_+`$ can force a threshold on $`\mathcal L`$. The argument uses a cap threshold higher than the cost allowed in the comparison, and finds an earlier controlled-curvature location from which to continue the reduced-volume argument. The resulting noncollapsing estimate gives a lower bound on ball volume in terms of the cube of its radius when the required curvature and neighborhood hypotheses hold. This is the use of the estimate in the existence argument for surgery. [Perelman, surgery preprint, Lemma 5.2 proof, pp. 11–12](https://arxiv.org/pdf/math/0303109#page=11) · [Kleiner and Lott, pp. 154–156, eqs. (79.14)–(79.20)](https://arxiv.org/pdf/math/0605667v5#page=154)

## 4. What the time weight does in a model (computed)

Take a line with zero curvature and traverse it at speed three for one time unit. The time weight on that interval starts at $`5/4`$ and ends at $`3/4`$ if the comparison’s terminal time is $`25/16`$ and the crossing occurs on $`[0,1]`$. The kinetic cost is exact:
```math
9\int_0^1\sqrt{25/16-t}\,dt
   = 6\big((5/4)^3-(3/4)^3\big)
   = 147/16 \ \ge 27/4 .
```
The last number is the simple lower bound from replacing the weight by its minimum, $`3/4`$. Now put the same crossing up against terminal time one. Its cost is $`9\int_0^1\sqrt{1-t}\,dt=6`$, below $`27/4`$. The failure shows why the minimum weight from the first interval cannot be carried over after removing the time separation. The geometric proof uses a different estimate for a route that crosses the terminal neighborhood in little time.

What remains in the literature is the curvature and distance control that makes the two alternatives exhaustive in an actual flow with surgery. The line calculation can be reproduced without a Ricci-flow simulation.

### Replay

Run the [rational arithmetic](../computations/cap-path-cost.py) with Python’s standard library from the repository root. The first command checks the example. The second tests the false transfer of the lower bound and exits with status 1.

```sh
python -B computations/cap-path-cost.py
python -B computations/cap-path-cost.py --control
```
