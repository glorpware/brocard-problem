# A8: cubic adjacent factors and the forced residue

Research branch: `research/a8-cubic-forced-residue-gap`.
Base: `fbbc55d9492c906d889f8704c818c675826cd9e4` (the fetched `main` on
2026-12-10). The source of truth for statuses and dependencies is `claims.sql`.
This continuation uses A8.57 and treats only the cubic adjacent-factor subclass.
It uses neither abc nor the project's announced standing hypotheses.

The main exclusion is the following recognizable family:

> If `n = 3 q^2`, `q >= 1`, `3` does not divide `q`, and `n+1` is prime,
> then neither `n!/4 = u^3(u^3-1)` nor `n!/4 = u^3(u^3+1)` is possible
> for an integer `u >= 2`.

For `n = 3*4^h`, with `h >= 3` and `n+1` prime, the forced-residue size
test is guaranteed to reject at depth `2h+1`. The proof obtains this guarantee
at an exact-decision depth; it does not estimate the early lifted digits.
Seventeen independently certified primes supply fifteen selected exclusions,
including eleven members of the displayed square family. Their actual huge
factorials and forced residues were not computed.

## Definitions, signs, and the decision boundary

For `n >= 4`, put

\[
N=n!/4,\qquad f(T)=T^6-T^3,\qquad e_p=v_p(N),\qquad
D=\prod_{\substack{p\equiv2\pmod3\\3\nmid e_p}}p^{e_p}.
\]

The product includes complete prime-power blocks and only primes with positive
valuation. Thus `D` is a unitary divisor of `N`: `gcd(D,N/D)=1`, and
`gcd(D,3)=1`. A8.57 proves `D>1` for every factorial instance here.
The signed encoding is

\[
t=u\quad\text{for }N=u^3(u^3-1),\qquad
t=-u\quad\text{for }N=u^3(u^3+1).
\]

In both cases `|t| >= 2`. A prime block contributing to `D` cannot divide
`t^3`, because its exponent is not divisible by three. Its prime is
`2 mod 3`, so the cube map has only the root `1` over that prime for
`t^3=1`; the other factor `t^2+t+1` is a unit. The whole block divides
`t-1`. Consequently `t = 1 mod D` for **both** orientations.

For `M_k=D^k`, let `0 <= r_k < M_k` be the unique root satisfying
`r_k=1 mod D` and `f(r_k)=N mod M_k`, and put

\[
s_k=\min(r_k,M_k-r_k),\qquad B=(8N/7)^{1/6}.
\]

The recurrence and its hypotheses are those of A8.57:

\[
r_1=1,\qquad
r_{k+1}=r_k+D^k\left(\frac{N-f(r_k)}{D^k}\,3^{-1}\bmod D\right).
\]

The division is exact before taking the residue. The inverse is modulo `D`.
The derivative is `3 mod D` on this class, which gives one lift at each step.
The following three statements must remain separate.

| Hypotheses | Valid conclusion |
| --- | --- |
| Any `k >= 1` | A solution requires `7 s_k^6 <= 8 N`; failure excludes both signs. |
| `D^k > 2B` | At most one integer representative is in `[-B,B]`. A passing size test still requires substituting that representative into `f`. |
| `N >= 3`, `D^k > N` | A8.57's finite converse makes the size test an exact existence decision. |

For the last row, a smallest signed representative `z` with `|z|=s_k<=B`
satisfies `0<=f(z)<=s_k^6+s_k^3<=2N`. Since `f(z)=N mod D^k` and
`|f(z)-N|<=N<D^k`, equality follows. The values at `0,1,-1` are `0,0,2`,
so `N>=3` excludes these exceptional small representatives. At lower depths
the same congruence permits a nonzero multiple of `D^k` between `f(z)` and
`N`. A8.68 gives examples, including one with `D^k=N-756`.

### A8.63 The classical cubic-residue criterion for 2

**Published input, source inspected.** For a rational prime `p`,

\[
p=x^2+27y^2\text{ for integers }x,y
\quad\Longleftrightarrow\quad
p\equiv1\pmod3\text{ and }2\text{ is a cube modulo }p.
\]

