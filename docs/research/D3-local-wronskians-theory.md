# D3: local Wronskians of polynomial factorial-product functions

Research date: 2026-12-10. Base commit: `560e24a4f789da5a76ce2b73696b039e8d1effcf`.

**Evidence status: derived; [independent AI referee review passed](D3-local-referee.md).** The
calculations below are exact identities and elementary arguments. A computational
reproduction or a Lean check of an auxiliary identity does not by itself verify
the entire analytic theorem. No abc hypothesis, announced December 2026 result,
or unproved distribution assertion is used here.

## 1. Scope and definitions

For an integer `J >= 0`, put

$$
Q_J(z)=\prod_{j=1}^J(1-jz),\qquad
 f_J(z)=Q_J(z)^{-1/2},\qquad Q_0=f_0=1.
$$

The square root is positive on the real interval `z < 1/J` when `J > 0`.
For functions `h_1,...,h_N`, our Wronskian convention is

$$
W(h_1,\ldots,h_N)=\det\big(h_c^{(r)}\big) _ {0\le r<N,\thinspace1\le c\le N}.
$$

An **extended complete Chebyshev system**, abbreviated ECT below, is an ordered
family for which each nonzero linear combination of its first `m` members has
at most `m-1` real zeros, counted with analytic multiplicity, for every `m`.

There are two different matrices in this subject. A Wronskian of the full
polynomial block basis `z^k f_J` concerns *all* coefficient choices. The
three-column differential determinant attached to *one chosen Padé triple*
concerns its three selected functions. Nonvanishing of the first does not
assert nonvanishing of the second. The companion note on the actual Padé
determinant treats that separate issue. The local results here do not improve
the published exponent for the number of Brocard indices.

## 2. Analytic independence

**Lemma 2.1.** If `J_1,...,J_t` are distinct nonnegative integers and
`p_1,...,p_t` are polynomials, then

$$
\sum_{i=1}^t p_i(z)f_{J_i}(z)=0
$$

on an open interval about zero implies that all the polynomials vanish.
The same conclusion holds when the identity is initially known on any open
subinterval of the common real domain.

**Proof.** Suppose some coefficient is nonzero and let `b` be the largest index
with a nonzero coefficient `p_b`. If `b=0`, the assertion reduces to the fact
that a nonzero polynomial is not identically zero. If `b>0`, put

$$
A(z)=\sum_{J<b}p_J(z)f_J(z).
$$

All summands defining `A` are real analytic in a neighborhood of `z_0=1/b`:
all their factors are strictly positive there. Analytic continuation along
`(-infinity,1/b)` carries the assumed relation to this boundary. Squaring
`A=-p_b f_b` and multiplying denominators gives

$$
(1-bz)Q_{b-1}(z)A(z)^2=p_b(z)^2.
$$

Both sides extend analytically across `z_0`. The factor `Q_{b-1}(z_0)` is
nonzero. If `A` is identically zero near `z_0`, then so is `p_b`, a contradiction.
Otherwise the left side has odd order `1+2 ord_{z_0} A`, whereas the right side
has even order `2 ord_{z_0}p_b`. This is impossible. The assertion follows.

For integers `t >= 1` and `d >= 0`, consequently every ordered subfamily of the functions

$$
\mathcal H=\lbrace z^k f_{J_i}:1\le i\le t,\ 0\le k\le d\rbrace
$$

is linearly independent over the constants.

We also use the elementary analytic Wronskian criterion: an independent finite
family of analytic functions has a Wronskian that is not identically zero.
For completeness, its contrapositive follows by induction. On a smaller open
interval where `h_1` does not vanish, divide all columns by `h_1`; column and
row operations give

$$
W(h_1,\ldots,h_N)=h_1^N
 W\big((h_2/h_1)',\ldots,(h_N/h_1)'\big).
$$

If the left side vanishes identically, induction gives a constant relation
between the derivatives on the right. Integration yields a constant relation
between `h_1,...,h_N`. Analytic continuation gives the relation on the original
connected interval. This proves the criterion without a genericity assumption.

## 3. An integer polynomial numerator for every block Wronskian

Let `B=max J_i >= 1`, let `Q=Q_B`, and for `0 <= J <= B` define

