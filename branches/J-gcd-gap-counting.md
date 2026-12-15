# J8 continuation: interval counts, local distributions and moments

**Evidence:** J8.8–J8.13 are written derivations awaiting an independent hostile
referee and are registered as heuristic. J8.14 is a finite computation with
two distinct integer methods. The existing formalized J8.1–J8.2 are used
with their explicit ordinary abc hypothesis and are not changed. No claim
of literature priority, new Brown pair, or effective abc cutoff is made.

## Setup

Write $F=n!$, $L=\log F$, $R=\prod_{p\le n}p$, $X=m^k$,
$G=\gcd(F,X)=\gcd(F,|X-F|)$ and $D=|X-F|$. Here $n\ge2$, $m\ge1$,
$k\ge2$, and primes in products are at most $n$ unless stated otherwise.
Set $a_p=v_p(F)$ and $c_p=\lceil a_p/k\rceil$.
For all asymptotics involving a fixed degree, let $n\to\infty$ with
$k$ fixed. The finite formulas and the indicated probability approximation
allow varying $k$. The prime number theorem (PNT) is used only for the
refined error size and the subcritical moment constant; the factorial-scale
laws need only $\log R=o(L)$ and the subfactorial size of the error budget.

### J8.8 Exact gcd-stratum count

Plain statement: for a divisor $d\mid F$ with $b_p=v_p(d)$, the stratum
$G=d$ is nonempty among positive bases iff each $b_p$ equals $a_p$ or
is a multiple of $k$. Define

$$
h_d=\prod_p p^{\lceil b_p/k\rceil},\qquad Q_d=\prod_{b_p<a_p}p.
$$

For admissible $d$, $G=d$ iff $m=h_dt$ with $t\ge1$ and
$\gcd(t,Q_d)=1$. For integer $0\le A<B$ and $W=B-A$,

$$
N_d(A,B)=\sum_{q\mid Q_d}\mu(q)
\left(\left\lfloor\frac{B}{h_dq}\right\rfloor-
\left\lfloor\frac{A}{h_dq}\right\rfloor\right),
\quad
\left|N_d-W\thinspace w_d\right|\le 2^{\omega(Q_d)},\quad
w_d=\frac1{h_d}\prod_{p\mid Q_d}(1-1/p).
\tag{1}
$$

For an inadmissible $d$ (including any nondivisor of $F$), $N_d=0$.

Proof idea: $v_p(G)=\min(a_p,k v_p(m))$; a nonsaturated
valuation prescribes $v_p(m)=b_p/k$ exactly, whereas saturation
prescribes $v_p(m)\ge c_p$. These conditions are exactly $h_d\mid m$
and the stated coprimality of the quotient. Taking $m=h_d$ realizes
every admissible stratum somewhere, not necessarily in a particular
short interval. Apply inclusion-exclusion to the prime divisors of
$Q_d$. The difference between each floor difference and $W/(h_dq)$
has absolute value less than one, which proves (1). The factors of
$h_d$ and $Q_d$ need not be coprime; the test is on $m/h_d$.

The number of admissible gcds is $\prod_p(c_p+1)$: the choices are
$0,k,\ldots,k(c_p-1)$ and $a_p$, disjoint even when $k\mid a_p$.
This is the local valuation lock J2.1 extended to the saturated case.
It differs from counting $m^2-t^2=F$ with prescribed $\gcd(m,t)$ (N4).
An uncompiled standalone scalar Lean attempt is in
[lean/GcdIntervalDraft.lean](../lean/GcdIntervalDraft.lean); it does not
formalize (1) or claim a successful build.

### J8.9 Uniform product-law approximation

Plain statement: sample $m$ uniformly from any integer interval $(A,B]$
of length $W\ge1$. Let $V_p$ be independent geometric variables on
$\mathbb Z_{\ge0}$ with $\Pr(V_p\ge j)=p^{-j}$. Put

$$
\widetilde G=\prod_{p\le n}p^{\min(a_p,kV_p)},\qquad
E_{n,k}=\prod_{p\le n}(2c_p+1).
$$

The law of $\widetilde G$ has mass $w_d$ in (1), and

