# Rational isogeny discriminants: consequences and verification

Research branch: `research/side-frey-two-isogeny-optimality`.
Base: `1b9187c444631a7887f18b80a284ffe490832830`.

The proof is in [the branch note](../../branches/E-frey-two-isogeny-optimality.md).
This file records the quantitative consequence, reproduction commands, source
normalizations, and the distinction between the proof and the finite checks.
The final records are E3.20–E3.24. An independent hostile AI referee passed
the written deductions, the conditional benchmark proof and the finite
reproduction; see [the detailed review](../reviews/E3-frey-isogeny-hostile-review.md).
The Lean source remains unbuilt draft.

## A conditional numerical consequence

Let `F=n!`, `P_n=prod_{p<=n}p`, and suppose `n>=8` and `F+1=m^2` with
positive `m`. Every curve in the component considered in the branch note has
conductor `P_n`. Write `D_max` for the largest absolute minimal discriminant.
The unconditional deductions from this hypothetical solution give

$$
D_{\max}>F^{11/4}/2^{21}\quad\text{if }(m+1)/2\text{ is square},
$$

$$
D_{\max}>F^{23/8}/2^{35}\quad\text{if }(m+1)/2\text{ is a fourth power}.
$$

These lower bounds do not assert that a further solution exists.

Assume, separately, an exponent-seven Szpiro inequality

$$
|\Delta_{\min}(C)|\le K\operatorname{cond}(C)^7
$$

on the maximizing curves in the relevant subclass, with the same numerical
constant `K` for all of them. Then the following sufficient constants eliminate
the indicated subclasses above the repository's Lean-certified range `n<=100000`:

| Upper normalized factor | Sufficient numerical hypothesis | Consequence |
| --- | --- | --- |
| A square | `K<=10^800000` | No such Brocard solution with `n>100000` |
| A fourth power | `K<=10^875000` | No such Brocard solution with `n>100000` |

The second condition permits a larger constant on a smaller subclass. These
are benchmarks, not established numerical values of a Szpiro constant. They
are not deduced from E1.43 or from ordinary abc. The project's standing
assumptions supply no numerical constant here unless one is explicitly
specified in this normalization. E3.2's analogous sufficient benchmark was
`10^700000`, using the first quotient and exponent `5/2`.

### Proof of the benchmarks

Use `n!>(n/3)^n` and `P_n<=4^n`, as proved in E3.2. The first follows from
integrating `log x` and `e<3`; the second follows by the elementary central
binomial-coefficient induction. The exact integer comparisons

$$
10^{55}>3^{11}4^{28}10^{32},\qquad 10^8>2^{21}
$$

give `(10^5/3)^(11/4)/4^7>10^8`. Thus, for `n>100000`,

$$
\frac{D_{\max}}{P_n^7}
\gt\frac{10^{8n}}{2^{21}}>10^{800000}.
$$

For fourth powers the exact comparison

$$
10^{575}>3^{115}4^{280}10^{351}
$$

gives `(10^5/3)^(23/8)/4^7>10^(351/40)`. For `n>=100000`,

$$
\frac{D_{\max}}{P_n^7}
\gt\frac{10^{351n/40}}{2^{35}}
\ge\frac{10^{877500}}{2^{35}}>10^{875000},
$$

where `10^2500>2^35`. All comparisons are strict, so the non-strict assumed
Szpiro inequalities produce contradictions. The factor `2^35` cannot simply
be omitted when choosing an endpoint.

Combining these implications with P4 leaves only the already known indices
within the corresponding subclasses: among the known roots, only `m=71`
has square upper normalized factor (`36`), and none has fourth-power upper
factor. No further finite Brocard search was performed here.

## Independent exact computation

The finite experiment uses general consecutive-factor Frey models, not new
factorial solution indices. Its input set is the union of:

- `A=+/-32k`, `1<=k<=256`;
- upper factor `b=t^2`, `2<=t<=4096`;
- upper factor `b=s^4`, `2<=s<=4096`.

For the latter two families choose the even signed root `A=b-1` when `b` is
odd and `A=-b` when `b` is even, retain only `32|A`, and deduplicate the union.
There are exactly 3,530 inputs: 491 nonsquare, 992 square but not fourth-power,
and 2,047 fourth-power upper factors.

