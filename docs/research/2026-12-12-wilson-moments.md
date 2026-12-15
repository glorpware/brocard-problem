# Wilson runs with all starts and all moments

## 1. Statement

Use the notation of [the Wilson law](2026-12-12-wilson-law.md), especially
B3.35–38. Choose a uniformly random prime $p\in[X,2X)$. Suppose
$J\to\infty$ with $J=o(\log X/\log\log X)$ and put
$h=\lfloor\log_2J\rfloor+b$ for a fixed integer $b$.
A point at $(i,r)$ records a maximal negative run of exact length $h+r$
starting at $i$ in the list of symbols of $(p-1-i)!+1$ at $p$,
$1\le i\le J$. Include both boundaries. Write $P$ for the law of this
configuration, $Q$ for the law of independent Poisson site counts with
means $w_{i,r}=2^{-h-r-2}$, $1\le i\le J$, $r\ge0$. Both are supported
on finite configurations $\mathbf n=(n_{i,r})$. Put
$\lambda=J2^{-h-1}$.

For every fixed integer $m\ge1$,

$$
\sum_{\mathbf n}\left(1+\sum_{i,r}(r+1)n_{i,r}\right)^m
             |P(\mathbf n)-Q(\mathbf n)|=o(1).
 \tag{1}
$$

In particular, at every fixed order $k\ge1$, the factorial moment
measures on the **whole** marked site space agree up to $o(1)$ in
summed absolute error. This even holds with a fixed polynomial weight
in the marks. If $N$ counts runs of length at least $h$ and $Z$ counts
all overlapping length $h$ negative words, their joint law and all
fixed mixed moments agree up to $o(1)$ with

$$
\left(K,\ \sum_{a=1}^K G_a\right),\qquad
 K\sim{\rm Poisson}(\lambda),\qquad
 \Pr(G_a=s)=2^{-s}\quad(s=1,2,\ldots),
 \tag{2}
$$

where the $G_a$ are independent of one another and of $K$. Thus
$\mathbb E Z=2\lambda+o(1)$ and $\operatorname{Var}Z=6\lambda+o(1)$.

For the centered longest run $L_p-\lfloor\log_2J\rfloor$, every fixed
moment also agrees up to $o(1)$ with that of the integer variable $T_u$
given by

$$
\Pr(T_u<b)=\exp(-u2^{-b-1}),\qquad
 u=J2^{-\lfloor\log_2J\rfloor}.
 \tag{3}
$$

Here $b$ ranges over the integers. This formulation retains the lattice
phase. All these statements are unconditional. They concern a random
witness prime and do not give an exclusion at a prescribed index.

The main step is to bound the number of blocks that contribute very
few dimensions to a given span. A prime in one current increment can
read at most one increment from each earlier block. Randomly sampling
the earlier increments converts this observation into a short list of
possible squarefree parts for two different current increments.

## 2. Rank estimates in one dyadic segment

Let $Y\to\infty$, $D=\log Y$, $V=\log D$. Fix a positive integer $k$,
a constant $C$ and a length $l$ with

$$
\tfrac13\log_2 Y\le l\le\log_2 Y+C.
$$

Consider blocks of rows $W_j,\ldots,W_{j+l-1}$ with $Y\le j<2Y$,
where $W_i=i!(i!-(-1)^i)$. A transition at $t$, $1\le t<l$, is the
squareclass $[W_{j+t-1}W_{j+t}]$ and its increment is the integer $j+t$.
Let $Q_{j,t}$ be the product of primes $q>l$ dividing $j+t$ to odd
order. We call a start ordinary if

1. at most one $Q_{j,t}$ equals one, and
2. no prime in $(j,j+l]$ divides $\prod_{d=0}^{l}(1+d!)$.

There are $\exp(O(D/V))$ exceptional starts at most, by the pair
spacing and the shifted-factor test of B3.36, §3.1 of the Wilson law.
Each ordinary block has the following coordinate property. On primes
$l<q\le j+l-1$, its transitions are exactly the indicators of their
disjoint $Q_{j,t}$ supports. Indeed if $q>j$ it can affect a shifted
factor only when the second test fails, by Wilson's theorem. For
$q\le j$ the shifted factors are units. On all these coordinates, a
disjoint block to the right also has its increment valuations, because
those shifted factors are units as well.

For ordered tuples of $k$ disjoint ordinary blocks let $\rho$ be their
joint squareclass rank. We prove that, for some $c=c(k)>0$,

