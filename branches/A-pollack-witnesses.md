# A10.87–A10.96 — Unconditional weighted character bounds for signed shifts

Continuation of [A10.40–49](A-chebotarev-window.md), 2026-12-10. No priority or
novelty claim is made. The concurrent branch research/unclaimed-direction-2026-12-10
at ecdaaf2ea73c279bf9c26c02dc36221e978f4535 reserves A10.51–86, including the
positive-shift class-field method, local frontiers, and forced factorial mass.
We do not duplicate or merge that branch. The new claims begin at 87.
The written deductions below originally awaited fresh independent hostile review.
A10.92 now has a reviewed replacement proof in
[A10.97–102](A-effective-signed-witnesses.md), and A10.95 has separately passed
independent AI hostile review. The other unreviewed deductions retain their
existing status; the finite scans are exact computations. No new conjectural analytic
hypothesis, GRH or abc enters A10.88–90 or A10.95.

Write $w^2=m+c$, $m^2=n!+1$, with signed integer $c$, $|c|\ge2$.
A shift is special if $c=u^2\pm1$ for a positive integer $u$; all such
shifts in the stated range are positive. Put $a=c-1$, $b=c+1$, and

$$
R=\prod_{\ell\mid ab,\ \ell\text{ odd prime}}\ell,\qquad
 S=\prod_{\substack{\ell\text{ odd prime}\cr v_\ell(ab)\text{ odd}}}\ell.
$$

A raw witness is an odd prime $q$ at which both original radicands have
Legendre symbol $-1$ (not zero). Prime passage means the quartic
$(w^2-c)^2-(n!+1)$ has a root modulo every prime at most $n$.
Full local passage means it has a root modulo every positive integer
supported on those primes, allowing the root to depend on the modulus.

### A10.87 Published weighted character theorem

