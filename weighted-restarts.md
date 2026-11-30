# Cycle 20. Weight each decrease by the restarts that follow it

We tested how to calculate the final width in a model with any finite list of decreases and restarts. The formula matched a seven-step replay when each decrease was weighted by the restart multipliers that followed it. This is exact arithmetic for a model, and the cited papers give the estimates used in Ricci flow with surgery.

## Follow one decrease through the remaining steps

**Computation.** At step $`j`$, multiply the current width by $`m_j`$ and subtract $`d_j`$. A step that only subtracts uses multiplier one. A restart that only multiplies uses decrease zero. The start is $`u_0`$. For a finite list of $`n`$ steps, expansion gives

```math
u_n = u_0\prod_{k=1}^{n} m_k - \sum_{j=1}^{n} d_j\prod_{k=j+1}^{n}m_k.
```

The initial width goes through every multiplier. A decrease goes through only the multipliers still to come, and the last decrease has weight one. The empty product is one and the empty sum is zero. To see why the rule continues when another step is added, multiply every existing term by its new factor and then subtract the new decrease. When the supplied step relations are inequalities, the expression is an upper bound as long as the multipliers are nonnegative. [The earlier two-restart example](ordered-restarts.md)

## A seven-step calculation you can run

Start at width $`4`$. Apply the four decreases below with the three multipliers $`5/4`$, $`3/2`$ and $`4/3`$ interleaved in that order. Their product is $`5/2`$, so the initial-width term is $`10`$.

| Decrease | Product of the later multipliers | Contribution subtracted at the endpoint |
| --- | --- | --- |
| $`1/2`$ | $`5/2`$ | $`5/4`$ |
| $`1/3`$ | $`2`$ | $`2/3`$ |
| $`1/4`$ | $`4/3`$ | $`1/3`$ |
| $`1/5`$ | $`1`$ | $`1/5`$ |

The weighted decreases sum to $`49/20`$. The formula and the forward replay give $`151/20`$. Run `python checks/weighted-restarts.py` to compare them. **Failed attempt.** Run the command with `--negative-control` to give each decrease weight one. This gives $`523/60`$, which exceeds the actual endpoint by $`7/6`$. The control rejects the claim that these values are equal. [Runnable example](checks/weighted-restarts.py)

## Geometry behind the model inputs

Colding and Minicozzi give the smooth sweepout-width inequality and the integrating factor that motivates the decrease in a rescaled coordinate. Perelman and Kleiner and Lott give the near-distance-preserving comparison at surgery in the irreducible setting. Morgan and Tian derive a one-sided comparison at surgery for their loop-and-disk width. The rational multipliers above are chosen to illustrate the effect of the ordered arithmetic on the width model. [Colding and Minicozzi, equations (1.5)–(1.6)](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
