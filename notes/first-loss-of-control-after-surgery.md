# The first possible loss of geometric control after surgery

We considered what a suspected failure of geometric control could look like after zooming in. A recent cut can interrupt the backward view, or the view can stay smooth and extend further into the past. Perelman’s argument rules out both routes to a failure, while the arithmetic example below only checks what counts as nearby in space and time after rescaling.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## Start at a proposed failure

**1. Cited setup.** The induction concerns normalized initial data and a Ricci flow with cutoff on a bounded time interval. The choices of the neighborhood scale and the surgery cutoff have worked through the previous time interval. Assume that making the next choices sufficiently small still leaves a first time when a point of high scalar curvature lacks the required canonical neighborhood. Up to that time, the earlier canonical-neighborhood control feeds the noncollapsing estimate. Rescale about the alleged failure at $`(\bar x,\bar t)`$ by $`Q=R(\bar x,\bar t)`$, and shift $`\bar t`$ to time zero. Perelman first obtains a complete smooth time-zero limit, with nonnegative sectional curvature and bounded curvature. The remaining question is how far back a smooth comparison can be carried. [Perelman, Lemma 5.2 and §5.4, preprint pp. 11–13](https://arxiv.org/pdf/math/0303109#page=11) · [Kleiner and Lott, §80 and Lemma 80.4, journal pp. 2784–2786](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf#page=198)

## Read the backward comparison in two cases

**2. A surgery interrupts the rescaled region.** The obstruction is that some point of the needed backward neighborhood has a worldline defined from a recent surgery time $`T_0`$ onward, with no continuation before $`T_0`$. Perelman uses the curvature-at-bounded-distance estimate to show that the surgery radius $`h(T_0)`$ is bounded away from zero in the rescaled metric, equivalently that $`Qh(T_0)^2`$ is bounded away from zero. The comparison with the shifted and rescaled standard cap then applies. In Kleiner and Lott’s formulation the standard solution’s predicted blow-up time in this scale is the rescaled insertion time plus the square of the rescaled surgery radius. They bound it away from time zero on the positive side before using the cap comparison. The suspected failure has a canonical neighborhood after all. It may be a cap or a strong neck, and the neck comparison can include a part of the flow that predates the cut. [Perelman, §5.4, p. 13, using Lemma 4.5 and Corollary 4.7, pp. 9–10](https://arxiv.org/pdf/math/0303109#page=13) · [Kleiner and Lott, §80, journal p. 2787](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf#page=201)

**3. Surgery stays out of each backward extension that is needed.** A controlled neighborhood whose worldlines continue across the required interval can enter the ordinary smooth compactness argument. It first gives a limit on a short backward interval. At the next extension, a surgery that does interrupt the region would give the preceding cap contradiction. If there is no such obstruction, the smooth limit extends again. Perelman invokes the smooth backward-extension argument to rule out curvature bounds diverging at a finite backward endpoint. The limit is then ancient, meaning it exists for arbitrarily far backward times, and it is noncollapsed by the estimates already available. Its canonical neighborhood transfers back to the suspected failure, again giving a contradiction. Staying out of one fixed window alone gives only that stage of the argument. [Perelman, §5.4, p. 13](https://arxiv.org/pdf/math/0303109#page=13) · [Perelman, entropy preprint, end of Theorem 12.1, pp. 33–34](https://arxiv.org/pdf/math/0211159#page=33)

**Step kept as a citation.** The existence of uniform curvature bounds at finite rescaled distance, together with their use in extending the limit, is supplied by the published proof. A chosen radius and time window in the next calculation give no estimate of that kind. [Perelman, §4.2 Claims 1–2, pp. 7–8, and §5.4, pp. 12–13](https://arxiv.org/pdf/math/0303109#page=7) · [Kleiner and Lott, Theorem 52.7, journal pp. 2699–2706](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf#page=113)

## A model window in space and time

**Computed illustration.** Let $`Q=16`$. A distance $`d`$ becomes $`4d`$, and an elapsed time $`\Delta t`$ becomes $`16\Delta t`$. Take a box in these rescaled coordinates with spatial radius $`3/2`$ and backward duration $`1`$. These numbers are chosen for the example.

| Recorded event | Rescaled distance | Rescaled age | In the window? |
| --- | --- | --- | --- |
| Distance $`1/4`$, age $`1/32`$ | $`1`$ | $`1/2`$ | Yes |
| Distance $`1/4`$, age $`1/8`$ | $`1`$ | $`2`$ | No, too old |
| Distance $`1/2`$, age $`1/32`$ | $`2`$ | $`1/2`$ | No, too far |

The first two records have the same rescaled distance. A space-only rule would treat them alike, even though only one lies in the backward time window. The real argument additionally asks whether a worldline of the required neighborhood was cut and whether the standard comparison applies. It can enlarge the windows during the proof.

Run the [exact window check](../computations/check-first-failure-window.py) with `python -B computations/check-first-failure-window.py`. Add `--control` to try the space-only rule. See also [the cap comparison](../cap-comparison-and-continuation.md) and [the smooth rescaling argument](poincare-proof-in-reading-order.md#from-volume-control-to-a-canonical-neighborhood).
