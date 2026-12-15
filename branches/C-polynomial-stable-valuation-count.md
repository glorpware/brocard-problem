# Repeated-root polynomial-factorial counts via stable valuation bands

2026-12-11. Continuation at 6519db78269952e8c950922b4236dbd10d629089.
Written deduction, author-checked, independent hostile review pending.
No abc, GRH, conjectural announcement, or uniform distribution
hypothesis on factorial valuations is used. All logarithms are natural.

## 1. Statement

Let $P\in\mathbb Z[X]$ have fixed degree $d\ge2$, and let $s$
be a fixed nonzero integer. Write

$$
B_{P,s}(X)=\operatorname{card}\lbrace1\le n\le X:\exists x\in\mathbb Z,\ P(x)=s n!\rbrace.
$$

Suppose P has a repeated complex root. Then

$$
\boxed{B_{P,s}(X)\ll_{P,s}
 \frac{(\log X)^3}{(\log\log X)^2}\qquad(X\ge e^e).} \tag{1}
$$

If P has no simple complex root, there are only finitely many indices,
as also noted in parallel branch r3, claim C5.49.

For the remaining case, factor over Q using primitive irreducible
integer polynomials:

$$
P=c\prod_{j=1}^t f_j^{e_j},\qquad d_j=\deg f_j,\quad d=\sum_j e_jd_j.
$$

Define, for positive integers k,

$$
d_k=\sum_{j:e_j\mid k}e_jd_j,\qquad
\eta_k=1/d_k-1/d,\qquad
m=\operatorname{lcm}(e_1,\ldots,e_t),\quad
\bar\eta=\frac1m\sum_{k=1}^m\eta_k.
$$

A simple root guarantees $d_k>0$ for all k. A repeated root gives
$d_1<d$, so $\bar\eta>0$.
The stronger quantitative conclusion is

$$
\limsup_{X\to\infty}
\frac{B_{P,s}(X)(\log\log X)^2}{(\log X)^3}
\le\frac{4(d-1)}{3d^2\bar\eta^2}. \tag{2}
$$

The bound and its onset depend on the fixed polynomial and multiplier.
No numeric onset is claimed.

In particular, define

$$
B_{\mathrm{dbl}}(X)=\operatorname{card}\lbrace1\le n\le X:
 \exists t\in\mathbb Z,\ n!=4t^2(t^2-1)\rbrace.
$$

This is a subclass of Brown indices because
$n!+1=(2t^2-1)^2$; it is the doubled integer-coordinate Pell
case. Take $P=4X^2(X-1)(X+1),s=1,d=4$.
The multiplicity pattern is (2,1,1); d_k=2 for odd k and 4 for even k,
so $\bar\eta=1/8$. Formula (2) gives

$$
\boxed{B_{\mathrm{dbl}}(X)\le
 (16+o(1))\frac{(\log X)^3}{(\log\log X)^2}.} \tag{3}
$$

Here the notation means an upper asymptotic coefficient, not an
asymptotic equality or a lower bound. This is a genuine saving over
the cubic-log count for the subclass, not a proof of its finiteness.
The unrestricted polynomial $X^2-1$ has only simple roots, so
the present stable-valuation surplus vanishes for it.

## 2. Collision bound with exact valuation labels

Let the finite bad-prime set B contain the primes dividing cs, all
leading coefficients, nonzero discriminants of the irreducible
factors, and pairwise resultants. At a good prime p the f_j have
their proper degrees, are squarefree modulo p and are pairwise
coprime there. If $P(x)=s n!$ and $p\le n$, exactly one factor
has a root modulo p at x; its unique simple root class is the label.
If this factor is f_j, then

$$
e_j v_p(f_j(x))=v_p(n!).
$$

In particular its multiplicity divides the exact factorial valuation.
The simple-root lifting used in the previous reviewed polynomial note
is valid for f_j, not for the repeated polynomial P.

Fix distinct eligible indices in a window [N,N+H], N>=2, with one
integer witness x_i per index. The x_i are distinct by strict
factorial growth and s nonzero. Put

$$
K=\operatorname{card}\lbrace x_i\rbrace,\quad V=\prod_{i<j}(x_i-x_j),\quad E_p=v_p(N!).
$$

The Vandermonde V is a nonzero integer (empty product 1).
For a label of multiplicity e_a and occupancy K_a, all its witnesses
have the same residue modulo $p^{\lceil E_p/e_a\rceil}$.
Summing over pairs at each label and applying weighted Cauchy--Schwarz,
as in C5.24 of the preceding branch, gives

$$
2v_p(V)\ge E_p\left(K^2/d-K\right) \tag{4}
$$

at every good p<=N. For completeness, the intermediate bound is
$E_p\sum_a(K_a^2-K_a)/e_a$, with
$\sum_a K_a^2/e_a\ge K^2/\sum_a e_a$ and
$\sum_a K_a/e_a\le K$. The sum of available label multiplicities
is at most d.

