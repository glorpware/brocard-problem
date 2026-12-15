# Exact dyadic pivots of nested square-root jets

No external theorem is needed. The setup comes from the signed-root Padé argument in [the joint sign bounds](2026-12-11-joint-signs.md), sections "Setup" and "An integer bound for every k≥3".

## Statement

Take integers $k\ge1$, $1\le m\le 2^k$, and indeterminates $R_1,\ldots,R_k$. Let

$$
s_i(t)=\tfrac12\left(\sqrt{1+4R_it}-1\right),\qquad
 f_a(t)=\prod_{i\thinspace\colon\thinspace\operatorname{bit} _ {i-1}(a)=1}s_i(t)
 \quad (0\le a<2^k).
$$

The square roots have constant term 1. Thus $f_0=1$, and coordinate 1 corresponds to the least significant bit. The coefficients are integral by the recursion $s_i+s_i^2=R_it$. Let $M_m$ have entries $[t^h]f_a(t)$ with $0\le h<m$ and all $2^k$ columns. Let $D_m$ be the determinant on columns $0,\ldots,m-1$.

Substitute $R_i=z_0 z_1\cdots z_{i-1}$, and define

$$
b_\ell(m)=\sum_{h=0}^{m-1}\left\lfloor h/2^\ell\right\rfloor,
 \qquad C_m=\prod_{\ell=0}^{k-1}z_\ell^{b_\ell(m)}.
$$

Then every maximal minor of $M_m$ is divisible by $C_m$ over the integer polynomial ring and $D_m/C_m$ has odd constant term. All those quotients are independent of $z_0$.

Consequently, if $R_1>0$ is integral and the successive ratios $R_{i+1}/R_i$ are even positive integers, then

$$
v_2(D_m)=b_0(m)v_2(R_1)+
 \sum_{\ell=1}^{k-1} b_\ell(m)v_2(R_{\ell+1}/R_\ell).
$$

In particular every prefix of the square-root products gives a nonsingular Taylor matrix at its own length. The same holds for $R_i=n_i!/N!$ at increasing indices $N\le n_1<\cdots<n_k$ with all gaps at least two.

## Divisibility in characteristic zero

Fix $\ell$. Expand each column by degree $b$ in the variables $R_{\ell+1},\ldots,R_k$. At that degree its Taylor vector is a polynomial multiple of the first $m$ coefficients of

$$
t^b\prod_{i\le \ell,\ \operatorname{bit} _ {i-1}(a)=1}s_i(t).
$$

There are only $2^\ell$ possible such vectors for a given $b$. By multilinearity, a nonzero determinant contribution can therefore use any one $b$ at most $2^\ell$ times. Among $m$ nonnegative degrees with that restriction the minimum sum is $b_\ell(m)$. This proves divisibility by each required power of $z_\ell$, simultaneously since the $z_\ell$ are independent. Every minor is homogeneous in $R$ of degree $\sum_{h<m}h=b_0(m)$, giving the assertion about $z_0$.

## A nonzero residue in characteristic two

Reduce modulo two. The defining recursion and characteristic-two squaring give

$$
s_i(t)=\sum_{j\ge0}R_i^{2^j}t^{2^j}.
$$

All terms with $j\ge k$ disappear modulo $t^{2^k}$. For a Taylor row $h$ let $J(h)\subseteq\lbrace1,\ldots,k\rbrace$ be its set of bit positions with 1-based indexing. An entry at $(h,a)$ is zero when $|J(h)|>|J(a)|$, since adding powers of two cannot increase their count. In the case of equality there can be no binary carries, so the entry equals

$$
\det B_{J(h),J(a)},\qquad B_{ji}=R_i^{2^{j-1}},
$$

because in characteristic two the permutation signs disappear. Sorting rows and columns by bit count makes the prefix determinant block triangular.

Write $\Delta_i$ for the leading $i$-row minor of the square matrix $B$, and $\Delta_0=1$. Each is nonzero since its determinant terms are distinct monomials. Over the rational function field in characteristic two, Gaussian elimination therefore gives $B=LDU$, where $L,U$ are unit lower and upper triangular, respectively, and $D_{ii}=\Delta_i/\Delta_{i-1}$. For any fixed bit count, the index sets $J(h)$ for $h<m$ are closed under decreasing the sorted positions componentwise. The square submatrix of minors of $B$ on this family thus has determinant

$$
\prod_{h<m\text{ in this block}}\ \prod_{i\in J(h)}D_{ii}.
$$

Indeed, expanding every minor of $LDU$ by Cauchy–Binet, a nonzero minor of $L$ from rows $J$ to columns $K$ requires $K\le J$ componentwise, and similarly for $U$ with the inequality reversed. Hence no intermediate sets outside the family are needed. Both triangular minor matrices on that family have diagonal 1.

Let $e_i=\operatorname{card}\lbrace h<m:i\in J(h)\rbrace$, with $e_{k+1}=0$. The counts are nonincreasing because interchanging a present higher bit with an absent adjacent lower bit lowers the integer and pairs the unequal patterns injectively. Multiplying the block determinants gives

$$
D_m\equiv\prod_{i=1}^{k}\Delta_i^{e_i-e_{i+1}}\pmod 2.
$$

In $\Delta_i$, the determinant term that assigns the largest power to $R_1$, the next largest to $R_2$, and so forth is the unique monomial minimizing every tail degree simultaneously. For $\ell<i$ that minimum is $2^{i-\ell}-1$, while for $\ell\ge i$ it is zero. In the product the simultaneous minimum is therefore attained with coefficient 1, with exponent of $z_\ell$ equal to

