# Cycle 12. Read two restarts as five steps

We tested whether two restarts in the width model fit the same comparison as a longer list of steps. The two calculations agreed in a five-step example, and reversing the first drop made the final width exceed the bound. The example checks arithmetic for a model, with the estimates for real Ricci flow supplied by the cited papers.

## Recover the earlier comparison

**Computation.** The [finite comparison](finite-restarts.md) adds a local inequality at each step. For two restarts, take three changes along smooth stretches and two changes at fixed coordinates. Write $`u_{j,-}`$ and $`u_{j,+}`$ for the widths immediately before and after restart $`j`$, and $`u_f`$ for the final width.

| Step | Change in coordinate | Change in adjusted width |
| --- | --- | --- |
| First stretch | $`x_1-x_0`$ | $`u_{1,-}-u_0`$ |
| First restart | $`0`$ | $`u_{1,+}-u_{1,-}`$ |
| Second stretch | $`x_2-x_1`$ | $`u_{2,-}-u_{1,+}`$ |
| Second restart | $`0`$ | $`u_{2,+}-u_{2,-}`$ |
| Final stretch | $`x_f-x_2`$ | $`u_f-u_{2,+}`$ |

Each row has width change at most minus four times its coordinate change. Summing the five inequalities cancels every intermediate value and gives the earlier two-restart bound.

```math
u_f\le u_0-4(x_f-x_0).
```

This cancellation uses the five local inequalities. The earlier Lean statement expresses those same inequalities directly in terms of widths before and after each step. The model’s chronology supplies ordered coordinates, while the algebraic cancellation also works for signed coordinate changes subject to the same five inequalities. [Earlier Lean statement](lean/width.lean)

## Run the same case two ways

Start at $`x_0=1`$ with width $`2`$. Use two downward jumps of $`1/4`$ at $`x_1=9/8`$ and $`x_2=5/4`$. The older piecewise model and the finite-list calculation both reach zero at $`x_f=11/8`$, which is $`t=10545/4096`$. The upper bound there is $`1/2`$. Run `python checks/two-restart-comparison.py` to replay both calculations. [Runnable example](checks/two-restart-comparison.py)

**Failed attempt.** Run `python checks/two-restart-comparison.py --negative-control` to replace the first drop by a rise of $`1`$. At the old endpoint the adjusted width becomes $`5/4`$, above the bound of $`1/2`$. The checker rejects the first restart at step two and exits 1.

## Where the model gets its rules

Colding and Minicozzi derive the smooth comparison for sphere sweepouts and explain why the scalar-curvature lower bound persists in the positive-curvature surgery regions. Perelman supplies the comparison with a surviving component in the irreducible case. Kleiner and Lott give the limiting distortion estimate for those maps and explain why only finitely many cuts occur on bounded intervals. [Colding and Minicozzi, equations (1.5)–(1.6) and discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) · [Perelman, surgery §4.4](https://arxiv.org/pdf/math/0303109#page=8) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, §57.2 and Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf)

Morgan and Tian state a one-sided width comparison for their loop-and-disk argument. The new width is bounded by the lower limit from before surgery. The finite calculation illustrates the bookkeeping after a one-sided comparison of that form has been supplied. [Morgan and Tian, Proposition 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)
