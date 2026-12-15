# Arbitrary square-test patterns at consecutive exterior primes

All logarithms are natural. The construction is unconditional. The prime clusters depend on the requested tests.

## Statement

Write $A_n=n!+1$ and let $P_j(n)$ be the $j$-th prime strictly greater than $n$. There is an absolute $c>0$ with the following property.

Fix integers $H,m\ge1$ and any residue $a\bmod m$. Take sufficiently large $X$ and any integer

$$
D_0(H,m)\le D\le (\log X)^{1/4},\qquad K=\lfloor cH^{-2}\log D\rfloor.
$$

There are at least

$$
X\exp\lbrace-O_{H,m}(D^{1.01}\log D+D^{0.01}\log\log X)\rbrace
 \tag{1}
$$

**disjoint** integer intervals $[N,N+2D]\subseteq[X,2X)$ with all of the following properties. Put $T=\lfloor D^{1/(2\cdot10^6 H)}\rfloor$.

* For every index $v\in[N,N+T+H]$ and $1\le j\le K$ one has $P_j(v)=p_j$, where the primes $p_1<\cdots<p_K$ all lie in $[N+D,N+11D/10]$.
* For **each** matrix $E\in\lbrace\pm1\rbrace^{H\times K}$ there is a start $n\in[N,N+T]$, $n\equiv a\bmod m$, with

$$
\left(\frac{A_{n+r}}{p_j}\right)=E_{r,j}\qquad(0\le r<H,\ 1\le j\le K).
 \tag{2}
$$

The starts can be chosen with disjoint $H$-term blocks within this same interval.

For example, take $D=\lfloor(\log X)^{1/4}/2\rfloor$. For each fixed $H$ there are then at least $X\exp(- (\log X)^{1/3})$ intervals, each with $K\gg_H\log\log X$ consecutive primes within $(\log X)^{1/4}$ of all the tested indices. The first obstructing modulus for every one of $H$ consecutive indices can be prescribed individually to be **any** of these $K$ primes. In particular all $H$ indices can pass the first $K-1$ exterior primes at every depth and fail at the $K$-th prime. The tested interval actually has many primes. The earlier tests all pass despite those primes.

For this consequence assign $+1$ before the desired column in each row and $-1$ at it. A positive sign is a nonzero square at an odd prime, whose root lifts to every power by solving a linear congruence using the invertible derivative. At odd primes at most the factorial index use the simple root $1$. At two, $A_n\equiv1\pmod8$ for $n\ge4$, and for $j\ge3$ one may change an odd root modulo $2^j$ by $2^{j-1}$ to toggle the next square bit. The Chinese remainder theorem supplies roots for every modulus supported on all the passing primes. Each smaller positive modulus has this form. A negative sign is already an obstruction modulo the specified prime.

The assertion applies to actual factorials without assuming that any particular one is a nonsolution. It gives no result about a preassigned single index outside the constructed intervals. It complements B3.2 and B3.6 on missing primes, B3.8 on one exceptional index, and I3.11 on runs for one prime. It uses no results from other current research drafts.

## 1. Prime clusters in one chosen progression

We give details of the analytic input because the choice of a residue class is essential. Put $L=\log X$. For all sufficiently large $X$ there exists $B\le X$, either 1 or a prime tending to infinity when present, for which

$$
\sum_{u\le X^{1/3},\ (u,B)=1}
 \max_{(v,u)=1}\left|
 \pi_{[X,2X)}(u,v)-\frac{\pi_{[X,2X)}}{\varphi(u)}
 \right|\ll X\exp(-L^{2/5}).
 \tag{3}
$$

