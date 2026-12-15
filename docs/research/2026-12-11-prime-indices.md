# Consecutive prime indices that test one another

We use (3) and (4) of [the first-prime matrices proof](2026-12-11-first-prime-matrices.md) for prime clusters in a given progression. All logarithms are natural.

## Statement

Fix a reduced residue $a$ modulo $m\ge1$ and a sign $e\in\lbrace1,-1\rbrace$. There is an absolute $c>0$ such that, for sufficiently large $X$ and any integer $D_0(m)\le D\le(\log X)^{1/4}$, there are at least

$$
X\exp\lbrace-O_m(D^{1.01}\log D+D^{0.01}\log\log X)\rbrace
 \tag{1}
$$

disjoint integer intervals $[N,N+D]\subseteq[X,2X)$ with at least $c\log D$ primes. All primes in any such interval are $a\bmod m$ and **every two** of them $p<q$ satisfy

$$
\left(\frac{p!+1}{q}\right)=e.                                  \tag{2}
$$

With $e=-1$, each prime except the last is a certified nonsolution, with every later prime in its cluster an ordinary witness. This includes the very next prime. For $D=\lfloor(\log X)^{1/4}\rfloor$, these clusters have $\gg\log\log X$ consecutive primes. For a fixed number of primes one may instead fix the diameter bound $D$, independent of $X$. This supplies arbitrarily long bounded-diameter clusters of prime indices within every reduced progression, with a direct nonsquare certificate at each index except the last.

With $e=1$, each prime index in the cluster passes **every prime power** based at a prime through the last prime of that cluster. Indeed the signs in (2) give nonzero simple roots at those odd primes above the index. At primes through the index use the elementary lifting argument in the first-prime matrices proof. One may discard clusters containing Brown indices and retain (1), by the formalized project bound C5.17, since there are $O((1+\log X)^3)$ such indices and the clusters are disjoint. Thus testing an arbitrary fixed number of consecutive primes is insufficient even when restricted to nonsolutions at prime indices. This last assertion uses C5.17. Neither sign construction uses a count of Brown indices.

The theorem makes no claim that an arbitrary prime index lies in a cluster of either type. Its point is the simultaneous control of the actual tests on this class of indices, including clusters where every test passes. The large diameters implicit in the construction are not intended for finite searches.

## 1. Choosing a set where the exceptional factor disappears

Use $B$ of equation (3) in the first-prime matrices proof. Thus $B=1$ or $B$ is a prime at least a constant times $\log\log X$. For all sufficiently large $X$ we may assume that in the latter case $B>\max(m,2^{100})$. We want the square class of

$$
W_d=d!f_d,\qquad f_d=d!-(-1)^d,\qquad d=|h-h'|-1,
$$

at each pair of distinct chosen offsets to have even valuation at $B$ if $B$ is prime. This permits control by congruences away from $B$, as required by the analytic lemma.

Write $\epsilon=1/1000$. We first choose a scale $R\le D$ and a set $V\subseteq[0,R)\cap\mathbb Z$.

* If $B=1$ take $R=D$. If $B$ is prime and $B\ge D^\epsilon$, take $R=\min(D,\lfloor B/2\rfloor)$. In both cases use all integers in $[0,R)$. When $B$ is prime, $d<B$ and we will avoid $B\mid f_d$ in the selection step.
* Otherwise let $J=\lfloor\log D/(2\log B)\rfloor$ and $R=B^{2J}$. Take $V$ to consist of the integers with $2J$ base $B$ digits allowing initial zeros, for which the digits in positions $2i,2i+1$ are equal and even, $0\le i<J$, starting at the units place. We have $R>D^{1-2\epsilon}$ and

$$
|V|=((B+1)/2)^J\ge R^{0.49}.
$$

In the second case, for $u,v\in V$ with $u>v$, $d=u-v-1$ has $v_B(d!)$ even. To check this, write $b_j$ for the borrow entering position $j$ in subtracting $v$ and the extra one from $u$, so $b_0=1$, $b_{2J}=0$. Then $d_j=u_j-v_j-b_j+B b_{j+1}$. On an equal pair of positions the difference $u_j-v_j$ is fixed. The outgoing borrow is either identically zero, identically one, or the incoming borrow, according as that difference is positive, negative, or zero. Hence $b_{2i+1}=b_{2i+2}$. Each odd-position digit $d_{2i+1}$ is even. By Legendre's formula,

$$
v_B(d!)=\sum_{j\ge1}d_j(1+B+\cdots+B^{j-1})
 \equiv\sum_{j\ \mathrm{odd}}d_j\equiv0\pmod2.
$$

Our selected differences will satisfy $d>R^{0.7}>B$ in this case, making $B\nmid f_d$ automatic.

