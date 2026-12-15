# What the Wilson valuation rows can detect

B3.81–99 are **AI proof candidates**. The authors' checks did not extend
the [separate review of B3.73–80](../docs/research/2026-12-13-wilson-smooth-density-review.md)
to these continuations. Every row below is provisional. The exact
statements, including secondary restrictions, are in the linked sections
and [claim index](../INDEX.md). There was no Lean build or human review.

**Precise reduction.** For a set of $k$ indices $j$ in $[N,N+H]$,
put $W_j=j!(j!+\sigma_j)$ with $\sigma_j\in\lbrace-1,1\rbrace$. The matrix
$V_{p,j}=v_p(W_j)$ has a column for each index. An integral left
inverse means that if $\prod_j W_j^{e_j}$ is a rational $h$-th power,
then $h$ divides every $e_j$, simultaneously for all $h\ge2$.
Equivalently the rows span $\mathbb Z^k$. A nontrivial quotient has a
nontrivial quotient of prime order, so it suffices to test all prime
moduli. Testing just 2 gives the weaker squareclass conclusion.

## Which primes do the work?

* For $p\le N$, the shifted factors are units. The actual rows record just
  factorial valuations. A prime $(N+H)/2<q\le N$ supplies the row of ones.
* At $N<p\le N+H$, the factorial-only row is a suffix of ones. The actual
  row can have extra entries before $p$. Write $V^+$ for $V$ with the
  factorial-only rows added. The new rows can change the answer.
* For $p>N+H$ only shifted factors contribute. At a typical start in a
  square-root block, the old rows alone are missing a positive fraction
  of the rank. This is one reason to study these exterior primes.

### Bad gaps and moving windows

[WG1–7, proof and parameters](../docs/research/2026-12-13-wilson-gap-rank.md).
An increment between two selected indices $i<j$ is an integer in $(i,j]$.
A gap is bad if no increment is divisible by a prime in $(H,N]$.
The typical-start conclusions use one exceptional set for all families
at each scale. Let $N\in[X,2X]$, $0<\epsilon<1/2$,
$s_0\to\infty$, $s_0\le s\le H$, $2\sqrt X\le H\le X^{1-\epsilon}$.
Here $s$ is a lower bound on spacing. Set $h=\lfloor\sqrt{s_0}\rfloor$,
$a=\log(1/(1-\epsilon/2))/8$ and
$R_X=(\log h)^{1/3}h^{-a/25}+(\log X)^{-1/50}$.

| Claim | Label | What the argument shows if correct |
|---|---|---|
| B3.81 | WG1 §2 | With $H<N$, $H^2>N+H$ and $q$ as above, each good gap gives a suffix by subtracting a multiple of the row of ones. For $b$ bad gaps a modular relation involves at most $2b$ indices. |
| B3.82 | WG2 §3 | For $s\to\infty$, $s\le N^{3/4}$, $H=\lfloor c\sqrt{sN}\rfloor$ and fixed $c>0$, bad increments occupy at most $1/3+o(1)$ of any fixed positive fraction of the block. The proof averages small-prime weights over shifts shorter than $s$. |
| B3.83 | WG3 §4 | **Ordinary abc** gives primitive rank at every late start for $s\to\infty$ through $N$, $0<c<\sqrt6$. A private prime must have valuation one. |
| B3.84 | WG4 §4 | **Ordinary abc** gives primitive rank for fixed $s$ at $c<\sqrt{10000/2211}$, or $c<\sqrt{40000/8669}$ at $s=1$. |
| B3.85 | WG5 §§5–6 | If $H^2\le L_XsX$ with $L_X\ge1$, square independence fails at most at $O_\epsilon(XR_XL_X)$ starts. This is useful for $R_XL_X=o(1)$. |
| B3.86 | WG6 §5 | **Ordinary abc** gives primitive rank with the B3.85 exceptional-set bound. |
| B3.87 | WG7 §5 | Without the width-ratio condition, $b\le\theta H/(s-h)$ except at $O_\epsilon(XR_X/\theta)$ starts. For $H/s\le M_X$ the exception bound for even one bad gap is $O_\epsilon(XR_XM_X)$. |

