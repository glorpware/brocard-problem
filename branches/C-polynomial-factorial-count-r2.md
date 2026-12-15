# C7 — A separate determinant argument for fixed polynomials

This note investigates the extension of the Brown count to each fixed equation
`P(x)=s n!`, with `P in Z[x]`, `deg P=d>=2`, `s in Z` nonzero, and integer
`x`. All constants may depend on the complete fixed equation. It uses no abc
or other conjecture. Evidence status and review scope are recorded in
`claims.sql` and the [handoff](../docs/research/C8-brown-packing-handoff.md).

The independently AI-reviewed written conclusion is

$$
\operatorname{card}\lbrace1\le n\le X:\exists x\in\mathbb Z,\ P(x)=s n!\rbrace
\ll_{P,s}(1+\log X)^3.
\tag{1}
$$

It does not follow by assuming that a degree-`d` polynomial has at most `d`
roots modulo every prime power. For example, `x^2` has
`p^{floor(e/2)}` roots modulo `p^e`; `x^2-1` has four roots modulo `2^e`
for `e>=3`. Also, deleting finitely many primes from `log N!` loses a quantity
of order `N`, which is the scale of the gain needed below. The following local
lemma repairs both problems.

### C7.1 Root labels with multiplicities and fixed bad-prime losses

Plain statement: For a fixed nonconstant integer polynomial `P`, sufficiently
high `p`-adic valuation of `P(x)` places an integer `x` near an integral
`p`-adic root `alpha`. If its multiplicity in `P` is `m_alpha`, then
`v_p(x-alpha)>=v_p(P(x))/m_alpha-L_p`, where `L_p>=0` depends only on
`P,p`, is zero outside a finite set, and `sum_p L_p log p` is finite.
Consequently two points assigned the same root satisfy the corresponding
lower bound on `v_p(x-y)`.

Proof idea: Cleared Bézout identities bound common valuations between distinct
irreducible factors and between a factor and its derivative. A high valuation
therefore lies in one factor whose derivative valuation is bounded. The strong
form of Hensel's lemma gives the required root and distance.

Write

$$
P=c\prod_{j=1}^{t}f_j^{m_j},\qquad
d=\sum_jm_j\deg f_j,
\tag{2}
$$

with nonzero integer `c` and primitive distinct irreducible nonconstant
`f_j in Z[x]`. Choose a nonzero integer `D` divisible by `c` and the leading
coefficients, and belonging to every ideal `(f_i,f_j)` for `i!=j` and
`(f_j,f'_j)` in `Z[x]`. Rational Bézout identities exist because these pairs
are coprime over `Q[x]`; clearing their denominators and taking a common
multiple supplies `D`.

Fix a prime `p`, and put `a=v_p(c)`, `b=v_p(D)`,
`t_j=v_p(f_j(x))`, and `E=v_p(P(x))`. We only consider `P(x)!=0`.
Evaluation of the Bézout identities gives

