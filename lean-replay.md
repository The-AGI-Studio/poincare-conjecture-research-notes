# Cycle 7. Check the round-sphere numbers in Lean

We asked Lean to check when the scale in the round-sphere model reaches zero. Lean accepted the arithmetic for three starting radii and rejected a later time as the zero for a unit starting radius. The check covers the model’s rational arithmetic, and the geometric derivation of the model comes from the round-sphere argument. [Round-sphere chapter](round-sphere.md)

## What the file checks

**Computation.** The model has scale $`r_0^2-4t`$ and candidate extinction time $`r_0^2/4`$. The file uses Lean 4.8.0’s built-in rational number type. Its general declarations work with the cross-multiplied numerator. If $`r_0=a/b`$ and $`t=c/d`$ with positive denominators, the numerator over $`b^2d`$ is

```math
a^2d-4cb^2.
```

The numerator is zero at the ratio $`a^2/(4b^2)`$. For rational inputs the file checks that zero is equivalent to equality of the cross-products and that positivity is equivalent to the strict cross-product comparison before extinction. The file also checks three exact times, three zero scales at those times and all nine earlier scales from Cycle 4. This step covers the model after its scale equation is supplied. [Lean source](lean/round-sphere.lean)

| Starting radius | Zero-scale time | Earlier time → scale |
| --- | --- | --- |
| $`1`$ | $`1/4`$ | $`0\to1,\ 1/8\to1/2,\ 3/16\to1/4`$ |
| $`3/2`$ | $`9/16`$ | $`0\to9/4,\ 9/32\to9/8,\ 27/64\to9/16`$ |
| $`2`$ | $`1`$ | $`0\to4,\ 1/2\to2,\ 3/4\to1`$ |

**Failed attempt.** The unit-radius scale at $`t=1/2`$ cannot be zero. The file first requires Lean to reject an attempt at that equality and then checks its negation. Both checks are part of the normal replay.

## Replay every Lean file

1. Clone the public research branch and enter the checkout.

   ```sh
   git clone --branch research --single-branch https://github.com/The-AGI-Studio/poincare-conjecture-research-notes.git
   cd poincare-conjecture-research-notes
   ```

