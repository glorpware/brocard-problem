# A11: growing dyadic parity profiles from primes in short intervals

Proof note for A11.19–A11.20 (`derived`). This file treats the growing-pattern clause
formerly bundled into A11.4. The arguments below were refereed on 2026-12-09 by a fresh
Claude agent (recorded in the claims database). No person has checked them. They do not
use abc. The external prime-interval
input is stated separately from its consequences for factorial valuations.

## 1. Definitions and the exact local reduction

Let `n >= 1` and `s >= 1` be integers, and put

\[
q=2^s,\qquad T=2^{s-1}n=qn/2,\qquad
F_i=(T/2^i)!\quad(0\le i<s).
\]

Thus `F_0,...,F_(s-1)` lists the factorials in **decreasing** order of index,
from `(2^(s-1)n)!` to `n!`. For a prime `p`, its profile is

\[
\varepsilon(p)=(v_p(F_0),\ldots,v_p(F_{s-1}))\pmod2
\in\{0,1\}^s.
\]

The integer encoding is `r = sum_i epsilon_i 2^i`. Reversing the profile gives
the increasing-index convention used in some of the A11 prose; no mathematical
claim depends on that display convention.

For `0 <= r < q`, let `k=q+r` and define the half-open cell

\[
I_r=\left(\frac{T}{k+1},\frac{T}{k}\right].                  \tag{1}
\]

These `q` cells are disjoint and their union is `(n/4,n/2]`. If `p` is a prime
in `I_r` and `p^2 > T`, then its profile is exactly the binary expansion of `r`.
Indeed, `floor(T/p)=k`, and Legendre's formula gives

\[
v_p(F_i)=\left\lfloor\frac{T}{2^ip}\right\rfloor
        =\left\lfloor\frac{k}{2^i}\right\rfloor.
\]

The higher prime-power terms vanish because every factorial index is at most
`T < p^2`. Since `q=2^s` is divisible by `2^(i+1)`, replacing `k=q+r` by `r`
does not change the last expression modulo two. This is the mechanism already
formalized in A11.1, with the cell construction added here.

Both endpoint conditions matter. At the left endpoint of (1), the quotient is
`k+1`, so that endpoint is excluded. The condition `p^2>T` is strict: for
example, `v_3(9!)=4` whereas `floor(9/3)=3`.

## 2. A transfer theorem with an explicit prime-interval hypothesis

For `0 < alpha < 1` and `X_0 >= 1`, let `H(alpha,X_0)` mean:

> For every real `x > X_0`, there is a prime in the closed interval
> `[x-x^alpha,x]`.

**Transfer theorem.** Suppose `H(alpha,X_0)` holds. If

\[
n\ge\max(4,4X_0),\qquad
q=2^s\le 2^{\,2\alpha-3}n^{1-\alpha},                       \tag{2}
\]

then every one of the `q` profiles occurs at a prime in `(n/4,n/2]`. The primes
can be chosen distinct, and every chosen prime satisfies `p^2>T`.

**Proof.** Fix `r`, set `k=q+r`, and write

\[
x=T/k,\qquad \Delta=T/(k(k+1)).
\]

Then `I_r=(x-Delta,x]`. Since `q <= k < 2q`, we have
`x > n/4 >= X_0`. Moreover,

\[
\begin{aligned}
\frac{\Delta}{x^\alpha}
 &=\frac{T^{1-\alpha}}{k^{1-\alpha}(k+1)}\\
 &>\frac{T^{1-\alpha}}{(2q)^{2-\alpha}}\\
 &=\frac{2^{2\alpha-3}n^{1-\alpha}}q
 \ge1.                                                       \tag{3}
\end{aligned}
\]

The strict inequality follows from `k<2q`, `k+1<=2q`, and `1-alpha>0`.
Consequently `[x-x^alpha,x]` lies inside `(x-Delta,x]`, including the required
strictness at its left endpoint. The prime-interval hypothesis supplies a
prime in `I_r` even when equality holds in the final bound of (2).

It remains to justify the valuation reduction. Condition (2) and `n>=4` imply

\[
q\le 2^{2\alpha-3}n^{1-\alpha}
  =\frac n8\left(\frac4n\right)^\alpha
  \le\frac n8.
\]

Hence `T=qn/2<=n^2/16`. Every prime in the cells is strictly greater than
`n/4`, so `p^2>T`. Section 1 identifies its profile. Disjointness of the cells
makes the selected primes distinct. This proves the theorem.

This is a finite implication with all constants displayed except the threshold
in the prime-interval input. It applies to primes below the smallest factorial
index `n`, rather than merely to primes below the largest index `T`.

