# T4 — Five-prime classification and bounds on smooth neighbours

Research date: 10 December 2026. This branch addresses the five-prime same-side
arrangement left open by T1.21. Its mathematical inputs, finite computation and
verification boundaries are separate below. No statement claims novelty in the
literature or a resolution of Brocard's equation.

For `n>=4` and consecutive positive integers `a,b=a+1`, prescribe

\[
 2^{A_n}3^{B_n}\mid ab,\qquad A_n=v_2(n!)-2,\quad B_n=v_3(n!),
\]

and require every prime divisor of `ab` to be at most `n`. The exponents may
exceed their factorial targets, and no height restriction is imposed. The
selected arrangement is

\[
 X=2^i3^j t^k,\qquad Y=p^r q^s=X\pm1,
\]

with five distinct supporting primes. Both local depth conditions constrain
the **same** exponent pair `(r,s)`. Keeping them together gives a computable
lattice with a much larger index than either local condition alone.

The branch was reserved remotely at main commit
`560e24a4f789da5a76ce2b73696b039e8d1effcf` before changes were written. Its
[scope audit](../docs/research/T4-branch-audit.md) compares the other research
branches and explains the choice. The closest work on main is T1.21, which
excluded all five-prime cases only through index 401.

## Result and scope

| Result | Hypotheses and evidence |
| --- | --- |
| Exact local logarithm/sign criterion and full lattice index | Elementary written proof, T4.1 |
| Every prime exponent is below `2^67` when all five supporting primes are at most `100000` | Published real logarithm bound plus exact rational comparisons, T4.2 |
| Exclusion certificate for all prime pairs `5<=p<q<=100000` at depths `A=95,B=48` | Two separate exact integer programs, T4.3 |
| No pair with at most five supporting primes for `9<=n<=100000` | T4.1–T4.3 and the explicitly listed prior classifications, T4.4 |
| The displayed three-versus-two same-side arrangement requires `n<1000000` | Published simultaneous `m`-adic logarithm theorem, with exponent normalization, T4.5 |
| Smaller index bounds when one member has two prime factors and the other has arbitrary support | Conditional on the announced hypothesis E1.43 at `j=0`, using Chim (2025), T4.6 |
| Binary certificate for all 3,080,771,760 pairs of primes through one million | Independent exact sweeps, T4.7 |
| Mixed case at every index from 9 | Two proofs, T4.8 |
| Individual prime-power bound for a neighbour of $2^i3^j$ | Local determinant, T4.9 |
| **At most five supporting primes, either allocation, arbitrary height** | **Exactly the indices 4 through 8**, T4.10 |
| Growing prime count on the opposite member | Weighted determinant, T4.11 |
| Two-prime opposite member for $n\ge304$ | At least seven primes in the union, T4.12 |
| Height of $2^i3^j$ when its neighbour is smooth | Unrestricted opposite support, T4.13 |

The finite and analytic results now cover both outstanding five-prime
arrangements. All new results T4.7–T4.13 are unconditional. Only T4.6
uses the announced assumption. The full factorial product already contains
every prime through $n$. This classification of the relaxed problem
does not extend the numerical exclusion range for Brocard's equation.

### T4.1 Exact simultaneous local criterion and lattice index

**Plain statement:** Let `A>=3`, `B>=1`, `Q=2^A3^B` and
`M=2^(A-2)3^(B-1)`. For a positive integer `z` coprime to 6, define

\[
 25^{\lambda_2(z)}\equiv z^2\pmod{2^{A+1}},\qquad
 4^{\lambda_3(z)}\equiv z^2\pmod{3^B},
\]

with residues modulo `2^(A-2)` and `3^(B-1)`, and let `lambda(z)` combine
them modulo `M`. Set `c(z)=0` at residues 1,11 modulo 12 and `c(z)=1`
at residues 5,7. For bases `p,q` coprime to 6 and nonnegative `r,s`,

\[
 Q\mid p^r q^s-1\ \text{or}\ Q\mid p^r q^s+1
\]

is equivalent to

\[
 r\lambda(p)+s\lambda(q)\equiv0\pmod M,\qquad
 rc(p)+sc(q)\equiv0\pmod2.
\]

Writing `a=lambda(p), b=lambda(q), c=c(p), d=c(q)`, the index of this
kernel in `Z^2` is

\[
 \frac{2M}{\gcd(ad-bc,2a,2b,Mc,Md,2M)}.
\]