$$
\sum_{\rm tuples} 2^{-\rho}\ll_{k,C}(Y2^{-l})^k,\qquad
 \sum_{\rho<kl} 2^{-\rho}\ll_{k,C}Y^{-c}(Y2^{-l})^k .
 \tag{4}
$$

### 2.1. Counting a block that gains little rank

Process the blocks from right to left. Call the increase in dimension
of the span of **transitions** $g$ when the current block is added.
Fix all previous starts. If $g<l-1$, at least one current $Q_{j,t}$
has its support in the primes dividing previous increments. Otherwise
each transition has its own detecting coordinate absent on all previous
transitions. The union $\mathcal U$ of the previous primes and the
primes through $l$ has size $O_k(D^2)$. The number of integers $n\le3Y$
whose squarefree part is supported there is bounded, for
$\sigma=0.51$, by

$$
(3Y)^\sigma\zeta(2\sigma)\prod_{q\in\mathcal U}(1+q^{-\sigma})
 \le Y^{0.51+o(1)}.
$$

Write $n=s u^2$ with $s$ squarefree and sum $(3Y/n)^\sigma$.
The log of the product is $O_k(D^{0.98})$ by using the first
$O_k(D^2)$ positive integers. Allowing all shifts $t$ leaves at most
$Y^{0.51+o(1)}$ current starts with $g<l-1$.

For a much smaller gain we have the stronger uniform estimate

$$
\operatorname{card}\lbrace j:g<3l/4\rbrace\le\exp(O_k(D/V)).
 \tag{5}
$$

To see this, project all transitions onto $l<q\le j+l-1$.
Let $K$ consist of coefficient vectors $x\in\mathbb F_2^{l-1}$ for
which the sum of the current projected transitions lies in the span
of the previous projected transitions. Projection cannot increase the
dimension gained modulo the previous span. Thus $\dim K\ge l-1-g\ge l/5$
for large $Y$. Choose previous coefficients $\alpha_v(x)$ giving the
same projected sum, linear in $x$ by choosing representations on a
basis of $K$. Here $v$ indexes the at most $kl$ previous transitions.
Select $\dim K$ independent current coordinate functionals $x_t$ on
$K$. For every prime $q\mid Q_{j,t}$ we have the functional identity

$$
x_t=\sum_{v\in A(q)}\alpha_v,
 \qquad
 A(q)=\lbrace v:q\text{ occurs to odd order in increment }v\rbrace.
 \tag{6}
$$

There are at most $k$ elements of $A(q)$, since $q>l$. These sets are
nonempty for the selected functionals whenever the prime exists.

Sample each previous index $v$ independently with probability
$\theta=1/(100k)$. Take a fixed integer $M=M(k)$ such that
$(1-\theta^k)^M\le1/2$. If a selected $t$ has $M$ pairwise disjoint
sets $A(q)$ among the primes of $Q_{j,t}$, the sampled forms span
$x_t$ with probability at least $1/2$. Indeed at least one complete
representation is sampled with that probability. The expected number
of independent selected forms in the sample span is at most the
expected sample size $l/100$. Hence at most $l/50$ of the selected
forms have $M$ disjoint representations.

For each remaining selected $t$, a maximal disjoint family has union
of size at most $kM$ meeting every $A(q)$ for $q\mid Q_{j,t}$.
Consequently all prime factors of the squarefree part of $j+t$ come
from primes at most $l$ or from at most $kM$ previous increments.
This also holds for empty support. There are at most $(kl+1)^{kM}$
choices of these increments, each having $O(D/V)$ distinct prime
factors by $\omega(n)!\le n$. Also $\pi(l)=O(D/V)$. The resulting
list of squarefree parts has size $\exp(O_k(D/V))$.

At least two different shifts have this property. For fixed parts
$s,t$ write the corresponding integers as $s u^2,t v^2$ in $[Y,3Y]$.
Their nonzero difference has magnitude at most $l$, so $u/v$ lies
within $O(l\sqrt{t/s}/Y)$ of $\sqrt{t/s}$, with reduced denominator
at most $\sqrt{3Y/t}$. Spacing gives $O(1+l/\sqrt{st})$ reduced
fractions. For each, $\gcd(u,v)\le\sqrt l$. Counting both shifts
and both parts now proves (5).

### 2.2. The first loss of transition rank

