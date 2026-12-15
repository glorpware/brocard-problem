# Independent AI hostile review: exact factorial Pell dilation spectra

## Verdict and scope

**The corrected written mathematics passes this review.** Theorems 1, 1b, and 2–5, the exceptional formulas at `n=4`, and the residue, gap, density, and fixed-index counting consequences are valid with the hypotheses stated in the corrected proof note. I found no remaining invalid mathematical inference in those results.

This is an **independent AI review**, conducted as a skeptical mathematical audit, not human peer review and not a Lean verification. I did not edit the research branch, register claims, commit, push, or run a Lean build. No statement below should be relabeled `formalized` on the strength of this review. The proof note explicitly reports no Lean build, and that qualification is necessary.

Reviewed final file:

`docs/research/A6-exact-dilation-proof.md`

SHA-256 at review:

`cae2b28aad330c4d3618c74282606c8fce07dd30dbe167e8c27305ae3f9e8e74`

I also read the project `AGENTS.md`, `branches/A-pell-multiprime-plateaus.md`, and `branches/R-pell-block-signs.md`. The parent workspace instructions referenced by `AGENTS.md` were reported unavailable; I have not represented them as read. The reviewed deductions require neither ordinary abc nor the project's additional announced hypotheses.

The finite checks reported below are my own smaller independent experiment. They do **not** certify the entire separate census through `n=55`, its two implementations, or its retained artifacts. That broader computed claim needs its own reproducibility record.

## Per-result decision

| Result | Decision | Essential scope |
| --- | --- | --- |
| Theorem 1: coefficient congruence and complete capped gcd spectrum | **PASS** | Arbitrary positive integral norm-one unit; generation is needed only for exhaustion of all dilations. |
| Theorem 1b: full internal-prime valuations | **PASS** | `n>=5`, `A>0`, `B>0`, and primes `p<=n`. The `n=5,p=3` argument is valid. |
| Exceptional valuation formula (4d) | **PASS** | The specified fundamental generator `5+sqrt(24)` at `n=4`. |
| Theorem 2: existence dichotomy and exact admissible exponents | **PASS** | `beta` must generate the target order; the condition is coprimality of the multiplier with `F`. |
| Theorem 3: positive-depth compatibility plus terminal-prime test | **PASS** | The ranks and depths come from the fundamental base-order unit. The dyadic and smallest-index cases are included. |
| Theorem 4: adjacent narrow class-number tests | **PASS** | Integer-order normalization, positive-unit index, and all factorial primes, including those absent from `s`. |
| Theorem 5: all further factorial-smooth conductors | **PASS** | `n>=5`, `d` supported on primes at most `n`, and the fundamental target-order generator. |
| Exceptional conductor profile (14c) | **PASS** | `n=4`, `d=2^u 3^v`, with nonnegative `u,v`. |
| Unique block assignment and multiplier residues | **PASS** | Compatible case; admissible exponents are odd. The simpler multiplier congruence is not asserted at arbitrary even exponents. |
| Next admissible exponent and multiplier growth gap | **PASS** | A statement at one fixed factorial index, not a gap between Brocard indices. |
| Exact counts and asymptotics | **PASS** | The coprime-dilation counts assume compatibility. The asymptotic keeps `n` fixed. |
| Full computed census through `n=55` | **NOT CERTIFIED BY THIS REVIEW** | My independent checks cover the explicitly smaller ranges below. |
| Lean formalization/build | **NOT VERIFIED** | No build or proof-source audit was performed here. |

Under the proposed claim mapping, the written content intended for A6.64–A6.68 therefore passes. A6.69 is a separate computed-evidence claim; claim numbering, collision checks, and database registration were outside this review.

## The first false literal statement in the original draft

The original Theorem 3 proof ended by saying that failed positive-depth compatibility obstructs **every dilation**. Taken literally, this was false. It obstructs every **coprime-multiplier dilation**, or equivalently every dilation having the prescribed internal valuations.

At `n=6`, the positive-depth signature fails, yet

$$
161+6\sqrt{720}
$$