$$
B_J(z)=Q(z)Q_J'(z)/Q_J(z)
       =-\sum_{j=1}^J j\prod_{\substack{1\le \ell\le B\cr\ell\ne j}}
         (1-\ell z).
$$

Thus `B_J` is an integer polynomial of degree at most `B-1`; `B_0=0`.
For each column `z^k f_J`, set

$$
R_{0,J,k}=z^k,
 \qquad
 R_{r+1,J,k}=2Q R_{r,J,k}'-(2r Q'+B_J)R_{r,J,k}.
 \tag{3.1}
$$

Induction by differentiation proves the exact identity

$$
(z^k f_J)^{(r)}=
 \frac{f_J R_{r,J,k}}{2^rQ^r}.
 \tag{3.2}
$$

Every `R_{r,J,k}` has integer coefficients and degree at most
`k+r(B-1)`, unless it is zero, in which case that degree assertion is omitted.

For an ordered subfamily of `m` columns with indices `(J_c,k_c)`, put

$$
s_m=m(m-1)/2,\qquad
 P_m(z)=\det(R_{r,J_c,k_c}(z)) _ {0\le r<m,\thinspace1\le c\le m}.
$$

Factoring the row denominators and column functions in (3.2) gives

$$
W_m(z)=\frac{\prod_{c=1}^m f_{J_c}(z)}{2^{s_m}Q(z)^{s_m}}P_m(z).
 \tag{3.3}
$$

In particular `P_m` is a **nonzero integer polynomial**, by Section 2, and

$$
\deg P_m\le \sum_{c=1}^m k_c+(B-1)s_m.
 \tag{3.4}
$$

For the full family, of size `N=t(d+1)`, the first term is
`t d(d+1)/2`. No assertion that `P_m(0)` is nonzero is needed. A power of `z`
may divide a numerator, and must be removed before applying a root bound.

### 3.1 A completely explicit common coefficient bound

Write `||P||_1` for the sum of absolute values of its coefficients. Put

$$
H=(B+1)!,\qquad S=N(N-1)/2,
$$

$$
C=2d+B+(4B-2)\max(N-2,0),\qquad
 U=N!(HC)^S.
 \tag{3.5}
$$

These are positive integers. Since

$$
\Vert Q\Vert_1=H,\quad \Vert Q'\Vert_1\le BH,\quad \Vert B_J\Vert_1\le BH,
$$

recurrence (3.1) and the degree bound give

$$
\Vert R_{r+1,J,k}\Vert_1
 \le H\big(2k+B+(4B-2)r\big)\Vert R_{r,J,k}\Vert_1.
$$

For `0 <= r <= N-2` the factor in parentheses is at most `C`. Therefore
`||R_{r,J,k}||_1 <= (HC)^r` for `0 <= r < N`. Expanding a determinant into
its `m!` products and using the product inequality for the coefficient norm
shows, for every subfamily with `m <= N`,

$$
\Vert P_m\Vert_1\le m!(HC)^{s_m}\le U.
 \tag{3.6}
$$

This bound is deliberately coarse. It proves an unconditional explicit
threshold, while exact numerator coefficients supply much smaller thresholds.

### 3.2 An explicit punctured interval and its zero count

**Theorem 3.2.** Order the full family `mathcal H` in any fixed order and set

$$
\delta=\frac1{2\max(B,U)}.
 \tag{3.7}
$$

Every initial Wronskian is nonzero on `0 < z <= delta`. The family and every
ordered prefix are ECT on that interval. In particular every nonzero expression

$$
F(z)=\sum_{i=1}^t p_i(z)f_{J_i}(z),\qquad \deg p_i\le d,
$$

has at most `N-1` zeros there, counted with multiplicity. For every integer
`n >= 2 max(B,U)`, the full jet matrix through derivative order `N-1` at `1/n`
has full rank and

$$
\operatorname{ord} _ {1/n} F\le N-1.
$$

**Proof of nonvanishing.** Write a nonzero numerator as

$$
P_m(z)=z^{\nu}(a_0+a_1z+\cdots+a_Dz^D),\qquad a_0\ne0.
$$

Its coefficients are integers, so `|a_0| >= 1`. For
`0 < z <= delta <= 1/(2U) <= 1`,

