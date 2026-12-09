# Independent integration audit of K4.10–K4.18

**Verdict: PASS.** No outstanding mathematical-scope, registry, fingerprint,
generated-file, numerical-report, or local-link inconsistency was found in
the final integration reviewed on 2026-12-09.

Reviewer: OpenAI ChatGPT, agent `/root/branch_audit`. Starting research commit:
`8c917711c72549c8e9c4e9da50c7b905cdc10032`. This is an integration audit of
the research branch, not a human peer review or a whole-project Lean
verification. The reviewer did not commit, publish, or modify the registry,
proofs, numerical scripts, or certificates during this audit.

## 1. Scope and independence

The audit compared the new claims and evidence records in
[claims.sql](../../claims.sql) with the three full mathematical notes, their
separate review records, the adjacent computation note and certificate, the
Lean helper and audit source, [the branch exposition](../../branches/K-gamma.md),
[README](../../README.md), [the AI digest](../../ai/K.md),
[the generated index](../../INDEX.md), the literature additions, and
[the final-round record](K4-final-round.md). It also checked the new
cross-references from [the first-round record](K4-verification.md).

The separate mathematical reviews remain the evidence for the written
proofs. This reviewer authored the power-weighted note and contributed the
first-round numerical implementations; their independent mathematical and
computation reviews were supplied by other agents. This record independently
checks the integration of those artifacts rather than presenting a second
independent review of the reviewer's own proofs. The multiple-base and
resonance statements received this reviewer's separate source and mathematical
reviews before this integration audit.

No million-index computation, whole-project Lean build, or full Python test
suite was rerun for this audit. The read-only checks below concern the exact
artifacts and their recorded evidence.

## 2. Claim statements, hypotheses, and evidence scope

| Claims | Independently checked integration condition | Result |
| --- | --- | --- |
| K4.10 | The target is the phase-dependent adjacent law, with fixed real base greater than one. The rectangle bound is uniform over locations, lengths, and endpoints; its implicit constant is not numerically evaluated. | PASS |
| K4.11 | Each tolerance is held fixed across its entire observation horizon, including the two members of each pair. The general relative asymptotic requires the arc-area/discrepancy ratio to tend to infinity. The equal power-window example retains \(c>0\), \(0<\alpha<1/6\), the exact cluster interval, and the density-jump transition. | PASS |
| K4.12 | The relation lattice concerns reciprocal logarithms of a fixed finite family of real bases. Full independence is equivalent to their rational independence. Pairwise independence does not establish a larger independent family, and no assertion is made for the integer triple \(2,3,5\). | PASS |
| K4.13 | The unconditional effective rate concerns two fixed multiplicatively independent integer bases at least two. The finite bound applies to positive integer horizons and cutoffs; the constants are conservative. | PASS |
| K4.14 | The polynomial rate retains \(c>0\), \(\kappa\ge1\), and the lower bound at every nonzero integer frequency. Its example uses the specified real bases. The required polynomial lower bound is not asserted to have been established here for \(2,3\). | PASS |
| K4.15 | The exponent is fixed before the horizon tends to infinity. All real exponents are included; the regimes are rotating cluster laws for \(s<1\), progression Haar for \(s=1\), and the exact initial-term-weighted atomic law for \(s>1\). | PASS |
| K4.16 | A single exponent \(s_N\) is used throughout each weighted measure. Every real sequence tending to one is covered. The bound is uniform for \(3/4\le s\le5/4\), at each fixed character, and compares with \({\bf1}_{A=B=0}\), including nonzero resonant characters. | PASS |
| K4.17 | Adjacent pairs use starts \(1,\ldots,10^6\), hence factorial indices through \(10^6+1\). Counts are for adjacent factorials in one base, distinct from same-index intersections between bases. The finite computation and floating-point illustration have separate evidence scopes. | PASS |
| K4.18 | The finite algebraic identities use Lean's total real logarithm and division for arbitrary real inputs. Analytic interpretation specializes to positive values, bases greater than one, and integer coefficients. Only these helper identities have targeted Lean checks. | PASS |