Here $\pi_I(u,v)$ counts primes of $I$ in the given class and $\pi_I$ counts all of them. Use [FGKMT, Definition 2 and Lemma 7.2] with $x=y=X$, $k_0=\lfloor L^{1/5}\rfloor$, $\mathcal A=\mathbb Z$ and $\mathcal L'$ consisting just of $u\mapsto u$. For the full list $\mathcal L$ take $u\mapsto u+r-r_0$ where $r$ runs through the first $k_0$ primes above $k_0$ and $r_0$ is their minimum. These shifts are $O(k_0\log k_0)$ by the prime number theorem. The original shifts by primes omit residue zero at each prime at most $k_0$, and translation preserves admissibility. Part (2) of their hypothesis gives (3) since $100k_0^2\log L\ge L^{2/5}$. Their proof chooses the quantity of Corollary 6 at $Q=\exp(c_1\sqrt L)$, which ensures $B\gg\log\log X$ if prime. This appeal is only at slope one. If the interval in [FGKMT] includes $2X$, remove that endpoint. Changing the prime count and its mean costs $O(1)$ per modulus and $O(X^{1/3})$ in total, absorbed in (3).

Here is the form needed at larger slopes. Suppose

$$
1\le M\le\exp(L^{1/3}),\qquad (B,M)=1,\qquad 0\le b<M.
$$

Let $h_1<\cdots<h_k$ be positive integers at most $2D$ such that the shifts form an admissible tuple, meaning they omit some residue at every prime. Suppose also that $(b+h_i,M)=1$ for every $i$. For a sufficiently large absolute constant $C$ and $C\le k\le L^{1/100}$, there are

$$
\gg \frac{X}{M}\exp(-C k^5)(\log X)^{-k}
 \tag{4}
$$

integers $N\equiv b\bmod M$ with $[N,N+2D]\subseteq[X,2X)$ at which at least $(\log k)/(2C)$ of $N+h_i$ are prime. In (4) below we have $M>2D$. If $M\le2D$ the endpoint losses of $O(1+D/M)$ are also negligible.

To prove this claim, use $x=\lfloor X/M\rfloor$, $N=Mu+b$, $x\le u<2x$ and $L_i(u)=Mu+b+h_i$. The forms are admissible by the two assumptions on the shifts. Use [Maynard, Theorem 3.1] with $\mathcal A=\mathbb N$, $\mathcal P$ the set of all primes, $\alpha=2$, $\theta=1/4$ and the exceptional factor $B$ of (3). All coefficients and $B$ are at most $x^2$. Parts (1) and (3) of Hypothesis 1 there follow by counting integers. For (2), put $E(v)$ equal to the maximum discrepancy at modulus $v$ on the left of (3) when $(v,B)=1$. Prime values of $L_i$ at $u\equiv t\bmod q$ are counted in a class modulo $Mq$. If $(L_i(t),q)=1$ this class is reduced since $(b+h_i,M)=1$. The endpoints differ from $X,2X$ by $O(M+D)$, so the discrepancy relative to the total count for $L_i$ divided by $\varphi_L(q)=\varphi(Mq)/\varphi(M)$ is

$$
\le E(Mq)+E(M)/\varphi_L(q)+O(M+D).
$$

Here $q\le x^{1/4}$ and $(q,B)=1$, so $Mq\le X^{1/3}$ for large $X$. We have $\varphi_L(q)\ge\varphi(q)$ and $\sum_{q\le x}1/\varphi(q)\ll(1+\log x)^2$, for example by $q/\varphi(q)\le\prod_{p}(1-p^{-2})^{-1}\sum_{d\mid q}1/d$. Thus the total discrepancy is

$$
\ll X(1+L)^2\exp(-L^{2/5})+(M+D)x^{1/4}.
$$

The total count of prime values for each form is $(1+o(1))X/(\varphi(M)L)$ by (3) and the prime number theorem. The last discrepancy bound is smaller than this count divided by $(\log x)^{100 k^2}$ uniformly. The density hypothesis of Theorem 3.1 holds with $\delta=1/2$ because $\varphi(B)/B=1+o(1)$ and $\log x\sim L$. Increase $C$ to ensure $1/2>1/\log k$. The first conclusion of that theorem, weakened to the loss $\exp(C k^5)$, proves (4) after endpoint removal. We do not apply its extra assertion about consecutive primes.

## 2. Selecting offsets with independent transitions

Set

$$
\eta=\frac1{10^5 H},\quad \delta=\frac\eta{20},\quad
 Y=D^\eta,\quad T=\lfloor D^\delta\rfloor,\quad
 k=\lfloor D^{\eta/100}\rfloor.
$$

Take $\kappa=c/H^2$ small enough that

