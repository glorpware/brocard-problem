# A large family of shifted squareclasses at one factorial root

All logarithms are natural unless a base is displayed. Put $L=\log n$, $M=\log L$. A squareclass records a positive rational number up to multiplication by a rational square. Multiplication is addition in a vector space over $\mathbf F_2$. Throughout let

$$
n!\mid m^2-1,\qquad m\in\mathbf Z,\quad m\ge2,\qquad
 \log m\le C_0 nL
 \tag{1}
$$

where $C_0$ is any fixed positive constant. The choice $C_0\ge 1/2$ covers every Brown solution. Increasing $C_0$ as needed allows multipliers growing as any specified fixed power of $n!$. Write

$$
H_a=a^2+2am+1=(m+a)^2-(m^2-1) .
$$

A relation on a finite set of offsets is a subset $I$ for which $\prod_{a\in I}H_a$ is a square. Singletons are allowed. The relations form a binary vector space $\mathcal D$ under symmetric difference. Its dimension equals the number of probes minus the rank of their squareclasses.

## 1. Consequences

* **Rank.** On $2\le a\le \lfloor n/4\rfloor$, or even $2\le a\le q_n-2$ with $q_n$ the first prime above $n/3$, one has

$$
\dim\mathcal D\ll_{C_0}\frac{\sqrt n\log n}{\log\log n}.
 \tag{2}
$$

This includes all individual squares. In fact (2) holds throughout $2\le a\le n-1$. No generalized Riemann hypothesis is assumed. The height condition in (1) is essential to the comparison. [R1.35](../../branches/R-grh-shift-rank.md) gives $O(\sqrt n\log n)$ for dependencies among **nonsquares**, conditional on Dirichlet GRH but uniform even at arbitrarily large heights. It also gives a lower bound on the length of every such relation. We allow short relations and control their number.
* **List of short relations.** On $2\le a\le n^A$ for any fixed $A>0$, there are at most $n^{o(1)}$ relations of cardinality at most $c\sqrt n\thinspace M/L$ for some constant $c>0$ depending only on $A,C_0$. This count includes the empty set.
* **Square probes.** Let $H=H(n)\ge2$ with $\log H=o(n/(L M^2))$. For $m^2=n!+1$,

$$
\operatorname{card}\lbrace2\le a\le H:H_a\text{ is a square}\rbrace
 \le \log_2 L-\log_2(2\log 2)+o(1) .
 \tag{3}
$$

For general (1) replace the right side by $\log_2 L+O_{C_0}(1)$. The same bounds hold for the dimension of any subspace whose union of supports has cardinality $O(M)$. For Brown indices this constrains *all* positive factor pairs $uv=n!/4$, $u\le v$, satisfying $u+v\le m+H$. There is one pair with sum $m$, at most one with sum $m+1$, and the remaining number satisfies (3). There is no coprimality condition on these pairs.

Here and below the asymptotics apply as $n\to\infty$ through any such inputs. They do not assert that a fourth Brown index exists. Bounds on dependencies are necessary restrictions. The original equation does not come with a lower bound on the number of other nearby factorizations.

## 2. A character on the space of relations

Fix $\epsilon\in\lbrace1,-1\rbrace$, let $Z=m-\epsilon$, $V=\log Z$, $h=\log(2H)$ and suppose all offsets are distinct integers in $[2,H]$. Thus $V\asymp_{C_0} n L$ by $m^2>n!$ and the elementary factorial estimates. There is a character $\chi_p:\mathcal D\to\lbrace\pm1\rbrace$ for each $p\mid Z$ such that for every nonempty $I\in\mathcal D$, with $k=|I|$,

$$
\left|\sum_{p\mid Z}v_p(Z)\log p\thinspace\chi_p(I)\right|
 \ll k\sqrt{Vh}.
 \tag{4}
$$

The implied constant is absolute. It is important that the **same characters** work for all relations. An independent sign choice for each product would give no rank conclusion.

Put $u_a=a+\epsilon$ and call the coordinate $a$ good at $p$ when $v_p(Z)>v_p(4u_a^2)$. On the subspace of relations supported on the good coordinates, form

$$
y_I=\frac{\sqrt{\prod_{a\in I}H_a}}{\prod_{a\in I}u_a}>0
$$

