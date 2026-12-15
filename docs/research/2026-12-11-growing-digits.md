# A uniform cutoff for the prime powers of a factorial

## 1. Statement

Let $n$ tend to infinity through integers. Put $L=\log n$, $e_p=v_p(n!/4)$, $b_p=e_p\log p/n$ and

$$
R=L^{3/4}(\log\log L)^{1/4},\qquad Y=\exp(C R).
$$

All logarithms are natural. We can take a sufficiently large absolute $C$ in what follows. No numerical onset is claimed.

**Uniform Fourier estimate.** Given fixed $A,B>0$, there is $D>0$ such that for every real $\alpha$ with distance $\Vert\alpha\Vert\ge L^{-A}$ from the nearest integer and *every* interval $I\subset (Y,n/L^D]$,

$$
\left|\sum_{p\in I} b_p\thinspace\mathrm e(\alpha e_p)\right|
 \ll_{A,B} L^{-B},\qquad \mathrm e(x)=\exp(2\pi i x).
 \tag{1}
$$

This is a pointwise assertion at each factorial. The number of base $p$ digits used is allowed to grow with $n$. Three consequences are given below, including an error term in the uniform exponent law of A7.5 and a deterministic cutoff in the doubled branch.

**Inputs.** J. W. Sander, [*Prime power divisors of binomial coefficients*](https://doi.org/10.1515/crll.1992.430.1), J. reine angew. Math. 430 (1992), 1–20, pp. 2–3 Lemma 1 and p. 13 Theorem 2. The latter is used **only with the power indices bounded by 5**. Its constants may depend on that bound. The former is a derivative test due to A. A. Karatsuba. For uniformity see also Y.-F. S. Pétermann, [*On an estimate of Walfisz and Saltykov for an error term related to the Euler function*](https://www.numdam.org/item/JTNB_1998__10_1_203_0.pdf#page=8), J. Théor. Nombres Bordeaux 10 (1998), 203–236, p. 209 Lemma C, which states explicitly that the constants in the conclusion are absolute. Here is the precise form used. If a real function $f$ on $[M,M+U]$ has $d+1$ continuous derivatives, $d\ge 3$, and

$$
|f^{(d+1)}|/(d+1)!\le U^{-c_1(d+1)},\qquad
 U^{-c_2 s}\le |f^{(s)}|/s!\le U^{-c_3 s}
$$

for at least $c_0 d$ distinct integers $2\le s\le d$ in the second condition, then for any integer $1\le U'\le U$ the sum of $\mathrm e(f(x))$ on $M\le x<M+U'$ has magnitude $\ll U^{1-\gamma/d^2}$ for some $\gamma>0$. Take integers $M,U\ge2$ and fixed positive $c_i$ with $c_0,c_1<1$ and $c_2+c_4<c_1$. We will always take $(c_0,c_1,c_2,c_3,c_4)=(.02,.80,.72,.24,.04)$. Nothing here assumes constants uniform in the parameter $J$ of Sander's prime sum estimate.

## 2. A derivative estimate for the lower range

Use dyadic segments $P<p\le2P$ with $Y/2\le P\le n^{1/5}$. Write $l=\log P$, $J=\lfloor L/l\rfloor$ and $Z_P=l^3/L^2$. Then $J+\log L=o(l)$ uniformly. Suppose $U$ is an integer with $P^{1/4}\le U\le 4P$, and $f$ on a range within $[U/2,4U]$ satisfies, for a parameter $.9\le \nu=O(L/l)$ and $2\le s\le d+1$ where $d=\lceil10\nu\rceil$,

$$
\log_U(|f^{(s)}(x)|/s!)=\nu-s+o(1)
 \tag{2}
$$

uniformly on the interval needed by the derivative test. Taking $1.45\nu\le s\le3\nu$ gives at least $1.55\nu-1\ge .02d$ integer choices, all at least two. For these $s$, $1-\nu/s$ lies between $.30$ and $.67$. For $s=d+1$ it exceeds $.90$. Thus the hypotheses hold for large $n$. On any subinterval of at most $U$ consecutive integers starting at $M$ with (2) available through $M+U$, the sum is

$$
\ll U\exp(-c Z_P)
 \tag{3}
$$

with an absolute $c>0$ whenever the implied constant in the bound for $\nu$ is absolute. A bounded number of such intervals costs just a constant. Below we may reduce $c$ by an absolute factor from line to line.

Fix $H=\lceil L^K\rceil$ with $K$ a fixed large constant. Let $1\le r\le J$, and take real coefficients $a_j$ with

$$
F(z)=n\sum_{j=1}^r a_j z^{-j},\qquad |a_1|\ge L^{-A},\quad |a_j|\le 2H .
$$

For each subinterval of $(P,2P]$ we claim

$$
\left|\sum_{p}\log p\thinspace\mathrm e(F(p))\right|
 \ll P L^{10}\exp(-c Z_P).
 \tag{4}
$$

The saving constant can be taken independent of fixed $A,K$, with the starting point allowed to depend on them.

For the first type of sums fix an integer $v\le P^{2/3}$ and take $U=\lceil P/v\rceil$. For the phase $F(vx)$ take $U^\nu=n |a_1|/(vU)$. For the second type let $U,V$ be integer dyadic sizes, $UV\asymp P$ with $P^{1/3}/2\le U,V\le 2P^{2/3}$. For $V<v,w\le2V$, $v\ne w$, use phase $F(vx)-F(wx)$ and $U^\nu=(n|a_1|/U)|1/v-1/w|$. The latter quantity is $\gg n L^{-A}/P^2$ since $|v-w|\ge1$. Both give $.9\le\nu\le 6 L/l$ for large $n$ because $P\le n^{1/5}$.

In either case (2) holds throughout $[U/2,4U]$. Indeed for the leading term its normalized derivative has absolute value $U^{\nu-s}(U/x)^{s+1}$. The ratio of any subsequent term to that one is bounded by

$$
2H L^A \binom{j+s-1}{s} j (c'P)^{1-j}
$$

with some absolute $c'>0$ under these fixed dyadic comparisons. In the second case use $|v^{-j}-w^{-j}|\le j\min(v,w)^{1-j}|v^{-1}-w^{-1}|$. The sum is $o(1)$ as the binomial is at most $2^{j+s}$ and $\log H+J+s=o(l)$. The logarithmic error in (2) is $O((s+1)/\log U)=o(1)$. The integer intervals cut out by the product constraints start at $M\ge U/2$ and their extensions by $U$ lie within $[U/2,4U]$.

For completeness let $1$ denote the constant arithmetic function and $\ast$ Dirichlet convolution. Let $\Lambda$ be the von Mangoldt function and $\mu$ the Möbius function. Subscripts truncate at $P^{1/3}$. We use the identity

$$
\Lambda=\Lambda_{\rm small}+\mu_{\rm small}\ast\log
 -\Lambda_{\rm small}\ast\mu_{\rm small}\ast1+\Lambda_{\rm large}\ast(\mu_{\rm large}\ast1).
$$

It follows from $1\ast\Lambda=\log$ and $1\ast\mu$ being the identity for convolution, both immediate by factoring integers. In the interval at hand the first term vanishes. The next two terms have the first type with outer $v\le P^{2/3}$, coefficients at most $1$ and $\log v$, respectively. In the first sum remove $\log x$ by partial summation, costing $O(L)$. Thus (3) and $\sum_{v\le P^{2/3}}\lceil P/v\rceil\ll PL$ bound these contributions.

In each dyadic rectangle of the last term the coefficient of $x$ is bounded by its divisor count $\tau(x)$, the coefficient of $v$ by $O(L)$. Cauchy–Schwarz in $x$ gives the square bound

$$
\ll U L^3\cdot L^2 (VU+V^2 U\exp(-c Z_P)).
$$

Indeed $\sum_{x\le2U}\tau(x)^2\ll U(1+\log U)^3$ by writing a pair of divisors as $ga,gb$ with $\gcd(a,b)=1$ and counting multiples of $gab$. Diagonal terms cost $O(U)$ each and every off-diagonal term uses (3) on the intersection of two intervals. The bounds on $V$ absorb the diagonal after reducing $c$. Summing $O(L^2)$ rectangles and removing higher prime powers at cost $O(\sqrt P L^2)$ proves (4).

## 3. Smoothing each digit

Take a representative $|\alpha|\le1/2$. For $\delta=L^{-K/2}$, replace

$$
\mathrm e(\alpha\lfloor x\rfloor)=\mathrm e(\alpha x) g(x),
 \qquad g(x)=\mathrm e(-\alpha\lbrace x\rbrace)
$$

by $\mathrm e(\alpha x)$ times the degree $H$ Fourier truncation of the circular average of $g$ on $[-\delta,\delta]$. The coefficient sum in absolute value is $O(1+\log H)$ since the nonzero frequencies of $g$ are $O(1/|k|)$ by integration. The convolution adds a factor $O(\min(1,1/(\delta |k|)))$. Hence the uniform truncation error is $O(1/(H\delta))=O(\delta)$ by absolute convergence. The averaging error is $O(\delta)$ except at distance at most $\delta$ from an integer, where we use $O(1)$. A product of at most $J$ factors has total error $O(J\delta)$ off all jumps, and $O(1)$ otherwise since $(1+O(\delta))^J=O(1)$.

For clarity the jump estimate uses all integers and does not lose a constant exponential in $J$. On any interval within $(P,2P]$ where $x=n/m^j\ge1$, the number of integers $m$ with $\Vert x\Vert\le\delta$ is

$$
\ll P\delta L+P^{.9}+P(1+\log H)\exp(-c Z_P).
 \tag{5}
$$

Here $1\le j\le J$, and we may use the same estimate up to $P\le n$, taking $P$ integral. If $n/P^j<P^{.9}$, each integer $u\ge1$ near $x$ gives an interval of length $O(\delta P/(ju))$ by the derivative of the inverse on the given range. Summing length plus one proves (5). Otherwise majorize the jump indicator by the circular average on $[-\delta,\delta]$ of $\mathbf1_{\lbrace\Vert x\Vert\le2\delta\rbrace}$, whose mean is $4\delta$, with the same truncation error and coefficient bound. For each nonzero frequency $k$ use (2)–(3) with $U=P$ and $U^\nu=|k|n/P^j$. The only extra factors in a normalized derivative are $\binom{j+s-1}{s}(P/x')^{j+s}$ at the differentiation variable $x'\in[P,4P]$. Their logarithms are $O(J+s)=o(l)$ and $.9\le\nu\le 2 L/l$. This integer-sum argument also works when $P>n^{1/5}$.

Break $I$ into ordinary dyadic intervals with $P$ a power of two, cutting again where $r=\lfloor L/\log p\rfloor$ changes. There are $O(L)$ pieces. For each prime the product above has $x=n/p^j$, $1\le j\le r$. Bound the total weighted error from smoothing by (5), using $J\le L$ and $\log p/p\le 2L/P$ on each piece. This gives $O(L^{-B})$ for $K>2B+20$. Replacing $b_p$ by $\log p/p$ costs $O(L^{-D}+(\log Y)/Y)$ by Legendre and $\vartheta(x)\ll x$. We will take $D>B+1$.

Every term after expansion has $a_j=k_j+\alpha$ and hence $|a_1|\ge L^{-A}$, including the zero Fourier index in the periodic factor. If $P\le n^{1/5}$ use (4) and partial summation, with the coefficient sum costing at most

$$
[C_1(1+\log H)]^J\le\exp(2(L/l)\log\log L)
$$

eventually, for fixed $K$. With $l\ge CR-\log 2$ and $C$ a sufficiently large absolute constant, this is absorbed into $\exp(c Z_P/2)$ since $l^4\gg C^4 L^3\log\log L$. The remaining saving beats every fixed power of $L$.

When $P>n^{1/5}$, take $x=n L^{-A}$ in Sander's Theorem 2, conjugate to make the leading coefficient positive, and use coefficients $\pm L^A a_j$. The first is at least 1, all are $O(L^{A+K})$, and $r\le5$. For endpoints $P'\le n/L^D$ in the piece, including the lower endpoint, $P'\le x$ if $D>A$. Thus the unweighted prime sum through $P'$ is

$$
\ll (P' n^{-c'} + P' L^{(A-D)/2}+(P')^{5/6} L^{2(A+K)}) L^{20}
$$

for some $c'>0$. This uses the printed exponent involving $(\log P'/\log(x\max |L^A a_j|))^2$, bounded below by a positive constant here. Partial summation costs $O(L/P)$ and the coefficient sum costs $O_K((1+\log L)^5)$. Taking $D>A+2B+100$ suffices. This proves (1).

