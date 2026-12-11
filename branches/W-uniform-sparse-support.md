# Uniform sparse support of a shifted factorial

Research branch: `research/side-uniform-sparse-support`.
Base: `1b9187c444631a7887f18b80a284ffe490832830`.
Date: 2026-12-10.

**Evidence:** W4.2 is a published input read directly. W4.3--W4.5 are
written deductions that passed an independent hostile AI review; see
[the review](../docs/research/side-sparse-support-hostile-review.md).
No abc, GRH, or announcement hypothesis is used. No Lean build is claimed.

The earlier W4.1 proposed the support/size tradeoff but left its dependence on
the number of prime factors unaudited. This note settles that precise
normalization question and develops explicit consequences, including the
rank-one case. It concerns the complete factorization of `n!+1`, whose
primes exceed `n`. The general smooth-neighbour theorem is being pursued on
`research/side-moving-prime-smooth-support` and is not claimed here.

All logarithms are natural unless a subscript 2 is displayed. Write

\[
 A=n!+1=\prod_{i=1}^r q_i^{f_i},\qquad
 a=v_2(n!)=n-s_2(n),\qquad P=\max_i q_i,
\]

where the `q_i` are distinct primes and `f_i` are positive integers.
Here `s_2(n)` is the number of ones in the binary expansion of `n`.
For `n>=4`, each `q_i>n`, each `f_i<n`, and `a>=n/2`.

### W4.2 Published input: rational p-adic logarithms

Plain statement: for `r>=2`, rational prime bases `q_i`, integer exponents
`b_i` not all zero, and `Lambda=product q_i^b_i-1` nonzero, put

\[
 C_r=(16e)^{2r+2}r^{3/2}\log(2r)\log2,
 \qquad B=\max(3,|b_1|,\ldots,|b_r|).
\]

At a prime `p` for which the bases are units, the inspected published
estimate gives

\[
 v_p(\Lambda)\le C_r\frac{p}{(\log p)^2}
       \left(\prod_i\log q_i\right)\log B. \tag{1}
\]