Source: Stefan Wewers, *Algebraic Number Theory*, university lecture notes,
Ulm, version 9 February 2014, Corollary 3.5.13 and its proof, printed page 119
(PDF page 119). The title page describes the notes as provisional and incomplete;
`published` here records the repository's source-read status, not peer review.
The [official university notes](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.100/vorlesungen/ws14/Algebraische_Zahlentheorie/gesamt.pdf)
derive the criterion from cubic reciprocity, Theorem 3.5.10. This is a
classical theorem used as a published input, not a result of the present run.
The finite certificates below can instead check the noncube condition
directly, without relying on this input for those selected indices.

### A8.64 A Wilson obstruction at the preceding prime index

**Plain statement:** Let `p>3` be prime, `3 | p-1`, and suppose

\[
2^{(p-1)/3}\not\equiv1\pmod p.\tag{W}
\]

At `n=p-1`, there is no integer `t` satisfying `4f(t)=n!`, and hence no
cubic adjacent factor of `N`. Moreover, for the full forced divisor `D`,

\[
7s_k^6>8N\qquad\text{whenever }D^k>N.\tag{R}
\]

For `n>=22500`, the pre-existing A8.57 bound makes
`k=ceil(5 log n)` sufficient, with natural logarithm. This bound concerns
the number of lifts, not the cost of computing integers of factorial size.

**Proof idea:** Wilson's theorem gives `n! = -1 mod p`. A putative signed solution
therefore satisfies

\[
(2t^3-1)^2=4f(t)+1\equiv0\pmod p.
\]

In the field `F_p`, this forces `2t^3=1`, so `t` is nonzero. Raising to
`(p-1)/3` and using Fermat's theorem gives
`2^((p-1)/3)t^(p-1)=1`, contrary to (W). The proof is unchanged for
negative `t`. To obtain (R), if the size test passed at `D^k>N`, the finite
converse of A8.57 would supply an actual signed solution, already excluded.

Equivalently, (W) says that `2` is not a cube modulo `p`. The equivalence
uses the cyclic multiplicative group of the prime field. Only the necessary
direction, which follows from Fermat as above, is needed for exclusion.

This is the offset-one cubic test. A8.60 concerns offsets two and three.
For an index in (W), `n+2=p+1` is even and `n+3=p+2` is divisible by three,
so neither of those two prime-offset tests applies at this same index.
No assertion is made that every other existing method is inconclusive there.

### A8.65 A square-parameter family with automatic noncube residue

**Plain statement:** Let `q>=1`, `3` not divide `q`, and let `p=3q^2+1`
be prime. Then `n=3q^2` satisfies A8.64 and has no cubic adjacent factor.
In terms of `n`, the family is recognized by `n/3` being an integer square,
`v_3(n)=1`, and `n+1` being prime. No assertion is made that there are
infinitely many such primes.

**Proof idea:** In fact, for any prime `p=1+3q^2`,

\[
2\text{ is a cube modulo }p\quad\Longleftrightarrow\quad3\mid q.
\]

For the forward implication, A8.63 would give
`p=x^2+27y^2`. Put `d=3y`. Comparing with `p=1+3q^2`, the exact identity

\[
3\big((qx)^2-d^2\big)=p(x^2-1)
\]

shows `p | (qx-d)(qx+d)`, since `p != 3`. For either sign, another identity is

\[
p^2-3(qx\pm d)^2=(x\mp3qd)^2\ge0.
\]

Thus `|qx-d|` and `|qx+d|` are at most `p/sqrt(3)`, strictly below `p`.
Since a prime divides their product, one is zero. It follows that
`d=+qx` or `d=-qx`, and substitution gives `p=p x^2`. Therefore
`x^2=1` and `|d|=q`, contradicting `3` not dividing `q`.
Conversely, when `3 | q`, the representation `p=1+27(q/3)^2` and A8.63
show that `2` is a cube. Applying A8.64 proves the exclusion.

This proof supplies the representation uniqueness it needs directly; it
does not assume unique factorization in a quadratic order. Primality is
essential both here and in the preceding Wilson argument.

### A8.66 An elementary forced-residue depth for the power-of-two subfamily

