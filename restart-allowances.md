# Cycle 14. Allow a small rise at each restart

We tested what happens when two restarts in the width model can each raise the width by a stated amount. Adding those allowances gave the exact final width in the example, and dropping them gave a bound that was too low. This is a calculation about a model, and the cited papers give the estimates used at actual surgeries.

## How the allowances add up

**Computation.** On a smooth stretch of the model, the change in adjusted width $`\Delta u`$ is at most minus four times the coordinate change $`\Delta x`$. Give each step an allowance $`e_i`$, with zero on stretches and a chosen nonnegative number at each restart. The rule becomes $`\Delta u_i\le -4\Delta x_i+e_i`$. Subtract the allowance at each step, apply the [finite comparison](finite-restarts.md) to the resulting changes, and add back the total allowance. The resulting bound is

```math
u_f\le u_0-4(x_f-x_0)+\sum_i e_i.
```

The amount added is the sum of the allowed rises. The same calculation works at any checkpoint by taking the steps up to that point.

## Two restarts you can run

Start at coordinate $`1`$ with width $`2`$. The two restarts occur at $`9/8`$ and $`5/4`$. Each uses its full allowance, first $`1/4`$ and then $`1/8`$. The three stretches each advance the coordinate by $`1/8`$ and reduce the width by $`1/2`$. At the final coordinate $`11/8`$, the original formula gives $`1/2`$ and the allowances add $`3/8`$. The new bound is $`7/8`$, exactly the final width.

Run `python checks/restart-allowances.py` for the five-step example. **Failed attempt.** Run `python checks/restart-allowances.py --negative-control` with the same jumps and both allowances set to zero. The final width still equals $`7/8`$ and exceeds the old bound $`1/2`$. The checker rejects the first restart at step two and exits 1. [Runnable script](checks/restart-allowances.py)

## What geometry supplies

Colding and Minicozzi give the smooth two-sphere sweepout-width comparison and explain why the scalar-curvature lower bound survives surgery when the surgery regions have positive scalar curvature. The slope in this example comes from the rescaling described in the [finite-extinction chapter](finite-extinction.md). [Colding and Minicozzi, equations (1.5) and (1.6) and the discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

For the surviving component in the irreducible setting, Perelman uses a map whose distance distortion can be made arbitrarily small. Kleiner and Lott explain how its distortion bound tends to one as the comparison time approaches the surgery time and how the finite-surgery construction works on bounded time intervals. Morgan and Tian obtain a one-sided inequality at surgery for their loop-and-disk width by comparing with its lower limit from before the cut. The rational allowances in our example are chosen inputs for the adjusted-width calculation. [Perelman, surgery §4.4](https://arxiv.org/pdf/math/0303109#page=8) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, §57.2 and Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