The new step is to use more than the divisibility $p^{E_p}\mid n!$.
Suppose $v_p(i!)=k$ for EVERY integer i in the window. Then no
witness can occupy any label for a factor with $e_j\nmid k$.
The sum of available label multiplicities is at most $d_k$, whether
or not all those factors actually have roots modulo p. In the case
with simple roots, (4) consequently strengthens to

$$
2v_p(V)\ge k(K^2/d_k-K)
 = k(K^2/d-K)+\eta_k kK^2. \tag{5}
$$

For K=0 all desired bounds are immediate; for nonempty K the
Cauchy--Schwarz denominator is positive because an occupied label
exists. The K=1 case has V=1 and (4),(5) are still valid lower bounds.

If P has no simple complex root, each e_j>=2. For all sufficiently
large n, Bertrand's postulate supplies a good prime p in (n/2,n].
Its factorial valuation is one, incompatible with every multiplicity.
Thus this case is finite and needs no division by a zero d_k.

## 3. Large stable bands at a moving window scale

Use fixed $\tau>0$, later restricted, and write

$$
\ell=\log N,\quad \lambda=\log\log N,\qquad
H=\left\lfloor\tau N\lambda/\ell\right\rfloor,\quad
J=\left\lfloor N/(2H)\right\rfloor.
$$

For sufficiently large integer N, H>=1, H=o(N), J tends to
infinity and $J=O_\tau(\log N)$. For $1\le k\le J$, take
the half-open prime band

$$
\mathcal P_k=\lbrace p\text{ prime}:(N+H)/(k+1)<p\le N/k\rbrace. \tag{6}
$$

The band length is positive because kH<=N/2.
The bands are disjoint: the upper endpoint of band k+1 is at
most the lower endpoint of band k. Since $J+1=O_\tau(\log N)$,
every such p is eventually greater than $\sqrt{N+H}$, and
greater than every fixed bad prime. There is no higher Legendre term.
For every integer i in the entire closed window, (6) gives

$$
kp\le N\le i\le N+H<(k+1)p,\qquad v_p(i!)=\lfloor i/p\rfloor=k.
$$

The lower endpoint is strict, and the upper endpoint is included.

Define the determinant surplus

$$
W_N=\sum_{k=1}^J\eta_k k\sum_{p\in\mathcal P_k}\log p .
$$

The ordinary unconditional prime number theorem with a classical
error term suffices:

$$
\vartheta(x)=x+O(x e^{-c\sqrt{\log x}})\quad(x\to\infty),\quad c>0.
$$

For instance, Johnston--Yang, Some explicit estimates for the error
term in the prime number theorem, Corollary 1.2 and Table 1, give a
strong enough estimate (absorb the fixed log power by decreasing c).
Primary theorem statement:
https://arxiv.org/abs/2204.01980 .
Only this qualitative consequence is used. No assertion about prime
distribution in intervals of length x to a fixed subunit power,
or about a varying progression modulus, is required.