$$
\boxed{\Vert\mathcal L(G)-\mathcal L(\widetilde G)\Vert_{\rm TV}
       \le\min(1,E_{n,k}/(2W)).}\tag{2}
$$

The bound is unconditional and uniform in the interval location and in $k$.
The exact distribution holds whenever $W$ is a multiple of
$P=\prod_p p^{c_p}$, a period of $G$ as a function of $m$.
In addition, uniformly over $k\ge2$,

$$
\log E_{n,k}=O(n/\log n), \tag{3}
$$

and for each fixed $k$,

$$
\frac{\log E_{n,k}}{n/\log n}\longrightarrow
C_k=\sum_{j\ge1}\frac{\log(2\lceil j/k\rceil+1)}{j(j+1)}.\tag{4}
$$

This gives a sufficient mesoscopic width for (2), not an optimal
threshold.

Proof idea: the local unsaturated mass at $b=kj$ is
$p^{-j}(1-1/p)$; saturation has mass $p^{-c_p}$. Their product is (1)
and sums to one. The gcd depends only on residues modulo $P$; the
Chinese remainder theorem gives exact independence in a full period.
Sum the absolute discrepancies in (1) over feasible $d$ and divide by
$2W$. At a prime there are $c_p$ unsaturated choices carrying a factor
2 and one saturated choice carrying factor 1 in the error. Hence the
sum of the error bounds is exactly $E_{n,k}$.

For (3), $c_p\le a_p\le n/(p-1)$, so the primes $p\le\sqrt n$ cost
$O(\sqrt n\log n)=o(n/\log n)$ in the log product. For larger primes,
$a_p=\lfloor n/p\rfloor$. In the dyadic band
$n/2^{i+1}<p\le n/2^i$ with $p>\sqrt n$, each log factor is $O(i+1)$,
and the number of primes is $O(n/(2^i\log n))$, by
$\pi(x)=O(x/\log x)$. Summing gives (3), including the final partial
band. For (4), the finitely many fixed bands
$n/(j+1)<p\le n/j$ have factorial valuation $j$ for all sufficiently
large $n$ and prime counts asymptotic to $n/[j(j+1)\log n]$ by PNT.
For primes $p\le n/(J+1)$, the preceding dyadic estimate bounds the
normalized log contribution by $O((1+\log(J+1))/(J+1))+o(1)$.
Let $n\to\infty$ first and $J\to\infty$ next. The resulting series
converges by comparison with $\sum \log(j+1)/j^2$.

The exact criterion (2) is valid without PNT. Even the crude
$E_{n,k}=F^{o(1)}$ suffices for the next results. One can see this
without a prime asymptotic by splitting at $p=n/\log^2 n$:
the lower range has $O(n/\log^2 n)$ primes with log factor $O(\log n)$,
and the upper range has at most $n$ primes with log factor
$O(\log\log n)$. This is $o(\log F)$.

### J8.10 Gcd tails and factorial-scale moment transition

Plain statement: fix $k\ge2$, let $b=1-1/k$, and fix $b<\delta\le1$.
Define the two signed shells by

$$
T=F^\delta/n,\qquad
I_\pm=\lbrace m\ge1:\ T/2<\pm(m^k-F)\le T\rbrace.
$$

Set $\lambda=\delta-b>0$ and $\Gamma=k\lambda\in(0,1]$. Each shell
is a consecutive interval of positive integer bases with cardinality

$$
W_\pm\sim T/(2kF^b)=F^\lambda/(2kn),\qquad
\log W_\pm/L\to\lambda. \tag{5}
$$

Choose one base uniformly in either shell. For any sequence of admissible
$d_n$ with $\log d_n/L\to\gamma<\Gamma$,

$$
N_{d_n}(I_\pm)=F^{\lambda-\gamma/k+o(1)},\qquad
\Pr(G=d_n)=F^{-\gamma/k+o(1)}.\tag{6}
$$

For $0\le\gamma<\Gamma$,

$$
\boxed{\Pr(G\ge F^\gamma)=F^{-\gamma/k+o(1)}}\tag{7}
$$

unconditionally. Under abc, for every fixed $\gamma>\Gamma$ the event
is eventually empty, and for every fixed real $q$,

