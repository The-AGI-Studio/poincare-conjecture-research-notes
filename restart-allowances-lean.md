# Cycle 15. Check the restart allowances in Lean

We asked Lean to check how restart allowances add up in the width model. Lean accepted the rule for a list of any length, matched the five-step example, and rejected the old endpoint bound when both allowances were dropped. This checks bookkeeping in the model, and the estimates for actual surgeries stay in the cited geometry papers. [Geometry and runnable example](restart-allowances.md)

## What Lean checks

**Computation.** Each input step has a coordinate change, an adjusted-width change and a nonnegative allowance. The coordinate can advance or stay fixed, and an allowance can be positive at a fixed coordinate. Subtract the allowance from each width change and keep the coordinate change. The resulting list obeys the [finite width-change rule](finite-restarts-lean.md). Two totals recover the original list’s changes: the total coordinate change agrees, and adding the total allowance back restores the total width change. The finite-list comparison then gives

```math
u_f\le u_0-4(x_f-x_0)+\sum_i e_i.
```

Lean implements these operations over integers. A finite list of rational inputs can be written in a common positive unit, as in the worked example below. The theorem takes the per-step inequalities as hypotheses. The Ricci-flow estimates remain cited in Cycle 14, and the exact rational replay there is a Python computation. [Lean source](lean/finite-restarts.lean) · [Cycle 14 computation and sources](restart-allowances.md)

## Compare the same five steps

One unit is $`1/8`$. The three stretches advance by one unit each and reduce the width by four units each. The two restarts keep the coordinate fixed and increase the width by two units and one unit, using all three units of allowance. From coordinate eight and width sixteen, Lean checks that the endpoint is coordinate eleven, that the width equals seven and that seven is also the bound with allowances.

**Failed attempt.** Dropping the three allowance units leaves four units in the proposed endpoint bound. Lean requires the attempt at $`7\le4`$ to fail, and then checks the negation for the same five-step input.

## Replay and axiom dependencies

```sh
lean lean/finite-restarts.lean
```

Use Lean 4.8.0. Lean reports only `propext` for `finite_width_bound_with_allowances`, `allowance_example_admissible` and `allowance_example_bound`. It reports no axiom dependencies for `allowance_example_values` and `zero_allowance_variant_rejected`. The file adds no axioms. [Toolchain and all replay commands](lean-replay.md#replay-every-lean-file)