Plain statement: P. Pollack, *Prime splitting in abelian number fields and
linear combinations of Dirichlet characters*, International Journal of
Number Theory 10(4) (2014), 885–903, Theorem 1.4,
[DOI](https://doi.org/10.1142/S1793042114500055),
[author PDF](https://www.pollack-math.net/generalsplit6.pdf).
Theorem 1.4, Definition 1.3, Proposition 3.3, Lemma 3.4 and Section 4
were inspected; the theorem and final proof comparison were also
inspected as PDF page images in the closeout.

A finite group $X$ of primitive Dirichlet characters is multiplied by
taking primitive associates. Write $f=\operatorname{lcm} _ {\chi\in X}f_\chi$,
where $f_\chi$ is the conductor, and assume its exponent divides $k$.
For an integral group-ring form $\xi$ with principal coefficient $+1$
or $-1$, let $L$ bound the sum of absolute coefficients, and let $W$
be the larger weight of the positive and negative parts. The weight of
a form with nonnegative coefficients $a_\chi$ is $\prod f_\chi^{a_\chi}$.
For every $\epsilon>0$ a prime $q\nmid f$ with $\xi(q)\ne0$ satisfies

$$
q\ll_{k,L,\epsilon}W^{1/4}f^\epsilon.
$$

In particular the constant is independent of the cardinality of $X$.
The proof uses Burgess character sums and the Siegel lower bound; no
GRH is assumed. The cited theorem gives no explicit numerical cutoff.

### A10.88 A raw simultaneous witness with a squarefree-kernel bound

Plain statement: for every nonspecial signed integer $c$, $|c|\ge2$,
and every $\epsilon>0$, a raw odd witness satisfies

$$
q\ll_\epsilon S^{1/4}R^\epsilon.
$$

In particular, for every $\eta>0$, $q\ll_\eta |c|^{1/2+\eta}$.

Proof idea: apply the weighted theorem to a length-four detector of
the two negative signs. Enlarge the character group to exclude all
divisors of the original radicands without increasing the weight.

Proof. The rational squareclasses of $a,b$ are nontrivial: an integer
that is a rational square is an integer square. They are distinct since
$(|c|-1)^2<c^2-1<c^2$. Thus $\chi_a,\chi_b,\chi_{ab}$ are distinct
nonprincipal primitive quadratic characters. Let $X$ consist of the
primitive associates of all characters of order dividing two modulo
$M=8R$. Its exponent divides two, and its conductor is $M$: each odd
prime divisor supplies a primitive Legendre character, and there is a
primitive character of conductor 8. The three characters above belong
to this group because their fundamental discriminants divide $M$.

Take

$$
\xi=1+\chi_{ab}-\chi_a-\chi_b.
$$

The principal coefficient is one and length is four. The positive
weight is $f_{ab}$ and negative weight is $f_af_b$. The primitive
product conductor divides the lcm of the two conductors, so
$W=f_af_b$. Because $\gcd(a,b)\mid2$, the odd parts of the conductors
have disjoint support and product $S$. Their two-parts are each at most
8. Thus $W\le64S$. Apply A10.87 with $k=2,L=4$.

At the resulting $q\nmid M$, primitive multiplication agrees with
pointwise multiplication, so

$$
\xi(q)=(1-\chi_a(q))(1-\chi_b(q)).
$$

Nonvanishing is equivalent to both signs being negative. Since
$q\nmid2ab$, this is a genuine raw witness, even if the radicands have
square factors. Finally $S,R\le c^2-1$, and choosing
$\epsilon=\eta/2$ gives the magnitude bound. The weighted Theorem 1.4
is essential: the coarser degree-four splitting-type estimate
$f^{1/2+\epsilon}$ is insufficient when $f$ grows quadratically in $c$.

### A10.89 Unconditional eventual signed subquadratic window

Plain statement: for every $0<\delta<2$ there exists a threshold
$N_\delta$ such that, for $n\ge N_\delta$, $2\le|c|\le n^{2-\delta}$,
prime passage, full local passage, and $c=u^2\pm1$ are equivalent.
In particular, an actual Brown representation $m=w^2+s$, $s\ge2$,
must have $s>n^{2-\delta}$ for sufficiently large $n$, unconditionally.
No effective numerical $N_\delta$ is claimed.

Proof idea: a raw witness excludes the quartic even in the absence
of an actual Brown root, and the exponent can be made strictly
sublinear in $n$. A10.2 supplies the local roots in the special family.

If $q\le n$ then $n!\equiv0\bmod q$, and a root of the quartic requires
$w^2\equiv c-1$ or $c+1\bmod q$, impossible at a raw witness.
Consequently prime passage at a nonspecial shift forces
$n<q\ll_\eta |c|^{1/2+\eta}$. Choose $\eta=\delta/8$; then
$(2-\delta)(1/2+\eta)=1-\delta/4-\delta^2/8<1$.
Uniformity in $c$ gives the contradiction for all sufficiently large $n$.
For a special shift, $u\le\sqrt{n^{2-\delta}+1}$, hence $12u\le n$
eventually. A10.2 supplies roots at every supported prime power, and
CRT combines them. Full local passage implies prime passage.

For an integer radius $X\ge2$ within this eventual window, the survivor
count is exactly $\lfloor\sqrt{X-1}\rfloor+\lfloor\sqrt{X+1}\rfloor-1$:
the two positive square-adjacent families are disjoint since positive
squares cannot differ by 2. All survivors are positive.

Taking $c=-p-1$ for an odd prime $p$ yields
$q\ll_\eta p^{1/2+\eta}$ for the simultaneous witness to $-p,-p-2$.
For fixed $0<\eta<1/2$ this is eventually less than $p$, independently
of its residue class. Only finitely many odd primes can violate
$q<p$. This is not an exact unconditional classification of that
finite exceptional set, nor a proof of the Brocard conjecture.
The previous GRH results have explicit thresholds, unlike this one.

### A10.90 A kernel constraint for polynomial-size offsets

Plain statement: for fixed $K>0,\gamma>0$, a nonspecial shift
$2\le |c|\le n^K$ passing the primes through $n$ satisfies
$S\gg_{K,\gamma} n^{4-\gamma}$.

Proof idea: use $R\le n^{2K}$ in A10.88, raise
$n<C_\epsilon S^{1/4}n^{2K\epsilon}$ to the fourth power, and take
$\epsilon=\gamma/(8K)$. For example the condition
$S\le n^{4-\gamma}$ is eventually impossible by applying the bound
with $\gamma/2$. This strengthens magnitude-only estimates when the
radicands have large square factors. No probability or equidistribution
claim about factorials enters the proof.

### A10.91 Tatuzawa's almost-effective lower bound

Plain statement: for each $0<\theta<1/2$, the nonprincipal primitive real
characters of conductor $D\ge\max(e^{1/\theta},e^{11.2})$ satisfy
$L(1,\chi)>0.655\theta D^{-\theta}$, with at most one exception.
T. Tatuzawa, *On a Theorem of Siegel*, Japanese Journal of Mathematics
21 (1951), 163–178, Theorem 2, printed p. 164,
[DOI](https://doi.org/10.4099/jjm1924.21.0_163).
The theorem-page text was inspected in the original article's indexed PDF
(page 2); the full PDF endpoint failed in the closeout. The formula is
also confirmed by [Hoffstein, On the Siegel–Tatuzawa theorem (1980),
p. 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa38/aa3829.pdf#page=1).
For bounded conductors finite evaluation and nonvanishing give an
effective positive lower constant. No exceptional character is asserted
to exist.

### A10.92 Effective tail with at most one exceptional prime

Plain statement: the proof of A10.88 can be made effective outside at
most one possible positive fundamental discriminant for $c^2-1$,
for each fixed rational $0<\epsilon<1/3$. For $c=-p-1$, $p$ odd prime,
this leaves at most one exceptional $p$ beyond an effective threshold.
The reviewed replacement proof is A10.98–100. Constants are effectively
computable, independently of identifying the exception, but have not been
numerically evaluated.

Proof idea: keep the absolute Burgess tail in the single positive-character
residue, avoiding an $L$-value lower bound at that intermediate step.
The conductor budget $W\le8f$ allows $\eta=\epsilon$, and the specialized
Euler quotient is supported only at primes dividing $f$ if there is no
raw witness. A10.98 gives the effective upper bound with
$\kappa=\epsilon^2/80$. Use the all-conductor Tatuzawa Theorem 1 (A10.97)
only in the final comparison, with $\theta=\kappa/8$. The explicit divisor
budget and terminating bounded-conductor search in A10.99 give
$q\le C_\epsilon S^{1/4}R^\epsilon$ outside at most one positive
fundamental discriminant. The full constant ledger and exceptional-set
definition are recorded there. This replacement supersedes the original
unreviewed parameter sketch; it does not exclude an exceptional character
or give an upper bound for its conductor.

The map from odd primes $p$ to the positive squarefree kernel of
$p(p+2)$ is injective. If $p<r$ had the same kernel, $r$ would
divide $p+2$, so $r=p+2$; then $p$ divides $r+2=p+4$, impossible.
The discriminant uniquely determines the kernel. Thus at most one
prime can belong to the exceptional character's family.

For general signed offsets the exceptional kernel $d>1$ restricts
them to $c^2-dv^2=1$. Positive norm-one units $c+v\sqrt d$,
with $c,v>0$, are at most $2X$ for $c\le X$. The ratio of any two
ordered distinct such units is an element of $\mathbb Z[\sqrt d]$
of norm one and greater than one, so it is at least $2+\sqrt3$
(its integer real coefficient is at least 2). Thus at most
$2\log(2X)/\log(2+\sqrt3)$ signed offsets in $2\le|c|\le X$
belong to the exceptional family. This is not a count of actual
local survivors; the bound does not identify the exceptional kernel.

### A10.93 Finite witness scan through 100 million

Plain statement: for all primes $p\le10^8$, $p\equiv5,7\bmod8$,
the least raw odd witness $q$ for $-p,-p-2$ exists at most 1000.
There are 2,880,940 rows; the only $q\ge p$ exceptions are
$(5,13),(7,19),(13,37)$. The maximum least witness is 331, first
at $p=42490573$.

Proof idea: full Eratosthenes and Euler criterion versus an independent
odd segmented sieve with trial-divided base primes and explicit sets
of square residues (including zero). The ordered rows agree. The
65,535 prefix reproduces A10.42's 3,292-row hash exactly.
The complete row digest is
11c32e0e9acf72f39fc13f878e93205b9b7e22f13c8c149c830980059c2b31fe.
This finite result does not bridge to A10.88's unknown threshold.

### A10.94 Finite signed witness scan through ten million

Plain statement: for all integer shifts $2\le|c|\le10^7$, the only
shifts without a raw odd witness at most 1000 are the 6,323 positive
special shifts. The maximum least witness is 293 for negative shifts
(first at $c=-6641898$), and 307 for positive nonspecial shifts
(first at $c=5126644$). Thus for $n\ge307$ every nonspecial signed shift
in this range fails prime passage. All 6,323 special shifts pass
the prime tests; full local passage follows for each when
$n\ge12\lfloor\sqrt{10^7+1}\rfloor=37944$ by A10.2.

Proof idea: Method A marks the entire signed interval by forbidden
residue classes, overwriting in descending prime order. Method B
independently finds the first witness using explicit square-residue
sets, recognizing specials by exact integer square roots. The
absence of a witness for specials also follows mathematically.
The 19,999,998 ordered rows agree. Row hashes (increasing magnitude
separately per sign, ASCII c,q lines, zero for specials):
negative 6d38306a502e928fa4adff91b4d7efb587d46d1df73689d78e3e8d5d31349d8e;
positive 0e5c7c58d36b443003a0114c03f3a5a8197b29e427ff974c70e55df12bf4bbb0.

Reproduce both claims:

    python3 scripts/arithmetic/pollack_witness_scan.py --prime-limit 100000000 --shift-limit 10000000 --cap 1000 > /tmp/a10-pollack.json
    cmp /tmp/a10-pollack.json docs/data/a10-pollack-witnesses.json

The full replay on Python 3.13.5 during the 2026-12-10 closeout
matched the original report byte for byte. Neither computation
scans factorial roots or proves an analytic cutoff.

### A10.95 Elementary elimination of nonsquarefree companions

Plain statement: if $p\equiv5,7\bmod8$ is prime, $p+2\le n$,
$m^2=n!+1$, and $m=w^2+p+1$, then $p+2$ is squarefree.
Consequently A10.15 implies that any actual close lower-square
configuration with $n\ge32$ has $s=p+1$, $p+2$ squarefree and
all its prime divisors satisfying $(2/q)=1$ by A10.8.

Proof idea: a small positive difference between the squarefree kernel
and its preceding square has a prime divisor at which both original
negative radicands are nonsquares in the local field. A factorial
valuation margin transfers this obstruction to a prime power.

Suppose $p+2=t^2b_0$ with $b_0$ squarefree and odd $t\ge3$.
Set $d=pb_0$, $x=\lfloor\sqrt d\rfloor$, $N=d-x^2$.
The integer $d$ is squarefree and not a square, and $1\le x<p$.
Since $N\le2x$,

$$
0<N<2\sqrt d<2(p+1)/3<p.
$$

As $d\equiv p(p+2)\equiv3\bmod4$, write $N=2^e A$ with $A$ odd.
For even $x$, $e=0$ and $A\equiv3\bmod4$; for odd $x$, $e=1$.

We claim $(-p/A)=-1$ (Jacobi symbol). Indeed $A\equiv -x^2/2^e\bmod p$,
so quadratic reciprocity gives

$$
(-p/A)=(A/p)(-1/A)^{(p+1)/2}.
$$

For $p\equiv7\bmod8$ the sign factor is 1 and
$(A/p)=(-1/p)(2/p)^e=-1$. For $p\equiv5\bmod8$ we have
$(A/p)=(-1)^e$. Here $A\equiv3\bmod4$ for $e=0$, and
$A\equiv1\bmod4$ for $e=1$ because $d\equiv3\bmod8$.
Thus the Jacobi symbol is negative in both cases.
Some odd prime $q\mid A$ satisfies $(-p/q)=-1$, with $q\le N<p$.

Write $p+2=q^r u$, $q\nmid u$. If $r$ is odd, $-(p+2)$ has odd
valuation. If $r$ is even, $q\nmid b_0$, so $q\nmid d$ and
$d\equiv x^2\bmod q$ is a nonzero square. Since $(-p/q)=-1$ and
$(-p)(-b_0)=d$, we have $(-b_0/q)=-1$. The normalized unit $-u$
differs from $-b_0$ by a nonzero square modulo $q$, so
$(-u/q)=-1$. This includes $r=0$.

In all cases $E=v_q(n!)>r$: for $r=0$ this is immediate;
for $r=1$ the proper odd divisor $q<p$ of $p+2$ has
$(p+2)/q\ge3$; for $r\ge2$ use $q^r\le p+2\le n$ and
$E\ge1+q+\cdots+q^{r-1}>r$. At a purported quartic root modulo
$q^{r+1}$, the product
$(w^2+p)(w^2+p+2)$ is zero modulo $q^{r+1}$.
The first factor is a unit, since $-p$ is a nonsquare modulo $q$.
The second must therefore be zero modulo $q^{r+1}$, requiring
$w^2\equiv-q^ru\bmod q^{r+1}$. That is impossible for odd $r$,
and for even $r$ the nonzero normalized unit is a nonsquare.
This proves even the exclusion of full local passage for that
exceptional offset, hence the actual configuration is impossible.
The witness need not be a raw prime witness: it may be a prime-power
obstruction at a divisor of the removed square factor.

Supplementary finite check: the negative-norm construction was checked
on all 1,214 nonsquarefree companions through $p=100000$, with
866 raw-prime and 348 square-factor witnesses (maximum valuation 6).
A separate SymPy Jacobi/Legendre calculation agreed on the category
counts in the expansion. The committed trial-division/Euler script
was replayed byte for byte at closeout. The universal proof is
separate from this numerical check.

    python3 scripts/arithmetic/pollack_companion_check.py --limit 100000 > /tmp/a10-companion.json
    cmp /tmp/a10-companion.json docs/data/a10-pollack-companion.json

### A10.96 Signed algebraic bridge in Lean

Plain statement: if a prime $q\le n$ makes both signed radicands
nonsquares in ZMod q, no square can occur at the given signed shift
of a Brown root. The witness property is a theorem argument, not an axiom.

Proof idea: unpack the witness, install the primality instance and apply
A10.1. Lean: Brocard.RootShift.signed_square_excluded_of_witness in
lean/Brocard/Arithmetic/SignedPollackBridge.lean. This is only an
algebraic implication, not a formalization of Pollack or Tatuzawa.
The declaration passed the pinned project build and axiom audit. The formal result covers exactly the statement above.

## Evidence and integration

The previously conditional exact close-window classification remains
valuable because its explicit thresholds are fully joined to a finite
certificate. The new unconditional asymptotic theorem leaves an
unbounded-in-practice finite interval, and the exact unconditional
classification is open. The special upper family is a genuine local
blind spot, not evidence of actual Brown configurations. The concurrent
A10.51–86 branch develops global mass tests and is not modified here.

At the original closeout, no independent subagent or fresh referee was available in the
expansion/closeout environment. Direct private Git checkout and parent
workspace rules were unavailable; the authenticated GitHub integration
was used for source access and publication. Python 3.13.5 replayed the
original scripts and reports; the full pinned Python test, Ruff, mypy
and Lean gates were not run. The two exact large scans have two distinct
methods and were recorded as computed; the other new deductions were then
heuristic pending independent hostile review, except the two published inputs.
The subsequent A10.92/A10.95 review updates are stated below.
No novelty claim, new human review or new formalized claim is made.

Subsequent review, 2026-12-10: the side branch
`research/side-effective-signed-witness-exception` supplies a complete reviewed
replacement for A10.92 and an independent hostile review of the universal
A10.95 proof. Those two claims are now `derived`; the historical environment
record above describes their earlier closeout. The new review, exact finite
replays and current limitations are recorded in
[the verification note](../docs/research/A10-effective-witness-verification.md).