Only B3.83, B3.84 and B3.86 here require
[ordinary integer abc](../lean/Brocard/Geometry/AbcFiniteness.lean)
as defined by `Brocard.AbcBound`. None assumes a numerical constant.
For the averaging input see K. Matomäki and M. Radziwiłł (2016),
[Multiplicative functions in short intervals](https://doi.org/10.4007/annals.2016.183.3.6),
*Annals of Mathematics* 183, Theorem 1, pp. 1015–1016.

### The integral quotient

[WF1–5, proofs](../docs/research/2026-12-13-wilson-final.md).

| Claim | Label | What survives the reduction |
|---|---|---|
| B3.88 | WF1 §2 | For $\sqrt N\le H\le N^{1-\delta}$, fixed $\delta>0$, a bad run has length at most $(1+o_\delta(1))H/\log(N/H)$. |
| B3.89 | WF2 §3 | Let $F(H)$ be the least length forcing a prime factor above $H$ in runs above $H$. If $2H<N$, halve the even terms in any $2F(H)$ increments. Doubling the witness gives a composite with an old prime above $H$. |
| B3.90 | WF3 §4 | At every late start, $H\le N^{18/19}/2$ and $s\ge4\sqrt N(\log N)^{1.39}$ suffice for primitive rank. The argument doubles an integer with a large prime factor. |
| B3.91 | WF4 §5 | Under B3.81, take successive column differences and clear good coordinates by unit rows. The old-prime quotient equals the integral quotient on bad coordinates from the valuations at primes through $H$ of the gap products. |
| B3.92 | WF5 §6 | Retaining only primes above both $H/2$ and $\sqrt{N+H}$ in that last matrix gives a graph. A connected component contributes zero if anchored, $\mathbb Z$ if unanchored and bipartite, and $\mathbb Z/2$ otherwise. Further rows can kill these classes. |

The external input for B3.90 is J. Merikoski (2021),
[Large prime factors on short intervals](https://doi.org/10.1017/S0305004119000306),
*Math. Proc. Cambridge Philos. Soc.* 170, [Theorem 1](https://arxiv.org/pdf/1805.05123#page=2).
The survey cited for comparison in WF2 is A. Hildebrand and G. Tenenbaum
(1993), [Integers without large prime factors](https://www.numdam.org/article/JTNB_1993__5_2_411_0.pdf#page=57),
*JTNB* 5, §7, p. 466.

### Returning from the extra rows

[WA1–7, final handoff](../docs/research/2026-12-13-wilson-power-rank.md).

| Claim | Label | Scope |
|---|---|---|
| B3.93 | WA1 §2 | The binomial expansion uses two simultaneous power identities. For the data in (2), centering the first exponent controls the first omitted term and gives $F<L^m\ell^{m+v_\ell(m!)}$. |
| B3.94 | WA2 §3 | First obtain a nonzero minor mod 2. Its size then bounds any exceptional prime. The finite inequality (9) gives primitive $V^+$, including eventually $H\le c\sqrt N$ for each $0<c<1$. |
| B3.95 | WA3 §4 | For $V^+$ the growing-spacing constant is $\sqrt3$. The fixed-spacing constants are in (14). This makes no inference about missing rows in $V$. |
| B3.96 | WA4 §5 | Primitive $V^+$ with the B3.85 exceptional bound, without abc. |
| B3.97 | WA5 §6 | If $V^+$ is primitive, $H<N$ and $q$ exists, the actual quotient is generated by suffixes for gaps containing internal primes but no uncontaminated one. This bounds generators even for a quotient of infinite order. |
| B3.98 | WA6 §7 | For the actual signs $\sigma_j=-(-1)^j$, primitive rank holds through $(1-\eta)\log N/\log\log N$ at every late start, fixed $0<\eta<1$. For $1\le T=o(X^{1/3})$, simultaneous widths through $T$ cost at most $O(T^3\log(T+2)/\log X)$ exceptional starts. |
| B3.99 | WA7 §8 | For all consecutive indices, $H=\lfloor cN^\beta\rfloor$, $1/2\le\beta<1$, $c>0$ and $c>1$ at $1/2$, rank over every field using only $p\le N$ is $(-\log\beta+o(1))H$ at almost all starts. A remaining $o(H)$ deficit could still be positive. |

**Why the signs matter in B3.98.** For $j<p$ put $d=p-j$.
Wilson gives $j!\equiv(-1)^d/((d-1)!)\pmod p$, and the prescribed
sign equals $(-1)^d$ for odd $p$. Contamination is equivalent to
$p\mid(d-1)!+1$. This is a positive integer, so its prime divisors
can be counted by its size. With arbitrary signs the comparison integer
can be zero. Even actual primitive rank does not locate the first
witness prime for any particular Brown candidate.
