# C — Analytic number theory

Topics with no result of our own yet: Stirling asymptotics (C1);
smooth consecutive integers (C2: a and a+1 have no prime above n; results for a fixed
prime set, Størmer and Lehmer, do not carry over to a growing one); distribution of n!
modulo primes (C3); prime gaps (C4).

## C5 Counting solutions

[The Lean theorem C5.17](C-brown-index-count.md) bounds all Brown indices through X by a cubic polynomial in the integer logarithm. The [source guide](../docs/research/consolidation.md) distinguishes the five parallel arguments and their claim IDs.

The separate research manuscripts give independently AI-reviewed written
polylogarithmic bounds: [Brown indices, C5.40–43](C-brown-index-count-r3.md),
[fixed polynomials, C5.44–46](C-polynomial-factorial-count-r3.md), and
[refinements, C5.48–49](C-brown-packing-refinements.md).
Their [finite checks, C5.47](C-brown-packing-checks.md) support the separate
all-range proofs. C5.1 below remains the published literature benchmark.

### C5.1 Power-saving bound (published)

Plain statement: Fix $P\in\mathbb Z[x]$ with degree at least two and a nonzero
integer $s$. For every positive integer $N$, the number of indices $N\le n<2N$
for which $s n!=P(x)$ has an integer solution is at most $C(P,s)N^{33/34}$.
With $s=1$ and $P(x)=x^2-1$, these are exactly the Brocard indices. Summing the
dyadic bounds gives $O(N^{33/34})$ indices up to $N$. For each sufficiently
small fixed $\varepsilon>0$, the authors also obtain the exponent
$12\sqrt2-16+\varepsilon$ once $N$ is sufficiently large.

