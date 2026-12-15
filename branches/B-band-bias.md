# Counting by the bias of an entire prime band

A Brown index $i\ge4$ gives a coprime split $i!/4=D_iE_i$ with
$|D_i-E_i|=1$. At each prime $p\le i$, give the whole prime power
sign $-1$ on $D_i$ and $+1$ on $E_i$. Call the sign $\sigma_i(p)$.
We can interchange the two factors for each index separately.
These AI-written arguments use the actual consecutive factors.
There is no assumption about the number of Brown indices.

### B8.105 A centered projection bounds the number of biased rows

**Plain statement:** For $0<s<1$, let $U_i$ be the primes in
$(i^s,i]$ in a fixed nonempty set of reduced progressions of
relative size $f$ for one fixed modulus. Put $q=f(1-s)$.
Fix $0<\beta\le1$. Count the Brown indices where, after orientation,

$$
\sum_{p\in U_i}\frac{\log p}{p\log i}\sigma_i(p)
       \ge\beta q-o(1).                                      \tag{1}
$$

With $z=\beta^2 q/(1-q)$ and $0<c<\min(1,z)$, every sufficiently late
$[N,(1+c)N]$ contains at most $\lfloor(1-c)/(z-c)\rfloor$ of them.

**Proof idea:** Every row is balanced, and different rows have
small correlation in a short multiplicative interval. Project them on
the band indicator minus its mean. A common positive projection gives
a lower bound on the squared length of their sum, while the correlations
give an upper bound.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.projection_bound`](../lean/drafts/BandProjection.lean) — Finite weighted inequality for any family of real rows and a common test vector.

**Proof.** Throughout, errors in selection criteria such as (1) use a
fixed vanishing envelope. Put $L=\log N$ and give each prime through
$N$ mass $w_p=\log p/(pL)$. Write $\langle x,y\rangle=\sum w_p x_p y_p$
and use $1$ for the constant function. Uniformly in prime subsets and
all indices $i$ in the interval, this weight differs from the sum of
the corresponding factorial block weights $v_p(i!/4)\log p/(iL)$ by
$O(1/L)$. The proof is the floor estimate in
[B8.101](B-support-spacing.md). The primes between $N$ and $i$ also
cost $O(1/L)$, as does shifting the lower cutoff by a bounded factor,
by the prime number theorem. Thus

$$
\langle 1,1\rangle=1+O(1/L),\quad
 \langle 1,\sigma_i\rangle=O(1/L),\quad
 \langle 1,1_{U_N}\rangle=q+o(1).
$$

The second estimate uses $\log D_i,\log E_i=\tfrac12\log(i!/4)+O(1)$.
The third follows from [B8.23](B-modular.md) with one valuation class.

For distinct $i,j$ the product of the prime powers in $N!/4$ on which
the signs agree divides a nonzero difference of signed roots by
[C5.20](../ai/C5.20.md). Its logarithm is at most
$(1+c)NL/2+O(N)$. Subtracting the disagreement mass gives
$\langle\sigma_i,\sigma_j\rangle\le c+O(1/L)$.
Put $F=1_{U_N}-q$ and $V=\sum_i\sigma_i$ over the $k$ counted rows.
Then $\Vert F\Vert^2=q(1-q)+o(1)$ and each projection is at least
$\beta q-o(1)$. For $k>0$, Cauchy–Schwarz gives

$$
k^2(z-o(1))\le\Vert V\Vert^2
   \le k(1+O(1/L))+k(k-1)(c+O(1/L)).
$$

The errors before multiplication are uniform in the rows. Division
by $k$ gives the asserted eventual integer bound, including zero when
$z>1$. This refines the aligned-coordinate argument of
[C5.21](C-brown-index-count-reviewed.md) by using a centered vector.

### B8.106 Logarithmic counts for any fixed sublinear exponent

**Plain statement:** Use a fixed selector of joint cells as in
[B8.76](B-valuation-support.md). Suppose that within some nonempty
union of prime progressions it selects a fraction $\delta>1/2$ of the
cells, with each progression and valuation residue counted equally.
For any fixed $0\le s<1$, the number of Brown indices through $X$
with at most $i^{s+o(1)}$ selected primes on **either** neighbor
is $O(\log X)$.

**Proof idea:** Use the band above $i^s$ in the indicated progressions.
The selected primes on the sparse side have negligible weight there.
The other side therefore receives strictly more than half of the band.
Apply B8.105 and cover the integers by multiplicative intervals.

**Proof.** For $s>0$ take $U_i,f,q$ as in B8.105, orienting the sparse
side as $D_i$. By B8.23 the selected mass there is $\delta q+o(1)$.
Above $i^{s+\epsilon}$ the sparse side's selected mass is at most
$i^{-\epsilon+o(1)}$ for every fixed $0<\epsilon<1-s$. The intermediate
band has mass at most $\epsilon+o(1)$. Let $\epsilon$ decrease to zero.
Thus (1) holds with $\beta=2\delta-1$. For any allowed $c$, the upper
limit of the count divided by $\log X$ is at most

$$
\frac{\lfloor(1-c)/(z-c)\rfloor}{\log(1+c)}.
$$

Indeed, take the base of each next interval to be the first integer
after the last interval. For $s=0$ enlarge $s$ to any fixed positive
exponent below one. This proves the bound with no moving-index
equidistribution input.

For selector (S) of the manuscript, use the three classes $3,5,7\bmod8$.
Then $f=\delta=3/4$, $q=3(1-s)/4$, and
$z=3(1-s)/(4+12s)$. This gives a logarithmic count even for
$11/27\le s<1$, where [B8.103](B-support-spacing.md) gives no
multiplicative gap. For a selector supported on just one progression
it suffices that the valuation residues there have a strict majority.
Selection of odd valuations alone has $\delta=1/2$ and is outside this
argument.

### B8.107 The local constraint from all sign products

**Plain statement:** Take clusters of a fixed number $k\ge1$ of distinct
counted indices of B8.105, with the smallest index tending to infinity
and the largest to smallest ratio tending to one. Then

$$
q\le\exp(-kI(\beta)),\qquad
 I(\beta)=\tfrac12\big[(1+\beta)\log(1+\beta)
                     +(1-\beta)\log(1-\beta)\big],
$$

where $0\log0=0$. In particular a common band almost entirely on one
side must have $q\le2^{-k}$.

**Proof idea:** In such a cluster the weighted joint sign distribution
tends to the uniform distribution on the binary cube. Exponentiate
the sum of the signs on the band and apply Jensen's inequality.
The uniform cube gives the full exponential moment, and optimization
gives the bound.

**Proof.** Take $N$ to be the least of the indices. For one or two
rows all nonconstant product averages tend to zero by balance and
the pair bound, reversing one orientation for the lower bound.
For every larger fixed subset use
[C10.5](C-signs-and-approximation.md) with
$\log(8\max_i i!/N!)=o(\log(N!/4))$. Reversing any rows preserves
the absolute bound. Changing the factorial measure to $w_p$ again
costs $O(1/L)$. Expanding products of $(1\pm\sigma_i)/2$ shows that
each fixed sign pattern has mass $2^{-k}+o(1)$.
For fixed $t>0$, the band contribution to the exponential moment
of $V$ is at least $(q+o(1))\exp(t(k\beta-o(1)))$, by (1) and Jensen.
The total tends to $(\cosh t)^k$. Minimize
$\log\cosh t-\beta t$ at $t=\tfrac12\log((1+\beta)/(1-\beta))$
when $\beta<1$, and take $t\to\infty$ after the limit for $\beta=1$.
This conclusion is for fixed $k$. It supplies no growing-order
asymptotic for the sign distribution.

### B8.108 Approaching linear support

**Plain statement:** In B8.106 let $H(t)$ be nondecreasing, tending to
infinity and eventually at most $(1-\eta)t$ for some fixed $\eta>0$.
Replace the count threshold by $i\exp(-H(\log i))/\log i$. The count
of qualifying indices through $X$ is

$$
O\left(1+\sum_{j=j_0}^{\lceil\log X\rceil}(j/H(j))^2\right),
$$

with $j_0$ large enough. In particular $H(t)=t^\alpha$ gives
$O((\log X)^{3-2\alpha})$ for $0<\alpha<1$.

**Proof idea:** Allow the prime band to shrink in logarithmic weight.
The quantitative tail calculation controls its selected mass even
when that mass tends to zero. Use intervals short enough that the
correlation error stays below the squared projection. Each unit interval in
the logarithm requires a number of intervals comparable to the maximum count
per interval.

**Proof.** In $[e^j,e^{j+1}]$ put $h=H(j)$ and use the band
$(i e^{-h},i]$ in the same fixed progressions. Here $h\to\infty$.
In units of $\log p/p$ its total and selected masses are
$fh+O(1)$ and $f\delta h+O(1)$, uniformly. Indeed, apply
[B8.81](B-valuation-support.md) when $i e^{-h}$ is within its
cutoff range. For a higher cutoff use
[(6.15)](../docs/research/web-joint-valuation-residue-support.md)
through $\lfloor e^h\rfloor-1$ complete terminal bands. The one
partial band costs $O(1)$, and the centered harmonic sum (6.1)
is bounded after removing its logarithmic term. These estimates
are for factorial weights divided by $i$. Replacing them by
$\log p/p$ costs $O(1)$ as in B8.105. Each selected prime on the
sparse side in the band costs at most $e^h\log i/i$, so their
combined cost is at most one.

On an interval starting at $N$ in this range use $L=\log N$ and
the common band $(N e^{-h},N]$. The endpoint changes still cost
$O(1/L)$ after normalization. With $q=fh/L$ the projection of
each counted row on the band indicator is at least
$\beta q-O(1/L)$ and the squared norm of that indicator is
$q+O(1/L)$, where $\beta=2\delta-1$. Centering is unnecessary here.
Use relative interval length $c=\beta^2 q/4$. The pair estimate and
Cauchy–Schwarz give for $k$ counted rows

$$
k^2(\beta^2 q-o(q))\le k(1+O(1/L))+k(k-1)(c+O(1/L)).
$$

Thus $k=O(j/h)$. Start at $\lceil e^j\rceil$ and take the next base
to be $\lfloor(1+c)N\rfloor+1$. As $c\ge\beta^2 f h/(4(j+1))$,
at most $O(j/h)$ intervals, trimmed at the upper end, cover all
integers in $[e^j,e^{j+1}]$. Summing proves the claim. In
particular any prescribed $o(i/\log i)$ envelope gives a count
$o((\log X)^3)$ by choosing a sufficiently slow nondecreasing $H$.
For example if the envelope is $b_i i/\log i$ with $b_i\to0$
nonnegative, one may take
$H(t)=\min(t/2,-\log\sup_{i\ge e^t} b_i)$ eventually, interpreting
$-\log0=+\infty$. No effective onset is claimed.