The producer evaluates the explicit model catalogue, cancels the rational
`j`-invariants, and compares their largest denominators with the closed
parity-dependent maximum formula. The separately written verifier starts
from the cubic and visits every rational order-two kernel of every discovered
curve until its queue is empty. It computes the general Weierstrass invariants
and distinguishes rational isomorphism from quadratic twists. The expected
vertex count is checked only after exhaustion. It also checks conductor
support and the local discriminant relation along every edge.

Both implementations agree on every reduced `j`-invariant, every absolute
minimal discriminant, the maximum, and the numbers of vertices and vertices
with full rational two-torsion. The canonical per-input rows have SHA-256

```
f70e44f3dc7f2e8594a9f2f975508536e9e728536d59c53d23997d7959e41d00
```

The committed summaries retain eleven complete examples and the aggregate
hash; the full exact rows can be regenerated. This is a finite cross-check
of algebra and graph enumeration. The infinite classification and the
identification of `denominator(j)` with the minimal discriminant use the
written proof and the stated primary results.

### Reproduction

From the repository root, using standard-library Python:

```sh
python3 -I scripts/geometry/frey_two_isogeny.py --output /tmp/frey-catalogue.json
python3 -I scripts/geometry/verify_frey_two_isogeny.py --output /tmp/frey-verifier.json --check-producer /tmp/frey-catalogue.json
cmp /tmp/frey-catalogue.json docs/data/E3-two-isogeny-catalogue.json
cmp /tmp/frey-verifier.json docs/data/E3-two-isogeny-verifier.json
```

The verifier's persistent negative controls check recognition of dual
composition, distinguish twists by `2` and `-1` from rational isomorphisms,
and reject mutated counts, hashes and example maxima. For any admissible
individual input, use `--a A` with the verifier. Its `--full-output PATH`
emits every canonical row as JSONL. The producer's `--full-output PATH`
emits a JSON object containing its full case list.

## Primary inputs actually inspected

1. Tim and Vladimir Dokchitser, *Local invariants of isogenous elliptic
   curves*, arXiv:1208.5519v4, Theorem 2.2 and its proof (universal quotient
   and raw discriminants), Section 1.1 and proof of Theorem 5.4 (conductor
   invariance), Theorem 5.1(2) (multiplicative minimal discriminants).
   [Author paper](https://arxiv.org/pdf/1208.5519),
   [DOI](https://doi.org/10.1090/S0002-9947-2014-06271-5).
2. Garen Chiloyan and Alvaro Lozano-Robledo, *A classification of
   isogeny-torsion graphs of Q-isogeny classes of elliptic curves*,
   arXiv:2001.05616v3, Theorem 4.3, Lemma 5.12, Section 6.
   [Author paper](https://arxiv.org/pdf/2001.05616),
   [DOI](https://doi.org/10.1112/tlm3.12024).
3. Keith Conrad, *Proofs by Descent*, Theorem 3.10, Corollaries 3.14,
   3.18 and 3.19, and Appendix A. These supply the classical Fermat
   obstruction used to stop the fourth-power branch.
   [Author proof notes](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/descent.pdf).

All new deductions are unconditional, except for the explicitly introduced
numerical Szpiro inequalities in the benchmark corollary. E3.20–E3.21 are
`derived`; E3.22 is `derived` with its numerical hypothesis explicit;
E3.23 is `computed`; E3.24 is `heuristic` with Lean state `draft`.

## Environment and build scope

The isolated checkout was reconstructed from the exact current-main commit
and all 194 tree objects; all 259 initially materialized blobs matched their
Git object IDs. Direct Git transport lacks credentials. Publication uses the
authorized GitHub connector with branch-head and tree read-back verification.
The referenced external workspace rules are absent; the repository's own
rules and evidence tooling were read.

Lean, Lake and the pinned Mathlib build are unavailable in this environment.
The new Lean source contains algebraic proof attempts with no `sorry` or new
axioms, but has not been compiled or axiom-audited. It remains draft. The
sparse checkout cannot establish a full-project build or complete file-level
gate. The repository's claim-evidence, generated-file, branch-translation,
digest and working-database checks passed. The new Lean file passed the
metadata/source check; this is not compilation. SQLite foreign-key checking
also passed. Main is left unchanged.
