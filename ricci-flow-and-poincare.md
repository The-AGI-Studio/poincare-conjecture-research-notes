# Ricci flow with surgery and the Poincaré conjecture

We traced how the published argument gets from a closed three-manifold with contractible loops to a three-sphere. A flow with surgery exists, its last components disappear in finite time, and the cuts identify the topology of the starting manifold. This note explains how those results fit together and gives an example of the group calculation at the end.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. We claim no solution of our own. No human mathematician has reviewed this note.

## The question

Let $`M`$ be a closed, simply connected topological three-manifold. Must it be homeomorphic to $`S^3`$, the unit sphere in four-dimensional Euclidean space? Perelman answered yes by developing Hamilton’s Ricci flow through singularities and establishing finite-time extinction in the required case. We follow the chain in Morgan and Tian’s exposition, with references back to Perelman. [Milnor, official description, §1](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf#page=1) · [Clay Mathematics Institute](https://www.claymath.org/millennium/poincare-conjecture/)

**1. Definition.** Closed means compact and without boundary. Simply connected means path connected with every loop contractible, or equivalently that the fundamental group $`\pi_1(M)`$ is trivial. In Ricci flow a Riemannian metric $`g(t)`$ evolves by $`\partial_t g=-2\mathrm{Ric}(g)`$, where $`\mathrm{Ric}(g)`$ is its Ricci curvature tensor. Surgery cuts along selected two-spheres, caps the retained boundaries, and starts smooth evolution on the retained pieces. Write $`M_t`$ for the time slice at time $`t`$, after surgery when there is a cut at that time. Extinction means that $`M_t`$ is empty for all sufficiently large $`t`$. [Morgan and Tian, Introduction §1](https://arxiv.org/pdf/math/0607607#page=9) · [Perelman, surgery preprint, §4.4](https://arxiv.org/pdf/math/0303109#page=8)

## The results and how they connect

**2. Cited theorem. Smoothing.** Moise’s theorem gives a compatible smooth structure on a closed topological three-manifold. It applies to $`M`$ and leaves its topology and fundamental group unchanged. On the resulting smooth manifold one can choose a Riemannian metric. [Moise (1952), statement in Qin, Liao, Khaitan and Chow (2026), Theorem 1](https://arxiv.org/html/2609.33842v1#S1)

**3. Cited theorem. Existence with surgery.** Morgan and Tian’s Theorem 15.9 extends an initial controlled flow with surgery for all time with suitable cutoff parameters. Corollary 15.10 supplies such a flow from a normalized metric on a compact three-manifold with no embedded real projective plane with trivial normal line bundle. For $`M`$, simple connectivity gives orientability. A global normal to such a plane, together with the ambient orientation, would orient the plane, which is impossible. Start from a smooth metric and multiply it by a sufficiently large constant, as in the proof of Corollary 15.10, to bound the initial curvature and ensure the required lower bounds on ball volumes. Choose cutoff parameters as in that corollary. This supplies the normalized flow required in statement 4. [Hatcher (2002), Proposition 3.25](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=243) · [Morgan and Tian (2007), Definition 4.10](https://arxiv.org/pdf/math/0607607#page=96) · [Theorem 15.9 and Corollary 15.10](https://arxiv.org/pdf/math/0607607#page=356)

In Perelman’s construction, high-curvature neighborhood estimates identify the local shapes that allow surgery. The cutoff argument locates strong necks in the relevant horns. After the cut the comparison with a standard evolving cap applies on a controlled region and time interval, with an alternative if a later cut removes the region. Noncollapsing and the recovery of canonical neighborhoods let the construction continue. These estimates are the analytic input to statement 3. [Perelman (2002), §12.1](https://arxiv.org/pdf/math/0211159#page=32) · [Perelman (2003), §§4.3–4.5](https://arxiv.org/pdf/math/0303109#page=8) · [Proposition in §5.1 and §§5.2–5.4](https://arxiv.org/pdf/math/0303109#page=11)

**4. Cited theorem. Finite extinction.** Morgan and Tian’s Theorem 18.1 takes the flow of statement 3 with a compact connected normalized initial manifold whose fundamental group is a free product of finite groups and infinite cyclic groups. It gives an empty time slice at some finite time. The trivial group is itself a finite group, so $`\pi_1(M)`$ meets this condition. Theorem 18.1 obtains extinction by bounding geometric quantities along the flow, including the comparison on the two sides of a surgery. [Perelman (2003), Theorem 1.1 and §1.3](https://arxiv.org/pdf/math/0307245#page=1) · [Morgan and Tian (2007), Theorem 18.1](https://arxiv.org/pdf/math/0607607#page=402) · [Claim 18.22](https://arxiv.org/pdf/math/0607607#page=417)

**5. Cited theorem. Read the surgery history backward.** Morgan and Tian’s Corollary 15.4 applies to the controlled flow in statement 3. Part (1), with the empty slice from statement 4, expresses the connected initial manifold as a connected sum of spherical space forms and two-sphere bundles over the circle. Part (2) gives the three-sphere when the initial manifold is simply connected. Here is the group argument behind that last inference. [Morgan and Tian (2007), Corollary 15.4](https://arxiv.org/pdf/math/0607607#page=352)

Cut a connected sum into collared punctured summands. The overlap at a gluing sphere is homotopy equivalent to a simply connected two-sphere. Capping a punctured summand with a ball also gives a simply connected overlap and preserves its fundamental group. Van Kampen’s theorem therefore makes the group of the connected sum the free product of the summand groups. For each factor, the identity on that factor and the trivial homomorphism on every other factor give a retraction by the universal property of the free product. Composing with the inclusion is the identity, so every factor injects.

The total group is trivial, so every factor is trivial. A two-sphere bundle over the circle has a nontrivial fundamental group. Lift one circuit of the base to a path, then join its endpoints inside the connected starting fibre. The resulting loop projects to a generator of the circle group. A spherical space form is a quotient of $`S^3`$ by a freely acting finite group. Since $`S^3`$ is simply connected, the group of this covering is the quotient’s fundamental group. It must be trivial, and each space-form summand is therefore $`S^3`$. A connected sum with $`S^3`$ restores the ball removed from the other summand. Thus the initial smooth manifold is diffeomorphic to $`S^3`$, which gives the asserted homeomorphism of the topological manifold. [Hatcher (2002), free products and Theorem 1.20](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=50) · [Hatcher, circle group](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=38) · [Hatcher, covering classification](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=76) · [Morgan and Tian, Introduction](https://arxiv.org/pdf/math/0607607#page=8)

## One calculation by hand

**6. Computation.** In the free product of cyclic groups of orders two and three, let $`a`$ and $`b`$ be the respective generators. In the word $`ababba`$, the two adjacent copies of $`b`$ combine, giving $`a b a b^2 a`$. Retraction onto the first factor leaves three copies of $`a`$, hence $`a`$. Retraction onto the second leaves three copies of $`b`$, hence the identity. Both calculations use exact residues with zero rounding error.

The two retractions together do not recover every word. Using both projections as a test for equality would wrongly identify $`ab`$ with $`ba`$. They have the same two projections and different reduced words. The retraction used in statement 5 only needs to recover elements already in its own factor.

## What this repository explains

| Step | Treatment in these notes |
| --- | --- |
| Smooth structure and initial metric | Cited in statement 2. The [proof map](proof-map.md) gives the context. |
| Finding a neck and replacing it with a cap | The [neck](recognizing-an-eligible-neck.md) and [cutoff](restart-after-a-cut.md) notes explain the geometric criteria and the surgical operation. The cylinder and its volume illustrate the scales. |
| Continuation through singular times | The [continuation note](cap-comparison-and-continuation.md) explains the alternatives after a cut and cites the noncollapsing argument. Its cap model illustrates the length and time scales. |
| Extinction | The [width note](carrying-width-through-surgery.md) explains how the comparison is used across a cut. The family-deformation estimate is cited, and the scalar model illustrates the final contradiction. |
| Reconstruction | Statement 5 cites the topological surgery classification and explains the final deduction. The [reconstruction note](reconstructing-the-manifold.md) works through the free-product algebra. |

The analytic construction and the loop-family deformation still need the cited proofs. The clearest places to expand are the reduced-volume estimate for paths meeting a fresh cap and the uniform length and curvature bounds in the family deformation. Neither is supplied by the arithmetic examples. [Perelman, surgery preprint, Lemma 5.3](https://arxiv.org/pdf/math/0303109#page=12) · [Morgan and Tian (2015), correction to §19.2](https://arxiv.org/pdf/1512.00699#page=1)

## References

- Grigori Perelman, *The entropy formula for the Ricci flow and its geometric applications* (2002), §12.1. [Text](https://arxiv.org/pdf/math/0211159#page=32)
- Grigori Perelman, *Ricci flow with surgery on three-manifolds* (2003), §§4–5. [Text](https://arxiv.org/pdf/math/0303109#page=7)
- Grigori Perelman, *Finite extinction time for the solutions to the Ricci flow on certain three-manifolds* (2003), §1. [Text](https://arxiv.org/pdf/math/0307245#page=1)
- John Morgan and Gang Tian, *Ricci Flow and the Poincaré Conjecture* (2007), Chapters 4, 15 and 18. The links above use the authors’ 2006 manuscript and its theorem numbers. [Manuscript, Chapter 15](https://arxiv.org/pdf/math/0607607#page=345) · [Authors’ correction to Chapter 19](https://arxiv.org/pdf/1512.00699#page=1)
- Allen Hatcher, *Algebraic Topology* (2002), §§1.1–1.3 and §3.3. [Free products and van Kampen](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=50) · [Orientability](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=243)
- Ziyang Qin, Yuan Liao, Ayush Khaitan and Bennett Chow, *A Lean Formalization of the Hamilton–Perelman Proof of the Three-Dimensional Poincaré Conjecture* (2026), Theorem 1 for the smoothing statement. [Text](https://arxiv.org/html/2609.33842v1#S1)

## Appendix. How the computations were checked

With Python 3.13.13, run `python -B checks/free-product-example.py` from the repository root. It reproduces the residue pair `(1, 0)` and checks 31 words of length at most four and 961 ordered pairs of those words. With `--negative-control` it rejects reconstruction of a word from its two projections by comparing `ab` and `ba`. These checks trust Python’s integer arithmetic and the listed word-reduction procedure. The local [Lean file](lean/retract.lean) checks the implication from a left inverse to injectivity for functions; see the [replay guide](lean-replay.md) for Lean 4.8.0 and the dependencies. The general free-product construction and the cited geometric theorems come from the references above. [Python file](checks/free-product-example.py)
