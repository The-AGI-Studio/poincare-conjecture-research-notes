# Cycle 17. Check the squared area bound in Lean

We asked Lean to check how the area bound changes when two maps stretch a rectangle. Lean accepted the squared bound, matched the two exact examples and rejected using the distance factor itself as the area bound. The check covers the rectangle model, and the papers remain the source for the geometric comparisons at surgery. [Worked examples and sources](area-distortion.md)

## What Lean checks

**Computation.** Each pair of nonnegative side factors has a common upper bound. Multiplying the two side factors gives the area factor. Lean checks that one pair gives at most the square of its bound, then applies that comparison to each pair in a two-step calculation. It checks that multiplying the squared bounds agrees with squaring their product.

```math
(x_1y_1)(x_2y_2)\le (L_1L_2)^2
```

The three general declarations use integers. For a pair of rational side factors and its bound, choose one positive common denominator for that step before applying the integer comparison. Dividing by the squared denominators converts the area factors back to the original units. The Lean file checks the concrete fractions directly using its rational number type. [Lean source](lean/area-distortion.lean)

## Compare the same examples

For the two distance factors $`5/4`$ and $`6/5`$, Lean checks their product $`3/2`$. It checks the first and final areas for both examples, plus the uniform case’s two successive allowances $`9/16`$ and $`11/16`$. The final area $`9/4`$ in the uniform case equals the squared bound. The final area $`3/2`$ in the separate-axis case is strictly below it.

**Failed attempt.** Lean requires the proposed linear bound $`9/4\le 3/2`$ to fail on the uniform example, then checks its negation. The Python example computes both cases independently. Cycle 16 cites the Jacobian comparison, the estimates for the actual surgery maps and their use in the width arguments. [Exact Python example](checks/area-distortion.py) · [Geometry sources](area-distortion.md#what-the-surgery-comparison-supplies)

## Replay and axiom dependencies

```sh
lean lean/area-distortion.lean
```

Use Lean 4.8.0. The six checked declarations `rectangle_area_bound`, `square_factors_compose`, `two_step_area_bound`, `uniform_area_values`, `separate_axis_area_values` and `linear_area_bound_rejected` each list only `propext`. The file adds no axioms. [Toolchain and all replay commands](lean-replay.md#replay-every-lean-file)