## 2. A uniform estimate for the exceptional differences

For any prime $q$ and integer $b$, a uniform $u\in V$ has

$$
\Pr(1\le d=|u-b|-1<q,\ q\mid f_d)\ll R^{-0.07}.                \tag{3}
$$

Indeed, two solutions at $d,d+g$ with $1\le d<d+g<q$ imply

$$
\prod_{j=1}^g(d+j)\equiv(-1)^g\pmod q.
$$

There are at most $g$ possible $d$ for each fixed $g$ by the degree bound. Cover $V$ by disjoint intervals of $M$ consecutive integers. Within each interval and on each side of $b$, order the solutions by $d$. Count the first solution and then count consecutive gaps $1\le g<M$. Across all intervals and both sides each starting $d$ occurs at most twice. If $U$ is the number of intervals, we get at most $2U+2\sum_{1\le g<M}g$ solutions.

For the full set take $M=\lceil R^{1/3}\rceil$, $U\ll R^{2/3}$. For the digit set take $M=B^{2\lfloor J/5\rfloor}$ and the intervals of that length determined by the high digits. We have $R^{0.19}\le M\le R^{0.2}$ since $B<D^\epsilon$ and $R>D^{1-2\epsilon}$. Thus $U\le(R/M)^{1/2}\le R^{0.405}$ and the solution count is $O(R^{0.405})$. Dividing by $|V|$ proves (3) in both cases.

Likewise for any real interval $I$ of length at most $4R^{0.7}$ we have

$$
\Pr(u\in I)\ll R^{-0.1}.                                      \tag{4}
$$

For the digit set, $I$ intersects at most six consecutive aligned intervals of length $B^{2\lceil0.7J\rceil}$, each containing at most $B^{\lceil0.7J\rceil}\le R^{0.35}B\le R^{0.36}$ elements of $V$. For the full set (4) follows by length alone.

## 3. Arranging separate control of every pair

For each integer $R^{0.7}<d<R$ fix a prime $q(d)$ satisfying

$$
d-R^{0.6}<q(d)\le d,\qquad q(d)\ne B.                           \tag{5}
$$

Apply Baker–Harman–Pintz [BHP, Theorem 1] separately to the two halves of the interval. Their lengths exceed $R^{0.525}$ for sufficiently large $R$.

Take $s=\lfloor R^{1/200}\rfloor$ independent uniform samples from $V$. With probability tending to one, all samples are distinct, all $d=|u-v|-1$ on unordered pairs of distinct sample positions are larger than $R^{0.7}$, and different pairs yield $d$ separated by more than $R^{0.7}$. For the first two conditions fix one sample and use (4) for the other. When comparing distinct pairs fix every sample except a position in the second pair absent from the first. The bad values lie in at most two intervals of the length in (4). The union bound costs $O(s^4R^{-0.1})=o(1)$.

For any ordered pair of distinct unordered pairs, with respective differences $d,d'$, also exclude

$$
R^{0.7}<d<R,\qquad 1\le d'<q(d),\qquad q(d)\mid f_{d'}.
$$

Conditioning on every position except one exclusive to the second pair fixes $q(d)$ whenever applicable. Equation (3) bounds the total exceptional probability by $O(s^4R^{-0.07})=o(1)$. In the full-set case with $B$ prime, (3) also bounds the probability that any relevant $f_d$ is divisible by $B$ by $O(s^2R^{-0.07})=o(1)$. Choose a sample with none of the exceptions.

Pass to the most numerous residue class of the samples modulo $m$. Put $k=\lfloor R^{1/500}\rfloor$. For each prime $p\le k$ discard a least numerous residue class modulo $p$ from the remaining set. At least $s/(mk)$ elements remain by $\prod_{p\le k}(1-1/p)\ge1/k$. This is $\gg_m R^{0.003}$, so deleting zero if present still leaves more than $k$ for large $R$. Select $h_1<\cdots<h_k$ from the remainder. These offsets are admissible, lie in one common class $h_0\bmod m$ and retain all the pair conditions.

For each selected $d$, the prime $q(d)$ divides $W_d$ to exponent one because $d/2<q(d)\le d$. It divides **none** of the $W_{d'}$ at smaller selected differences $d'$. Indeed $d'<q(d)$ by the spacing and (5), and divisibility of $f_{d'}$ was excluded. The primes $q(d)$ are therefore distinct. They are all larger than $2k+1$ and coprime to $8m$.

## 4. Congruences and actual primes

Put $W_d^\ast=W_d$ if $B=1$ and otherwise remove the entire $B$-part. That part is a square by Sections 1–3. Let $M_0$ be $8m$ times the product of all distinct primes outside $8m$ occurring in the chosen $W_d^\ast$. We have $(M_0,B)=1$.