## 3. The Baker--Harman--Pintz consequence

Baker, Harman and Pintz [BHP01, Theorem 1, p. 532] establish `H(21/40,X_0)`
for some threshold `X_0`. Their theorem statement and the immediately following
remark were read directly in the primary paper, including its first-page
image, on 2026-12-09. The paper says its threshold can in principle be made
effective; it does not supply a numerical value there. The digest in
`docs/reference/papers/L063-baker-2001/digest.md` agrees with that statement,
but it was not used as a substitute for reading the source.

**BHP corollary.** For all integers `n>=max(4,4X_0)` and `s>=1` satisfying

\[
2^s\le 2^{-39/20}n^{19/40},                                 \tag{4}
\]

every parity profile of

\[
n!,(2n)!,\ldots,(2^{s-1}n)!
\]

occurs at a prime in `(n/4,n/2]`, with square exceeding the largest factorial
index. The constant `2^(-39/20)` is approximately `0.25881623096`.

A simpler sufficient condition, slightly more restrictive than (4), is

\[
2^s\le\frac14 n^{19/40}.                                    \tag{5}
\]

Thus a fixed positive multiplicative constant allows the exponent `19/40`
itself; no subtraction of `delta` is necessary. The earlier formulation is
recovered rigorously: for every fixed `0<delta<19/40`, the condition

\[
2^s\le n^{19/40-\delta}
\]

implies (4) whenever

\[
n\ge\max\left(4,4X_0,2^{39/(20\delta)}\right).              \tag{6}
\]

The quantifiers are uniform: after this single threshold for `n`, **every**
integer `s` satisfying the displayed bound and **every** length-`s` profile
are covered. This is stronger than fixing `s` and then allowing an unspecified
threshold to depend on it.

### An integer-only form of the geometric condition

Writing `q=2^s`, (4) is equivalent to

\[
2^{78}q^{40}\le n^{19}.                                     \tag{7}
\]

There is a direct polynomial check of the cell-width step. For
`x=T/k` and `Delta=T/(k(k+1))`, the desired inequality
`Delta^40>x^21` is equivalent to

\[
T^{19}>k^{19}(k+1)^{40}.
\]

Condition (7) gives

\[
T^{19}=\frac{q^{19}n^{19}}{2^{19}}
       \ge2^{59}q^{59}
       >k^{19}(k+1)^{40},
\]

because `k<2q` and `k+1<=2q`. This avoids floating-point constants when
checking the geometric implication. It does not turn the unspecified
prime-distribution threshold `X_0` into a certified numerical cutoff.

## 4. A consequence for products of dyadic factorials

For a positive integer `M`, let `sf(M)` be its squarefree part: the product of
the primes whose valuations in `M` are odd. Under the hypotheses of the
transfer theorem, choose one prime `p_r` for each of the `q` profiles.

**Restricted-support consequence.** For every nonempty subset
`J` of `{0,...,s-1}`, the integer

\[
\operatorname{sf}\left(\prod_{i\in J}F_i\right)
\]

has at least `q/2` distinct prime factors in `(n/4,n/2]`. In particular,

\[
\operatorname{sf}\left(\prod_{i\in J}F_i\right)
>\left(\frac n4\right)^{q/2}.                               \tag{8}
\]

**Proof.** For the prime with profile `r`, the valuation of the product is
odd precisely when

\[
\sum_{i\in J}\varepsilon_i(r)=1\pmod2.
\]

This nonzero linear functional on `F_2^s` takes the value one on exactly
`2^(s-1)=q/2` profiles. For example, toggling one coordinate in `J` pairs
every zero with a one. The corresponding selected primes are distinct and
strictly greater than `n/4`, proving (8).

The valuation vectors in this fixed prime band therefore have rank `s` over
`F_2`. The location and multiplicity of the witnesses are the information
added here. Ordinary squareclass independence of these dyadic factorials is
much easier: for `n>=2`, primes in successive upper halves of their indices,
as supplied by Bertrand's theorem, already exclude a square product for any
number of scales. The present result places all the witnesses below `n/2`
and supplies at least `q/2` of them for every nonempty product.

## 5. What this does and does not imply about mass

Three measures must be kept separate.

| Object | Weight per prime | Typical normalization |
| --- | --- | --- |
| Profile realization | One witness | None |
| Logarithmic prime support | `log p` | `n`, or `T` when all primes through `T` are included |
| The complete blocks of `n!` in A11.3 | `v_p(n!) log p` | `log(n!)` |