**Plain statement:** Put `n=3*2^m`, with integer `m>=6`. Then the full
forced divisor satisfies

\[
2^{n-4}\mid D,\qquad D^{m+1}>N.\tag{H}
\]

If additionally `p=n+1` is prime and (W) holds, the size inequality fails
at depth `m+1` and every later depth. If `m=2h` is even, primality alone
supplies (W) by A8.65. In particular,

\[
n=3\cdot4^h,\quad h\ge3,\quad n+1\text{ prime}
\quad\Longrightarrow\quad
7s_{2h+1}^{\,6}>8N.
\]

**Proof idea:** Directly summing the binary Legendre terms,

\[
v_2(n!)=3(2^m-1)+1=n-2,\qquad v_2(N)=n-4\equiv2\pmod3.
\]

Thus the complete block `2^(n-4)` contributes to `D`. Arithmetic-geometric
mean applied to `1,...,n`, and then `7^6=117649<131072=2^17`, gives

\[
N<n!\le\left(\frac{n+1}{2}\right)^n
\le(7\cdot2^{m-2})^n
<2^{n(m+5/6)}.
\]

For `m=6`, `2^(m-1)>=4(m+1)` reads `32>=28`; induction preserves the
inequality for every larger `m`. Consequently

\[
n/6=2^{m-1}\ge4(m+1),\qquad
n(m+5/6)\le(n-4)(m+1),
\]

which proves (H). All comparisons can alternatively be raised to the sixth
power to use integer exponents only. The rejection now follows from A8.64
and A8.57's finite converse. No prime-distribution estimate is used in (H).

**Exact coverage inside the requested gap.** One explicit subfamily lying
wholly between the two A8 bounds is

\[
\mathcal F_0=\{\,3\cdot4^h:13\le h\le9500,
\quad3\cdot4^h+1\text{ is prime}\,\}.
\]

Indeed `3*4^13=201326592>10^8`, while `log 3<2` and `log 2<7/10` give
`log(3*4^h)<13302<13500` at `h<=9500`. The theorem covers every member
of this family, without enumerating its prime values. The further restriction
`25<=h<=9500` lies above `10^15+10000`, so it also avoids both the reported
search through `10^15` and the existing I5.1 interval immediately above it.
The bound `h<=9500` is convenient, not optimal; A8.65 and (H) themselves
have no upper cutoff. The complete claimed general coverage is A8.64's
residue-tested family and A8.65's square-parameter family, with their stated
hypotheses, intersected with any desired range.

This is a full-decision-depth implication. It neither claims early rejection
at a fixed depth such as two nor proves that the lifted roots are uniformly
distributed. The numerical size of `D`, `N`, or `r_k` for a huge family
member does not have to be constructed to prove the implication.

### A8.67 Selected prime certificates in the gap

The exact data are in `docs/data/A8-cubic-gap-primes.json` and the independent
verifier's input `docs/data/A8-cubic-gap-primes.tsv`. The selected inputs have
`n=3*2^m`, `p=n+1`.

| Outcome | Exponents `m` |
| --- | --- |
| Eleven instances of A8.65 (`m` even) | 30, 36, 66, 276, 408, 438, 534, 2208, 2816, 3168, 3912 |
| Four additional instances of A8.64 | 189, 201, 353, 3189 |
| Two prime passing controls for the local test | 41, 209 |

All seventeen primality certificates are exact, and all fifteen exclusions
are inside `10^8<n<exp(13500)`. This is a selected list, not an exhaustive
scan of exponents or prime values. Thirteen of the fifteen excluded indices
are above `10^15+10000`. Passing controls mean only that this local test is
inconclusive; they are not solutions or failures of the theorem.

For a concrete example beyond the old reported search, take

\[
n=3\cdot2^{66}=221360928884514619392,\quad
p=221360928884514619393.
\]

The Proth witness is `5`, and the exact nontrivial cubic-character value is

\[
2^{(p-1)/3}\bmod p=110680464429372407808.
\]

The forced-residue guarantee is `k=67`. The largest selected even-exponent
example is `n=3*2^3912`, with guarantee `k=3913`.

