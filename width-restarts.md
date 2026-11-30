# Chapter 5 continued. Carry the width bound through restarts

We tested what happens when a shrinking-width model has to restart one or more times. Across three exact examples, downward jumps brought the model’s zero forward, while an upward jump left positive width at the old deadline. This checks how to keep the comparison across restarts, with the estimates for real Ricci flow supplied by the cited papers.

## Add the changes

**Computation.** In the [Cycle 6 example](finite-extinction.md), the change of variable $`x=(1+t)^{1/4}`$ makes the adjusted width $`u`$ fall by four units per unit of $`x`$. Start with $`u(1)=2`$. A restart at $`x_j`$ has a left value $`u(x_j^-)`$ and a new value $`u(x_j^+)`$. Write its signed change as $`\Delta_j=u(x_j^+)-u(x_j^-)`$.

Add the continuous changes from each stretch and the changes at the restarts. The total lengths of the smooth stretches add up to $`x-1`$. Using the value after a restart when $`x=x_j`$, the comparison is

```math
u(x)\le 2-4(x-1)+\sum_{x_j\le x}\Delta_j.
```

The worked model uses equality on each smooth stretch. If all restart changes satisfy $`\Delta_j\le0`$, the right side is at most $`6-4x`$. For as long as $`u(x)>0`$ is required, this excludes any continuation beyond the comparison deadline $`x=3/2`$, or $`t=65/16`$. A downward jump can make the line cross zero sooner.

## Run three restart cases

The script uses fractions. In the single-restart case, the width has fallen to $`1`$ by $`x=5/4`$. Restarting at $`3/4`$ leaves another $`3/16`$ of $`x`$ before the width reaches zero. In the two-restart case, the first drop is at $`9/8`$ and the second is at $`5/4`$. Both drops are by $`1/4`$. Run `python checks/width-restarts.py`. [Runnable example](checks/width-restarts.py)

| Restarts | Zero in the new coordinate | Model time |
| --- | --- | --- |
| None | $`3/2`$ | $`65/16`$ |
| One downward jump | $`23/16`$ | $`214305/65536`$ |
| Two downward jumps | $`11/8`$ | $`10545/4096`$ |

**Failed attempt.** Run `python checks/width-restarts.py --negative-control` to make the restart at $`x=5/4`$ raise the width from $`1`$ to $`2`$. Smooth decay still has slope $`-4`$, yet the model has width $`1`$ at the old zero. The checker rejects the upward jump and exits 1.

## Where the geometric estimates enter

Colding and Minicozzi supply the smooth width comparison for sphere sweepouts, including the negative term from Gauss–Bonnet and the scalar-curvature contribution. They also explain why the scalar-curvature lower bound persists at surgery: the surgery regions have positive scalar curvature. The constants in their comparison come from those estimates. The rational slope in the script comes from the simplified model. [Colding and Minicozzi, Theorem 1.4, equations (1.5)–(1.6) and (1.11), and discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

In the irreducible-component argument, Perelman’s comparison identifies a surviving component across surgery with length distortion that can be made arbitrarily small above one. Kleiner and Lott describe the maps with distortion tending to one as the pre-surgery time approaches the cut, and their surgery volume estimate gives finitely many cuts on bounded intervals. These are the inputs for carrying the estimate forward stretch by stretch. [Perelman, surgery §4.4](https://arxiv.org/pdf/math/0303109#page=8) · [Perelman, finite extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, §57.2, Remarks 73.5–73.6 and Lemma 73.7](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf)

Morgan and Tian state the corresponding one-sided comparison directly for their loop-and-disk width along a surviving component. At the surgery time the new width is bounded by the lower limit of the widths before surgery. Multiplying both sides by the continuous positive integrating factor keeps that inequality. The model represents this condition by a signed restart change. The geometric width, the comparison maps and the tracking of a nontrivial class belong to the cited argument. [Morgan and Tian, Propositions 15.12 and 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)

[Replay the width model and the two-restart comparison in Lean.](width-lean.md)

[Carry the comparison through any finite sequence.](finite-restarts.md)
