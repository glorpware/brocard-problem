# Summing adjacent hook constraints removes the polynomial loss

Use the [centralizer setup](2026-12-11-defect.md), with an odd prime $q$, a single $q$-cycle $\tau$, opposite traces $\alpha,\beta=\pm1$ on nonidentity 2-elements and $\tau$ respectively, and $H=S_L$ on any odd $L$ sufficiently large with $L+q+2\le n$, correcting parity on the two spare letters. Let $h(g)=\chi(g\tau)$ be the resulting virtual character of $S_L$ and $D_\pm$ its two absolute degrees. Use the same notation for the graph character $h_X$ defined in that proof. Put

$$
u=(\beta-\alpha)2^{1-L}\in\mathbb F_q,\qquad
 |x| _ q=\min_{a\in\mathbb Z,\ a\bmod q=x}|a|.
$$

Then for either character, with an absolute constant,

$$
D_+,D_-\gg 2^L\min\left(|4u| _ q,\frac{\sqrt L}{\log L}\right).
 \tag{1}
$$

In particular each is $\gg2^{n-q}$ on choosing the largest such odd $L$ when $n-q$ is sufficiently large, since $4u\ne0$. Both graph bounds follow with that scale. For an $H\times\langle\tau\rangle$-invariant lattice over $\mathbb Z_{(q)}$ realizing the restriction of an honest character, the same inequality applies to the two Tate dimensions if $L<q$, with the old restriction on $H$. This proof does not give the one-block Tate conclusion for $q\le L$. There is no prescription of the total degree used in deriving (1).

## 1. The available shapes

Use the test and notation of [the hook construction](2026-12-11-hook-test.md), including its arbitrary-length and dyadic coefficient addendum. Write $L=2d+1$, $R=\lfloor\sqrt L\rfloor$ and let $r_0$ be the least integer with $2(d-r_0)\le L-m$, for the logarithmic slack $m$ in that construction. Thus $r_0=O(\log L)$. For every $r_0\le r\le R$ carry out that construction starting with $h(z)^N=(1-z^2)^N$ where $N=d-r$. Indeed $N\ge A$, $2N\le L-m$, and the nonconstant-coordinate corrections still use their original orders, which are at least $N-3c/4$ at normal cost $c$. The single-variable and same-kind estimates hold unchanged. The mixed estimate is $L-N+3e$ as before. Averaging over the two signs preserves the hook restriction $(1-z^2)^N$, since it just interchanges the two hook variables. The test $T_r$ has identity coefficient 1, total coefficient zero, and coefficients in $\mathbb Z[1/2]$. Thus

$$
T_r(h)=\beta-\alpha\bmod q.
 \tag{2}
$$

The equality holds for $h_X$ as well since it agrees with $h$ on the support. All tests are in the same group.

For any irreducible contributing in at least one test, either the shape is a hook or its degree is $\gg\sqrt L\thinspace2^L$. To verify this, use the two longest successive removals $a,b$ and residual size $c=L-a-b$ in §5 of the construction. When $c\ge M$, that proof has a fixed positive entropy margin above $\log 2$, also if $a\le L/2$. Indeed the first part is bounded by $1-A/L$ and the largest two together are at most $1-M/L$, so the very same majorizing triple applies. When $\sqrt L\le c<M$, we have

$$
a/L\le1/2+5c/L,\qquad b/L\ge1/2-6c/L .
$$

Here $a,b$ are both macroscopic. The entropy for $t=c/L$ is at least that of $(1/2+5t,1/2-6t,t)$, greater than or equal to $\log 2+\epsilon t$ for some absolute $\epsilon>0$. Use concavity on $[0,1/32]$ and the strict comparison of the addendum at $1/32$ since $1/2+5/32<67/100$. This absorbs any fixed polynomial loss.

For $c<\sqrt L$ transpose as necessary so the first removal is a row. The second must be a column, by the same-kind bound, and $a,b=L/2+O(\sqrt L)$. Let $\mu$ be the remaining partition after the first removal. Then $\mu$ has $b$ rows, and $\sum(\mu_i-1)=c$. The two dimension ratios in the centralizer formula give

$$
f^\lambda\ge\binom La\binom{L-a}b\frac{a}{a+b}
          \left(1-\frac ca\right)\left(1-\frac c{b+1}\right).
$$

Indeed in the first product remove $\prod_{i=1}^b(1-1/(a+i))=a/(a+b)$ and bound the remaining product below by one minus the sum of its losses. Use the second product for the transposed $\mu$ with tail of size $c$. Thus $f^\lambda\gg\binom Lc 2^{L-c}/\sqrt L$ since $\binom{L-c}a\gg2^{L-c}/\sqrt L$. This last elementary central estimate follows by counting subsets with cardinality within two standard deviations of half the size, then using consecutive binomial ratios for $O(\sqrt L)$ steps. For $1\le c<\sqrt L$, $\binom Lc 2^{-c}\ge L/2$ by consecutive ratios. For $c=0$ the shape is a hook.

