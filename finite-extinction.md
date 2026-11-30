# Chapter 5. Why the flow goes extinct

We tested a simplified model for a quantity that measures the width of a space while it shrinks. In the model, the adjusted width reached zero at an exact time, and an artificial upward jump at a restart broke the comparison. The model explains the final calculation, while the published geometric argument supplies the estimates for a real manifold.

## What width measures

Think of moving a sheet through a space. A sweepout is a whole family of maps of a two-sphere, with the end maps collapsed to points. Each family has a most expensive slice, measured by its energy. The width is the infimum of that cost over all families representing the chosen homotopy class. Colding and Minicozzi construct near-minimizing sweepouts whose slices with area sufficiently close to the width are close, in their varifold distance, to a collection of harmonic spheres. The area variation and Gauss–Bonnet supply the negative constant, while a lower bound on scalar curvature supplies the term proportional to the width. [Colding and Minicozzi, Theorems 1.4 and 1.8 and §1.1](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

For the sphere-sweepout width $`W(t)`$, their inequality at regular times is a bound on the upper forward rate of change. Here $`C>0`$ depends on the starting metric.

```math
D^+W(t)\le -4\pi+\frac{3}{4(t+C)}W(t).
```

Multiply by the positive factor $`(t+C)^{-3/4}`$ to absorb the width term. The resulting decrease per unit time is at least $`4\pi(t+C)^{-3/4}`$. For a stretch starting at time zero, integration gives

```math
(T+C)^{-3/4}W(T)\le C^{-3/4}W(0)-16\pi\bigl((T+C)^{1/4}-C^{1/4}\bigr).
```

If the component and its sweepout class persist, the adjusted width stays nonnegative. The expression on the right eventually becomes negative. At that point a surviving component cannot satisfy the bound. The model’s zero gives a time bound under its assumptions. To conclude that the entire flow becomes empty, the geometric argument must account for the surviving components through surgery. [Colding and Minicozzi, Theorem 1.4 and Corollary 1.7, pp. 2541–2543](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf#page=5) · [Perelman, extinction preprint, §§1.1 and 1.3–1.4](https://arxiv.org/pdf/math/0307245#page=1)

## Run the model

**Computation.** Set $`C=1`$, use a unit decay term in place of $`4\pi`$, and start at width $`2`$. The equation and its rescaling are

```math
w'(t)=-1+\frac{3w(t)}{4(1+t)},\qquad
u(t)=(1+t)^{-3/4}w(t)=6-4(1+t)^{1/4}.
```

Sample at $`x=(1+t)^{1/4}`$ so the script can use only fractions. At $`x=1,5/4,3/2,7/4`$ the adjusted widths are $`2,1,0,-1`$. The zero is at $`t=(3/2)^4-1=65/16`$. The negative value belongs to the extended comparison curve. A real geometric width is nonnegative. Run `python checks/width-example.py` to check the four samples against the model equation and verify one restart with no upward jump. [Runnable script](checks/width-example.py)

**Failed attempt.** Keeping the smooth inequality on each interval while allowing an upward jump does not justify the original bound. The option `python checks/width-example.py --negative-control` changes the adjusted width from `1` to `2` at `t=369/256`. It reports the jump and exits 1.

## What has to survive surgery

| Input | Where it enters | Source |
| --- | --- | --- |
| A common scalar-curvature lower bound $`R\ge -3/(2(t+C))`$ on both sides of surgery | The smooth maximum-principle estimate supplies the coefficient of $`W`$. The surgery region has positive scalar curvature, so inserting caps preserves this lower bound. | [Colding and Minicozzi, equation (1.11) and discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) |
| A comparison map onto the relevant retained component with length distortion tending to one as pre-surgery time approaches the cut | In the irreducible-component argument, the map transports the class used for width. A map expanding lengths by at most $`1+\varepsilon`$ increases the energy of each sphere by at most $`(1+\varepsilon)^2`$. Apply this to nearly minimizing families and let $`\varepsilon\to0`$ to bound post-surgery width by its left lower limit. | [Perelman, surgery §4.4](https://arxiv.org/pdf/math/0303109#page=8) · [Perelman, extinction §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) · [Colding and Minicozzi, discussion after Corollary 1.7](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf) |
| Finitely many surgeries in each bounded time interval | Add the inequalities over successive smooth stretches. At each cut the integrating factor has the same value on both sides, so the width comparison introduces no positive jump term. The surgery construction bounds the number of cuts using a lower bound on volume removed per surgery over that interval. | [Kleiner and Lott, §57.2, Remark 73.5 and Lemma 73.7](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf) |

Perelman’s original route uses families of contractible loops and areas of spanning disks. Its disk-area estimate gives $`-2\pi`$ in place of the sphere estimate’s $`-4\pi`$. Morgan and Tian give an explicit one-sided width inequality at each surgery in Proposition 18.18, using the near-distance-decreasing maps of Proposition 15.12 along a surviving component. Their Chapter 18 first treats the two-sphere classes, then tracks the remaining obstruction along paths of components. These topological steps connect the width estimate to the entire flow. The fraction calculation above models the scalar comparison. [Perelman, Lemma 1.2 and §§1.3–1.4](https://arxiv.org/pdf/math/0307245) · [Morgan and Tian, Proposition 15.12 and Chapter 18](https://www.claymath.org/wp-content/uploads/2022/03/Ricci-pdf.pdf) · [Chapter 6](reconstructing-the-manifold.md)

[Carry the width bound through several restarts.](width-restarts.md)
