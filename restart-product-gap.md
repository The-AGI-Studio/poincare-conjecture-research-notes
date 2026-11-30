# Cycle 24. Several small restart factors can add up

We tested how far the model’s endpoint moves when the same small increase is applied at three restarts. The combined effect exceeded the bound based on the largest individual factor, and a bound based on their product held. This is a comparison between two model histories, and the cited papers supply the estimates for the real flow.

## Compare two histories with the same decreases

**Computation.** Start both histories at the same width and subtract the same amounts at the same steps. In one history every restart factor is one. In the other history every factor is at least one. From the [previous calculation](normalized-restarts.md), the adjusted history divides each decrease $`d_j`$ by the product $`P_j`$ of the factors through that step. The unit-factor history subtracts the full amount. The difference between the two adjusted endpoints is therefore

```math
v_N-b_N=\sum_{j=1}^{N}d_j\left(1-\frac{1}{P_j}\right).
```

Here $`b_N`$ is the endpoint of the unit-factor history. The running products lie between one and the final product $`P_N`$. Each decrease is nonnegative, so each term lies between zero and $`d_j(1-1/P_N)`$. Writing $`D`$ for the sum of the decreases gives

```math
0\le v_N-b_N\le D\left(1-\frac{1}{P_N}\right).
```

The bound uses the product of the factors over the whole history. The largest factor alone can miss the contributions of the earlier restarts.

## Replay the six steps

Start at width $`4`$. Apply a factor of $`11/10`$ before each of three decreases, which are $`1/4`$, $`1/3`$ and $`1/2`$. The running products at the decreases are $`11/10`$, $`121/100`$ and $`1331/1000`$.

| Quantity | Exact value |
| --- | --- |
| Unit-factor endpoint | $`35/12`$ |
| Adjusted endpoint | $`24929/7986`$ |
| Difference | $`1091/5324`$ |
| Upper bound from the final product | $`4303/15972`$ |
| Proposed upper bound from the largest factor | $`13/132`$ |

Run `python checks/restart-product-gap.py`. **Failed attempt.** Add `--negative-control` to try the bound from the largest factor. The script checks that the actual difference exceeds this bound and exits 1. [Runnable model](checks/restart-product-gap.py)

## Where the geometric estimates come from

Colding and Minicozzi derive an integrating-factor estimate for sweepout width and give the comparison across surgery in the irreducible case in their discussion of Corollary 1.7. Perelman gives the comparison map to the surviving component in the irreducible case. Kleiner and Lott explain why the upper bound for its distance expansion approaches one when the source time approaches surgery. Morgan and Tian derive a one-sided surgery-time bound for loop-and-disk width. The calculation above supplies its own three factors and compares their accumulated effect on an arithmetic model. [Colding and Minicozzi, equations (1.5)–(1.6) and Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, finite extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