Proof idea: Three solutions with prescribed nearby offsets yield simultaneous
rational approximations. Padé approximation bounds the number of such triples.
Counting the remaining widely separated solutions gives a power saving. The
printed dyadic bound appears in Theorem 1.1 and the sharper exponent in
Remark 1.4. Both apply unconditionally and allow an unbounded solution count.
[Bui, Pratt and Zaharescu, *Advances in Mathematics* 422 (2023), 109021, pp. 2–3](https://doi.org/10.1016/j.aim.2023.109021)

**Separate reviewed continuation.** [C8.3](C-brown-index-count-r2.md) proves the
unconditional Brown bound $B(X)=O((1+\log X)^3)$ by complete prime-power
assignments and an aligned dyadic coordinate. [C7.2–3](C-polynomial-factorial-count-r2.md)
gives the same order for every fixed polynomial-factorial equation in the
domain above, with a further reduction for fixed rational data. These are
independently AI-reviewed written deductions (`derived`), not published
theorems or Lean-verified counting claims. C5.1 remains the record of what
the cited paper itself proves. Neither counting result implies finiteness.

### C5.2 A neighbor equation (heuristic)

n! = x^r(x + 1) has finitely many solutions for each fixed r ≥ 2: the factor x^r needs a
share r/(r+1) of the factorial's logarithm, while blocks with exponent divisible by r
carry only about 1/r (A5.3 for general moduli). No effective bound.

### C5.3 The model at the capacity threshold (heuristic)

In n! = C·(x − a)^r·∏(x − b_i) with r(r − 1) further simple factors, the powered factor
uses exactly the available share 1/r. So every simple factor must have a large part whose
exponents are not divisible by r.

<a id="c54"></a>

### C5.4 A uniform count in shorter intervals (derived)

Plain statement: Fix $1/1000\le\theta<17-12\sqrt2$. For a sufficiently large
integer $N$, set $K=N/\log N$, $L=\lfloor K\rfloor$ and $M=\lfloor N^\theta\rfloor$.
Let $I=[u,u+H)\subseteq[N,2N)$, where $u,H$ are integers and $H\ge1$.
Write $R(I)$ for the number of $n\in I$ for which $n!+1$ is a square. Uniformly
in the position of $I$ and its length,

$$
R(I)\ll_\theta
\begin{cases}
\min\lbrace H,\mkern5mu1+H^{2/3}K^{1/3}/M\rbrace, & 1\le H\le L,\\
H/M, & L<H\le N.
\end{cases}
$$

Taking $\theta=1/34$ gives $R(I)/H\ll(\log N)^{-1/3}$ uniformly over
$H\ge N^{31/34}$, including the lower endpoint.

Proof idea: Choose the block width to balance the four unassigned endpoints
per block against the number of possible pairs of backward offsets. The
published estimate applies to each pair across the whole short interval.

**Published input.** Bui, Pratt and Zaharescu, equation (4) and Proposition 3.2,
take a fixed nonzero $s$ and a polynomial of degree $r\ge2$ whose coefficient of
$x^{r-1}$ vanishes. Their parameter satisfies $1/1000\le\theta\le1/20$ and
$\theta\le17-12\sqrt2-\varepsilon$ for a sufficiently small fixed
$\varepsilon>0$. Choose such an $\varepsilon$ strictly below
$17-12\sqrt2-\theta$ and then take $N$ sufficiently large. Here $P=x^2-1$ is
already in the required form, $s=1$ and $r=2$. For each integer $v\in[N,2N)$
and each pair of even integers $2\le a<b\le M$, at most $K/M^3$ endpoints
$n\in[v,v+L)\cap[N,2N)$ have square factorial successors at all three
indices $n,n-a,n-b$. The estimate holds for every such $v,a,b$. The threshold
can depend on the chosen $\varepsilon$.
[L16, journal version, pp. 6–7](https://doi.org/10.1016/j.aim.2023.109021)

**Counting and rounding.** Suppose $H\le L$. Use C5.5 with any integer
$1\le h\le M$. Every pair counted by the packing argument has
$2\le a<b<h$, and all its endpoints $n$ lie in the single permitted window
starting at $v=u$. Applying the integer bound $T=\lfloor K/M^3\rfloor$ to
each pair therefore gives

$$
R(I)\le 4\lceil H/h\rceil+h^2K/M^3 .
$$

Put $z=M(H/K)^{1/3}$ and $A=H^{2/3}K^{1/3}/M$. Then $H/z=A$ and
$z^2K/M^3=A$. If $z\ge1$, take $h=\lfloor z\rfloor$. Because $H\le K$,
we have $1\le h\le M$ and $z/2\le h\le z$. Hence $R(I)\le4+9A$.
If $0<z<1$, use $R(I)\le H=zA<A$. Combining with the trivial bound
$R(I)\le H$ proves the first case, including $H=1$.

If $H>L$, split $I$ into $\lceil H/L\rceil$ subintervals of length at most
$L$. The short bound on each is $O(1+L^{2/3}K^{1/3}/M)=O(L/M)$, since
$K\sim L$ and $L/M\to\infty$. This includes a partially filled last interval.
As $\lceil H/L\rceil\le2H/L$, summation proves the second case.

Finally take $\theta=1/34$. It satisfies the strict upper bound because
$577^2-2\cdot408^2=1$ gives $577>408\sqrt2$. Since $M\asymp N^{1/34}$,
on $N^{31/34}\le H\le L$ division by $H$ bounds the density by a constant
times $1/H+(\log N)^{-1/3}$. On longer intervals the density is $O(1/M)$.
The bound allows many solutions in an individual interval. The deduction and
its rounding cases passed a separate AI proof review. C5.5 formalizes the finite
combinatorial step.

### C5.5 Packing triples with even offsets (formalized)

Plain statement: Let $S$ be any finite set of natural numbers in $[u,u+H)$.
For a positive integer $h$, suppose each pair of even integers $0<a<b<h$
has at most $T$ endpoints $n\in S$ with $b\le n$ and $n-a,n-b\in S$.
Then $|S|\le4\lceil H/h\rceil+h^2T$.

Proof idea: Partition the interval into blocks of width $h$, clipping the final
block at the endpoint. In each block and each parity, retain the two smallest
elements when present. Every other element $n$ has two earlier elements of
the same parity in its block. Their distances from $n$ are distinct positive
even integers strictly below $h$. At most four elements per block were
retained. Taking the union of endpoint sets over the at most $h^2$ ordered
pairs of offsets bounds all other elements. The hypothesis $b\le n$ ensures
the natural-number subtractions refer to actual earlier indices.

Lean: `Brocard.Analytic.short_interval_packing` proves this entire finite
implication, including the count of the first two elements in each parity.
It allows $H=0$ and derives the packing from the interval and parity
conditions. [Lean proof](../lean/Brocard/Analytic/ShortIntervalPacking.lean)

<a id="c56"></a>

### C5.6 Brocard indices at distance two or four (derived)

Plain statement: A Brocard index is a positive integer $n$ for which $n!+1$ is a square. The only pair of Brocard indices at distance two is $(5,7)$. There is no pair at distance four.

Proof idea: Let $R$ be the quotient of the two factorials. For each of the two gaps, $\mathbf Q(\sqrt R)$ has an explicit unit of small height. Its powers reduce the expression formed from the two square roots to a comparison of algebraic numbers of height $O(\log n)$. The factorial forces the normalized 2-adic valuation of the difference of their powers above $0.99n$ for $n\ge10^9$. For multiplicatively independent bases, the two-logarithm estimate of Bugeaud and Laurent gives an upper bound below $0.99n$. For dependent bases, factorization of powers of a single quadratic unit gives the contradiction. The published search of Berndt and Galway supplies the smaller indices.

**The quadratic unit.** Suppose $d\in\lbrace2,4\rbrace$, $n\ge10^9$, $F=n!$, $R=(n+d)!/F$, $x^2=F+1$ and $y^2=RF+1$, with $x,y>0$. Put $T=n+4$ and $\ell=\log T$. Work in $K=\mathbf Q(\sqrt R)$, taking the positive real square root. The factorial quotients give the following norm-one units in its ring of integers (see also D2.1 and H3.2).

| $d$ | $R$ | $\varepsilon$ | Norm identity |
|---|---|---|---|
| 2 | $(n+1)(n+2)$ | $2n+3+2\sqrt R$ | $(2n+3)^2-4R=1$ |
| 4 | $s^2-1$, $s=n^2+5n+5$ | $s+\sqrt R$ | $(n+1)(n+4)=s-1, (n+2)(n+3)=s+1$ |

The first $R$ lies strictly between $(n+1)^2$ and $(n+2)^2$, the second strictly between $(s-1)^2$ and $s^2$. Thus the field has degree two in both cases. Also $R$ is even and $2T<\varepsilon<2T^2<R-1$ in the gap-four case. At gap two $2T<\varepsilon<4(n+2)<R-1$ and again $\varepsilon<2T^2$.

Set $\alpha=y+x\sqrt R$, $k=\lfloor\log\alpha/\log\varepsilon\rfloor$ and $\beta=\alpha\varepsilon^{-k}$. Then $1\le\beta<\varepsilon$, and $\beta$ is an algebraic integer of norm $1-R$. We have $1\le k\le n/2$. Indeed $\alpha>\sqrt{n!}\ge2^{(n-1)/2}>2T^2$, while $\alpha\le2\sqrt{2RF}\le2\sqrt2\thinspace T^2 T^{n/2}<(2T)^{n/2}$ for $n\ge10^9$. For these comparisons, $2^{(n-1)/2}/T^2$ increases for $n\ge10^9$ and already exceeds $2\sqrt2$ at $10^9$.

**The 2-adic lower bound.** Write $m=v_2(F)$ and fix a prime of $K$ over 2. Normalize its valuation by $v(2)=1$. Each odd square root of 1 modulo $2^m$ is congruent to $1$ or $-1$ modulo $2^{m-1}$, because one of its two adjacent even integers has 2-adic valuation exactly one. Choose signs $a,b$ with $y\equiv a, x\equiv b\pmod{2^{m-1}}$ and put $u=a+b\sqrt R$. Its norm $1-R$ is odd, so $v(u)=0$. The difference $\alpha-u$ lies in $2^{m-1}\mathcal O_K$ and $\alpha>|u|$. Consequently $\alpha/u-1\ne0$ and

$$
v(\alpha/u-1)\ge m-1\ge(127/128)n-8>0.99n.
$$

C5.7 proves the root congruences in Lean. The middle bound sums the first seven floors in Legendre’s formula. With $\eta=u/\beta$, both $\eta$ and $\varepsilon$ are principal units at this prime. Indeed $v(\sqrt R)>0$, the integer term in each displayed $\varepsilon$ is odd, and $\varepsilon^k/\eta=\alpha/u\equiv1$ in the residue field.

**Multiplicatively independent bases.** Use absolute logarithmic Weil heights. The two real embeddings of $u$ have absolute value greater than one. Those of $\beta$ have absolute values $\beta\ge1$ and $(R-1)/\beta>1$. Thus $h(u)=h(\beta)=\tfrac12\log(R-1)$, $h(\eta)\le\log(R-1)<4\ell$, and $h(\varepsilon)=\tfrac12\log\varepsilon<\ell+0.35$.

Suppose $\varepsilon,\eta$ are multiplicatively independent. Apply Bugeaud–Laurent, Théorème 4, to the difference $\varepsilon^k-\eta$, whose valuation equals $v(\alpha/u-1)$ since $v(\eta)=0$. Their common principal-unit exponent is $g=1$. Their field parameter is $q=[\mathbf Q(\varepsilon,\eta):\mathbf Q]/f=2/f\in\lbrace1,2\rbrace$, where $f$ is the local residue degree and $\varepsilon$ generates $K$. Take $H_1=\log A_1=\ell+0.35$ and $H_2=\log A_2=4\ell$. These exceed the respective heights and $(\log2)/q$. The exponents are $k,1$. With $(\mu,\nu,c)=(15,10,18)$ the theorem gives

$$
v(\alpha/u-1)\le {36q^4\over(\log2)^4}H_1H_2
 \max\negthinspace\left\lbrace\log b'+c_0,{15\log2\over q},10\right\rbrace^2,
 \qquad b'={k\over qH_2}+{1\over qH_1},\quad c_0=\log\log2+0.4.
$$

The theorem uses the normalization $v(2)=1$. The height and exponent conventions appear in §2. The constant comes from the table in Théorème 4, journal p. 316, p. 5 of the authors’ version. [Bugeaud and Laurent, J. Number Theory 61 (1996), 311–342](https://doi.org/10.1006/jnth.1996.0152) · [Authors’ text, Théorème 4](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=5)

Set $Q=n/(2H_2)+1/H_1>100$, so $b'\le Q/q$. The worst bound occurs at $q=2$. After multiplying the three entries in the maximum by $q^2$, each increases for $1\le q\le2$, including $q^2(\log(Q/q)+c_0)$ by differentiation. Now $Q/2\le(n+8)/(16\ell)$, $c_0<0.04$, $\log(n+8)<\ell+0.001$, and $\log(16\ell)>\log320>5.76$. All three entries of the maximum at $q=2$ are therefore below $\ell-5.7$. Also $576/(\log2)^4<2500$. Substitution gives

$$
v(\alpha/u-1)<U(n)=10000\ell(\ell+0.35)(\ell-5.7)^2<0.99n.
$$

For the last inequality, at $n=10^9$ one has $20.72<\ell<20.724$ and $U(n)<0.986\cdot10^9$ by substitution. For larger $n$, the logarithmic derivative of $U(n)/n$ is negative, since $1/\ell+1/(\ell+0.35)+2/(\ell-5.7)<1$ and $d\ell/dn=1/(n+4)$. This contradicts the lower bound.

**Multiplicatively dependent bases.** If $\eta$ and $\varepsilon$ are dependent, some nonzero power of $\eta$ is a global unit, so every finite valuation of $\eta$ vanishes and $\eta$ itself is a global unit. Let $\xi>1$ be the least unit greater than one in the chosen real embedding. Such a least element exists because $\varepsilon>1$, and units in a bounded interval $[1,M]$ have bounded integer traces and norms $\pm1$. Division by powers of $\xi$ represents every unit positive in this embedding as an integral power of $\xi$. Its integer trace gives $\xi\ge(1+\sqrt5)/2$, and $\xi\le\varepsilon$. Therefore $\alpha/u=\pm\xi^J$ with $J>0$ since $\alpha>|u|$. As $|u|>1$, $J\le\log\alpha/\log\xi<3n\ell$.

The multiplicative residue group has order 1 or 3, hence $v(\xi^3-1)\ge1/2$. Squaring twice gives $v(\xi^{12}-1)\ge2$ by $v(2w+w^2)\ge\min(1+v(w),2v(w))$. For $v(t-1)>1$, raising $t$ to an odd power preserves $v(t-1)$, and squaring raises it by one. Thus $v(t^J-1)=v(t-1)+v_2(J)$. The algebraic integer $\pm\xi^J-1$ divides $\xi^{12J}-1$, while $0<|N_{K/\mathbf Q}(\xi^{12}-1)|<\xi^{12}$ since the conjugate of $\xi^{12}$ is $\xi^{-12}$. For a nonzero algebraic integer its normalized valuation is at most the base-two logarithm of its absolute norm. It follows that

$$
v(\alpha/u-1)\le v(\xi^{12}-1)+v_2(J)\le12\log_2\varepsilon+\log_2 J<60\ell<0.99n.
$$

Here $\log\varepsilon<3\ell$ and $J<3n\ell<(n+4)^2$. Also $60\log(n+4)/n$ decreases on this range. This includes $\eta=\pm1$ and again contradicts the lower bound.

**Finite range and scope.** Berndt and Galway searched the original equation through $10^9$, leaving $4,5,7$. The only possible starts below $10^9$ are those three, whose endpoints for $d=2,4$ all lie below 12. Of these indices only $5,7$ differ by two and none differ by four. The corresponding squares are $5!+1=11^2$ and $7!+1=71^2$. P2.1 records this published computation. The argument and its constants passed independent AI review. The complete classification has no Lean declaration. The original single-index conjecture remains open. [Berndt and Galway, Ramanujan J. 4 (2000), 41–42](https://doi.org/10.1023/A:1009873805276)

### C5.7 Dyadic signs for two factorial-square roots (formalized)

Plain statement: Suppose $n!+1=m^2$ and $(n+d)!+1=r^2$ with natural
$n,d,m,r$. For every $k\ge0$ such that $2^{k+1}\mid n!$, each of $m,r$ is
congruent to $1$ or $-1$ modulo $2^k$, with the signs chosen independently.
For $n\ge2$ one may use $k=\lfloor n/2\rfloor-1$, since the even factors
of $n!$ supply at least $\lfloor n/2\rfloor$ powers of two.

Proof idea: Divisibility passes from $n!$ to $(n+d)!$. For either root $x$,
$2^{k+1}$ divides $(x-1)(x+1)$. The root is odd. Choose its sign so that
$x\equiv1\bmod4$. Then $(x+1)/2$ is odd. Cancelling the factor of two from
the product and using coprimality forces $2^k\mid x-1$ for this choice of
sign. This also covers $k=0$, for which reduction modulo one is vacuous.

Lean: `Brocard.Analytic.factorial_pair_dyadic_signs` assumes the two
`Brocard.IsSolution` equations and divisibility of $n!$. It proves both
integer congruences with an independent disjunction of signs for each root.
The displayed choice of $k$ follows from the existing
`Brocard.PowerShift.prime_power_in_factorial`.
[Lean proof](../lean/Brocard/Analytic/FactorialPairDyadicSigns.lean)

### C5.8 The numerical logarithmic margin (formalized)

Plain statement: For every real $n\ge10^9$, put $\ell=\log(n+4)$. Then

$$
10000\thinspace\ell(\ell+0.35)(\ell-5.7)^2<0.99n .
$$

Proof idea: For $x=20.724/9$, the Taylor polynomial $\sum_{j=0}^{10}x^j/j!$
is at least $10.0001$ by exact rational arithmetic and is at most $e^x$.
Since $10.0001^9>10^9+4$, this gives $\log(10^9+4)\le20.724$. Put
$t=\log((n+4)/(10^9+4))\ge0$ and $z=1+t/4$. From $0\le\ell\le20.724+t$
one gets $\ell\le20.724z$, $\ell+0.35\le21.074z$ and
$|\ell-5.7|\le15.024z$. The coefficient
$10000\cdot20.724\cdot21.074\cdot15.024^2$ is strictly below $990000000$.
Also $z^4\le e^t=(n+4)/(10^9+4)\le n/10^9$. Multiplying gives the result
on the full half-line, including its lower endpoint.

Lean: `Brocard.Analytic.fixed_gap_log_margin` proves the scalar inequality
directly over the reals. Its sole hypothesis is $n\ge10^9$.
[Lean proof](../lean/Brocard/Analytic/FixedGapLogMargin.lean)