with the positive square root. This is rational. Its square is a product of $1+2a Z/u_a^2$, hence $y_I$ is a $p$-adic unit. Take $\chi_p(I)$ to be its residue sign modulo $p$ for odd $p$, or modulo 4 for $p=2$. In the latter case the square is 1 modulo 8, and an odd rational unit is either 1 or $-1$ modulo 4. Multiplicativity follows from

$$
y_I y_J=y_{I\triangle J}\prod_{a\in I\cap J}(1+2a Z/u_a^2).
$$

Extend this character arbitrarily to $\mathcal D$ by extending a basis. For a finite set of offsets this works even when the good subspace is zero.

## 3. Padé with a rational evaluation point

For rigor we give the estimates needed to use the integer auxiliary polynomial of [the joint approximation argument](2026-12-11-joint-signs.md) at a rational argument. Fix $I$, and put

$$
b=\prod_{a\in I}u_a,\quad W=4b^2,\quad
 R_a=2a b^2/u_a^2,\quad
 Q(t)=\prod_{a\in I}(1+4R_a t),\quad X=8\max R_a.
$$

The $R_a$ are distinct positive integers. Equality for different offsets $a,a'$ would give $aa'=1$. At $z=Z/W$ we have $Q(z)=y_I^2$. Both $\log X$ and $\log W$ are at most $6kh$.

Here are all parameters of the polynomial construction to make clear the dependence on $k$. Use

$$
s=k,\quad l=\lfloor \sqrt{V/(1000h)}\rfloor,
 \quad d=l+s+1,\quad r=l+1-s,\quad j=2l+3.
$$

If $l<2k$, (4) follows from the trivial bound $V$ since $\sqrt{V/(1000h)}<2k$. Otherwise write

$$
C=2^{k+2}(l+2),\quad E=rd+r(r+1)/2-l(l+1)/2,
 \quad D=1+\lfloor(C^r X^E)^{1/s}\rfloor,
 \quad U=2(d+1)(l+1)2^k D X^d.
$$

The construction works for $s=k$ even at $k=1,2$ since it only needs $s\ge1$, $l\ge2s$ and $k\le2s+2$. To recall the argument, the series $S=\sqrt Q$ at zero with constant 1 has integer coefficients by the Catalan formula. Its weighted sum of absolute coefficients at $1/X$ is at most $2^k$ by the geometric series applied to each factor. Choose $0\le B_i\le D X^i$ integral for $0\le i\le l$ and record degrees $d+1,\dots,d+r$ in $BS$. There are at most $C^r D^r X^{rd+r(r+1)/2}$ outputs and more than $D^{l+1}X^{l(l+1)/2}$ inputs. Subtracting a colliding pair gives a nonzero polynomial $B$ of degree at most $l$. Negate the truncation of $BS$ through degree $d$ to get $A$, so $A+BS$ has order at least $j=d+r+1$. Every coefficient of $A$ has magnitude at most $(l+1)2^k D X^i$ in degree $i$. The polynomial $A^2-QB^2$ is nonzero by squarefreeness, has degree at most $2d$ and has each coefficient bounded by $U^2$. The last bound follows from submultiplicativity of the sum of absolute coefficients weighted at $1/X$, and $\Vert Q\Vert\le2^k$.

For all sufficiently large $V$ we have

$$
W^{2d} U^2<Z . \tag{5}
$$

Indeed $E+ds=(l+1)(l+2)+s(s-1)/2$ gives

$$
\log U\le
 \left(\frac{(l+1)(l+2)}{s}+\frac{s-1}2\right)\log X
 +\frac rs\log C+\log[4(d+1)(l+1)2^k].
$$

The first term is at most $20l^2 h$ for $l\ge2$, $s=k\le l/2$. The remaining terms are $O(l\log(l+2))=o(V)$ uniformly. Also $d\log W\le6l^2h$ since $d\le2l$. Thus $2d\log W+2\log U\le52l^2h+o(V)<V$, including bounded $l$.

The integer polynomial $W^{2d}(A^2-QB^2)(t/W)$ has all coefficients of magnitude $<Z$. If it vanished at $Z$, reducing after removing the initial power of $t$ would make its first nonzero coefficient divisible by $Z$, a contradiction. Thus the integers