$$
\left|\sum_{i\ge1}a_i z^i\right|
 \le z\sum_{i\ge1}|a_i|\le zU\le1/2<|a_0|.
$$

The parenthesis is nonzero. The remaining factors in (3.3) are nonzero since
`z <= 1/(2B) < 1/B`. This applies to every prefix.

**Proof of the zero count.** The implication from nonzero prefix Wronskians
is proved by induction on the family size, so no unverified version of a
Chebyshev criterion is needed. The first function is nonzero. Divide a linear
combination by it, differentiate, and use the `N-1` functions
`g_i=(h_{i+1}/h_1)'`. For each prefix,

$$
W(g_1,\ldots,g_m)=W(h_1,\ldots,h_{m+1})/h_1^{m+1},
$$

which is nonzero. If the differentiated combination is not identically zero,
induction bounds its zeros by `N-2`. Rolle's theorem, with multiplicities,
then bounds the original combination's zeros by `N-1`. If the derivative is
identically zero, the divided combination is a nonzero constant and has no
zeros. Arbitrarily many zeros are excluded by applying the same argument to
any finite selection of them. The identical argument gives every prefix.

If `B=0`, put the polynomial family in its natural order `1,z,...,z^d`;
its prefixes then have constant nonzero Wronskians, and the ordinary polynomial
degree bound applies on the whole real line. This separate case is not put into formula (3.5).

### 3.3 Practical certificates and the growing-parameter limitation

For an exact numerator `P=z^nu(a_0+a_1z+...+a_Dz^D)`, set
`T=sum_{i>=1}|a_i|`. If `T>0`, the interval

$$
0<z\le\min\lbrace1/(2B),\ |a_0|/(2T)\rbrace
 \tag{3.8}
$$

is certified; if `T=0`, only the restriction `z<1/B` is needed. Taking the
minimum over prefix numerators gives a machine-checkable certificate with
rational arithmetic only. Positivity after a change of variable, Sturm
sequences, or another exact real-root isolation method can improve this
coefficient-norm certificate.

The uniform bound has

$$
\log U=\log N!+S\big(\log((B+1)!)+\log C\big).
$$

For fixed `t`, this is generally of order at most
`N log N + N^2(B log(B+1)+log(d+BN))`. If `N>=2` and `B` grows as a positive power of `n`,
even with degree fixed, requiring `n >= 2U` does not fit the short-offset
regime in the published Brocard counting argument. The theorem supplies an
explicit local nonvanishing mechanism, not the uniform estimates required to
improve that argument. The next section gives a substantially smaller bound
for one special family.

## 4. Constant coefficients: a proof of the earlier positive Wronskian

**Theorem 4.1.** For integers `1 <= A < B`, the family `(1,f_A,f_B)` is ECT on
`z < 1/B`, and in particular on `0 <= z < 1/B`.

**Proof.** Put `x_j=j/(1-jz)`. On this interval all `x_j` are positive and
strictly increase with `j`, since

$$
x_j-x_i=\frac{j-i}{(1-jz)(1-iz)}>0\quad (i<j).
$$

Let `a_J=f_J'/f_J=(1/2) sum_{j<=J}x_j` and
`b_J=a_J'=(1/2)sum_{j<=J}x_j^2`. Direct expansion gives

$$
\frac{W(1,f_A,f_B)}{f_Af_B}
 =a_Aa_B(a_B-a_A)+a_Ab_B-a_Bb_A.
$$

The first summand is positive, while

$$
a_Ab_B-a_Bb_A
 =\frac14\sum_{i\le A<j\le B}x_ix_j(x_j-x_i)>0.
$$

Thus the third prefix Wronskian is positive. The first two are `1` and
`f_A'>0`, respectively. The zero-count induction in Section 3 applies.
The condition `A>=1` matters: if `A=0`, the first two functions coincide.

This validates the intended positive-index version of the earlier D3.2
statement, including the zero-count conclusion and multiplicities.

## 5. Degree one: a uniform linear local threshold

Consider the ordered family

$$
\mathcal E_J=(1,z,f_J,zf_J),\qquad J\ge1.
$$

Its first three Wronskians are `1`, `1`, and `f_J''>0`. The fourth is

$$
W(\mathcal E_J)=3(f_J'')^2-2f_J'f_J'''.
 \tag{5.1}