$$
\sum_{i>\ell}(e_i-e_{i+1})(2^{i-\ell}-1)
 =\sum_{i>\ell}e_i2^{i-\ell-1}
 =\sum_{h<m}\lfloor h/2^\ell\rfloor=b_\ell(m).
$$

This proves the odd constant term. Specializing each $z_\ell$ for $\ell\ge1$ to an even integer proves the valuation formula.

## What this supplies for Padé approximation

When $m<2^k$, take the signed maximal minors of the first $m+1$ columns, divided by $C_m$, using sign $(-1)^{m+a}$ on deletion of column $a$. Call these integral polynomials $c_a$. Cofactor expansion gives

$$
\sum_{a=0}^m c_a f_a(t)=
 (D_{m+1}/C_m)t^m+O(t^{m+1}),\qquad
 c_m=D_m/C_m.
$$

At the stated even ratios the leading Taylor coefficient is nonzero and $c_m$ is odd. For $m=2^k-1$ the coefficient of the product of all $k$ roots can therefore be kept nonzero in the successive ratios, including at the origin of those ratios. The square-root basis differs from $s_i$ by a triangular affine change with factor 2 per selected root.

The construction proves nonvanishing of a coefficient and an exact Taylor order. The upper bound from cofactor expansion is still quadratic in $m$ for total degree in the original $R_i$ and for each individual successive ratio after substitution and division. Total degree in the ratios can cost another factor of $1+\log m$ since the first $m+1$ columns involve only $1+\lfloor\log_2 m\rfloor$ indices. It supplies no improved global counting exponent, and nonvanishing at the large evaluation point is a separate step. Equal valuations are a substantive boundary. For example $k=2,m=3,R_1=1,R_2=3$ gives $D_3=-6$, whose dyadic valuation is 1 instead of the formula's 0 when an odd ratio is incorrectly allowed.

## A restriction on a universal Padé argument

### The setting

Work over the rational numbers. For formal parameters $R_1=1,R_2,\ldots,R_k$ and polynomials $c_I\in\mathbb Q[R_2,\ldots,R_k]$ assume

$$
f=\sum_{I\subseteq\lbrace1,\ldots,k\rbrace} c_I\prod_{i\in I}(1+R_i t)^{1/2}
 \equiv 0\pmod {t^m}.
$$

All formal square roots have constant term 1. Suppose $k\ge 2$, $m\ge1$. Then every nonzero monomial in every $c_I$ has total degree at least

$$
\left\lceil\frac{\lfloor m/2\rfloor-k+1}2\right\rceil.
$$

More generally, if every term uses at most $e$ square roots among indices $2,\ldots,k$, replace $k-1$ in the numerator by $e$.

### Proof

Fix a degree $b$ in the independent ratios $R_2,\dots,R_k$. Every coefficient of a degree $b$ monomial in $f$ is $A(t)+B(t)\sqrt{1+t}$ with $\deg A,\deg B\le b$. When $b<\lfloor m/2\rfloor$, the norm $A^2-(1+t)B^2$ has degree less than $m$ and vanishes modulo $t^m$. It vanishes identically, forcing $A=B=0$ by comparison of even and odd degrees.

Now fix $a\in\lbrace0,1\rbrace$ and a homogeneous degree $h<\lfloor m/2\rfloor$ in the coefficients. Write $d_J$ for the homogeneous degree $h$ part of $c_{J\cup I_a}$, where $J\subseteq\lbrace2,\dots,k\rbrace$, $I_0=\varnothing$, and $I_1=\lbrace1\rbrace$. The vanishing of the separate polynomials $A,B$ in the preceding paragraph gives

$$
\sum_J d_J(R)\prod_{j\in J}(1+R_j t)^{1/2}\equiv 0\pmod{t^{\lfloor m/2\rfloor-h}}.
$$

Indeed its degree $j$ coefficient in $t$ has total degree $b=h+j$ in $R$. Distinct coefficient degrees $h$ contribute to different powers $j$ at that fixed $b$.

Substitute $R_j=y_j^2-1$ into the polynomial

$$
P(y)=\sum_J d_J(y^2-1)\prod_{j\in J} y_j.
$$

The last congruence implies that $P$ has multiplicity at least $\lfloor m/2\rfloor$ at $y=(1,\ldots,1)$. In detail, substituting $R_j t=u_j$ in the preceding homogeneous expansion, with its prefactor $t^h$, gives a series with all terms of degree at least $\lfloor m/2\rfloor$ in $u$. The change $u_j=2(y_j-1)+(y_j-1)^2$ preserves this lower bound, and the formal square roots equal $y_j$ at that branch. If any $d_J\ne0$, the polynomial is nonzero since the different $J$'s have distinct variable parities and the substitution into each $d_J$ is injective. Its degree is at most $2h+e$, which proves the bound.

### Scope

This blocks singling out a coefficient with nonzero constant term in the independent ratios once $m$ dominates $k$. It does not by itself block the analogous idea in the successive ratios $z_j=R_{j+1}/R_j$. A polynomial in the latter can have negative exponents in the former. Nor does it block domination by a leading term after common factors have been canceled. The setting is the multiquadratic curve underlying the local counting input in [the joint sign bounds](2026-12-11-joint-signs.md), sections "Setup" and "An integer bound for every k≥3".

[Exact replay of the pivots and boundary examples](../../scripts/approximation/square_root_jets.py).
