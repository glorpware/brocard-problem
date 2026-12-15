# Independent hostile-referee review of A8.63–A8.69

Review date: 2026-12-10.

**Verdict: PASSED.** No invalid mathematical inference was found in the
reviewed statements and written proofs. This verdict covers A8.63–A8.69 in
`branches/A8-cubic-forced-residue-gap.md`, the proposed formulation supplied
to this reviewer, and the finite arithmetic evidence identified below. It
does not certify a Lean build, the whole Brocard conjecture, an exhaustive
search of the remaining interval, or any infinitude of the prime families.

The reviewer was a fresh AI subagent instructed to attack the claims rather
than extend the research. The parent identified the snapshot's base as
`fbbc55d9492c906d889f8704c818c675826cd9e4`. The local snapshot has no usable
Git metadata, so this review does not independently authenticate that base
identifier. No claims database or remote repository was changed by this
reviewer.

## Material read and evidence standard

I read the repository's `AGENTS.md`, the README's evidence rules,
`docs/guides/research-prompts.md`, A8.57 and A8.59 in
`branches/A-arithmetic.md`, the new main note, and the certificate and
regression source described below. The task stated that the referenced
parent-workspace instruction files were unavailable; they are not represented
as having been read.

The relevant repository distinctions are preserved: a source-read theorem
can be `published`; a written proof that passes this independent review can
be `derived`; a finite calculation can be `computed` only within its actual
range and with independent methods. No calculation below proves a universal
claim by extrapolation. This review supplies no `formalized` status.

## First invalid inference and required mathematical repair

**First invalid inference: none found. No mathematical repair is required.**

The following boundaries are essential to the pass:

| Item | Boundary checked |
| --- | --- |
| A8.64 | The external modulus is a prime `p>3`, with `3 | p-1`; the noncube residue is a hypothesis. The conclusion excludes the signed cubic equation, not every Brown factorization. |
| A8.65 | Primality of `1+3q^2` and `3` not dividing `q` are retained. The apparently small case `q=1` gives `p=4`, so it never enters the theorem. A prime of this form has even `q>=2` and consequently `n>=12`. |
| A8.66 | The proved depth bound assumes integer `m>=6`; rejection additionally needs the noncube obstruction. Even `m` supplies that obstruction only when `n+1` is prime. |
| A8.67 | The table is a selected list of seventeen primes, with fifteen exclusions and two passing controls. The controls claim no forced-residue rejection. |
| A8.68 | Each prescribed depth has a different nonfactorial input. This is not a fixed nonsolution passing all depths, and it does not refute a factorial-specific shallow-depth theorem. |
| A8.69 | The finite checks reproduce the named inputs and examples only; they add no index to the old A8.56 scan. |

In particular, no inference from a small residue at a shallow depth to an
integer solution is used. The required complete-decision hypothesis is
`D^k>N`, with `N>=3` and `D>1`, as in A8.57. The weaker inequality
`D^k>2(8N/7)^(1/6)` gives uniqueness of a possible representative, not its
existence as a solution.

## A8.63: source verification

I independently opened the [official Ulm PDF](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.100/vorlesungen/ws14/Algebraische_Zahlentheorie/gesamt.pdf),
checked its title and version date, and read Corollary 3.5.13 and its proof
on printed page 119, PDF page 119 (zero-based page 118). Its prime
representation criterion agrees with A8.63. The proof invokes the stated
cubic reciprocity theorem and uses the primary Eisenstein prime above `p`.
The cases `p=2` and `p=3` introduce no exceptional counterexample to the
displayed equivalence.

The source is Stefan Wewers's university lecture notes, version 9 February
2014; the title page labels the notes provisional and incomplete. The
repository's `published` label should mean its defined source-read status,
not an assertion of journal publication or peer review. The final draft now
states that distinction explicitly. Historical attribution to Gauss was not
independently checked by this review; the final draft removes the unnecessary
attribution from the heading. These editorial repairs do not change the
theorem.

## A8.64: Wilson obstruction and both signs

For `n=p-1`, Wilson gives `n! = -1 mod p`. From the proposed integer
equation one obtains

$$
(2t^3-1)^2=4(t^6-t^3)+1\equiv0\pmod p.
$$

