# Large private primes for rational shifts of a factorial root

Write $L=\log n$, $M=\log L$, and take integers $m\ge2$ with $n!\mid m^2-1$. Neither the main result nor its proof assumes an upper bound on $m$. Let

$$
H_\sigma(u,v)=u^2+2\sigma m u v+v^2,\qquad
 1\le v<u\le N,\qquad \gcd(u,v)=1,\qquad \sigma\in\lbrace1,-1\rbrace.
$$

These are the signed differences $(mv+\sigma u)^2-(m^2-1)v^2$. A prime is private if it divides just one value in the displayed family.

**Theorem.** Suppose $N\ge\sqrt n$ and $\log\log N=o(L)$. All but

$$
O\left(\frac{N^2\log\log N}{L}\right)
 \tag{1}
$$

values have a private prime **above $2N^2$ of odd valuation**. For fixed $K\ge1/2$ and $\sqrt n\le N\le n^K$ the exceptional count is at most

$$
O_K\left(\frac{N^2(1+\log(N^2/n))}{L^2}\right). \tag{2}
$$

In particular at $N=n$ the signed squareclass rank is $(6/\pi^2)n^2-O(n^2/\log n)$, and even for $N=\lfloor\exp((\log n)^2)\rfloor$ the proportion with the indicated witnesses tends to one. The witness prime also makes $m^2-1$ a square modulo it, by the difference identity.

**Exact disk version.** Restrict to $u^2+v^2\le n$. For sufficiently large $n$, at every height, each negative probe and each positive nonsquare has a private prime above $n$ of odd valuation. Thus all relations are products of positive singleton squares. At $\log m\le C_0 nL$ the number $s$ of positive singleton squares, hence the dimension of relations (whose number is $2^s$), is at most $\log_2 L+O_{C_0}(1)$, sharpened at a Brown root to

$$
\log_2 L-\log_2(2\log 2)+o(1). \tag{3}
$$

The disk has $(3/(2\pi)+o(1))n$ signed probes. The rank statements concern rational shifts jointly. They do not give the same estimate for the much smaller subfamily of ordinary integer shifts in R1.45.

## 1. Separation and the local character

At sufficiently large $n$, the sign of each value is $\sigma$ because $m^2>n!$ and $\log N=n^{o(1)}$. Write $H_\sigma=\sigma d z^2$ with $d$ positive squarefree and $z$ a positive integer. Put $y=\sqrt n$ in the general case. For $p\le y$ one has

$$
H_\sigma\equiv (u+\sigma\epsilon_p v)^2\pmod{p^{v_p(n!)}}
$$

for a sign $\epsilon_p$ with $v_p(2(m-\epsilon_p))\ge v_p(n!)$. This follows by factoring $m^2-1$. The factorial valuation exceeds $2v_p(u+\sigma\epsilon_p v)+3$ since $|u+\sigma\epsilon_p v|\le2N$ is nonzero and $v_p(n!)\ge\lfloor n/p\rfloor$. Thus $d$ has no prime divisor through $y$, $\sigma d\equiv1\bmod8$, and $(\sigma d/p)=1$ for every odd prime through $y$. By quadratic reciprocity,

$$
(w/d)=1\qquad\text{for every prime }w\le y .
 \tag{4}
$$

For $\sigma=-1$, $d\equiv7\bmod8$, so the sign in reciprocity cancels $(-1/w)$ and necessarily $d>1$.

For $N\le n^K$ take instead $y=n/(4K+8)$. For $p>\sqrt n$ the bound $v_p(u+\sigma\epsilon_p v)\le2K+1$ suffices. For the disk one can even take $y=n$, since $|u+\sigma\epsilon_p v|\le\sqrt{2n}$ and for $p$ in $(\sqrt n,\sqrt{2n}]$ the factorial valuation is still at least $\lfloor\sqrt{n/2}\rfloor$. For $\sqrt{2n}<p\le n$ the coordinate $u+\sigma\epsilon_p v$ is nonzero modulo $p$, so even a single power of this odd prime suffices.

If a prime $p$ divides a value, neither coordinate vanishes modulo $p$ by primitivity. Then $r=\sigma v/u$ modulo $p$ is a root of $r^2+2mr+1$. Two probes sharing $p$ have equal or reciprocal ratios. Therefore $p$ divides one of

$$
\sigma v u'-\sigma'v'u,\qquad u u'-\sigma\sigma'vv'.
$$

