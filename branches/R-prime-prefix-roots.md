# R3 — How many factorial primes are needed to exclude a square?

**Binary follow-up:** [R3.40–R3.43](R-binary-interval-certificates.md) retain
the zero-or-one assignment coordinates. A finite example succeeds even when
an actual short nonbinary vector prevents the all-vector test, and a signed
rounding refinement reaches the exact endpoint of its fixed prefix.

For $n\ge4$, put $N=n!/4$ and let $H$ be the greatest integer $x$ with $x(x+1)\le N$. A Brown index satisfies $H(H+1)=N$. For $2\le y\le n$ retain the full factorial powers at just the primes through $y$:

$$
M=M(n,y)=\prod_{p\le y}p^{v_p(N)},\qquad
r(n,y)=\min\lbrace a\ge1:M\mid a(a+1)\rbrace.
$$

The factors of $a(a+1)$ above $y$ are completely unrestricted. Denote by $Y(n)$ the least prime cutoff for which $r(n,y)>H$, if one exists. The earlier balanced-partition observation R4.4 identifies the same critical constant below at wider logarithmic gaps. Here the observable is an actual congruence root at the height of the unit gap. [Previous least-root and balanced-split models](R-unit-shift-models.md)

### R3.19 An exact exclusion certificate and a limit on short prefixes

**Plain statement:** $n$ is a nonsolution if and only if $Y(n)$ exists. A prefix of modulus $M>1$ with $k=\omega(M)$ cannot exclude $n$ unless both $M-1>H$ and $\lfloor M/k\rfloor>H$.

**Proof idea:** A positive root always exists, since $M-1$ is one. Adding prime blocks can only increase the least positive root. At the full modulus $N$, a root $a\le H$ implies $0<a(a+1)\le N$ and $N\mid a(a+1)$, hence equality. At a solution the same $a=H$ works at every prefix.

For the second bound, use the $0,1$ idempotents of the Chinese remainder theorem. If $k=1$ the first bound suffices. If $k\ge2$, choose a chain of $k$ subsets of the blocks, of sizes $0,1,\ldots,k-1$, each containing the preceding one. Represent each subset by its residue equal to 1 on that subset and 0 elsewhere. The $k$ distinct residues on a circle of circumference $M$ have some positive cyclic gap $d\le\lfloor M/k\rfloor$. The difference between two nested subsets is a nonempty proper subset. Thus one of $d,-d$ is $0$ modulo each block outside this subset and $1$ on each block inside. In particular $d\ne1$, since one entire block divides $d$. Either $d(d-1)$ or $d(d+1)$ is divisible by $M$, giving a positive root at most $d$.

### R3.20 The unconditional lower threshold and the ordinary abc upper scale

The unconditional prime-mass estimate in this section also gives the
[factor-support bounds R4.7–R4.8](R-factor-support.md). Those cardinality bounds
do not use the abc part of R3.20.

**Plain statement:** Put $c_\ast=e^{\gamma-1/2}=1.0802750286\ldots$. For any fixed $0<c<c_\ast$ the prefix $y=c\sqrt n$ eventually cannot certify exclusion, even at nonsolutions. Under ordinary integer abc, every fixed $\alpha>1/2$ gives a certificate using primes through $n^\alpha$ for all sufficiently large $n$ (stop at $n$ if necessary). In particular $\log Y(n)/\log n\to1/2$ under abc. Unconditionally, along any sequence where $Y(n)$ exists, $\liminf Y(n)/\sqrt n\ge c_\ast$.

**Proof idea:** Legendre's digit formula gives

$$
\log M=n\sum_{p\le y}\frac{\log p}{p-1}+O(\pi(y)\log n+\log4).
$$

Indeed the digit sum divided by $p-1$ is at most $1+\log n/\log p$ for each prime. The weighted prime-number theorem gives $\sum_{p\le y}\log p/(p-1)=\log y-\gamma+o(1)$. To identify the constant, add the convergent sum of $\log p/[p(p-1)]$ to the logarithmically weighted prime harmonic sum; its constant is $-\gamma-\sum_p\log p/[p(p-1)]$. Thus at $y=c\sqrt n$ and also at $y=n^\alpha$ for $0<\alpha<1$, the total floor error is $o(n)$. Stirling gives $\log(H+1)=\tfrac12n(\log n-1)+o(n)$. At $y=c\sqrt n$,