$$
\kappa<\min\lbrace\eta\delta/100,\ \delta/(4H\log2),\ \eta/(1000C)\rbrace.
 \tag{5}
$$

This is possible with a single absolute $c>0$. Put $K=\lfloor\kappa\log D\rfloor$ and increase $D_0$ throughout so $1\le K\le (\log k)/(2C)$ and $k\ge C$.

Fix any integer representative of $a\bmod m$ for lifting to $8m$. Use integer offsets $h\in[D,11D/10]$ with $h\equiv1-a\bmod 8m$, and let $\mathcal T$ consist of multiples of $8mH$ in $[0,T]$. Call $h,t$ compatible for $t\in\mathcal T$ if each integer

$$
d=h-t-1-r,\qquad 0\le r<H,                                      \tag{6}
$$

has a prime factor $q$ such that

$$
Y<q<D/3,\qquad q\ne B,\qquad v_q(d)=1.                          \tag{7}
$$

Fix one such prime for each eligible integer $d$. These choices are only for controlling characters of factorials. The candidates for exterior prime witnesses will be $N+h$.

For each fixed $t,r$, at most a fraction $\eta+o_{H,m}(1)$ of the offsets fail (7) for this $d$, uniformly in $B$. To see this, write $V\asymp_m D$ for the number of offsets. Among the resulting $d$ the sum of the logarithms of their parts supported on primes at most $Y$ is

$$
\le V\sum_{p\le Y}\frac{\log p}{p-1}+O_m(V+Y\log D)
 =V(\eta+o_{H,m}(1))\log D .
$$

For $p\nmid8m$ count multiples of $p^i$ by $V/p^i+O(1)$, and for $p\mid 8m$ by the upper bound $\gcd(p^i,8m)V/p^i+1$, using $p^i\le2D$. The asymptotic follows by partial summation of the prime number theorem. This bounds the number with every prime factor at most $Y$ because $d>D/2$. A prime factor at least $D/3$ costs $O(D/\log D)$ cases by counting multiples. A square divisor $q^2$ with $q>Y$ costs $O(D/Y)$ cases and a divisor $B>Y$ costs $O(D/Y)$. Summing over the $H$ positions shows that at least half the pairs $h,t$ are compatible.

We need a list of $k$ offsets with many common compatible starts for **every** $K$ of them. Choose $s=\lceil(\eta/20)\log D\rceil$ independent uniform members of $\mathcal T$ with replacement. Let $U$ be the offsets compatible with all of them. Convexity yields $\mathbb E|U|\ge V2^{-s}$. Let $Z$ count the $K$-subsets of $U$ with fewer than $D^{\delta/2}$ common compatible starts in $\mathcal T$. Since $|\mathcal T|\gg_{H,m}D^\delta$, we have

$$
\mathbb E Z\le D^K(D^{-\delta/3})^s=o(D^{-2})
$$

by (5). Some choice has $|U|-DZ\ge D^{1-\eta/10}$. It follows that $Z=0$. For each prime $p\le k$ in turn delete a least represented residue class of the remaining offsets modulo $p$. At least a fraction $\prod_{p\le k}(1-1/p)\ge1/k$ remains. The resulting set $U'$ has size at least $D^{1-\eta/5}$, and every $k$-subset of it is admissible.

Finally require the selected offsets to be more than $D^{2/3}$ apart. For each $h$ also forbid any other offset $h'$ for which a chosen prime (7) at $h$ divides any integer of $[h'-T-H,h']$. For each $h$ the number of forbidden $h'$ including close pairs is

$$
\ll_H D^{2/3}+D^{2\delta}(D/Y+1)\ll_H D^{1-\eta+2\delta}.
$$

Indeed $h$ uses $O_H(T)$ primes, each excluding $O_H(T)$ classes. A uniform random $k$-subset of $U'$ therefore has expected number of forbidden ordered pairs $\ll_H k^2 D^{1-\eta+2\delta}/|U'|\ll_H D^{-0.68\eta}=o(1)$. Choose one with no forbidden pairs, denoted $h_1<\cdots<h_k$. The common-start property is inherited from $U$.

## 3. Prescribing the nonexceptional square characters