Proof idea: this is the degree-one specialization of the finite-place bound
displayed in the proof of Proposition 3.10 of Berczes, Evertse and Gyory,
*Effective results for hyper- and superelliptic equations over number
fields*, Publ. Math. Debrecen 82 (2013), 727--756, printed pp. 737--738,
[DOI](https://doi.org/10.5486/PMD.2013.5748),
[publisher PDF](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf).
The degree and ramification index are one, the residue-field norm is `p`,
and the rational height floor is `log 2`, below every prime height.
The paper explicitly attributes this bound to Yu (2007), Main Theorem,
p. 190. Yu's full proof was not accessed; the cited published statement
in the 2013 paper was inspected. The formula is non-strict.

There is no multiplicative-independence assumption. More importantly for
the present purpose, the rank dependence contains neither `r!` nor `r^r`:
`log C_r=2r log(16e)+O(log r)`. The earlier proposed rank-only expression was larger by
`r log(2r)/log2`. The source and normalization audit is recorded separately
in [the source note](../docs/research/side-sparse-support-source-audit.md).

### W4.3 Theorem A: exact product and largest-prime tradeoff

Plain statement: for `n>=4` and `r>=2`, define

\[
 K_r=\frac{2C_r}{(\log2)^2},\qquad
 B_f=\max(3,f_1,\ldots,f_r).
\]

Then

\[
 \boxed{\quad
 \prod_i\log q_i\ \ge\ \frac{a}{K_r\log B_f}
 \ \ge\ \frac{a}{K_r\log n}.
 \quad} \tag{2}
\]

Consequently

\[
 \boxed{\quad
 P\ge\exp\left(\left(\frac{a}{K_r\log n}\right)^{1/r}\right),
 \qquad
 \log\operatorname{rad}(A)\ge
 r\left(\frac{a}{K_r\log n}\right)^{1/r}.
 \quad} \tag{3}
\]

Proof idea: a prime dividing both `n!` and `n!+1` would divide one, so
each `q_i>n`. The elementary bound `n!+1<n^n` implies
`f_i log q_i<=log A<n log n`, hence `f_i<n` and `B_f<=n`.
Apply (1) at `p=2` to the exact product `A`, so `Lambda=n!` and its
valuation is exactly `a`. Division by positive quantities gives (2).
Every `log q_i<=log P`, yielding the first inequality in (3). AM--GM
applied to the positive numbers `log q_i` gives the radical bound.
The first two terms of Legendre's sum already show
`a>=floor(n/2)+floor(n/4)>=n/2` for `n>=4`.

For every fixed integer `r>=2`, (3) gives the effective bound

\[
 P\ge\exp\left((2K_r)^{-1/r}(n/\log n)^{1/r}\right). \tag{4}
\]

The explicit `K_r` must remain present if `r` varies. Treating its implied
constant as independent of `r` would not be justified.

### W4.4 Theorem B: an explicit support bound valid also at rank one

Plain statement: for every `n>=4`, with no restriction on `r>=1`,

\[
 \boxed{\quad
 r>\frac{\log n-\log\log n-\log2}{\log\log P+13}.
 \quad} \tag{5}
\]

In particular, for fixed `C>1`, at every index with `P<=n^C`,

\[
 r>\frac{\log n-\log\log n-\log2}
 {\log\log n+\log C+13}. \tag{6}
\]

Along any unbounded sequence of such indices this is
`r >= (1-o(1)) log n/log log n`. More generally, if
`P<=exp((log n)^A)` for fixed real `A>=1`, replace the denominator in
(5) by `A log log n+13`, giving leading constant `1/A`.
These are implications about the specified indices; existence of an
unbounded sequence is not asserted.

Proof idea: first establish `K_r<exp(13r)` uniformly for `r>=2`.
Indeed

\[
 \log K_r=(2r+2)(4\log2+1)+\tfrac32\log r
       +\log\log(2r)+\log(2/\log2).
\]

Use `2r+2<=3r`, `log2<7/10`, `log(2r)<=r`,
`log r<=r/e<3r/8`, and
`log(2/log2)<log3<6/5<=3r/5`. Thus

\[
 \log K_r<\left(\frac{57}{5}+\frac{15}{16}
                         +\frac35\right)r
             =\frac{207}{16}r<13r. \tag{7}
\]

The logarithmic bounds can be verified by elementary series:
`2/3<log2<7/10`, `e>8/3`, and `exp(6/5)>3`.
The inequality `log(2r)<=r` holds at `r=2` and its difference is
increasing thereafter. The global maximum of `log r/r` is `1/e`.

For `r>=2`, (2), (7), and `a>=n/2` imply

\[
 n/2\le a<e^{13r}(\log P)^r\log n. \tag{8}
\]

For `r=1`, write `A=q^f`. The elementary lifting formula in Theorem C
below gives `2^a<=f(q+1)`. Since `f<n<q` and `q+1<q^2`,
`2^a<q^3`; consequently
`a<(3/log2)log q<e^{13}(log q)log n`. Thus (8) holds at rank one
without applying a rank-two source outside its hypotheses.

Taking logarithms in (8) proves (5); its denominator is positive since
`P>n>=4`. In (6) that denominator is replaced by a larger one. Its
numerator is positive for `n>=4`. If `C<=1`, `P<=n^C` is impossible,
so this degenerate case is excluded explicitly. Taking the indicated
limits now introduces no hidden rank-dependent constant.

### W4.5 Theorem C: the prime-power case and a finite exponent restriction

Plain statement: if `n>=4` and `n!+1=q^f` for a prime `q` and
integer `f>=1`, then `q>n`, `f<n`, and

\[
 \begin{cases}
 q\ge 2^a+1,&f\text{ odd},\\
 q\ge2^{a-v_2(f)}-1\ge2^a/f-1>2^a/n-1,&f\text{ even}.
 \end{cases} \tag{9}
\]

For every such prime power with `n>=128`,

\[
 \boxed{\quad f<\log_2 n.\quad} \tag{10}
\]

Proof idea: `q` is odd. For odd `f`, LTE gives
`a=v_2(q-1)`. For even `f`, it gives
`a=v_2(q-1)+v_2(q+1)+v_2(f)-1`. Exactly one of the first two
valuations equals one, giving (9) and, in both cases,
`2^a<=f(q+1)`. No p-adic-logarithm theorem is required here.

For (10), put `L=log_2 n`. The stronger factorial estimate

\[
 n!+1<(n/2)^n\qquad(n\ge6) \tag{11}
\]

has base `6!+1=721<729`. If it holds at `n`, then
`(n+1)!+1<(n+1)(n/2)^n<((n+1)/2)^{n+1}`, because
`(1+1/n)^n>2` for `n>=2` by the binomial expansion. This proves
(11) for every integer `n>=6`.

Binary digit counting gives `a>=n-L-1`. For `n>=128`,
`n>2L^2+2L`, so `2^a/n>2`. Equation (9), also valid in its weaker
even-case form for odd `f`, therefore implies

\[
 \log_2 q> a-L-1\ge n-2L-2>0.
\]

Combining this with `f log_2 q=log_2(n!+1)<n(L-1)` yields

\[
 f<\frac{n(L-1)}{n-2L-2}<L.
\]

For completeness, `2^L>2L^2+2L` for all real `L>=7`: the
difference is 16 at 7, its first derivative is positive there using
`log2>2/3`, and its second derivative is positive for `L>=7`.
This also justifies every denominator and size comparison above.

### Auxiliary Lean source and verification scope

Plain statement: if positive reals `a,K,L`, a finite collection of
nonnegative weights bounded by `L`, and a scalar upper bound
`a<=K*product(weights)` are supplied, then
`a/K<=L^(number of weights)`. This is the algebraic transfer used in
(2)--(3), with `K` absorbing the exponent logarithm.

Proof idea: bound the finite product termwise, then divide by positive
`K`. The standalone source
[`SparseSupportTransfer.lean`](../lean/SparseSupportTransfer.lean)
contains the complete proposed Lean proof and an axiom-print command.
It imports Mathlib but does not assert Yu's theorem as a project axiom.
It was not compiled: this environment has neither Lean, Lake, nor elan.
It is an auxiliary draft, and does not formalize (1)--(10).

### What this implies for Brocard

If `n!+1=m^2`, then `omega(m)=r` and `P^+(m)=P`, so (2)--(6)
are necessary restrictions on a hypothetical root. In particular a
fixed number of prime divisors, all bounded by any fixed power of `n`,
is impossible for sufficiently large `n`, with explicit inequalities
available before the limit is taken. If the root is a prime power
`m=q^t`, (10) gives `2t<log_2 n` for `n>=128`.

These facts do not force any prime exponent in `n!+1` to be odd. They
still permit a prime root of exponential size, and sufficiently large
support also meets the bounds. No new unrestricted search range or
classification of Brocard indices is claimed. The principal open
question is to obtain a parity-sensitive obstruction, or to exclude the
large-prime and large-support possibilities left by these estimates.

The complementary exact one-depth prime-power-neighbour theorem is in
[the rank-one research note](T-prime-power-single-depth.md). It improves a relaxation of the equation,
and is not a stronger full-factorial exclusion than the existing T1.6.