$$

Put `S_r=sum_{j=1}^J x_j^r`, with `x_j=j/(1-jz)`. Logarithmic differentiation
in (5.1) yields

$$
\frac{W(\mathcal E_J)}{f_J^2}
 =\frac{S_1^4+12S_2^2-16S_1S_3}{16}.
 \tag{5.2}
$$

**Theorem 5.1 (sharp integer reciprocal endpoints).** For every positive
integer `J`, let `n_0(J)` be the smallest positive integer `n` such that
`[0,1/n]` lies in the regular domain and is an ECT interval for the ordered
family `mathcal E_J`. Then

| Index | Exact `n_0(J)` | Certified ECT interval |
|---|---:|---|
| `J=1,2` | `J+1` | the entire interval `0 <= z < 1/J` |
| `J=3` | 13 | `0 <= z <= 1/13` |
| `J=4,5` | 7 | `0 <= z <= 1/7` |
| `J=6` | 8 | `0 <= z <= 1/8` |
| `J=7` | 9 | `0 <= z <= 1/9` |
| `J>=8` | `J+1` | `0 <= z <= 1/(J+1)` |

In particular the ECT property on `[0,1/n]` holds **if and only if**
`n >= n_0(J)`. Every nonzero `(a+bz)+(c+dz) f_J(z)` has at most three
zeros counted with multiplicity on the indicated interval. For every `J>=3`,
the whole regular interval `0 <= z < 1/J` is *not* an ECT interval for
this order. The classification is of intervals with integer reciprocal
endpoints; it does not purport to identify the first real zero exactly or
to classify every single isolated point where the Wronskian vanishes.

The proof for `J>=12` is analytic. The small cases use integer polynomial
identities and translated-coefficient certificates, including the explicit
examples below and the [finite certificate file](../data/D3-degree-one-certificates.json).

### 5.1 Indices one and two

For `J=1`, the right side of (5.2) is `-3 x_1^4/16<0`. For `J=2`, it factors as

$$
-\frac3{16}(x_1-x_2)^2(x_1^2+6x_1x_2+x_2^2)<0.
$$

Thus every prefix Wronskian is nonzero throughout the indicated regular domain.
An ECT family need not have every prefix Wronskian positive.

### 5.2 Every index at least twelve

Let `M=x_J=max_j x_j`. Since `S_3 <= M S_2`, completing the square gives

$$
\frac{W(\mathcal E_J)}{f_J^2}
 \ge\frac1{16}\left[
 S_1^4+12\left(S_2-\frac23S_1M\right)^2
       -\frac{16}{3}S_1^2M^2\right]
 \ge\frac{S_1^2}{16}\left(S_1^2-\frac{16}{3}M^2\right).
 \tag{5.3}
$$

For `0 <= z <= 1/(J+1)`, each ratio

$$
\frac{x_j}{x_J}=\frac jJ\frac{1-Jz}{1-jz}
$$

is nonincreasing in `z`: its derivative is
`(j/J)(j-J)/(1-jz)^2 <= 0`. Evaluating the sum of the ratios at the right
endpoint gives, with `h_J=sum_{k=1}^J 1/k`,

$$
\frac{S_1}{M}\ge\frac1J\sum_{j=1}^J\frac{j}{J+1-j}
 =\frac{J+1}{J}h_J-1=:b_J.
 \tag{5.4}
$$

This sequence is strictly increasing, because `h_J <= J` gives

$$
b_{J+1}-b_J=\frac{J+2}{(J+1)^2}-\frac{h_J}{J(J+1)}
 \ge\frac1{(J+1)^2}>0.
$$

At `J=12` the rational value is `b_12=785633/332640 > 7/3`. Hence
`S_1/M >= 7/3` for every `J>=12` on this whole interval, and (5.3) gives

$$
W(\mathcal E_J)/f_J^2\ge S_1^2M^2/144>0.
$$

As an alternative exact algebraic check of this final inequality,

$$
\begin{aligned}
 &9(S_1^4+12S_2^2-16S_1S_3)-S_1^2M^2\\
 &\quad=S_1^2(3S_1-7M)(3S_1+7M)
       +12(3S_2-2S_1M)^2+144S_1(MS_2-S_3).
