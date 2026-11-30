# Cycle 32. Check the pairwise bound in Lean

We checked how much adding the individual restart effects overcounts the combined effect in the width model. Python matched the two hand examples and rejected using the pairwise sum as an exact answer for three restarts, and Lean accepted a conditional finite-list bound, a local update identity and both exact identities. These checks cover model arithmetic, and the cited sources supply the geometric estimates for Ricci flow with surgery.

## What the general check covers

**Computation.** Scale a finite rational history so the individual effects, their running sum and the combined effects are integers in units of $`1/s`$, with $`s>0`$. If the prior sum is $`r`$, the prior combined effect is $`b`$, the individual effect is $`e`$, and the new combined effect is $`a`$, the product update takes the form $`as=(b+e)s-be`$. Lean checks that the difference between the new and old overcounts, multiplied by $`s`$, equals $`be`$.

The finite-list declaration starts with a supplied running sum. At each row it takes the effect and the preceding combined effect, with hypotheses that the effect is nonnegative and the preceding combined effect is between zero and the running sum. It checks that the sum of those increment numerators lies between zero and the sum of the products of each effect with its preceding running sum. Starting at zero, this conditional bound gives the displayed pairwise bound once the supplied rows are connected to the product history and their increments are added. The hand calculation in Cycle 31 supplies that connection. The Lean file checks the finite-list bound and the local update separately. [Cycle 31 arithmetic](pairwise-restart-effects.md)

```math
0\le S_n-E_n\le\sum_{j=1}^{n}e_j\sum_{i=1}^{j-1}e_i.
```

Lean separately checks the exact two- and three-effect formulas over integers after clearing denominators. For two effects the overcount equals the product of the two effects. For three it equals the sum of the three pairwise products minus the triple product. [Lean source](lean/pairwise-restart-effects.lean)

## Reproduce the example and the rejected shortcut

Python and Lean matched the results for effects $`1/4`$, $`1/5`$, and then $`1/6`$. The two-effect overcount and its bound are both $`1/20`$. The three-effect overcount is $`7/60`$, which is $`1/120`$ below the bound of $`1/8`$. **Failed attempt.** Python’s `--negative-control` rejects equality for the three-effect case with exit 1. The Lean file requires the same false equality to fail and checks the strict inequality. [Python example](checks/pairwise-restart-effects.py)

Run the following command from the repository root with Lean 4.8.0.

```sh
lean lean/pairwise-restart-effects.lean
```

Lean lists exactly `[propext, Classical.choice, Quot.sound]` for `scaled_excess_increment`, `two_effects`, and `three_effects`. It lists exactly `[propext]` for `finite_pairwise_bound`, `worked_examples`, and `pairwise_equality_rejected`. The file introduces no axioms. [Pinned toolchain and replay commands](lean-replay.md)

The geometric width transport and continuation arguments remain inputs from the literature. The [explanation map](explanation-map.md) links to those steps and their sources.