The final-round summaries preserve these restrictions. In particular, they
do not replace horizon-fixed shrinking windows by index-varying tolerances,
infer an event-probability rate from a fixed-character bound, interchange
fixed-exponent and triangular-exponent limits, or classify the summable
regime as a continuous equidistribution law. They make no novelty claim or
new Brocard exclusion.

## 3. Registry and generated files

I loaded the committed-format SQL into an in-memory SQLite database.
`PRAGMA integrity_check` returned `ok`, and `PRAGMA foreign_key_check`
returned no violations. Each of K4.10–K4.18 has a passed review record and
the corresponding recorded sources. The computed claim additionally has
the stated range and two different numerical methods.

Comparison with the starting commit showed only the following row additions;
every existing row in these tables is preserved:

| Table | Added rows |
| --- | ---: |
| Claims | 9 |
| Computations | 1 |
| Dependencies | 10 |
| Reviews | 9 |
| Sources | 31 |

Eight new claims have status `derived`; K4.17 has status `computed`.
K4.18 has Lean state `draft`, and K4.8 remains `derived` / `draft`.
The resulting totals are 45 derived and 26 computed claims. The counts of
255 formalized and 322 heuristic claims are unchanged. No new claim has
been promoted to `formalized`.

The ten new dependency edges agree with the recorded proof inputs:
K4.10 uses K4.6; K4.11 uses K4.10 and the exact window K4.8;
K4.12–K4.14 use the exact resonance helper K4.18; K4.15 uses K4.6 and
K4.9; K4.16 uses K4.6; and K4.17 uses K4.8. The external analytic inputs
and the self-contained deductions in the new notes are recorded as sources.
These additions introduce no cycle or reliance on an unreviewed new claim.

Using the repository's rendering functions on the in-memory SQL, I reproduced
`INDEX.md`, `lean/Brocard.lean`, and `lean/Audit.lean` byte-for-byte.
The generated root imports the new helper; the generated audit includes its
registered resonance declaration. The separate targeted audit includes both
new declarations. Generating these files is not evidence that the whole
project was compiled.

| Reviewed integration artifact | SHA-256 |
| --- | --- |
| `claims.sql` | `6d46f756c35594e95396e20010e3604d9e7ef6b5d6df12135be13ffc3e9aba65` |
| `INDEX.md` | `304aa3752a504d7a6378216482d516fc8552978a7a48e1f48a1ab5eaeeeb5080` |
| `lean/Brocard.lean` | `64d41f323851662408855bc8eea76371654a97467771a2880a31611c7ab25e11` |
| `lean/Audit.lean` | `beca1e884a272770d3c5da2eb72da63649e79554092dd2c19f9b5989a0c2aaf3` |

