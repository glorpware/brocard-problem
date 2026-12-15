# A positive proportion of fixed gaps admit both signs

We use the fixed-congruence lemma of [the explicit next-prime proof](2026-12-11-explicit-next-prime.md). The argument is independent of the finite certificate computations.

Fix an integer $m\ge1$ and a reduced class $a\bmod m$. Call $g$ good if it is even and for **each** $e\in\lbrace\pm1\rbrace$ there are infinitely many consecutive primes $p,q=p+g$ with $p\equiv q\equiv a\bmod m$, $p!+1$ nonsquare and

$$
\left(\frac{p!+1}{q}\right)=e.
$$

Write $P=\prod_{\ell\le47,\ \ell\nmid m}\ell$ over primes, $\delta=\varphi(P)/P$. Then

$$
\liminf_{D\to\infty}
 \frac{\operatorname{card}\lbrace g\le mD:g\text{ good}\rbrace}{D}
 \ \ge\ \frac{\delta}{98}.
$$

In particular for $m=1$ the lower relative density among even gaps is at least $\delta/49$. The prime pairs giving the two signs at a fixed gap need not be the same. Removing true Brown indices uses C5.17 only.

**Generic simultaneous control.** Take 50 distinct uniformly sampled elements $t_i$ of $V=\lbrace1\le t\le D:(t,P)=1\rbrace$ and set $h_i=mt_i$. The offsets are admissible, by their common residue at primes dividing $m$, the omission of zero at the remaining primes through 47, and cardinality thereafter. All differences are even. For each unordered pair put $d=|h_i-h_j|-1$, $f_d=d!+1$, $W_d=d!f_d$.

With probability $1-o(1)$ as $D\to\infty$, all $d>D^{0.7}$ and distinct pairs have their $d$ separated by more than $D^{0.7}$. Indeed one can condition on every position except one occurring on just one side of the comparison. Each condition excludes $O_m(D^{0.7})$ choices from $\gg_m D$. For every possible $d>D^{0.7}$ fix a prime $z(d)\in(d-D^{0.6},d]$ by Baker–Harman–Pintz, Theorem 1, using $d\le mD$. We may also suppose with probability $1-o(1)$ that $z(d)$ divides no $f_{d'}$ at a smaller selected $d'$. To see this, condition on every position except one in the second pair absent from the first. For fixed $z=z(d)$ all roots $z\mid f_u$ have $u<z$. Two at $u,u+r$ give $\prod_{j=1}^r(u+j)\equiv1\bmod z$, with at most $r$ possible $u$ by degree. Counting consecutive gaps up to $D^{1/3}$ this way and larger gaps by length gives $O_m(D^{2/3})$ roots. Each permits at most two choices of the last position. There are only constantly many comparisons.

Consequently $z(d)$ divides $W_d$ once and no $W_{d'}$ for smaller selected $d'$. These primes are distinct, exceed 101 and avoid $8m$ for large $D$. Order the candidates by increasing offset. We can prescribe an arbitrary sign for **each pair** independently. Choose $N\equiv a\bmod m$ and fix a compatible $N\bmod8$ making all candidates odd. At all nonreserved primes dividing the selected $W_d$ choose allowed residues avoiding every $-h_i$, respecting the class modulo $m$. Now handle pairs in order of increasing $d$. For upper offset $h_j$ the free factor $((N+h_j)/z(d))$ controls the Jacobi symbol $(W_d/(N+h_j))$ by reciprocity. Either sign has more than 50 choices before excluding forbidden classes. Later choices preserve this sign.

Apply the fixed-congruence lemma in Section 3 of the explicit next-prime proof, adding fresh primes as there to force all intervening noncandidate positions composite. If the combined fixed modulus $Q$ involves higher powers, the identical proof uses $W'=\operatorname{lcm}(Q,W)=cW$ with $c=Q/\operatorname{rad}Q$ for large $X$. Every factor four in that comparison becomes the fixed factor $c$, since $W',W$ have the same prime support. For fixed tuple and $X\to\infty$ the sieve gives $X^{1-o(1)}$ starts with two or more prime hits, so the first two hits are consecutive. Project C5.17 loses at most $O((1+\log X)^3)$ starts with a Brown first hit, since each prime has at most 50 representations as a hit. Wilson gives the required symbol at the first two hits by (1) of the explicit next-prime proof.

If no pair of offsets had a good gap, assign to each pair a sign occurring only finitely often at its gap under the stipulated conditions. The preceding construction contradicts this, since there are finitely many candidate pairs and infinitely many distinct first prime hits. Thus a uniform 50-subset of $V$ contains a pair whose scaled difference is good with probability $1-o(1)$.

**Counting.** Form the graph on $V$ with an edge exactly when $m|t-u|$ is good. For any fixed $r\ge50$, a uniform $r$-subset has no independent 50-subset with probability $1-o(1)$ by the union bound. On this event its induced graph has at least $(r^2/49-r)/2$ edges. Indeed in a random ordering the vertices preceding all their neighbors are independent, with expected size $\sum_v 1/(1+\deg v)\ge r^2/(r+2E)$ by Cauchy–Schwarz, where $E$ is the edge count. Taking expectations, then $D\to\infty$ and finally $r\to\infty$, gives lower edge density at least $1/49$ on $V$. Each single gap occurs on at most $|V|$ edges. Since $|V|=\delta D+O_m(1)$ the displayed claim follows.

**Sources.** The short-prime input is R. C. Baker, G. Harman and J. Pintz (2001), [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), Proc. London Math. Soc. (3) 83, 532–562, Theorem 1 on p. 532, opened in the project's L063 PDF. The other analytic input is D. H. J. Polymath (2014), [Variants of the Selberg sieve, and bounded intervals containing many primes](https://arxiv.org/pdf/1407.4897), Theorems 2.3, 3.5(i), 3.6(i), 3.12(i), 3.13(i), Lemma 3.4 and Section 5.3 with the fixed-progression argument specified above. No abc, GRH or announcement hypothesis is required.
