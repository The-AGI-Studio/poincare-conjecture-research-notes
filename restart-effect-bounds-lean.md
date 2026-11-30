# Cycle 29. Check both bounds on the combined restart effect in Lean

We asked Lean to check how the sum of the individual effects sets a floor for their combined effect in the width model. Lean accepted the product comparison, matched the four exact examples, and rejected using the sum itself as the floor. The checks concern the model’s arithmetic, and the cited papers supply the geometric estimates for Ricci flow with surgery.

## What Lean checks

**Computation.** Choose a positive integer scale $`s`$ for a finite rational history. Let $`x`$ be the integer for the excess of a multiplier above one, and $`a`$ the integer for its fractional effect, both in units of $`1/s`$. The multiplier is $`(s+x)/s`$, so the scaled effect satisfies

```math
a(s+x)=xs.
```

Lean checks that $`a\le x`$ and then checks by induction that the product of the multipliers is at least one plus the sum of their fractional effects, in cross-multiplied form.

For the step from the product to the effect, write the product as $`p/q`$ and the sum as $`A/s`$, with positive denominators and a positive product. The file checks that

```math
(s+A)q\le sp\quad\Longrightarrow\quad Ap\le(p-q)(s+A).
```

The right inequality is the floor from Cycle 28 after multiplication by the positive denominators. The upper bound was checked in [Cycle 27](cumulative-restart-effects-lean.md).

The rational replay checks the four pairs of sums and effects from Cycle 28, then checks both bounds on all four. The eight-restart effect is $`37169836179969/318644812890625`$, between $`8/73`$ and $`8/65`$. The [Python example](checks/restart-effect-bounds.py) separately replays the forward width histories. The argument that the family tends to zero is given in the [model chapter](restart-effect-bounds.md), alongside the sources for the geometric estimates. [Lean source](lean/restart-effect-bounds.lean)

**Failed attempt.** The file requires Lean to reject the proposal that $`8/65`$ is a floor for the eight-restart example. It then checks that the effect is strictly smaller. To exercise the guard, replace its proposal with the true comparison. The command should then fail at the guard.

## Replay

From the repository root with Lean 4.8.0, run the following command.

```sh
lean lean/restart-effect-bounds.lean
```

Lean reports no axiom dependencies for `scaled_excess_bound`, exactly `[propext, Quot.sound, Classical.choice]` for `scaled_product_lower`, and exactly `[propext]` for each of the other four declarations. The file introduces no axioms. [Pinned toolchain and replay commands](lean-replay.md)
