# Cycle 10. Carry a width bound through any finite sequence

We tested how the shrinking-width model carries its bound across a list of smooth stretches and restarts. A nine-step example reached zero at the same time in two Python calculations, and a planted upward jump showed why checking only the final value can miss a violation. The example checks the arithmetic of the model, and the cited papers supply the estimates for real Ricci flow.

## One rule for both kinds of step

**Computation.** In the [width model](finite-extinction.md), write $`x=(1+t)^{1/4}`$ and let $`u`$ be the adjusted width. A step records two changes, $`\Delta x`$ in the coordinate and $`\Delta u`$ in the width. On a smooth stretch the model loses four units of width per unit of $`x`$. At a permitted restart the coordinate stays fixed and the width can only stay level or drop. Both obey the same rule.

```math
\Delta u\le -4\Delta x.
```

Add the inequalities for the first $`n`$ steps. The coordinate changes on that part of the list add to $`x_n-x_0`$, and the width changes add to $`u_n-u_0`$. The result is a bound at every step, including every restart.

```math
u_n\le u_0-4(x_n-x_0).
```

The first step may start immediately after a restart. An empty list gives equality. Each extra step adds its own local inequality to the bound already accumulated, so the argument has no fixed limit on the number of restarts. For ordered model times, advances are nonnegative. At a restart the advance is zero, so the rule reduces to requiring a nonpositive width change.

## Run a nine-step example

Start at $`x=1`$ with adjusted width $`2`$. Take five smooth stretches and four restarts. The four downward jumps are $`1/16,1/8,1/16,1/8`$ at the coordinates shown below.

| Restart coordinate | Width before | Width after |
| --- | --- | --- |
| $`17/16`$ | $`7/4`$ | $`27/16`$ |
| $`9/8`$ | $`23/16`$ | $`21/16`$ |
| $`19/16`$ | $`17/16`$ | $`1`$ |
| $`5/4`$ | $`3/4`$ | $`5/8`$ |

Run `python checks/finite-restarts.py`. It checks the local rule and the bound after each of the nine steps. The adjusted width reaches zero at $`x=45/32`$, or $`t=3052049/1048576`$. The cumulative bound permits up to $`3/8`$ there. The [Cycle 8 piecewise model](width-restarts.md) independently computes the same zero for the same four restart inputs. [Python script](checks/finite-restarts.py)

**Failed attempt.** Run `python checks/finite-restarts.py --negative-control` to change the second restart from a drop of $`1/8`$ to a rise of $`1/8`$. At the old endpoint the adjusted width is $`1/4`$, still below the bound of $`3/8`$. The local inequality fails at step four, where the coordinate stays fixed and the width rises. The script rejects it at exit 1. An endpoint check alone would accept that history.

## Ricci flow with surgery

For the real sphere-sweepout width, Colding and Minicozzi supply the smooth comparison and explain why the scalar-curvature lower bound survives surgery in the positive-curvature surgery regions. The integrating factor and coefficient in that comparison come from their geometric estimates. [Colding and Minicozzi, Theorem 1.4 and equations (1.5)–(1.6), (1.11), and Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

Across a surgery, Perelman uses comparison with a surviving component in the irreducible case. Kleiner and Lott specify that the length distortion tends to one as the time before surgery approaches it. Their volume estimate gives only finitely many surgeries in a bounded interval, which is what lets a finite comparison be applied on any such interval. [Perelman, surgery §4.4](https://arxiv.org/pdf/math/0303109#page=8) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, §57.2, Remarks 73.5–73.6 and Lemma 73.7](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf)

Morgan and Tian give the one-sided inequality for their loop-and-disk width on a path of components. The new width is bounded by the lower limit from before surgery. The time-dependent integrating factor is continuous and positive, so the one-sided comparison persists after multiplication. The rational model takes that restriction on a restart as an input. [Morgan and Tian, Propositions 15.12 and 18.18 and Claim 18.22](https://arxiv.org/pdf/math/0607607)

[Replay the finite-sequence comparison in Lean.](finite-restarts-lean.md)