$$
J_\pm=b W^d(A(z)\pm B(z)y_I)
$$

are nonzero. Their absolute values are bounded by $b U Z^d$, since $z\ge1$, $|y_I|\le2^{k/2}(Xz)^{k/2}$ and $l+k/2\le d$.

For $p\mid Z$ put $w_p=\max(0,v_p(Z)-v_p(W))$. Whenever $w_p>0$, all coordinates of $I$ are good and $v_p(z)=w_p$. The truncation of $S$ through degree $j$, evaluated at $z$, has square congruent to $Q(z)=y_I^2$ modulo $p^{(j+1)w_p}$. It agrees with $\chi_p(I)y_I$ modulo $p$ for odd primes, and modulo 4 at two since each nonconstant coefficient of $S$ is even. The sum of the two compared units thus has valuation zero at odd primes and one at two. Subtracting their squares shows agreement modulo $p^{j w_p}$. The vanishing order gives $p^{j w_p}\mid J_{\chi_p(I)}$.

Finally each sign class therefore has full weight at most

$$
\log W+\frac{d V+\log(bU)}j.
$$

The loss for omitted prime powers is at most $\log W$ in total, even if $W$ has small prime factors. Twice the displayed bound minus $V$ bounds the absolute bias. Using $2d-j=2s-1$, (5) and $l\asymp\sqrt{V/h}$ yields (4).

## 4. Recovering a short list and the rank

Let $Y=\log n$. Choose $\epsilon$ so the weight

$$
W_0=\sum_{p\le Y}v_p(m-\epsilon)\log p
$$

is largest. The two possible totals sum to at least the contribution of the same primes to $n!$, which equals $n\log Y+O(n)$ by Legendre and the elementary prime estimates in [the factorial signs note](2026-12-11-factorial-signs.md). In particular $W_0\ge(1/2+o(1))nM$. Group all relations of length at most $k_0=\lfloor c\sqrt n\thinspace M/L\rfloor$ by the word $(\chi_p(I)) _ {p\le Y,p\mid Z}$. There are at most $2^{\pi(Y)}=n^{o(1)}$ groups. For any one group $\mathcal A$ of size $D>0$, positivity gives

$$
W_0\le \sum_{p\mid Z}v_p(Z)\log p
 \left(D^{-1}\sum_{I\in\mathcal A}\chi_p(I)\right)^2
 \le V/D+O(2 k_0\sqrt{Vh}).
$$

The last inequality uses (4) on every nonempty difference. With $H\le n^A$ the error is at most $W_0/2$ if $c>0$ is sufficiently small depending only on $A,C_0$. Thus $D\le2V/W_0\ll L/M$. This proves the short list assertion.

For $2\le a\le n-1$, each prime $p>n$ can occur in at most two probes by the monic quadratic $H_a\bmod p$ and distinctness of the offsets modulo $p$. On a graph with one vertex per probe, an odd valuation at two vertices imposes equality of their relation bits. An odd valuation at just one imposes zero. Thus after testing these external primes only, the surviving space is generated by disjoint component indicators. The primes through $n$ may impose additional constraints. For these use $H_a=(a+\epsilon_p)^2+2a(m-\epsilon_p)$ with $m\equiv\epsilon_p\pmod{p^{v_p(n!)}}$ at odd $p$. At 2 take the sign of $m$ modulo 4, for which $v_2(2(m-\epsilon_2))\ge v_2(n!)$. For $n\ge12$ and any $p\le n/3$, put $t=\lfloor\log_p n\rfloor$. Then $v_p(n!)>2t$. For $t=1$ use $n\ge3p$. Otherwise $v_p(n!)\ge1+p+\cdots+p^{t-1}$. This suffices at $p=2,t\ge3$ and at all odd $p,t\ge2$ except $p=3,t=2$, where $n\ge12$ gives $v_3(n!)\ge5$. Since $1\le a+\epsilon_p\le n$ it follows that $v_p(H_a)=2v_p(a+\epsilon_p)$.

