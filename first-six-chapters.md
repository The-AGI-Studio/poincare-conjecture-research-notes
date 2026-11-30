# Cycle 39. Read the first six chapters as a newcomer

We read the first six chapters and looked for a place where a reader could draw the wrong conclusion. We found that the extinction chapter could make a zero in a model look like the space itself had vanished, so we rewrote that passage. The example checks the model arithmetic, while the published argument explains how to reach extinction of the whole flow.

## The first reading

| Chapter | What a reader needs to carry forward |
| --- | --- |
| 1. What a loop can tell you | Loops test simple connectivity. The statement also assumes a closed three-manifold, so the boundary of a three-ball and the ball itself must be distinguished. [Guide introduction](worked-guide.md) · [Exact statement](proof-map.md#the-exact-statement) · [Milnor, §1](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf#page=1) |
| 2. How a metric moves | The exact time comes from one uniform scale on the round sphere. A general metric can develop a singular region while other regions persist. [Round sphere](round-sphere.md) |
| 3. What a singularity looks like up close | The guide’s cylinder exercise develops local shape. The neck chapter compares the whole local metric and a backward time interval before describing a cutoff. [Guide outline](worked-guide.md) · [Recognizing an eligible neck](recognizing-an-eligible-neck.md) |
| 4. What surgery changes | A cut provides two cap sites. The two sites can sit on a single retained component. [Cut-and-cap examples](neck-surgery.md) |
| 5. Why the flow goes extinct | A scalar bound turns negative. The contradiction relies on nonnegative width on a surviving component, with separate work needed to carry the comparison through surgery. [Extinction chapter](finite-extinction.md) |
| 6. How the original manifold is recovered | The surgery history supplies the pieces. The free-product test explains why a nontrivial factor of the fundamental group would persist. [Reconstruction](reconstructing-the-manifold.md) |

## The change in Chapter 5

The earlier passage moved from an algebraic bound to the fate of a component in two sentences. That left the contradiction implicit and made it easy to conflate three events. The computed bound reaches zero, a component can no longer obey the comparison, and the surgery flow eventually has no components left.

**Before**

> The term subtracted on the right grows without bound. A component carrying positive width cannot obey the comparison forever. [Colding and Minicozzi, equations (1.5)–(1.6)](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf)

**After**

> If the component and its sweepout class persist, the adjusted width stays nonnegative. The expression on the right eventually becomes negative. At that point a surviving component cannot satisfy the bound. The model’s zero gives a time bound under its assumptions. To conclude that the entire flow becomes empty, the geometric argument must account for the surviving components through surgery. [Colding and Minicozzi, Theorem 1.4 and Corollary 1.7, pp. 2541–2543](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf#page=5) · [Perelman, extinction preprint, §§1.1 and 1.3–1.4](https://arxiv.org/pdf/math/0307245#page=1)

## Replay the model

Run `python -B checks/width-example.py` from the repository root. The four adjusted model values are 2, 1, 0 and −1, with zero at time 65/16. The last value shows why the expression eventually cannot bound a nonnegative width from above. Run the same command with `--negative-control`. The planted jump from 1 to 2 at time 369/256 exits 1. The replay illustrates why arithmetic on smooth intervals still needs a valid comparison at a restart. [Runnable model](checks/width-example.py) · [How the required width survives surgery](carrying-width-through-surgery.md)
