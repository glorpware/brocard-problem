# Independent hostile review of the expanded Pell plateau results

**Date:** 2026-12-10.  
**Reviewer:** independent ChatGPT agent `/root/plateau_expansion_referee`.  
**Branch:** `research/a6-pell-class-number-plateaus`.  
**Research base:** `fbbc55d9492c906d889f8704c818c675826cd9e4`.  
**Pre-expansion branch commit:** `8aad62000781e96b00bcda2db56108b18659f599`.  
**Outcome:** **passed** for the mathematical statements and finite evidence
specified below. This is an AI review, not a human review or a Lean build.

## Material and external inputs checked

I read the repository instructions, its research/referee guidance, A6.37–44 in
`claims.sql`, the relevant original proofs, and both expanded notes:

- [Imaginary mirror certificate](../../branches/A-pell-structural-plateaus.md).
- [Exact valuations and additional towers](../../branches/A-pell-multiprime-plateaus.md).

The requested ancestor files `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` were absent. The available repository rules
and evidence requirements were followed. I edited no mathematical draft or
claim record; this report is my only repository edit.

I independently opened these primary sources:

- Georges Gras, *On p-rationality of number fields. Applications – PARI/GP
  programs*, Publications mathématiques de Besançon 2019/2, 29–51,
  [DOI 10.5802/pmb.35](https://doi.org/10.5802/pmb.35),
  [published PDF](https://www.numdam.org/item/10.5802/pmb.35.pdf),
  especially Example 1.5 and §5.1.3, together with the definition and regulator
  exact sequence in §1. The source supplies the real-quadratic mirror criterion
  and the normalized local-regulator consequence used in A6.45. No conjectural
  distribution statement from that paper is used.
- Kaneko, Sakata and Takeuchi,
  [*On the parity of calibers of real quadratic orders*](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf),
  §§1–2 and Propositions 1–2. Proposition 1 expressly includes nonfundamental
  real discriminants, which is essential for the genus divisor at the integer
  order when its maximal-order conductor is two.
- Peter Stevenhagen, *Rédei reciprocity, governing fields and negative Pell*,
  [DOI 10.1017/S0305004121000335](https://doi.org/10.1017/S0305004121000335),
  §2 and Theorem 2.1, for the narrow genus rank in the counterexample.

Published inputs are accepted as cited mathematics. This review checks their
precise application and the new deductions; it does not claim to reprove their
class-field-theoretic foundations.

## Mathematical findings

| Claim | Review finding |
| --- | --- |
| A6.45 | The cited mirror criterion applies to the real quadratic maximal order. For squarefree positive `D>1`, its residue alternative is exactly `D != 6 mod 9`. Triviality of the mirror 3-class group is equivalent to `3` not dividing its ordinary class number. |
| A6.46 | The passage to `Z[sqrt(D)]` is correct. Its positive-unit index is one except possibly for `D=5 mod 8`, where it is one or three. The four local rank/depth cases in the note follow with the stated conductor losses. |
| A6.47 | The certified triadic divisor `3^max(v-lambda(D),0)` is valid in every allowed residue case. Exclusion uses the strict integer comparison with the Chebyshev cap. The thresholds `15`, `18`, and `24` follow from explicit base cases and the stated valuation growth. Every successful comparison excludes Pell index one. |
| A6.48 | The exact valuation conditions `b_p<=w_p` and `v_p(R)<=w_p-b_p+v_p(r_p)` are necessary and sufficient for the selected positive local valuations. The formula for `k_min` and its multiplier coprimality condition are correct. |
| A6.49 | For `p|f`, the ratio `t_(pf)/t_f` is one or `p`, and the corresponding class-number ratio is `p` or one. Late class-number growth therefore gives a genuine exact-coefficient obstruction. If every immediate ratio is one, the admissible powers are precisely `t_f*a` with `gcd(a,f)=1`. |
| A6.50 | At a ramified prime `p>=5`, initial class-number equality forces rank `p` and seed depth one. The final binomial term has valuation at least two, preventing the exceptional cancellation possible at three. The uniform inequality for `n>=4p` is correct, including the separately treated prime five. |
| A6.51 | Each one-order test, `p` not dividing `H(p)` and `H(p)<pG`, forces initial equality because the only two initial ratios are one and `p`. The genus divisor is correctly specialized to both maximal and nonmaximal base orders. The general upper-class-number inequality has the correct direction and is strict where exclusion is asserted. |
| A6.54–56 | All three proposed simplifications have the stated counterexamples. These refute the simplified criteria, not the correctly qualified sufficient theorems. |

### Sensitive steps examined

In the unramified mirror argument, the maximal-order full unit and its
positive norm-one generator differ by a power of one or two. Both residue
exponents used to compare their principal powers are prime to three. Taking
a common multiple of those exponents preserves the valuation of the
difference from one. The identity

\[
(a+b\sqrt D)^2-1=2b\sqrt D(a+b\sqrt D)
\]

then transfers the normalized local valuation to `v3(b)=1`. This handles a
norm-minus-one full unit without assuming its square is the original full
generator. Cubing to pass through conductor two increases the unramified
seed depth by exactly one.

In the ramified case `D=3 mod 9`, a maximal-order norm-minus-one unit is
impossible modulo three. The normalized regulator consequence gives a
coefficient prime to three before the first cubing. After removing the first
factor of three, the cubic coefficient multiplier is two modulo three.
Thus the maximal rank/depth is `(3,1)`; a conductor index of three changes
the integer-order rank to one while retaining depth one. The exceptional
residue `D=6 mod 9` is not included in this argument.

For exact coefficient valuations, I checked both directions of the
parametrization, including prime factors of the rank lcm outside the selected
set. The restriction to `w_p>0` and the use of the **fundamental** generator
are material. An arbitrary positive global unit supports the earlier
divisibility witness but does not support this exact-valuation deduction.
The known `n=7` solution and its nonfundamental-unit counterexample correctly
illustrate that distinction.

The mixed-conductor statement is exact for selected valuations, not a
sufficiency theorem for the Brown equation. The displayed mixed-conductor
ratio at `n=15` is explicitly derived from the certified separate towers;
the draft does not claim an independent enumeration at that much larger
mixed conductor.

## Finite evidence reviewed and reproduced

I read both new complete-form implementations. The producer uses leading
coefficients, prime-power square roots, and CRT. The verifier uses middle
coefficients, a polynomial-value factor sieve, and Cipolla roots. The latter
does not import the producer. For real orders, the producer weights ordinary
cycle lengths, while the verifier directly counts two-step orbits.

The two enumeration domains are exhaustive: the usual reduced-form
inequalities bound all possible coefficients; the modular-root method
enumerates the complete residue sets, and the factor-sieve method enumerates
all divisor pairs. In the sieve, all prime factors up to the square root of
the largest polynomial value are removed, so a remaining factor is prime.
Boundary conventions for imaginary forms, primitivity, absolute conductors,
successor permutations, and cycle coverage were checked.

I ran the complete independent verifier with Python optimization enabled,
including its six deliberate corruptions. It passed with:

| Evidence | Verified scope |
| --- | ---: |
| Factorial indices | Every `n=4,...,50` (47 indices) |
| Distinct imaginary mirror fields | 44 |
| Reduced positive definite forms | 2,514,254 |
| Real quadratic orders | 42 |
| Reduced real states | 1,960,861 |
| Odd ramified `(n,p)` cases | 18 |
| Mirror finite exclusions | 16 |
| Odd ramified finite exclusions | 16 of the 18 cases |

The manifest is a compact **reproduction manifest**: it retains exact counts,
canonical hashes of complete form sets, and the real ordinary-cycle cover
representatives and lengths. It does not retain every form as a JSON row.
Verification regenerates every form and checks the complete sets and cover;
the hashes are not treated as stand-alone class-number proofs.

The 16 mirror exclusions are
`9,20,21,22,24,25,29,30,31,32,38,39,41,42,45,50`.
Each uses its own exact finite height bracket and strict divisor comparison.
The two odd ramified negative cases are `(34,11)` and `(39,13)`, where the
initial class number grows by the corresponding prime. Other tested primes
can still exclude the same index.

For an additional independent small check, I wrote a direct double loop over
all leading and middle coefficients, without modular-root or sieve code. It
agreed on the complete positive-form counts at discriminants
`-7,-15,-56,-323323,-235144,-1723528,-3231615`, giving respectively
`1,2,4,64,176,224,1024`. Bounded elementary checking also confirmed minimal
integer Pell units at `D=5,21,42`, used only to establish the three small
counterexamples. No unit was used as input to a positive family certificate.

I also reran the old 85-order certificate verifier with its six corruptions,
and the new exact-signature replay under `-O`. The replay agrees with direct
enumeration for 7,776 synthetic rank/depth/target profiles, testing exponents
one through sixty, and with all fifteen retained factorial cases. Known
solutions `4,5,7` remain locally admissible. At `11` the triadic seed overshoots
the target; at `15` the two-adic valuation lock conflicts with the triadic
rank. These are exact contradictions, not false strict-height comparisons.

The reviewed data hashes are:

```text
A6-plateau-expansion.json
27f3430741225039eb92d7ee10b63e49060415f0e76eeff4df4030ba3696aa76

A6-exact-valuation-signatures.json
82deb6c1acb10a330a648adc929c4ac541ec1af6a84d04081345dfcd797dc867
```

Their sizes at review were 110,343 and 10,493 bytes. The interpreter used was
Python 3.12.16.

## Reproduction of the review runs

From the repository root:

```sh
python3 -I scripts/arithmetic/verify_pell_plateau_certificate.py --check-corruptions
python3 -I -O scripts/arithmetic/verify_pell_plateau_expansion.py --check-corruptions
python3 -I -O scripts/arithmetic/pell_exact_valuation_signature.py --check-output docs/data/A6-exact-valuation-signatures.json
sha256sum docs/data/A6-plateau-expansion.json docs/data/A6-exact-valuation-signatures.json
```

The new verifier rejects a wrong imaginary class number, wrong imaginary form
hash, wrong absolute conductor, omitted real cycle, ignored exceptional
ramified residue, and incorrect height cap. Validation remains active under
`-O`. The exact-signature replay pins its old class-number input by SHA-256;
the separate old verifier establishes that input's arithmetic.

After the full run, annotations, docstrings, and exact-field schema checks were
added without changing the enumeration arithmetic. I separately checked those
final schema checks against every manifest record, reran all metadata checks,
and reran all six corruptions; all passed. The manifest bytes were unchanged.

## Corrections and limits

The review requested a wording correction: the mirror criterion permits more
residue cases than the earlier ramified family, but no inclusion between the
two sufficient families was proved. The draft was corrected accordingly.
The five-adic example at `n=18` correctly uses `v5(18!)=3`, target depth one,
and order `5>K=3`; an earlier informal order of twenty-five was corrected
before this review passed.

The conclusions support the stated `derived`, `computed`, and `refuted`
statuses, with A6.45's precise external input supported by its opened primary
publication. They do not establish infinitude of the factorial families,
uniform coverage of all large indices, or any extension of the existing
numerical exclusion range for the Brocard–Ramanujan problem. No abc, GRH,
announced hypothesis, or unproved density transfer is used.

The complete arguments have not been built in the pinned Lean environment.
This report supplies no `formalized` status and no full-project test-suite
claim. Shared classical reduction theory and the cited arithmetic theorems
remain mathematical dependencies of both numerical implementations.
