# Prescribed depths on individual Pell equations

Let $a,b=a+1$ be positive $n$-smooth integers with $n\ge4$. Write $4ab=D s^2$, with $D$ squarefree. Then $D>1$ because $a^2<a(a+1)<(a+1)^2$. Set $X=2a+1$. The equation $X^2-Ds^2=1$ places $X+s\sqrt D$ in the positive norm-one units of $\mathbb Z[\sqrt D]$. Write $\varepsilon=x+y\sqrt D$ for the least one with $x,y>0$, and $x_j+y_j\sqrt D=\varepsilon^j$. The units under study have $X=x_k$ and $s=y_k$ for a unique positive index $k$. All logarithms are natural.

### T1.8 One Pell power decides existence at a given squarefree kernel

**Plain statement:** For $p=2,3$ set $w_p=\lceil(v_p(n!)-v_p(D))/2\rceil$. Write $t_{p^w}$ for the least positive index $j$ for which $p^w\mid y_j$, with $t_1=1$, and set $J=\operatorname{lcm}(t_{2^{w_2}},t_{3^{w_3}})$. A consecutive $n$-smooth pair with kernel $D$ and $v_p(4ab)\ge v_p(n!)$ at both primes exists if and only if $D y_J$ is $n$-smooth. The index $J$ has no prime divisors other than 2 and 3. If $J>\max(12,\lfloor(n+1)/2\rfloor)$, the entire field can be discarded. For the single 2-depth condition take $J=t_{2^{w_2}}$.

