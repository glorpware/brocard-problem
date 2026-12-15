# Low cross rank forces a common band of primes

Use the [cross matrix](E-cross-residue-rank.md) on any coprime split
$ab=N=n!/4$ with $\log a,\log b\sim \tfrac12\log N$. Write $P$ for
the odd primes of $a$, and $Q$ for the odd primes of $b$ that are
$1\bmod4$ or have odd exponent $e_p=v_p(N)$. Call an odd prime
meeting this disjunction eligible. The matrix has entries $[q/p]$,
the binary Legendre symbols. Put $l=\operatorname{rank} _ {\mathbb F_2}L_0$
for this rectangle. At a Brown index $n\ge8$ take $a$ to be the lower neighbor
and $b=a+1$. Then $l\le\operatorname{rank}L$ in the Selmer manuscript.
In the curve notation $C_m$, $m=2a+1$ is the square root. The letter
$m$ in E3.84 denotes a second index.
Use $\rho$ for the pairing rank, $j$ for the regular cross rank, and
$t$ for the number of primes in $Q$ congruent to $3\bmod4$, as in
[E3.80](E-regular-columns.md).

Write $w_n(S)=\sum_{p\in S}\log p/(p\log n)$ on primes through $n$.
One can equivalently use normalized factorial block weight at a cost
of $o(1)$ in all statements below. These AI-written arguments use no
abc hypothesis. Throughout E3.83–85 fix $0<\tau<1/2$ and set
$\gamma=\tau/(1-\tau)$.

### E3.83 Concentration at low rank

**Plain statement:** Fix $0<\tau<1/2$ and $\gamma=\tau/(1-\tau)$.
Along balanced splits with $l\le n^\tau$, for any fixed $\gamma<s<1$,
the smaller of the two weights of $P,Q$ above $n^s$ is $o(1)$.
The side may vary. At Brown indices with
$\rho\le n^\tau$ it is $Q$ that has negligible weight there.
Moreover the exceptional primes of $Q$ already have negligible
weight above $n^u$ for every fixed $u>\tau$.

**Proof idea:** Eligible primes near the top have to appear on at
least one side. If the other side has positive weight above $n^s$,
amplify the two prime sets to get too much rank. A small pairing
also bounds the exceptional set, deciding which side is large.

**Proof.** Choose $\eta>0$ with $1-\eta>s$ and
$\tau/(1-\eta)+\tau/s<1$. By [B8.23](B-modular.md) the eligible
weight above $n^{1-\eta}$ is $3\eta/4+o(1)$, so one of $P,Q$
has at least half that much there. If their **minimum** weight above
$n^s$ did not tend to zero, pass to a subsequence with a fixed positive
lower bound. Extract a dense dyadic interval from the high side above
$n^{1-\eta}$ and from the other above $n^s$ exactly as in E3.76.
The proof of E3.78 with these lower bounds for the two exponents
gives $l\gg n^\tau\log n$, a contradiction. This proves the minimum
statement and allows the sparse side to change with the index.

If $\rho\le n^\tau$, then $l\le\rho/2$ by (16.5) and
$t\le\rho+1$ by E3.80. Above $n^u$ the weight of the $t$ primes
is $O(n^{\tau-u})$. Thus all but negligible weight of the primes
$3\bmod4$ of odd valuation above $n^{1-\eta}$ goes to $P$. They
alone have weight $\eta/4+o(1)$. The preceding argument now forces
$Q$ to be the sparse side.

### E3.84 Two-index bounds at low rank

**Plain statement:** For Brown indices $n<m$ tending to infinity with
$l\le i^\tau$ at both $i=n,m$, the lower limit of $m/n$ is at least
$\tfrac52(1-\gamma)$. If instead $\rho\le i^\tau$ at both indices
the lower bound is $2(1-\gamma)+(1-\tau)/2$. These bounds give a
multiplicative gap for $\tau<3/8$ and $\tau<4-\sqrt{13}$ respectively.

**Proof idea:** Orient the neighbors so that each high eligible prime
usually lies on the designated side. Primes $1\bmod4$ force agreement
without a moving valuation condition. For the other progression, a
joint parity calculation gives at least a quarter of its mass.
[B8.101](B-support-spacing.md) limits the total common weight.

**Proof.** It suffices to treat a subsequence with $m/n\to r<\infty$.
For any fixed $0<v<1$ the primes $3\bmod4$ in $(n^v,n]$ with
both factorial valuations odd have limiting lower weight at least
$(1-v)/8$. Use the moving law
[B8.95, JVR.20](B-valuation-support.md) at modulus two for the
valuations and four for the primes. In a full-torus band the joint
probability is $1/4$. For a rational limiting ratio $A/B$ in lowest
terms, the correlation of one pair of parity signs on the line is

$$
\int_0^1(-1)^{\lfloor2At\rfloor+\lfloor2Bt\rfloor}\thinspace dt
 {}=
 \begin{cases}
  0 & 2\mid AB,\\
  1/(AB)& 2\nmid AB .
 \end{cases}
$$

