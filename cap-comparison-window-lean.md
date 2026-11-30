# Cycle 38. Check the cap model’s length and time scales in Lean

We asked Lean what happens to the radius and time window of a model cap when the neck scale is cut in half. It accepted that the radius halves and the time window falls to a quarter, and rejected halving the time. Lean checked the arithmetic of the model, while the cited cap estimate supplies the geometric comparison for a real flow.

## Scale the model

In [Cycle 37](cap-comparison-and-continuation.md) the model radius is $`Ah`$ and the model time window is $`\theta h^2`$, where $`h`$ is the cutoff scale. Lean checks the symbolic multiplication identities over the integers and evaluates the worked example over the rational numbers. In the identities, a multiplier $`k`$ on the scale multiplies length by $`k`$ and time by $`k^2`$.

| Cutoff scale | Model radius | Time window | Time divided by the square of the cutoff scale |
| --- | ---: | ---: | ---: |
| $`1/4`$ | $`1`$ | $`3/64`$ | $`3/4`$ |
| $`1/8`$ | $`1/2`$ | $`3/256`$ | $`3/4`$ |

**Failed attempt.** Halving the first time window gives $`3/128`$. At the smaller cutoff it normalizes to $`3/2`$. Lean rejects the proposed equality between that time and the model window $`3/256`$. The clean file checks the inequality and uses `fail_if_success` to test the false equality. Changing the final inequality into the false equality was also rejected in a separate run.

**Cited geometry.** In the actual flow, the small cutoff tolerance and the geometric assumptions give closeness to the standard evolving cap in the stated window, with an alternative in which another surgery removes the comparison region. The integer identities and rational values supply no closeness estimate or existence result. [Perelman, Lemma 4.5, pp. 9–10](https://arxiv.org/pdf/math/0303109#page=9) · [Kleiner and Lott, Lemma 74.1, pp. 142–144](https://arxiv.org/pdf/math/0605667#page=142)

## Replay

From the repository root run `lean lean/cap-comparison-window.lean` with Lean 4.8.0. [Lean file](lean/cap-comparison-window.lean) · [Toolchain and replay guide](lean-replay.md)

| Declarations | Exact axiom list |
| --- | --- |
| `length_rescaling`, `time_rescaling` | `[propext, Quot.sound, Classical.choice]` |
| `worked_radii`, `worked_windows`, `normalization`, `linear_time_rejected` | `[propext]` |

The file declares no axioms of its own.