Fix $\eta=1/100$. For a list of $s\le k$ previous starts exclude
the following properties.

* An increment has $Q_{j,t}<Y^{1-\eta}$.
* For some increment, the product of the primes of its $Q_{j,t}$
  dividing any increments in other blocks exceeds $Y^\eta$.
* Distinct starts $j,j'$ satisfy $|a j-b'j'|\le Y^{3/4}$ for some
  positive integers $a,b'\le1000k^2$.

At most $Y^{s-c_0}$ lists are excluded for some $c_0>0$ and all
sufficiently large $Y$. For the first test write $j+t=S u^2 Q_{j,t}$
with $S$ the full part on primes through $l$. Either
$S>Y^{\eta/3}$ or $u>Y^{\eta/6}$. The square case costs
$O(Y^{1-\eta/6})$ integers. The sum of $\sqrt S$ over integers
through $3Y$ is at most $3Y\prod_{q\le l}(1-q^{-1/2})^{-1}$
by counting multiples of possible $S$, with product over primes.
The product is $\exp(O(\sqrt l))$. For the second test, fix all
other starts. Write $\mathcal U$ for their increment primes,
again $O_k(D^2)$ in number. The sum of $1/d$ over their squarefree
products $d>Y^\eta$ is at most

$$
Y^{-\eta/4}\prod_{q\in\mathcal U}(1+q^{-3/4})
 \le Y^{-\eta/4+o(1)}.
$$

Counting multiples in $[1,3Y]$ and allowing all shifts gives a power
saving. The last test costs $O_k(Y^{s-1/4})$.

Suppose these exclusions are absent on the previous starts and the
current block is ordinary. We claim $g\ge l/10$. For a contradiction
assume otherwise. Project to $l<q\le Y$. In every block temporarily
omit transitions whose increment has any prime factor $>Y$. Their
number is $o(l)$ uniformly. Such an increment is a prime or twice a
prime in a range of length $O(l)$, and each of the corresponding prime
intervals has $o(l)$ primes. To see the uniformity, first sieve by a
fixed finite set of small primes, using periodicity. The proportion
left is at most a constant times $\prod_{q\le z}(1-1/q)+o_z(1)$ for
fixed sieve limit $z$, with product over primes. This tends to zero
as $z\to\infty$ by comparison with the harmonic series. Omit also the
at most one current transition with empty $Q$.

There remain $d=l-o(l)$ independent current projected vectors, by
their disjoint nonempty supports. Every retained previous vector $v$
has a private subset $P_v$ of its support absent on all other previous
vectors, with product at least $Y^{1-2\eta}$ by the first two tests.
Indeed within a block the supports were already disjoint.
For these retained projections form $K$ as in §2.1. Removing previous
vectors increases the dimension gained by at most their number,
and projection and removal of current vectors cannot increase it.
Thus $\dim K\ge d-g-o(l)$. In particular $\dim K>0.85l$ for large $Y$.

In the representation of a current sum by previous vectors, every
previous coefficient $\alpha_v$ equals either zero or some current
coordinate $x_t$ as a functional on $K$, by reading any prime in $P_v$.
The map $x\mapsto(\alpha_v(x)) _ v$ is injective by independence of the
current vectors. Select $\dim K$ independent $\alpha_v$. Each equals
a different nonzero coordinate functional $x_t$. At most $d-\dim K$
of these functionals can be repeated among the current coordinates.
Thus more than $0.7l$ selected functionals each occur at just one
current position. For each such position $t$, **all** of $P_v$ must
divide $j+t$, since every prime in $P_v$ reads that same functional.

