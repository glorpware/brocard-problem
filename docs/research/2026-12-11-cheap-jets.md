# Arbitrarily long bounded motions on a sparse set of indices

Keep the notation $N=n!/4=ab$ for a coprime split, $1<a<b$, $e_p=v_p(N)$, and $F_x=\prod_{p\mid x}G_p^{e_p}$. Here $G_p=p+\sum_{j=1}^k w_{p,j}t^j$ with integer coefficients. Let $k\ge2$ and require $F_b-F_a=b-a+O(t^{k+1})$, with some prime moving at an order $s\le k/2$. Minimize the maximum absolute coefficient of positive degree, allowing **only 2 and 3** to move. Call the minimum $\nu_k$, with an empty minimum interpreted as infinity. Write $s_b(n)$ for the sum of base $b$ digits when $b$ is a base subscript.

For every sufficiently large $n$, uniformly in the split and $k$, we have the following dichotomy.

* If 2 and 3 lie on the same side and $s_3(n)-s_2(n)=2$, then $\nu_k=6$.
* Otherwise $\nu_k\gg n/\log n$.

The small value therefore persists at arbitrarily high orders on a sparse but quantitatively large exception set. The number of eligible indices in $[X,2X)$ is $X^{\sigma+o(1)}$, with $\sigma$ given by [the digit-sum theorem](2026-12-11-sliced-digits.md), about $0.98151$. Every such index admits a split with 2 and 3 together, by putting just their blocks on one side. This concerns general coprime splits. It does not assert that any such split consists of consecutive factors.

## 1. Dichotomy

Take $B=\max|w_{p,j}|$ and suppose $B\le c n/\log n$ with $c>0$ sufficiently small. Let $s$ be the first moving order. Through order $2s$ both products must be constant. For each side $x$, through these orders every normalized coefficient has denominator dividing $36$, since at most two nonconstant factors occur, both over 2 or 3. Thus any common coefficient $Y$ satisfies $N\mid36Y$ by coprimality. Also $|Y|\le a(nB+(nB)^2)$ by expanding on the smaller side and using $e_2/2+e_3/3\le n$. A nonzero $Y$ is impossible for large $n$ since $b\ge\sqrt N$.

At order $s$ the two primes must therefore move on the same side. Their coefficients $u=w_{2,s},v=w_{3,s}$ satisfy

$$
3e_2u+2e_3v=0.
$$

Now $e_2=n-s_2(n)-2$ and $2e_3=n-s_3(n)$ by summing the Legendre floors. Thus $n|3u+v|\ll B\log n$, so $3u+v=0$ by the choice of $c$. Since $u\ne0$, this forces $e_2=2e_3$, precisely the digit condition. On that side the varying normalized factor is

$$
\left((G_2/2)^2(G_3/3)\right)^{e_3}.
$$

The base itself must be constant through $2s$ by looking at its first nonconstant coefficient over the rationals. At order $2s$ this says

$$
w_{2,2s}+w_{3,2s}/3=3u^2/4,
$$

so $u$ is even and $|v|\ge6$. Conversely when $e_2=2e_3$ and the two primes occur together, take $G_2=2\sum_{j=0}^k t^j$ and $G_3=3(1-t)^2$. The varying normalized product is $(1-t^{k+1})^{2e_3}$. Thus the height six suffices with a motion already at order one. For example at $n=20$ the exponents are $16,8$. At the three known Brown indices they are $(1,1),(1,1),(2,2)$, respectively, and the digit condition fails.