In the even case translate by $1/2$. In the odd case divide into
$2AB$ equal intervals indexed by $h=0,\ldots,2AB-1$. The sign is
$(-1)^{(h\bmod A)+(h\bmod B)}$, so the Chinese remainder theorem
gives the mean. For several floors the correlations multiply and
remain nonnegative. Both marginals are uniform, so joint odd
probability is at least $1/4$. Pass to subsequences for the resonance
exponent as in JVR.20 and integrate, ignoring arbitrarily small
neighborhoods of the finitely many breakpoints above $v$. The
progression itself costs a factor of two.

In the first case choose any $s>\gamma$ below one. When $P$ is
sparse above $i^s$, designate $b$ and otherwise designate $a$,
choosing the side opposite the smaller tail in E3.83. Then almost
all eligible weight above $i^s$ is on the designated side. Changing
the cutoff from $m^s$ to $n^s$ costs $o(1)$ since $m/n$ stays bounded.
Their common weight is at least
$(1-s)/2+(1-s)/8-o(1)$ from the two progressions. Comparing with
$r/4$ and taking $s\downarrow\gamma$ gives the first result.
In the pairing case designate $a$ at both indices. By E3.83 we
may use any $u>\tau$ below one instead of $s$ for the odd-valuation
progression. Thus $r/4\ge(1-s)/2+(1-u)/8$. Letting both cutoffs
decrease gives the second result. The strict thresholds follow
by solving the two inequalities against one.

### E3.85 Square-root exponent outside a logarithmic exceptional set

**Plain statement:** For each fixed $0<\tau<1/2$, the number of Brown
indices through $X$ with $l\le n^\tau$ is $O_\tau(\log X)$.
Outside this set the pairing has rank greater than $2n^\tau$ and,
under FS1 and FS7, the two-primary Tate–Shafarevich group of $C_m$
contains an orthogonal elementary summand of dimension greater than
$2n^\tau$. For clusters of a fixed number $k\ge1$ of distinct low-rank
indices with minimum tending to infinity and largest to smallest ratio
tending to one, $(1-\gamma)/2\le2^{-k}$.

**Proof idea:** E3.83 forces the fixed progression $1\bmod4$ high in
the prime range onto a single neighbor, up to negligible weight.
The centered projection inequality counts these indices. The
higher-product sign bound also limits the size of one close cluster.

**Proof.** Take any fixed $\gamma<s<1$ and the single progression
$1\bmod4$. All these primes are eligible even at even valuations.
At a low-rank index orient the signs to be positive on the side
opposite the smaller tail in E3.83. Then the signed band average
with the weights of [B8.105](B-band-bias.md) is $q-o(1)$ for
$q=(1-s)/2$. The error is uniform over this family by the
subsequence argument of E3.83. With $\beta=1$ the projection
parameter is $z=(1-s)/(1+s)>0$. Cover by intervals of ratio
$1+z/2$. This gives the logarithmic count. Apply B8.107 and
let $s\downarrow\gamma$ for the last bound. For the other indices
take the invertible minor in E3.79 of size $l$ and split off the
resulting $2l$-dimensional nondegenerate subspace.

This does not assert a relative density. Every Brown index might
belong to a set of size $O(\log X)$, and the constants depend on
$\tau$. There is no assertion at $\tau=1/2$.

### E3.86 A sparse squarefree part on a specified side

**Plain statement:** At Brown indices suppose the number of odd
prime factors of odd valuation in one specified neighbor is at most
$n^{v+o(1)}$. If that neighbor is $a$ and $0\le v<1$, then
$t\sim(\log2)n/(2\log n)$. If it is $b$ and $0\le v<1/2$, then
for each $\epsilon>0$ the regular rank eventually satisfies

$$
j\ge n^{(1-2v)/(2-2v)-\epsilon}.
$$

**Proof idea:** When $a$ has few odd valuations, the exceptional
primes counted in FS6 almost all lie in $b$. When $b$ has few, its
balance requires it to contain almost all the even-valuation weight
apart from a controlled loss. This forces regular upper primes far
enough up the range for amplification.

**Proof.** In the first case subtract at most $n^{v+o(1)}$ primes
from [E3.71](E-selmer-growth.md) at $3\bmod4$. In the second,
the odd-valuation primes in $b$ have weight at most $v/2+o(1)$.
Indeed above $n^{v+\delta}$ their weight is negligible for fixed
$\delta>0$ with $v+\delta<1$, and below that point all odd
valuations together cost $(v+\delta)/2+o(1)$ by B8.23.
Let $\delta\downarrow0$. Even valuations have total weight
$1/2+o(1)$, so those assigned to $a$ cost at most $v/2+o(1)$
by balance, ignoring two at cost $o(1)$.

For any $0<y<1-2v$ the even-valuation primes $1\bmod4$ above
$n^y$ have weight $(1-y)/4+o(1)>v/2$ with a fixed margin. Thus
the regular upper columns have positive weight there. The lower
rows have positive weight above $n^x$ for every fixed $v<x<1$,
by the odd valuations. As in E3.78 these two bands give
$j\gg n^\lambda\log n$ for each fixed $0<\lambda<xy/(x+y)$.
Take $x,y$ sufficiently close to $1,1-2v$ respectively. This
includes $v=0$, in particular an upper square. In either case
E3.80 transfers the corresponding lower bound to the pairing.