For each $i$, retain the rows (6) at all compatible $h_i,t$. The rows of one column $i$ are distinct since the starts are spaced by at least $H$. For such a row let

$$
W_d=d!\big(d!-(-1)^d\big),\qquad
 W_d^\ast=W_d/B^{v_B(W_d)}
$$

if $B$ is prime, with $W_d^\ast=W_d$ if $B=1$. At a prime $p=N+h_i$ the Wilson formula reads

$$
(d!)^2 A_{N+t+r}\equiv W_d\pmod p.                              \tag{8}
$$

Indeed $N+t+r=p-1-d$ and Wilson's theorem gives $(N+t+r)!\thinspace d!\equiv(-1)^{d+1}\bmod p$.

We can assign arbitrary signs $u_{i,t,r}$ on all retained rows and choose one congruence $N\equiv b\bmod M$ so that whenever $p=N+h_i$ is prime in the range of interest,

$$
(W_d^\ast/p)=u_{i,t,r}.
 \tag{9}
$$

We also require $N\equiv a\bmod 8m$ and $(b+h_i,M)=1$ at every candidate.

Take $M_0$ to be $8m$ times the product of all distinct primes outside $8m$ occurring in the retained $W_d^\ast$. We have $(M_0,B)=1$ for large $X$. By quadratic reciprocity and the supplement at two, the signs in (9) depend on the class of $p$ modulo $M_0$. Holding $p\bmod 8$ fixed, a prime $q\nmid8m$ in this product contributes the sign $(p/q)$ to the power $v_q(W_d^\ast)$, times a fixed reciprocity factor. At each such $q$ exclude the at most $k$ classes $-h_i\bmod q$ for $N$. Admissibility leaves at least one choice. At a prime $q>2k+1$ we can prescribe either value of $((N+h_i)/q)$ for any one candidate and still avoid all excluded classes, since each sign has $(q-1)/2$ representatives.

First reserve primes to control the ratios of successive signs **within** a column. List its retained integers in increasing order $d_1<\cdots<d_v$. For $2\le j\le v$ use the chosen prime $q$ of (7) at $d_j$. It divides none of the shifted factorial factors $d!-(-1)^d$ in any column, since every retained $d>D/2$. On this column $v_q(d!)$ jumps by one at $d_j$ and is otherwise constant on either side because the span is less than $q$. In every other column the valuation is constant by the last selection step. Thus this prime controls exactly one of all the successive ratios. The primes reserved this way are distinct.

Next reserve one prime $q_i$ for each column to control an absolute sign. For $i<k$ choose it in

$$
\big(h_i/2,\ (h_{i+1}-T-H)/2\big],\qquad
 q_k\in(3D/5,13D/20].
$$

Avoid $B$. The intervals have lengths $\gg D^{2/3}$ and each contains at least two primes by applying [BHP, Theorem 1] separately in its two halves. These distinct primes exceed $D/3$ and are less than every retained $d$. Hence $v_{q_i}(W_d^\ast)$ is one on columns $1,\ldots,i$ and two on the later columns, by $q_i^2>d$ and $3q_i>d$. No ratio within a column is affected.

At all nonreserved primes fix arbitrary allowed residues, respecting $N\equiv a\bmod8m$. Choose residues at the first group of reserved primes to set all successive ratios. Then work through $q_k,\ldots,q_1$, using $q_i$ to set the first retained sign of column $i$. No already completed column changes. All reserved primes exceed $2k+1$ and are coprime to $8m$ for large $D$. This proves (9) by the Chinese remainder theorem.

For every $u\in[0,2D]\cap\mathbb Z$ outside the selected offsets choose a different fresh prime $r_u\in(D^3,D^4)$ avoiding $M_0B$, and impose $N\equiv-u\bmod r_u$. These congruences kill all competing prime locations while keeping $N+h_i$ coprime to $r_u$. Here $M=M_0\prod r_u$. To see that the supply suffices, the number of retained rows is $O_H(k T)$ and $\log W_d=O(D\log D)$. Thus

$$
\log M_0\ll_{H,m} k T D\log D,\qquad
 \log M\ll_{H,m} D^{1.01}\log D .
$$

