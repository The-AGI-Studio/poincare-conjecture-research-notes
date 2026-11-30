# The Poincaré conjecture by topic

Begin with the statement and the theorem chain. The next sections follow the order in which the proof uses geometry and topology. Each entry says what the page gives and where the cited literature or an additional argument is needed.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. We claim no solution of our own. No human mathematician has reviewed these notes.

Follow the [continuous reading in proof order](poincare-proof-in-reading-order.md), or use the [one-week plan](poincare-proof-in-one-week.md) for a schedule with exercises.

This guide explains why certain paths from a Ricci-flow surgery cap exceed Perelman’s cost threshold and illustrates the time weight with a calculation on a line. [Surgery-cap path estimate](path-cost-near-a-surgery-cap.md)

## 1. The statement and the route to the sphere

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Poincaré conjecture research notes](../README.md) | Introduces the theorem, the guide and the status of the work. | The opening does not derive the theorem. |
| [Five words for reading Perelman’s proof](five-terms-in-perelmans-proof.md) | Defines neck, cap, noncollapsing, width and extinction with one example and a source location each. | The examples illustrate individual terms. The cited papers supply the estimates. |
| [Three precise statements of the conjecture](../statement-comparison.md) | Compares Milnor’s statement, the Lean library theorem and MathDB’s frozen target. | It does not independently recheck the external formalization. |
| [The three-ball, the three-sphere and contractible loops](../three-ball-and-three-sphere.md) | Contracts loops in a ball and uses invariance of domain to locate its boundary. | It does not classify closed three-manifolds. |
| [From loops to Ricci flow and back](../proof-map.md) | Traces the six stages and records the external formalization. | The map relies on the cited geometric results. |
| [Ricci flow with surgery and the Poincaré conjecture](../ricci-flow-and-poincare.md) | Connects smoothing, flow with surgery, extinction and reconstruction with the hypotheses checked. | The analytic estimates are used by citation. |
| [Reading Perelman’s proof from the initial metric to the three-sphere](poincare-proof-in-reading-order.md) | Gives ten steps in proof order and explains how the volume bound leads into the neighborhood comparison. | The compactness and backward-extension estimates remain cited. |
| [Reading Perelman’s proof in one week](poincare-proof-in-one-week.md) | Selects seven readings and exercises, from the statement to reconstruction. | The geometry of continuation and the loop-family estimates still need the cited papers. |
| [A worked guide to the conjecture](../worked-guide.md) | Organizes the reading and gives a hands-on example of the retraction argument. | The exercise does not construct the flow. |
| [Which parts of Perelman’s proof are explained here](../explanation-map.md) | Maps ten dependencies to explanatory notes, source references and models. | The map does not itself establish those dependencies. |

## 2. How the metric changes

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Ricci flow on a round three-sphere](../round-sphere.md) | Derives the scale and extinction time for round metrics. | A general initial metric can form a local singularity instead. |

## 3. What high curvature looks like

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Recognizing a neck that can be cut](../recognizing-an-eligible-neck.md) | Compares a shrinking cylinder with a round equatorial band and describes the cutoff criteria. | The two explicit metrics do not establish the canonical-neighborhood theorem. |