**Proof idea:** The two generators have exactly the displayed orders. At 2
the square test must use the additional level `A+1`, so it forces a root
`+1` or `-1` modulo `2^A`; the ternary square test has the analogous
conclusion. The mod-12 bit makes the two signs agree. The index is the
order of the image of the two congruences; it follows either from the gcd
of the six two-by-two minors or the explicit kernel basis in the proof.
All formulas include zero and nonunit logarithmic coefficients. Omitting
the parity bit gives a larger lattice and is safe for an exclusion test.

[Full proof, explicit basis, and determinant certificate](../docs/research/T4-simultaneous-lattice-proof.md).

### T4.2 An exponent ceiling independent of the neighbours' height

**Plain statement:** If consecutive positive integers have at most five
distinct prime divisors in their union, include 2 and 3, and all prime
divisors are at most `100000`, every prime exponent is strictly below
`2^67`. For prime ceilings `10000` and `1000000`, the corresponding
bounds are `2^66` and `2^68`.

**Proof idea:** Put `H=log(a+1)` and apply the real specialization of
Bugeaud–Mignotte–Siksek, Theorem 9.4, to `a/(a+1)-1=-1/(a+1)`.
For five primes this gives

\[
 H<C_N(1+\log(H/\log2)),\quad
 C_N=1.4\,30^8\,5^{9/2}(\log2)(\log3)(\log N)^3.
\]

The coefficient is an upper bound for fewer supporting primes as well.
The ratio `H/(1+log(H/log2))` increases for `H>log2`. At
`H=2^67 log2`, exact rational bounds make the other side less than
`0.695H`. This proves the ceiling for arbitrary heights in the stated
finite prime/support family. It does not justify that ceiling with
unrestricted support.

