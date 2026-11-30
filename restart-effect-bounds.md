# Cycle 28. Bound the combined restart effect between two numbers

We tested whether the sum of the individual restart effects gives both a floor and a ceiling for their combined effect in the width model. It did, and both the sum and the combined effect fell toward zero in a family with more and smaller restarts. This is a result about a model, and the cited papers supply the geometric estimates for Ricci flow with surgery.

## Use the same sum for both bounds

**Computation.** Let the restart multipliers be $`m_j\ge 1`$. Write $`e_j=1-1/m_j`$ for each fractional effect, $`S=\sum_j e_j`$ for their sum, and $`P=\prod_j m_j`$ for the product of the multipliers. The combined effect is $`E=1-1/P`$. [Previous upper bound](cumulative-restart-effects.md)

Each multiplier satisfies $`m_j-1\ge e_j`$. Multiplying the expressions $`1+(m_j-1)`$ gives one, the sum of the excesses, and nonnegative terms involving two or more excesses. It follows that $`P\ge 1+S`$. Taking reciprocals gives the lower bound, and Cycle 26 supplies the upper bound.

```math
\frac{S}{1+S}\le E\le S.
```

The inequalities apply to the combined product effect. If the entire decrease is a single subtraction of one after the last restart, as in the example below, the model’s adjusted endpoint gap equals this effect. If decreases occur earlier, the endpoint calculation uses the products at those earlier steps. [Endpoint comparison](restart-product-gap.md)

## Replay a family whose gap tends to zero

Start at width $`4`$, apply $`n\ge1`$ restarts with multiplier $`1+1/n^2`$, and subtract one after the last restart. The unit-factor history ends at $`3`$. Each effect is $`1/(n^2+1)`$, so the sum is $`n/(n^2+1)\lt 1/n`$. The bounds force the combined effect, and therefore the endpoint gap in this arrangement, to approach zero.

| Restarts | Floor from the sum | Combined effect | Ceiling from the sum |
| --- | --- | --- | --- |
| 1 | $`1/3`$ | $`1/2`$ | $`1/2`$ |
| 2 | $`2/7`$ | $`9/25`$ | $`2/5`$ |
| 4 | $`4/21`$ | $`17985/83521`$ | $`4/17`$ |
| 8 | $`8/73`$ | $`37169836179969/318644812890625`$ | $`8/65`$ |

Run `python checks/restart-effect-bounds.py`. The script compares the product calculation with the forward model and checks both bounds using exact fractions. **Failed attempt.** Add `--negative-control` to try the unadjusted sum as a floor. At eight restarts the gap is strictly below $`8/65`$, and the control exits 1. [Runnable model](checks/restart-effect-bounds.py)

## Where the geometric estimates come from

Colding and Minicozzi derive the sweepout-width estimate on smooth intervals and discuss its use across surgery in the irreducible case. Perelman supplies the comparison map to the surviving component in that case. Kleiner and Lott give its distance-expansion bound that tends to one as the presurgery time approaches surgery. Morgan and Tian give a one-sided surgery-time bound for loop-and-disk width. The specific products and bounds above concern the model’s supplied factors. [Colding and Minicozzi, (1.5)–(1.6) and Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, finite extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