$$
\min(t_i,t_j)\le b\quad(i\ne j),\qquad
\min(t_j,v_p(f' _ j(x)))\le b.
\tag{3}
$$

Suppose

$$
E>a+2db.
\tag{4}
$$

Since `sum_j m_j<=d`, some `t_j>2b`. It is unique, and every other
`t_i<=b`. Thus

$$
t_j\ge(E-a-db)/m_j,\qquad v_p(f' _ j(x))\le b,
\quad t_j>2v_p(f' _ j(x)).
$$

Strong Hensel gives an `alpha in Z_p` with `f_j(alpha)=0` and

$$
v_p(x-\alpha)=t_j-v_p(f' _ j(x))
\ge E/m_j-L_p,\qquad L_p:=a+(d+1)b.
\tag{5}
$$

The precise Hensel theorem used is Keith Conrad, *Hensel's Lemma*,
[Theorem 4.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf):
`|f(x)|_p<|f'(x)|_p^2` implies a root with exact displacement
`|x-alpha|_p=|f(x)/f'(x)|_p`. Equation (5) is weaker than this exact
displacement, so no rounding of a valuation is needed.

The possible labels are the integral `p`-adic roots of the factors `f_j`,
each assigned multiplicity `m_j`. Their total multiplicity is at most `d`.
If `x,y` have the same label, the ultrametric inequality gives

$$
v_p(x-y)\ge
\frac{\min(v_p(P(x)),v_p(P(y)))}{m_\alpha}-L_p.
\tag{6}
$$

For `p` not dividing `D`, `a=b=L_p=0`, and condition (4) is simply
`v_p(P(x))>0`. At these primes the simple root of the selected irreducible
factor modulo `p` lifts uniquely. At the finitely many primes dividing `D`,
`v_p(N!)` eventually exceeds (4), so all points from a factorial window with
sufficiently large base `N` satisfy it. The aggregate loss per pair is bounded
by the fixed constant

$$
C_P:=\sum_pL_p\log p=\log|c|+(d+1)\log|D|.
\tag{7}
$$

This retains the high powers of every bad prime, with a fixed valuation loss,
instead of discarding their entire factorial contribution.

### C7.2 Fixed-polynomial factorial indices have a cubic logarithmic count

Plain statement: For every fixed integer polynomial `P` of degree `d>=2` and
fixed nonzero integer `s`, equation (1) holds with an implied constant depending
on `P,s`. More locally, there are positive constants `c,C,N_0`, depending on
the fixed equation, such that every integer `N>=N_0` and integer
`0<=H<=cN/log(2N)` give at most `C log N` solution indices in `[N,N+H]`.

Proof idea: Group solutions by a root at one fixed good prime. In each group,
that prime contributes a strictly larger quadratic coefficient to the valuation
of the Vandermonde product than the generic degree-`d` estimate. The gain is
linear in `N`, and dominates both the growth across a short factorial window
and the fixed bad-prime losses. Pure powers of one linear factor require a
separate valuation argument.

**At least two distinct roots.** First suppose `P` has at least two distinct
complex roots. Fix a prime `p_0` not dividing `D`. If `P` has no root modulo
`p_0`, then `P(x)=s n!` is impossible for `n>=p_0`. Otherwise group the
chosen integer solutions by their root label at `p_0`. There are at most `d`
groups. Each common root has multiplicity `m_0<d`, because `P` has at least
two distinct roots.

Fix one group of `K` solution indices `n_i in [N,N+H]`, and choose one
integer `x_i` per index. For `N>=2`, the factorial values are distinct; since
`s!=0`, the integers `x_i` are distinct. Set

$$
V=\prod_{i<j}|x_i-x_j|>0,\quad M=\log N!,\quad
R=\log\frac{(N+H)!}{N!},\quad e_p=v_p(N!).
\tag{8}
$$

The product for zero or one pair is interpreted in the usual way; empty groups
need no division by `K`. Take `N` large enough that C7.1 applies at all bad
primes. Since `s` is an integer, `v_p(P(x_i))>=e_p` for every `p<=N`.

At a prime `p<=N`, write `k_alpha` for the number of points with each root
label. Weighted Cauchy--Schwarz and `m_alpha>=1` give

$$
\sum_\alpha k_\alpha^2/m_\alpha\ge K^2/d,
\qquad \sum_\alpha k_\alpha/m_\alpha\le K.
$$

Using (6) for equal-label pairs, and the nonnegative valuation of other
integer differences, yields

$$
v_p(V)\ge\frac{e_p}{2}(K^2/d-K)-\frac{L_p}{2}K^2.
\tag{9}
$$

At `p_0` all points have the same label and `L_{p_0}=0`, so instead use

$$
v_{p_0}(V)\ge\frac{e_{p_0}}{2m_0}(K^2-K).
$$

Relative to (9), this improves the lower bound by at least
`e_{p_0}(1/m_0-1/d)K^2/2`. The remaining linear correction is
`e_{p_0}(1-1/m_0)K/2>=0`; dropping it is legitimate. Since `V` is a
nonzero integer, summing valuations over `p<=N` and using (7) gives

$$
2\log V\ge(M/d+g_N-C_P)K^2-MK,
\quad g_N=(1/m_0-1/d)e_{p_0}\log p_0.
\tag{10}
$$

On the other hand, the leading term of fixed `P` bounds every solution by
`|x_i|<=C_{P,s}((N+H)!)^{1/d}` for a suitable positive constant. Enlarge
it so that `A:=log(2C_{P,s})>=0`. Then

$$
2\log V\le K(K-1)((M+R)/d+A)
\le K^2((M+R)/d+A).
\tag{11}
$$

Combining (10) and (11), a nonempty group satisfies

$$
\boxed{K\le\frac{M}{g_N-C_P-R/d-A}}
\tag{12}
$$

whenever the denominator is positive. This explicitly compares the gain from
one fixed prime with the archimedean Vandermonde cost.

**Uniform window choice.** Since `m_0<=d-1`, set

$$
\gamma_\ast:=\frac{\log p_0}{(p_0-1)d(d-1)}>0.
$$

Legendre's formula implies `g_N>=gamma_*N-O_P(log N)`. In particular
`g_N>=gamma_*N/2` for all sufficiently large `N`, uniformly over the
finitely many root groups. Take

$$
c=\min(1,d\gamma_\ast/8),\qquad 0\le H\le cN/\log(2N).
$$

For large `N` we have `H<=N`, so `R<=Hlog(2N)<=cN` and
`R/d<=gamma_*N/8`. Increase `N_0` so that `N_0>=max(2,p_0)` and also
`C_P+A<=gamma_*N/8`. The denominator in (12) is at least
`gamma_*N/4`. Since `M<=Nlog N`, each group has at most
`(4/gamma_*)log N` points, and all at most `d` groups have at most
`(4d/gamma_*)log N` points.

For each dyadic range starting at `A_j=2^j>=N_0`, use closed blocks with
`floor(cA_j/log(2A_j))+1` integer points and shorten the last block. The
monotonicity of `x/log(2x)` makes every block admissible at its own base.
There are `O_P(log A_j)` blocks, giving `O_{P,s}((log A_j)^2)` indices
per dyadic range and (1) after summation. Finitely many smaller indices are
absorbed in the constant. This construction includes the case of a one-point
last block.

**Only one distinct root.** In this case (2) has the form
`P(x)=c(ax+b)^d` for fixed integers `c,a!=0,b`, because an irreducible
factor of degree at least two has distinct conjugate roots in characteristic
zero. The fixed-prime gain above is zero and must not be used. For all large
`n`, Bertrand's postulate gives a prime `n/2<p<=n` larger than every prime
divisor of `cs`. Its valuation in `s n!` is exactly one, whereas its valuation
in `c(ax+b)^d` is a multiple of `d>=2`. Thus there are no sufficiently large
solutions in this case, which also proves (1).

**Lean:** [`Brocard.PolynomialCount.integral_polynomial_windows`](../lean/Brocard/Analytic/PolynomialWindow.lean) checks the local and global conclusions by the single-prime argument in [C5.46](C-polynomial-factorial-count-r3.md#c546-polylogarithmic-count-for-every-fixed-integral-polynomial). The local constant works from 64 onward.

### C7.3 Fixed rational coefficients and rational variables

Plain statement: The count in (1) also holds for each fixed `P in Q[x]` of
degree at least two, each fixed nonzero rational `s`, and rational `x`, with
constants depending on `P,s`. A rational variable has a bounded denominator
forced by the fixed equation; there is no additional free denominator parameter.

Proof idea: Clear coefficient denominators, then apply the rational-root
divisibility argument to `P(x)-s n!`. Scaling by the leading coefficient
turns every possible rational root into an integer and gives another fixed
integral polynomial-factorial equation.

After clearing fixed coefficient denominators, assume `P=sum_{j=0}^d a_j x^j`
and `s` are integers, with leading coefficient `a_d!=0`. If `x=u/v` is
in lowest terms and `v>0`, multiplying `P(u/v)=s n!` by `v^d` and reducing
modulo `v` gives `v|a_d u^d`. Since `gcd(u,v)=1`, it follows that `v|a_d`.
Thus `y=a_d x` is an integer. The polynomial

$$
Q(y):=a_d^{d-1}P(y/a_d)
=y^d+\sum_{j=0}^{d-1}a_j a_d^{d-1-j}y^j
$$

is monic and integral, and the equation becomes
`Q(y)=(a_d^{d-1}s)n!`. Conversely each such integer `y` gives a rational
`x=y/a_d` solving the original equation. The sets of solution indices are
therefore identical, and C7.2 applies to this fixed equation. Clearing the
original rational coefficients and multiplier first proves the stated extension.

**Lean:** [`Brocard.PolynomialCount.rational_polynomial_count`](../lean/Brocard/Analytic/RationalPolynomialCount.lean) clears the coefficients of $P/s$ once. The lemmas `rational_denominator` and `scale_witness` prove the denominator divisibility and the equivalence at each index.

## Scope and objections

| Issue tested | Treatment in this proof |
| --- | --- |
| Repeated roots | Local root labels carry their multiplicity; no degree bound for roots modulo arbitrary prime powers is assumed. |
| A pure power | Powers of a nonlinear factor retain multiple roots; a power of a single linear factor uses the separate Bertrand argument. |
| Nonmonic leading coefficient | Included in `D` and the fixed archimedean constant; no monicity is used. |
| Content, discriminant, resultant primes | The local lemma retains their factorial valuations with the fixed per-pair loss `C_P`. |
| Fixed rational polynomial or fixed rational `s` | Clear fixed denominators and apply the integral statement. |
| Integer `x` of either sign | The height bound uses absolute values; the integer Vandermonde remains nonzero. |
| Rational `x` | C7.3 shows the equation itself bounds the denominator; scale first, then apply the integer Vandermonde proof. |
| Varying `P` or coefficient-uniform constants | Outside the theorem; `N_0,c,C` depend on the complete fixed equation. |

Like the Brown count, (1) does not imply unconditional finiteness. The
published comparison is C5.1, Bui--Pratt--Zaharescu, Theorem 1.1 and Remark
1.4, DOI [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021).
Gallagher's original larger sieve already treats prime powers. This note claims
no priority for a generic determinant or sieve principle. Later literature and
the limits of the search are recorded in the handoff. The separate Brown proof
does not depend on any assertion of this polynomial extension.