**Proof idea:** For each $p$ the scalar powers modulo $p^w$ form a subgroup of the cyclic unit image, so $p^w\mid y_k$ exactly when $t_{p^w}\mid k$. Whenever $J\mid k$, expanding $(x_J+y_J\sqrt D)^{k/J}$ gives $y_J\mid y_k$. Conversely $w_2\ge1$, so $y_J$ is even and $x_J$ odd. Then $(x_J-1)/2,(x_J+1)/2$ gives the required pair. For $r_p=t_p$ and $b_p=v_p(y_{r_p})$, the elementary lifting formula gives $t_{p^w}=r_p p^{(w-b_p) _ +}$ for $w>0$. Here $r_2\in\lbrace1,2\rbrace$ and $r_3\in\lbrace1,2,3\rbrace$. Finally, the Størmer–Lehmer primitive-divisor bound in the squarefree Pell model gives $k\le\max(12,(p_{\max}+1)/2)$, where $p_{\max}\le n$ bounds the primes of $D y_k$. Thus the index bound is uniform even with no upper constraint on the size of the pair. [Lifting proof](A-pell-order-witnesses.md) · [Najman, *Large strings of consecutive smooth integers*, §2](https://web.math.pmf.unizg.hr/~fnajman/cs.pdf#page=2) · [D. H. Lehmer, *On a problem of Størmer*, Illinois J. Math. 8 (1964)](https://doi.org/10.1215/ijm/1256067456). Both are leads for the index cap: neither was opened in the referee pass of 2026-12-09, which took the cap $\max(12,(p_{\max}+1)/2)$ as stated here.

A standalone Lean file checks the reduction to one index, taking the scalar divisibility conditions as hypotheses; it compiles standalone with `lake env lean` (Lean 4.24.0, pinned Mathlib, 2026-12-09) and is not part of the build or the axiom audit. [Lean source](../lean/SmoothPellDepths.lean)

### T1.9 What a single local depth forces in the fundamental unit

**Plain statement:** At a pair satisfying the $p$-depth condition for $p\in\lbrace2,3\rbrace$ one has $p^{w_p}\le kx$. For $n\ge12$ this implies

$$
\log\varepsilon\ge H_p(n):=\frac{\log p}{2(p-1)}n-\frac32\log n-\log p.
$$

Assume ordinary integer abc. At all sufficiently large $n$, any consecutive $n$-smooth pair carrying only the factorial 2-depth has index $k\le2$. The 3-depth alone gives $k\le3$. The two explicit bounds are conditional on [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) at $j=0$, the announced explicit rational abc inequality with exponent two and constant $K_0=2^M$, $M=2^{2^{90}}$; it has no published proof and this project assumes it. Under it, the 2-depth and $k\ge6$ force $n<9M$, and the 3-depth and $k\ge8$ force $n<4M$. The bounds hold uniformly as the squarefree kernel varies.

**Proof idea:** When $w_p=0$ the inequality is immediate. Otherwise $r_p\mid k$, and the lifting formula gives $v_p(y_k)=b_p+v_p(k/r_p)$. At rank one, $p^{b_p}\le y<x$. At rank two, $y_2=2xy$ with $p\nmid y$. For $p=2$ its 2-part is at most $2x$, and for $p=3$ its 3-part is at most $x$. At rank three, $p=3$, $3\nmid y$ and $y_3=(2x-1)(2x+1)y$. Only one of the two linear factors is divisible by 3. Hence $3^{b_3}\le2x+1\le3x$. In all cases $p^{b_p}/r_p\le x$. The required power is at most $p^{v_p(y_k)}\le kx$. Now $k\le n$ at $n\ge12$. Legendre's digit formula gives $v_p(n!)\ge n/(p-1)-1-\log n/\log p$. The lower bound for $\log \varepsilon$ follows.

Since $b=(x_k+1)/2>\varepsilon^k/4$, $\log b> kH_p(n)-\log4$ whenever $H_p(n)>0$. Qualitative abc implies $\limsup \log b/n\le1$ uniformly over $n$-smooth neighbours as $n\to\infty$, by the prime number theorem and then letting the abc exponent tend to one. The lower slopes $3\log2/2>1$ and $4\log3/4>1$ yield the two index restrictions. For the explicit statements E1.43 at $j=0$ gives $\log b\le M\log2+2(1.00000075)n$. At $n\ge2^{20}$, $(9\log n+6\log2+\log4)/n<0.00013$ and $(12\log n+8\log3+\log4)/n<0.00018$. The remaining lower slopes $3\log2-2.0000015-0.00013$ and $2\log3-2.0000015-0.00018$ exceed $\log2/9$ and $\log2/4$, respectively. Smaller $n$ satisfy the bounds directly. [Statement and source of E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) · [Global prime estimate, Platt–Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2)

### T1.10 All indices for the first million squarefree kernels

**Plain statement:** For $2\le D\le10^6$, the two prescribed depths admit just $n=4,5,6,7,8$ over the entire range $n\ge4$. The local order and index cap alone reject every such $D$ from $n=32$ onwards. At $n=31$, ten kernels pass that preliminary test. All fail the full smoothness requirement. With only the factorial 2-depth, the admissible indices are $4$ through $11$, together with $13,14,15$.

| $n$ | All lower neighbours with both depths and $D\le10^6$ |
|---:|---|
| 4 | 2, 3, 8 |
| 5 | 2, 3, 5, 8, 9, 15, 24, 80 |
| 6 | 8, 80 |
| 7 | 8, 27, 35, 63, 80, 224 |
| 8 | 63, 224 |

**Proof idea:** For all 607925 squarefree $D$ from 2 through $10^6$, the verifier finds the least integral unit by the continued fraction of $\sqrt D$, squaring the first norm-minus-one unit if that occurs at the period boundary. Its norm is checked exactly. Across the 950 different local profiles the greatest first vanishing depths are 21 at 2 and 13 at 3. The lifted orders test every $4\le n\le127$. For a second check on $32\le n\le127$, iterate the recurrence $y_{j+1}=2xy_j-y_{j-1}$ directly modulo the target powers, without using the local rank formula. For each $1\le k\le64$ it suffices to test $n=\max(32,2k-1)$, the first possible index at which the cap permits $k$. The required valuations are nondecreasing thereafter.

For smaller $n$ the verifier independently enumerates the squarefree products of allowed primes, compares the single least index against all admitted powers, strips the small primes and directly tests divisibility of $x_j^2-1$. The one-prime classification through $n=63$ is computed from its least admissible power; the independent complete 100-smooth catalogue gives the same set. For $64\le n\le127$, $w_2\ge31$ so $2^{w_2-21}\ge1024>n$. For $n\ge128$, $w_2\ge\lfloor n/4\rfloor$ and $2^{\lfloor n/4\rfloor-21}>n$ by checking $128$ – $131$ and advancing by four. This excludes every larger index under the single 2-depth already. [Verifier](../scripts/arithmetic/smooth_pell_depths.py) · [Independent finite catalogue](T-smooth-profiles.md)

### T1.11 A growing range of squarefree kernels is excluded unconditionally

**Plain statement:** Set

$$
B(n)=\max\left(10^6,20n,\left(\frac{(\log2)n}{4\log n}\right)^2\right).
$$

For $n\ge9$, every $n$-smooth pair with the two prescribed depths has $D>B(n)$. For $n\ge16$, the same result holds under the 2-depth alone. In particular every two-depth pair beyond 8 requires **at least two distinct primes above 3** in the squarefree kernel: if there were at most one, smoothness would give $D\le6n$. If $D=dqr$ with $d\mid6$ and primes $3<q<r$, then $qr>((\log2)n/(4\log n))^2/d$. This gives a search in which both moving prime factors have quantitative size requirements. In a genuine large Brown pair $D=\operatorname{sf}(n!)$ is already much larger; the exclusion concerns the wider consecutive-smooth-pair family.

**Proof idea:** Hua's explicit regulator estimate in Lehmer's Lemma 6, (21), gives $\log\varepsilon<(2+\log(4D))\sqrt D$ for the very same integer-coordinate unit. For $D\le20n$ and $n\ge50000$, its upper bound divided by $n$ is at most $(2+\log(80n))\sqrt{20/n}$, which decreases. At $50000$ it is below $0.3441$, while $H_2(n)/n>0.3462$ and increases. For smaller $n$, $20n\le10^6$. For the quadratic term in $B(n)$, if $n\ge128$ and $D\le((\log2)n/(4\log n))^2$, the regulator upper bound is at most $(\log2)n(1-\log\log n/\log n)/2$ because $2+2\log((\log2)/2)<0$. Relative to the leading term $(\log2)n/2$ this saves more than $2\log n$: indeed $(\log2)n\log\log n/(2\log^2n)>2$ at 128 and increases thereafter. Hence the upper bound is smaller than $H_2(n)$. For $n<128$ the proposed quadratic bound is below $10^6$. Limits at the remaining small indices are precisely those in the exhaustive calculation. [Lehmer, Lemma 6 (21)](https://doi.org/10.1215/ijm/1256067456) (a lead: Lemma 6 was not opened in the referee pass of 2026-12-09)

### T1.12 Under Dirichlet GRH the kernel scale uses a double logarithm

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 did not open Lamzouri, Li and Soundararajan's Theorem 1.5 (arXiv:1309.3595), which supplies the explicit bound for $L(1,\chi)$.

**Plain statement:** Suppose Dirichlet GRH holds, and let an $n$-smooth consecutive pair carry the prescribed 2-depth, $n\ge10^7$. With $h=\log\log(4n^2)$ and Euler's constant $\gamma$,

$$
\sqrt D\ \ge\ \frac{H_2(n)}{6e^\gamma(h-\log2+1/2+1/h)}.
$$

In particular along any such pairs with $n\to\infty$, $\liminf \sqrt D\thinspace\log\log n/n\ge(\log 2)/(12e^\gamma)$. The two-depth finiteness argument E1.25 needs an additional prime that the one-depth family need not supply.

**Proof idea:** The narrow class formula for the order of discriminant $4D$ gives $h^+(4D)\log\varepsilon=2\sqrt D L(1,\chi_{4D})$. Its only possibly imprimitive Euler factor, at 2, is at most $3/2$. Consequently $\log\varepsilon\le3\sqrt D L(1,\chi_\Delta)$, with $\Delta$ the fundamental discriminant, $D\le\Delta\le4D$. The unconditional quadratic bound above already implies $D>10^{10}$ at $n\ge10^7$. For $D\le n^2$ apply Lamzouri–Li–Soundararajan Theorem 1.5 to $\chi_\Delta$; the right hand side is increasing as a function of $\log\log\Delta$ in this range. For $D>n^2$ the displayed bound is immediate because $H_2(n)<n$ and the denominator exceeds one. [Order class formula and normalization](E-factorial-orders.md) · [Lamzouri, Li and Soundararajan, Theorem 1.5](https://arxiv.org/abs/1309.3595)