Because the modulus is prime, `2t^3=1 mod p`, so `t` is a unit. Raising to
`(p-1)/3` and applying Fermat gives the forbidden equality
`2^((p-1)/3)=1 mod p`. No step assumes that `t` is positive. Thus the
encodings `t=u` and `t=-u` exclude both cubic adjacent-factor orientations.

For these indices `n>=6`, so `N>=3`; A8.57 supplies `D>1`. If the size test
passed at any depth with `D^k>N`, A8.57's finite converse would produce an
integer solution just excluded. The contrapositive is valid. The use of
`ceil(5 log n)` for `n>=22500` is a dependency on A8.57's existing bound,
not a new shallow-digit estimate.

The observation that the offset-two and offset-three prime tests do not
apply at the same index is correct: `n+2=p+1` is even and `n+3=p+2` is a
multiple of three, both larger than their respective small prime factors.

## A8.65: representation comparison

I expanded both identities independently. With
`p=1+3q^2=x^2+3d^2`, they are

$$
3((qx)^2-d^2)=p(x^2-1),\qquad
p^2-3(qx\pm d)^2=(x\mp3qd)^2.
$$

The first gives divisibility of `(qx-d)(qx+d)` by `p`, because `p!=3`.
The second gives `|qx±d|<=p/sqrt(3)<p`. Primality therefore forces one
factor to be zero. Substitution then gives `x^2=1` and `|d|=q`.

If A8.63 supplies the representation with `d=3y`, this entails `3 | q`.
Conversely, `3 | q` explicitly gives the required representation through
`p=1+27(q/3)^2`. Thus the equivalence claimed in the proof is valid, and
the noncube exclusion under `3` not dividing `q` follows. No unproved
uniqueness theorem for quadratic representations is being smuggled into
this argument.

## A8.66: exact depth and interval endpoints

For `n=3*2^m`, binary Legendre summation gives `v_2(n!)=n-2`, hence
`v_2(N)=n-4`, congruent to two modulo three. The complete forced divisor
therefore contains `2^(n-4)`, as a full block.

The AM–GM chain in the note is valid. The inequality
`(n+1)/2<=7*2^(m-2)` already holds well before the stated range, and
`7^6<2^17` makes the final comparison strict. The needed exponent margin
is exactly

$$
n(m+5/6)\le(n-4)(m+1)
\quad\Longleftrightarrow\quad
2^{m-1}\ge4(m+1).
$$

At `m=6` it is `32>=28`. Doubling the left side preserves the inequality
at the next integer because `8(m+1)>=4(m+2)` in this range. Therefore
`D^(m+1)>N` is proved, without computing `N`, `D`, or the lifted root.
Every later depth still has modulus exceeding `N`, so the stated rejection
at all later depths also follows.

For even `m=2h`, `q=2^h` is not divisible by three, so A8.65 applies.
The displayed interval `13<=h<=9500` lies above `10^8` and below
`exp(13500)`: the stated exact lower endpoint and logarithmic upper bound
are correct. It is not entirely above `10^15`. The final draft explicitly
distinguishes the further restriction `25<=h<=9500`, which is above
`10^15+10000`. This corrects the only potential ambiguity in the initial
gap description. Neither interval restriction is needed for the family
theorem itself.

## A8.67: prime certificates and computation scope

I inspected both the original scratch implementations and the integrated
`scripts/arithmetic/cubic_gap_prime_certificates.py` and
`scripts/arithmetic/cubic_gap_prime_verify.cpp`.

The two certificate arguments are valid without probable-prime assumptions:

- The Proth equality makes the order modulo every prime divisor have
  binary valuation `m`. Such a divisor is at least `2^m+1`, greater than
  the candidate's square root for these inputs.
- The full Lucas equalities and both gcd conditions make the order modulo
  every prime divisor exactly `p-1`. The divisor must therefore be at
  least `p`, proving primality.

The C++ code implements the latter argument with independent repeated
squaring and Euclid arithmetic. Its checks of the complete expected exponent
set, canonical residues, control outcomes, and rejection-depth fields avoid
treating a missing or duplicated row as complete evidence. No overflow or
truncation problem affects the stated input range: the large arithmetic uses
GMP integers and the machine integers hold only the explicitly bounded
exponents, depths, bases, and counts.

I rebuilt the seventeen Python rows in memory and compared them exactly
with the integrated JSON and TSV. I also ran the supplied scratch C++
verifier executable, which accepted all seventeen certificates and reported
the same counts. I did **not** freshly compile the integrated C++ source;
its build and replay are the parent's separate reproducibility obligation,
not an action represented as completed by this reviewer.