Choose $N\equiv a-h_0\bmod m$ so that every $N+h_i$ is $a\bmod m$. At two choose a compatible class modulo the 2-part of $8m$ with every $N+h_i$ odd. This is possible since all offsets have the same parity by admissibility. If $m$ is even the chosen class already has the required parity. For every other prime of $M_0$ apart from the reserved $q(d)$ choose any allowed residue of $N$, excluding $-h_i$ for each $i$. Admissibility permits this.

For a pair $i<j$ of difference $d=h_j-h_i-1$ and $N+h_j$ prime, Wilson's theorem gives

$$
(d!)^2 A_{N+h_i}\equiv W_d\pmod{N+h_j}.
$$

By quadratic reciprocity the sign $(W_d^\ast/(N+h_j))$ can be assigned arbitrarily by setting the residue of $N$ at $q(d)$. There are $(q(d)-1)/2>k$ residue choices per sign before excluding $-h_1,\ldots,-h_k$. Proceed in increasing order of $d$. Later choices do not affect earlier signs by Section 3, and those later primes do not occur in the sign being set. Give all pairs the prescribed sign $e$. In fact arbitrary signs can be specified by candidate pair before knowing which candidates will be prime.

As in Section 3 of the first-prime matrices proof, for each $u\in[0,D]\cap\mathbb Z$ outside the selected offsets, choose a distinct prime $r_u\in(D^3,D^4)$ avoiding $M_0B$, and impose $N\equiv-u\bmod r_u$. With $M=M_0\prod r_u$ the combined progression is $N\equiv b\bmod M$ with $(b+h_i,M)=1$ and $(M,B)=1$. The supply and bounds follow from the prime number theorem and

$$
\log M_0\ll_m k^2 D\log D,\qquad \log M\ll_m D^{1.01}\log D.
$$

All $W_d<X$ for sufficiently large $X$ because $D\le(\log X)^{1/4}$, so deleting square factors creates no zero-symbol error.

Apply equation (4) of the first-prime matrices proof. Since $D^\epsilon/3\le R\le D$, the number of prime hits is at least $(\log k)/(2C)\gg\log D$ with an absolute constant. These are all the primes in $[N,N+D]$ because the other locations have proper divisors $r_u$. Formula (2) holds at each pair of hits by construction. The bound on $M$ and $k\le D^{1/500}$ give (1). Disjointness follows from $M>D$.

## Dependencies and checks

The small prime clusters below illustrate the two signs. In each row the residues are ordered by increasing first prime, then increasing second prime. These are checkable examples, outside the unspecified asymptotic range. For each pair $p<q$ the displayed residue $z$ satisfies $z(q-p-1)!\equiv(q-p-1)!+1\bmod q$ by Wilson since $q-p-1$ is odd, and $z^{(q-1)/2}\equiv e\bmod q$.

| Consecutive primes | Six residues of $p!+1\bmod q$ | Sign |
| --- | --- | --- |
| $167,173,179,181$ | $63,18,7,92,85,2$ | $-1$ |
| $139,149,151,157$ | $95,4,52,2,109,141$ | $+1$ |

At the known solutions $n=4,5,7$ every prime test has sign zero or one. In particular $n=5$, $q=11$ gives $W_5=120\cdot121$ and sign zero. Removing $11^2$ before the test would give the wrong sign. The large-prime condition $W_d<X$ prevents this in the proof.

* The analytic input is proved in Section 1 of [the first-prime matrices proof](2026-12-11-first-prime-matrices.md) from James Maynard (2016), [Dense clusters of primes in subsets](https://doi.org/10.1112/S0010437X16007296), Compositio Math. 152, 1517–1554, Hypothesis 1 and Theorem 3.1, and Kevin Ford, Ben Green, Sergei Konyagin, James Maynard and Terence Tao (2018), [Long gaps between primes](https://arxiv.org/pdf/1412.5029#page=32), J. Amer. Math. Soc. 31, 65–105, Definition 2, Corollary 6 and Lemma 7.2. Both statements were opened.
* [BHP] R. C. Baker, G. Harman and J. Pintz (2001), [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), Proc. London Math. Soc. (3) 83, 532–562, Theorem 1 on p. 532. Statement opened in the project's L063 PDF. The prime number theorem is used in [NIST DLMF §27.2(i), Eq. 27.2.3](https://dlmf.nist.gov/27.2.E3).
* Project C5.17 is used only to remove actual Brown indices from clusters with $e=1$. The Wilson reduction is project B3 and is proved above. No abc, GRH or announcement hypothesis is required. No numerical onset is provided.