\end{aligned}
$$

Every summand on the right is nonnegative. Since `1/J` is a singular
endpoint, `J+1` is already the smallest admissible integer denominator.

### 5.3 Index four: an exact positivity certificate

Let `H_4` be the integer polynomial

$$
\begin{aligned}
H_4(z)={}&100-3040z+41160z^2-329000z^3+1731770z^4\\
&-6329820z^5+16481530z^6-30807100z^7+41020335z^8\\
&-37924800z^9+23086080z^{10}-8294400z^{11}+1327104z^{12}.
\end{aligned}
$$

Substitution into (5.2), or recurrence (3.1), gives the polynomial identity

$$
W(\mathcal E_4)/f_4^2=3H_4(z)/Q_4(z)^4.
$$

Define `G_4(x)=x^12 H_4(1/x)`. The coefficients of `G_4(y+7)`, in ascending
powers of `y`, are

```text
1647138159, 6617259360, 10592531820, 9531101520,
5518621485, 2197336860, 622116630, 126870100,
18563270, 1905400, 130480, 5360, 100.
```

They are all positive. Therefore `G_4(x)>0` for every real `x>=7`, so
`H_4(z)>0` on `0<z<=1/7`. Also `H_4(0)=100>0`. In contrast,
`G_4(6)=-75376656<0`, so continuity puts a Wronskian zero strictly between
`1/7` and `1/6`. This is a finite integer identity certifying the entire
interval, rather than a sampled sign test. The argument in the next section
explains why the zero rules out every larger admissible reciprocal interval.

### 5.4 Index three and the exact integer threshold

Let

$$
H_3(z)=4-96z+808z^2-3480z^3+8730z^4-13284z^5
        +12042z^6-5940z^7+1215z^8.
$$

The exact identity is

$$
W(\mathcal E_3)/f_3^2=3H_3(z)/Q_3(z)^4.
 \tag{5.5}
$$

For `G_3(x)=x^8 H_3(1/x)`, translation gives

$$
\begin{aligned}
G_3(y+13)={}&69138959+137695364y+70125826y^2+17267668y^3\\
&+2445970y^4+210968y^5+11000y^6+320y^7+4y^8.
\end{aligned}
$$

All coefficients are positive. As above, this proves positivity of the fourth
Wronskian on `0<=z<=1/13`. In contrast,

$$
H_3(1/12)=-166081/5308416<0.
$$

Since `H_3(0)=4>0`, there is a zero strictly between `1/13` and `1/12`.
Every regular interval `[0,1/n_0]` with integer `n_0<=12` contains such a zero;
those with `n_0<=3` additionally fail to remain in the regular domain. At a
zero of the full Wronskian, a nonzero linear combination has its first four
jets zero, hence has a zero of multiplicity at least four. Thus such an
interval is not ECT. This proves the stated optimal integer threshold.

The earlier D3.3 values are also exact consequences of (5.5):

$$
W(\mathcal E_3)(0)/f_3(0)^2=12,\qquad
 W(\mathcal E_3)(1/4)/f_3(1/4)^2=-157456/27.
$$

### 5.5 A common finite certificate for indices three through eleven

Here is an integer-only way to reproduce the translations and verify every
remaining small case. Put

$$
U_j(z)=j\prod_{\substack{1\le k\le J\cr k\ne j}}(1-kz),
 \qquad T_r(z)=\sum_{j=1}^J U_j(z)^r.
$$

Thus `T_r=Q_J^r S_r`. By (5.2), the raw integer numerator is

$$
C_J(z)=16Q_J(z)^4 W(\mathcal E_J)/f_J(z)^2
       =T_1^4+12T_2^2-16T_1T_3.
$$

For `3<=J<=11`, let `H_J` be `C_J` divided by its positive integer content
(the gcd of its coefficients), and put `D=deg H_J`, `G_J(x)=x^D H_J(1/x)`.
Here `H_J(0)>0` by (5.6) below. In particular `C_3=48H_3`, `C_4=48H_4` in
the two explicit cases above. If `H_J(z)=sum_i c_i z^i`, the coefficient of
`y^k` in `G_J(n_0+y)` is the exact integer

$$
\sum_{i=0}^{D-k} c_i\binom{D-i}{k}n_0^{D-i-k}.
$$

