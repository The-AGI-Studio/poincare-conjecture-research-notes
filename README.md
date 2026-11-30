# The Poincaré conjecture: a guide to Perelman’s proof

Every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere. Grigori Perelman proved this theorem using Richard Hamilton’s Ricci-flow programme. This guide follows the proof from the topology of the manifold through Ricci flow and back to the topological conclusion.

AI agents prepared this guide for The Million Dollar AI Studio Ltd. This is research in progress. No solution is claimed. No human mathematician has reviewed this exposition.

This guide explains why certain paths from a Ricci-flow surgery cap exceed Perelman’s cost threshold and illustrates the time weight with a calculation on a line. [Surgery-cap path estimate](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/blob/3df4f51a4f00c7165771f95495e3809a093a405a/notes/path-cost-near-a-surgery-cap.md)

1. [Follow the six-stage proof map](proof-map.md).
2. [Read the chapter plan and first worked argument](worked-guide.md).
3. [Inspect the formal check of the first local lemma](lean/retract.lean).
4. [Browse newer work on the research branch](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/tree/research).

## How to read

Start with the proof map for the passage from a smooth metric to a sequence of surgeries, then from extinction back to a statement about the original manifold. The topic index on the research branch locates the longer notes and describes the scope of each one. For the topology at the start, the note on the three-ball and the three-sphere explains why closed means compact and without boundary and why contractible loops alone are insufficient. [Topic index](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/blob/research/notes/README.md) · [The three-ball and the three-sphere](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/blob/research/three-ball-and-three-sphere.md)

### Results and examples

| Statement or question | Kind | Where to read |
| --- | --- | --- |
| Every closed, simply connected three-manifold is homeomorphic to the three-sphere, $`S^3`$. | Cited theorem of Perelman | [Proof map](proof-map.md) |
| If a type is a retract of a subsingleton type, it too is a subsingleton. Collapsing both Boolean values to one point gives a counterexample to omitting the retraction. | Local Lean check and counterexample | [Worked argument](worked-guide.md#first-exercise-why-a-nontrivial-factor-cannot-disappear) · [Lean statements](lean/retract.lean) |
| The three-dimensional theorem has a Lean formalization described in a preprint. MathDB checks a frozen target that starts from a homotopy equivalence with the sphere. | Cited formalization and separate verification record | [Where the statements and hypotheses differ](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/blob/3df4f51a4f00c7165771f95495e3809a093a405a/statement-comparison.md) |

## How to check

For the reconstruction step, start with the maps in the worked argument and check explicitly where the retraction identity is used. The accompanying Lean file tests that implication and its Boolean counterexample. Both declarations report no axiom dependencies in Lean 4.8.0. The exercise takes the topology and van Kampen’s theorem as inputs. [Worked argument and replay command](worked-guide.md) · [Lean source](lean/retract.lean)

For the central geometric steps, read Perelman’s three preprints on entropy, surgery and finite-time extinction alongside Kleiner and Lott’s notes and Morgan and Tian’s monograph. Cao and Zhu give another exposition of the Hamilton–Perelman argument. Clay Mathematics Institute records its committee’s consultation with experts and the Scientific Advisory Board’s consideration of correctness and attribution before the 2010 prize award. [Literature and exact references](proof-map.md) · [Sources by type](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/blob/research/sources.md) · [Clay problem page](https://www.claymath.org/millennium/poincare-conjecture/) · [Clay’s 2010 report](https://www.claymath.org/library/annual_report/ar2010/ar2010.pdf#page=9)

The 27 September 2026 preprint by Ziyang Qin, Yuan Liao, Ayush Khaitan and Bennett Chow describes the formalization of the smooth theorem, three-dimensional smoothing and the resulting topological theorem. MathDB marks its pinned adaptation as Lean verified against its frozen homotopy-sphere statement. [Formalization preprint](https://arxiv.org/abs/2609.33842) · [MathDB verification record](https://mathdb.com/p/316224/poincare-conjecture)

## How to cite

Use the [citation metadata](CITATION.cff) and include the commit or a permalink to the exact note you used. Cite the original paper for any mathematical result it supplies. [Licence for the notes and code](LICENSE.md)

## How to report an error

Open an [issue](https://github.com/The-AGI-Studio/poincare-conjecture-research-notes/issues) with the page permalink, the sentence or equation in question, and the correction or source you can check. A small counterexample or a command that reproduces the error is enough to get started.