$$
\log\frac{M}{H+1}=n\log(c/c_\ast)+o(n).
$$

When $c<c_\ast$ the constructive root $M-1$ is below $H$ for all sufficiently large $n$. [Axler, equations (18)–(19) and the intervening Landau estimate](https://math.colgate.edu/~integers/y34/y34.pdf#page=5)

For the upper bound, put $S=M/\operatorname{rad}(M)$. If $M\mid B=a(a+1)$ then $S\mid B/\operatorname{rad}(B)$, so $\operatorname{rad}(B)\le B/S$. Write $b=a+1$. Ordinary abc applied to $1+a=b$ now gives

$$
S^{1+\varepsilon}<K_\varepsilon b^{1+2\varepsilon}.
$$

The radical costs only $\log\operatorname{rad}(M)\le y\log y=o(n)$ at $y=n^\alpha$, $0<\alpha<1$. If $a\le H$, compare the preceding inequality at $b\le H+1$. The left and right coefficients on $n\log n$ are $(1+\varepsilon)\alpha$ and $(1+2\varepsilon)/2$. For $1/2<\alpha<1$, first fix a small enough positive $\varepsilon$ to make the former larger, then let $n$ grow. For larger $\alpha$ use monotonicity. For any specified numerical $K_j$ at exponent $1+1/(j+1)$, the exact integer test $S^{j+2}\ge K_j^{j+1}(H+1)^{j+3}$ certifies exclusion as well; with the constants $K_j$ of E1.43 that exclusion is conditional on E1.43. [Statement and source of E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)

### R3.21 A sharp constant under a stronger error estimate

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 only skimmed it and did not open Robert, Stewart and Tenenbaum's Conjecture A.

**Plain statement:** Suppose the adjacent triples $1+a=b$ satisfy

$$
\log b\le\log R+o(\log R/\log\log R),\qquad R=\operatorname{rad}(ab).
$$

Then $Y(n)/\sqrt n\to c_\ast$. This uses a smaller error term than the ordinary abc argument. One sufficient additional hypothesis is the upper bound in Robert–Stewart–Tenenbaum's Conjecture A, which yields error $O(\sqrt{\log R/\log\log R})$. [Robert, Stewart and Tenenbaum, 2014, Conjecture A](https://doi.org/10.1112/blms/bdu069) · [Author's text, pp. 1–2](https://tenenb.perso.math.cnrs.fr/PPP/abc.pdf)

**Proof idea:** At $y=c\sqrt n$ choose $a=r(n,y)$; then $a\le M-1$. Here $R\ge\operatorname{rad}(M)\to\infty$ and $R\le M^2$, so the proposed error is $o(n)$, uniformly over these roots. Since $R\le ab/S$, the refined inequality gives $\log b\ge\log S-o(n)$. Also $\log\operatorname{rad}(M)=o(n)$. Thus $\log(b/(H+1))\ge n\log(c/c_\ast)-o(n)$, strictly positive eventually for any $c>c_\ast$. Together with R3.20 this proves the limit. Both asymptotics leave open the finite range required for classification.

**An at-most-one-prime delay.** Let $p_0$ be the first prime for which $M(n,p_0)-1>H$. R3.20's modulus estimate below and above $c_\ast$ gives $p_0\sim c_\ast\sqrt n$ unconditionally. By the prime number theorem the next prime $q$ also satisfies $q\sim c_\ast\sqrt n$. Under the upper bound of Robert–Stewart–Tenenbaum's Conjecture A, one has, eventually,

$$
Y(n)\in\lbrace p_0,q\rbrace.
$$

Indeed $\log M(n,q)=O(n\log n)$, so the stronger additive error $O(\sqrt{\log R/\log\log R})$ is $O(\sqrt n)$ for the least root at $q$. Also $\log\operatorname{rad}(M(n,q))\le\vartheta(q)=O(\sqrt n)$. The previous proof now gives $\log(r(n,q)+1)\ge\log M(n,q)-O(\sqrt n)$. The single additional block has

$$
\log\frac{M(n,q)}{M(n,p_0)}
=v_q(n!)\log q
\sim\frac{1}{2c_\ast}\sqrt n\log n,
$$

by Legendre's formula and $q\sim c_\ast\sqrt n$. This increment dominates the entire possible deficit, so $r(n,q)>H$. All prefixes before $p_0$ fail by construction. The limit under the weaker little $o$ error and the one-prime conclusion under the stronger error have different hypotheses.

**The first cutoff suffices with density one under the same refinement.** More precisely, only $O(X/\log X)$ indices $n\in[X,2X]$ can require the extra prime. If the first size-admissible cutoff fails, its least root satisfies $r(n,p_0)\le H$. The same refined estimate at $p_0$ gives

$$
0\le \log(M(n,p_0)/(H+1))=O(\sqrt X).
$$

The number of indices with this small a surplus is bounded unconditionally for any fixed implicit constant. Indeed $p_0\asymp\sqrt X$, and the Legendre error at that prime is $O(\pi(p_0)\log X)=O(\sqrt X)$. Stirling's error after the two leading terms is $O(\log X)$. With $A_p=\sum_{r\le p,\ r\ {\rm prime}}\log r/(r-1)$, this gives $\log n=2A_{p_0}+1+O(1/\sqrt X)$. Thus each possible $p_0$ can account for only $O(\sqrt X)$ integers in this interval, all within $O(\sqrt X)$ of $\exp(2A_{p_0}+1)$. There are $O(\sqrt X/\log X)$ possible primes. Multiplication gives the count, and summing dyadic intervals gives density zero for the delay.

### R3.22 Two independent exact prefix computations

**Plain statement:** For the 994 nonsolutions with $4\le n\le1000$, the first cutoff with $M-1>H$ already certifies exclusion at 912 indices. The next prime suffices at the other 82. With the additional chain bound of R3.19, these counts become 939 and 55. No prefix certifies at $4,5,7$. These are observed counts over this interval.

| $n$ | First prime with $M-1>H$ | First also clearing the chain bound | $Y(n)$ |
|---:|---:|---:|---:|
| 6 | 3 | 3 | 5 |
| 11 | 3 | 5 | 5 |
| 50 | 5 | 5 | 7 |
| 100 | 7 | 7 | 7 |
| 500 | 19 | 19 | 19 |
| 1000 | 29 | 29 | 29 |

**Proof idea:** One implementation uses Legendre's formula and lifts the two possible residues on each block. A second extracts the prime powers by division and solves $a=0\pmod u$, $a=-1\pmod{M/u}$ for every unitary divisor $u$ at each size-admissible cutoff, without using the chain bound to prune. An integer square root supplies $H$ only in the first implementation. The second compares products directly with $N$. Run `python scripts/arithmetic/prefix_root_cutoffs.py --limit 1000 --cross-check`; add `--rows` for each cutoff. [Reproduction script](../scripts/arithmetic/prefix_root_cutoffs.py)

### A practical proof target

At each $n\ge100001$, choose a short prefix and consider every proper split $uv=M$ with $u,v>1$ coprime. Its root is $a=u t$, where $t$ is the least positive residue of $-u^{-1}\pmod v$. Showing $t>H/u$ for every split, together with $M-1>H$, excludes that index. This states the missing assertion entirely in terms of modular inverses of specified factorial prime-power products. A uniform result at $y=C\sqrt n$ for one fixed $C>c_\ast$ meeting the verified range would suffice. More locally, at the next prime $q$ after the first size-admissible cutoff $p_0$, a bound $\log(M(n,q)/(r(n,q)+1))<v_q(n!)\log q$ suffices. The table tests precisely this one-prime scale, and R3.21 explains why the refined abc error predicts its eventual sufficiency. A proof must handle the unusually small inverses, which determine the least root. An estimate for a typical split cannot give that guarantee.

### R3.23 One short-vector certificate for an entire interval

**Plain statement:** There is no positive $a\le H(110000)$ such that $M(100001,599)\mid a(a+1)$. Therefore every one of the 10,000 indices $100001\le n\le110000$ is a nonsolution. The prefix contains 109 prime powers and divides every $n!/4$ on the interval. This certificate uses only integer arithmetic for verification. The interval adjoins P4's Lean-certified range and lies inside the published search range. [Verifier](../scripts/arithmetic/prefix_lattice_certificate.py) · [Integer basis](../docs/data/r3-prefix-basis-100001-110000.json)

**Proof idea:** Fix a prefix $M$, a height bound $H$, and $Q=H+1$. Choose an integer $T\ge2$ with $TQ\le M$. Write $M$ as the product of $d+1$ pairwise coprime prime-power blocks. Reserve the first block. For each of the remaining blocks let $e_i\in[0,M)$ be the CRT idempotent that is one on that block and zero on all others. Set $w_i$ to the nearest integer to $T e_i/M$.

Given a candidate $1\le a\le H$, the two integers $-a$ and $a+1$ give complementary $0,1$ residues on every block. Choose $x$ from these two to have residue zero on the reserved block. Then $|x|\le Q<M$ and

$$
x=\sum_{i=1}^d b_i e_i-kM
$$

for bits $b_i$, at least one nonzero, and some integer $k$. Since $|Tx/M|\le1$, rounding gives

$$
\left|\sum_i b_iw_i-kT\right|\le 1+d/2.
$$

Hence the full-rank integer lattice

$$
\mathcal L=\lbrace(u_1,\ldots,u_d,z):z\equiv\textstyle\sum_i u_iw_i\pmod T\rbrace
$$

contains a nonzero vector of squared norm at most $B=d+(1+\lfloor d/2\rfloor)^2$. This implication applies to every candidate.

The interval certificate sets $T=2^{1962}$, $d=108$ and $B=3133$. The supplied rows belong to $\mathcal L$. Their squared covolume is $T^2$, so they span the entire lattice, whose index in $\mathbb Z^{d+1}$ is $T$. If $D_i$ is the leading $i$-row Gram determinant of the basis and $D_0=1$, the squared Gram–Schmidt lengths are $D_i/D_{i-1}$. Any nonzero integer linear combination of the rows has squared norm at least their minimum: project onto the orthogonalized direction of the last row with a nonzero coefficient. Exact fraction-free elimination gives

$$
\min_i\left\lfloor D_i/D_{i-1}\right\rfloor=945511366>3133.
$$

This proves the stated uniform absence, a stronger assertion than checking the 10,000 factorials individually. The integer basis was obtained by LLL reduction of the rows $(\mathbf e_i,w_i)$ and $(0,\ldots,0,T)$. The verifier recomputes the factorial blocks, height, rounded weights, membership, covolume and every determinant ratio. LLL is needed only to discover a certificate. Run `python scripts/arithmetic/prefix_lattice_certificate.py`. The basis file has SHA-256 `0f872a3d15513380ea55d04cf630a45468086f91e8600027dff04575b27e08fb`. [Lenstra–Lenstra–Lovász, 1982](https://doi.org/10.1007/BF01457454) · [Bareiss, integer-preserving elimination](https://www.ams.org/mcom/1968-22-103/S0025-5718-1968-0226829-0/S0025-5718-1968-0226829-0.pdf)

To discover a certificate for another interval, use the optional generator with fpylll 0.6.4 and cysignals 1.13.1. fpylll is not an approved tool in this workspace: the command below downloads it and needs the owner's approval first, and without the package the generator stops with a message. Verifying the committed certificate needs only the standard library. It takes both endpoints, a prime cutoff and an optional scale, reduces the integer lattice, and writes an output basis only after independent exact verification succeeds. A larger cutoff may help an inconclusive search. The following command regenerates the archived example in a separate file without changing project dependencies. [Optional generator](../scripts/arithmetic/generate_prefix_lattice.py)

```sh
uv run --no-project --with fpylll==0.6.4 --with cysignals==1.13.1 \
  python scripts/arithmetic/generate_prefix_lattice.py --first 100001 --last 110000 \
  --prime-cutoff 599 --bits 1962 --output /tmp/brocard-prefix-basis.json
```

A uniform research target now concerns these explicit lattices. A lower bound for their shortest nonzero vector above the candidate budget would give an interval obstruction without enumerating sign masks. The covolume controls the product of all orthogonalized lengths. It alone cannot bound the smallest one. An inconclusive reduction admits integer coefficient vectors which need not correspond to a binary allocation or a factorial square.

**Independent checks of R3.23.** A second standard-library verifier computes the exact adjugate of the basis and checks its matrix product with the basis. If $v=zB\ne0$, choose a coordinate with $|z_i|\ge1$ in $v\operatorname{adj}(B)=(\det B)z$. Cauchy–Schwarz gives a squared-length lower bound of 89,950, again above 3,133. Independently, 13 primes above the interval give a negative quadratic character for every one of its 10,000 factorial indices. The adjugate computation certifies the stronger assertion about *all short roots*. The prime computation checks the factorial consequence. [Exact adjugate verifier](../scripts/arithmetic/prefix_lattice_dual.py) · [Independent factorial witnesses](../scripts/modular/prefix_interval_crosscheck.py)

### R3.24 The maximum interval a common modulus can cover

**Plain statement:** Fix $1<b<2$. A common prime-power prefix of $x!/4$ with primes through $x^\alpha$ eventually excludes all of $[x,\lfloor bx\rfloor]$ under ordinary abc if $b/2<\alpha<1$. For $0<\alpha<b/2$ such a prefix is unconditionally too small for this least-root certificate. No divisor of $x!/4$ greater than one can exclude the interval through $2x$ by this height comparison. The endpoint attainable by the full modulus, divided by $x$, tends to two under ordinary abc.

**Proof idea:** Put $u=\lfloor bx\rfloor$, use the height $H_u$ of $u!$, and construct $M=M(x,y)$ from the *first* factorial. It divides every later $k!/4$. A certificate is thus $r(x,y)>H_u$. The size computation in R3.20 gives, at $y=c x^{b/2}$,

$$
\log\frac{M}{H_u+1}=x\log(c/c_b)+o(x),\qquad
c_b=\exp\negthinspace\left(\gamma+\tfrac b2(\log b-1)\right).
$$

Indeed $\log(H_u+1)=(b/2)x(\log x+\log b-1)+o(x)$. The floor error in $\log M$ is $o(x)$ because $b<2$. When $c<c_b$ the root $M-1$ prevents exclusion. For $\alpha>b/2$ choose $\varepsilon>0$ with $(1+\varepsilon)\alpha>(1+2\varepsilon)b/2$ and apply R3.20's excess inequality to a hypothetical root $a\le H_u$. Its two sides have incompatible coefficients on $x\log x$. For $\alpha<b/2$ compare the heights directly.

For $x\ge4$ let $U(x)$ be the largest integer $u\ge4$ with $r(x,x)>H_u$, whenever this set is nonempty. The preceding result makes it nonempty for all sufficiently large $x$ under abc. At $u=2x$, write $N=x!/4$. Since $(2x)!\ge(x!)^2$, the positive integer $N-1$ satisfies $(N-1)N\le(2x)!/4$. Every prefix of modulus $M>1$ also has the positive root $M-1\le N-1$. Thus $U(x)<2x$ unconditionally whenever it exists. Taking $b$ up to two below proves $U(x)/x\to2$ under ordinary abc.

**Consequence for the dependency tree.** Even a sequence of individually perfect common-modulus interval certificates, each starting from its first factorial, cannot jump from $x$ past $2x-1$. Covering every index from 100001 to the endpoint $B-1$, $B=2^{2^{90}-88}$, of E1.22 (which is conditional on E1.43 at $j=0$), by such consecutive certificates would require at least $\lceil\log_2(B/100001)\rceil=2^{90}-104$ certificates. A uniform theorem about intervals would avoid listing them. Other kinds of certificate can have different limits. [Tree and proposed next steps](../docs/brocard-proof-tree.md)

**Final R3 continuation:** [R3.40–R3.59 closeout](../docs/research/R3-final-closeout.md) preserves the R3.23 result and extends the local frontier to 110142 with a single exact multiplier. The uniform efficient discovery question remains open.
