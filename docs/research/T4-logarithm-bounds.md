# Explicit height bounds for the simultaneous smooth-neighbour sieve

Research date: 2026-12-10. These are written deductions from published logarithm
bounds. They are not Lean proofs. The source statements listed below were opened
in their journal PDFs during this research. Numerical comparisons below use
outward rational bounds; decimal displays describe margins, not floating-point
certificates.

Let `a,b` be positive integers with `b=a+1`, let `H=log b`, and suppose every prime
of `ab` is at most `N` and `omega(ab)<=5`. In the factorial-depth application,
`n<=N`,

\[
 U=v_2(n!)-2,\qquad V=v_3(n!),\qquad 2^U3^V\mid ab.
\]

When both prescribed depths divide the same member, the first unresolved
five-prime arrangement has that member `X=2^i 3^j t^k` and the other member
`Y=r^u s^v=X+1` or `X-1`. The primes `r,s,t` are distinct and at least 5.
The finite sieve needs a bound on `u,v` independent of the height of `X,Y`.

## 1. The real logarithm input and the exponent box

Theorem 9.4, real-field case, of Bugeaud--Mignotte--Siksek gives, for the
nonzero expression `Lambda=product(alpha_i^e_i)-1` in a real number field of
degree `D`,

\[
 \log|\Lambda|>
 -1.4\,30^{s+3}s^{9/2}D^2(1+\log D)(1+\log B)\prod_i A_i,
\]

with `B=max |e_i|` and `A_i>=max(D h(alpha_i),|log alpha_i|,0.16)`.
Here take the field to be `Q`, the bases to be the primes of `ab`, and
`product(alpha_i^e_i)=a/b`. Thus `Lambda=-1/b`, `A_i=log alpha_i`, and
`B<=H/log 2`. The bases are positive, every exponent is integral, and
`Lambda` is nonzero. Both 2 and 3 occur in the factorial-depth range used by
the sieve. Padding the increasing bound up to five primes gives

\[
 H<A_N\{1+\log(H/\log2)\},\qquad
 A_N=1.4\,30^8 5^{9/2}(\log2)(\log3)(\log N)^3.                 \tag{1}
\]

The function `h/(1+log(h/log 2))` is increasing for `h>log 2`; its derivative
has the sign of `log(h/log 2)`. Therefore it suffices to disprove (1) at one
height to obtain an upper bound for all larger heights.

**Exponent box for `N=10000`.** Every prime exponent of either member is
strictly below

\[
 E=2^{66}=73786976294838206464.                                 \tag{2}
\]

Indeed, set `H_0=E log 2`. Use the rational enclosures

\[
 0.693<\log2<0.694,\quad \log3<1.099,\quad
 \log10000<9.211,\quad \sqrt5<2.237.
\]

They give `A_10000<765458384814710307` and

\[
 A_{10000}(1+66\log2)<0.712 E\log2.
\]

For the displayed margin one may even replace 66 by 67 and use only the
rational endpoints. The increasing function proves `H<H_0`, hence
`v_p(ab)<=H/log p<=H/log2<E`. This covers arbitrary heights in the stated
prime/support family. It is not a bound for unrestricted support.

The same rational check supplies larger boxes for larger finite prime ranges:

| Prime cutoff `N` | Upper bound on `log N` | Exponent box `E` | RHS/`E log2` at `H=E log2` |
|---|---:|---:|---:|
| 10000 | 9.211 | `2^66` | < 0.701 |
| 100000 | 11.513 | `2^67` | < 0.695 |
| 1000000 | 13.816 | `2^68` | < 0.609 |

These estimates retain the same support limit of five primes.