The prime number theorem gives the supply since at most $O(\log M_0)+1$ primes are excluded before the fresh choices. We have $M>2D$ and $\log M\le L^{1/3}$ throughout our range for large $X$. Also $W_d<X$ for every retained row, since $D\le L^{1/4}$. Formula (8) therefore has no zero-symbol exception at $p\ge X$, including when a square factor occurs in $W_d$.

## 4. Choosing signs before knowing which candidates are prime

Choose the $u_{i,t,r}$ independently and uniformly at random. Consider any $K$-subset $I$ of the $k$ candidate indices, any signs $\sigma_i$ for $i\in I$, and any target matrix $E$. Use the elements of $I$ in increasing order as the columns of $E$. For each common compatible start $t$ ask that, simultaneously for these columns and all $r$,

$$
u_{i,t,r}\thinspace\sigma_i^{\thinspace v_B(W_{h_i-t-1-r})}=E_{r,j(i)} ,             \tag{10}
$$

where $j(i)$ is the rank in $I$ and the exponent is taken as zero if $B=1$. There are at least $D^{\delta/2}$ common compatible starts. Each trial succeeds with probability $2^{-HK}$ and the trials at distinct starts are independent. The probability of failure for any choice of $I,\sigma,E$ is at most

$$
k^K 2^{K+HK}\exp(-D^{\delta/2}2^{-HK})=o(1)
$$

by (5), since the logarithm is at most $O_H((\log D)^2)-D^{\delta/4}$. Thus there is a deterministic assignment meeting every request. This is a finite existence argument. No distribution of the actual Legendre symbols is assumed.

Use that assignment in Section 3 and then apply (4). In every resulting interval, only selected offsets can be prime, because all other locations have proper divisors $r_u$. At least $K$ selected offsets give primes. Take $I$ to index the first $K$ of them. If $B$ is prime take $\sigma_i=(B/(N+h_i))$ when $B\mid W_d$ for some retained row in column $i$, and $\sigma_i=1$ otherwise. These signs are nonzero by $W_d<X$. Take all signs one for $B=1$. Now (10), (9) and (8) prove (2), since $d!$ is a unit. Every start is $N+t\equiv a\bmod m$. Distinct matrices force distinct starts. The spacing of starts and $M>2D$ give the claimed disjointness. Finally (4) and the bound on $M$ prove (1).

## Sources and scope

* [Maynard] James Maynard (2016), [Dense clusters of primes in subsets](https://doi.org/10.1112/S0010437X16007296), Compositio Math. 152, 1517–1554. Definition (2.1), Hypothesis 1 and Theorem 3.1 on pp. 1518–1519, [journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B49458BB98CB2D9C93ACF3BB09B4B08D/S0010437X16007296a.pdf/dense_clusters_of_primes_in_subsets.pdf#page=3). These statements were opened.
* [FGKMT] Kevin Ford, Ben Green, Sergei Konyagin, James Maynard and Terence Tao (2018), [Long gaps between primes](https://arxiv.org/abs/1412.5029v3), J. Amer. Math. Soc. 31, 65–105. [Definition 2, Corollary 6 and Lemma 7.2](https://arxiv.org/pdf/1412.5029#page=32) including its choice of $B$, arXiv pp. 32–33, opened. Lemma 7.2 is used with a list of length $\lfloor (\log X)^{1/5}\rfloor$ only for (3). Its restriction on slopes is respected there. The larger slope $M$ enters only in Theorem 3.1 of [Maynard].
* [BHP] R. C. Baker, G. Harman and J. Pintz (2001), [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), Proc. London Math. Soc. (3) 83, 532–562. Theorem 1 on p. 532 gives a prime in $[x-x^{0.525},x]$ for all sufficiently large $x$. Statement opened in the project's `data/papers/to-convert/L063-baker-2001.pdf`.
* The prime number theorem is used in [NIST DLMF §27.2(i), Eq. 27.2.3](https://dlmf.nist.gov/27.2.E3). Wilson's theorem, reciprocity, the supplementary law at two and the Chinese remainder theorem have their elementary forms. The project counterpart of (8) is B3. No abc, Dirichlet GRH or announcement hypothesis is required. The constants above have no numerical onset specified.
