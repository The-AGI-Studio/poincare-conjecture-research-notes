# Cycle 11. Check the finite restart bound in Lean

We asked Lean to check the width bound for a model with any finite number of steps. Lean accepted the induction, matched the nine-step example, and rejected the version that would permit an upward restart. The check concerns the model’s bookkeeping, and the cited geometric argument supplies the comparison at an actual surgery. [Finite-sequence example and geometric sources](finite-restarts.md)

## What the induction checks

**Computation.** For finitely many rational inputs, put every coordinate and width value over one positive denominator. Each step is then a pair of integer changes. The coordinate change is nonnegative, and the rule for adjusting the width becomes

```math
\Delta u\le -4\Delta x
```

in those integer units. The coordinate stays fixed at a restart, so the rule requires a nonpositive jump there.

The empty list has zero total change in both quantities. For a nonempty list, the induction adds the first step’s width inequality to the bound for the rest of the list. The right sides combine to minus four times the total coordinate change. Adding the initial width gives the bound for the whole list. A beginning portion of the list is itself a finite sequence, so the same statement covers every checkpoint.

The file also checks the exact list from the Python example in units of $`1/32`$. The coordinate ends at $`45/32`$, the adjusted width is zero, and the bound there is $`12/32=3/8`$. It checks that all nine steps, including the four restarts, satisfy the local rule. [Python calculation](checks/finite-restarts.py) · [Lean file](lean/finite-restarts.lean)

**Failed attempt.** Remove the local restriction and take a one-step history whose coordinate stays fixed and whose width rises by one unit. The proposed bound allows a rise of at most zero. Lean must reject an attempt to establish the false inequality, then checks its negation in the same file.

## Replay the check

```sh
lean lean/finite-restarts.lean
```

Use the pinned Lean 4.8.0 release. For the original Cycle 11 declarations, Lean reports `propext` as the sole axiom dependency of `finite_change_bound` and `finite_width_bound`. The two sample declarations and the counterexample declaration report no axiom dependencies. The file adds no axioms. [Cycle 13 extension](two-restart-lean.md) · [Setup and replay for every Lean file](lean-replay.md#replay-every-lean-file)