is a norm-one unit and gives

$$
80\cdot81=(720/4)\thinspace6^2.
$$

Thus a dilation still exists. The corrected final note now says “every coprime dilation” and retains this counterexample in its rejected-extensions section. **The literal overstatement fails; the corrected Theorem 3 passes.**

The original draft also left a quantifier ambiguity in the full valuation theorem: a merely positive norm-one unit can include the identity, whose coefficient is zero. The revised Theorem 1b explicitly requires `A>0` and `B>0`, so its finite valuations and smooth part are well-defined. The phrase concerning powers after the exceptional cube has also been corrected to refer to powers of that cube, rather than all later indices.

## Proof audit

### 1. The gcd spectrum does not assume the stronger valuation law

The coefficient expansion gives

$$
B_a\equiv aA^{a-1}B\pmod F.
$$

The norm equation makes `A` invertible modulo `F`. Therefore multiplication by `A^(a-1)` does not alter the gcd with `F`, and

$$
\gcd(B_a,F)=\gcd(aB,F).
$$

For `g=gcd(B,F)`, dividing both `B` and `F` by `g` gives coprime integers. Consequently the formula `gcd(B_a,F)=g*gcd(a,F/g)` is valid even when `g` and `F/g` share primes. The asserted divisor spectrum and densities follow by counting residues modulo `F/g`. No unwarranted cancellation between `g` and `F/g` occurs.

The equivalent valuation statement is correctly capped at `v_p(F)`. The example `B_3=99` at `F=24` proves that the cap cannot simply be removed for all `n>=4`.

### 2. The full valuation law has all small-prime cases covered

If `p` does not divide `m`, division of the coefficient of the `m`th power by the old coefficient gives a `p`-adic unit. The proof therefore reduces to one multiplication of the exponent by `p`, uniformly over intermediate units.

At `p=2`, `8|F` implies that the first coordinate of every integral norm-one unit is odd. The exact formula `B_2=2AB` raises the coefficient valuation by one.

For odd `p>=5`, the leading term in the coefficient multiplier has valuation one. Each intermediate term has one factor of `p` from its binomial coefficient and another from `F`. The final term has valuation at least `(p-1)/2>=2`. The leading term therefore cannot cancel. This argument remains valid when the old coefficient is itself divisible by `p`.

At `p=3`, `9|n!` for `n>=6` makes the same separation immediate. The isolated case `n=5` is genuinely necessary: its multiplier is

$$
\frac{B_3}{3B}=1+160B^2\equiv1+B^2\pmod3.
$$

A square modulo three is zero or one, so this expression is never zero. The treatment works for every positive integral norm-one unit in that order, not just its generator.

At `n=4`, the initial coefficient of the cube has valuation two at three. Applying the regular lifting argument to the unit `beta^3`, and separately excluding multiples of three from the other indices, yields exactly the stated exceptional law. No coefficient in this sequence has 3-adic valuation one.

### 3. Generation, compatibility, and terminal primes

The coefficient divisibility condition `s|y_k` selects a subgroup of the norm-one unit group. Its positive generator is `epsilon^h`, so all positive solutions of the dilation equation have the stated unique target-order exponent. This is where fundamentality matters; it is not needed in the elementary coefficient lemmas themselves.

The support lemma for `h` is correct. At two, the scalar rank is at most two. At an odd ramified prime, it is one or the prime itself. At an odd unramified prime, quotienting the norm-one group by its scalar subgroup gives a rank dividing `(p-(D/p))/2`. Every prime factor of each rank is consequently at most the corresponding prime `p`. The formula for `h` adds only powers of primes dividing `s`.

Thus every prime factor of `h` is at most `n/2`, including `n=4,5`, where only the dyadic rank occurs. This is the step that prevents the omitted zero-depth constraints from reappearing through a prime factor of `h`.

At a terminal prime `q`, the reduction

$$
y_k\equiv kx^{k-1}y\pmod q
$$

