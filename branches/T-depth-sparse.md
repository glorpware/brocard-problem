# An unconditional lower bound on the number of supporting primes

Let $b=a+1$, $B=ab$, $s=\omega(B)$ and $H=\log b$. Assume $a,b$ are $n$-smooth and $v_2(B)\ge v_2(n!)-2$, $v_3(B)\ge v_3(n!)$. The exponents and the product $B$ may exceed their factorial values.

**Sources of the logarithm bounds used in this file.**

- *Matveev's real bound.* The sections cite it as Theorem 9.4 of Y. Bugeaud, M. Mignotte and S. Siksek, “Classical and modular approaches to exponential Diophantine equations I. Fibonacci and Lucas perfect powers”, Annals of Mathematics 163 (2006), 969–1018, [doi:10.4007/annals.2006.163.969](https://doi.org/10.4007/annals.2006.163.969). This is a lead: neither that paper nor Matveev's own (Izvestiya: Mathematics 64 (2000), no. 6, p. 1217) was opened in the referee pass of 2026-12-09. The pass did read the same inequality as quoted in Theorem 2.1 of H. Batte, M. Ddamulira, J. Kasozi and F. Luca, “On a problem of Pillai involving S-units and Lucas numbers”, [arXiv:2401.06555](https://arxiv.org/abs/2401.06555): for positive real algebraic $\gamma_1,\dots,\gamma_t$ in a field of degree $D$ and nonzero integers $b_i$ with $\Gamma=\gamma_1^{b_1}\cdots\gamma_t^{b_t}-1\ne0$, one has $\log|\Gamma|>-1.4\cdot30^{t+3}t^{4.5}D^2(1+\log D)(1+\log B)A_1\cdots A_t$, where $B\ge\max|b_i|$ and $A_i\ge\max\lbrace Dh(\gamma_i),|\log\gamma_i|,0.16\rbrace$.
- *Two* $p$-*adic logarithms (“Theorem H”).* Y. Bugeaud and M. Laurent, “Minoration effective de la distance $p$-adique entre puissances de nombres algébriques”, Journal of Number Theory 61 (1996), no. 2, 311–342, Corollaire 1. The primary source has not yet been read. The referee pass read the statement as quoted in Lemma 2.2 of the same preprint [arXiv:2401.06555](https://arxiv.org/abs/2401.06555): let $\gamma_1,\gamma_2$ be multiplicatively independent algebraic numbers with $v_p(\gamma_1)=v_p(\gamma_2)=0$, let $b_1,b_2$ be positive integers, $D=[\mathbb Q_p(\gamma_1,\gamma_2):\mathbb Q_p]$, $h'(\gamma_i)\ge\max\lbrace h(\gamma_i),\log p/D\rbrace$, $E'=b_1/h'(\gamma_2)+b_2/h'(\gamma_1)$ and $E=\max\lbrace\log E'+\log\log p+0.4,\thinspace10,\thinspace10\log p\rbrace$. Then $v_p(\gamma_1^{b_1}\gamma_2^{b_2}-1)\le\dfrac{24pg}{(p-1)(\log p)^4}E^2D^4h'(\gamma_1)h'(\gamma_2)$, where $g$ is the smallest positive integer with $v_p(\gamma_i^g-1)>0$. The links below labelled “Bugeaud, Theorem H” point to survey notes that were not opened in that pass.
- *Yu's bound for several* $p$-*adic logarithms (“Theorem G” of the same notes).* Not opened in any form in that pass. The arguments that use it are `heuristic` for this reason: T1.23, T1.22 and the stronger pair of bounds in T1.16.

### T1.13 The total support and its allocation between the neighbours

**Plain statement:** Unconditionally, for every such pair with $n\ge100$,

$$
n<3\cdot30^{s+3}s^{9/2}(\log n)^{s-1}.
$$

Along any unbounded sequence, $s\ge(1-o(1))\log n/\log\log n$. The stronger bound when the 2- and 3-powers divide opposite neighbours is T1.23 below.

**Proof idea:** Write $a/b=\prod_{p\mid B}p^{e_p}$. Here $a/b-1=-1/b$ and $|e_p|\le H/\log2$. Matveev's real logarithm estimate over $\mathbb Q$ yields

$$
H<A(1+\log(H/\log2)),\qquad
 A=1.4\cdot30^{s+3}s^{9/2}(\log2)(\log3)(\log n)^{s-2}.
$$

Legendre gives $H\ge(v_2(n!)-2)\log2\ge n\log2-\log n-3\log2\ge n/2$ for $n\ge100$. Since $h/(1+\log(h/\log2))$ increases for $h>\log2$, substitute $h=n/2$ and use $2.8(\log2)(\log3)(1+\log n)/\log n<3$. Taking logs proves the total-support asymptotic, by first considering $s\le 2\log n/\log\log n$. [Bugeaud, Mignotte and Siksek, Theorem 9.4 (real field)](https://annals.math.princeton.edu/2006/163-3/p05)

### T1.23 Support under split allocation of the 2- and 3-powers

**Review state:** `heuristic`. This claim was split from T1.13 on 2026-12-09. The written argument awaits a completed referee pass: it applies Yu's $p$-adic logarithm bound, whose statement was not opened in the pass of 2026-12-09.

**Plain statement:** If the 2- and 3-powers divide opposite neighbours, then along any unbounded sequence

$$
s\ge(2-o(1))\frac{\log n}{\log\log n}.
$$

More precisely, if $s=n^{o(1)}$, the neighbour **opposite** a prescribed factorial-sized power at a fixed prime has at least $(1-o(1))\log n/\log\log n$ distinct prime divisors. With ordinary abc, this last conclusion holds for every $n$-smooth pair with just one factorial-sized valuation, with arbitrary total support. A single prescribed depth still leaves a substantive family under that assumption.

**Proof idea:** For the sidewise claim write $Z$ for the neighbour opposite the power of $p$ and $k=\omega(Z)$. Since $Z\equiv\pm1\bmod p^{v_p(B)}$ one has $v_p(Z^2-1)\ge v_p(B)\gg_p n$. In Yu's $p$-adic logarithm bound take as bases the $k$ distinct primes dividing $Z$, as exponents twice their valuations, degree one, and $B' = \max(3,2H/\log2)$. This gives

$$
n\ll_p (16e)^{2(k+1)} k^{5/2}(\log(2k))^2(\log n)^k \log B'.
$$

For a single prime base, lifting after taking its order modulo $p$ gives the corresponding bound; at 2 use the square of the base. Matveev's inequality gives $\log H=O(s\log\log n)$, using $1+\log(h/\log2)\le 3\sqrt h$ for $h\ge1$. Thus if $s=n^{o(1)}$, $\log\log B'=o(\log n)$. For $k\le2\log n/\log\log n$, logarithms in the preceding inequality imply $k\log\log n\ge(1-o(1))\log n$. Larger $k$ already meet the conclusion. For split allocations, if $s>3\log n/\log\log n$ the asserted total holds immediately. Otherwise apply the sidewise argument twice and sum, since the neighbours are coprime. Under ordinary abc with exponent two, independently of any 3-depth or allocation, $H\le\log K_0'+2\vartheta(n)=O(n)$ for some fixed constant $K_0'$. This also supplies $\log\log B'=o(\log n)$. [Yu's estimate in Bugeaud, Theorem G, p. 6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6)

### T1.14 Four primes and a sharp local computation for the split allocation

**Plain statement:** Unconditionally, if $s\le4$, every such pair satisfies $n<10^8$. If 2 and 3 divide opposite sides then the analytic bound is $n<4{,}000{,}000$. An exact 3-adic lattice computation lowers the latter cutoff to $n\le197$. Its squarefree Pell kernel then satisfies $d\le6\cdot197^2<10^6$, allowing the independent exhaustive kernel certificate to conclude $n\le8$ for this entire subfamily.

**Proof idea:** It suffices to treat $n\ge10^5$. The prime-power exclusion for a single neighbour implies both sides have at least two distinct primes; hence each contains exactly two. In the first displayed inequality above with $s=4$, one obtains $n<10^{19}$ since $3\cdot30^7\cdot4^{9/2}(19\log10)^3<10^{19}$ and $n/(\log n)^3$ increases there. Thus $\log n<44$, and setting $A_\ast=1.4\cdot30^7\cdot4^{9/2}(\log2)(\log3)44^2$ in Matveev yields $H<e^{43}$. Indeed $e^{43}>A_\ast(1+\log(e^{43}/\log2))$, and the height ratio increases. In particular every prime exponent is less than $10^{19}$. The same height bound for $100\le n<10^5$ follows from the same argument.

The neighbour $Z$ opposite 3 is $r^i t^j$ with distinct primes $r,t\ne3$. Apply the two-logarithm version of Bugeaud–Laurent in its product form to $r^{2i}t^{2j}-1$ at $p=3$. The valuation is $v_3(Z^2-1)\ge v_3(n!)$. The bases $r,t$ are multiplicatively independent 3-adic units. Take $L_1=\max(\log r,\log3)$ and $L_2=\max(\log t,\log3)$. In the rational specialization the estimate gives

$$
v_3(n!) \le \frac{72}{(\log3)^4} L_1L_2
 \left(\max\lbrace\log B'+\log\log3+0.4,10\log3,10\rbrace\right)^2,
 \quad B'=2i/L_2+2j/L_1.
$$

Here $B'\le4H/(\log2\log3)<6H$, so the maximum is less than 46 and the prefactor is below 50. Both $L_i\le\log n$. In the split case one prime is 2 and its $L_i=\log3$. Since $v_3(n!)>0.49n$ at $n\ge10^5$, the two bounds follow by substitution at $10^8$ and $4\cdot 10^6$ and monotonicity of $n/(\log n)^2$ and $n/\log n$. Specifically $50\cdot46^2(\log10^8)^2<0.49\cdot10^8$ and $50\cdot46^2\log3\log(4\cdot10^6)<0.49\cdot4\cdot10^6$. [Bugeaud, Theorem H, p. 6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6)

For the split case write $Z=2^i q^j$ with $5\le q<4\cdot10^6$. If $n\ge198$, then $V=v_3(n!)\ge97$. Squaring removes the sign in $Z\equiv\pm1\bmod3^{97}$. Write $M=3^{97}$ and $N=3^{96}$. The residue 4 has order $N$ modulo $M$ by lifting, so for each possible prime $q$ there is a unique $t\pmod N$ with $4^t\equiv q^2\bmod M$. Consequently $i+tj\equiv0\bmod N$. But $0<i,j<10^{19}$. Of the 283,144 possible primes, the minimum **over all of them** of the squared norm of the shortest nonzero vector in this lattice is

$$
7\thinspace031\thinspace480\thinspace541\thinspace544\thinspace319\thinspace530\thinspace434\thinspace007\thinspace597\thinspace211\thinspace141\thinspace409\thinspace850
$$

at $q=549737$, strictly above $2\cdot10^{38}$. Hence $n<198$.

The verifier recovers each $t$ digit by digit and checks $4^t\bmod M$ directly. Gauss reduction preserves the lattice $\langle(N,0),(-t,1)\rangle$. The terminal basis $u,v$ obeys $\Vert u\Vert\le\Vert v\Vert$, $2|u\cdot v|\le\Vert u\Vert^2$, hence $u$ is shortest. In fact for coefficients $a,b$ the squared norm is at least $(a^2+b^2-|ab|)\Vert u\Vert^2$. The alternative check uses continued fractions: any $i+tj=kN$ with $|i|,|j|\le10^{19}$ and $j>0$ would make the reduced $k/j$ a convergent to $t/N$, since $2|ij|<N$; its reduced denominator and the associated residual numerator are both at most $10^{19}$. None of these convergents qualifies. The remaining Pell claim uses that the squarefree kernel of $4ab$ divides $\operatorname{rad}(ab)=2\cdot3\cdot q\cdot r$ and $q,r\le n$. [Exact lattice and continued-fraction verifier](../scripts/arithmetic/split_support_lattices.py)

### T1.15 Complete unconditional classification for at most four distinct primes

**Plain statement:** Suppose the factorial 2- and 3-depths are present and all primes in $a(a+1)$ are at most $n$. If $\omega(a(a+1))\le4$, the only possible indices are $4,5,6,7,8$. The complete list of neighbours is exactly the table in T1.10 (including $35,36$ at $n=7$ and $224,225$ at $n=7,8$). No upper bound on the height of the neighbours is assumed.

**Proof idea:** T1.14 settles opposite-side allocations. For a common allocation it suffices to treat $n\ge264$. By T1.6 each neighbour has two distinct primes, since they are coprime. The member carrying both depths is therefore $X=2^i3^j$, and the other has the form $Y=p^r q^s=X\pm1$ with $p,q\ge5$ distinct primes. T1.14 gives $i,j<10^{19}$ and $p,q<10^8$. We can treat each possible prime **individually**, since $p^r\mid X\pm1$ already imposes a linear congruence on the *same* two exponents $i,j$.

For each of the 5,761,453 primes $5\le p\le10^8$ choose the smallest $h$ with $N=p^h\ge2^{180}$, and write $m=p^{h+1}$. In the principal units modulo $m$ let $g=2^{p-1}$, $f=3^{p-1}$, exchanging them if necessary. The verifier checks $g\not\equiv1\pmod {p^2}$ and a discrete-logarithm witness $g^t\equiv f\pmod m$ by exact exponentiation. The first check gives $g$ order exactly $N$ by lifting. If $p^{h+1}\mid X\pm1$, raising $X$ to $p-1$ yields $i+tj\equiv0\pmod N$ (up to exchanging $i,j$). For every tested prime the corresponding lattice contains no nonzero vector in $[-10^{19},10^{19}]^2$.

The verifier uses Euclidean division to find two integral rows spanning the lattice after a sign change. It checks determinant $\pm N$. For each row $v$ it verifies $10^{19}(|v_1|+|v_2|)<N$. The determinants of a candidate with each row are then multiples of $N$ of absolute value less than $N$, hence zero. Row independence forces the candidate to be zero. The p-adic series is used only to find $t$; the exact modular power certifies it. [Verifier](../scripts/arithmetic/sparse_neighbour_kernel.cpp) · [Lean determinant implication](../lean/SmoothDepthLattice.lean)

Every chosen modulus has at most 232 bits. It follows that $p^r<2^{232}$ and $q^s<2^{232}$, hence $Y<2^{464}$. For $n\ge264$, $X\ge2^{v_2(264!)-2}3^{v_3(264!)}>2^{464}+1$, contradicting $Y=X\pm1$. Below 264 the squarefree part of $4ab$ is at most $6\cdot263^2<10^6$, so the complete T1.10 computation applies. Direct factorization of its listed pairs shows every one has at most four distinct primes. [Pell classification](T-depth-pell.md) · [Factorial endpoint](../scripts/arithmetic/smooth_depth_obstructions.py)

**Independent full-prime audit.** A separate program uses a segmented sieve and a different precision. For each of the 5,761,453 primes $5\le p\le10^8$, take $N=p^h$ to be the first prime power at least $2^{164}$, $k=\lceil h/2\rceil$ and $e=p^k$. For principal units $1+ew$ modulo $eN$, the map

$$
L(1+ew)=2w-ew^2\pmod N
$$

is additive under multiplication: substituting $w=r+s+ers$ leaves only multiples of $e^2$, which is divisible by $N$. Put $d=(p-1)p^{k-1}$. The units $2^d,3^d$ belong to this subgroup. A relation $2^i3^j\equiv\pm1\pmod{pN}$ lifts after this powering to $2^{di}3^{dj}\equiv1\pmod{eN}$ by elementary valuation lifting. Hence the two separately computed $L$-coefficients give a homogeneous linear congruence on $(i,j)$ modulo $N$. At least one coefficient is a unit for each tested prime. Gauss reduction finds that the least squared Euclidean norm of a nonzero vector in each congruence lattice exceeds $2\cdot10^{38}$. Thus no nonzero vector of the indicated exponent box occurs. This check uses neither the first program's truncated series nor its basis-coefficient estimate. Every prime passed and the largest $p^{h+1}$ had 213 bits; indeed $p^{v_p(2^i3^j\pm1)}\le p^h <p\thinspace2^{164}$ for positive nonzero values with the bounded exponents. [Independent verifier](../scripts/arithmetic/audit_sparse_neighbour_kernel.cpp)

The audit gives a common reduction to $n\le197$ for the two allocations. In the same-side case, $Y<2^{328}pq\le2^{328}n^2$. But $2^{U}3^{V}=2^{192}3^{97}>2^{328}\thinspace199^2+1$ at both 198 and 199. Advancing $n$ by two at least doubles the forced product while multiplying $n^2$ by less than two. The inequality persists, so all four-prime cases reduce to $D\le6\cdot197^2$.

There is also a result with **unrestricted support on $Y$**. For $n\le10^8$ and $0<i,j<10^{19}$, each $p^r\parallel Y$ contributes less than $164\log2+\log n$ to $\log Y$. Therefore a same-side pair with $X=2^i3^j$ needs

$$
\omega(Y)>\frac{\log(2^U3^V-1)}{164\log2+\log n}.
$$

For instance at $n=10^6$ this forces more than $9700$ distinct primes in the other neighbour. This bounded-height conclusion uses the per-prime certificate alone and allows more than four primes in total.

### T1.16 Height required when one neighbour has two prime factors

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 checked the arithmetic of all the bounds below and read the two-logarithm bound in a secondary quotation (see the sources at the top of this file). It did not open Yu's bound, on which the stronger pair of bounds rests.

**Plain statement:** Let $Z$ be one of the neighbours with exactly two distinct prime divisors. Suppose a prime $p\in\lbrace2,3,5\rbrace$ divides the other member to depth at least $v_p(n!/4)$. If $b\le n!$ then $n<25{,}000{,}000$, with no abc hypothesis. Without a height bound the result is conditional on [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) at $j=0$, the announced explicit rational abc inequality that this project assumes and that has no published proof. Under it, the two-logarithm bound gives $n<3.1\cdot10^{60}$, and $n<2.4\cdot10^{58}$ for a split 2,3 allocation in which $Z$ has two distinct prime factors. Yu's bound, as quoted in the last paragraph of this section, would lower these to $n<5\cdot10^{42}$ and $n<2.8\cdot10^{40}$. The other member can have arbitrarily many prime factors. With three prescribed depths at 2,3,5, every two-prime member omits at least one of the three, so the first two bounds apply regardless of the allocation.

**Proof idea:** Write $L=\log n$, $H=\log b$ and $Z=r^i t^j$. In the estimate used in T1.14 take both logarithmic heights equal to $L$. Then $B'=2(i+j)/L\le2H/(L\log2)$. The factor multiplying $L^2$ times the squared maximum is $C_p=24p/(\log p)^4$ and $(p-1)C_p<210$ at all three primes. Legendre's lower bound gives $n<(p-1)v_p(n!/4)+6L+12$.

If $H\le nL$ then $B'<3n$. At $n\ge25\cdot10^6$ the maximum is below $L+2$. Consequently $n<210L^2(L+2)^2+6L+12$, impossible already at $25\cdot10^6$, where the right side is below $0.884n$. Each term divided by $n$ decreases thereafter. This also applies whenever $H\le3n$ in that range.

Without a height bound, assume E1.43 at $j=0$ and put $T=2^{90}$, $M=2^T$. Both neighbours are $n$-smooth, so E1.43 gives $H\le M\log2+2(1.00000075)n$. If $n\ge M$, then $H<3n$ and the first comparison applies. Otherwise $H<3M$. For $n\ge25\cdot10^6$ the logarithmic maximum is below $0.694T$ (even with $B'\le6H$). The new necessary condition is $n<210(0.694T)^2 L^2+6L+12$. At $3.1\cdot10^{60}$ the right side is below $0.971n$, and its ratio to $n$ decreases. In the split case $p\in\lbrace2,3\rbrace$ and one of the bases is the other small prime. One logarithmic height can be lowered to $\log3$, the other stays $L$, and $B'<6H$. The same check using $L\log3$ in place of $L^2$ gives a ratio below $0.954$ at $2.4\cdot10^{58}$. [Bugeaud, Theorem H](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6) · [Statement and source of E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)

**A stronger bound for the very large height allowed by E1.43.** This paragraph is also conditional on E1.43 at $j=0$, and the form of Yu's bound used in it has not been checked against a source. Using Yu's Theorem G instead of the two-logarithm version, the dependence on the logarithm of the exponent bound is linear. For $k=2$ the constant is $G_p=(16e)^6\thinspace2^{5/2}(\log4)^2 p/(\log p)^2$ over $\mathbb Q$. Over $p=2,3,5$, $(p-1)G_p<5.7\cdot10^{11}$. With a split side, including the fixed base's log gives $(p-1)G_p\log q_0<3.37\cdot10^{11}$ for $(p,q_0)=(2,3),(3,2)$. Here Yu permits $\log A_i=\log r_i$ directly. At $n\ge10^5$, $(p-1)v_p(n!/4)>0.999n$. If $n<M$, then $\log\max(3,2H/\log2)<0.694T$. Thus $0.999n<5.7\cdot10^{11}(0.694T)(\log n)^2$, or in the split case $0.999n<3.37\cdot10^{11}(0.694T)\log n$. The right sides divided by $n$ decrease, and substituting the endpoints gives **$n<5\cdot10^{42}$** and **$n<2.8\cdot10^{40}$**, respectively. The earlier argument excludes $n\ge M$. [Bugeaud, Theorem G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6)

### T1.20 Both split orientations with five supporting primes

**Plain statement:** Suppose the 2- and 3-powers divide opposite neighbours. Even permitting **five** distinct primes in their union, every factorial-depth pair satisfies $n\le8$. The four-prime forward computation above is independent of this extension.

**Proof idea:** For $n\ge10^5$, neither neighbour is a prime power, and at least one of the neighbours therefore has exactly two distinct prime divisors. Because the fixed primes split, this member has the shape $2^i q^j$ or $3^i q^j$ for $5\le q\le n$. Taking $s\le5$ in the total-support inequality gives $n<10^{23}$ by substitution of $23\log10$ and monotonicity of $n/(\log n)^4$. With $\log n<53$ in the real Matveev estimate one obtains $H<e^{51}$ by substituting $e^{51}$ for $H$ in the height ratio.

Apply the same two-logarithm bound as in the four-prime proof at the prime $p$ **opposite** this two-prime member. Its other base is 2 or 3, so we can take one logarithmic height to be $\log3$ in both orientations. The other height is at most $\log n$. The parameter satisfies $B'<6H$ and the maximum in Theorem H is less than 55. For $p=3$, $72/(\log3)^4<50$, and $v_3(n!)>0.49n$ at $n\ge10^5$. Thus $n<6\cdot10^6$ since $50\cdot55^2\log3\log(6\cdot10^6)<0.49(6\cdot10^6)$. For $p=2$, $48/(\log2)^4<210$ and $v_2(n!)-2>0.99n$ at $n\ge10^5$, giving $n<13\cdot10^6$. In particular $\log n<\log(13\cdot10^6)$, which in the original five-prime Matveev estimate gives $H<e^{47}$ and hence all exponents below $10^{22}$. The finite bounds also hold automatically for $198\le n<10^5$ via the same height ratio; the two-prime shape there still follows from the prime-power exclusion.

The table reports two exhaustive integer computations. In each row $M=p^V$, $g$ is the square of the fixed prime on the two-prime side, and $N=M/(g-1)$ is its order. Its powers generate exactly the residue classes congruent to one modulo $g-1$. Thus every admissible $q$ determines $t$ by $q^2\equiv g^t\bmod M$. If the other neighbour has $p$-depth at least $V$ then $i+tj\equiv0\bmod N$.

| Two-prime side | $M$ | Prime bound | Primes checked | Least squared norm | Minimizing $q$ |
|---|---:|---:|---:|---:|---:|
| $2^i q^j$ | $3^{112}$ | $6\cdot10^6$ | 412847 | 165041155334547261491815488654846960225852259017 | 5080267 |
| $3^i q^j$ | $2^{190}$ | $13\cdot10^6$ | 849250 | 81796700878473276309675339760979079540294344265652 | 12276359 |

Both minima exceed $2\cdot10^{44}$; neither lattice can have a nonzero vector in the required exponent box. At $231!$ the 3-depth reaches 112 and the 2-depth of $231!/4$ already exceeds 190, so both orientations give $n\le230$. For $n\le230$ the squarefree kernel divides $6$ times a product of at most three primes through 230. The independent squarefree-kernel calculation through prime 239 eliminates $64\le n\le230$ for all such kernels; the complete 100-smooth catalogue eliminates $9\le n\le63$. This covers the entire tail $n\ge9$. The additional computation uses 83,503 squarefree kernels, with the direct coefficient recurrence independently checking the lifted-order exclusion. [Sparse-kernel verifier](../scripts/arithmetic/sparse_pell_kernels.py) [Split support verifier, run with `--five-prime`](../scripts/arithmetic/split_support_lattices.py)

### T1.21 Two same-side bases against three other primes through a hundred million

**Plain statement:** Suppose $9\le n\le10^8$. If the member carrying both depths is $X=2^i3^j$, then the other member must have at least four distinct primes. For $9\le n\le401$, all five-prime pairs are excluded regardless of allocation or which member has three factors.

**Proof idea:** In the putative five-prime case write $Y=X\pm1$ with at most three prime factors other than 2 and 3. At $100\le n\le10^8$, in T1.13's real logarithm estimate one may take $s\le5$ and $\log n<19$. The resulting $A<6.71\cdot10^{18}$ gives $H<e^{49}$ by the increasing height ratio, so $i,j<10^{22}$. The complete 100-smooth catalogue already covers smaller $n$. We reran both reverse-prime methods of T1.15 at the larger exponent bound. Each certifies all 5,761,453 primes through $10^8$. In the second implementation the least $p^h$ above $2^{184}$ gives $p^{v_p(Y)}\le p^h<2^{184}p$. Therefore $Y<2^{552}n^3$. At $n=328,329$ the required $2^U3^V$ equals $2^{323}3^{162}>2^{552}\thinspace329^3+1$. Every two steps the forced product at least doubles, while $((n+2)/n)^3<2$. Thus $n\le327$.

For all five-prime pairs with $n\le401$, the kernel $D$ divides 6 times a product of at most three distinct primes in $[5,401]$. Enumerating these 304,615 squarefree candidates gives maximum $D=371{,}565{,}798$ and maximum first vanishing binary depth 18. At $64\le n\le401$ the index is at most 201 and the required second Pell coordinate is divisible by $2^{31}$. A direct modular recurrence separately checks all 61,227,615 coefficients through index 201 and none is even divisible by $2^{30}$. The complete catalogue covers $9\le n\le63$. The same kernel enumeration closes the first part after $n\le327$. Equivalently, any such pair at any $n\ge9$ must have an actual prime divisor above $10^8$: otherwise taking $n' = \min(n,10^8)$ preserves smoothness and weakens the required depths, which is already impossible. [Kernel verifier with `--through 401`](../scripts/arithmetic/sparse_pell_kernels.py) · [Reverse-prime verifier](../scripts/arithmetic/sparse_neighbour_kernel.cpp) · [Independent reverse-prime verifier](../scripts/arithmetic/audit_sparse_neighbour_kernel.cpp)

### T1.22 A fixed set of primes on the side opposite one deep power

**Review state:** `heuristic`. The written argument awaits a completed referee pass. It rests on Yu's $p$-adic logarithm bound, whose statement was not opened in the pass of 2026-12-09.

**Plain statement:** Prescribe just one depth $v_p(ab)\ge v_p(n!/4)$ for a fixed prime $p$. If the neighbour $Z$ opposite $p$ has all its prime factors in a fixed finite set, only finitely many indices $n$ are possible, unconditionally. The other neighbour may use every prime through $n$. More generally fix $k=\omega(Z)$, let $s=\omega(ab)$, and let $L_Z=\prod_{r\mid Z}\log r$. Then $sL_Z\gg_{p,k}n/\log\log n$. For a split side $Z=2^i q^j$ or $3^i q^j$ this requires $s\gg n/(\log n\log\log n)$ and $\log q\gg\log n/\log\log n$.

**Proof idea:** Apply Matveev to the full adjacent triple with $s$ bases, using $\log r\le\log n$ at all primes. As in T1.13 this gives $\log(3H)=O(s\log\log n)$ for $H=\log b$ and large $n$. Yu's linear (in $\log B'$) version applied to the $k$ bases of $Z$ gives $v_p(Z^2-1)\ll_{p,k}L_Z\log(3H)$, using $\log A_i=\log r_i$ and exponents at most $2H/\log2$. A one-prime member is also covered by elementary lifting, and $Z=1$ cannot occur along an unbounded sequence. The factorial depth on the other side gives $v_p(Z^2-1)\gg_p n$. Combining proves the tradeoff. Since $s\le\pi(n)=O(n/\log n)$, a fixed prime set on the $Z$ side would require its fixed $L_Z$ to grow. For the indicated two-prime sides $L_Z$ is a fixed constant times $\log q\le\log n$, giving both conclusions. [Bugeaud, Theorem G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6) · [Bugeaud–Mignotte–Siksek, Theorem 9.4](https://annals.math.princeton.edu/2006/163-3/p05)

The same argument locates an outside prime without assuming smoothness in advance. For fixed $\delta>0$, take $Z\ge2$ supported on a fixed set $S$ disjoint from $p$. If the positive integer $Z\pm1>1$ is divisible by $p^{\lceil\delta n\rceil}$, let $Y=P^+(Z\pm1)$. Applying the height argument with $\max(Y,\max S)$ in place of the smoothness threshold gives $n\ll_{S,p,\delta}Y\log\log Y/\log Y$. In particular $Y\gg n\log n/\log\log n$ by monotonicity of $y\log\log y/\log y$. Under ordinary abc the height is $H=O_S(Y)$, so Yu's estimate on the fixed bases gives $n\ll_{S,p,\delta}\log(3Y)$ and hence $Y\ge\exp(c_{S,p,\delta}n)$ for large $n$. The role of the fixed support is essential to these constants.