**Source.** Y. Bugeaud, M. Mignotte and S. Siksek, *Classical and modular
approaches to exponential Diophantine equations I. Fibonacci and Lucas
perfect powers*, Annals of Mathematics 163 (2006), 969--1018, Theorem 9.4,
printed pp. 988--989. The published theorem and its definitions were read.
It derives the displayed real-field form from Matveev, Corollary 2.3;
Matveev's original proof was not rechecked.
[Journal PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)
· [DOI](https://doi.org/10.4007/annals.2006.163.969).

## 2. An unconditional bound on the two-moving-prime arrangement

**Written deduction:** in the five-prime same-side arrangement just defined,
every index satisfies

\[
                         n<10^6.                              \tag{3}
\]

This does not settle the arrangement with `X=2^i3^j` and three prime factors
in `Y`, and does not give a practical bound for arbitrary support.

### 2.1 First height bound

For `n>=100`, Legendre's formula gives
`H>=(v_2(n!)-2) log2>=n log2-log n-3log2>=n/2`. Apply the
increasing height ratio from Section 1 at `n/2`. The elementary inequality
`2.8(log2)(log3)(1+log(n/(2log2)))/log n<3` then gives the
[existing T1.13 support bound](../../branches/T-depth-sparse.md#t113-the-total-support-and-its-allocation-between-the-neighbours)

\[
 n<3\,30^{s+3}s^{9/2}(\log n)^{s-1},\qquad s\le5.
\]

The increasing ratio `n/(log n)^4`, and evaluation at `10^23` using
`log(10^23)<53`, yield `n<10^23`. Equation (1) with `log n<53` then gives
`H<exp(51)`. An entirely rational check is

\[
 A_{\exp(53)}(1+51+0.367)<7636362588586241213242
 <(2.718)^{51}<\exp(51),
\]

where `-log(log 2)<0.367`. The notation `A_exp(53)` means substitute 53
for the logarithm in (1).

### 2.2 Normalize the exponents without losing the two local conditions

Let `d=gcd(u,v)`, `u_0=u/d`, `v_0=v/d`, and `W=r^(u_0)s^(v_0)`. Thus
`Y=W^d` and `gcd(u_0,v_0)=1`. Since `W^2` is 1 modulo 24, elementary
valuation lifting gives, for `p=2,3`,

\[
 v_p(Y^2-1)=v_p(W^2-1)+v_p(d).                                 \tag{4}
\]

Here `d<H<exp(51)`, hence `v_2(d)<74` and `v_3(d)<47`.

We apply the composite-modulus theorem to two rational bases and two
positive exponents. Its asymmetric exponent condition can be met explicitly:

| Primitive exponents | Bases `alpha_1,alpha_2` | Exponents `b_1,b_2` |
|---|---|---|
| `gcd(v_0,6)=1` | `r^2, s^(-2)` | `u_0,v_0` |
| Otherwise, `gcd(u_0,6)=1` | `s^2, r^(-2)` | `v_0,u_0` |
| Neither is coprime to 6 | `(r/s)^2, r^2` | `v_0,u_0+v_0` |

In the third row one primitive exponent is divisible by 2 but not 3, and
the other by 3 but not 2. Their sum is therefore coprime to 6. In every
row `gcd(b_2,6)=1`. Each base is 1 modulo 24 in the rational local-unit
sense; its logarithmic height is at most `2 log n`. The two bases are
multiplicatively independent, as is checked directly at the distinct primes
`r,s`. The quantity `Lambda=alpha_1^b_1-alpha_2^b_2` is a rational
2,3-adic unit times `W^2-1`, with a possible minus sign. For example the
third row gives

\[
 (r/s)^{2v_0}-r^{2(u_0+v_0)}
 =-r^{2v_0}s^{-2v_0}(W^2-1).
\]

This addresses both the greatest-common-divisor condition in Theorem 2
and the asymmetric condition preceding Theorem 1 in the source. It avoids
assuming that arbitrary coprime exponents are individually coprime to 6.

### 2.3 Apply the simultaneous 2,3-adic bound

Apply Theorem 2 of Bugeaud (2002) with modulus `m=24`, parameter `mu=15`,
and `g=1`. Hypothesis (H1) holds since the first base is 1 modulo `2^3`
and modulo 3; the second is also 1 at these places. Hypothesis (H2) holds
since both bases are 1 modulo 4. The source's smaller, multiplicatively
independent constant is `c_2(15)=18`. Set `L=log n` and
`log A_1=log A_2=2L`. The exponent parameter satisfies

\[
 b'=\frac{b_1+b_2}{2L}
 \le\frac{u_0+v_0}{L}
 \le\frac{H}{L\log5}\le\frac{H}{(\log5)^2}.
\]

The theorem now gives

\[
 v_{24}(W^2-1)\le
 \frac{72L^2}{(\log24)^4}
 \max\{\log b'+\log\log24+0.64,15\log24\}^{2}.                 \tag{5}
\]

We may assume `n>=100000`, since smaller indices already satisfy (3).
As `H<exp(51)`, `log(log5)>0.475`, `log(log24)<1.157`, and
`log24<3.179`, the maximum in (5) is below 52. With `log24>3.178`,
its coefficient of `L^2` is below 1910.

For the lower bound, `X` is divisible by 4. Exactly one of `Y-1,Y+1`
has binary valuation 1 and the other equals `X`. Therefore

\[
 v_2(Y^2-1)\ge n-\frac{L}{\log2}-2,\qquad
 v_3(Y^2-1)\ge\frac n2-1-\frac{L}{\log3}.
\]

Apply (4), divide the binary valuation by 3, and take the integer part.
Both places give the common, deliberately weakened lower bound

\[
 v_{24}(W^2-1)\ge \frac n3-\frac{L}{\log2}-80.                 \tag{6}
\]

Combining (5)--(6) gives

\[
 n<5730L^2+\frac{3L}{\log2}+240.
\]

At `n=1300000`, use `L<14.08` and `log2>0.693`: the right side is
less than 1136253. Each term divided by `n` decreases thereafter. Thus
`n<1300000`.

Equation (1) now gives `H<exp(47)`; even the larger substitution
`log n<16.4` suffices. The rational left bound at that height is below
208969032828826818484, whereas `(2.718)^47>256876433396661821519`.
Consequently the maximum in (5) is below 48. Its coefficient is below
1630, and

\[
 n<4890L^2+\frac{3L}{\log2}+240.
\]

At `n=1000000`, using `L<13.816`, the right side is below 933713.
Monotonicity proves (3).

The same real estimate gives an exponent box `2^68` throughout this
remaining prime range (see the table in Section 1). Completing a
simultaneous lattice scan up to this prime cutoff would close this
particular arrangement. The existence of a finite cutoff alone does not
do so.

**Source.** Y. Bugeaud, *Linear forms in two m-adic logarithms and applications
to Diophantine problems*, Compositio Mathematica 132 (2002), 137--158:
definitions and hypotheses (H1), (H2), pp. 138--139; Theorem 2 and its
constant table, p. 140. Here the table parameter `mu` is 15 and the modulus
`m` is 24; they are distinct symbols. The theorem and the asymmetric
condition preceding Theorem 1 were read in the journal PDF. The basis
change above is our deduction, not a statement attributed to that paper.
[DOI](https://doi.org/10.1023/A:1015825809661)
· [Journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C29F69887B6E1FDAFA5557110BBA8433/S0010437X02000416a.pdf/linear-forms-in-two-m-adic-logarithms-and-applications-to-diophantine-problems.pdf).

## 3. Chim's linear dependence helps at the announced abc height

The following is a separate, conditional deduction. Assume exactly E1.43 at
`j=0`: for coprime positive `A+B=C`,

\[
 C\le K_0\operatorname{rad}(ABC)^2,
 \qquad K_0=2^{2^{2^{90}}}.
\]

This remains the project's announced hypothesis with no published proof.
Let `a,b=a+1` be `n`-smooth, and let a member `Z=r^u s^v` have exactly two
distinct prime factors. If `p` is any prime in `{2,3,5}` which divides the
other member to depth at least `v_p(n!/4)`, then

\[
 n<1.2\cdot10^{36}.                                          \tag{7}
\]

If the 2- and 3-depths divide opposite members and `Z` contains one of 2,3
as a base, then

\[
 n<1.3\cdot10^{34}.                                          \tag{8}
\]

No restriction on the number of primes in the other member is needed.

**Specialized published input.** For the rational bases `r,s^(-1)`, positive
exponents `2u,2v`, and `g<=p-1`, Theorem 2.1 of Chim gives an upper bound
for `v_p(Z^2-1)`. Write

\[
 F_p=\frac{Z_p\log p}{2}+4.85,\quad
 Q_p=\frac{C_p p(p-1)F_p}{(\log p)^3},
\]

with `(C_2,Z_2)=(4250,4)`, `(C_3,Z_3)=(4650,3)`, and
`(C_5,Z_5)=(3300,3/2)`. If `L_i>=max(log r_i,log p)` and
`b'=2u/L_2+2v/L_1`, its consequence is

\[
 (p-1)v_p(Z^2-1)<Q_p L_1L_2
 \max\{\log b'+\log\log p,1000\log p,180F_p\log p\}.          \tag{9}
\]

Outward rational evaluation gives `Q_p<160000` for all three primes;
for split allocations, `Q_p log3<176000` for `p=2,3`.
The fixed terms in the maximum are below 1800. The bases are distinct
primes, hence multiplicatively independent; taking the reciprocal of the
second base preserves its logarithmic height and its zero `p`-valuation.

**Proof of the conditional cutoffs.** Put `T=2^90`, `M=2^T`, `L=log n`.
The elementary primorial bound `product_(q<=n) q<=4^n` gives

\[
 H\le M\log2+4n\log2.
\]

For completeness, the primorial inequality follows by induction: at odd
`n=2k+1`, the primes in `(k+1,2k+1]` divide `binom(2k+1,k)<2^(2k)`;
combine with the induction bound for `k+1`. At even `n>=4`, `n` is
composite and the primorial equals the preceding one. The small cases are
direct.

Since `L_i>=log2`, `b'<6H`. If `n<M`, then `H<4M`, so the maximum in (9)
is below `0.694T`. If `n>=M`, then `H<4n` and the maximum is below `L+4`.
For `n>=100000`, Legendre's digit formula gives

\[
 (p-1)v_p(n!/4)>0.999n\quad(p=2,3,5).
\]

For the generic bound take `L_1=L_2=L`. In the first range, necessarily
`0.999n<160000(0.694T)L^2`. At `n=1.2*10^36`, use `L<83.1`; the ratio
of the right side to the left side is below 0.792. Since `L^2/n` decreases
thereafter, this proves (7) in the first range. In the second range the
necessary inequality is `0.999n<160000 L^2(L+4)`, already false at `10^36`
and decreasing after division by `n`. As `M>10^36`, this excludes that range.

For split allocation take one `L_i=log3` and the other `L`. The first-range
necessary inequality becomes `0.999n<176000(0.694T)L`. At `n=1.3*10^34`,
use `L<78.6`; its ratio is below 0.916. Monotonicity of `L/n` proves (8).
The already-excluded second range needs no new argument.

**Source.** K. C. Chim, *Lower bounds for linear forms in two p-adic
logarithms*, Journal of Number Theory 266 (2025), 295--349, definitions on
pp. 297--298 and Theorem 2.1, equations (2.4)--(2.6), p. 299. The statement
was inspected in the institutional copy of the published article. Its proof
was not reverified. The constant has linear dependence on the logarithm of
the exponent bound, but a large fixed floor. Thus it is useful for (7)--(8)
and worse than the older estimate for the modest exponent box of Section 1.
[Institutional PDF](https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf)
· [DOI](https://doi.org/10.1016/j.jnt.2024.07.012).

## 4. Exact numerical checks and limitations

The displayed inequalities can be reproduced using rational arithmetic.
The small logarithm enclosures follow, for example, from

\[
 \log x=2\sum_{j=0}^{k-1}\frac{z^{2j+1}}{2j+1}+R_k,
 \quad z=\frac{x-1}{x+1},\quad
 0<R_k<\frac{2z^{2k+1}}{(2k+1)(1-z^2)}\quad(x>1).
\]

Range reduction to `[1,2]` makes these checks short. Likewise the positive
Taylor series bounds `e>2.718`; the square comparison gives `sqrt5<2.237`.
The following rational upper coefficients were used:

| Check | Outward bound used | Margin at the stated endpoint |
|---|---:|---:|
| Five-prime support bound at `10^23` | `log n<53`, `sqrt5<2.237` | RHS/`n` < 0.218 |
| `H<exp(51)` | `log n<53`, `-log(log2)<0.367` | RHS/`(2.718)^51` < 0.545 |
| `H<exp(47)` | `log n<16.4` | RHS/`(2.718)^47` < 0.814 |
| First coefficient of (5) | `72*52^2/(3.178)^4<1910` | index ratio < 0.875 at 1300000 |
| Refined coefficient of (5) | `72*48^2/(3.178)^4<1630` | index ratio < 0.934 at 1000000 |
| `Q_2,Q_3,Q_5` | respectively < 159318, 136966, 95978 | all < 160000 |
| Conditional generic bound | rational `160000*(694/1000)*2^90*(831/10)^2` | ratio < 0.792 |
| Conditional split bound | rational `176000*(694/1000)*2^90*(786/10)` | ratio < 0.916 |

None of these comparisons replaces the finite lattice certificate. Section 1
supplies the exponent box for that certificate; Section 2 bounds a larger
but still uncomputed region; Section 3 is conditional and allows much wider
support. The composite-modulus proof uses the explicit basis change in Section 2.2.
These results make no claim to settle Brocard's equation.