is valid because `q|D`. If `q|y`, every coefficient fails the zero target valuation. Otherwise divisibility is equivalent to `q|k`, and the support lemma reduces this to `q|a` for `k=ha`. This proves both necessity and sufficiency of the added test. It requires no assertion about the first positive 3-adic depth at `n=4,5`.

Under compatibility, the equality between the A6.48 minimum exponent and `h` also follows from the displayed lcm formula: the exponent of a selected prime in its own rank-power factor is `e_p`, while every other rank contributes at most `v_p(R)<=e_p`. Outside the selected primes both descriptions retain exactly the prime factors contributed by `R`.

### 4. Narrow class numbers and the complete conductor family

I checked the wide-to-narrow conversion in the added source-normalization section. If `e(O)` is one or two according to whether the ordinary positive generator has norm one or minus one, respectively, the narrow/wide factor is `2/e(O)`. An ordinary unit index `mu` becomes a totally positive index `mu*e(O')/e(O)`. Dividing the wide class-number formula by these factors therefore gives exactly the positive-unit normalization used in the note.

For `D=1 mod 4`, the integer base order already has conductor two. Taking a ratio from this order cancels its existing conductor-two Euler factor. Thus use of `chi_(4D)` in the relative formula is correct; there is no silent substitution of the maximal order.

For each factorial prime, the relative Euler factor is `p`: either it already divides `s`, or it is newly introduced and ramified because its exponent in `F` is one. The gcd congruence determines whether the relative scalar index is one or `p`. This proves the adjacent ratio without requiring `p|s`.

The full conductor formula at `n>=5` follows from the exact valuations. Divisibility by an arbitrary factorial-smooth `d` requires exactly that `a` be divisible by `d/gcd(d,B)`. This is the least such exponent. The relative Euler factor is `d`, so the narrow class-number ratio is `gcd(d,B)`. Different primes introduce no residual compatibility condition after passing to the fundamental generator of the target order.

The maximum ratio `[B]_n` and the equivalence between immediate flatness and all later factorial-smooth flatness are consequently valid. The `n=4` exceptional profile is obtained by combining the exact dyadic condition with the altered triadic condition; its ratio is one at triadic depths zero and one, and three thereafter.

The phrase “any positive norm-one unit” in the local valuation theorem must **not** migrate into this conductor theorem. The note now preserves the exact counterexample: at `n=5`, the cube of the generator has coefficient `483`; using that witness would falsely predict a ratio of three at `d=3`, when the actual ratio is one.

### 5. Residues, assignments, and counting

In the compatible case, all admissible exponents are odd. The scalar coordinate is then congruent to `A` modulo `F`, and division of its difference by two yields the claimed congruence modulo `F/2` for the lower coordinate. This modulus preserves the side of every whole prime-power block of `N=F/4`; coprimality of the multiplier supplies the exact internal valuations.

The same oddness removes `A^(a-1)` from the coefficient congruence. Since `B` is invertible modulo `F`, varying the invertible exponent residue realizes every invertible multiplier residue. This does not give arbitrary first-coordinate residues, and the note does not claim it does.

The next permissible exponent is the least prime above `n`. Every smaller integer greater than one has a prime divisor at most `n`. The explicit coefficient ratio and its lower bound follow from the exact two-embedding expression for `B_a`.

The inclusion-exclusion counts are correct, including the full gcd spectrum count where the condition after writing `a=dc` is `gcd(c,F'/d)=1`. The inverse-coordinate expression for `L_R` is the positive root of the inequality for `beta^a`; its floor handles the endpoints mathematically. An implementation using floating logarithms would need exact or certified boundary handling, but no such numerical algorithm is claimed here.

The fixed-compatible-index asymptotic follows with bounded inclusion-exclusion error and a bounded change from taking a floor. It says nothing uniform as `n` varies and provides no distribution law for Brocard solution indices.

## Independent finite checks performed in this review

I used a separate short exact-integer program, without importing the author's research implementation. Fundamental units of the squarefree kernels were obtained by continued fractions. Scalar ranks were found by direct multiplication in the quadratic ring modulo the desired modulus; powers needed for the valuation checks were computed as exact integer coordinate pairs.

