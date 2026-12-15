# Almost independent values along a line through one factorial root

No abc, zero hypothesis or effective search bound enters the main theorem. Write $L=\log n$, $M=\log L$, use natural logarithms except where a base is displayed, and suppose

$$
m\ge2,\qquad n!\mid m^2-1,\qquad A=(m-1)/2,\quad B=(m+1)/2=A+1 .
$$

Here $m$ is an integer and $n$ tends to infinity. A relation is a subset whose product is a rational square. Its dimension means the dimension of this binary kernel. For fixed $C\ge1$ put $T=\lfloor Cn\rfloor$ and let $D$ be the least power of two greater than $T$. Choose one row of this table.

| Parameter $Z$ | Negative values $2\le x\le T$ | Positive values $2\le x\le T$ |
|---|---|---|
| $A$ | $B-Ax^2$ | $B D^2-Ax^2$ |
| $B$ | $B x^2-A D^2$ | $B x^2-A$ |

**Theorem.** Suppose $\log m\le C_0 nL$ for fixed $C_0>0$. There is a row for which **each column separately** has relation dimension at most

$$
\log_2 L+O_{C,C_0}(1). \tag{1}
$$

This includes every Brown root. One may choose the row for which $Z$ receives more log weight from primes through a sufficiently large fixed bound depending only on $C,C_0$. With the simpler rule $2\mid Z$, each dimension is $O_{C_0}(M)$ on $2\le x\le n$ or on the odd arguments $x=2t+1$ for $1\le t<n$, provided the chosen range is included in $2\le x\le T$. At either row, without any upper height restriction, only $O_C(n/L^2)$ nonsquare positions can participate in relations.

Each column consists of scaled versions of the original rational shifted probes. Indeed for $X,Y>0$,

$$
B X^2-A Y^2 =
 ((X+Y)/2)^2 + 2m ((X+Y)/2)((X-Y)/2) + ((X-Y)/2)^2 .
$$

Thus the two entries with fixed coordinate 1, restricted to $x=2t+1$, are precisely

$$
1-2t(t+1)(m-1),\qquad 1+2t(t+1)(m+1).
$$

In particular at least one of these two specific families on **all** $1\le t<n$ satisfies (1), by using $C=2$. On $1\le t\le\lfloor(n-1)/2\rfloor$ there is an exact conclusion at all heights. Every relation in either family consists only of singleton squares. The negative family is fully independent.

## 1. How many positions can participate?

Treat each column separately. For a value $P_x$ from one column write $P_x=\sigma d_x y_x^2$ with $\sigma\in\lbrace\pm1\rbrace$, $d_x$ positive squarefree and $y_x$ a positive integer. The signs in the table hold for large $n$ since $A\gg\sqrt{n!}$ and $D\le2T$.

Every prime $p\le n/3$ sees an even valuation and a square unit part, taken modulo $p$ for odd primes and modulo 8 at two. Indeed $AB=(m^2-1)/4$ with $A,B$ coprime. Thus the value $BX^2-AY^2$ is congruent to either $X^2$ or $Y^2$ modulo $p^{v_p(n!)}$ for odd $p$, or modulo $2^{v_2(n!)-2}$ at two. For $p\le n^{2/3}$ the factorial valuation dominates twice the valuation of either coordinate plus 5, since the latter valuations are $O_C(L)$. For $n^{2/3}<p\le n/3$ use $p^2>2T$ and $v_p(n!)\ge3$. Consequently all primes of $d_x$ exceed $n/3$, $\sigma d_x\equiv1\bmod 8$, and quadratic reciprocity gives

$$
(u/d_x)=1\qquad\text{for every prime }u\le n/3 .
$$

In the negative case $d_x\equiv7\bmod8$, so the reciprocity sign cancels $(-1/u)$ and $d_x>1$.

For $p>n/3$ a divisor of $P_x$ cannot divide the coefficient of $x^2$, by coprimality and the fixed coordinate being 1 or a power of two. There are at most two roots modulo $p$, hence $O_C(1)$ positions at each prime. If two distinct positions share $p$, it divides $(x-x')(x+x')$, so $p\le2T$. On a nonsquare position in any relation, all primes of $d_x$ must be shared. This applies to the **union** $S$ of the nonsquare positions in all relations. Hence

$$
\sum_{x\in S}\log d_x\ll_C n
$$

by the prime number theorem. The reviewed character count R1.52 with $c=1/2$, $K=2$ bounds the number of possible $1<d_x\le\exp(L^2/(4\log 2))$ by $n^{1/2+o(1)}$. Each occurs $O_C(1)$ times by taking any prime factor. The remaining values cost at least $L^2/(4\log2)$ each. This proves $|S|\ll_C n/L^2$.