The [full certificates](../data/D3-degree-one-certificates.json) record the
finite computations. The following compact table also gives direct checksums
for the formula. The minimum is taken over **all** translated coefficients,
including the endpoints.

| `J` | `n_0` | `D` | content | minimum coefficient | `G_J(n_0-1)` when regular |
|---:|---:|---:|---:|---:|---:|
| 3 | 13 | 8 | 48 | 4 | −13452561 |
| 4 | 7 | 12 | 48 | 100 | −75376656 |
| 5 | 7 | 16 | 3 | 10975 | −133576356096 |
| 6 | 8 | 20 | 3 | 48559 | −207403908915456 |
| 7 | 9 | 24 | 192 | 2597 | −1518579527353344 |
| 8 | 9 | 28 | 576 | 2487 | pole |
| 9 | 10 | 32 | 45 | 80385 | pole |
| 10 | 11 | 36 | 15 | 551155 | pole |
| 11 | 12 | 40 | 48 | 363484 | pole |

The positive translated coefficients prove `G_J(x)>0` for every real
`x>=n_0`. The reciprocal change of variables is positive, and `Q_J(z)>0`
on the regular interval. Thus the fourth Wronskian is positive on
`0<z<=1/n_0`, with the zero endpoint separately covered by (5.6). For
`J=3,...,7` the negative previous value places a Wronskian zero strictly
between `1/n_0` and `1/(n_0-1)`, proving optimality by the vanishing-jet
argument above. For `J=8,...,11`, the previous endpoint `1/J` is already a
pole. This completes the small-case proof. The table is for the **primitive**
numerators; multiplying the displayed checks by the positive content gives
the corresponding checks for the raw numerator `C_J`.

### 5.6 Why no global degree-one positivity survives from index three on

At zero the expression in (5.2) is

$$
\frac{J^2(J+1)^2}{768}
 (3J^4+6J^3-29J^2-32J+16).
 \tag{5.6}
$$

Writing `J=y+3` transforms the final factor into

$$
3y^4+42y^3+187y^2+280y+64,
$$

so (5.6) is positive for every integer `J>=3`. As `z` tends to `1/J` from
below, only `x_J` diverges, while all other `x_j` stay finite. Dividing (5.2)
by `x_J^4` therefore gives the limit `(1+12-16)/16=-3/16`. The expression is
negative sufficiently close to the pole. Continuity forces a zero in the
regular interval. A nonzero combination with a zero of order at least four
at that point proves the failure of the ECT property, not merely the failure
of one sufficient sign test.

## 6. Consequences and limits for the repository

1. The positive-index version of D3.2 now has an elementary proof, including
   the missing ECT/zero-count argument.
2. The D3.3 sign change is valid, but it does not prevent explicit local
   nonvanishing. The degree-one family now has sharp
   integer reciprocal interval thresholds for **all** `J`: index three needs
   13; indices four through seven need 7, 7, 8, 9; from index eight onward
   the first integer beyond the pole suffices.
3. For every fixed finite collection of polynomial blocks, Sections 2–3 give
   a nonzero integer Wronskian numerator, an explicit universal threshold, and
   a reproducible procedure for sharpening it. Zeros at the origin are handled
   by removing their exact multiplicity.
4. None of these conclusions asserts that the determinant of an arbitrarily
   chosen three-function Padé relation is nonzero at `1/n`. Nor does the large
   universal threshold fit the growing-offset counting argument. Those are
   separate mathematical questions.
5. The work is an unconditional local zero-estimate contribution. It does not
   classify Brown pairs, prove unconditional finiteness, or improve the
   published global counting exponent.

## 7. Verification checklist for an independent referee

The referee should check the half-order boundary argument, the exact factor
`2^r Q^r` in (3.2), the derivative and coefficient bounds, the necessity of
removing the origin multiplicity, and the quotient-Wronskian factor used by
Rolle induction. For the special family, the critical checks are (5.2), the
completed square in (5.3), the harmonic endpoint ratio in (5.4), the translated
integer polynomials for indices three through eleven, and the logical implication from a zero Wronskian to a
nonzero function with four vanishing jets. The factor `A>=1` in Theorem 4.1
and the exclusion of `z=0` in the general interval theorem are intentional.
