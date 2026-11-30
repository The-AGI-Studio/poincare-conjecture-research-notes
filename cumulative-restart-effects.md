# Cycle 26. Add the effects of small restarts

We tested whether many small changes can leave a lasting gap between two model histories. Adding the individual effects gave an upper bound, but the model gap stayed at least one half as the restart factors approached one. This is an exact calculation about a model, and the geometric estimates for Ricci flow with surgery come from the cited papers.

## Add the individual effects

**Computation.** For a restart multiplier $`m_j\ge 1`$, write $`e_j=1-1/m_j`$ for its fractional effect. Let $`E_j=1-1/P_j`$, where $`P_j`$ is the product through that restart. Then $`0\le e_j<1`$ and # Cycle 26. Add the effects of small restarts

We tested whether many small changes can leave a lasting gap between two model histories. Adding the individual effects gave an upper bound, but the model gap stayed at least one half as the restart factors approached one. This is an exact calculation about a model, and the geometric estimates for Ricci flow with surgery come from the cited papers.

## Add the individual effects

**Computation.** For a restart multiplier $`m_j\ge 1`$, write $`e_j=1-1/m_j`$ for its fractional effect. Let $`E_j=1-1/P_j`$, where $`P_j`$ is the product through that restart. Then $`0\le e_j<1`$ and 0\le E_j<1`$. Multiplying the remaining fractions gives the update

```math
E_j=E_{j-1}+e_j-E_{j-1}e_j.
```

The last term is nonnegative, so the combined effect after $`N`$ restarts is at most their sum. Together with the [endpoint comparison](restart-product-gap.md), if the total decreases sum to $`D`$, this gives

```math
0\le v-b\le D E_N\le D\sum_{j=1}^N e_j.
```

Here the endpoints are taken after all the model steps. The product and the sum count only the restarts. A smooth decrease by itself has multiplier one and adds zero to the sum.

## Replay a family with increasingly small restarts

Start the model at width $`4`$. Apply $`n`$ restarts that each multiply the width by $`1+1/n`$, then subtract one. The unit-factor history ends at $`3`$. In the adjusted history the final decrease counts as $`1/(1+1/n)^n`$, so the gap equals the combined fractional effect. The elementary inequality

```math
(1+1/n)^k\ge 1+k/n
```

follows by induction. Multiplying its right side by $`1+1/n`$ gives $`1+(k+1)/n+k/n^2`$. Taking $`k=n\ge 1`$ shows the product is at least two. Thus the endpoint gap is at least one half throughout the family.

| Restarts | Each multiplier | Gap | Sum of individual effects |
| --- | --- | --- | --- |
| 1 | $`2`$ | $`1/2`$ | $`1/2`$ |
| 2 | $`3/2`$ | $`5/9`$ | $`2/3`$ |
| 4 | $`5/4`$ | $`369/625`$ | $`4/5`$ |
| 8 | $`9/8`$ | $`26269505/43046721`$ | $`8/9`$ |

Run `python checks/cumulative-restart-effects.py` to compare the calculation with the model replay. **Failed attempt.** With `--negative-control`, the script tries the proposed bound of $`1/n`$ at eight restarts. The gap is greater than $`1/8`$, and the control exits 1. [Runnable model](checks/cumulative-restart-effects.py)

## Where the geometric estimates come from

Colding and Minicozzi derive the smooth integrating-factor estimate for sweepout width and describe how it survives surgery in the irreducible case. Perelman supplies the comparison with the surviving component in that case. Kleiner and Lott give the distance-expansion bound that tends to one as the source time approaches the surgery time. Morgan and Tian give the one-sided surgery-time bound for loop-and-disk width. The family above varies the factors and the number of restarts as inputs to the model. [Colding and Minicozzi, (1.5)–(1.6) and Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, finite extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