The transfer theorem proves realization uniformly for growing `s`. It gives
each profile a logarithmic-support lower bound greater than `log(n/4)`.
It does not prove that the profile has its fixed-`s` limiting mass uniformly
in this range. A11.3's equal complete-block shares for fixed `s` are proved
separately in the [block-mass note](A11-block-mass.md).

Indeed, the witness band has `v_p(n!)` equal to two or three once `p^2>T`.
All complete factorial blocks in that band together weigh only `O(n)`,
whereas `log(n!)` is of order `n log n`. Information confined to this band
cannot establish the exponent-weighted law in A11.3. The substantial weight
of smaller primes, whose factorial valuations include higher prime-power
terms, is handled by the weighted Fourier and XOR argument in that note.

For fixed `s`, the prime-support calculation uses cells with quotient
`k congruent to r mod 2^s`. Its limiting coefficient, when all primes through
`T` are included, is

\[
\kappa_{q,r}=\sum_{\substack{k\ge1\\k\equiv r\pmod q}}
       \left(\frac1k-\frac1{k+1}\right).
\]

This coefficient is normalized per `T`: for fixed `s` the full-universe
weight is `T kappa_(q,r)+o(T)`. Its coefficient per `n` is `A kappa_(q,r)`, where
`A=q/2`; that product is the full-universe coefficient `d_(s,r)` of
`branches/A-dyadic-squarefree.md`, Section 3.2. These coefficients are positive and unequal. A statement proved by taking
`n` to infinity for each fixed `s` cannot be used with `s=s(n)` unless its
error estimates are also uniform. In particular:

- The number of cells grows with `q`, so errors from the prime-counting
  endpoints can accumulate.
- The smallest profile masses have scale `T/q^2`, or equivalently `n/q`.
  An absolute `o(n)` error need not be small relative to those masses.
- Replacing the true valuation profile by its quotient-digit model loses
  at most the logarithmic mass of primes through `sqrt(T)`. A bound of
  order `sqrt(T)` is already larger than a smallest main term when `q`
  is substantially larger than `n^(1/3)`. This is a limitation of that
  error estimate, not a proof that a uniform distribution theorem is false.
- BHP's existence theorem supplies primes in every required cell. Existence
  alone supplies no asymptotic formula for the number or logarithmic weight
  of those primes.

The quantitative support estimates in `branches/A-dyadic-squarefree.md`
retain their own hypotheses and error terms. To extract a growing-`s`
distribution theorem from them, the endpoint discrepancy, small-prime error
and tail must all be shown to be small compared with `n/q`, uniformly in
the profile. The power-range realization theorem above needs no such mass
asymptotic.

## 6. Scope and verification

The prime-interval theorem is a published input. The transfer argument, its
integer scalar criterion and the restricted-support consequence are separate
deductions whose review and Lean status must be recorded independently.
The Lean cell-realization lemma A11.8 verifies the factorial-parity
step conditional on its prime witnesses; it does not by itself formalize
Baker--Harman--Pintz or verify a numerical value of `X_0`.

No assertion here gives a contradiction to `n!+1=m^2`. These results describe
the joint squareclasses of factorials at dyadic indices. A11.3 concerns a
different measure and has its own fixed-`s` proof in the
[block-mass note](A11-block-mass.md).

The parameterized hypothesis makes later substitution of a separately
verified prime-gap improvement straightforward. No claim is made that the
BHP exponent is the best presently available exponent. For example,
Runbo Li's arXiv:2308.04458v8 abstract, revised 2025-10-16 and read on
2026-12-09, claims an exponent `0.52`. That preprint has not been used as an
established input to this note; accepting it would require its own source
and proof assessment rather than changing the BHP citation.

## References

- **[BHP01]** R. C. Baker, G. Harman and J. Pintz, *The difference between
  consecutive primes, II*, Proceedings of the London Mathematical Society
  83 (2001), 532--562, Theorem 1 on p. 532.
  [DOI](https://doi.org/10.1112/plms/83.3.532).
  The theorem statement and the following effectiveness remark were checked
  directly; the full analytic proof has not been independently re-proved
  in this research iteration.
- **[Li preprint, unused]** Runbo Li, *The number of primes in short intervals
  and numerical calculations for Harman's sieve*,
  [arXiv:2308.04458v8](https://arxiv.org/abs/2308.04458v8).
  Abstract inspected only; no result from it is used above.
- Repository A11.1, `lean/Brocard/Arithmetic/DyadicDigits.lean`, and the A11
  source and status records in `claims.sql`.