## 4. Cutting, capping and continuing

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [What changes when a neck is cut](../neck-surgery.md) | Compares separating and nonseparating cuts and counts cap sites. | The incidence model gives no geometric control of a cap. |
| [From the neck cutoff to a new cap](../restart-after-a-cut.md) | Follows the surgery inputs and illustrates the cubic scale of discarded volume. | The cylinder calculation does not give the volume estimate for an actual surgery. |
| [The first possible loss of geometric control after surgery](first-loss-of-control-after-surgery.md) | Follows the cap and ancient-limit cases of the continuation argument. | The window example tests rescaling. The geometric curvature estimates remain cited. |
| [The evolving cap and the next smooth interval](../cap-comparison-and-continuation.md) | Explains the local cap comparison, its early-removal alternative and the continuation argument. | The scale example does not establish noncollapsing. |
| [Length and time scales of a cap in Lean](../cap-comparison-window-lean.md) | Checks linear radius scaling and quadratic time scaling in an exact example. | It does not check cap geometry or the lifetime of a real cap. |
| [Why a fresh surgery cap is too costly for some path comparisons](path-cost-near-a-surgery-cap.md) | Explains how the cap and terminal curvature estimates exclude certain routes from a low-cost comparison. | The exact line calculation illustrates the time weight. The geometric estimates remain cited. |
| [A rapid crossing at a vanishing time weight](rapid-crossing-and-reduced-length.md) | Derives the weighted Cauchy–Schwarz bound and checks two exact crossing times. | The geometry that forces a definite travel length for a real flow remains cited. |
| [From distance stretch to area stretch](../area-distortion.md) | Uses rectangles to show why a linear stretch appears squared in the area bound. | It does not construct the almost distance-decreasing surgery map. |
| [The squared distortion bound in Lean](../area-distortion-lean.md) | Checks the model inequality and rejects a linear area rule. | It does not formalize the area formula on manifolds. |

## 5. Extinction and width through surgery

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Why a width estimate can force finite extinction](../finite-extinction.md) | Works an integrating-factor calculation and states what must survive surgery. | The example does not show that all components of a real flow disappear. |
| [Contracting a family of short loops](contracting-a-family-of-short-loops.md) | Writes the simultaneous geodesic contraction and shows why the sphere of marked points matters. | The octahedron computation checks a chain calculation. The hypotheses for a real flow remain cited. |
| [Curve shrinking and the finite-extinction argument](curve-shrinking-and-finite-extinction.md) | Connects the corrected length and curvature estimates to the surviving loop-family width. | Existence and continuous deformation of the geometric family require the cited proof. |
| [From individual curve estimates to a continuous loop family](from-curves-to-a-loop-family.md) | Follows a common circle size, the finite annulus net and both transfers from sample curves. | The existence and the geometric annulus estimates remain cited. |
| [Why a small connecting annulus stays small](connecting-annulus-area-under-ricci-flow.md) | Derives the area-growth estimate and checks the two boundary contributions on a flat ring. | The existence and approximation of a minimizing annulus come from the cited proof. |
| [Transporting a loop family and its width across a cut](../carrying-width-through-surgery.md) | Explains the one-sided width estimate and computes a two-interval example. | The deformation of an entire family is supplied by the cited theorem. |
| [Width across zero, one and two restarts](../width-restarts.md) | Compares three finite histories using the same adjusted bound. | A test of restart histories does not supply the geometric jump inequality. |
| [Checking the width zero time in Lean](../width-lean.md) | Checks the rational zero and rejects an increase in adjusted width. | It does not formalize the smooth differential inequality. |
| [A width bound across finitely many restarts](../finite-restarts.md) | Follows the comparison for a finite list of updates. | The update inequalities are inputs. |
| [Finite restart comparison by induction in Lean](../finite-restarts-lean.md) | Checks the list induction and a nine-step example. | It does not admit an infinite or accumulating schedule of cuts. |
| [The two-restart bound as five updates](../two-restart-comparison.md) | Recovers the earlier two-restart comparison from the finite-list model. | It does not derive the real Ricci-flow width estimate. |
| [Specializing the finite-list theorem to two cuts in Lean](../two-restart-lean.md) | Replays the earlier five premises through the finite induction. | The premises remain conditions on a scalar model. |
| [Allowing a small width rise at each restart](../restart-allowances.md) | Tracks explicit additive errors and supplies a counterexample to dropping them. | It does not bound geometric errors at actual surgeries. |
| [The finite allowance bound in Lean](../restart-allowances-lean.md) | Checks the bound with allowances and a false zero-allowance example. | It does not justify the allowances for a flow. |
| [Why the order of width updates matters](../ordered-restarts.md) | Shows that swapping a decrease and a multiplier changes the endpoint. | It does not compare actual surgery schedules. |
| [Checking the endpoint change under a swap in Lean](../ordered-restarts-lean.md) | Checks the update identities and the failed order-independence claim. | It does not formalize a geometric estimate. |
| [Weighting decreases by the multipliers that follow](../weighted-restarts.md) | Gives a finite endpoint calculation using the product of the later multipliers. | The multipliers and decreases are model inputs. |
| [The finite weighted endpoint in Lean](../weighted-restarts-lean.md) | Checks the finite rule and rejects giving different steps equal weights in the example. | It does not establish suitable factors for real surgeries. |
| [Dividing width by the running restart product](../normalized-restarts.md) | Follows the normalized history and treats the zero-product case. | It does not show that a geometric surgery admits this normalization. |
| [Normalized width identities in Lean](../normalized-restarts-lean.md) | Checks the cross-multiplied identity and the positive-product requirement. | It does not check convergence as the number of restarts grows. |
| [When small restart factors accumulate](../restart-product-gap.md) | Computes a product bound and rejects replacing the product by the largest factor. | It does not constrain the number of real surgeries. |
| [Cumulative factors and the largest-factor shortcut in Lean](../restart-product-gap-lean.md) | Checks the integer comparisons and the rational counterexample. | It does not establish any geometric product bound. |
| [Adding the effects of small restarts](../cumulative-restart-effects.md) | Shows how many small factors can yield a persistent gap in the model. | It does not show that such a family occurs in a Ricci flow. |
| [The finite sum bound in Lean](../cumulative-restart-effects-lean.md) | Checks the product comparison, recurrence and exact model gaps. | It does not formalize a limit of Ricci flows. |
| [Bounding the combined restart effect on both sides](../restart-effect-bounds.md) | Compares the sum and the combined effect in a family where both tend to zero. | It does not establish an estimate across geometric cuts. |
| [Both bounds for the combined effect in Lean](../restart-effect-bounds-lean.md) | Checks the product comparison and rejects the false unadjusted lower bound. | It does not establish the model assumptions for a flow. |
| [How pairwise products correct the sum of restart effects](../pairwise-restart-effects.md) | Works the two- and three-term identities and a failing equality. | The worked identities do not supply surgery estimates. |
| [A finite pairwise bound and two exact identities in Lean](../pairwise-restart-effects-lean.md) | Checks the conditional list comparison and its finite product-history application. | It does not supply the inputs from geometry. |
| [Cutoff volume and two-interval width in Lean](../surgery-arithmetic-lean.md) | Checks cubic volume scaling and the two-interval exact zero, with a false variant for each. | It checks arithmetic and leaves the cited surgery and extinction estimates to the literature. |