The versioned Arias de Reyna citation has the correct title and locator:
[arXiv:2407.02094v1](https://arxiv.org/pdf/2407.02094v1), Lemma 5 on
printed pages 4–5. I checked the PDF locator directly. The registry and
literature record distinguish the primary second-derivative input from
the constants subsequently derived in the repository. The other new
source entries agree with the inspected locations recorded in the proof
notes and their independent reviews.

## 4. Exact reviewed bytes and later annotations

I checked every replacement in
[K4_round2_review_annotations.json](../../data/K4_round2_review_annotations.json).
Each recorded final hash matches the current file. Reversing the declared
replacements in memory recovers these exact reviewed hashes:

| Proof note | Reviewed SHA-256 |
| --- | --- |
| `K4-quantitative-pairs.md` | `a3830c12d95c93157bf992a75ef7c66cc3d4bba7579fafdeaa062845406bac27` |
| `K4-multiple-bases.md` | `3e72f6bfd740c509dc956bb378763336b2e2475ab13dc2b4f6ca1f1b613499fc` |
| `K4-weighted-sampling.md` | `a6af2ec97e4c7013a2ae3f258b9561d80232b085b0369c4a1c798c662137bacb` |

Each recovered fingerprint is the one recorded in the corresponding
independent review. The changes are precisely the declared evidence-status
prose, with no change to mathematical text or source attribution. The
annotation manifest itself has SHA-256
`1a297beada4c4ca808a211cc644763b8bab7a3d40bbde0dc7e2842d4162c4eb5`.

The Lean helper received one separate comment-only change to satisfy the
claim-header convention: `K4.18:` became `Claim K4.18:`. Reversing only
that replacement reproduces its originally reviewed SHA-256
`b4a8d27a41e917ed0f3f46fd76780d91d50257b05dd46b760829bf98ecd28b5a`.
Its final SHA-256 is
`779c1f0958228a25c0f0df172f71561396de4e1a3e4add2712a0c2c557352423`.
The proof, statements, hypotheses, and imports are byte-for-byte unchanged.
The [resonance-review addendum](K4-resonance-review.md) records both
fingerprints and preserves the passed verdict. Its audit source is unchanged.
The final-round record explicitly identifies this separate annotation and
the subsequent final-byte targeted build.

## 5. Frozen numerical artifacts and report consistency

The four original K4.4 scripts and `data/K4_counts_1000000.json` are
byte-for-byte identical to the starting research commit. All nine artifact
hashes in [K4-pair-computation-review.md](K4-pair-computation-review.md)
match their current files, including the new driver, tests, report, note,
plot source, and figure. Both reports' embedded source hashes match their
respective four scripts.

Without rerunning the numerical methods, I independently checked the full
adjacent report for the following consistency properties:

- Exactly 134 distinct increasing snapshot horizons, equal to the four
  declared cutoffs and the two exact integer cycle grids.
- Last factorial index equal to the last starting index plus one at every
  snapshot.
- Agreement of the two retained pair-stream digests at every snapshot.
- Counts between zero and the horizon, monotone in horizon and tolerance;
  both saturated tolerances count every pair.
- All four 10% summary rows and all sixteen final tolerance counts agree
  with the computation note and integration summaries.
- The declared total comparisons are 16,000,000 adjacent indicators and
  16,000,016 marginal indicators, with zero mismatches.

In particular, the final 10% counts are 77,276 for base two and 28,819 for
base three. The report retains the same eight exact small-index fallback
calls and the disclosed arithmetic assumptions. A matching report hash or
matching total is not treated as an independent proof of its million-index
execution; the mathematical enclosure review, per-event comparison code,
root's complete run, and separate exact-arithmetic controls provide that
recorded evidence. The two enclosure methods share the documented Decimal
runtime dependency.

The optional plot remains an ordinary floating-point rendering of certified
finite counts and an analytically truncated profile. Its Fourier tail bound
does not purport to certify floating-point roundoff or a numerical constant
in the asymptotic discrepancy theorem.

## 6. Links, tooling evidence, and final boundaries

I checked local file destinations throughout the K4 proof and review notes,
the modified integration documents, README, the branch exposition, and the
generated index. The K4 section anchor and both literature-section anchors
resolve. The final `git diff --check` was clean.

The integration agent reports 87 passed Python tests, successful Ruff lint
and formatting checks, strict mypy success on 74 source files, and a
repository checker result of zero errors and zero warnings. This reviewer
did not rerun those test and lint suites. I independently checked the
registry rendering and report/fingerprint properties described above.

The pinned toolchain file specifies Lean 4.24.0, and the pinned Mathlib
revision is `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`, agreeing with the
final-round record. The integration agent reports successful targeted
compilation of the final K4.18 bytes and axiom audits of both declarations,
with only `propext`, `Classical.choice`, and `Quot.sound`. The whole-project
gate remains pending; neither the registry nor its summaries claim that
this round passed it.

No correction remains outstanding. This PASS covers the integrated
hypotheses, evidence labels, recorded dependencies, source identities,
generated outputs, certificate consistency, and links. It does not extend
the mathematical statements to growing blocks, unrestricted moving
tolerances, the factorial-relative unit-shift scale, or a new result on
solutions of the Brocard equation.