For the two adjacent families on $1\le t\le\lfloor(n-1)/2\rfloor$, every odd prime $p\le n$ dividing a probe requires $p\mid 2t+1$, by reduction to either 1 or $(2t+1)^2$. When $p>n/3$ there is at most one such odd multiple up to $n$. An external shared prime would divide $(t-s)(t+s+1)$ for distinct positions $t,s$, impossible since both factors are nonzero with magnitude at most $n$. Thus every nonsquare has a private prime of odd valuation. At two all valuations are even. This proves the stated exact independence for sufficiently large $n$ without the upper height bound.

## 2. A sharper estimate for a common constant term

In a fixed row the column has the form

$$
P_x=d^2+c_x Z,\qquad d\in\lbrace1,D\rbrace,\qquad 0<|c_x|\le4T^2 .
$$

The $c_x$ are distinct integers. Set $V=\log Z\asymp_{C_0} nL$. For each prime $p\mid Z$ there is a sign character $\chi_p$ on the whole relation space such that every nonempty relation $I$ of size $k\le C_1 n/L^2$ satisfies

$$
\left|\sum_{p\mid Z}v_p(Z)\log p\thinspace\chi_p(I)\right|\ll\sqrt{k V L}. \tag{2}
$$

Here $C_1$ is any fixed constant, with the asymptotic threshold allowed to depend on $C,C_0,C_1$. The implied constant may be chosen absolute for large $n$. Compared with R1.43 the dependence on $k$ has decreased from $k$ to $\sqrt k$.

For clarity, these are the changes to the complete polynomial argument in [R1.43, §§2–3](2026-12-11-probe-rank.md). Put

$$
W=4d^2,\quad z=Z/W,\quad Q(t)=\prod_{x\in I}(1+4 c_x t),\quad
 y=y_I=\sigma_I\sqrt{\prod_{x\in I}P_x}/d^k,\quad X_0=8\max_{x\in I}|c_x|.
$$

Here $\sigma_I=1$ in a positive column and $\sigma_I=(-1)^{k/2}$ in a negative column. In the latter every relation has even length by the sign. With these choices

$$
y_I y_J=y_{I\triangle J}\prod_{x\in I\cap J}(P_x/d^2).
$$

Indeed in a negative column the ratio of the three signs is $(-1)^{|I\cap J|}$, supplying the signs of the overlap. This is needed even though each product is a square. Then $Q(z)=y^2$. Both $\log X_0,\log W$ are $O(L)$ **independent of $k$**. For $p\mid Z$ with $v_p(Z)>v_p(W)$, take $\chi_p(I)$ to be the sign of the rational unit $y$ modulo $p$, or modulo 4 at two. This defines a multiplicative character since every common factor $P_x/d^2$ is 1 modulo $p$ or 8 respectively. For other primes take the trivial character.

A small sign check uses $n=4,m=17$ in the first negative column. At $x=3,87,2607$ the numbers $9-8x^2$ equal $-7$ times the squares of $3,93,2787$ respectively. The three pair products have positive roots congruent to $1,-1,1$ modulo four in lexicographic order. Their product sign is negative, although the symmetric difference of the three pairs is empty. The correction $\sigma_I$ removes this failure.

Set $h=\max(1,\log W,\log X_0)$,

$$
l=\left\lfloor\sqrt{kV/(1000h)}\right\rfloor,\quad
 s=k,\quad e=l+s+1,\quad r=l+1-s,\quad j=2l+3 .
$$

Here $l/k\to\infty$ uniformly. For $S(t)=\sqrt{Q(t)}$ with $S(0)=1$, the coefficient argument of R1.43 yields integer polynomials $U_0,U_1$, $U_1\ne0$, of degrees at most $e,l$, for which $U_0+U_1 S$ vanishes through degree $j-1$. The coefficients of $U_0^2-Q U_1^2$ are bounded by $U^2$, and the absolute values of $U_0(z)\pm U_1(z)y$ are at most $U z^e$, with

$$
\log U\le
 \left(\frac{(l+1)(l+2)}{k}+\frac{k-1}{2}\right)\log X_0+
 \frac rk\log(2^{k+2}(l+2))+\log(4(e+1)(l+1)2^k).
$$

Only absolute values were used there in the series estimates, so negative $c_x$ are allowed. The first term is at most $(1+o(1))V/1000$. The others are $O(l+(l/k)\log(l+2)+k+\log(l+2))=o(V)$, since $l=O(\sqrt{kV})$ and $l/k=O(\sqrt V)$. Also $e\log W\ll\sqrt{k V L}=O_{C_0,C_1}(n)=o(V)$. Thus $W^{2e}U^2<Z$. Distinct nonzero $c_x$ make $Q$ squarefree. The nonzero integer polynomial $W^{2e}(U_0^2-Q U_1^2)(t/W)$ cannot vanish at $Z$, as after removing any power of $t$ its constant coefficient is nonzero and smaller than $Z$ in absolute value.

