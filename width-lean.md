# Cycle 9. Check the width model in Lean

We asked Lean to check the zero time of the width model and a restart that increases its width. Lean accepted the zero time and rejected the upward restart under the model’s rule. The check covers the arithmetic of a model, and the estimates that justify the rule for a real flow come from the geometric argument. [Width chapter](finite-extinction.md) · [Restarts chapter](width-restarts.md)

## Zero time and the rejected restart

**Computation.** In the Cycle 6 model, $`x=(1+t)^{1/4}`$ and the adjusted width is $`6-4x`$. The Lean file calculates

```math
u(3/2)=0,\qquad t=(3/2)^4-1=65/16.
```

It also checks the other three sample widths and characterizes the zero of the affine expression after clearing the rational denominator. For $`x=n/d`$ with $`d>0`$, a zero corresponds to $`6d-4n=0`$, or equivalently $`2n=3d`$.

At $`x=5/4`$ (time $`369/256`$) the adjusted width is $`1`$. Continuing with the same value satisfies the restart rule, which requires the new value to be at most the previous one.

**Failed attempt.** In the file, Lean must reject a proof attempt that replacing that $`1`$ by $`2`$ satisfies the restart rule. The file then checks the negation. Under the counterfactual upward jump, continuing with slope $`-4`$ from the new value leaves width $`1`$ at the old deadline. The normal run checks both facts.

## Carry a bound across two restarts

The file also checks a conditional comparison for two restarts. Put the sample times and widths over a common positive denominator and work with their integer numerators. If each smooth stretch drops by at least four times its length and each restart is nonincreasing, the final width is at most the initial width minus four times the full elapsed interval. The same factor clears the denominator in every premise and in the conclusion. This is the algebra used by the [runnable restart example](width-restarts.md). The geometric estimates for choosing and comparing widths at a real surgery are attributed in that chapter.

Run `lean lean/width.lean` using the pinned Lean 4.8.0 release. The file adds no axioms. Its reports name Lean’s built-in `propext` for all eight declarations, with `Classical.choice` and `Quot.sound` also listed for the two-restart comparison. [Lean source](lean/width.lean) · [Setup and replay for every Lean file](lean-replay.md#replay-every-lean-file)
