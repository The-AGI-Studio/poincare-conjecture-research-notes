# Cycle 19. Check the effect of swapping two updates in Lean

We asked Lean to check what happens when a decrease and a restart trade places in the width model. Lean matched both five-step histories, found the exact difference between them and rejected the claim that their endpoints agree. The check covers arithmetic in the model, and the cited geometry supplies the actual Ricci-flow estimates. [Worked histories and sources](ordered-restarts.md)

## What Lean checks

**Computation.** One operation subtracts a given amount and the other multiplies the current width. When the restart comes first, the amount subtracted is smaller by $`(m-1)d`$ than when the decrease comes first and is multiplied by the restart. A later restart also multiplies the difference.

```math
n(mu-d)-nm(u-d)=n(m-1)d.
```

Lean checks that identity and the expanded endpoint formula for a history of three decreases and two restarts. It also checks the upper-bound version for integer inputs. Each subtraction preserves the ordering of two widths, and each multiplication preserves it when its factor is nonnegative. The five supplied step inequalities can therefore be passed forward to the final width. [Lean source](lean/ordered-restarts.lean)

## Check the same five steps

The general declarations use integer variables. Lean uses its rational number type for the exact worked inputs, which start at width $`2`$, subtract $`1/2`$ on each stretch and use multipliers $`25/16`$ and $`36/25`$. It checks the intermediate widths in both histories. The prescribed order then gives $`431/200`$, the swapped order gives $`64/25`$, and their difference is $`81/200`$.

**Failed attempt.** The source requires the attempted equality of the two endpoints to fail, then checks that the endpoints differ. The Python script independently computes the two exact numerical histories. The estimates for the actual smooth stretches and surgeries remain in the cited papers. [Numerical replay](checks/ordered-restarts.py) · [Geometry sources](ordered-restarts.md#where-the-two-update-rules-come-from)

## Replay and axiom dependencies

```sh
lean lean/ordered-restarts.lean
```

Use Lean 4.8.0. All eight declarations report only `propext`. The four general declarations are `interleaved_endpoint`, `adjacent_swap_gap`, `later_restart_scales_swap_gap` and `interleaved_upper_bound`. The remaining declarations are `worked_histories`, `worked_endpoints`, `worked_swap_gap` and `order_independence_rejected`. The file adds no axioms. [Toolchain and all replay commands](lean-replay.md#replay-every-lean-file)