## 2. A sequence over the prime field

If any contributing non-hook has multiplicity nonzero modulo $q$, the degree lower bound just proved for $D_++D_-$ and $D_+-D_-=\beta$ imply (1). Otherwise only hooks need be retained in (2). Write $h_j$ for the integral multiplicity of the shape $(L-j,1^j)$, for $0\le j\le L-1$. The hook traces on a cycle type with $m_i$ cycles of size $i$ have generating polynomial

$$
\sum_{j=0}^{L-1}\chi_{(L-j,1^j)}t^j
 =\frac{\prod_i(1-(-t)^i)^{m_i}}{1+t}.
$$

Indeed expand the determinant of complete symmetric functions in the centralizer proof along the first row for a hook. It gives $\sum_{v=0}^j(-1)^v h_{L-j+v}^{\rm sym}e_{j-v}$ by the elementary determinant for a column, with superscript distinguishing the complete symmetric functions. Multiplication of the generating series by $1+t$ cancels consecutive terms and leaves $h_{L-j}^{\rm sym}e_j$ at $0\le j\le L$. Its value as a class function is the sum over invariant subsets of size $j$ of the signs on those subsets, by the power-sum expansion. This proves the formula. At the identity the degree is $\binom{L-1}j$.

The test evaluates the numerator by $p_1=1+t$ and $p_i=1-t^i$ at the even dyadic indices. This is precisely its hook restriction with $x=1,y=t$, so the generating polynomial after testing is

$$
4^{d-r}t^{d-r}(1+t)^{2r}.
$$

Let $z_i=(h_{d+i}+h_{d-i})/2\bmod q$ for $-R\le i\le R$. Equations (2) give

$$
\sum_{i=-r}^r\binom{2r}{r+i}(z_i-u)=0,\qquad r_0\le r\le R.         \tag{3}
$$

Here $4^d u=\beta-\alpha$. Put $w_i=z_i-u$. Then $w$ is symmetric. For the shift $E$ by one step, $Ew_i=w_{i+1}$, set $D=E^{-1}(1+E)^2$. Equations (3) say $(D^r w) _ 0=0$ on this range. They imply $(D^{r_0} w) _ j=0$ for $|j|\le R-r_0$. Induct in $|j|$ using the two extreme coefficients 1 in $D^{|j|}$ and symmetry, since two is invertible. Equivalently

$$
(1+E)^s w_j=0\quad (-R\le j\le R-s),\qquad s=2r_0.
 \tag{4}
$$

All shifts here are finite and use only entries in the stated interval.

If $q\le R$, let $Q$ be the smallest positive power of $q$ at least $s$. This is $\le R$ for large $L$, since either $Q=q$ or $Q\le s^2=O(\log^2 L)$. Multiplying (4) by $(1+E)^{Q-s}$ yields $w_{j+Q}+w_j=0$ on the resulting shorter interval. Hence $2z_{j+Q}+2z_j=4u$. Summing least absolute residues gives

$$
\sum_{|j|\le R}|2z_j| _ q\gg R |4u| _ q.                               \tag{5}
$$

If $q>R$, then $s<q$ and by (4) $w_j=(-1)^j P(j)$ for a polynomial over $\mathbb F_q$ of degree less than $s$. Indeed interpolate on the first $s$ consecutive entries after removing the signs, then use the vanishing $s$-th differences. When $P$ is constant, (5) holds by adjacent pairs. Otherwise each value of $2z_j$ occurs $O(s)$ times by the root bound on each parity. Each parity gives at most $R+1\le q$ distinct points with step two. In particular at most $(2\lfloor R/(8s)\rfloor+1)2(s-1)\le R$ entries have least absolute residue at most $R/(8s)$ once $R\ge4s$. Therefore at least half the entries have $|2z_j| _ q\gg R/s$.

Finally each central hook in this range has degree $\gg2^L/\sqrt L$, and $\sum_{|j|\le R}|2z_j| _ q\le2\sum_{|j|\le R}|h_{d+j}|$. This proves (1) for the sum of the signed degrees, and thus for each by their fixed difference.

One copy of a central hook has the smaller scale $2^L/\sqrt L$. The step from one test to the family (3) is what eliminates this loss. The [upper example](2026-12-11-centralizer-improvement.md) allows unrestricted degree and $q>L$. No upper construction at the exact Brown degree follows.