For every band, since both endpoints are at least of order
$N/(J+1)$, their logarithms are $\ell+O_\tau(\log\ell)$.
The error in k times their Chebyshev difference is
$O_\tau(N e^{-c'\sqrt{\ell}})$ uniformly over k<=J, for some
fixed $c'>0$; indeed k times either endpoint is at most N+H.
Summing at most $O_\tau(\ell)$ such errors is o(N).
The main term is exact:

$$
k\left(\frac Nk-\frac{N+H}{k+1}\right)
=\frac{N}{k+1}-\frac{kH}{k+1}.
$$

The bounded periodic sequence $\eta_k$ has mean $\bar\eta$;
its centered partial sums are bounded, so partial summation gives
$\sum_{k\le J}\eta_k/(k+1)=\bar\eta\log J+O_P(1)$.
The second main term has magnitude $O_P(HJ)=O_P(N)$.
It follows that

$$
W_N=N\bar\eta\log J+O_{P,\tau}(N)
 =(\bar\eta+o(1))N\log\log N. \tag{7}
$$

In the last step $\log J=\log\ell-\log\lambda+O_\tau(1) =\lambda+o(\lambda)$.
This is precisely the gain missing from the old fixed-finite-prime
argument, whose extra mass has order N. The gain uses stable
exact valuation labels and is not obtained by assuming that all
primes keep their valuations across the window.

## 4. Determinant comparison and the uniform local count

Put

$$
M=\log(N!),\quad
F_N=\sum_{\substack{p\le N\cr p\notin B}}v_p(N!)\log p.
$$

The bad-prime loss is at most
$N\sum_{p\in B}\log p/(p-1)=O_{P,s}(N)$.
Summing (4) at good primes outside the bands and (5) at primes
inside them, and dropping only nonnegative bad-prime valuations,
gives

$$
2\log|V|\ge K^2(F_N/d+W_N)-KF_N. \tag{8}
$$

Selected primes replace the baseline bound, rather than counting
the same contribution twice.

As in C5.24, polynomial growth gives a fixed $C\ge1$ with
$|x_i|\le C(i!)^{1/d}$. Set

$$
b_N=\log(2C)+\frac1d\log((N+H)!).
$$

Then $2\log|V|\le K(K-1)b_N$.
The denominator from (8) is

$$
D_N=F_N/d+W_N-b_N.
$$

Here $\log((N+H)!)-M=H\ell+O(H^2/N+H/N)$,
and thus equals $(\tau+o(1))N\lambda$.
By (7) and the O(N) bad-prime loss,

$$
D_N=(\bar\eta-\tau/d+o(1))N\lambda. \tag{9}
$$

Fix $0<\tau<d\bar\eta$, so that this is positive eventually.
For K>=1, division by K and D_N gives

$$
K\le(F_N-b_N)/D_N
 \le\left(\frac{1-1/d}{\bar\eta-\tau/d}+o(1)\right)
             \frac{\ell}{\lambda}. \tag{10}
$$

Indeed $F_N-b_N=(1-1/d+o(1))N\ell$.
This is a count for every full closed integer window of the chosen
diameter; all error terms are independent of the chosen solutions.
The same upper bound holds for every truncated subwindow from
the same anchor, by considering the full window. The estimate
also holds if K=0, without division.

## 5. Adaptive integer cover and the leading coefficient

Take N_0 fixed large enough for the preceding results and define

$$
N_{j+1}=N_j+\lfloor\tau N_j\log\log N_j/\log N_j\rfloor+1.
$$

These increasing integer starts give disjoint blocks
$[N_j,N_{j+1}-1]$ that cover every integer at least N_0.
The final block is truncated at $\lfloor X\rfloor$ and is
bounded by (10), including a singleton final block.

Writing $\ell_j=\log N_j$, $\lambda_j=\log\ell_j$, one has

$$
\ell_{j+1}-\ell_j=(\tau+o(1))\lambda_j/\ell_j.
$$

For $G(\ell)=\ell^3/(\log\ell)^2$,

$$
G'(\ell)=\frac{3\ell^2}{(\log\ell)^2}
 (1-2/(3\log\ell)).
$$

The mean value theorem therefore gives

$$
G(\ell_{j+1})-G(\ell_j)=(3\tau+o(1))\ell_j/\lambda_j .
$$

For any epsilon>0, after a fixed threshold (10) is bounded by
$((1-1/d)/(3\tau(\bar\eta-\tau/d))+\epsilon)$
times this potential increment. Sum complete blocks, with no gaps
or repeated endpoints. The finite prefix is negligible compared with G.
The last truncated block has at most $O_{P,s,\tau}(\log X/\log\log X)$
indices, also negligible; monotonicity of G holds eventually.
This proves

$$
\limsup_{X\to\infty}\frac{B_{P,s}(X)}{G(\log X)}
\le\frac{1-1/d}{3\tau(\bar\eta-\tau/d)}.
$$

Optimize with $\tau=d\bar\eta/2$, obtaining (2).

## 6. Audit scope and relation to other branches

The repeated-root result is independent of the nonsplit-polynomial
logarithmic count proposed on r4 (032e399e208e48affb2fa2dcf7a24856374ce21d,
docs/research/polynomial-nonsplit-log-count.md). The latter uses a
Chebotarev surplus on a positive-density prime set. Here every step
works for rationally split P, where that nonsplit surplus is absent.
In particular the doubled-Pell quartic splits completely over Q.
For nonsplit polynomials the separate logarithmic proposal, if accepted,
is stronger; the two bounds are not claimed additive.

The previous C5.24 proof keeps multiplicities in the local
collision inequality but only uses the lower bound on valuations.
Using exact divisibility by e_j at primes with variable valuation
across the window would be invalid without controlling the row labels;
(6) gives a common exact valuation instead.
The earlier literature on polynomial-factorial finiteness includes
Berend--Harmse, On polynomial-factorial Diophantine equations,
Trans. AMS 358 (2006), 1741--1779,
https://doi.org/10.1090/S0002-9947-05-03780-3.
That paper studies multiplicity-based capacity obstructions.
The abstract of Ma Yicen, arXiv:2609.37460, also describes a
necessary capacity condition derived from valuation equidistribution.
Neither is invoked here; this is a determinant count, not a new
pointwise capacity criterion or a bibliographic priority claim.

The finite replay uses two exact stable-band enumerations, checks
strict endpoints and exact labels at small good primes, and checks
the periodic gain in rational arithmetic. It is not a finite
verification of the analytic PNT estimate, a proof of the global
asymptotic on its own, or an extension of the known Brocard search.
Independent mathematical review and the pinned formalization gate
remain pending.