**Method A.** `scripts/arithmetic/cubic_gap_prime_certificates.py` uses
Python integer modular exponentiation and a Proth witness
`a^((p-1)/2)=-1 mod p`. To see why this proves primality, let an odd prime
`ell` divide `p`. The order of `a mod ell` has exact binary valuation `m`,
so `2^m | ell-1`. Hence `ell>=2^m+1>sqrt(p)`. Every composite positive
integer has a prime divisor at most its square root, a contradiction.
This also shows why the equality is a certificate, not a probable-prime test.

**Method B.** `scripts/arithmetic/cubic_gap_prime_verify.cpp` independently
implements repeated squaring and Euclid's algorithm with GMP integers. It
uses the full Lucas criterion and the exact factorization `p-1=2^m*3`:

\[
b^{p-1}=1\pmod p,\qquad
\gcd(b^{(p-1)/2}-1,p)=\gcd(b^{(p-1)/3}-1,p)=1.
\]

For each prime divisor `ell` of `p`, these conditions force the order of
`b mod ell` to be all of `p-1`, so `p-1 | ell-1` and `ell>=p`. Thus `p`
is prime. It independently recomputes every cubic-character residue and
checks the supplied Proth witness as an additional check. The methods
share the input list and theorem statements, but not their primality
criterion or modular exponentiation implementation.

The scripts also verify the elementary exponent margin in (H). They do not
compute the huge factorials or the actual forced residues of these inputs.
Their exclusion implication uses A8.64, and the depth implication uses
A8.66. The general A8.65 family uses the published input A8.63; each selected
example has its noncube residue independently computed as well.

### A8.68 Why a small residue can persist

**Plain statement:** The forced-divisor definition and uniqueness of the
lift alone do not imply root repulsion at a uniformly bounded depth.
There are explicit nonfactorial nonsolutions with the full forced divisor
and `s_K=3` at an arbitrarily prescribed depth, for both signed
representatives. Even uniqueness of a representative in the necessary
size interval does not turn a passing size test into an exact decision.

**Proof idea:** Because `D` is unitary, the second lift digit

\[
j=((N/D)3^{-1}\bmod D)
\]

is a unit modulo `D`. Thus `1<=j<=D-1`, and
`r_2=1+Dj` gives `s_2>=D-1`. This merely recovers the forced-linear-factor
capacity information: a solution has `t=1+Dh` with a nonzero `h`.
Any stronger shallow bound must use more arithmetic than unitarity alone.

**Arbitrarily many depths, positive representative.** For `K>=3`, put

\[
a=3+2^{K-2},\qquad N=26\cdot3^a=2\cdot13\cdot3^a.
\]

Here the full forced divisor is `D=2`. Each complete prime exponent
(`1,1,a`) is nonzero modulo three. If `|t|>=2` and `f(t)=N`, a prime
dividing `|t|` must have total exponent `3v_p(t)` in `N`, because
`gcd(t^3,t^3-1)=1`. This is impossible. Nevertheless
`3^(2^(K-2))=1 mod 2^K`, so `N=f(3)=702 mod 2^K`, and uniqueness gives
`r_K=3` and `s_K=3`. The necessary test passes, since `7*3^6=5103<=8N`.

**Arbitrarily many depths, negative representative.** For `K>=2`, put

\[
a=3+2^{2K-2},\qquad N=28\cdot3^a=2^2\cdot7\cdot3^a.
\]

The full forced divisor is `D=4`. The same prime-exponent argument excludes
solutions, but `N=f(-3)=756 mod 4^K`. As `-3=1 mod 4`, the forced root is
`r_K=4^K-3` and again `s_K=3`. The power congruences follow by repeated
squaring from `3^2=1 mod 8`. In both families `a` is nonzero modulo three.
These are families of different nonsolution inputs as `K` varies, not an
assertion that a single nonsolution stays at distance three at all depths.

**A unique small representative just below the exact-decision threshold.**
Consider

\[
N=16777972=4\cdot4194493,\quad D=4,\quad k=12,\quad
M=16777216=N-756.
\]

