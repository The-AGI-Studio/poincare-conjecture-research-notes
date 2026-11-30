# The three-ball, the three-sphere, and contractible loops

Every loop in a solid three-ball can shrink to a point inside the ball. Yet points on its outer surface have neighborhoods with an edge, unlike any point of the three-sphere. The difference explains why the Poincaré conjecture assumes both simple connectivity and the absence of a boundary.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. We claim no solution of our own. No human mathematician has reviewed this note.

## The two hypotheses

**1. Definition.** A space is simply connected if it is path connected and each loop can be deformed continuously to a point within the space. A three-manifold without boundary has a neighborhood of each point that is homeomorphic to an open subset of three-dimensional Euclidean space. A manifold with boundary also permits charts in the closed half-space, locally cut off by a plane through a boundary point. A closed manifold is compact and has no boundary.

The Poincaré conjecture says that every closed, simply connected three-manifold is homeomorphic to the three-sphere. A homeomorphism is a continuous bijection with a continuous inverse. In particular, it preserves which kinds of neighborhoods occur. [Milnor, official problem description, §1](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf#page=1)

## A loop inside the ball

Use $`\lVert x\rVert`$ for Euclidean length. The closed unit three-ball $`B^3`$ consists of all $`x\in\mathbb R^3`$ with $`\lVert x\rVert\le 1`$. The ball is path connected by straight segments. For any loop $`\gamma`$ in the ball, send every point $`\gamma(s)`$ toward the origin at the same rate. For $`0\le t\le 1`$ the deformation is

```math
H(s,t)=(1-t)\gamma(s),\qquad
\lVert H(s,t)\rVert=(1-t)\lVert\gamma(s)\rVert\le 1.
```

Each intermediate map is a loop, and at $`t=1`$ it is constant. If the basepoint is to stay fixed, replace the origin by the starting point of the loop and use the straight segment from each point to that basepoint. The whole segment stays in the ball by convexity.

**2. Computation.** Start with the boundary point $`(3/5,4/5,0)`$. Halfway through the deformation it is $`(3/10,2/5,0)`$. Its squared distance from the origin is $`1/4`$, so it is now strictly inside the ball. The exact squared distances at the start, halfway point and end are $`1,1/4,0`$. Starting a loop on the surface does not require the deformation to stay on that surface when the space under study is the solid ball.

## What changes at the boundary

At an interior point of the ball a small ordinary open ball fits around it. At a point on the outer surface the local model is a half-ball. To see this at the north pole $`(0,0,1)`$, use the two horizontal coordinates and replace the vertical coordinate by its distance below the surface at those fixed horizontal coordinates. Subtracting this last coordinate from the height of the surface gives the inverse chart. The third coordinate is nonnegative and equals zero on the surface. A rotation gives the same chart at every other boundary point.

**3. Cited theorem. Invariance of domain.** A continuous injective map from an open subset of $`\mathbb R^3`$ to $`\mathbb R^3`$ has open image. If an outer point of the ball had an ordinary three-dimensional chart, the inverse chart followed by inclusion into $`\mathbb R^3`$ would have open image containing that point. Every ambient open neighborhood of the point contains points outside the unit ball. This contradiction makes the boundary intrinsic. [Hatcher, *Algebraic Topology* (2002), Theorem 2B.3](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=181)

## Why the three-sphere is different

The three-sphere $`S^3`$ is the set of $`x\in\mathbb R^4`$ with $`\lVert x\rVert=1`$. Wherever a coordinate is nonzero, choose its sign and omit it. The other three coordinates range over the open unit ball in $`\mathbb R^3`$, and the chosen sign and unit-length equation recover the omitted coordinate continuously. These charts cover the whole sphere. The sphere is the boundary of the four-ball, and as a three-manifold it has no boundary of its own.

To check simple connectivity, cover the sphere by its two complements of opposite poles. Each is homeomorphic to $`\mathbb R^3`$ by stereographic projection, and their overlap corresponds to $`\mathbb R^3`$ with one point removed, which is path connected. Van Kampen makes the fundamental group a quotient of the free product of two trivial groups, so every loop contracts. The straight-line formula from the ball does not supply that contraction on the sphere. At half time it takes any sphere point to squared length $`1/4`$, outside the sphere. [Hatcher, *Algebraic Topology* (2002), Theorem 1.20](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=52)

The three-ball is compact and simply connected, so dropping the no-boundary hypothesis would admit it. It cannot be homeomorphic to the three-sphere. The theorem for general closed, simply connected three-manifolds needs the different argument described in [Ricci flow with surgery and the Poincaré conjecture](ricci-flow-and-poincare.md).

## Appendix. How the computations were checked

With Python 3.13.13, run `python -B checks/three-ball-contraction.py` from the repository root. The script uses fractions to check three rational boundary points at three times, with zero rounding error. Add `--claim-stays-on-sphere` to try preserving unit length under that same deformation. The halfway sample refutes the claim. The script evaluates point coordinates and lengths. The continuous argument and the boundary test are supplied above. [Python file](checks/three-ball-contraction.py)