Both $d^k W^e(U_0(z)\pm U_1(z)y)$ are therefore nonzero integers. Put $w_p=\max(0,v_p(Z)-v_p(W))$. The truncation of $S$ at degree $j$ agrees with $\chi_p(I)y$ modulo $p^{j w_p}$ when $w_p>0$, by comparing squares modulo $p^{(j+1)w_p}$ and losing at most one power of two as in R1.43. Thus the integer of sign $\chi_p(I)$ is divisible by $p^{j w_p}$. Each sign class has total weight at most

$$
\log W+\frac{eV+\log(d^k U)}{j}.
$$

Twice this minus $V$ proves (2), since $2e-j=2k-1$, $\log(d^k U)=O(V)$ and $l\asymp\sqrt{kV/h}$.

## 3. Averaging over all relations

Fix $C_1$ larger by 1 than the implicit constant for the bound on $|S|$ in §1. The error in (2) is then at most $C_2 n$ for $k\le C_1n/L^2$, with $C_2$ depending only on $C,C_0$. Choose a fixed $Y$ so large that

$$
\frac12\sum_{p\le Y}\frac{\log p}{p}>3C_2 .
$$

This is possible by the prime number theorem and partial summation. The two weights $\sum_{p\le Y}v_p(Z)\log p$ for $Z=A,B$ sum to at least $\sum_{p\le Y}\lfloor n/p\rfloor\log p-2\log2$. The larger is therefore at least $2C_2 n$ for large $n$.

On any subspace whose union of supports has size $\le C_1n/L^2$, take the kernel of all characters at $p\le Y$, $p\mid Z$. If that kernel has size $J$, averaging the signed sum in (2) over it gives at least $2C_2 n$ because each character averages to 0 or 1. The upper bound is $V/J+C_2 n$, since only the empty relation has weight $V$ without (2). Therefore $J\ll_{C,C_0}L$, and the dimension before taking this kernel was at most $\pi(Y)+\log_2 J\le\log_2 L+O_{C,C_0}(1)$.

This argument applies first to any $\lceil 2\log_2 L\rceil$ singleton squares, contradicting their independence as relation vectors if there are that many. Hence all singleton squares together use $O(M)$ positions. Adding $S$ gives a union of supports of size $\le C_1n/L^2$, so the same argument applies to the whole space. This proves (1).

For the rule $2\mid Z$, use $v_2(Z)\log 2\ge(n-O(L))\log 2$ and restrict (2) to $k\le c n/L^2$ for a sufficiently small fixed $c>0$. The same averaging gives dimension $O(M)$ on any subspace supported on that many positions. To apply this to longer relations one needs a disjoint basis. On $2\le x\le n$ the prime rows have support at most two. Indeed $p>n$ gives at most two roots, $n/2<p\le n$ gives at most one multiple $x$ of $p$, and $n/3<p\le n/2$ gives at most the two multiples $p,2p$. Smaller rows vanish. The same holds for the odd progression $x=2t+1$, $1\le t<n$. For $p>n$ the odd arguments are distinct modulo $p$, for $n/2<p\le n$ there are at most two odd multiples, and for $n/3<p\le n/2$ the three possible multiples $jp$ with $j=1,3,5$ have distinct squares $j^2$ modulo $p$ for large $n$. In the latter range a divisor requires that the coefficient of the fixed squared coordinate be a multiple of $p^2$. Dividing the value by $p^2$ shows that at most one $j$ gives odd valuation. The disjoint basis follows from R1.42's component argument. There are $O(1)$ basis elements of size greater than $c n/(2L^2)$, and the rest fit greedily in $O(1)$ groups of total size at most $c n/L^2$ each after counting singleton squares as above. Summing the dimension bounds proves the dyadic version for these two ranges. For general $C$ only the row chosen using $Y$ is asserted.

## Scope

All estimates are asymptotic, including the exact independence on the shorter adjacent range. The selection of a row is necessary for the argument. It does not assert (1) at both rows, independence of the two columns jointly, or existence of a nonempty relation at a Brown solution. The original integer offsets in R1.45 have varying constant squares. The improvement here relies specifically on the fixed coordinate. No exclusion of a further Brown pair follows.

The outside estimates beyond R1.43 and R1.52 are [NIST DLMF §27.2(i), eq. 27.2.3](https://dlmf.nist.gov/27.2#E3) for the prime number theorem and [§27.9, eqs. 27.9.1–3 and their Jacobi extension](https://dlmf.nist.gov/27.9#E1) for quadratic reciprocity and the supplements.
