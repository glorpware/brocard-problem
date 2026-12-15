# How many large primes the squarefree parts need

**Precise link.** For $ab=n!/4$ a coprime split, require at every odd prime $p$ of odd factorial valuation that $(b/p)=1$ when $p\mid a$ and $(-a/p)=1$ when $p\mid b$. A Brown root gives such a split by $a=(m-1)/2$, $b=(m+1)/2$. The [complete proof](../docs/research/2026-12-11-prime-profile.md) strengthens A5.20–23. No abc or zero hypothesis enters. Write $L=\log n$, $M=\log L$, $N=\log M$, with subscripts denoting the base of a logarithm. Set

$$
P_\ast(n)=M/(4\log 2)-\tfrac12\log_2 M+\log_2 N .
$$

As in the proof, take fixed $0<c<1/(2\log 2)$ and $0<\eta<\min(1/100,1-2c\log 2)$. For a primitive nonprincipal quadratic character $\chi$ of conductor $q\le n^{cM}$ with all prime factors through $n$, put

$$
I_n(\chi)=\sum_{p\ \mathrm{odd},\ v_p(n!)\ \mathrm{odd},\ \chi(p)=-1}
                 \frac{\log p}p.
$$

Write $p_i$ for the odd primes dividing $q$ in decreasing order, padded with ones. At a parameter $\beta$ the required inequalities are

$$
p_{k+2}>n^{1-10\beta 2^k}\qquad
 (0\le k\le\lfloor\log_2(\eta/(100\beta))\rfloor).
$$

Use $\beta_\ast=C_0 \sqrt M L^{-1/4}/N$ for a sufficiently large absolute $C_0$, $\beta_\ast\le\beta\le1/M$ and $\delta=\beta/10^5$.

### A5.24 Controlling translations on the digit scale

**Plain statement:** For the positive measure $B$ and interval $J$ of [§§2–3](../docs/research/2026-12-11-prime-profile.md), one has $B(J-v)\le\exp(C\sqrt{M\log(32v/\delta)})(B(J)+\delta)$ for $\delta\le v\le M\delta$, with absolute $C$. For general nonnegative jump densities the exponent cannot be reduced to $o(\sqrt M)$ for $v=16\delta$ at $\beta_\ast$.

**Proof idea:** Partition the larger jumps into cells of width $2v$. In each variable move a quantile to reduce the remaining displacement, with a bound on the measure of the image. Integrating from the last variable backwards controls the total distortion. The exceptional points have too little nearby mass, which a covering estimate controls. Marking one jump restores a factor of the interval width in the cost. The example in §8 restricts the small jumps to thin periodic intervals and locates a second band to distinguish the two translates.

### A5.25 Moving a long convolution by one

**Plain statement:** Let $F$ be a convolution of $d\ge1$ measurable functions supported on $[0,1]$ with values in $[0,1]$. There is an absolute $C$ and a decomposition $F=G+D$ into nonnegative measures such that shifting $G$ to the right by one gives at most $e^{Cd} F$, and $D$ has mass at most $(C\log(d+1)/d)^d$.

**Proof idea:** Discard tuples with too few coordinates having enough density to their right on every relevant initial interval. For the other tuples, grow sets of attainable increments by convolution, using a circle sumset estimate proved by polynomial interpolation. Two groups of coordinates provide a lower bound for the density of increments summing to one. Integrate over those increments and change variables. The cost of this change is at most exponential in $d$. For bounded $d$ the entire measure may be discarded by enlarging $C$.

### A5.26 A lower bound for failed tests

**Plain statement:** If any required prime inequality at $\beta$ fails, then $I_n(\chi)\ge L\delta\exp(-C\sqrt{M\log M})$ for absolute $C$ and all sufficiently large $n$ depending on $c,\eta$. In particular for fixed $0<c'<1/(4\log2)$ and $q\le n^{c'M}$ one has $I_n(\chi)\gg_{c'} L^{1-c'\log 2}\exp(-C\sqrt{M\log M})$.

**Proof idea:** A failure permits the twisted interval estimate of A5.20 at the smaller scale. A signed convolution over primes is then small on intervals near one, while a positive comparison measure has substantial mass there if the failed tests have little weight. A7.13 controls the parity terms above its cutoff. A5.24 handles translations caused by the untested small primes. Applying A5.25 in groups of about $\sqrt{M\log M}$ factors controls the larger translations caused by failed tests. The resulting bounds contradict the required positive mass. Summing the prime inequalities yields the conductor-only consequence.