| Checked item | Result |
| --- | --- |
| Prime certificates | 17 |
| Noncube exclusions | 15 |
| Even-exponent family members | 11 |
| Passing controls | `m=41,209` |
| Excluded indices above `10^15+10000` | 13 |
| Integrated depth field | `m+1` for the fifteen exclusions; no rejection field for controls |

The numerical example at `m=66`, including `n`, its Proth base `5`, the
cubic residue `110680464429372407808`, and depth `67`, was checked against
the regenerated data. The original scratch table stored a weaker general
depth bound; the integrated table repairs that presentation and separates
exact-decision depth from a guaranteed rejection depth.

This evidence does not compute the factorials or forced roots at these
large indices. It proves the prime and residue premises and checks the
integer depth margin; A8.64 and A8.66 supply the mathematical implications.

## A8.68: limitations and counterexamples

Since the full `D` is unitary, `N/D` is a unit modulo `D`, and so is the
second lift digit after multiplying by the inverse of three. Thus
`1<=j<=D-1` and `s_2>=D-1`, including the boundary `D=2`.

For the positive family, `D=2` exactly: the other primes are three and
thirteen. For the negative family, `D=4` exactly: the other primes are
three and seven. In each family all complete prime exponents are nonzero
modulo three. If a signed solution with `|t|>=2` existed, a prime dividing
`|t|` would have total exponent divisible by three in `N`, since
`gcd(t^3,t^3-1)=1`. This gives the claimed contradiction for both signs.

Repeated squaring gives the displayed power congruences. At the smallest
allowed positive depth `K=3`, the canonical root is three modulo eight,
and the distance is three. At the smallest negative depth `K=2`, the root
is thirteen modulo sixteen and again the distance is three. Thus the lower
depth restrictions are sufficient, and the passing size inequalities are
valid. The quantifiers in the final draft correctly let `N` vary with `K`.

I independently checked the near-threshold example by exact trial
division and lifting:

$$
N=16777972=4\cdot4194493,\quad
r_{12}=16777213,\quad
r_{13}=50331645,\quad s_{13}=16777219.
$$

The odd factor is prime and one modulo three, so `D=4` is the full forced
divisor. At depth twelve the size and uniqueness inequalities pass, but
the sole possible signed representative is `-3`, whose polynomial value
is `756`, not `N`. At depth thirteen the modulus exceeds `N` and the size
test rejects. This is a valid counterexample to replacing the exact-
decision hypothesis by uniqueness alone.

## A8.69: reproduced residue evidence

I inspected the independent Newton implementation and the existing
`scripts/arithmetic/cubic_linear_lift.py`. The Newton step uses the full
derivative modulo the new precision, which is invertible because it is
three modulo `D`; doubling the precision is justified by the quadratic
Taylor remainder. It shares no imported lifting code with the existing
composite-digit recurrence.

I regenerated the integrated independent payload in memory and matched
`docs/data/A8-forced-residue-independent.json`. I then compared the
complete canonical roots and derived size flags with the existing
composite-digit recurrence, using an independent divisor construction for
the factorial inputs. The successful comparisons were:

- 27 roots at depths one through three on the nine named factorial inputs;
- 15 roots from the two nonfactorial constant-distance families;
- 7 roots from the distinct unique-candidate false positives;
- the explicit transition at depth thirteen.

The first rejection is depth three for `n=15` and depth two for each other
listed survivor, as claimed. After the additional primary wrapper
`cubic_forced_residue_regression.py` became available, I inspected it and
executed both final implementations' `evidence()` functions in memory. Their
entire regenerated mathematical payloads agree with each other and with both
retained JSON files. The retained primary and independent files are also
byte-identical, with SHA-256
`1c51c3f30a29628705a2db3668fdb9501b65020f6f763305177871d5aec86a83`.

## Final status and exclusions from the verdict

The written implications in A8.64–A8.66 and A8.68 passed hostile review.
A8.63 has its stated source-read support. A8.67 and A8.69 have the finite
arithmetic evidence and limitations described above. No abc hypothesis,
announced standing hypothesis, or unproved prime-distribution statement is
needed for these deductions.

A8.70's Lean source and the whole-project build/axiom gate are outside this
review. The mathematical pass must not be used as evidence that Lean
compiled, or that its formal statement exactly matches the prose.
