# Binary rank at the limiting exponents

The primes in the two sets below may vary arbitrarily with $n$.
All logarithms are natural. Write

$$
L=\log n,\qquad l=\log L,\qquad w=\log l.
$$

For disjoint sets $P,Q$ of odd primes write

$$
r(P,Q)=\operatorname{rank} _ {\mathbb F_2}([q/p]) _ {p\in P,q\in Q},
 \qquad [q/p]=\tfrac12(1-(q/p)).
$$

Here $(q/p)$ is the Legendre symbol. We will use
[E3.116](E-quadratic-sieve.md) with the sign classes of
[E3.77](E-cross-residue-rank.md).

### E3.117 Two moving prime ranges

**Plain statement:** Fix $0<a\le1$ and $A>0$. Suppose
$a\le x,y\le1$, $L^{-A}\le\delta,\eta\le1$, and

$$
P\subset[1,n^x],\quad Q\subset[1,n^y],\qquad
 |P|\ge\delta n^x/L,\quad |Q|\ge\eta n^y/L.
$$

Set $t=xy/(x+y)$ and $d=\delta^{t/x}\eta^{t/y}$. Then uniformly
for all sufficiently large $n$,

$$
r(P,Q)\gg_{a,A} d\thinspace n^t\thinspace\frac{l^2}{L^3}. \tag{1}
$$

In particular two sets of size $\gg n/L$ through $n$ give
$r(P,Q)\gg\sqrt n\thinspace l^2/L^3$.

**Proof idea:** Choose the two product sizes to make their upper
bounds the same. The exact loss from counting subsets as unordered
rather than ordered is visible at this precision. At the chosen
length the two logarithmic terms in the sieve cost cancel against
the corresponding terms from those counts. A small constant factor
in the length leaves a positive margin.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.endpoint_rank`](../lean/drafts/EndpointRank.lean) — The prime-product bound with unequal density costs canceled, given both count estimates and the sieve.

**Proof.** Choose a small fixed $0<c<1$ below and put

$$
H=c\thinspace d\thinspace n^t\thinspace l^2/L^2,\qquad T=e^H,\qquad
 k=\lfloor H/(xL)\rfloor,\quad j=\lfloor H/(yL)\rfloor.
$$

As $a/2\le t\le1/2$, $x-t,y-t\ge a^2/2$ and
$L^{-A}\le d\le1$, these integers lie between one and the
respective cardinalities, uniformly for large $n$. Let
$\mathcal M,\mathcal T$ be the products of exactly $k,j$
distinct primes from the respective sets. They are all at most
$T$. The sign argument in the proof of E3.77 gives a set of
at least $|\mathcal M|/2^{r(P,Q)}$ rows agreeing on every
column. Use that row of signs as coefficients in (6) of E3.116,
with denominator indexing the rows. After dividing by
$|\mathcal T|$ and taking logarithms this gives

$$
r(P,Q)\log 2\ \ge\space
 \log|\mathcal M|+\log|\mathcal T|-H
 -\frac H{\log H}(2\log_2 H-2\log_3 H+O(1)).
 \tag{2}
$$

Since $\binom{b}{k}\ge(b/k)^k$ by comparing factors, we have

$$
\begin{aligned}
 \log|\mathcal M|
 &\ge k\left((x-t)L+2l-2w+\log\frac{x\delta}{c d}\right)\\
 &\ge H\left(1-\frac t x+
     \frac{2l-2w+\log(x\delta/(c d))}{xL}\right)-O(L).
 \end{aligned}
$$

The bracket in the first line is positive and $O(L)$, so the
last error includes flooring. Apply the same argument to
$\mathcal T$ with $y,\eta$. The leading terms sum to $H$
and the two density contributions cancel by the definition of
$d$. The excess over $H$ is at least

$$
\frac H{tL}(2l-2w+\log(a/c))-O(L).
$$

Finally $\log H=tL+O_A(l)$ for each fixed $c$ once $n$ is
large enough, so $\log_2 H=l+O_a(1)$ and
$\log_3 H=w+O_a(1/l)$. Therefore the last cost in (2) is
at most

$$
\frac H{tL}(2l-2w+C_0),
$$

where $C_0$ is independent of the fixed choice of $c$.
Indeed replacing $tL/\log H$ by one in the parenthesis
costs $O_{a,A}(l^2/L)=o(1)$, since eventually
$|\log c|\le l$. Choose $c$ so that $\log(a/c)>C_0+2$.
Then $L=o(H/L)$ and (2) gives (1).

### E3.118 Weight above two cutoffs

**Plain statement:** For any set $S$ of odd primes through $n$
and real $Z\ge1$ put

$$
W_S(Z)=\sum_{\substack{p\in S\cr p>Z}}v_p(n!)\log p.
$$

Suppose $n^a\le X,Y\le n$ with $a>0$ fixed and
$W_P(X),W_Q(Y)\ge b n$ for some fixed $b>0$.
For disjoint $P,Q$ through $n$ this implies

$$
r(P,Q)\gg_{a,b}
 \exp\left(\frac{\log X\log Y}{\log X+\log Y}\right)
 \frac{l^2}{L^3}. \tag{3}
$$

One may instead assume $|P|\ge b n/L$ and take $X=n$,
and likewise for $Q$ with $Y=n$.

**Proof idea:** A dyadic interval just above the cutoff gives
the target when it has positive density. If a later interval
supplies the weight, a smaller density suffices because the
scale in (1) is then larger. Summable density thresholds keep
both gains at once.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.dense_interval`](../lean/drafts/DenseInterval.lean) — The dyadic selection with summable density thresholds, including the reciprocal-square budget.

**Proof.** For $Z=X$ or $Y$ and its corresponding set $S$
use intervals $(2^j Z,\min(2^{j+1}Z,n)]$, $j\ge0$ with
$2^j Z<n$. Write $n^x$ for an interval's upper endpoint.
For primes there $v_p(n!)\log p\le n L/(p-1)\le4nL/n^x$.
As $\sum_{j\ge0}(1+j)^{-2}\le2$, some interval contains
at least $\delta n^x/L$ members of $S$, where
$\delta=\min(1,b/16)/(1+j)^2$. Otherwise the total weight
is at most $bn/2$. Its endpoint has
$xL\ge\log Z+j\log 2$. In the alternative count case use
the full set and $j=0$, $x=1$.

Do this on both sides with indices $j,k$, giving the data
$x,y,\delta,\eta$ in E3.117. As $j,k=O(L)$ the densities
are at least $L^{-3}$ eventually. In (1) we have
$d\ge\delta\eta$. On $[a,1]^2$ the partial derivatives of
$xy/(x+y)$ are at least $a^2/4$. Thus $n^t$ in (1) is at
least the exponential in (3) times $2^{a^2(j+k)/4}$. This
factor divided by $(1+j)^2(1+k)^2$ is bounded away from zero
for all $j,k\ge0$. Restriction to subsets cannot raise rank,
which proves the claim.