Both integers are nonzero for distinct probes by primitivity and $0<v<u$. Their magnitudes are at most $2N^2$, and on the disk they are at most $n$ by Cauchy–Schwarz. This proves privacy above the respective cutoffs and establishes the disk's relation description.

For the whole box, fix $p$ and a root and a sign. Distinct hits at that sign give distinct rational numbers $v/u$ in $(0,1)$ at pairwise distance at least $p/N^2$ by the determinant. Thus $p$ divides at most $4(1+N^2/p)$ probes. Let $\mathcal B$ be the probes with **no** odd-valuation prime above $2N^2$. Then

$$
\sum_{\mathcal B}\log d
 \le 4\sum_{y<p\le2N^2}(1+N^2/p)\log p
 \ll N^2(1+\log(2N^2/y)).
 \tag{5}
$$

For the last inequality use $\sum_{p\le x}\log p=O(x)$ from the prime number theorem and group the reciprocal sum into dyadic intervals.

## 2. A fixed squareclass occupies few positions

For each sign and each $d$, form a bipartite graph on two copies of $\lbrace1,\ldots,N\rbrace$ with one edge $(u,v)$ per occurrence. Here and below a nonintegral $N$ in an index set means its integer part. The graph has at most $4N$ edges, even when $d=1$.

Indeed a simple cycle has even length $k$, and the product of its $\sigma H_\sigma$ is a square. So is the leading coefficient $b^2=\prod 2uv$ of

$$
P(X)=\prod_{\rm cycle}\left(2uv X+\sigma(u^2+v^2)\right)
$$

because each vertex occurs twice. We show no such cycle has $k\le 2\lceil\log_2(2N)\rceil+2$. Put $h=k/2$, $\lambda_{uv}=(u^2+v^2)/(2uv)$ and $W=4\operatorname{lcm} _ {\rm cycle}(2uv)$. All $0<\lambda_{uv}\le N$ are distinct by strict increase of $(r+1/r)/2$ for $r>1$ and primitivity. As in R1.47, define

$$
\prod_{\rm cycle}(1+\sigma\lambda_{uv}t)^{1/2}=\sum_{j\ge0}f_jt^j,\qquad
 S(X)=b\sum_{j=0}^h f_j X^{h-j}.
$$

Then $W^j f_j$ is integral by the integral series for $\sqrt{1+4t}$, whose integrality follows by solving recursively for $(\sqrt{1+4t}-1)/2$. Also $\sum_j|f_j|/(2N)^j\le2^k$ by the binomial series and the geometric sum. Since $\log W,\log b=O(k\log(2N))$, we get

$$
|W^h(\sqrt{P(m)}-S(m))|
 \le W^h b\thinspace2^k(2N)^{h+1}/m <1 .
$$

Indeed the logarithm of the numerator is $O(k^2\log(2N))=O((\log N)^3)=o(\log m)$. The left side is the absolute value of an integer, so $P(m)=S(m)^2$. However $W^k(P-S^2)$ is a nonzero integer polynomial because $P$ has simple roots. Its sum of absolute coefficients is at most

$$
W^k\left((4N^2)^k+b^2 2^{2k}(2N)^k\right)<m
$$

by the same estimate. After dividing out any power of $X$, vanishing at $m$ would make its nonzero constant coefficient divisible by $m$. This contradiction excludes short cycles.

If there were more than $4N$ edges, deleting successively vertices of degree at most two would leave a nonempty subgraph of minimum degree at least three. In the absence of the prohibited cycles, breadth-first expansion from a vertex to radius $r=\lceil\log_2(2N)\rceil$ gives at least $1+3(2^r-1)>2N$ distinct vertices. Two paths reaching the same vertex would already make a cycle of length at most $2r$. This proves the claimed bound.

## 3. Counting conductors and positions

For fixed $K$ apply R1.52 with $n'=\lfloor 3y\rfloor$, $c=1/4$ and a fixed exponent larger than $\max(1,2K)$. By (4), among $\mathcal B$ only $n^{1/4+o(1)}$ different $d$ satisfy $\log d\le(\log n')^2/(8\log 2)$, including 1. By §2 these account for at most $8N n^{1/4+o(1)}=o(N^2/L^2)$ positions. All the remaining positions cost $\gg L^2$ each in (5), which proves (2).

