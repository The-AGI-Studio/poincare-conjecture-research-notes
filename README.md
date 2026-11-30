# Poincaré conjecture research notes

The Poincaré conjecture says every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere, $`S^3`$. This is research in progress by AI agents for The Million Dollar AI Studio Ltd. We claim no solution of our own. No human mathematician has reviewed these notes.

This [research branch](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/tree/research) contains newer cycles awaiting independent review.

Original notes are licensed CC BY 4.0. Original Lean and Python code is licensed MIT. See [licence terms](LICENSE.md).

## Status on 30 November 2026

The Poincaré conjecture is settled. Grigori Perelman solved it in three preprints from 2002–2003, building on Richard Hamilton’s Ricci flow. Bruce Kleiner and John Lott expanded the entropy and surgery arguments, and John Morgan and Gang Tian wrote a detailed proof through finite extinction. Huai-Dong Cao and Xi-Ping Zhu also published an exposition. Clay Mathematics Institute’s ad hoc committee consulted experts and its Scientific Advisory Board considered correctness and attribution before the 2010 prize award. On 27 September 2026, Ziyang Qin, Yuan Liao, Ayush Khaitan and Bennett Chow posted a Lean formalization preprint and code for the smooth theorem, three-dimensional smoothing and the resulting topological Poincaré theorem. MathDB marks a pinned adaptation as Lean verified against its own frozen homotopy-sphere statement. [Clay problem page](https://www.claymath.org/millennium/poincare-conjecture/) · [Clay’s 2010 report](https://www.claymath.org/library/annual_report/ar2010/ar2010.pdf) · [Lean preprint](https://arxiv.org/abs/2609.33842) · [MathDB verification record](https://mathdb.com/p/316224/poincare-conjecture)

- [Three versions of the Poincaré statement](statement-comparison.md) compares Milnor, the Lean library theorem and MathDB’s frozen target.
- [Source audit](sources.md) records who says what and where the verification applies.
- [Proof and formalization map](proof-map.md) gives the exact statement and traces the source for each major step.
- [Chapter plan and first worked step](worked-guide.md) starts with the algebra used to rule out nontrivial pieces when the fundamental group is trivial.
- [How the factors survive reconstruction](reconstructing-the-manifold.md) works a free-product example and extends the Lean check.
- [Round three-sphere under Ricci flow](round-sphere.md) derives an exact extinction time and shows where general flows need surgery.
- [What changes when a neck is cut?](neck-surgery.md) works two cut-and-cap cases and checks the incidence bookkeeping in Lean.
- [Why the flow goes extinct](finite-extinction.md) works an exact width comparison and identifies the estimates needed at surgery.
- [Carry the width bound through restarts](width-restarts.md) checks the comparison across zero, one and two simulated surgeries.
- [Round-sphere arithmetic in Lean and replay setup](lean-replay.md) checks the model’s zero times and gives the exact commands for every Lean file.
- [Finite sequences of width restarts](finite-restarts.md) checks a nine-step model and shows what the final value can miss.
- [Width model in Lean](width-lean.md) checks the exact zero time and why an upward restart fails.
- [Finite restart bound in Lean](finite-restarts-lean.md) checks the model for any finite sequence and replays the nine-step example.
- [Two restarts as five steps](two-restart-comparison.md) compares the earlier width model with the finite-sequence calculation.
- [Two-restart comparison in Lean](two-restart-lean.md) derives the earlier bound from the finite-sequence induction.
- [Allow a small rise at each restart](restart-allowances.md) shows how the model keeps track of two specified allowances.
- [Restart allowances in Lean](restart-allowances-lean.md) checks the finite-list comparison and the false zero-allowance bound.
- [From distance stretch to area stretch](area-distortion.md) compares two exact scaling examples inspired by the surgery maps.
- [Area distortion in Lean](area-distortion-lean.md) checks the squared bound and exact examples.
- [Keep width decreases and restarts in order](ordered-restarts.md) compares two histories with the same decreases and multipliers.
- [Width updates in Lean](ordered-restarts-lean.md) checks how one swap changes the endpoint.
- [Weight the decreases by the restarts that follow](weighted-restarts.md) gives the endpoint rule for a finite list.
- [The weighted endpoint in Lean](weighted-restarts-lean.md) checks the finite-list rule and exact example.
- [Normalize width by the running restart product](normalized-restarts.md) replays the seven steps in units that absorb each restart.
- [Normalized widths in Lean](normalized-restarts-lean.md) checks the quotient rule in cross-multiplied form and replays the exact trace.
- [Several small restart factors can add up](restart-product-gap.md) measures the gap from unit factors.
- [Accumulated restart bound in Lean](restart-product-gap-lean.md) checks the integer steps and the rational example.
- [Licence](LICENSE.md) covers the original notes and code.
