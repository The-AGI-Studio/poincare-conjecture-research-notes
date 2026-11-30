# Contracting a family of short loops

A short loop can slide back to the point where it starts, and the same construction works continuously across a whole family. The points where the loops end up can still trace out an essential sphere, even when the loops already have length zero. This is why Morgan and Tian use a hypothesis about spheres as well as a length bound in the finite-extinction argument.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## Contract the loops together

**1. Cited construction.** Let $`(X,g)`$ be a compact Riemannian manifold. Choose $`\rho>0`$ below its injectivity radius, and let $`\Gamma:S^2\to\Lambda X`$ be a continuous family of $`C^1`$ loops of length less than $`\rho`$. Here $`\Lambda X`$ is the free loop space with its $`C^1`$ topology. Fix a parameter $`s_0\in S^1`$ and write $`f(a)=\Gamma(a)(s_0)`$. Every point on the loop is at distance less than $`\rho`$ from $`f(a)`$, since the intervening part of the loop has length at most the whole loop. Each point therefore has a unique inverse exponential vector in the normal ball at $`f(a)`$. [Morgan and Tian, arXiv text, §3.1 and Lemma 18.27, printed pp. 411 and 415–416](https://arxiv.org/pdf/math/0607607#page=414) · [Short-loop contraction, pp. 415–416](https://arxiv.org/pdf/math/0607607#page=418)

For $`0\le u\le 1`$, move each point along its unique radial geodesic:

```math
H(a,u)(s)=
\exp_{f(a)}\!\left((1-u)\exp_{f(a)}^{-1}\!\bigl(\Gamma(a)(s)\bigr)\right).
```

The inverse exponential map depends smoothly on the two points on the domain where their distance is below $`\rho`$. The displayed composition therefore depends continuously on $`(a,u)`$ as a $`C^1`$ loop, by the chain rule in charts and compactness of the parameter circle. At $`u=0`$ it is the original family; at $`u=1`$ it is the family of constant loops at $`f(a)`$. At $`s=s_0`$ the vector is zero at every stage, so the marked point stays fixed during each contraction. A loop that was constant stays fixed as a loop. The intermediate loops are in the free loop space, which is the space where the homotopy is required. [Morgan and Tian, proof of Lemma 18.27, p. 416](https://arxiv.org/pdf/math/0607607#page=419)

**2. Cited topological conclusion.** If $`\pi_2(X)=0`$ in the component containing the family, the sphere $`f`$ can be contracted in that component. Taking constant loops along that contraction shows that $`\Gamma`$ is nullhomotopic as a family. The two contractions do different jobs. The first removes variation around each loop. The second removes variation over the parameter sphere. Morgan and Tian use the result after the second homotopy groups of surviving components have vanished. It rules out the alternative in which every member of a family representing a nonzero class becomes sufficiently short. [Morgan and Tian, Proposition 18.9, printed p. 406, and application of Lemma 18.27, printed p. 417](https://arxiv.org/pdf/math/0607607#page=409) · [Application, p. 417](https://arxiv.org/pdf/math/0607607#page=420)

## A sphere of loops of length zero

**3. Example and failed shortcut.** Take $`X=S^2\times S^1`$ and fix $`b\in S^1`$. For each $`a\in S^2`$, let $`\Gamma(a)`$ be the constant loop at $`(a,b)`$. Every loop has length zero. Yet evaluation at $`s_0`$ followed by projection onto the first factor sends this sphere of loops to $`a\mapsto a`$. A nullhomotopy of the loop family would give a nullhomotopy of the identity of the two-sphere by composition. The identity has degree 1 and a constant map has degree 0, and degree is invariant under homotopy. This same evaluation map shows the sphere $`a\mapsto(a,b)`$ is nontrivial in $`\pi_2(X)`$. [Hatcher, §2.2, properties of degree, p. 134](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf#page=38)

## A calculation on an octahedron

**4. Computation.** Use the boundary of an octahedron for the parameter sphere. Its six vertices are the signed coordinate axes, and its eight faces each choose one sign of each axis. The face sum oriented outward has zero boundary because every edge occurs twice in opposite directions. The identity preserves its eight oriented faces. A map sending every vertex to the same vertex collapses every face, so the induced simplicial two-chain is zero. The script checks these chain counts; the homotopy argument above uses the cited degree properties. [Hatcher, §2.1, simplex boundaries, p. 105](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf#page=9) · [Degree, p. 134](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf#page=38)

Run the [octahedron check](../computations/check-short-loop-sphere.py) with `python -B computations/check-short-loop-sphere.py` from the repository root. Add `--control` to replace evaluation and projection by a map to one vertex. The check rejects this replacement. See the [extinction bridge](curve-shrinking-and-finite-extinction.md) for where the geometric argument makes every loop short.
