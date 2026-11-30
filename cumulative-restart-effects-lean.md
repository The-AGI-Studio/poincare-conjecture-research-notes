# Cycle 27. Check cumulative restart effects in Lean

We asked Lean to check how the effects of many small restarts add up in the width model. Lean accepted the bound from their sum, checked why the worked family keeps a gap of at least one half, and rejected the proposed bound of one eighth at eight restarts. The check covers the model’s arithmetic, and the geometric estimates for Ricci flow with surgery remain cited in the previous chapter.

## What Lean checks

**Computation.** The first two declarations check the update and the finite-list bound using integers. For a finite rational history, use a common positive scale $`s`$ to express the individual and cumulative effects as integers. Write $`b`$ for the preceding accumulated effect, $`e`$ for the individual effect and $`a`$ for the accumulated effect after the restart, all in those scaled units. The equation from Cycle 26 becomes

```math
as=(b+e)s-be.
```

When $`b,e\ge0`$, the product being subtracted is nonnegative. Lean checks $`a\le b+e`$ and then checks by induction that the final effect is at most the starting effect plus the sum of the individual effects.

For the family of $`n\ge1`$ restarts with multiplier $`1+1/n`$, the file checks the integer comparison underlying the growth of the product. It verifies both inequalities below, where $`k\ge0`$.

```math
(n+k)n^k\le n(n+1)^k,\qquad 2n^n\le(n+1)^n.
```

Dividing the second inequality by the positive denominator $`n^n`$ gives a product of at least two. The [model chapter](cumulative-restart-effects.md) explains how the single final decrease turns this into a gap of at least one half. Lean checks the integer inequalities for all eligible counts, and its rational replay checks the gaps $`1/2`$, $`5/9`$, $`369/625`$ and $`26269505/43046721`$.

**Failed attempt.** For eight restarts, the file requires Lean to reject the proposed bound of $`1/8`$ before checking that the gap exceeds it. Substituting the true comparison inside the rejection guard makes the file fail as expected. The separate Python script also runs the forward width calculation and checks the exact sums of effects. The geometric comparisons remain the work of the authors cited in Cycle 26. [Lean source](lean/cumulative-restart-effects.lean) · [Runnable Python model](checks/cumulative-restart-effects.py)

## Replay

From the repository root with Lean 4.8.0, run the following command.

```sh
lean lean/cumulative-restart-effects.lean
```

Each of the seven declarations reports exactly `[propext]`. The file introduces no axioms. [Pinned toolchain and replay commands](lean-replay.md)