If $v$ is at shift $u$ in the block $j'$, the ratio
$(j'+u)/(j+t)$ has reduced denominator at most $3Y^{2\eta}$.
For fixed $j'$ these ratios differ from $j'/j$ by $O(l/Y)$, so they
coincide by spacing. Write the ratio $a/b'$ in lowest terms, with
$a>b'$ by the ordering of the disjoint blocks. Different matches give
different $u$ with $a\mid j'+u$. Hence one previous block accounts for
at most $1+l/a\le1+l/2$ matches. At least two previous blocks must
each account for $l/(10k)$ or more. Their numerators and denominators
are at most $20k$ for large $Y$. Eliminating $j$ from the two equations
$b' _ i j' _ i=a_i j+O_k(l)$ contradicts the third exclusion. This proves
the claimed gain.

### 2.3. Summing the weights

Sort the $k$ starts as above, at a cost of at most $k!$. Normalize the
weight at each successive choice by $Y2^{-l}\gg_C1$. We can use
$2^{-g}$ as the unnormalized weight because the transition span is
contained in the row span. Given the previous starts, choices with
$g=l-1$ cost $O(1)$ after normalization. Choices with
$3l/4\le g<l-1$ cost at most

$$
Y^{-0.49+o(1)}2^{l/4}\le Y^{-0.24+o(1)}.
$$

Those with $g<3l/4$ cost at most $Y^{o(1)}$ by (5), even when
ignoring the weight. At the first step with $g<l-1$, a gain below
$3l/4$ costs only $Y^{-1/30+o(1)}$ after normalization if there is
no exclusion from §2.2 among the previous starts, using $g\ge l/10$.
If there is an exclusion, the previous choices themselves have total
normalized cost $O_k(Y^{-c_0})$, since they all gained $l-1$.
Subsequent factors $Y^{o(1)}$ preserve a power saving for fixed $k$.

When all steps gain $l-1$, the transition rank is full. Outside the
third exclusion of §2.2 on all starts, the initial rows also contribute
one independent dimension each. For a chosen start $j$, take primes
on both sides of $j/3$, at distances between $Y^{2/3}/2$ and $2Y^{2/3}$.
This follows from Baker–Harman–Pintz as in B3.36, using endpoints
$j/3\pm Y^{2/3}$. They are below $Y$, and their squares exceed $3Y$.
Valuations on the chosen block are $3$ and $2$. On any other block
the two floors agree on every row, since a difference would require
$|3j'-a j|=O(Y^{2/3}+l)$ for a positive integer $a\le10$.
The sum of these two parity coordinates detects precisely the chosen
initial row among the initial rows and kills all transitions. The
third exclusion costs a power saving as before. This proves (4).

## 3. Uniform moments of run counts

Use the prime word bound of B3.35, equation (7) of the Wilson law.
Any prescribed word on $O(\log J)$ rows has probability $O(2^{-\rho})$
for rank $\rho$. No character has to be declared nonexceptional for
this bound. Also use the universal rank bound of B3.36, §3.1,
equation (14). For a block in $[Y,2Y)$, meaning its **start** is there,
of length comparable to $\log Y$, the rank is at least

$$
c\Phi(Y),\qquad \Phi(Y)=\frac{D\log V}{V}.
$$

The rank is at least the length minus one outside at most
$\exp(O(D/V))$ exceptional starts. The constants can depend on fixed
length comparison constants. In particular for $a>0$ the terms
$\exp(-a\Phi(Y))$ are summable over sufficiently large dyadic $Y$.

In $[Y,2Y)$ consider a random collection of starts such that each
selected start has $l=\lfloor\log_2Y\rfloor+b$ consecutive minuses
fitting the list, and the selected length $l$ blocks are disjoint.
Selection can depend on all the symbols. Its size has bounded moments
of every fixed order, uniformly for large $Y\le J$. For ordinary
starts bound the $k$-th falling factorial by summing simultaneous word
probabilities over disjoint ordered tuples. Equation (4) and B3.35
give $O_{b,k}(1)$. For the exceptional starts the $L^k$ norm of their
count is at most

$$
\exp(O(D/V))\thinspace O_k(2^{-c\Phi(Y)/k})\ll_k \exp(-c_k\Phi(Y))
$$

by the triangle inequality, decreasing $c_k>0$ as needed.

First count actual run beginnings with $i\ge\sqrt J$. For each dyadic
segment $Y\le i<2Y$, the previous estimate applies since $l\le h$.
The mean count in that segment is
$O_b(Y/J)+O_b(\exp(-c\Phi(Y)))$ by the single-block estimates at
length $h$, comparable to $\log Y$. By Hölder interpolation between
$L^1$ and $L^{2k}$, its $L^k$ norm is

$$
\ll_{k,b} (Y/J)^{1/(2k-1)}+\exp(-c_k\Phi(Y)).
$$

These bounds sum to $O_{k,b}(1)$ over the segments. For $i<\sqrt J$
move to the distinct starting points $i'=i+\lfloor h/8\rfloor$.
Use their dyadic segments $Y\le i'<2Y$, with $Y\gg h$ and
$Y\le\sqrt J+h$. The previous bounded moment estimate still applies
to the shifted points. Indeed their subwords of length $l$ fit inside
the runs and are disjoint. For the mean, use longer subwords of length
$\lfloor(3/2)\log_2Y\rfloor$, which still fit. The bound becomes
$O(Y^{-1/2})+O(\exp(-c\Phi(Y)))$. Interpolating and summing as before
gives $o(1)$ in $L^k$ for these early starts. We conclude that

$$
\mathbb E N^k=O_{k,b}(1)
 \quad\text{for every fixed }k.
 \tag{7}
$$

## 4. Upper tail for lengths beyond the logarithmic scale

For every fixed $A>0$, uniformly for integers $h\le n\le J$,

$$
\Pr(L_p\ge n)\ll_{A,b} J2^{-n}+n^{-A}.
 \tag{8}
$$

Although $n$ may be large, we only test words of length $O_A(\log J)$.
Suppose $n$ minuses begin at $i$. Group $i+\lfloor n/4\rfloor$ in
dyadic segments $[Y,2Y)$, so $Y\gg n$. If
$n\le10(A+2)\log_2Y$, then $i\in[Y/2,2Y)$ for large $J$ and $n$ is
comparable to $\log Y$. Apply the one-block bounds from §3 to the
entire length. Summing $O(Y2^{-n})$ costs $O(J2^{-n})$, and summing
the exceptional costs $\exp(-c_A\Phi(Y))$ here gives $O_A(n^{-A})$.
Indeed $\log Y\gg_A n$ and $\Phi(Y)\ge\sqrt{\log Y}$ eventually.

In the other segments put $l'=\lfloor(A+2)\log_2Y\rfloor$. The run
contains length $l'$ words starting at each of the consecutive points

$$
i+\lfloor n/4\rfloor+u,\quad 0\le u\le\lfloor n/8\rfloor.
$$

These lie in $[Y,4Y)$. If one of the tested words has rank at least
$l'-1$, the union bound over all such starts in this segment costs
$O_A(Y^{-A-1})$. These costs sum to $O_A(n^{-A})$. Otherwise the
exceptional set of size at most $\exp(C_A D/V)$ must contain at
least $n/8$ points. In this case

$$
n^A\exp(-c_A\Phi(Y))\ll_A\exp(-c_A\Phi(Y)/2)
$$

for large $Y$, since $\log V\to\infty$. The left side bounds, up to a
constant, $n^A$ times the union cost for the exceptional starts, by
§3. The right side is summable. This proves (8).

Consequently $B_p=\max(0,L_p-h+1)$ has bounded moments of every fixed
order. Use (8) with $n=h+t-1$ and take $A$ larger than the moment order
plus one. In particular $0\le Z\le N B_p$, so (7) and Cauchy–Schwarz
give bounded moments of every fixed order for $Z$ as well.

## 5. Removing all restrictions from the moment measures

Under $Q$ the sum $\sum_{i,r}(r+1)n_{i,r}$ has the compound Poisson
law in (2), since the total intensity is $\lambda$ and the proportion
at mark $r$ is $2^{-r-1}$. Its moments of every fixed order are
bounded uniformly as $\lambda\le2^{-b}$. Under $P$ this sum is exactly
$Z$, each maximal run of length $h+r$ contributing $r+1$ overlapping
words. For fixed $M$, restrict (1) to $Z\le M$, using the corresponding
sum under $Q$. This costs $o(1)$ by B3.37 in total variation. On the
remaining configurations the order $m+1$ bounds give $O_{m,b}(1/M)$.
Letting $M\to\infty$ proves (1).

More explicitly let $a_1,\ldots,a_k$ range over ordered tuples of sites,
with repetitions allowed. Put $m_a=\operatorname{card}\lbrace j:a_j=a\rbrace$, let $r_j$ be the
mark of $a_j$, and use $(x) _ s=x(x-1)\cdots(x-s+1)$ with $(x) _ 0=1$.
For any fixed nonnegative integer $d$,

$$
\sum_{a_1,\ldots,a_k}
 \prod_{j=1}^k(1+r_j)^d
 \left|\mathbb E_P\prod_a(n_a) _ {m_a}-\prod_{j=1}^k w_{a_j}\right|
 =o(1).
 \tag{9}
$$

Indeed the product of means is the corresponding factorial moment
under $Q$. For each configuration, the sum of its weighted falling
factorials is at most $(\sum_a (1+r_a)^d n_a)^k$, bounded by
$(1+\sum_a(1+r_a)n_a)^{k\max(1,d)}$. Here $r_a$ is the mark at site
$a$. Apply (1). In particular no positions or marks need trimming.
The mean and variance in (2) follow from $\mathbb E G_a=2$ and
$\mathbb E G_a^2=6$.

## 6. Lower tail and moments of the longest run

Uniformly for $\tfrac12\log_2J\le l\le\log_2J$, any prescribed
word in $\lbrace-1,+1\rbrace^l$ has absence probability

$$
\ll 2^l/J+J^{-c}
 \tag{10}
$$

for some $c>0$. Put $Y=\lfloor J/3\rfloor$. Take starts $j\in[Y,2Y)$
whose blocks of length $2l$ pass the shifted-factor test at that length
and have every increment divisible to odd order by some prime $>2l$.
There are $Y-o(Y)$ such starts by the single-increment count of §2.1
using primes through $2l$ alone, and the shifted-factor test.
Each full block has rank $2l$. The detecting primes give transition
independence and a prime in $((j+2l)/2,j]$ by the prime number theorem
has valuation one on every row. Each chosen start is also ordinary
at length $l$. All the blocks fit.

Let $F$ count the chosen occurrences and let $M$ be the number of
chosen starts times $2^{-l}$. Expand $F-M$ in quadratic characters.
The principal terms cancel by full rank at each start. Apply the
prime mean-square bound of B3.35, equation (5) of the Wilson law, to
the remaining polynomial-size list of classes, each represented by
at most $l$ rows. The resulting sum of squared coefficients is bounded
by summing over pairs of starts the absolute coefficient products for
equal nonprincipal classes. For a pair of joint rank $\rho$ this is
at most $2^{-\rho}$. Indeed the number of matching subset products
including the empty pair is $2^{2l-\rho}$ and the coefficient size
before collection is $2^{-l}$. Full-rank disjoint pairs have no
nonprincipal match.

For overlapping pairs at distance $0\le d<l$ the joint rank is $l+d$
by independence on the longer block. Summing gives $O(Y2^{-l})$.
For disjoint deficient pairs use (4) with $k=2$. This gives

$$
\mathbb E|F-M|^2\ll Y2^{-l}+Y^{-c}(Y2^{-l})^2 .
$$

Since $M\asymp Y2^{-l}$, Markov's inequality at $M^2$ gives (10).

Apply (10) to the all-negative word. Up to the halfway threshold
this bounds the lower tail of $L_p-\lfloor\log_2J\rfloor$ at distance
$t$ by $O(2^{-t}+J^{-c})$, with integer rounding changing constants
only. Beyond that point use monotonicity at
$\lceil\tfrac12\log_2J\rceil$ and the deterministic lower bound zero
for $L_p$. The total contribution of the power-saving errors to any
fixed moment is $O_m((\log J)^{m}J^{-\min(c,1/2)})=o(1)$.
Together with (8) this gives uniform integrability at every fixed
power. The tails of $T_u$ are uniformly summable with every polynomial
weight for $1\le u\le2$. Now B3.38 on every fixed finite range and
truncation give (3) with the asserted moment comparison.

## Sources and scope

The analytic inputs are B3.35 and B3.37 already proved in
[the Wilson law](2026-12-12-wilson-law.md), especially §§2.1–2.3
and 5 there. The prime majorant used here includes every sampled
prime. The zero count needed by B3.37 allows an exceptional real zero.
The character estimate in that paper uses Mei-Chu Chang (2014),
*Short character sums for composite moduli*, Journal d'Analyse
Mathématique 123, 1–33,
[Theorem 5 and (0.3)–(0.5), pp. 2–3 of the preprint](https://arxiv.org/pdf/1201.0299v2#page=2),
[DOI](https://doi.org/10.1007/s11854-014-0012-y).
We use the elementary rank estimates of B3.36, §3.1 there, separately
from its retained-start argument. For the prime in §2.3 use
R. C. Baker, G. Harman and J. Pintz (2001),
*The difference between consecutive primes, II*,
Proc. London Math. Soc. (3) 83, 532–562,
[Theorem 1, p. 532](https://doi.org/10.1112/plms/83.3.532),
read in the project's copy. It gives a prime in $[x-x^{0.525},x]$
for all sufficiently large $x$. For the prime number theorem see
[NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2.E3).