For $n/3<p\le n/2$ write $m=\epsilon_p+p^2u$. Odd valuation requires $a+\epsilon_p=jp$ with $j\in\lbrace1,2\rbrace$, then $j^2-2\epsilon_pu\equiv0\pmod p$ by dividing $H_a$ by $p^2$. The squares of 1 and 2 are distinct modulo $p\ge5$, so only one offset can contribute. For $n/2<p\le n$ there is already at most one multiple in the range. Consequently *every* internal prime only marks vertices. In particular for $a\le\sqrt n$ all relations are products of individually square probes. Indeed an external prime shared by two offsets $a,b$ divides $ab-1$ by the product of the two roots, which is impossible on that range. The lower bound on $n$ matters in the argument. At $n=8$, $m=4031$, one has $8!\mid m^2-1$ and both $H_4$ and $H_7$ have 3-adic valuation three.

The graph argument therefore applies to **all** odd-valuation equations on this full range. The kernel has a basis of disjoint component indicators, so those of size at most $k_0$ are bounded in number by the short list, and there are at most $n/k_0$ others. This proves (2), and also the assertion for shorter ranges by restriction. The bound $q_n-2\le n-1$ follows eventually from the elementary prime supply in [the factorial signs note](2026-12-11-factorial-signs.md).

## 5. Counting square probes

Choose $\epsilon$ so $v_2(Z)\ge v_2(n!)-1$. Suppose $K=O(M)$ independent relations are supported in a common set of $O(M)$ coordinates. For the subspace they span, the character average at 2 is either zero or one. Equivalently, on the dual group of that subspace the mass at the point represented by $\chi_2$ is

$$
\sum_{p\mid Z:\thinspace\chi_p=\chi_2\ \mathrm{on\ the\ subspace}}v_p(Z)\log p
 =2^{-K}\sum_{I\ \mathrm{in\ the\ subspace}}\chi_2(I)
     \sum_{p\mid Z}v_p(Z)\log p\thinspace\chi_p(I).
$$

This follows by pairing each nontrivial character with a translate reversing its sign. The left side is at least $(n-O(L))\log 2$ and the right side is at most $V/2^K+O(M\sqrt{Vh})$. Our assumption on $H$ makes the error $o(n)$. Thus $2^K\le V/(n\log 2-o(n))$. For Brown indices $V\sim nL/2$, proving (3) for the dimension in question. In particular if there are at least $\lceil 2\log_2 L\rceil$ square probes, apply the inequality to that many singleton relations for a contradiction, and otherwise apply it to all of them. Finally for $uv=(m^2-1)/4$ with sum $m+a$, the difference satisfies $(v-u)^2=H_a$. Conversely a positive square $H_a$ gives such a pair since the sum and difference have the same parity. The minimum integer sum is $m$ since $m-1<\sqrt{m^2-1}<m$.

For controls, $n=4,5,7$ with roots $5,11,71$ have $H_2=25,49,289$ respectively. This is exactly the four-consecutive-factor test R1.2. At $n=7$ one also has $H_{12}=1849$. The asymptotic error here is uncontrolled at such small values. In particular there is no assertion that one square probe is the maximum.

## 6. Reproduction and other height ranges

For a finite check on the whole interval $[2,n-1]$, run `python3 -I scripts/arithmetic/probe_relations.py`. The two methods are direct integer square tests on every subset and elimination over the two-element field after exact factorization. The program also checks the character identity on the induced good subspaces for both signs. The table counts the representatives $2\le m\le n!$ satisfying $m^2\equiv1\pmod {n!}$. A dependent row means a nonempty square relation.

| $n$ | Roots | Dependent | Largest dimension | Character products | Brown roots |
|---:|---:|---:|---:|---:|---:|
|4|7|3|1|37|1|
|5|15|9|2|239|1|
|6|15|8|2|254|0|
|7|31|17|3|976|1|
|8|31|17|3|877|0|
|9|31|5|2|377|0|
|10|31|3|1|282|0|
|11|63|3|1|578|0|
|12|63|2|1|582|0|

For arbitrary heights, read the [character count](2026-12-11-short-conductors.md), which uses [simultaneous approximation](2026-12-11-binomial.md) for singleton components. An independent [argument at infinity](2026-12-11-runge.md) gives a different obstruction controlling smooth offsets. Its [weighted graph refinement](2026-12-11-kikuchi.md) also permits arbitrary small-prime signatures.