## 6. Reconstructing the original manifold

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Reconstructing a three-manifold after two surgeries](reconstructing-two-surgeries.md) | Restores three connected-sum factors in a two-event history. | The model assumes the recorded surgery types and supplies no geometric flow. |
| [Connected sums, free products and recovery of a factor](../reconstructing-the-manifold.md) | Explains the fundamental-group argument and checks reduced words by example. | The allowed summands come from the surgery history theorem. |

## Sources, checking and the history of the notes

| Read | What it shows | Where it stops |
| --- | --- | --- |
| [Sources and scope of the formalization](../sources.md) | Identifies the source and evidence for each reported outside result. | A source audit does not substitute for reading the cited proof. |
| [Replaying the local Lean examples](../lean-replay.md) | Lists the exact toolchain, source files and commands for the examples. | The local examples do not implement the external formal proof. |
| [Reading the opening chapters in order](../first-six-chapters.md) | Records what a newcomer needs and the wording repair in the extinction chapter. | It is a reading report, with geometry supplied by the linked chapters. |
| [Chronology of the research notes](../research-summary.md) | Finds the records and examples by date and sequence. | Use the topic order above for the argument itself. |
| [Licences for notes and code](../LICENSE.md) | States the terms covering the original notes and code. | The licences do not certify a mathematical claim. |
