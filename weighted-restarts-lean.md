# Cycle 21. Check the finite weighted endpoint in Lean

We asked Lean to check how any finite list of restarts and decreases affects the final width. Lean accepted the rule, matched all four weights in the seven-step example and rejected an endpoint that used equal weights. This checks the arithmetic of a model, and the cited papers supply the geometric estimates. [Worked example and geometry sources](weighted-restarts.md)

## What Lean checks

**Computation.** The empty list leaves the starting width unchanged. In a longer list, apply its first update and then use the result for the remaining steps. The first subtraction goes through every multiplier in that remaining list. The earlier rule therefore becomes

```math
u_n=u_0\prod_{k=1}^{n}m_k-\sum_{j=1}^{n}d_j\prod_{k=j+1}^{n}m_k.
```

The integer declaration checks this identity for every finite list. A second declaration takes the local update bounds and requires every multiplier to be nonnegative. It passes each bound through the updates that follow, so the same expression is an upper bound for the endpoint. [Lean source](lean/weighted-restarts.lean)

## Compare the same seven steps

Lean uses exact rational numbers for the example. The separate weights of the four decreases are $`5/2`$, $`2`$, $`4/3`$ and $`1`$. Their weighted sum is $`49/20`$. The forward replay and the expanded endpoint both equal $`151/20`$. The Python script independently computes the example.

**Failed attempt.** Giving every decrease weight one gives $`523/60`$, above the endpoint by $`7/6`$. Lean requires the attempted equality to fail and checks that the two values differ. The model takes its local comparisons as inputs, and the real comparisons for smooth flow and surgery remain in the cited literature. [Exact Python replay](checks/weighted-restarts.py) · [Geometry sources](weighted-restarts.md#geometry-behind-the-model-inputs)

## Replay and axiom dependencies

```sh
lean lean/weighted-restarts.lean
```

Use Lean 4.8.0. The six declarations `finite_endpoint`, `weighted_upper_bound`, `worked_suffix_weights`, `worked_endpoint`, `worked_unweighted_gap` and `unweighted_formula_rejected` each report only `propext`. The file adds no axioms. [Toolchain and all replay commands](lean-replay.md#replay-every-lean-file)