$$
\boxed{\lim_{n\to\infty}\frac{\log\mathbb E G^q}{L}
       =\Gamma\max(0,q-1/k).}\tag{8}
$$

No nonemptiness assertion at the exact boundary $\gamma=\Gamma$ is
made. The upper rate there is $F^{-\lambda+o(1)}$; for $\Gamma=1$ the
event $G=F$ is in fact empty in these shells. The nearest-power window
$\delta=b$ is not included.

Proof idea: the real root intervals are obtained by taking $k$-th
roots of $F+T/2,F+T$ or $F-T,F-T/2$. The mean value theorem, $T/F\to0$,
and rounding endpoints by at most one prove (5), including the
shrinking shell at $\delta=1$. From the ceiling error and local weights,

$$
1\le h_d/d^{1/k}\le R,\qquad
2^{-\pi(n)}\le\prod_{p\mid Q_d}(1-1/p)\le1.
$$

Thus $w_d=d^{-1/k}F^{o(1)}$ uniformly (the factor is between
$R^{-1}2^{-\pi(n)}$ and 1). Also the number of strata is at most
$E_{n,k}=F^{o(1)}$. With a fixed positive margin
$\log d/L\le\Gamma-\epsilon$, (1) yields a relative error tending to
zero uniformly, proving (6). Sum $w_d\le d^{-1/k}$ over strata above
$F^\gamma$ and use (2); this gives a uniform upper bound
$F^{-\gamma/k+o(1)}+F^{-\lambda+o(1)}$. For the lower bound in (7)
when $0<\gamma<\Gamma$, take a fixed $\gamma'$ strictly between
$\gamma$ and $\Gamma$. As in J8.3 take
$h=\prod_p p^{\lfloor\gamma'a_p/k\rfloor}$, $d=h^k\mid F$.
The floor error is at most $k\log R$, so $\log d/L\to\gamma'$ and
$d\ge F^\gamma$ eventually. This stratum is admissible (each
valuation is a multiple of $k$) and (6) applies. Let $\gamma'\downarrow \gamma$ after the limit. For $\gamma=0$ the tail probability is one.
At $\Gamma=1$, $G=F$ forces $m^k\ge Fp^{k-1}$ for a prime
$n/2<p\le n$ of factorial valuation one, by saturation; this is
incompatible with $m^k\le F(1+1/n)$.

For the conditional assertions, J8.2 implies
$D\ge F^{b-\eta}G^{1/k}$. Thus every shell base satisfies
$\log G/L\le\Gamma+k\eta$, for every fixed $\eta>0$ eventually.
This proves eventual exclusion above $\Gamma$ (also use $G\le F$).
For (8), fix any $\epsilon>0$ and restrict actual strata to
$d\le F^{\Gamma+\epsilon}$. By (1), their contributions to
$\mathbb E G^q$ for $q\ge0$ are bounded by

$$
F^{o(1)}\max(1,F^{(q-1/k)(\Gamma+\epsilon)})
       +F^{q(\Gamma+\epsilon)-\lambda+o(1)}.
$$

The first term sums $w_dd^q$ and the second sums the floor errors.
After $\epsilon\downarrow0$, the upper exponent is
$\max(0,\Gamma(q-1/k))$, using $\lambda=\Gamma/k$.
For the lower bound use $d=1$ (6) and, if $q>1/k$, the admissible
sequence with $\log d/L\to\gamma'<\Gamma$ as above, then let
$\gamma'\uparrow\Gamma$. If $q<0$, $G^q\le1$ and the $d=1$ stratum
again proves exponent zero. This proof does not infer an unbounded
moment estimate merely from total variation.

### J8.11 Finer positive subcritical moment scale

Plain statement: in the shells of J8.10, assume ordinary abc. For any
fixed $q<1/k$, the actual moment has the relative product approximation

$$
\mathbb E G^q=(1+o(1))\mathbb E\widetilde G^q,\qquad
\mathbb E\widetilde G^q=\prod_p
\left[(1-1/p)\sum_{j=0}^{c_p-1}p^{(kq-1)j}
+p^{q a_p-c_p}\right]. \tag{9}
$$

For fixed $0<q<1/k$, set $r=kq\in(0,1)$. Then, using the PNT,

$$
\boxed{\log\mathbb E G^q\sim
       \frac{(n/k)^r}{r\log n}.}\tag{10}
$$

Neither (9) nor (10) is claimed uniformly as $q\uparrow1/k$ or
$q\downarrow0$; at the critical point only (8) is obtained here.

Proof idea: for $q\le0$ the test function $d^q$ is bounded by one,
so (2) gives an exponentially small additive error relative to
$\mathbb E\widetilde G^q\ge w_1=F^{o(1)}$. For $0<q<1/k$, choose
$\epsilon>0$ so $q(\Gamma+\epsilon)<\lambda$. The actual support
is eventually contained in $d\le F^{\Gamma+\epsilon}$ by J8.2.
On this support the sum of weighted absolute errors in (1), divided
by $W$, is at most $F^{q(\Gamma+\epsilon)-\lambda+o(1)}=o(1)$.
The discarded product-model moment is at most
$F^{(q-1/k)(\Gamma+\epsilon)+o(1)}=o(1)$, by the bound on $w_d$
and the number of strata. If the cutoff exceeds $F$, this tail is
simply empty. The model moment is at least one for $q>0$. This proves
the relative approximation. The local summation in (9) follows
by separating the geometric unsaturated masses from the saturated tail.

For the constant in (10) put $x=n/k$. For $p\le x$ we have $a_p\ge k$.
The expectation of $p^{q\min(a_p,kV_p)}$ is

$$
1+\sum_{j\ge1}\frac{p^{q\min(a_p,kj)}
                       -p^{q\min(a_p,k(j-1))}}{p^j}
=1+p^{r-1}-p^{-1}+O_r(p^{-2(1-r)}).
$$

The remainder is bounded by $\sum_{j\ge2}p^{-(1-r)j}$.
For sufficiently large $p$, taking logs introduces another
$O_r(p^{-2(1-r)})$; the finite small primes contribute $O_r(1)$
by the untruncated geometric upper bound. For $p>x$ and large $n$
($n>k^2$), $a_p=\lfloor n/p\rfloor\le k-1$; the local factor is
exactly $1+(p^{qa_p}-1)/p$. The contribution of these primes to
the log product is $O_{k,q}(n^{q(k-1)})$. The sum of the other error
terms, even bounded over all integers up to $n$, is
$O_r((1+n^{\max(0,2r-1)})\log n)$, including the $p^{-1}$ sum.
All errors are $o(n^r/\log n)$. By partial summation of PNT,
$\sum_{p\le x}p^{r-1}\sim x^r/(r\log x)$; for example split the
Stieltjes integral at a fixed large cutoff and use
$\pi(t)\sim t/\log t$, or integrate the main measure $dt/\log t$.
Since $\log x\sim\log n$, (9) gives (10).
The coefficient $k^{-r}$ is essential: primes above $n/k$ have
a truncated valuation and cannot be assigned the unsaturated first term.

### J8.12 Typical gcds: a Dickman limit

Plain statement: in any intervals with $E_{n,k}/W\to0$, if
$k=k(n)\ge2$ and

$$
\frac{\log\max(1,n/k)}{\log n}\longrightarrow\theta\in[0,1],
$$

then unconditionally

$$
\boxed{\frac{\log G}{k\log n}\ \Longrightarrow\ \theta\thinspace\mathcal D,}\tag{11}
$$

where $\mathcal D$ has the standard Dickman distribution (the sum of
points in $(0,1)$ of a Poisson process of intensity $du/u$).
In particular on each fixed-degree shell of J8.10, $\theta=1$.
This is convergence in distribution, not a claim that $G/n^k$
converges or that rare factorial-scale gcds are governed by the
same limit. For growing degrees the explicit width condition must
still hold; it is not asserted for arbitrary shrinking power windows.

Proof idea: on the same probability space as the independent
$V_p$ define $S_x=\sum_{p\le x}V_p\log p$, with $x=n/k$ and the sum
empty for $x<2$. The model log divided by $k$ is
$\sum_{p\le n}\min(a_p/k,V_p)\log p$. For $p\le x$ the cap is at least
one, so the expected loss versus $V_p$ is at most
$\mathbb E(V_p-1) _ +=1/[p(p-1)]$. The sum weighted by $\log p$ is finite.
For $p>x$, $\min(a_p/k,V_p)\le(a_p/k)1_{\lbrace V_p\ge1\rbrace}$ and
$a_p/k\le x/(p-1)$. The expected contribution of that range is at most
$x\sum_{p>x}\log p/[p(p-1)]$. This is $O(1)$ uniformly for $x\ge2$
by partial summation of the elementary bound
$\sum_{p\le t}\log p=O(t)$; it is also bounded when $x<2$ by convergence
of the full sum. Therefore

$$
\mathbb E\left|\frac{\log\widetilde G}{k}-S_x\right|=O(1)
$$

uniformly in $k$. Theorem 3.6 of Bhattacharjee and Molchanov,
*Convergence to scale-invariant Poisson processes and applications in
Dickman approximation*, Electron. J. Probab. 25 (2020), paper 79,
[arXiv:1911.06229v3](https://arxiv.org/pdf/1911.06229), manuscript p. 10
(PDF page 10), states $S_{p_j}/\log p_j\Rightarrow\mathcal D$ for
independent $V_p$ of this convention. The theorem and its geometric
parameter were read from the page image. For general $x\to\infty$ use
Bertrand's postulate or PNT to get $\log p_{\pi(x)}/\log x\to1$.
If $\theta>0$, this and the bounded expected truncation error give the
model limit by Slutsky's theorem. If $\theta=0$, use
$\mathbb E S_x=\sum_{p\le x}\log p/(p-1)=O(1+\log\max(1,x))$ by
partial summation of the same prime bound; Markov's inequality gives
a zero limit even when $x$ stays bounded. In both cases the total
variation bound (2) transports weak convergence to the actual interval.

This is an application of an established Dickman theorem to factorial
gcds in arbitrary intervals, not a new Dickman limit for the geometric
model. The proof avoids a conjectural equidistribution of factorial
roots. For fixed degree, the prime-truncation error is $O(1/\log n)$
after normalization. The interval transfer error is given by (2).

### J8.13 Counting gaps with a radical budget

Plain statement: fix $k\ge2$, $0<\rho\le1$, and
$\delta_\ast=(k-1)/(k-1+\rho)<\delta\le1$. In the shells of J8.10 write
$M_\rho^\pm$ for the number of bases satisfying
$\operatorname{rad}(D)\le D^\rho$. With $b,\lambda,\Gamma$ as above and
$\ell=\max(0,1-\rho\delta/b)$,

$$
\lambda-\frac{(1-\rho)\delta}{k}
\ \le\ \liminf\frac{\log M_\rho^\pm}{L}
\ \le\ \limsup\frac{\log M_\rho^\pm}{L}
\ \le\ \lambda-\frac{\ell}{k}.\tag{12}
$$

The lower bound and eventual positivity are unconditional; the upper
bound uses abc. At the exact endpoint $\delta=\delta_\ast$, abc implies
$\log(1+M_\rho^\pm)/L\to0$; no eventual nonemptiness in that exact
shell is asserted. For any sequence of admissible gaps attaining
the minimum exponent $\delta_\ast$, abc implies

$$
\frac{\log G}{L}\to(1-\rho)\delta_\ast.\tag{13}
$$

This pins the limiting gcd at the boundary, including sequences of
minimizers of J8.6. It does not generally close the gap in (12).

Proof idea: $\operatorname{rad}(D)\le R D/G$ since $G\mid D$ and
its primes are at most $n$. Choose $\gamma$ strictly between
$(1-\rho)\delta$ and $\Gamma$. This is possible because
$\Gamma-(1-\rho)\delta=(k-1+\rho)\delta-(k-1)>0$.
The rounded gcd stratum $d=h^k$ of J8.10 with exponent $\gamma$
is eventually large enough that $d\ge R T^{1-\rho}$. Thus every
base in that stratum in the shell satisfies the radical budget.
Formula (6) counts these bases. Let $\gamma\downarrow(1-\rho)\delta$
after the limit to obtain the positive lower exponent.
For the upper bound use J7.1 in the form

$$
H^{\alpha-1/k}\le C^\alpha R\thinspace G^{\alpha-1/k}r_n(D),
\quad \alpha=1/(1+\varepsilon)>1/k,\quad H=\max(F,m^k).
$$

This follows by normalizing the abc triple by $G$ and bounding
$r_n(m)^k\le H/G$; see J8.1 and J8.5. Since $H\ge F$ and
$r_n(D)\le D^\rho$, taking logs and then $\alpha\uparrow1$ gives
$\log G/L\ge\ell-o(1)$ uniformly over admissible bases in the shell,
meaning for every fixed error there is an eventual threshold.
If $\ell>0$, use (7) with a fixed exponent just below $\ell$,
multiply by $W$, and take the exponent upward to $\ell$;
if $\ell=0$, use the total number of bases. For $\delta>\delta_\ast$
one has $\ell<\Gamma$. At $\delta=\delta_\ast$, $\ell=\Gamma$;
apply the same upper bound with $\gamma<\Gamma$ and let it tend
to $\Gamma$ (including the trivial $\Gamma=0$ case when $\rho=1$:
there are at most a bounded number of bases by the real root interval
length ${O(1/n)}$). The nonnegative log of $1+M$ handles empty shells.
Finally, on any sequence with $\log D/L\to\delta_\ast$ satisfying
the budget, the last abc inequality gives the lower gcd limit
$1-\rho\delta_\ast/b$ and J8.2 gives the upper limit
$k\delta_\ast-(k-1)$. Both equal $(1-\rho)\delta_\ast$. This proves (13)
without assuming convergence of the gcd beforehand. These sequences
are on the J8.5 lower boundary; since $\delta_\ast<1$, $m^k/F\to1$,
and J8.5 applies.

The upper and lower count exponents in (12) agree for $\rho=1$ and
meet as $\delta\downarrow\delta_\ast$. For general $\rho<1$ and interior
shells the radical of $D/G$ can be reduced by large repeated primes.
Replacing it by $D/G$ as an equality would be unjustified and would
give an unsupported sharp count. Closing that interval is a specific
open continuation.

### J8.14 Exact finite comparison

Plain statement: the two methods in
[the computation report](../docs/computations/gcd-interval-counts/README.md)
agree on all feasible gcd-stratum counts in the recorded finite intervals.
The script checks the product mass by independent direct enumeration
of local residue classes, including saturation, and the finite
total variation bound by exact integer inequalities. All checks
passed. This verifies finite arithmetic only.

Proof idea: compute interval counts using signed divisors and floor
differences; compare with a histogram of $\gcd(n!,m^k)$ over every
base. Enumerate local residues separately to check all probabilities,
and compare the first two integer moments via independent product
and sum formulas.

## Provenance and limitations

Continuation from commit 30e4c708f9626645060c563d4f5edddd142f25fe,
dated 2026-12-09. Compared the published N4, A9, I4 and R3 branch
changes against main before choosing this direction. N4 concerns
$m^2-t^2=n!$; its joint-law note samples factor pairs, not consecutive
bases in arbitrary signed gap shells. I4 samples coprime prime-block
splits; A9 studies square cofactors; R3 studies root transport. No
overlapping committed theorem was identified in those checked scopes.
The branch scan does not certify the absence of uncommitted work.

Literature: targeted searches located the known geometric-prime
Dickman limit, used with explicit attribution in J8.12. The PNT and
elementary factorial/primorial estimates are standard inputs; the
stronger published factorial divisor asymptotic of Erdős–Graham–Ivić–
Pomerance is not required. This is not an exhaustive priority search.
The earlier J8.1–J8.7 proofs and evidence are unchanged.

The original execution workspace and subagent interface were not
available in this continuation. Repository contents were retrieved
through the authenticated GitHub connector; direct git network access
in the current execution container was unavailable. The computation
was run in Python 3.13.5 in that container, independently of the
repository's earlier Python 3.14 environment. No independent
referee report or Lean build is claimed, nor a fresh full-project
checker run. The scalar Lean attempt is deliberately outside the
generated library root, with no sorry and no new axiom, and is
uncompiled. The new mathematical statements remain heuristic in
the registry pending independent review. The old proof statuses
are not promoted or modified.
