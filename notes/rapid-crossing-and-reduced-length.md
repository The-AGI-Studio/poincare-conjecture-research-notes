# Why a rapid crossing costs more in reduced length

We compared the cost of crossing the same distance in one unit of time and in one quarter of that time. The model cost doubled in the shorter crossing, even though the weight goes to zero at the end in both cases. The calculation explains the time dependence of one estimate in Ricci flow with surgery.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## 1. A lower bound when the weight vanishes

Let $`\gamma(t)`$ reach its destination at time $`t_0`$. Write $`a<t_0`$ for the start and $`T=t_0-a`$ for the time available. Let $`v(t)\ge0`$ denote its speed and $`D=\int_a^{t_0}v(t)\,dt`$ its travelled length. In a changing metric, speed is measured in the metric at each time. The kinetic part of the path cost is
```math
E=\int_a^{t_0}\sqrt{t_0-t}\,v(t)^2\,dt.
```

For a stopping time $`b<t_0`$, write the speed as the product of $`(t_0-t)^{1/4}v(t)`$ and $`(t_0-t)^{-1/4}`$. Cauchy–Schwarz says that
```math
\left(\int_a^b v(t)\,dt\right)^2
 \le
 \left(\int_a^b\sqrt{t_0-t}\,v(t)^2\,dt\right)
 \left(\int_a^b(t_0-t)^{-1/2}\,dt\right).
```
The last integral is $`2(\sqrt T-\sqrt{t_0-b})`$. It stays finite as $`b`$ increases to $`t_0`$, even though its integrand diverges there. Taking the limit of the nonnegative integrals gives
```math
E\ \ge\ \frac{D^2}{2\sqrt T}.
```
If the kinetic cost is infinite the inequality already holds. For fixed positive $`D`$, using a quarter of the time doubles the bound. This is the weighted Cauchy–Schwarz step in Kleiner and Lott’s equation (79.8). [Kleiner and Lott, arXiv v5, p. 153](https://arxiv.org/pdf/math/0605667v5#page=153)

## 2. An exact crossing on a line

Use a flat line, distance three and constant speed $`3/T`$. The kinetic cost in this model is
```math
\frac{9}{T^2}\int_0^T\sqrt{T-t}\,dt
  = \frac{6}{\sqrt T}.
```

| Time available | Cauchy–Schwarz lower bound | Constant-speed cost |
| --- | --- | --- |
| One | 9/2 | 6 |
| One quarter | 9 | 12 |

The false rule that these two crossings have the same cost fails on the values 6 and 12. The endpoint weight is zero in both rows, and the reciprocal integral is what controls the lower bound.

The lower bound is sharp in the line model if finite weighted energy is allowed. Equality in the product estimate calls for $`v(t)=D/(2\sqrt T\sqrt{t_0-t})`$. Integrating gives travelled length $`D`$ and cost $`D^2/(2\sqrt T)`$. This path has unbounded speed at the endpoint. For a piecewise smooth approximation, set the speed to zero when $`\sqrt{t_0-t}<\varepsilon`$, and replace the factor $`2\sqrt T`$ in the speed by $`2(\sqrt T-\varepsilon)`$ on the earlier part. The length stays $`D`$ and the cost becomes $`D^2/(2(\sqrt T-\varepsilon))`$, which tends to the same bound.

## 3. Where the Ricci-flow estimate uses it

Perelman’s Lemma 5.3 fixes a neighborhood of controlled curvature about the final point. To get a prescribed positive-part path-cost threshold, the proof separates routes that leave this neighborhood within a short final interval from routes that stay in it throughout that interval. The [fresh-cap note](path-cost-near-a-surgery-cap.md) follows both alternatives. [Perelman, surgery preprint, Lemma 5.3, p. 12](https://arxiv.org/pdf/math/0303109#page=12)

In the rapid-exit case Kleiner and Lott control length distortion under the bound $`|\mathrm{Rm}|\le r_0^{-2}`$. That is the geometric input ensuring the route travels a definite multiple of the terminal ball radius $`r_0`$. Equation (79.8) then bounds the kinetic cost below by $`r_0^2/(100\sqrt{\Delta t})`$ for exit in the last $`\Delta t`$. Choosing $`\Delta t`$ small enough makes this exceed the prescribed threshold. The same lower bound holds for the positive-part cost because the remaining integrand is nonnegative. The line calculation above derives the time dependence. The changing-metric length estimate and the comparison near the cap remain cited. [Kleiner and Lott, §27, pp. 50–52](https://arxiv.org/pdf/math/0605667v5#page=50) · [Lemma 79.3 and equation (79.8), p. 153](https://arxiv.org/pdf/math/0605667v5#page=153)

### Replay the arithmetic

Run the [rational calculation](../computations/rapid-crossing.py) from the repository root. The second command rejects equal cost for the two durations and exits with status 1.

```sh
python -B computations/rapid-crossing.py
python -B computations/rapid-crossing.py --control
```