For every `4<=n<=16`, I computed the fundamental target-order unit and tested the three units `beta^j`, `j=1,2,3`, at every exponent `1<=a<=60`.

| Independent check | Finite scope | Result |
| --- | --- | --- |
| Capped gcd identity | 2,340 exact power cases | All passed. |
| Full valuation law | 10,080 comparisons, all `p<=n`, with `5<=n<=16` | All passed. |
| Exceptional triadic law | Fundamental unit at `n=4`, `1<=a<=60` | All passed. |
| Positive-depth plus terminal-prime equivalence | Every `4<=n<=16` | Agreed with `gcd(B,F)=1`. |
| Scalar and multiplier congruences at coprime exponents | 182 cases with `gcd(a,F)=1` | All passed. |
| Smooth-conductor relative order formula | 778 cases with `5<=n<=16`, factorial-smooth `1<=d<=150` | All passed. |
| Complete exceptional conductor profile | `n=4`, `0<=u<=6`, `0<=v<=8` | All 63 pairs passed. |
| Selected terminal example at `n=19` | Fundamental unit, `h=1080`, and divisibility by eleven | Verified. |

The residue comparisons hold at the tested coprime exponents even when the base coefficient is incompatible; only in compatible cases do they describe coprime dilations. The smooth-conductor computations checked **relative scalar orders**, not independently enumerated class numbers.

Selected exact outputs from the independent range were:

| `n` | `h` | `gcd(B,F)` | Positive-depth compatible | Terminal-prime clean |
| ---: | ---: | ---: | :---: | :---: |
| 4 | 1 | 1 | Yes | Yes |
| 5 | 1 | 1 | Yes | Yes |
| 6 | 2 | 6 | No | Yes |
| 7 | 2 | 1 | Yes | Yes |
| 8 | 4 | 5 | Yes | No |
| 9 | 12 | 5 | Yes | No |
| 10 | 6 | 1 | Yes | Yes |
| 11 | 2 | 3 | No | Yes |
| 12 | 24 | 1 | Yes | Yes |
| 13 | 48 | 1 | Yes | Yes |
| 14 | 12 | 1 | Yes | Yes |
| 15 | 30 | 66 | No | No |
| 16 | 60 | 33 | No | No |

The unqualified conductor formula at `n=4` failed, as it should, first at `d=9` in the tested range: the relative scalar index is three, not nine. The revised exceptional profile passed all its checks.

These finite observations support implementation sanity and isolate the stated exceptional cases. They are not substitutes for the all-exponent proofs above and do not extend this referee's computational certification beyond the stated ranges.

## Primary-source check and dependency limits

I opened both primary PDFs cited in the final normalization section.

- Carlo Sanna, [*The p-adic valuation of Lucas sequences*](https://www.mathstat.dal.ca/FQ/Papers1/54-2/Sanna02242016.pdf), Theorem 1.5, Corollaries 1.6–1.7, and Lemmas 2.1 and 2.3. The normalized Pell coefficient sequence has the stated parameters and discriminant. The distinction at the small primes is consistent with those statements. The local arguments in the note are self-contained.
- Kaneko–Sakata–Takeuchi, [*On the parity of calibers of real quadratic orders*](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf), Proposition 2 on PDF page three. It states the wide class-number formula. The note correctly supplies the conversion to narrow class numbers instead of mislabeling that proposition as a narrow formula.

The review accepts the established Pell generation theorem and audits its application here. It does not establish a new foundational proof of Pell generation, audit every earlier project claim, or verify any earlier Lean build.

## Remaining mathematical limit

The corrected results classify the admissible dilations at each fixed factorial index and characterize an entire family of conductor class-number ratios. They do not force the least coefficient to be one.

The explicit `n=10` unit with coefficient `4301` is decisive: it has a coprime coefficient, gives all the asserted admissible dilations, and has the complete flat factorial-smooth conductor family, yet is not a Brocard solution. Thus neither local compatibility, the fixed-index infinite family, the unique block assignment, nor total flatness yields the missing height-one condition. The final note states this limitation correctly.
