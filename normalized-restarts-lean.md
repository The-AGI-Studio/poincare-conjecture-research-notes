# Cycle 23. Check normalized widths in Lean

We asked Lean to check a model that measures width in units of the running restart product. Lean matched all eight entries in the seven-step example and rejected a proposed rational value when that product was zero. The check covers the model’s arithmetic, and the cited papers supply the geometric estimates for Ricci flow with surgery.

## What Lean checks

**Computation.** Let the current width be $`u`$, the current product $`P`$, the next multiplier $`m`$ and the decrease $`d`$. The next width is $`u'=mu-d`$ and the next product is $`P'=mP`$. Lean checks the integer identity obtained by cross multiplying the quotient rule.

```math
(mu-d)P=u(mP)-dP.
```

Lean also checks that a positive $`P`$ and positive $`m`$ give a positive next product, and that the cross-multiplied inequality follows if $`u'\le mu-d`$. These declarations concern one step and are stated over integers. The list in the worked example uses exact Lean rationals and checks every running product and every normalized width, including the initial state. The normalized width stays the same at each of the three restarts. At the end, the normalized width is $`151/50`$, the product is $`5/2`$, and their product gives the raw width $`151/20`$. [Lean source](lean/normalized-restarts.lean) · [Python calculation and geometric sources](normalized-restarts.md)

**Failed attempt.** Replacing the first restart multiplier by zero leaves the raw model width and the running product both zero at that step. The checked normalization returns no value at that input. The file requires Lean to reject the proposed value $`0`$ before accepting the no-value case. Changing the guarded proposal to the no-value case makes the guard fail, as expected.

The integer declarations check the cross-products and the concrete trace uses rational division with a positive-product check. The Python chapter calculates the four rescaled decreases and compares two other endpoint calculations. The geometric estimates remain cited in that chapter. [Surgery estimates](normalized-restarts.md#how-this-relates-to-surgery)

## Run the checks

From the repository root, run the following command with Lean 4.8.0.

```sh
lean lean/normalized-restarts.lean
```

Lean reports exactly `[propext]` for each of the eight declarations. The file introduces no axioms. [Pinned toolchain and replay commands](lean-replay.md)