## 4. Consequences

**All moduli.** Uniformly in integers $h\ge1$, residues $u$ and $0\le a\le b\le1$,

$$
\frac{\sum_{n^a<p\le n^b,\ e_p\equiv u\bmod h} e_p\log p}{\log(n!/4)}
 =\frac{b-a}{h}+O\left((\log\log L/L)^{1/4}\right).
 \tag{6}
$$

In the restricted middle range of (1), even the *unnormalized* $b_p$ sum differs from $1/h$ times the whole mass there by $O_B(L^{-B})$ with $D$ chosen for $B$. To see this take $m=\lceil L^{B+2}\rceil$, $A=B+3$ and first use all characters for $h\le m$ in (1). When $h>m$ put $v=\lfloor h/m\rfloor$. For any integer $w$,

$$
\mathbf1_{w\equiv0\bmod h}\le
 m^{-2}\left|\sum_{j=0}^{m-1}\mathrm e(jvw/h)\right|^2 .
$$

Every nonzero difference frequency has distance at least $1/(2m)$ from an integer since $1/(2m)\le v/h\le 1/m$. Apply (1) with $w=e_p-u$ after expansion. The main contribution is at most $L/m$ and the expected mass is also at most $L/m$. Finally the small and upper omitted ranges have total $b_p$ mass $O(\log Y+ D\log L)$ and the total mass in the full band is $(b-a)L+O(1)$ by the elementary Mertens estimate. For the latter expand $\log(n!)$ over prime powers and replace floors by their arguments. The total cost is $O(n)$ by the prime number theorem, and $\sum_p\sum_{j\ge2}\log p/p^j$ converges. Dividing by $L+O(1)$ gives (6). The same error works for $n!$ in place of $n!/4$, since reassigning the dyadic block costs $O(1/L)$ in the proportion. In particular no side of a sufficiently large adjacent split of $n!/4$ is an exact $h$-th power for any integer $h\ge3$, even if $h$ varies. Its required proportion tends to $1/2$ and the available proportion is at most $1/3+o(1)$. This application addresses the qualitative prediction A8.49. The law at all moduli was a qualitative draft in A7.5 and A7.7. The error given here need not be optimal.