The theorem statement and parameter definitions were read in the
[publisher PDF, printed pp. 988–989](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21).
[Detailed specialization](../docs/research/T4-simultaneous-lattice-proof.md#4-unconditional-exponent-ceiling-for-primes-at-most-100000)
· [Exact scalar checks](../scripts/arithmetic/smooth_height_certificates.py).

### T4.3 Two exact certificates for the finite prime-pair domain

**Plain statement:** For every distinct prime pair `5<=p<q<=100000`, the
simultaneous square-logarithm kernel at `A=95,B=48` has no nonzero vector
in the signed square `[-2^67,2^67]^2`. The parity condition is omitted,
so this is an exclusion in the larger necessary-condition lattice.

**Proof idea:** Enumerate all 9,590 primes and 45,979,255 unordered pairs.
The first program reconstructs binary and ternary logarithms digit by
digit, verifies them by modular exponentiation, combines them by CRT,
and checks an exact Gauss-reduced basis of the complete kernel. The
second uses quadratic maps on deep principal units, intersects the two
congruence kernels successively, and verifies determinant bounds for the
whole exponent square. Its prime list is generated by trial division;
the first uses a sieve. Neither reads the other's logarithms, bases or
output. The independent audit reports its squared norm as a diagnostic,
but its exclusion depends on the determinant inequalities.

Both complete runs returned zero failed certificates. The common minimum
squared norm is `3219696046921479608431278176991964199487376` at
`(55457,80513)`, more than 73.92 times the squared box threshold
`43556142965880123323311949751266331066368`. The smallest independent
determinant margin exceeds 8.84. The common analytic
exponent bound is a separate written proof; these programs certify only
the finite lattice statement.

[Primary implementation](../scripts/arithmetic/same_side_support_lattice.cpp)
· [Independent audit](../scripts/arithmetic/audit_same_side_support.cpp)
· [Primary output](../docs/data/T4-same-side-primary-100000.json)
· [Audit output](../docs/data/T4-same-side-audit-100000.json)
· [Computation proof and reproduction record](../docs/research/T4-computation-audit.md).

### T4.4 Complete five-prime exclusion through index 100000

**Plain statement:** For `9<=n<=100000`, no consecutive positive
`n`-smooth integers carry the required factorial depths at 2 and 3 while
having at most five distinct prime divisors in their union. Below 9 the
admissible indices remain exactly 4,5,6,7,8; this statement about indices
does not assert that the four-prime table lists every five-prime pair.
Equivalently, any such pair with at most five supporting primes at any
`n>=9` must have an actual prime divisor above `100000`: if all actual
primes were at most that ceiling, replace `n` by `min(n,100000)`.
Smoothness is preserved and the required depths only become weaker.

**Proof idea:** T1.15 handles at most four primes. For five primes,
T1.20 handles opposite allocations of the depths. In the same-side
case, **T1.6** excludes a prime-power member, including the otherwise
missing four-versus-one arrangement. T1.21 handles two-versus-three,
where the deep member is exactly `2^i3^j`, and covers every arrangement
through 401. The remaining three-versus-two case has the shape displayed
at the top of this page. At `n>=100`, the depths imply its necessary
lattice conditions at `A=95,B=48`. T4.2 bounds its exponents and T4.3
excludes them. The ranges overlap, leaving no unchecked index.

Dependencies: T1.6, T1.15, T1.20, T1.21, T4.1, T4.2, T4.3. The earlier
finite computations are inherited from their recorded evidence; this
research does not claim to have rerun every prior certificate.

### T4.5 An unconditional upper bound for the mixed same-side arrangement

**Plain statement:** A pair of the form `X=2^i3^j t^k`,
`Y=p^r q^s=X+1` or `X-1`, with the five distinct primes at most `n`
and `i>=A_n,j>=B_n`, must satisfy `n<1000000`, without abc or any
other conjectural hypothesis.

**Proof idea:** The five-prime real logarithm bound first gives
`n<10^23` and `log H<51`. Divide the two exponents on `Y` by their
gcd. Elementary lifting loses fewer than 74 binary levels and 47 ternary
levels. If neither primitive exponent is coprime to 6, their sum is:
rewrite the two rational bases as `(p/q)^2,p^2`, with exponents
`s_0,r_0+s_0`. The second exponent is now coprime to 6, and the
logarithmic heights of both bases stay at most `2 log n`.

Apply Bugeaud (2002), Theorem 2, with modulus **24**, independent table
parameter **15**, `g=1`, and constant `c_2(15)=18`. Every local-unit and
exponent condition in that source is checked explicitly in the proof.
The first inequality gives `n<1300000`; substituting back into the real
height bound gives

\[
 n<4890(\log n)^2+\frac{3\log n}{\log2}+240.
\]

At `1000000`, the right side is below `933713`, and its ratio to `n`
decreases thereafter. This excludes the entire tail. It is not a bound
for the two-versus-three arrangement or arbitrary support.

[Full deduction and source hypotheses](../docs/research/T4-logarithm-bounds.md#2-an-unconditional-bound-on-the-two-moving-prime-arrangement)
· [Bugeaud, primary journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C29F69887B6E1FDAFA5557110BBA8433/S0010437X02000416a.pdf/linear-forms-in-two-m-adic-logarithms-and-applications-to-diophantine-problems.pdf).

### T4.6 Conditional bounds for a two-prime member with arbitrary opposite support

**Plain statement:** Assume exactly E1.43 at `j=0`, namely the announced
inequality `c<=K_0 rad(abc)^2` for coprime positive `a+b=c`, with
`K_0=2^(2^(2^90))`. Let consecutive positive integers be `n`-smooth.
If one member has exactly two distinct prime divisors and a prime
`p` in `{2,3,5}` divides the other member to depth at least `v_p(n!/4)`,
then `n<1.2*10^36`. If the prescribed 2- and 3-depths lie on opposite
members and the two-prime member contains the other small prime, then
`n<1.3*10^34`. There is no bound on the other member's support size.

**Proof idea:** The primorial estimate `P_n<=4^n` and E1.43 bound the
height. Chim's published Theorem 2.1 bounds the local valuation using a
quantity linear in the logarithm of the exponents. Specializing its
constants at 2,3,5, using Legendre's formula, and separating `n<2^(2^90)`
from its complement gives the stated cutoffs. The exact rational
comparisons are reproducible in the scalar certificate. The source's
large fixed floor means this theorem is not an improvement for the
modest unconditional exponent box of T4.2.

The external status of E1.43 is unchanged: it was announced without a
published proof and is assumed by the project. These are deductions
under that explicit hypothesis. The numerical cutoffs replace neither
an unconditional theorem nor a finite classification.

[Proof and full constant specialization](../docs/research/T4-logarithm-bounds.md#3-chims-linear-dependence-helps-at-the-announced-abc-height)
· [Chim (2025), Theorem 2.1](https://doi.org/10.1016/j.jnt.2024.07.012)
· [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality).

### T4.7 Binary certificate through prime one million

**Plain statement:** For distinct primes $5\le p,q\le10^6$, no nonzero
signed vector in the **closed** box $[-2^{78},2^{78}]^2$ satisfies
$p^xq^y\equiv\pm1\pmod{2^{296}}$.

**Proof idea:** At much larger indices the binary depth alone makes the
problem computationally tractable. The first program uses explicit binary
logarithms and looks for two small multipliers whose residues have opposite
signs. Every successful certificate implies that two independent integer
linear forms vanish. The second program maps principal units into an
additive group, then repeatedly changes the lattice basis using verified
seven-bit tables. A bound on the inverse matrix proves that the final
integral coordinates must vanish. Its 628-bit arithmetic needs only
296 bits of input congruence because the intervening squarings increase
the depth. Both methods covered 78,496 primes and 3,080,771,760 pairs.
Neither left any pair unresolved.

[Proofs, precision accounting and commands](../docs/research/T4-binary-certificates.md)
· [Second method](../docs/research/T4-transducer.md)
· [Primary code](../scripts/arithmetic/mixed_depth.cpp)
· [Audit code](../scripts/arithmetic/audit_mixed_depth.cpp).

### T4.8 The mixed arrangement is excluded at every index from nine

**Plain statement:** With the smoothness and depth conditions above,
$X=2^i3^jt^k$ and $Y=p^rq^s=X\pm1$ on five distinct primes
are impossible for every $n\ge9$.

**Proof idea:** The first route uses the binary computation. T1.21 excludes these cases through 401. At $n\ge304$
the binary depth is at least 299. T4.5 forces $n<10^6$, so T4.2
bounds the exponents by $2^{68}$, strictly inside the T4.7 box.
These ranges overlap.

**Second proof.** T4.4 covers the indices through 100000. For all larger
indices an interpolation determinant yields a contradiction at 2, 3
and infinity. After ruling out an even gcd of the exponents, a choice
of two rational bases modulo 24 reduces the height cost. Binomial rows
make the local expansion integral. Error rows cost a quadratic penalty
instead of forcing a hard cutoff on the matrix size. The smallest gap
between the lower and upper bounds on the normalized logarithm is 1,136.
This route uses the real logarithm estimate and the initial height
argument, independently of the million-prime-ceiling scan and of the
composite-logarithm cutoff.

[Full mixed determinant proof](../docs/research/T4-mixed-determinant.md)
· [Exact constants](../scripts/arithmetic/mixed_determinant.py)
· [Height and transfer checks](../scripts/arithmetic/depth_transfer.py).

### T4.9 A uniform bound on individual prime powers for the pure member

**Plain statement:** Let $n\ge10^8$, $X=2^i3^j$ with nonnegative
integer exponents and $h=\log X\ge1.24n$. Then for each prime
$5\le p\le n$, both signs satisfy
$$
 v_p(X\pm1)\log p<(h-1)/3.
$$
The local bound has no upper height or smoothness hypothesis.
For the prescribed depths, Legendre's formula supplies the height
condition. A smooth neighbour coprime to 6 needs at least four prime
factors, since its logarithm exceeds $h-1$. T1.21 handles the
complementary indices down to nine.

**Proof idea:** Work modulo the largest power of each individual
prime below or equal to $n$. Its logarithm exceeds half of
$\log n$. A further lattice congruence keeps the abscissae of an
interpolation determinant small even when the exponents grow without
bound. Two families of binomial rows give an integral lower valuation
bound. Translating the point set by a short lattice vector proves the
existence of a nonzero minor. Bounding the same minor over the reals
contradicts the assumed large prime-power contribution.

[Local transfer lemma and proof](../docs/research/T4-pure-determinant.md).

### T4.10 Complete classification of the indices for at most five primes

**Plain statement:** For $n\ge4$, consecutive positive $n$-smooth
integers whose product carries both prescribed factorial depths and
has at most five distinct prime factors exist exactly at
$n=4,5,6,7,8$. This is a classification of indices. It does not
enumerate every pair at each surviving index.

**Proof idea:** The small table of T1.15 supplies witnesses, for instance
the lower members 2, 5, 8, 35, 63 respectively. For $n\ge9$,
the allocation of primes is exhaustive as follows.

| Allocation | Exclusion |
| --- | --- |
| At most four primes | T1.15 |
| Five primes, split depths | T1.20 |
| Five primes, common depths, prime-power opposite member | T1.6 |
| Five primes, common depths, three on the deep member | T4.8 |
| Five primes, common depths, two on the deep member | T1.21 and T4.9 |

The two integers are coprime. The common deep member contains at least
2 and 3, so the last three rows exhaust the same-side allocations.
For example $63\cdot64=4032=2^6 3^2 7$ meets both prescribed
depths at 8. The relaxation allows its exponents to differ from the
ones in the exact factorial product. No abc or announcement hypothesis
enters this classification.

### T4.11 Growing support for the neighbour of a 2,3-product

**Plain statement:** Under T4.9's assumptions the individual contribution is in fact below
$4(h-1)/\log n$. For an $n$-smooth neighbour $Y$ coprime to
6 this implies $\omega(Y)>(\log n)/4$. In particular at least
five primes are required on that member from $10^8$ onward.

The asymptotic result is stronger. Along any unbounded sequence with
the prescribed factorial depths,
$$
  \liminf\frac{\omega(Y)}{\log n}
  \ge\frac1{\log 3}+\frac1{2\log 2}>1.631 .
$$

**Proof idea:** Choose a lattice coset by the **sum** of the differences
between the permitted column height and each actual height. Then
adapt the determinant dimension to the number of usable points.
The same estimates give a lower bound proportional to $(\log n)^2$
when $h\ge n\log n$, and to $n^\theta\log n$ when
$h\ge n^{1+\theta}$ for fixed $0<\theta<1/2$.
These are asymptotic implications with no asserted starting index.
[Proof and precise constants](../docs/research/T4-growing-support.md).

### T4.12 A six-prime allocation

**Plain statement:** For $n\ge304$, if the prescribed depths are together and the
opposite member has exactly two distinct prime factors, the product
has at least seven distinct prime factors.

**Proof idea:** At prime ceiling $10^6$ the six-prime real height bound
fits the $2^{78}$ binary certificate. Above it, squared bases in
the mixed determinant absorb either parity of the common exponent
divisor. This result leaves other six-prime allocations open.
[Six-prime proof](../docs/research/T4-six-mixed.md)
· [Exact numerical checks](../scripts/arithmetic/six_mixed.py).

### T4.13 A height bound for unrestricted opposite support

**Plain statement:** For positive $i,j$, if $X=2^i3^j$ and $Y=X\pm1$ is
$n$-smooth, then along any sequence with $n\to\infty$
$$
          \limsup\frac{(\log X)(\log n)^2}{n^2}\le40\log 2.
$$
No factorial depths are required.

**Proof idea:** Six families of binomial rows, refined to three for large primes, allow
the determinant to absorb the larger coordinate range at high heights.
Summing the local estimates and bounding the number of available primes
gives the upper bound. This leaves a gap above heights of order $n$.
[Proof with six and three families of rows](../docs/research/T4-pure-height.md).

## Verification and remaining work

The revised proofs and finite certificates received separate hostile
AI reviews. A fresh reviewer reran both new full sweeps. Prior T1 results
retain their recorded evidence. No human review is claimed.
[Review record](../docs/research/T4-extension-review.md).

The standalone files [SimultaneousSmoothDepth.lean](../lean/SimultaneousSmoothDepth.lean)
and [DepthTransfer.lean](../lean/DepthTransfer.lean) check auxiliary
integer implications under Lean 4.24.0. The nine axiom queries reported
only standard axioms. The determinant constructions, external inputs,
software and classification remain outside the project Lean build and
audit. No new claim has status `formalized`.

For six supporting primes, the three-versus-three arrangement introduces
a third exponent on both members. The binary two-variable certificate
does not cover this case. The unrestricted support problem remains open.

## Follow-up research (draft, 2026-12-10)

[Summed local heights, unrestricted allocations and rank three](../docs/research/T4-summed-height-rank-three.md)
develops an alternative height estimate by summing local logarithmic
inequalities over every prime of the opposite member. It proposes global
two-prime allocation exclusions without a total-support cap, excludes
four opposite primes for a pure deep member, and supplies two exact
rank-three certificates for all 762,355 odd prime triples through 1000.
With the recorded historical certificates it would exclude all six-prime
allocations for indices 304–1000 and give growing sidewise support via
Yu's quoted bound. These follow-up deductions await independent hostile
review and are not registered or promoted. The finite computations and
38 scalar checks were run, with source blobs and outputs preserved.
The standalone rank-three Lean draft was not built; neither the full
project build nor the axiom audit was available.

## Final handoff (2026-12-10)

[Final research handoff and evidence inventory](../docs/research/T4-final-handoff.md).
The complete latest finite sweeps, numerical checks, split orientations and
positive/negative controls were replayed successfully; all six output files
matched byte for byte. [Replay script](../scripts/arithmetic/t4_summed/replay.sh)
· [Replay record](../docs/data/t4_summed/final-replay.json).
The summed-height mathematical deductions remain unregistered drafts pending
independent review. Earlier statuses are unchanged. No full project build or
new Lean audit was available at finalization.