### A5.27 Both sides of every passing split

**Plain statement:** For every passing split and all sufficiently large $n$, each of $d=\operatorname{sf}(a)$ and $d=\operatorname{sf}(b)>1$ satisfies $\log_n d\ge P_\ast(n)-O(1)$, even after removing a factor of two. For fixed $0<c'<c$, if the odd part is at most $n^{c'M}$, its primes satisfy the required inequalities at $\beta_\ast$, giving at least $2+\lfloor\log_2(t/(10\beta_\ast))\rfloor$ primes above $n^{1-t}$ for $10\beta_\ast\le t\le\eta/10$.

**Proof idea:** Use the characters of the signed squareclasses $-\operatorname{sf}(a)$ and $\operatorname{sf}(b)$, retaining the dyadic factor when computing them. At each tested prime they vanish or equal one, so A5.26 forces all the inequalities in its range. Sum the geometric losses in the exponents and absorb the absolute constants. Outside the range, choose $c'$ above $1/(4\log2)$ to obtain the size bound directly. A square upper neighbor gives a principal character and is expressly excluded from the upper-side argument.

### A5.28 Distances and the two factors of a fundamental trace

**Plain statement:** For two distinct upper squarefree parts $k,l$ from passing splits, both $\operatorname{sf}(kl)$ and $\operatorname{sf}(n!)/\operatorname{sf}(kl)$ satisfy A5.27. For every sufficiently large $n$ the same conclusion holds for both $\operatorname{sf}(T+2)$ and $\operatorname{sf}(T-2)$, where $T$ is the trace of the generator greater than one of the totally positive units in $\mathbb Q(\sqrt{\operatorname{sf}(n!)})$.

**Proof idea:** Multiplying two admissible assignments of odd-valuation primes modulo squares gives another one by A5.15. The opposite support gives its lower squarefree part. For the trace use A6.92 to obtain two nonprincipal signed characters with no inert mass. Apply A5.26 and the same prime count separately to each. This last assertion needs no Brown solution.

## Locating disagreements

[Local estimates](../docs/research/2026-12-11-localized-cores.md) and [the exact sign calculation](../docs/research/2026-12-11-noisy-rows.md). In this section one may take $\beta\le\beta^\dagger(c,\eta)$ for a sufficiently small fixed upper endpoint.

### A5.29 A band of failing primes at the conductor scale

**Plain statement:** There are absolute positive constants $C_1,C_2,c_2$ such that if $T=\log_n q\le P_\ast(n)-C_1$ then the contribution to $I_n(\chi)$ from primes in the band

$$
n^{c_2 2^{-T}\log(T+2)/\sqrt{T+1}}\le p\le n^{1-c_2 2^{-T}}
$$

is at least $L\thinspace2^{-T}\exp(-C_2\sqrt{(T+1)\log(T+2)})$ for all sufficiently large $n$. The only conductor condition here apart from the size bound is that all its prime factors are at most $n$.

**Proof idea:** Replace the sieve in A5.26 by a product of truncated inclusion-exclusion sums on disjoint bands. Even truncation gives a majorant whose error retains the product of the local densities. This allows $\log(1/\delta)$ to take the place of $M$ in the translation estimates. Those estimates only need inert mass on the indicated band. Choose $\beta$ a small constant times $2^{-T}$ to guarantee a failed profile inequality.

### A5.30 Comparing two arbitrary squarefree labels

**Plain statement:** Put $D_F=\operatorname{sf}(n!)$ and let $k,l$ be distinct positive divisors. At odd $p\mid D_F$ the output for $k$ is $(k/p)$ if $p\nmid k$ and $(-(D_F/k)/p)$ otherwise. On any prime interval, the total $(\log p)/p$ weight of differing outputs is exactly the sum of the two inert masses restricted to that interval for the signed classes $h=\operatorname{sf}(kl)$ and $-D_F/h$.

**Proof idea:** Cancel the common factor of $k,l$ and keep the sign in the case where just one is divisible by $p$. At every tested prime exactly one character vanishes and the other is the product of the two signs. This also covers $h=2$ and $h=D_F$. Hence disagreement weight below $L(\beta_\ast/10^5)\exp(-C\sqrt{M\log M})$ for a sufficiently large $C$ forces the size and support conclusions of A5.27 on both $h$ and $D_F/h$. Either small conductor in A5.29 forces disagreements in its indicated band.
