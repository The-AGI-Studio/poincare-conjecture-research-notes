# Cycle 13. Check the five-step comparison in Lean

We asked Lean to recover the old two-restart rule from the rule for a list of any length. The check covers five steps, including the two restarts, and catches a rise that would put the final width above the bound. This is a check of the width model’s arithmetic, and the geometric facts about real surgery enter through the cited papers. [Worked calculation and geometric sources](two-restart-comparison.md)

## Recover the same statement

**Computation.** Take the five local comparisons from the earlier two-restart declaration. Express each as a difference, then use the finite-list induction to add those differences. The three changes along stretches add to the final coordinate minus the starting coordinate. The five width changes add to the final width minus the starting width. That gives

```math
u_f\le u_0-4(x_f-x_0).
```

The general comparison in this file keeps the local width inequalities and accepts signed coordinate changes. The earlier two-restart declaration likewise allows both increasing and decreasing coordinates. The stronger condition used for chronological examples remains available through `Admissible`, which additionally requires nonnegative coordinate changes. [Earlier Lean declaration](lean/width.lean) · [Finite-list Lean file](lean/finite-restarts.lean)

## Worked input and failed attempt

Write the coordinates and widths in units of one eighth. The model starts at coordinate `8` and width `16`, restarts at coordinates `9` and `10`, and ends at coordinate `11` and width `0`. The before-and-after restart widths are `12` and `10`, then `6` and `4`. Lean checks the resulting comparison, whose upper bound is four eighths.

**Failed attempt.** The same calculation with the faulty upward restart gives final width ten eighths. The file requires Lean to reject an attempt at the inequality that puts ten eighths at or below four eighths, then checks its negation.

## Replay

```sh
lean lean/finite-restarts.lean
```

Use the pinned Lean 4.8.0 release. Lean reports `propext` as the sole dependency of `finite_change_bound_of_local_bounds`, `two_restart_bound_via_finite` and `worked_two_restart_case`. It reports no axiom dependencies for `two_restart_false_variant_rejected`. The earlier declaration with the same premises and conclusion lists `propext`, `Classical.choice` and `Quot.sound`. The file adds no axioms. [Setup and replay for every Lean file](lean-replay.md#replay-every-lean-file)
