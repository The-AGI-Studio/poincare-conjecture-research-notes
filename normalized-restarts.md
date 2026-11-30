# Cycle 22. Divide the width by the running restart product

We tested whether dividing the model width by the running product of the restart multipliers removes the jumps at restarts. The three jumps disappeared from the normalized history, and a zero multiplier made the required division undefined. This is a calculation about the width model, and the cited papers give the estimates used in Ricci flow with surgery.

## Absorb the multipliers into the unit of width

**Computation.** After step $`j`$, let $`P_j`$ be the product of the first $`j`$ multipliers, starting with $`P_0=1`$. Write $`v_j=u_j/P_j`$ for the normalized width. With positive multipliers the products are positive. Applying the update $`u_j=m_j u_{j-1}-d_j`$ and using $`P_j=m_jP_{j-1}`$ gives

```math
v_j=v_{j-1}-\frac{d_j}{P_j}.
```

At a restart with no subtraction, the normalized width stays the same. On a stretch with a decrease, the amount subtracted in the new units is the ordinary decrease divided by the current product. If the original update is an upper bound, division by the positive product keeps the inequality in the same direction. Multiplying the final normalized width by the final product recovers the [weighted endpoint](weighted-restarts.md).

## Replay the seven steps

Start at width $`4`$. Use the same steps and positive factors as Cycle 20. The running product and the normalized width after every step are shown here.

| Step | Running product | Normalized width |
| --- | --- | --- |
| Start | $`1`$ | $`4`$ |
| Decrease by $`1/2`$ | $`1`$ | $`7/2`$ |
| Restart by factor $`5/4`$ | $`5/4`$ | $`7/2`$ |
| Decrease by $`1/3`$ | $`5/4`$ | $`97/30`$ |
| Restart by factor $`3/2`$ | $`15/8`$ | $`97/30`$ |
| Decrease by $`1/4`$ | $`15/8`$ | $`31/10`$ |
| Restart by factor $`4/3`$ | $`5/2`$ | $`31/10`$ |
| Decrease by $`1/5`$ | $`5/2`$ | $`151/50`$ |

The decreases in the new units are $`1/2`$, $`4/15`$, $`2/15`$ and $`2/25`$. The check multiplies $`151/50`$ by $`5/2`$ and recovers $`151/20`$. Run `python checks/normalized-restarts.py` to replay the calculation. **Failed attempt.** Run the same command with `--negative-control` to make the first restart multiply by zero. The raw width and the product at step two are both zero. The script rejects the proposed quotient $`0/0`$ and exits 1. [Runnable example](checks/normalized-restarts.py)

## How this relates to surgery

Colding and Minicozzi obtain the smooth sweepout-width inequality and its integrating-factor estimate. Those motivate the smooth decrease in this model. Perelman supplies the comparison with the surviving component in the irreducible case, and Kleiner and Lott describe the distance expansion bound tending to one at the surgery time. Morgan and Tian derive a one-sided comparison for loop-and-disk width at surgery. The normalization here acts on the supplied factors in a finite toy history. [Colding and Minicozzi, equations (1.5)–(1.6)](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