The odd factor is prime and `1 mod 3`; exact trial division is retained in
the independent verifier. The forced root is `r=M-3`, so the nearest
representative is `-3`. It passes `7s^6<=8N` and even satisfies `M>2B`.
The latter comparison is checked exactly as `7M^6>512N`. Nevertheless
`f(-3)=756`, not `N`. Both complete prime exponents are nonzero modulo
three, also independently excluding any nontrivial cube factor. At the
next depth `M'=67108864>N`, the root is `50331645`, its distance is
`16777219`, and the size test rejects.

This demonstrates a concrete failure of substituting `M>2B` for `M>N` in
the finite converse. All counterexamples in this section are explicitly
**nonfactorial**. They do not refute a factorial-specific shallow-depth
theorem, and they imply nothing about additional Brocard solutions.

### A8.69 Two-method regressions and counterexample evidence

The primary implementation `scripts/arithmetic/cubic_forced_residue_regression.py`
uses the existing sieve/Legendre construction and composite `D`-digit lift.
The independent implementation
`scripts/arithmetic/cubic_forced_residue_independent.py` directly factors
the integer `N`, then lifts by Newton iteration with the full derivative
and doubling precision. It imports no existing arithmetic script.
They compare the complete mathematical payload, not just bit lengths or counts.

| Recorded capacity survivor `n` | First rejecting depth |
| ---: | ---: |
| 15 | 3 |
| 26 | 2 |
| 40 | 2 |
| 41 | 2 |
| 160 | 2 |
| 282 | 2 |
| 283 | 2 |
| 346 | 2 |
| 347 | 2 |

There are 27 canonical residues, at depths one through three for all nine
inputs. For `n=15`, `D=11`, the depth-two root is `100 mod 121`, with
distance `21`, while depth three gives `221 mod 1331` and rejection.
This independently reproduces A8.59 and adds no new index to A8.56.

The same payload records fifteen checks of the constant-distance families
(positive `K=3,...,9`, negative `K=2,...,9`), seven distinct inputs passing
the size test with a unique signed candidate but no solution, and the
explicit next-depth rejection in the near-threshold example. The general
statements in A8.68 follow from its written proofs, not these finite checks.

### A8.70 Lean source for the modular core

**Plain statement:** For a prime `p`, if `3 | p-1` and
`(2 : ZMod p)^((p-1)/3) != 1`, no field element `t` satisfies
`4*(t^6-t^3)=-1`. A companion statement casts the signed integer factorial
equation at `n=p-1` and applies Wilson's theorem.

Proof idea: the discriminant identity forces `2*t^3=1` in the prime field;
raising to `(p-1)/3` contradicts the supplied cubic-character value.

Lean: `Brocard.OddCapacity.cubic_wilson_obstruction`, with companion
`cubic_wilson_factorial_obstruction`, in
`lean/Brocard/Arithmetic/CubicWilsonObstruction.lean`.

The source targets the repository's Lean 4.24.0 and pinned Mathlib revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The Fermat lemma signature was
read at that revision. The source contains no placeholder proof or new
axiom. Both declarations compiled successfully with the pinned toolchain and
passed a scoped axiom audit using only `propext`, `Classical.choice`, and
`Quot.sound`. The complete repository build and integrated gate were not run
in this continuation, so the registry deliberately remains `heuristic` with
Lean state `draft`. The cubic-residue criterion, family proof, and height
estimate are not claimed to be formalized by this file. The scoped evidence
is retained in `docs/data/A8-cubic-wilson-lean-scope.json`.

## Scope and reproducibility

The result excludes only the subclass in which one positive adjacent factor
of `n!/4` is a cube. It does not exclude other factor assignments, decide
all indices in the intervening range, or prove that any of the displayed
prime-producing expressions has infinitely many prime values. It makes no
novelty claim for the classical ingredients or this elementary application.

The complete commands, evidence status, source-access record, limitations,
and independent referee verdict are in
`docs/research/A8-forced-residue-gap-verification.md` and
`docs/reviews/A8-forced-residue-gap-referee.md`.

## Follow-up

[A8.71–77: uniform depth, Wilson rank, exact frontier extension and refined analytic tail](A8-cubic-gap-deepening.md).
The additional ordinary-square certificates on a separate finite interval are not inferred from the cubic subclass.
