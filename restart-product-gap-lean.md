# Cycle 25. Check the accumulated restart bound in Lean

We asked Lean to check how small changes at several restarts can add up in the width model. Lean accepted the bound based on the combined product and rejected the bound based on the largest individual factor in the worked example. This checks model arithmetic, and the papers cited in the previous chapter supply the geometric estimates.

## The two parts of the calculation

**Computation.** For a running product $`P=a/b`$ and a final product $`Q=c/e`$ with positive integer numerators and denominators, the fraction of a decrease that the model saves is $`1-1/P=(a-b)/a`$. If $`P\le Q`$, the comparison of these saved fractions reduces to the integer inequality

```math
(a-b)c\le(c-e)a.
```

Lean checks that inequality under the cross-multiplied hypothesis $`ae\le cb`$. A second declaration checks the finite sum by induction. Express the saved fractions and their cap with a shared positive denominator, and call the cap’s numerator $`k`$. Clear the denominators of the decreases separately. For each nonnegative scaled decrease $`d_j`$, the corresponding saved fraction has a numerator $`h_j`$ with $`0\le h_j\le k`$. Lean checks

```math
0\le\sum_j d_j h_j\le k\sum_j d_j.
```

The general declarations check these integer steps. Choosing and clearing common denominators for a general rational history is explained here. The worked example runs directly over exact Lean rationals. [Lean source](lean/restart-product-gap.lean) · [Python calculation and geometric sources](restart-product-gap.md)

## Replay the exact example

The file evaluates the six steps from Cycle 24. It checks the final product $`1331/1000`$, the adjusted endpoint $`24929/7986`$, the unit-factor endpoint $`35/12`$ and the total decrease $`13/12`$. The gap is $`1091/5324`$ and the bound using the product is $`4303/15972`$.

**Failed attempt.** The largest restart factor is $`11/10`$, which would give $`13/132`$ if substituted for the product. The file requires Lean to reject the proposal that this bounds the gap, then checks that the gap is strictly larger. The planted change that puts a true inequality inside the rejection guard makes the guard fail.

From the repository root, run the following command with Lean 4.8.0.

```sh
lean lean/restart-product-gap.lean
```

All six declarations report exactly `[propext]`. The file introduces no axioms. [Pinned toolchain and replay commands](lean-replay.md)
