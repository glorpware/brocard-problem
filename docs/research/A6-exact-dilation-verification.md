# Exact Pell dilation spectrum: evidence and reproduction

This note records the scope of A6.64–A6.69. The deductions are unconditional.
The written proofs and computational outputs were produced and checked by AI
agents. No human review or new Lean-checked theorem is claimed.

## Mathematical evidence

The complete proof is in [A6-exact-dilation-proof.md](A6-exact-dilation-proof.md),
with the claim translations in
[A-pell-exact-dilation-spectrum.md](../../branches/A-pell-exact-dilation-spectrum.md).
A separate agent acted as a hostile referee, checked the small-prime and
normalization cases, and requested corrections to three scope statements.
The final [review](A6-exact-dilation-referee.md) identifies what passed and
what was not reviewed as a machine proof.

The most consequential result is A6.67: for `n>=5`, the relative narrow
class-number profile at every `n`-smooth extension of the target conductor
is `H(sd)/H(s)=gcd(d,B)`, where the generator is fundamental in
`Z[sqrt(n!)]`. After every immediate factorial-prime test has passed,
deeper tests in the same conductor family cannot supply a further
obstruction. The counterexample at `n=4,d=9` shows that the threshold
cannot be dropped.

The source audit opened Sanna's Theorem 1.5, Corollaries 1.6–1.7 and
Lemmas 2.1/2.3, and Kaneko–Sakata–Takeuchi's Proposition 2. The latter
states the wide class-number formula; the proof note explicitly converts
it to the narrow formula using positive-unit indices, and handles the
conductor-two base order. These are source-backed mathematical inputs,
not a claim that the present specialization was stated in those papers.

## Two independent exact computations

Both programs use Python's standard library. They share the classical
Pell/continued-fraction correspondence and exact integer arithmetic, but
do not import one another or share implementation functions.

| Component | Primary program | Independent verifier |
| --- | --- | --- |
| Factorial prime exponents | Legendre's formula and a sieve | Trial division of each integer factor |
| Fundamental positive unit | Full integer convergents through the first positive norm-one convergent | Modular convergents through one complete period, squared when the period gives norm minus one |
| Local scalar order | Direct recurrence modulo each prime, then exact depth lifting | Strip prime factors from a directly verified return multiple; certify every remaining prime divisor is necessary |
| Minimal target-order exponent | LCM from ranks and depths | LCM of certified scalar-return orders modulo `p^w` |
| Uncapped valuations | Existing rank/depth formula evaluated at `h*a` | Adaptive modular coefficient recurrence, increasing precision until all tested residues are nonzero |
| Final comparison | Compares all rows, orders, coefficients modulo `n!`, and 61,440 valuations | Independently produces its full record |

For the independent order certificate, the program first checks that
`p^w*(p²-1)` is a scalar-return exponent by modular powering. It then
divides out prime factors whenever the smaller exponent still returns.
The final certificate includes `y_t=0 (mod p^w)` and
`y_(t/l)!=0 (mod p^w)` for every prime `l|t`. Scalar-return indices
form a subgroup, so these nonvanishing tests prove minimality. There
are 950 such witnesses in the retained output.

For exact valuations, the independent verifier computes the target-order
coefficient modulo `p^e`: it divides by the known `p^w` part of `s` and
inverts the remaining part. It iterates powers directly. If any residue
is zero, it doubles the precision before reading a valuation. Thus the
verification does not assume the new valuation law it is testing.

No large target-order unit is expanded except the small seed controls.
The primary program retains the base-order integer units; the verifier
keeps modular units and continued-fraction period certificates. This
avoids trying to print a target-order coefficient with an enormous
exponent. The work took less than a second per program in the recorded
environment, but no general polynomial-time discovery claim is made.

## Exact finite scope

- Indices: every `4<=n<=55`, inclusive (52 indices).
- Prime profiles: every prime `p<=n`, totaling 512 profiles.
- Exponent controls: every `1<=a<=120` in the target order.
- Gcd and coprime-spectrum controls: 6,240 per method.
- Uncapped valuations compared between methods: 61,440.
- Full-law cases with `n>=5`: all 61,200 agree with A6.65.
- Exceptional `n=4,p=3`: exactly the 40 multiples of three have
  `v3(B_a)=v3(a)+1`; all other cases obey their stated law.
- Initial continued-fraction periods: 54,645 steps in the verifier;
  its adaptive re-evaluations bring the total to 883,466.

The 34 compatible indices are

```text
4,5,7,10,12,13,14,17,21,22,23,24,25,26,28,30,31,32,
35,36,38,39,40,41,42,43,45,46,47,50,51,52,53,54
```

The 18 incompatible indices are

```text
6,8,9,11,15,16,18,19,20,27,29,33,34,37,44,48,49,55
```

The complete positive-depth signature passes but the terminal-prime
criterion fails at exactly these five indices in the stated range:

| `n` | Obstructing terminal prime | Minimal target-order exponent `h` |
| ---: | ---: | ---: |
| 8 | 5 | 4 |
| 9 | 5 | 12 |
| 19 | 11 | 1080 |
| 44 | 23 | 3766102179840000 |
| 55 | 53 | 319452838421004288000000 |

The familiar seeds at 4, 5 and 7 are retained. At 10 the minimal seed is
`r=4096575,t=4301`, so its infinite compatible family supplies a
counterexample to inferring Brocard solvability from the criterion.
At 12 the minimal exponent is 24 and exact dilations also exist.
These examples lie within known finite Brocard searches; no search
range is extended. The class-number ratios in these outputs are
derived from unit indices. **No class numbers were independently counted.**

## Reproduce the retained outputs

Run from the repository root:

```sh
python3 scripts/arithmetic/verify_pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-independent.json
python3 scripts/arithmetic/pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-primary.json --compare docs/data/pell-exact-dilation-independent.json
```

The second command aborts if any compared field or valuation differs.
The complete outputs are committed. A replay into temporary paths was
compared byte for byte with them; details and hashes are in
`../data/pell-exact-dilation-validation.json`.

## Lean and project-check boundaries

`lean/PellExactDilationDraft.lean` is a standalone, one-theorem source for
the elementary fact that the fundamental Pell coefficient divides every
nonnegative Pell coefficient. Its API names were checked against the
pinned Mathlib commit `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`,
`Mathlib/NumberTheory/Pell.lean`. It has no proof placeholders or added
axioms. It is not the full spectrum or class-number theorem.

No Lean or Lake executable is available in this environment. The source
is **unbuilt and unaudited**, stays outside the generated project root,
and supports no `formalized` status. It can be checked later with the
pinned toolchain using `lake env lean PellExactDilationDraft.lean`, then
an explicit axiom audit; this command was not run here.

The checkout is sparse, materialized through the GitHub connector because
ordinary Git transport lacks credentials. Its base commit, all tree
objects and each materialized blob were hash-checked. Consequently a
complete repository file-presence check and integrated Lean build were
not claimed. Validation instead checks the full claim database's evidence
requirements and foreign keys, preservation of pre-existing records,
the generated index, new branch translations, all local digests, and
the changed scripts and artifacts. The existing generated Lean root and
audit are unchanged.

The repository references external `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md`, which were absent. No substitute
instructions were invented. The available repository AGENTS and claim
tooling conventions were followed.
