# Independent hostile review and finite certificate verification

**Date:** 2026-12-10.  
**Reviewer:** independent ChatGPT agent `/root/plateau_referee`.  
**Base:** `fbbc55d9492c906d889f8704c818c675826cd9e4`.  
**Outcome:** **passed**, for the written arguments and the finite computations
specified below. This is an AI review; no human review or Lean verification is
claimed.

## Material and mathematical scope

I read `AGENTS.md`, the A6.37–39 claims and their written proofs, and the complete
new note [A-pell-class-number-plateaus.md](../../branches/A-pell-class-number-plateaus.md).
The requested ancestor workspace rules were unavailable in this environment;
the available project instructions and evidence rules were followed. I opened
the primary source [Kaneko–Sakata–Takeuchi, *On the parity of calibers of real
quadratic orders*](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf),
checking its reduction conventions, period parity, and Proposition 2.

The following arguments passed a hostile review for quantifiers, missing
hypotheses, strict inequalities, conductor normalization, and the ramified case.

| Reviewed assertion | Finding |
| --- | --- |
| Dyadic sufficient family | For every `n >= 12`, squarefree factorial kernel `D = 3 mod 8` and `h+(16D) = h+(4D)` imply `r2 = 2`, `b2 = 2`, and scalar order `2^(u-1) > K`. The norm congruence forces `v2(x)=1`; no fundamental coefficient is computed as evidence. |
| Ramified triadic sufficient family | For every `n >= 15`, `D = 3 mod 9` and `h+(36D) = h+(4D)` imply `r3 = 3`, `b3 = 1`, and scalar order `3^v > K`. The factor in the cubing coefficient after removing one factor of 3 is `2 mod 3`, so its valuation is exactly one even at the ramified prime. |
| Finite height cap | The Chebyshev definition bounds every positive Pell exponent. The auxiliary bound `K < n` follows from a prime in `(n/2,n]`, hence `D > n/2`, and `T_n(c)^2 > 2^(n-2) n^n > n!+1`. The treatment of odd `n` uses Bertrand at `floor(n/2)`. |
| Uniform comparison thresholds | The four base cases `12 <= n <= 15` and four-step valuation growth prove `2^(u-1) > n` for all `n >= 12`. The three base cases `15 <= n <= 17`, followed by `q=floor(n/6)` and `3^q > 6q+5`, prove `3^v > n` for all `n >= 15`. |
| Conductors | The base order is `Z[sqrt(D)]`. Its conductor in the maximal order is `f0=2` when `D=1 mod 4`, otherwise 1. Tower level `j` has absolute conductor `f0 p^j`; the `n=21` initial comparison is at conductors 2 and 6. |
| Initial equality versus plateau | `H(p,0)=H(p,1)` determines the rank, not the depth. The depth search starts at `j=1`. At `n=13`, the dyadic sequence is `16,16,32,32`, so an initial equality can precede growth. |
| Ramified false criterion | At `n=12`, `D=231`, the triadic sequence `8,8,24,24` gives `r3=3`, `b3=2`. It refutes the proposed depth criterion using only `3|D` and initial equality. It is not a counterexample to the full `n>=15` nonsquare theorem. |
| Pell index one | The structural families force first rank 2 or 3 while the relevant prime divides `s`. Thus they exclude `k=1`; the stronger finite inequalities exclude all indices up to the cap. |

The initial draft had two wording issues, both corrected before this pass: the
rank formula is explicitly restricted to positive target depth, and the `n=12`
counterexample is explicitly attached to the depth criterion, not to the full
theorem with threshold 15. The generator's form description was corrected from
middle coefficient `+2b` to `-2b` for the root `(b+sqrt(M))/a`; its arithmetic and
the certificate were unaffected.

Neither the congruence alone nor infinitude of either sufficient family is
proved. The class-number equalities remain independently testable hypotheses.
No step in the reviewed deductions uses abc, GRH, or the announced research
hypotheses. Passing this written review does not certify any Lean source.

## Independent computation

