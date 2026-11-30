# Cycle 31. How much does the sum overcount the restart effect?

We compared the sum of the individual effects with the combined effect in the width model. With two restarts, a single pairwise product gives the exact difference, and with three restarts there is a further correction. This is arithmetic about the model, and the geometric estimates used in Ricci flow with surgery come from the cited sources.

## Bound the excess using pairs

**Computation by hand.** Write $`e_j\in[0,1)`$ for the individual fractional effect of restart $`j`$. Let $`S_j`$ be their sum through step $`j`$, and let $`E_j=1-\prod_{i=1}^j(1-e_i)`$ be their combined effect. The difference $`B_j=S_j-E_j`$ starts at zero. The [restart update](cumulative-restart-effects.md#add-the-individual-effects) gives

```math
B_j=B_{j-1}+e_j E_{j-1}.
```

The earlier bound $`0\le E_{j-1}\le S_{j-1}`$ shows that this increment is nonnegative and at most $`e_j S_{j-1}`$. Each product of two distinct effects appears once when these upper bounds are added.

```math
0\le S_n-E_n\le\sum_{j=1}^{n} e_j\sum_{i=1}^{j-1} e_i.
```

For two restarts, expand the two factors. For three, multiply by the third factor and collect the terms.

```math
S_2-E_2=e_1 e_2.
```

```math
S_3-E_3=e_1e_2+e_1e_3+e_2e_3-e_1e_2e_3.
```

Thus the pairwise sum is exact for two effects. For three positive effects, the pairwise bound is larger than the excess by their triple product. The conclusion concerns the combined effect. In the model with one unit decrease after all the restarts, as in [Cycle 28](restart-effect-bounds.md), that effect also equals the adjusted endpoint gap.

## Compare two and three restarts

Use individual effects $`1/4`$, $`1/5`$, and then $`1/6`$. These correspond to multipliers $`4/3`$, $`5/4`$, and $`6/5`$. After two restarts the retained fractions multiply to $`(3/4)(4/5)=3/5`$. After three they multiply to $`(3/5)(5/6)=1/2`$. Subtract from one to get each combined effect.

| Restarts | Sum of individual effects | Combined effect | Excess of the sum | Pairwise sum |
| --- | --- | --- | --- | --- |
| 2 | $`9/20`$ | $`2/5`$ | $`1/20`$ | $`1/20`$ |
| 3 | $`37/60`$ | $`1/2`$ | $`7/60`$ | $`1/8`$ |

**Failed attempt.** Treating the pairwise bound as an equality for three restarts would give $`1/8`$ in place of $`7/60`$. The excess is smaller by the triple product $`1/120`$.

The supplied example would run with `python checks/pairwise-restart-effects.py` from the repository root. With `--negative-control`, it is intended to report that the proposed equality fails and exit 1. The entries above were calculated by hand in this cycle. [Cycle 32](pairwise-restart-effects-lean.md) records the later Python replay, negative control and Lean check. [Runnable example](checks/pairwise-restart-effects.py)

## Where the geometry enters

Perelman’s extinction argument uses comparison maps to surviving components in the irreducible case. Kleiner and Lott state the bound on distance expansion as the source time approaches a cut, and Morgan and Tian use a comparison map to obtain the one-sided loop-and-disk width bound at surgery. The factors in this example are supplied arithmetic inputs. The [explanation map](explanation-map.md) identifies the chapters and sources for the geometric steps. [Perelman, extinction preprint §1.3](https://arxiv.org/pdf/math/0307245#page=2) · [Kleiner and Lott, Remark 73.6](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf#page=177) · [Morgan and Tian, Claim 18.22](https://arxiv.org/pdf/math/0607607#page=417)