**Doubled recovery.** Write $n!/4=AE$, taking odd-exponent blocks in $A$ and even-exponent blocks in $E$, and $G(y)$ their product through $y$. For all sufficiently large $n$,

$$
E<A G(Y^3)^2+G(Y^3).
 \tag{7}
$$

Indeed (1) for $\alpha=1/2$ and the omitted upper mass give $\sum_{p>Y} b_p (-1)^{e_p}=O(\log L)$. Thus $n^{-1}\log(E/A)\le \log Y+O(\log L)$. The odd mass between $Y$ and $Y^3$ is $\log Y+O(1)$ by (1) in this band, so $2\log G(Y^3)/n\ge2\log Y+O(1)$. This proves (7). For a doubled solution this suffices for the one-residue recovery of B8.28. It need not reject that solution.

**Ray cutoff.** With the ramified relation in [the ray-class argument](2026-12-11-ray-profiles.md) (Claim F), the primes needed in auxiliary ray moduli can be restricted to $p\le Y$ for all sufficiently large $n$. The product of odd-prime odd-exponent blocks over all $p$, times all even-exponent blocks at odd $p\le Y$, exceeds $\sqrt{n!/4}$. Indeed twice its normalized logarithm minus $n^{-1}\log(n!/4)$ equals

$$
\sum_{p\le Y} b_p-\sum_{p>Y} b_p(-1)^{e_p}-2b_2=\log Y+O(\log L).
$$

There is an odd ramified prime through $Y$ by (1) applied between $\sqrt{Y}$ and $Y$, **using the theorem with $C/2$ for the lower cutoff**. Choose $C$ twice as large if needed before fixing the notation. Thus both the calibrating prime and the required prefix in that claim are covered. The separate cost of finding the ramified relation is unchanged.

In the terminology of [A7.8–11](../../branches/A-growing-digits.md), the analytic estimate (1) is A7.8, the uniform law (6) is A7.9 and the two arithmetic consequences are A7.10 and A7.11. The ray application uses the same estimate, and is recorded with [the reconstruction procedure](2026-12-11-ray-profiles.md). Prime counts here and in the two applications use the [prime number theorem](https://dlmf.nist.gov/27.2#E3).
