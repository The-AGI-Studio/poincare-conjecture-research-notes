# Cycle 36. Check the volume and width arithmetic in Lean

We asked Lean to check how a smaller cutoff changes volume and how an area bound changes across a cut in a model. Lean accepted the one-eighth volume ratio and the exact zero time, and rejected a false comparison for each. The checks cover arithmetic in the models, while the geometric estimates about real surgery come from the cited papers.

## Volume at a smaller cutoff

**Computation.** Cycle 34 took the area of a round two-sphere of radius $`\sqrt{2}h`$ and multiplied it by a length of $`3h`$. The volume in units of $`\pi`$ is $`24h^3`$. Lean checks the cubic rescaling identity over integers, which represents the same multiplication after denominators are cleared. It also checks the rational example directly. The volume goes from $`3`$ to $`3/8`$ in units of $`\pi`$ when $`h`$ falls from $`1/2`$ to $`1/4`$. The ratio is $`1/8`$. [Volume model and the cited geometric volume-loss bound](restart-after-a-cut.md)

**Failed attempt.** A linear change in volume would give $`3/2`$ in the same units. The Lean file requires that equality to fail and checks its negation.

## Width over two intervals

**Computation.** In Cycle 35 the adjusted width falls at slope $`-4`$ in the coordinate $`x=(t+1)^{1/4}`$. We start at $`x=1`$ with adjusted width $`6`$. At $`x=2`$, or $`t=15`$, the width is $`2`$ before the cut and $`3/2`$ after. Lean computes that the second segment hits zero at $`x=19/8`$, or $`t=126225/4096`$. The continued upper line is already negative at $`x=5/2`$, where Lean checks the value $`-1/2`$. [Width model and the cited geometric comparison](carrying-width-through-surgery.md)

**Failed attempt.** Switch the jump of $`-1/2`$ to $`+1/2`$ and keep the old endpoint. Lean checks that the changed model still has adjusted width $`1`$ there and requires the old zero equality to fail.

## Replay and dependencies

From the repository root, run the following command with Lean 4.8.0.

~~~sh
lean lean/surgery-arithmetic.lean
~~~

To rerun either intentional failure by itself, make a disposable copy and change the corresponding conclusion from inequality to equality in `linear_cutoff_rejected` or `upward_restart_rejected`. Leave the inner check as written. Lean rejects the revised conclusion with exit 1.

The accepted file reports exactly `[propext, Quot.sound, Classical.choice]` for `cubic_rescaling` and exactly `[propext]` for `worked_volumes`, `linear_cutoff_rejected`, `two_intervals`, `worked_clock_and_later_bound` and `upward_restart_rejected`. The file introduces no axioms. The existence of a cap with the required pinching, the volume-loss estimate and the width comparison through real surgery remain results from the cited papers. [Lean file](lean/surgery-arithmetic.lean) · [Replay guide](lean-replay.md)