2. Install [Elan](https://github.com/leanprover/elan), the Lean toolchain manager, and open a fresh terminal if the installer asks. From the checkout, run:

   ```sh
   elan toolchain install leanprover/lean4:v4.8.0
   lean --version
   ```

   The repository pins `leanprover/lean4:v4.8.0` in [lean-toolchain](lean-toolchain). With the Elan-managed `lean` on PATH, the pin selects the release in this checkout. If you use a standalone binary, choose the archive for your platform from the [official v4.8.0 release](https://github.com/leanprover/lean4/releases/tag/v4.8.0), extract it, and add its `bin` directory to PATH. Check that `lean --version` reports version `4.8.0`. The files use the Lean distribution alone.

3. Replay the round-sphere arithmetic with one command.

   ```sh
   lean lean/round-sphere.lean
   ```

   Replay the retraction, Boolean-collapse and cap-label checks with this command.

   ```sh
   lean lean/retract.lean
   ```

   Replay the width model and its restart control with this command.

   ```sh
   lean lean/width.lean
   ```

   Replay the finite-sequence induction, the two-restart comparison, the bounds with allowances and their counterexamples with this command.

   ```sh
   lean lean/finite-restarts.lean
   ```

   Replay the rectangle area bound and its rational examples with this command.

   ```sh
   lean lean/area-distortion.lean
   ```

   Replay the order of the width updates and its exact examples with this command.

   ```sh
   lean lean/ordered-restarts.lean
   ```

   Replay the weighted endpoint formula and its exact example with this command.

   ```sh
   lean lean/weighted-restarts.lean
   ```

   Replay the normalized width and zero-product control with this command.

   ```sh
   lean lean/normalized-restarts.lean
   ```

   Replay the accumulated restart bound and the largest-factor control with this command.

   ```sh
   lean lean/restart-product-gap.lean
   ```

   Replay the cumulative restart effects and the eight-restart control with this command.

   ```sh
   lean lean/cumulative-restart-effects.lean
   ```

   Replay the two bounds on the combined restart effect and the eight-restart control with this command.

   ```sh
   lean lean/restart-effect-bounds.lean
   ```

   Replay the pairwise bound, its two exact identities and the three-effect control with this command.

   ```sh
   lean lean/pairwise-restart-effects.lean
   ```

   Replay the cubic volume ratio, the two-interval width calculation and their rejected comparisons with this command.

   ~~~sh
   lean lean/surgery-arithmetic.lean
   ~~~

   The three original commands for the round sphere, retractions and width exited zero in both the authoring and independent replays. The files add no axioms. The retraction declarations list none, the seven round-sphere declarations list `propext`, and the eight width declarations list `propext`. The width declaration `bound_across_two_restarts` also lists `Classical.choice` and `Quot.sound`. [Width source](lean/width.lean) · [Width computation](width-lean.md) · [Round-sphere source](lean/round-sphere.lean) · [Retraction source](lean/retract.lean)

The authoring run for the finite-sequence file exited zero. The two Cycle 11 bounds list only `propext`, and its other three declarations list no axiom dependencies. The Cycle 13 local-bounds induction, two-restart special case and worked input also list only `propext`. Its false-variant declaration lists no axiom dependencies. [Finite-sequence computation](finite-restarts-lean.md) · [Two-restart computation](two-restart-lean.md) · [Finite-sequence source](lean/finite-restarts.lean)

The five declarations for Cycle 15 keep the same command. The allowance bound, the check of the worked input’s assumptions and the application of the bound to that input list only `propext`. The example’s exact values and the rejected zero-allowance variant list no axiom dependencies. [Restart allowances in Lean](restart-allowances-lean.md)

Cycle 17 records the squared area comparison and its two examples. All six declarations list only `propext`. [Area distortion in Lean](area-distortion-lean.md) · [Area-distortion source](lean/area-distortion.lean)

Cycle 19 checks the endpoint formula, the change under a swap, the two exact histories and the rejected order-independence claim. All eight declarations list only `propext`. [Width updates in Lean](ordered-restarts-lean.md) · [Ordered-restarts source](lean/ordered-restarts.lean)

Cycle 21 checks the finite weighted endpoint, its upper-bound variant, the exact example and the rejected unweighted formula. All six declarations list only `propext`. [The weighted endpoint in Lean](weighted-restarts-lean.md) · [Weighted-restarts source](lean/weighted-restarts.lean)

Cycle 23 checks the normalized-width identity and inequality in cross-multiplied form, the positive-product condition, the exact rational history and the zero-product control. All eight declarations list only `propext`. [Normalized widths in Lean](normalized-restarts-lean.md) · [Normalized-restarts source](lean/normalized-restarts.lean)

Cycle 25 checks the cross-multiplied comparison, the finite weighted sum, the six-step example and the rejected largest-factor bound. All six declarations report exactly `[propext]`. The file introduces no axioms. [Accumulated restart bound in Lean](restart-product-gap-lean.md) · [Restart-product source](lean/restart-product-gap.lean)

Cycle 27 checks the scaled step and finite sum, the product growth for the worked family and the four exact gaps. All seven declarations report exactly `[propext]`. [Cumulative restart effects in Lean](cumulative-restart-effects-lean.md) · [Cumulative-effects source](lean/cumulative-restart-effects.lean)

Cycle 29 checks the scaled product comparison, the cross-multiplied lower bound, and both bounds on the four exact cases. Lean reports no axiom dependencies for `scaled_excess_bound`, exactly `[propext, Quot.sound, Classical.choice]` for `scaled_product_lower`, and exactly `[propext]` for each of the other four declarations. The file introduces no axioms. [Both bounds in Lean](restart-effect-bounds-lean.md) · [Restart-effect source](lean/restart-effect-bounds.lean)

Cycle 32 checks the finite pairwise bound, the two- and three-effect identities and the exact examples. Lean lists exactly `[propext, Classical.choice, Quot.sound]` for `scaled_excess_increment`, `two_effects`, and `three_effects`. It lists exactly `[propext]` for `finite_pairwise_bound`, `worked_examples`, and `pairwise_equality_rejected`. The file introduces no axioms. [Pairwise effects in Lean](pairwise-restart-effects-lean.md) · [Pairwise-effects source](lean/pairwise-restart-effects.lean)

Cycle 36 checks cubic rescaling and the two-interval width model. Lean reports exactly `[propext, Quot.sound, Classical.choice]` for `cubic_rescaling` and exactly `[propext]` for the other five declarations. The file introduces no axioms. [Surgery arithmetic in Lean](surgery-arithmetic-lean.md) · [Lean source](lean/surgery-arithmetic.lean)

Cycle 38 checks the cap model’s length and time scaling. Lean lists exactly `[propext, Quot.sound, Classical.choice]` for `length_rescaling` and `time_rescaling`, and exactly `[propext]` for the four rational declarations. The file introduces no axioms. Replay with `lean lean/cap-comparison-window.lean`. [Cap scales in Lean](cap-comparison-window-lean.md) · [Lean source](lean/cap-comparison-window.lean)