For general $N$, the following elementary substitute avoids any uniformity assumption on the exponent in R1.52. Take $y=\sqrt n$, $R=\log N$, $H=\log R$, $b_0=L/(64H)$, $D=N^{b_0}$, $s=\lceil 3\log D/\log y\rceil$ and $X=y^s\ge D^3$. Thus $b_0\to\infty$, $s\sim3R/(32H)$. The set $U$ of products of $s$ primes through $y$, repetitions allowed, lies in $[1,X]$ and has size at least $\pi(y)^s/s!$. The prime number theorem gives

$$
\log(X/|U|)\le s\log(2s\log y)\le(3/16+o(1))R ,
$$

since $H\ge\log L-O(1)$. In particular $|U|\ge X N^{-1/4}$ eventually.

Let $J$ count the distinct $d\le D$ among $\mathcal B$. All corresponding Jacobi characters equal 1 on $U$. The product of two distinct characters is nonprincipal modulo the least common multiple of the conductors, by choosing a nonsquare at one prime of their symmetric difference and 1 at the others. Its complete period sums to zero by multiplying the argument by a unit with value $-1$. Its sum through $X$ is thus at most $D^2$ in absolute value. Squaring the sum of the $J$ characters and summing over integers through $X$ gives

$$
|U|J^2\le XJ+D^2 J^2 .
$$

It follows that $J\le 2N^{1/4}$ eventually. By §2 their total contribution is at most $16N^{5/4}$ positions, and all others cost at least $b_0 R$ each in (5). This proves (1).

## 4. Counting disk squares at a bounded height

For completeness the Padé argument of R1.43–46 applies to positive rational probes on the disk. Take $\epsilon=\pm1$ with $v_2(Z)\ge v_2(n!)-1$ for $Z=m-\epsilon$, and put $V=\log Z$. For a relation among positive probes replace the coordinate $a+\epsilon$ in [R1.43, §§2–3](2026-12-11-probe-rank.md) by $u+\epsilon v$, and $a$ in its perturbation by $uv$, since

$$
H_+(u,v)=(u+\epsilon v)^2+2uv Z .
$$

The parameters become $b=\prod(u+\epsilon v)$, $W=4b^2$, $R_{uv}=2uv b^2/(u+\epsilon v)^2$. They are positive integers and the $R_{uv}$ are distinct, since $r/(r+\epsilon)^2$ is strictly decreasing for $r>1$ and the ratios $r=u/v$ are reduced. With $h=\log(2n)$ we have $\log W,\log(8\max R_{uv})\le6kh$ for support size $k$. The sign characters are obtained by normalizing the product root by $b$ and using good coordinates $v_p(Z)>v_p(4(u+\epsilon v)^2)$, extending by a basis. These are precisely the inputs to the argument there, yielding bias $O(k\sqrt{Vh})$.

For $s=O(M)$ singleton squares, average this bias over their span after multiplying by the character at two, exactly as in R1.46. Only primes having that same character on the span survive the average, giving

$$
(n-O(L))\log2\le V/2^s+O(M\sqrt{Vh})=V/2^s+o(n).
$$

Applying this first to any $\lceil 2\log_2 L\rceil$ singletons rules out that many, then applying it to the full set gives (3) since $V\sim nL/2$ at Brown height. At general bounded height the right-hand bound on $s$ is $\log_2 L+O_{C_0}(1)$.

Finally the area of the $0<v<u$ sector of the radius $\sqrt n$ disk is $\pi n/8$. The corresponding square box has area $N^2/2$. Lattice counting has error $O(R+1)$ for either region rescaled to radius or side $R$, by summing vertical columns with piecewise monotone boundaries. Inclusion-exclusion over common divisors multiplies either area by $\sum_{j=1}^\infty\mu(j)/j^2=1/\zeta(2)=6/\pi^2$, with error $O(R\log(2R))$ after summing through $j\le R$ and bounding the tail. The reciprocal identity follows by absolutely convergent multiplication and $\sum_{j\mid k}\mu(j)={\bf1} _ {k=1}$. Doubling for the signs gives the counts stated above.

Outside inputs beyond R1.43, R1.46, R1.47 and R1.52 are [NIST DLMF §27.2(i), eq. 27.2.3](https://dlmf.nist.gov/27.2#E3), [§27.9, eqs. 27.9.1–3 and the Jacobi extension](https://dlmf.nist.gov/27.9#E1), [§25.2(i), eq. 25.2.1](https://dlmf.nist.gov/25.2#E1) and [§25.6(i), eq. 25.6.1](https://dlmf.nist.gov/25.6#E1). The theorem produces necessary consequences at every sufficiently large Brown root, but no lower bound for the number of relations at such a root.
