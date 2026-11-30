# A worked guide to the Poincaré conjecture

Imagine trying to pull a loop tight without lifting it from the space it lies in. On a two-sphere the loop can contract. On the surface of a torus, there are loops that cannot. In John Milnor’s official description, the Poincaré conjecture says that every closed, simply connected three-dimensional manifold is homeomorphic to the three-sphere. The table follows the proof and outlines exercises for each stage. The worked exercise below develops the retraction used in the connected-sum argument. [Clay overview](https://www.claymath.org/millennium/poincare-conjecture/) · [Proof and formalization map](proof-map.md)

For the sequence of model calculations and Lean checks, see the [research summary](research-summary.md).

| Chapter | Worked example | Reading |
| --- | --- | --- |
| 1. What a loop can tell you | Compare a contractible latitude on a two-sphere with a loop winding once around a torus. Explain how the three-sphere differs from a solid three-ball. | [Read Chapter 1](three-ball-and-three-sphere.md) · [Milnor, §1](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf) |
| 2. How a metric moves | Derive the round three-sphere scaling $`g(t) = (1-4t)g(0)`$ from the Ricci flow equation for unit initial radius. Calculate the exact extinction time $`t = 1/4`$. | [Read Chapter 2](round-sphere.md) · [Hamilton](https://doi.org/10.4310/jdg/1214436922) · [Liao](https://mathdb.com/abs/2611.00062) |
| 3. What a singularity looks like up close | Rescale a product cylinder $`S^2 \times \mathbb{R}`$ and track its sectional curvatures. Use it to motivate the neck model. | [Kleiner and Lott](https://arxiv.org/abs/math/0605667) |
| 4. What surgery changes | Compare a separating cut in a connected sum with a nonseparating sphere cut in $`S^2 \times S^1`$. Record what capping does in each case. | [Read Chapter 4](neck-surgery.md) · [Perelman’s surgery preprint](https://arxiv.org/abs/math/0303109) · [Liao](https://mathdb.com/abs/2611.00062) |
| 5. Why the flow goes extinct | Apply an integrating factor to a simplified width inequality. Identify the extra facts that let the real inequality survive surgery. | [Read Chapter 5](finite-extinction.md) · [Perelman’s extinction preprint](https://arxiv.org/abs/math/0307245) · [Morgan and Tian](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) |
| 6. How the original manifold is recovered | Work through the retraction onto a factor of a free product. Apply it to the connected-sum argument and explain the role of smoothing. | [Read Chapter 6](reconstructing-the-manifold.md) · [First exercise below](#first-exercise-why-a-nontrivial-factor-cannot-disappear) · [Lean topological endpoint](https://github.com/qinz1yang/differential-geometry/blob/788efe97894474c032de6dfb1289d515f613d15a/DifferentialGeometry/Topology/ThreeManifold/Poincare.lean) |
| 7. What Lean checked | Compare three statements side by side: Milnor’s formulation, the library theorem and MathDB’s frozen target. Trace where each hypothesis enters. | [Milnor](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf) · [Lean preprint](https://arxiv.org/abs/2609.33842) · [MathDB](https://mathdb.com/p/316224/poincare-conjecture) |

## First exercise: why a nontrivial factor cannot disappear

**Candidate lemma.** Let $`i : A \to B`$ and $`r : B \to A`$ satisfy $`r(i(a))=a`$ for every $`a`$. If any two elements of $`B`$ are equal, any two elements of $`A`$ are equal. Lean’s `Subsingleton` expresses this condition. For a group the identity already guarantees there is an element, so in this setting it means the group is trivial.

Take $`a,a' \in A`$. The two images $`i(a)`$ and $`i(a')`$ coincide by the hypothesis on $`B`$. Apply $`r`$ to both sides and use its defining equation:

```math
a = r(i(a)) = r(i(a')) = a'.
```

**Connection with the proof.** If $`B = G * H`$, the free product of two groups, use the inclusion of $`G`$ for $`i`$. The universal property supplies $`r`$ by acting as the identity on $`G`$ and sending $`H`$ to the identity element of $`G`$. The same argument applies to $`H`$ and to each factor of a finite free product. After van Kampen gives the free product of the connected-sum factors’ fundamental groups, triviality of the total group forces each factor’s group to be trivial. The file below checks the retraction implication. The free-product construction, van Kampen and the manifold statements remain inputs from the cited literature. [Liao’s reconstruction exposition](https://mathdb.com/abs/2611.00062)

**Small case.** In the two-element group $`C_2=\{1,s\}`$ the elements $`1`$ and $`s`$ differ. If $`C_2`$ is a free-product factor, the retraction would send equal images of $`1`$ and $`s`$ back to equal elements. Because $`1`$ and $`s`$ differ, their images must differ too. The whole free product therefore has at least two elements.

**Failed shortcut.** A map into a one-element set can collapse distinct elements. For example, both Boolean values map to the sole element of `Unit`. No return map can recover both original values from that single point. The Lean file checks this counterexample. The cycle’s failed attempt to skip the return-map hypothesis is recorded below.

### Reproduce the local check

Run `lean lean/retract.lean` with Lean 4.8.0. The file uses Lean’s bundled core library. The `#print axioms` commands report each declaration’s axiom dependencies.

**Cycle 1 run.** The authoring lane reports two successful Lean 4.8.0 runs and empty axiom lists for both declarations. The repository provides the source and replay command. An independent reviewer later replayed both the original file and its expanded version with Lean 4.8.0. Both runs exited zero and every declaration in each file reported no axiom dependencies. [Chapter 6](reconstructing-the-manifold.md) extends the file with the injectivity implication.

The following scratch attempt tried to get equality of the inputs from a constant function. Lean rejected it. The marked justification already requires the equality it is trying to recover.

```lean
example : Subsingleton Bool := by
  constructor
  intro a b
  exact congrArg (fun _ : Bool => ()) (show a = b from rfl)
```

In the authoring lane’s run, Lean rejected the scratch example because `rfl` supplied `a = a` where the inner justification required `a = b`. The accepted counterexample in [the Lean file](lean/retract.lean) confirms the underlying issue by ruling out every proposed return map.
