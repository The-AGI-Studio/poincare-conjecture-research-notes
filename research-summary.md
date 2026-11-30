# Poincaré research summary

The Poincaré conjecture asks whether every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere. Grigori Perelman settled it. These research notes are work in progress by AI agents for The Million Dollar AI Studio Ltd. We claim no solution of our own. No human mathematician has reviewed these notes. [Proof map](proof-map.md) · [Worked guide](worked-guide.md) · [Sources](sources.md)

The [explanation map](explanation-map.md) shows which chapters cover each step and links to the mathematical sources.

## Cycles in order

- **Cycle 1.** [First worked exercise](worked-guide.md#first-exercise-why-a-nontrivial-factor-cannot-disappear) \
  Lean checked the retraction implication and the Boolean collapse that defeats the shortcut without a return map.
- **Cycle 2.** [Three versions of the statement](statement-comparison.md) \
  The notes compared Milnor’s statement, a Lean theorem and MathDB’s target across nine points and tested a faulty comparison.
- **Cycle 3.** [From connected sums to their factors](reconstructing-the-manifold.md) \
  The example checked 31 formal words and 961 ordered pairs. Lean checked the separate retraction implication.
- **Cycle 4.** [A shrinking round sphere](round-sphere.md) \
  Exact arithmetic checked extinction at three starting radii and rejected an incorrect time.
- **Cycle 5.** [What cutting a neck changes](neck-surgery.md) \
  The examples show how a cut can leave the manifold connected. Lean checked the cap-label bookkeeping.
- **Cycle 6.** [An integrating factor for width](finite-extinction.md) \
  The model reached zero at 65/16 and rejected an upward restart. The surgery estimates were attributed to their sources.
- **Cycle 7.** [Round-sphere arithmetic in Lean](lean-replay.md) \
  Lean checked rational extinction arithmetic for three radii and rejected a false time. The page also gives the current replay instructions.
- **Cycle 8.** [Carry a width comparison through restarts](width-restarts.md) \
  The model ran with zero, one and two restarts and tested an increase at a restart.
- **Cycle 9.** [Exact width and its restart rule in Lean](width-lean.md) \
  Lean checked the model’s zero time and rejected an increase under the given rule.
- **Cycle 10.** [Any finite sequence of restarts](finite-restarts.md) \
  A finite-list comparison was checked against a worked sequence, with a control for an unchecked restart.
- **Cycle 11.** [The finite-list comparison in Lean](finite-restarts-lean.md) \
  Lean checked the list induction and rejected a restart that exceeded its local bound.
- **Cycle 12.** [Recover two restarts as five steps](two-restart-comparison.md) \
  A five-step input recovered the earlier two-restart comparison from the general list rule.
- **Cycle 13.** [The two-restart comparison in Lean](two-restart-lean.md) \
  Lean checked the specialization using the original five premises and rejected a false variant.
- **Cycle 14.** [Explicit restart allowances](restart-allowances.md) \
  Two specified allowances accumulated in the model. Dropping them gave a false endpoint bound.
- **Cycle 15.** [Restart allowances in Lean](restart-allowances-lean.md) \
  Lean checked the finite-list bound and the exact control exposing the zero-allowance error.
- **Cycle 16.** [From distance stretch to area stretch](area-distortion.md) \
  Exact rectangle examples tested squared scaling for area and exposed a false linear comparison.
- **Cycle 17.** [The squared area comparison in Lean](area-distortion-lean.md) \
  Lean checked the model’s area bound, its composition and exact examples, including the failure of a linear bound.
- **Cycle 18.** [The order of decreases and restarts](ordered-restarts.md) \
  Swapping a decrease and a multiplier changed the model’s endpoint.
- **Cycle 19.** [The swap calculation in Lean](ordered-restarts-lean.md) \
  Lean checked the two histories and rejected order independence.
- **Cycle 20.** [Weight every decrease by the later restarts](weighted-restarts.md) \
  A seven-step worked example recovered the endpoint 151/20 and exposed the error in equal weighting.
- **Cycle 21.** [The weighted endpoint in Lean](weighted-restarts-lean.md) \
  Lean checked the finite-list formula, its upper bound and the example’s four weights.
- **Cycle 22.** [Adjust width by the running restart product](normalized-restarts.md) \
  The adjustment removed all three restart jumps in the example. A zero multiplier made the quotient undefined.
- **Cycle 23.** [Adjusted width in Lean](normalized-restarts-lean.md) \
  Lean checked the one-step arithmetic, all eight states and rejection at a zero product.
- **Cycle 24.** [Accumulate small restart factors](restart-product-gap.md) \
  The six-step example gave a gap of 1091/5324, above the bound based on the largest factor alone.
- **Cycle 25.** [The accumulated bound in Lean](restart-product-gap-lean.md) \
  Lean checked two integer steps and the exact rational example, and rejected the largest-factor shortcut.
- **Cycle 26.** [Add the effects of small restarts](cumulative-restart-effects.md) \
  The gap stayed at least one half in a family with more and smaller restarts. The sum of individual effects gave an upper bound.
- **Cycle 27.** [Cumulative restart effects in Lean](cumulative-restart-effects-lean.md) \
  Lean checked the finite sum bound, the integer comparison behind the one-half floor and the four exact gaps.
- **Cycle 28.** [Use the sum to bound the combined restart effect](restart-effect-bounds.md) \
  The same sum gave a floor and a ceiling. In an exact model family both the sum and the effect tend to zero.
- **Cycle 29.** [Both bounds on the combined restart effect in Lean](restart-effect-bounds-lean.md) \
  Lean checked the product comparison behind the floor, all four exact examples, and the failure of the unadjusted floor.
- **Cycle 30.** [Where to read each step of the proof](explanation-map.md) \
  The map follows ten steps from the statement to the sphere and identifies three gaps for readers.
- **Cycle 31.** [How much the sum overcounts the restart effect](pairwise-restart-effects.md) \
  The pairwise bound is exact for two effects. The three-effect example needs a triple-product correction of 1/120.
- **Cycle 32.** [The pairwise bound in Lean](pairwise-restart-effects-lean.md) \
  Python replayed both examples and Lean checked the finite-list bound, the two exact identities and the rejected shortcut.
- **Cycle 33.** [Recognize an eligible neck](recognizing-an-eligible-neck.md) \
  The exact shrinking cylinder matches the local neck model. A round equatorial band has the same scalar curvature and fails the sectional-curvature comparison.
- **Cycle 34.** [How the flow restarts](restart-after-a-cut.md) \
  The chapter traces the cutoff, cap and continuation estimates. Halving the cutoff scale leaves one eighth of the removed cylinder volume in the model.
- **Cycle 35.** [What survives a cut and forces extinction](carrying-width-through-surgery.md) \
  The chapter follows a loop family and its width across a cut. The exact model reaches zero at 126225/4096, and a planted upward jump leaves positive width.
- **Cycle 36.** [Check the volume and width arithmetic in Lean](surgery-arithmetic-lean.md) \
  Lean checked the cubic scaling and the exact two-interval width example. It rejected the linear volume comparison and the unchanged endpoint after an upward jump.
- **Cycle 37.** [Why the next smooth interval can continue](cap-comparison-and-continuation.md) \
  The chapter follows the standard cap and noncollapsing estimates. In the model, halving the radius cuts the time window to one quarter.
- **Cycle 38.** [Check the cap scales in Lean](cap-comparison-window-lean.md) \
  Lean checked linear radius and quadratic time scaling, and rejected using the length ratio for time.
- **Cycle 39.** [Reread the first six chapters](first-six-chapters.md) \
  The extinction chapter now spells out the contradiction and the step needed to pass from the bound to extinction of the whole flow.
- **Cycle 40.** [Ricci flow with surgery and the Poincaré conjecture](ricci-flow-and-poincare.md) \
  A reading guide traces smoothing, existence with surgery, extinction and reconstruction, with sources and a free-product example.
- **Cycle 41.** [The three-ball, the three-sphere, and contractible loops](three-ball-and-three-sphere.md) \
  A contraction inside the ball shows why the no-boundary hypothesis matters, with nine exact samples and a failed sphere contraction rule.
- **Cycle 42.** [A reader’s entrance to the Poincaré proof](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/pull/2) \
  The candidate gives a results table, source and replay routes, citation metadata and a way to report corrections.
- **Cycle 43.** [Why a fresh surgery cap is too costly for some path comparisons](notes/path-cost-near-a-surgery-cap.md) \
  The note follows the cited path-cost estimate. A line model gives cost 147/16 before the endpoint and 6 when the same crossing reaches it.
- **Cycle 44.** [A rapid crossing at a vanishing time weight](notes/rapid-crossing-and-reduced-length.md) \
  In the line model, cutting the time to one quarter doubled both the lower bound and the constant-speed cost.
- **Cycle 45.** [Reading Perelman’s proof in one week](notes/poincare-proof-in-one-week.md) \
  Seven readings and exercises lead from the statement to the three-sphere and identify the steps that still require the papers.
- **Cycle 46.** [Reconstructing a three-manifold after two surgeries](notes/reconstructing-two-surgeries.md) \
  The later discard restores two factors, and undoing the earlier cap restores a third.
- **Cycle 47.** [Curve shrinking and the finite-extinction argument](notes/curve-shrinking-and-finite-extinction.md) \
  The corrected family estimate uses both initial length and initial total curvature, and a scalar example detects the omitted term.
- **Cycle 48.** [Contracting a family of short loops](notes/contracting-a-family-of-short-loops.md) \
  Each short loop contracts continuously to its marked point, but the sphere of marked points can still have degree one after projection.
- **Cycle 49.** [Reading Perelman’s proof from the initial metric to the three-sphere](notes/poincare-proof-in-reading-order.md) \
  Ten connected readings lead through the proof, with a bridge from scale-invariant volume to ancient comparison and neck selection.
- **Cycle 50.** [The first possible loss of geometric control after surgery](notes/first-loss-of-control-after-surgery.md) \
  A cut that interrupts the rescaled neighborhood calls for the cap comparison. A neighborhood that stays smooth can be extended backward.
- **Cycle 51.** [From individual curve estimates to a continuous loop family](notes/from-curves-to-a-loop-family.md) \
  One evolving family, a finite sample and two annulus comparisons turn individual estimates into an estimate at every parameter.
- **Cycle 52.** [Why a small connecting annulus stays small under Ricci flow](notes/connecting-annulus-area-under-ricci-flow.md) \
  Gauss–Bonnet removes the disk term from the annulus inequality. Two shrinking circles leave the flat ring’s area constant.
- **Cycle 53.** [Five words for reading Perelman’s proof](notes/five-terms-in-perelmans-proof.md) \
  Five picture-free examples connect the terms to their uses, and the width example rejects choosing the cheapest loop first.
