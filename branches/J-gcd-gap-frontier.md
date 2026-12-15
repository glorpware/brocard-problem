# Common divisors, radicals and the closest powers to a factorial

Fix a degree $k\ge2$, put $F=n!$, and consider positive integers $m$ with
$X=m^k\ne F$. Write

$$
D=|X-F|,\qquad g=\gcd(F,X)=\gcd(F,D),\qquad H=\max(F,X),\qquad L=\log F.
$$

The question is how much a large common divisor costs when a perfect power
approximates a factorial. Consider limiting values
$\gamma=\lim\log g/L$ and $\delta=\lim\log D/L$ as $n\to\infty$.
Under ordinary integer abc the exact asymptotic lower boundary is

$$
\boxed{\delta=1-\frac1k+\frac\gamma k.}
$$

Every point on or above this line, up to $\delta=1$, is attainable on **both**
sides of the factorial by a construction that does not assume abc. The abc
hypothesis excludes limiting pairs below the line. At the lower boundary, the primes
larger than $n$ in the base and the gap have a determined logarithmic mass.
This also determines the smallest gaps when the radical of the gap is restricted.

This is the J8 continuation of the existing J7 results. The finite lower bound
was already used in J7.1–J7.2; its complete Lean proof is added here. The full
attainable region, uniform lattice construction, stability bound and radical
constraint are the research results of this branch. This description is a
comparison with recorded repository content, not a claim of literature novelty.
The [branch and literature audit](../docs/research/gcd-gap-construction.md#6-literature-and-branch-overlap-audit)
states the scope of the search.

## Notation and evidence

Let $R_n=\prod_{p\le n}p$ and $\vartheta(n)=\log R_n$, with all products over
primes. For a positive integer $z$, write

$$
r_n(z)=\prod_{\substack{p\mid z\cr p>n}}p,\qquad
s_n(z)=\prod_{\substack{p>n\cr v_p(z)=1}}p,\qquad
\ell_n(z)=\prod_{p>n}p^{v_p(z)}.
$$

The unrestricted radical is $\operatorname{rad}(z)=\prod_{p\mid z}p$;
$\operatorname{rad}(1)=1$. Empty products equal one. We use only
$R_n\le4^n$ and $\log(n!)/n\to\infty$ for the growth comparisons below.
No prime number theorem is needed for these results.

Ordinary abc is always a hypothesis, with constants whose numerical sizes are
unspecified. The two registered Lean theorems concern the finite and uniform
lower bounds. The asymptotic constructions and radical statements have written
proofs and separate AI referee reports; they are not covered by the Lean theorem.
Finite computations check the integer constructions, not abc or a limit.

### J8.1 A complete finite gcd-sensitive abc bound

**Plain statement:** Assume ordinary abc. For every $\varepsilon>0$ there is a
constant $C\ge1$, independent of $n,m,k$, such that for every $n\ge0$, $m>0$,
$k\ge2$ and $m^k\ne n!$, with $a=1/(1+\varepsilon)$,

$$
D\ \ge\ \frac{g^{1-a+1/k}H^{a-1/k}}{C^a R_n}. \tag{1}
$$

This retains the additional factor $g^{1/k}$ missing from the earlier
Lean statement E1.2. It is the bound already implicit in the written J7.1 proof.

**Proof idea:** Divide $F,X,D$ by $g$ to obtain an ordered positive coprime abc
triple of height $H/g$. All primes at most $n$ cost one factor $R_n$ in its
radical. Put $Q=r_n(m)$. Every prime of $Q$ is absent from $F$ and $g$, so
$Q^k\mid X/g$, giving $Q\le(H/g)^{1/k}$. The radical of the normalized triple
is at most $R_nQ(D/g)$. Applying abc and taking its $a$-th power gives
$(H/g)^{a-1/k}\le C^aR_n(D/g)$, which rearranges to (1). The Lean proof
checks the divisibility and gcd normalization, the abc application, and the
real-power rearrangement.

**Lean:** [GcdGapFrontier.lean](../lean/Brocard/Geometry/GcdGapFrontier.lean),
`Brocard.GcdGapFrontier.factorial_power_gap_of_abc`.
The declaration keeps `habc : Brocard.AbcBound` explicit. See the
[verification report](../docs/research/gcd-gap-verification.md) for build and
axiom-audit evidence.

### J8.2 The uniform eventual lower bound

**Plain statement:** Assume ordinary abc. For every $\eta>0$ there is an $N$
such that for every $n\ge N$, every positive integer $m$, and every $k\ge2$,

$$
|m^k-n!|\ \ge\ (n!)^{1-1/k-\eta}\gcd(n!,m^k)^{1/k}. \tag{2}
$$

The threshold is uniform in the base and the exponent. It is not asserted to
be effectively computable from ordinary abc. In particular, for a fixed $k$
and any sequence with $\log g/\log F\to\gamma$,

$$
\liminf_{n\to\infty}\frac{\log D}{\log F}
\ge1-\frac1k+\frac\gamma k. \tag{3}
$$

**Proof idea:** Choose $a<1$ sufficiently close to one, with $a>1/2$.
In (1), use $H\ge F$, $g^{1-a}\ge1$, and
$C^aR_n=F^{o(1)}$. Choose $1-a$ and the latter error so that their sum is less
than $\eta$. For $n\ge2$, a prime of valuation one in $n!$ excludes $n!=m^k$;
this is the existing J1.2 theorem. The logarithmic consequence follows by
fixing $\eta$, taking a limit inferior, and then letting $\eta$ decrease to zero.

**Lean:** [UniformGcdGap.lean](../lean/Brocard/Geometry/UniformGcdGap.lean),
`Brocard.GcdGapFrontier.eventually_factorial_power_gap_of_abc`.
The verification scope is recorded in the
[verification report](../docs/research/gcd-gap-verification.md).

### J8.3 Uniform attainment by rounding on a divisor lattice

**Plain statement:** Fix $k\ge2$. For every $n\ge2$ and every real
$\gamma\in[0,1]$, define

$$
h=h(n,k,\gamma)=\prod_{p\le n}p^{\lfloor\gamma v_p(F)/k\rfloor},
\quad Y=F/h^k,\quad t=\lfloor Y^{1/k}\rfloor,\quad m_-=ht,\quad m_+=h(t+1).
$$

The two powers lie strictly below and above $F$. Under abc, uniformly for
$\gamma\in[0,1]$ as $n\to\infty$,

$$
\frac{\log\gcd(F,m_\pm^k)}{L}=\gamma+o(1),\qquad
\frac{\log|m_\pm^k-F|}{L}=1-\frac1k+\frac\gamma k+o(1). \tag{4}
$$

Also $m_\pm^k/F\to1$ uniformly in $\gamma$, without abc. Uniformity permits
arbitrary varying parameters $\gamma_n\in[0,1]$; it does not permit a growing
$k$ in this statement.

**Proof idea:** Rounding valuations gives the exact estimate

$$
0\le\gamma L-k\log h<k\vartheta(n)=o(L). \tag{5}
$$

The quotient $Y$ is not a $k$-th power, because $F$ is not. A prime in
$(n/2,n]$ has valuation one in $F$ and zero in $h$, so $Y>n/2$ for $n\ge2$.
Consequently both rounded quotients are positive and have ratio to $Y^{1/k}$
tending to one uniformly. Factoring the difference of $k$-th powers gives

$$
0<D_-\le k hF^{1-1/k},\qquad
0<D_+\le k2^{k-1}hF^{1-1/k}. \tag{6}
$$

Since $h^k$ divides both $F$ and $m_\pm^k$, their actual gcd $g_\pm$ satisfies
$g_\pm\ge h^k$. Equations (2), (5), and (6) squeeze both logarithmic quantities
to (4). More explicitly, for any fixed $\eta>0$, (2) and (6) give
$\log g_\pm/L\le\gamma+k\eta+o(1)$, uniformly in $\gamma$, while (5) supplies
the uniform lower bound. Taking $\eta\downarrow0$ proves the assertion.
The [detailed rounding proof](../docs/research/gcd-gap-rounding-proof.md)
also records a finite abc-dependent upper bound on the extra gcd $g/h^k$.

The actual gcd need not equal $h^k$ at finite $n$. The next construction
prescribes it exactly. Neither formula (4) nor (6) gives a numerical cutoff
for a claimed closeness to the limiting line.

### J8.4 The complete attainable region, with exact common divisors

**Plain statement:** For a fixed $k\ge2$ and each pair

$$
0\le\gamma\le1,\qquad
1-\frac1k+\frac\gamma k\le\delta\le1, \tag{7}
$$

there exist positive integer sequences $m_-(n),m_+(n)$ for all sufficiently
large $n$, without assuming abc, such that

$$
m_-^k<F<m_+^k,\quad m_\pm^k/F\to1,\quad
\frac{\log\gcd(F,m_\pm^k)}L\to\gamma,\quad
\frac{\log|m_\pm^k-F|}L\to\delta.
$$

Both gcds are exactly an explicitly chosen $h_n^k$. Under ordinary abc,
the region (7) is exactly the set of attainable limiting pairs, separately
for the two signs. The endpoints $\gamma=1$ and $\delta=1$ are included even
though the constructed gaps satisfy $D=o(F)$.

**Proof idea:** A residue class coprime to the factorial gives exact control
of its gcd with a power. Let $R=R_n$, and for sufficiently large $n$ set

$$
c_n=\frac{k\log(nR^2)}L,\quad
\theta_n=\min(\gamma,1-c_n),\quad
h=\prod_{p\le n}p^{\lfloor\theta_n v_p(F)/k\rfloor},\quad y=F^{1/k}/h.
$$

Here $c_n\to0$, $k\log h/L\to\gamma$, and $y\ge nR^2$. Put

$$
B=R+\frac{F^{\delta-1+1/k}}{nh}.
$$

Choose $t_+\equiv1\pmod R$ in $[y+B,y+B+R)$ and $t_-\equiv1\pmod R$
in $(y-B-R,y-B]$. Because $B/y\le3/(2n)$, both are positive and satisfy
$t_\pm/y\to1$. For $m_\pm=ht_\pm$, the gcds are exactly $h^k$.
The gaps are bounded above and below by positive constants depending only
on $k$ times $hBF^{1-1/k}$. If
$e=\delta-(1-1/k+\gamma/k)\ge0$, then $\log B/L\to e$; this gives the
required gap exponent. These estimates include all boundary cases.

For the converse, $1\le g\le F$ and $D=o(F)$ give $0\le\gamma,\delta\le1$,
and (3) gives the remaining inequality. The
[complete construction proof](../docs/research/gcd-gap-construction.md)
states all finite bounds and the floor/ceiling formulas; the
[independent review](../docs/research/gcd-gap-construction-review.md)
checks exact gcds, endpoints and quantifiers.

### J8.5 The excess gap bounds the loss of distinct prime factors

**Plain statement:** Fix $k\ge2$ and assume abc. Suppose $m^k/F\to1$ and
the logarithmic gcd and gap ratios tend to $\gamma,\delta$. Write

$$
\sigma=\delta-\left(1-\frac1k+\frac\gamma k\right)\ge0.
$$

Then the following two quantities are nonnegative and satisfy

$$
\limsup\frac{
\log\big((X/g)^{1/k}/r_n(m)\big)
+\log\big((D/g)/r_n(D)\big)}L\le\sigma. \tag{8}
$$

Replacing both radicals $r_n$ by the products $s_n$ of primes occurring
exactly once gives the same bound with $2\sigma$ on the right. At the
boundary $\sigma=0$, in particular,

$$
\frac{\log r_n(m)}L,\ \frac{\log s_n(m)}L
\longrightarrow\frac{1-\gamma}{k},\qquad
\frac{\log r_n(D)}L,\ \frac{\log s_n(D)}L
\longrightarrow(1-\gamma)\left(1-\frac1k\right). \tag{9}
$$

The same exponents hold for the full parts $\ell_n(m)$ and $\ell_n(D)$.
The contributions from primes at most $n$ to $m$ and $D$, counting
multiplicity, consequently have exponents $\gamma/k$ and $\gamma$.

**Proof idea:** The normalized abc triple gives

$$
\log(r_n(m)r_n(D))\ge a\log(H/g)-a\log C-\vartheta(n).
$$

The exact bounds $r_n(m)^k\le X/g$ and $r_n(D)\le D/g$ show that both
losses in (8) are nonnegative. Their sum is at most

$$
\log D+\frac1k\log X
-\left(1+\frac1k-a\right)\log g-a\log H
+a\log C+\vartheta(n). \tag{10}
$$

Divide by $L$, take the limit superior for each fixed $a<1$, then take
$a\uparrow1$. For primes occurring once, compare exponents to get
$r_n(z)^2\le\ell_n(z)s_n(z)$. Since
$\ell_n(m)^k\le X/g$ and $\ell_n(D)\le D/g$, the new loss is at most twice
the old loss for each term. This proves (8)–(9).

Since primes at most $n$ add at most $\vartheta(n)=o(L)$ to a radical, the
boundary also gives

$$
\frac{\log\operatorname{rad}(D)}{\log D}
\longrightarrow\frac{(k-1)(1-\gamma)}{k-1+\gamma},\qquad
\frac{\log\operatorname{rad}(m)}{\log m}\longrightarrow1-\gamma. \tag{11}
$$

At $\gamma=1$, exponent zero means $F^{o(1)}$; it does not mean boundedness,
absence of large primes, or a radical equal to one. The
[detailed proof](../docs/research/gcd-gap-rounding-proof.md) includes (10).

### J8.6 The least gap with a prescribed radical budget

**Plain statement:** Fix $k\ge2$ and $0<\rho\le1$. Let $A^+ _ {k,\rho}(n)$
be the least positive gap $D=m^k-F$ satisfying
$\operatorname{rad}(D)\le D^\rho$; define $A^- _ {k,\rho}(n)$ with
$D=F-m^k>0$ and $m\ge1$. Both admissible sets are nonempty for all sufficiently
large $n$, unconditionally. Under ordinary abc,

$$
\boxed{\frac{\log A^\pm_{k,\rho}(n)}{\log(n!)}
\longrightarrow\frac{k-1}{k-1+\rho}.} \tag{12}
$$

For example, for squares and the constraint
$\operatorname{rad}(D)\le\sqrt D$, the minimum on either side is
$(n!)^{2/3+o(1)}$.

**Proof idea:** Put $b=a-1/k\in(0,1)$ and $A=C^aR_n$.
The radical version of J7.1 gives
$H^b\le A g^b r_n(D)$. Because $g r_n(D)\mid D$,

$$
H^b\le A D^b r_n(D)^{1-b}
\le A D^b\operatorname{rad}(D)^{1-b}.
$$

Thus for $n\ge2$ each admissible gap, on either side, satisfies the finite bound

$$
\frac{\log D}L\ge
\frac{b-\log A/L}{b+(1-b)\rho}. \tag{13}
$$

Taking $n\to\infty$ and then $a\uparrow1$ proves the lower limit in (12).
For the upper bound choose any $0<\rho'<\rho$ and use the unconditional
exact-gcd boundary construction from J8.4
with

$$
\gamma=\frac{(k-1)(1-\rho')}{k-1+\rho'}.
$$

Every prime in $g$ is at most $n$, so
$\operatorname{rad}(D)\le R_n(D/g)$. Its radical ratio therefore has limit
superior at most $\rho'$, without abc. Thus the actual inequality
$\operatorname{rad}(D)\le D^\rho$ holds eventually. Its gap exponent is
$(k-1)/(k-1+\rho')$. The constructions exist on both sides; taking
$\rho'\uparrow\rho$ proves the upper limit and unconditional eventual
nonemptiness. Only the matching lower bound in (12) needs abc.

The endpoint $\rho=0$ is excluded: its exact constraint forces $D=1$, which
is eventually impossible under abc. A limiting radical ratio of zero is
a different assertion and is realized by J8.4. Also,
$\operatorname{rad}(D)\le\sqrt D$ does **not** say that every prime in $D$
occurs at least twice. Small primes with large exponents can compensate for
large primes occurring once. Therefore the exponent $2/3$ here is consistent
with J7.2's exponent $1$ for powerful shifts.

### J8.7 Two independent exact computations of the rounded constructions

**Plain statement:** The recorded finite run constructs the J8.3 points at
the indices, degrees and rational parameters listed in
[summary.json](../docs/computations/gcd-gap-frontier/summary.json). Two
independent implementations agree on every factorial, lattice divisor,
root, base, gap and gcd. Exact integer checks verify the strict brackets,
divisibility and the two bounds (6). The
[computation README](../docs/computations/gcd-gap-frontier/README.md) records
the range, commands and exact-output hash.

**Proof idea:** The primary implementation uses a sieve, Legendre valuations,
integer Newton roots and the standard-library gcd. The reference implementation
uses trial-factorization of each factorial factor, an iterated product, binary
root search and the Euclidean algorithm. Comparisons use full integers; SHA-256
hashes summarize them reproducibly. An exhaustive small root-domain check
independently verifies the root routine. No factorization of the large gaps is
needed. Logarithmic CSV columns are approximate visual diagnostics and are
not acceptance conditions for an asymptotic theorem or the abc hypothesis.

## Relevance, limitations and next steps

For squares the smallest gap exponent rises from $1/2$ at gcd exponent zero
to $1$ at gcd exponent one. This explains exactly how increasing the common
factor worsens the best possible logarithmic approximation. The radical result
turns the tradeoff into an optimization theorem, with a sharp interpolation
between unrestricted gaps and gaps of very small radical.

For an actual Brocard solution, $D=1$ and $g=1$. The conditional lower bound
therefore recovers eventual exclusion, already known in this repository under
abc. These results supply neither an effective numerical cutoff nor a proof
that $n=4,5,7$ are the complete list. The constructions use varying shifts and
do not construct new Brown pairs.

The exact-gcd construction uses progression spacing $R_n$ and is intended
to prove existence on a logarithmic scale. The rounded construction is much
more practical computationally but only controls the actual gcd
asymptotically under abc. Fixed $k$ is essential in the attainment and
optimization statements; the existing growing-exponent analysis remains J7.6.

A direct continuation would formalize the valuation-rounding and exact-gcd
construction, or derive effective errors after supplying an explicit abc
constant. Neither is assumed by the present asymptotic statements.

## Continuation: counting and distribution

[J8.8–J8.14](J-gcd-gap-counting.md) develop exact interval gcd counts,
product-law approximation, rare gcd tails, the conditional moment transition,
a Dickman limit, and bounds for radical-constrained counts. Written proofs
await independent review; the finite count comparison is computed.

## Continuation: smooth-part mass and sharp radical projections

[J8.15–J8.19](J-gcd-gap-smooth-mass.md) prescribe the full small-prime mass
polytope by local lifting and CRT, classify both radical projections under
abc, and attain their simultaneous minimal-sum face. They also establish
bounded-gap positive-density local indices and record a separate density-one
extension using a stated external theorem. Written proofs await independent
review; the dual finite construction checks are computed.

## Continuation: rough-squarefree gaps and the joint radical interior

[J8.20–J8.26](J-gcd-gap-rough-squarefree.md) prove a base-squarefreeness
and critical gap-square dichotomy under ordinary abc, an unconditional
quadratic near-root norm-count bound and rough-squarefree interior region,
and an all-index squarefree quadratic gap count. The full joint radical
spectrum follows under the explicitly additional bounded-degree Vojta
counting conjecture. This stronger hypothesis is not part of
`Brocard.AbcBound`. Written proofs await independent review; exact dual
arithmetic checks are recorded in J8.26.

## Research closeout

[Final closeout and complete finite replay](../docs/research/gcd-gap-final-2026-12-10.md)
consolidates J8.1–J8.26, the original verified results and the provisional
continuations. All four computation suites reproduced their committed
output blobs. The critical gap-square tail remains open under ordinary
abc alone. No further verification status is promoted.