The verifier is
[`scripts/arithmetic/verify_pell_plateau_certificate.py`](../../scripts/arithmetic/verify_pell_plateau_certificate.py).
I wrote it without importing the generator or any Pell solver. It uses
different enumeration and counting procedures:

| Component | Producer | Independent verifier |
| --- | --- | --- |
| Primitive reduced forms | Loop over the half middle coefficient, then divisors of `D f^2-b^2` | Loop over the leading coefficient and full even middle coefficient, applying exact discriminant and reduction inequalities |
| Narrow classes | Retain complete ordinary Gauss cycles; weight odd periods by 1 and even periods by 2 | Independently reconstruct every successor and directly count orbits of two Gauss steps |
| Factorial kernel | Prime valuations from Legendre's formula | Form `n!`, then extract its factors by repeated exact division |
| Height cap | Chebyshev recurrence | Binomial identity `T_k(c) = sum_j binom(k,2j)c^(k-2j)(c^2-1)^j` |

Both implementations share the classical reduction theorem and the proved
local-order identities; they do not supply two independent proofs of those
theorems. Neither implementation calculates a fundamental Pell unit or derives
a class number from its regulator.

The complete certificate contains **85 quadratic orders and 30,864 reduced
states**, covering the following **15 factorial indices**:

`4,5,7,8,9,10,11,12,13,14,15,18,21,22,29`.

Every recorded state, successor, narrow class number, relative and absolute
conductor, factorial decomposition, rank, depth, scalar order, finite bracket,
and conclusion flag passed the independent verifier. It also checks that each
radicand is squarefree. The data file has 357,790 bytes and SHA-256
`37eb3c108a52ae81387a8c8f025eaa9a6cd95abb34213ee0ff10009f6c5d38c4`.

| Index or group | Certified conclusion |
| --- | --- |
| `4,5,7` | Known solutions remain accepted by the necessary test: divisors `1,1,2` and caps `1,1,2`. |
| `8,9,10,12,13,14,18` | Exact joint orders exceed the finite caps: respectively `4>2`, `12>2`, `6>4`, `24>3`, `48>2`, `12>3`, `576>3`. |
| `21,22,29` | The single certified triadic order suffices: `81>3`, `81>3`, `729>4`. The other tower is not claimed to have been computed. |
| `11,15` | Joint order 2 does not exceed cap 3; the full exclusion is inconclusive, although Pell index one is excluded. |
| Dyadic family example | `n=13`: independently counted initial classes `16=16`; the dyadic order alone is `16>2`. |
| Ramified family examples | `n=21,22,29`: independently counted initial class equalities `64=64`, `64=64`, `32=32`. |
| Congruence-only negative controls | `n=14` has `D=3 mod 9` but initial classes `8,24`; `n=18` has `D=3 mod 8` but initial classes `16,32`. |

At `n=12`, the triadic order alone equals the cap, `3=3`, and does not give a
strict exclusion. The dyadic or joint order does. This boundary case was
explicitly checked.

## Reproduction and rejected corruptions

From the repository root, with standard-library Python:

```sh
python3 -I scripts/arithmetic/pell_plateau_certificate.py --output /tmp/A6-plateau-replay.json
cmp docs/data/A6-plateau-certificates.json /tmp/A6-plateau-replay.json
python3 -I scripts/arithmetic/verify_pell_plateau_certificate.py --check-corruptions
python3 -I -O scripts/arithmetic/verify_pell_plateau_certificate.py
sha256sum docs/data/A6-plateau-certificates.json
```

The independent verifier completed successfully both normally and with Python
assertions disabled by `-O`; its validation uses explicit exceptions. Six
targeted invalid certificates were rejected: an omitted reduced state, a wrong
narrow class number, a wrong absolute conductor, a reordered cycle, an incorrect
height cap, and application of the `D=3 mod 9` shortcut to the ramified
counterexample `D=231`. The retained `--check-corruptions` option reproduces these
negative checks without performing a full enumeration for each mutation.

This evidence supports `computed` status only for the stated finite records.
The sufficient-condition theorems have a written proof that passed this review,
supporting `derived` status under the repository's rules. No uniform class-number
bound, infinite factorial family, full Brocard classification, or formalized
theorem is certified by this report.
