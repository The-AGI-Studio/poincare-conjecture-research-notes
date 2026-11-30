# Cycle 18. Keep width decreases and restarts in order

We tested whether a smooth decrease can trade places with a restart multiplier in the width model. Swapping just those two steps made the final width larger by $`81/200`$. This is an exact calculation for a model, and the cited papers supply the estimates used at actual Ricci-flow surgeries.

## Why the order matters

**Computation.** Write $`u`$ for adjusted width in the model. A smooth stretch subtracts a specified amount $`d`$, and a restart multiplies by a specified factor $`m`$. Applying the smooth stretch first gives $`m(u-d)`$. Applying the restart first gives $`mu-d`$. The second order exceeds the first by $`(m-1)d`$. A later restart with factor $`n`$ multiplies that difference by $`n`$.

With three decreases and two restarts in their prescribed order, expanding the five updates gives the final width

```math
u_f=m_2m_1u_0-m_2m_1d_1-m_2d_2-d_3.
```

The first decrease is multiplied by both restart factors, the second by only the later factor, and the last by neither. If the updates supply upper bounds on the corresponding steps, the same expression bounds the endpoint because all the listed update maps preserve order when the restart factors are nonnegative.

## Two orders you can run

Use the earlier [area comparison](area-distortion.md) to choose the two restart multipliers $`25/16`$ and $`36/25`$. Start at width $`2`$ and use three equal decreases of $`1/2`$. They represent three stretches of length $`1/8`$ in the rescaled coordinate of the [finite-width model](finite-restarts.md). The two histories use the same amounts and differ only in the order of the first two updates.

| Step | Prescribed operation and width | Swapped operation and width |
| --- | --- | --- |
| 1 | Subtract, $`3/2`$ | Multiply, $`25/8`$ |
| 2 | Multiply, $`75/32`$ | Subtract, $`21/8`$ |
| 3 | Subtract, $`59/32`$ | Subtract, $`17/8`$ |
| 4 | Multiply, $`531/200`$ | Multiply, $`153/50`$ |
| 5 | Subtract, $`431/200`$ | Subtract, $`64/25`$ |

Run `python checks/ordered-restarts.py` to replay both histories and the expanded formula. **Failed attempt.** Run `python checks/ordered-restarts.py --negative-control` to challenge the claim that the two endpoint widths are equal. Their difference is $`81/200`$ and the script exits 1. [Runnable example](checks/ordered-restarts.py)

## Where the two update rules come from

Colding and Minicozzi derive the smooth sweepout-width inequality and its integrating-factor comparison. They also explain how the scalar-curvature lower bound persists across the positive-curvature surgery regions. Those statements motivate the linear decrease in the rescaled coordinate. [Colding and Minicozzi, equations (1.5)–(1.6) and the discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

Perelman constructs an almost distance-nonincreasing map for the surviving component in the irreducible case. Kleiner and Lott describe comparison maps with Lipschitz bounds tending to one as the comparison time approaches the surgery time. The [Cycle 16 calculation](area-distortion.md) explains the squared factor for two-dimensional area. Morgan and Tian use a near-distance-preserving comparison to obtain a one-sided bound on loop-and-disk width at surgery. The two rational factors above are fixed inputs chosen to exhibit the arithmetic of ordering. [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
