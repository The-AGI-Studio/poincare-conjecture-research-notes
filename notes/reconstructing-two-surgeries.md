# Reconstructing a three-manifold after two surgeries

Start with the empty time slice and read two entries in a surgery record in reverse order. In the example, the later entry restores two connected-sum factors and the earlier entry restores a third. This is a model of the topological bookkeeping used after extinction, with the allowed surgery operations supplied by Morgan and Tian.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## What the surgery record must retain

**1. Cited topological rule.** At a singular time, the pre-surgery manifold can be recovered from the post-surgery components together with two-sphere bundles over the circle and closed manifolds of constant positive curvature, using connected sums. The proof identifies two ways the records in this example arise. A whole discarded component can be a connected sum of two real projective three-spaces. At a retained boundary sphere, a punctured real projective three-space can have been replaced by a three-ball. [Morgan and Tian, Proposition 15.3, printed pp. 348–349](https://arxiv.org/pdf/math/0607607#page=351)

## The record read backward

**2. Worked topological model.** Let A, B and C be labels for three copies of the real projective three-space. The labels record their roles, since the copies have the same diffeomorphism type. The history contains two events, at earlier time t₁ and later time t₂.

| Reverse order | What the record says | What was there before the event |
| --- | --- | --- |
| Start after t₂ | The slice is empty. | Read the event at t₂ first. |
| Undo t₂ | One entire component was discarded. It was the connected sum of B and C. | Restore the component B # C. Both factors return together, with no surviving cap to remove at this event. |
| Undo t₁ | At one recorded sphere, the punctured A was replaced by a three-ball. | Remove the interior of that cap from B # C and glue in the punctured A along the boundary sphere. This gives A # (B # C). |

At t₁ there is a specific sphere to reglue. The complement of the cap in B # C and the punctured A each have that sphere as their boundary. Identifying the two sphere boundaries with the connected-sum orientation convention is the connected-sum construction. At t₂ restoring a whole component uses no such identification. These are the punctured-projective-space and whole-component cases from the proof of Proposition 15.3. [Morgan and Tian, pp. 348–350](https://arxiv.org/pdf/math/0607607#page=351)

## What is lost if a cap is left in place

**3. Calculated check.** If the second reverse step is omitted, the same record appears to finish with B # C. Van Kampen’s theorem gives one free factor of order two for each projective-space summand. To see this, the gluing sphere has trivial fundamental group, as does the three-ball used to fill each puncture. Applying van Kampen first to the filled punctures and then to the connected sum gives the free product. Each projective-space group has order two by the antipodal cover of the simply connected three-sphere. [Hatcher, Theorem 1.20, p. 43](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=23) · [Hatcher, Proposition 1.40(c), p. 72](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=52)

There are two choices for the image of each free generator in the cyclic group of order two. Each choice respects the generator’s order-two relation and extends uniquely by the free-product property. Three factors give $`2^3=8`$ homomorphisms, while leaving the cap in place gives $`2^2=4`$. Isomorphic groups have the same number of such homomorphisms, by composition with the isomorphism. The omitted step changes the group as well as the list of labels. [Hatcher, §1.2, pp. 41–43](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=21)

**What the model leaves to the source.** The table assumes the recorded topological operations have occurred. It assigns no metrics or surgery times and makes no claim about realization by the geometric flow. Corollary 15.4 gives the consequence for a genuine surgery history that ends in the empty slice. [Morgan and Tian, Corollary 15.4, pp. 349–350](https://arxiv.org/pdf/math/0607607#page=352)

Run the [factor and homomorphism count](../computations/reconstruct-two-surgeries.py) from the repository root with `python -B computations/reconstruct-two-surgeries.py`. Add `--control` to leave the earlier cap in place and see the check report the missing factor.
