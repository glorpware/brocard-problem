# E6 — Depth profiles, rank corrections, and primitive prime mass (draft)

Date: 2026-12-09. Base: 895808947df5ea664c3a73f33f767372d7fb80fa.
Continuation of [E6.1–E6.6](../../branches/E-factorial-elliptic-denominators.md)
and [E6.7–E6.11](../../branches/E-factorial-elliptic-refinements.md).

**Evidence status:** research draft / heuristic under the project's evidence
rules. The written arguments below have not passed an independent hostile
referee. The standalone Lean draft is unbuilt. The finite scan ran successfully
with two arithmetic representations, but has not received a separate referee
pass or registry integration. No claim is promoted to derived, computed, or
formalized in claims.sql. Do not edit generated indexes by hand. Suggested
registry entries, dependencies, and review obligations are at the end.

The present runtime can read and write GitHub through the authorized connector,
but the previous local clone, workspace instructions outside the repository,
Lean/lake and subagent execution are unavailable. Direct git ls-remote fails
with a DNS resolution error. No full project check, build, or audit is claimed.
No other branch was modified. No new Brocard index is excluded.

## Setup

Keep $E:y^2=x^3-36x$, $P=(12,36)$, $Q=2P=(25/4,-35/8)$,
and $x(rQ)=a_r^2/b_r^2$ in lowest terms. E6.1 identifies the primitive
positive tuples $a^2\pm6b^2=c^2,d^2$ with this orbit using the recorded full
Mordell–Weil group. That external dependency is retained. E6.2 gives
the exact initial denominator rank $\rho_p$ and depth $\lambda_p$:
if $\rho_p\mid r$, then $v_p(b_r)=\lambda_p+v_p(r/\rho_p)$,
and otherwise it is zero. At good primes $\rho_p\le p/2$ and $\rho_p<p$.
Put $k_p(n)=v_p(n!)$, $e_p=\lambda_p-1$, and
$R_n=\min\lbrace r\ge1:n!\mid b_r\rbrace$. E6.3 and E6.9 give
$D_n=3n!/(\operatorname{rad}(n!)R_n)\in\mathbb Z_{>0}$ for $n\ge3$,
and, at good primes $5\le p\le n$,

$$
d_p(n):=v_p(D_n)=k_p(n)-1-
 \max((k_p(n)-\lambda_p) _ +,M_p(n)),
\qquad M_p(n)=\max_{5\le q\le n,\ q\ {\rm prime}}v_p(\rho_q).
$$

The maximum over an empty set is zero, and $d_2=d_3=0$.
E6.7 supplies $0<\kappa r^2-\log(a_r^2)<\log4/3$ with $3<\kappa<4$,
and $H_{\min}(n)=a_{R_n}^2$. E6.11 supplies
$\lambda_p\log p=O(p)$ at split primes $p\equiv1\bmod4$ and $O(p^2)$
at inert primes, and $\log R_n\ge(5/12)\log(n!)+(5/12)n\log\log n-O(n)$.
All limits below are as the indicated integer or real variable tends to infinity.

## Draft A. The cross-rank error is sublinear (unconditional)

Set

$$
C(n)=\sum_{5\le p\le n}\min(k_p(n)-1,e_p)\log p.
$$

The exact deficit formula implies

$$
C(n)-\log D_n
=\sum_{5\le p\le n}\big(M_p(n)-(k_p(n)-\lambda_p) _ +\big) _ +\log p.
\tag{A1}
$$

Indeed $k-1-(k-\lambda) _ +=\min(k-1,\lambda-1)$.
Thus the error is nonnegative and at most $T(n)=\sum_{p\le n}M_p(n)\log p$.
The elementary bound $M_p(n)\le\lfloor\log_p(n/2)\rfloor$
gives $T(n)\le\psi(n/2)=O(n)$, with $\psi$ the Chebyshev function.

**Stronger conclusion:** $T(n)=o(n)$, so that

$$
\boxed{\log D_n=C(n)+o(n)},\qquad
\boxed{\log R_n=\log(n!)-n-C(n)+o(n)}.
\tag{A2}
$$

In the second formula use $\vartheta(n)=n+o(n)$.

Here is the extra argument. For each fixed integer $t\ge1$, the set of good
rational primes $q\le x$ with $\operatorname{card}E(\mathbb F_q)=t\ell$ for a rational prime
$\ell$ has size $o(x/\log x)$. Only this zero-density assertion, not the
refined Koblitz conjecture, is used.

* At inert $q$ the group order is $q+1$. For any fixed finite set $S$ of
  auxiliary primes $s$ not dividing $t$, apart from finitely many cases
  with $\ell\in S$, one must have $q\not\equiv-1\bmod s$ for every $s\in S$.
  The prime number theorem in the fixed progression modulo $\prod S$
  bounds the upper relative density by $\prod_{s\in S}(1-1/(s-1))$.
  Take more odd primes $s$; the product tends to zero.
* At split $q$, pass to $K=\mathbb Q(i)$, where all the CM endomorphisms
  are defined and $R=\mathbb Z[i]$. The adelic CM image is open in
  $\prod_s(R\otimes\mathbb Z_s)^\times$. In particular, away from a fixed
  finite exceptional set, for any finite set of distinct auxiliary
  primes $S$ split in $K$, the mod $\prod S$ image is the full product
  $\prod_{s\in S}(R/sR)^\times$. This follows from the open-image
  assertion in the proof of Zywina, Proposition 2.7 (pp. 5–6).
  Here $R/sR\cong\mathbb F_s\times\mathbb F_s$ and the representation on
  $E[s]$ has rank one over that ring. The condition $s\nmid\operatorname{card}E$ says
  neither of the two nonzero coordinates of Frobenius is 1:
  use the determinant congruence in Zywina `2.1, p. 3, and the norm
  identification on p. 7. For fixed $S$, Chebotarev gives the relative
  density $\prod_{s\in S}((s-2)/(s-1))^2$ among prime ideals of $K$.
  Split rational primes give two degree-one primes with identical
  group orders. The prime ideal theorem transfers the upper bound
  to a constant multiple of that product among rational primes.
  Omit the fixed primes dividing $t$ and the exceptional image set,
  and the finitely many cases $\ell\in S$. The reciprocal sum of split
  auxiliary primes diverges, so the product tends to zero.

The source [Zywina, *A refinement of Koblitz's conjecture*, ``2.1, 2.3,
Proposition 2.7 and its proof, pp. 3, 5–7](https://pi.math.cornell.edu/~zywina/papers/KoblitzConj.pdf)
was opened and the relevant pages inspected as images. The proof here uses
only its unconditional Galois-image assertion, the determinant formula and
ordinary Chebotarev for fixed finite extensions. No conjectural prime-order
asymptotic, GRH or uniform error as $S$ grows is required: first take
$x\to\infty$ at fixed $S$, then enlarge $S$.

Now fix $0<\eta<1/2$. For $p\le\eta n$, the bound
$M_p\log p\le\log n$ gives a total at most $\pi(\eta n)\log n$,
whose ratio to $n$ has limsup at most $\eta$. For $p>\eta n$, at sufficiently
large $n$ we have $p^2>n$, so $M_p\in\lbrace0,1\rbrace$.
If $M_p=1$, some good $q\le n$ has $p\mid\rho_q\mid\operatorname{card}E(\mathbb F_q)$.
Hasse's bound gives $\operatorname{card}E(\mathbb F_q)\le n+1+2\sqrt n<2n$, so
$\operatorname{card}E(\mathbb F_q)=t p$ with $1\le t\le\lceil 2/\eta\rceil$.
Each such $q$ can contribute at most one distinct $p>\eta n$ for large $n$
(since the product of two such primes exceeds $2n$). The union of the
finitely many zero-density sets for these $t$ has size $o_\eta(n/\log n)$.
Their total contribution to $T(n)$ is $o_\eta(n)$. Let $\eta\downarrow0$.
This proves (A2). The argument is asymptotic and makes no onset numerical.

## Draft B. Necessary and sufficient depth-distribution criterion (unconditional)

Put $w_p=(\log p)/p$ and

$$
L(n)=\sum_{5\le p\le n} w_p\min(1,pe_p/n).
$$

Even without Draft A's stronger $o(n)$ error, the elementary $O(n)$
error in (A1) suffices to give

$$
\boxed{\log D_n=nL(n)+O(n).}\tag{B1}
$$

By Legendre's formula, $k_p(n)=n/(p-1)+O(1+\log_p n)$.
Replacing $k_p(n)-1$ by $n/p$ in the cap costs at most the sum of

$$
O\left(1+\log_p n+\frac{n}{p(p-1)}\right)\log p
$$

over $p\le n$, which is $O(n)$: use $\pi(n)\log n=O(n)$,
$\vartheta(n)=O(n)$ and convergence of $\sum_{p}(\log p)/(p(p-1))$.
The cap is 1-Lipschitz in its first argument.
Consequently (B1) follows. Note that the Legendre replacement need
not have $o(n)$ error; (A2) keeps the exact cap for second-order statements.

Let

$$
W_\delta(x)=\sum_{\substack{5\le p\le x\cr e_p\ge p^\delta}}w_p.
$$

Then

$$
\boxed{\log R_n/\log(n!)\to1
\ \Longleftrightarrow\space
W_\delta(x)=o(\log x)\text{ for every }\delta>0.}\tag{B2}
$$

Proof: by (B1), the left side is equivalent to $L(n)=o(\log n)$.
If this holds, fix $\delta>0$ and $a=1/(1+\delta)$.
For $p\in(n^a,n]$ counted by $W_\delta$, $pe_p\ge n$, so
$W_\delta(n)-W_\delta(n^a)\le L(n)=o(\log n)$.
With $M=\limsup_{x\to\infty}W_\delta(x)/\log x\in[0,1]$,
the inequality implies $M\le aM$ and hence $M=0$.
Passing from integer to real $x$ by floors does not change the conclusion.
Conversely assume the right side. For fixed $\delta>0$, the exceptional
set counted by $W_\delta(n)$ contributes $o(\log n)$. For other primes
$p\le n^{1/(1+2\delta)}$, the minimum in $L$ is at most
$n^{-\delta/(1+2\delta)}$, and the total is $o(\log n)$ by Mertens'
weighted prime sum. The remaining primes have total weight at most
$(2\delta/(1+2\delta))\log n+O(1)$. Let $\delta\downarrow0$.
Thus $L(n)=o(\log n)$. No assertion about actual $W_\delta$ asymptotics
has been proved. Positive density of bounded-depth exceptional primes
would not by itself obstruct the leading coefficient 1.

A stronger conditional characterization uses the empirical measures

$$
\mu_x=(\log x)^{-1}\sum_{5\le p\le x}w_p\thinspace
  \delta_{t_p},\qquad
t_p=\frac{\log\max(1,e_p)}{\log p}.
$$

If these measures converge weakly to a probability measure $\mu$, then

$$
\boxed{\lim_n\frac{\log R_n}{\log(n!)}
  =\int\frac{1}{1+t}\thinspace d\mu(t).}\tag{B3}
$$

To see this, let $u_p=\log p/\log n$ and form the weighted joint measure
of $(u_p,t_p)$ for $p\le n$. For fixed $0<a\le1$, its restriction to
$u\le a$, tested against any continuous bounded function of $t$, is
$a\mu_{n^a}$ and converges to $a\mu$. Thus the joint measures converge
to Lebesgue measure on $[0,1]$ times $\mu$ (finite step approximations
in $u$ suffice). Tightness follows from the assumed weak convergence;
alternatively E6.11 gives $t_p\le 2+o(1)$. On $e_p\ge1$ the soft cap
equals $\min(1,n^{u_p(1+t_p)-1})$, which tends uniformly to 0 or 1
away from the boundary $u(1+t)=1$. The boundary has product measure
zero, even if $\mu$ has atoms. For $e_p=0$ the cap is zero, and
$t_p=0$ so it can differ from the limiting step only at $u=1$.
Therefore $L(n)/\log n\to\int t/(1+t)\thinspace d\mu(t)$. Equation (B1) proves (B3).
For a split/inert worst-case regime $t=1,2$ with half weight each,
the coefficient is $5/12$. If $\mu$ is concentrated at zero it is one.
These are implications of regimes, not measured limiting distributions.

### Second-order and pointwise consequences

If $\sum_{p:e_p>0}w_p<\infty$, then $\log D_n=o(n)$: use the exact
bound $d_p(n)\le\min(k_p(n)-1,e_p)$, divide by $n$, and apply dominated
convergence with summable majorant $(\log p)/(p-1)$ on this set.
Each fixed-prime term tends to zero. Then
$\log R_n=\log(n!)-n+o(n)$ and, by E6.7,
$\log\log H_{\min}(n)=2\log(n!)-2n+o(n)$.
This summability is an extra sufficient hypothesis, not a result of the scan.

If all but finitely many exceptional primes have $\lambda_p=2$,
E6.9 gives

$$
\log D_n=\sum_{\substack{5\le p\le n/2\cr\lambda_p=2}}\log p+O(1).
$$

For $p\ge17$, this is exactly the threshold $k_p(n)\ge2$,
equivalent to $p\le n/2$; the smaller primes and finitely many other
depths contribute bounded terms. Thus in this regime the second-order
asymptotic holds exactly when the indicated exceptional Chebyshev sum
is $o(x)$ for cutoff $x$.

Finally, E6.9 proves that $D_n$ is eventually constant if and only if
only finitely many primes have $\lambda_p>1$. If they are finite,
all stabilize; if infinite, any prescribed finite product of them
divides $D_n$ eventually, so $D_n\to\infty$ (not necessarily monotonically).

## Draft C. Why the split Gaussian annihilator does not transfer (unconditional)

For good inert $p\equiv3\bmod4$, work in $\mathbb F_{p^2}$ and write
$\rho=\rho_p$. Let $I=\lbrace\alpha\in\mathbb Z[i]:[\alpha]\bar Q=O\rbrace$.
Frobenius fixes $\bar Q$ and sends $[i]\bar Q$ to $-[i]\bar Q$.
If $a+bi\in I$, applying Frobenius and adding/subtracting gives
$\rho\mid2a$ and $\rho\mid2b$.

If $\rho$ is odd this forces $I=(\rho)$. If $\rho$ is even, write
$a=(\rho/2)A$, $b=(\rho/2)B$, and $T=[\rho/2]\bar Q$ (nonzero 2-torsion).
When $A,B$ are both even the sum is zero. When exactly one is odd the
sum is nonzero. When both are odd it is zero exactly if $[i]T=T$.
Of the three nonzero 2-torsion points, only $(0,0)$ is fixed by $[i]$.
Therefore the exact alternatives are

$$
I=(\rho)\quad\text{or}\quad I=((\rho/2)(1+i)),
\qquad N(I)=\rho^2\quad\text{or}\quad\rho^2/2,
$$

where the second occurs precisely when $\rho$ is even and $T=(0,0)$.
The same ideals give the corresponding minimum nonzero annihilator
norms because $\mathbb Z[i]$ is Euclidean. At $p=211$ the certified
odd rank 53 gives norm $2809$, rather than the split bound below $p$.
Thus the direct Gaussian-ideal method cannot yield a linear norm
bound at inert primes with ranks much greater than $\sqrt p$.
This is a limitation of this method, not a lower bound on $\lambda_p$.

## Draft D. Ordinary abc forces simple primitive denominator mass (conditional)

**Hypothesis:** ordinary integer abc, E1.1 / Brocard.AbcBound, for
every $\epsilon>0$ with an unspecified constant $K_\epsilon$.
The following written consequences do not use the announced explicit
strengthening. They retain E6.1's full-group input for claims about
all primitive tuples.

Write $(a,b,c,d)=(a_r,b_r,c_r,d_r)$. The identity

$$
36b^4+c^2d^2=a^4
$$

has coprime positive summands: $\gcd(a,b)=1$ and $\gcd(a,6)=1$
by E6.1, hence $\gcd(a^4,36b^4)=1$. Also $cd<a^2$.
Its radical is at most $6a^3\operatorname{rad}(b)$.
Ordinary abc therefore gives

$$
\log\operatorname{rad}(b)\ge
\left(1-\frac{4\epsilon}{1+\epsilon}\right)\log a
-\log6-\frac{\log K_\epsilon}{1+\epsilon}.
\tag{D1}
$$

Since $\operatorname{rad}(b)\le b<a$ and $\epsilon$ is arbitrary,
E6.7 gives

$$
\log b_r=\frac{\kappa}{2}r^2+o(r^2),\qquad
\log(b_r/\operatorname{rad}(b_r))=o(r^2).
\tag{D2}
$$

If $S_r=\prod_{v_p(b_r)=1}p$, then
$\log(b_r/S_r)\le2\log(b_r/\operatorname{rad}(b_r))$
by $e\le2(e-1)$ for $e\ge2$. Thus $\log S_r\sim\log b_r$.

We can separate the primitive primes exactly. Let

$$
G_r=\prod_{\rho_p=r}p^{\lambda_p},\qquad
U_r=\prod_{\rho_p=r,\ \lambda_p=1}p.
$$

All products are finite since these primes divide $b_r$. The E6.2
valuation law gives

$$
\log b_r=\sum_{d\mid r}\log G_d+\xi_r,\quad
\xi_r=\sum_{\rho_p\mid r}v_p(r/\rho_p)\log p,\quad
0\le\xi_r\le\log r.
$$

Möbius inversion and (D2) now give

$$
\log G_r=\frac{\kappa}{2}J_2(r)+o(r^2),\qquad
J_2(r)=r^2\prod_{p\mid r}(1-p^{-2}).
$$

For the error, given any $\gamma>0$, the errors at sufficiently large
divisors $d$ are bounded by $\gamma d^2$. Their sum is at most
$\gamma\zeta(2)r^2$; the finitely many small divisors contribute a
bounded sum. The $\xi_d$ sum is also $o(r^2)$, since
$\tau(r)\log r\le2\sqrt r\log r$. Finally
$\log G_r-\log U_r\le2\log(b_r/\operatorname{rad}(b_r))$.
We obtain the precise conditional primitive mass formula

$$
\boxed{\log U_r=\frac{\kappa}{2}J_2(r)+o(r^2).}\tag{D3}
$$

In particular, since $J_2(r)\ge r^2/\zeta(2)$, every sufficiently
large index has a primitive divisor of valuation one, with the product
of such primes at least $\exp(c r^2)$ for some fixed $c>0$.

For $r>3$, every primitive prime is good and $\rho_p=r\le p/2$,
hence $p\ge2r$. If $n!\mid b_r$, the dyadic law gives
$r\ge2^{\lfloor n/2\rfloor-1}>n/2$ for $n\ge8$.
Consequently for all sufficiently large $n$, all admissible $r$ have
$\prod_{\rho_p=r,\lambda_p=1}p\mid b_r/n!$ with each prime occurring
exactly once and exceeding $n$. In particular $b_r/n!$ cannot be
powerful (all prime exponents at least two), and cannot equal one.
Even the product of *all* valuation-one primes of $b_r$ above $n$
has logarithm $\log b_r-o(r^2)$ uniformly as $n\to\infty$ over admissible
$r$, since omitting the small primes costs at most $\vartheta(n)=O(n)$.
Also $\log(n!)=o(r^2)$ uniformly by the dyadic lower bound. Hence the
logarithm of this product is asymptotic to $\log(b_r/n!)$.

The general connection between abc and elliptic non-Wieferich primes
is classical: Silverman, *Wieferich's criterion and the abc-conjecture*,
JNT 30 (1988), DOI 10.1016/0022-314X(88)90019-4 (abstract opened).
No quantitative theorem from that paper is invoked in (D3).
We make no novelty claim for this explicit Jordan-totient mass formula.

## Draft E. A secondary improvement under ordinary abc, and an announced-abc lead

For good $p$, apply (D2) at $r=\rho_p$:

$$
(\lambda_p-1)\log p\le
\log(b_{\rho_p}/\operatorname{rad}(b_{\rho_p}))=o(\rho_p^2).
$$

Here $\rho_p\to\infty$ as $p\to\infty$, since the union of prime
divisors of finitely many $b_r$ is finite. With $\rho_p\le p/2$,
this yields $\lambda_p\log p=o(p^2)$. Keep E6.11's stronger $O(p)$
estimate at split primes.

For fixed $A>0$, use split cutoff $x=(n\log n)^{1/2}$ and inert cutoff
$y=A(n\log n)^{1/3}$. E6.2 gives a lower bound for $\log R_n$
by the sum of $(k_p-\lambda_p)\log p$ over those primes.
For each progression, the factorial contribution is
$(n/2)\log(\text{cutoff})+O(n)$ by Legendre and E6.11's progression
Mertens sum. The $O(n)$ constant here is independent of $A$,
since the Mertens remainder is bounded uniformly in the cutoff
and the full Legendre error summed over $p\le n$ is $O(n)$.
The split depth cost is $O(x^2/\log x)=O(n)$.
The inert cost is $o(y^3/\log y)=o_A(n)$ for fixed $A$:
for any fixed small $\gamma>0$, eventually each depth cost is
bounded by $\gamma p^2$, and the finite prefix contributes $O_\gamma(1)$.
Thus

$$
\log R_n\ge \tfrac5{12}\log(n!)+\tfrac5{12}n\log\log n+
\tfrac12n\log A-Cn-o_A(n)
$$

for a constant $C$ independent of $A$. Taking arbitrarily large fixed
$A$ proves the strictly stronger secondary-scale statement

$$
\boxed{\frac{\log R_n-\frac5{12}\log(n!)-\frac5{12}n\log\log n}{n}
\longrightarrow+\infty.}\tag{E1}
$$

Ordinary abc gives no specified rate in (E1); in particular it has not
improved the leading coefficient in E6.11.

### Additional explicit-abc hypothesis (not ordinary abc)

Current main records E1.43 as an announced, unproved hypothesis:
for every integer $j\ge0$, coprime positive $u+v=w$ satisfy

$$
w\le K_j\operatorname{rad}(uvw)^{1+1/(j+1)},
\qquad K_j=2^{2^{2^{12j+90}}}.
$$

[Exact formulation on main](https://github.com/glorpware/brocard-problem/blob/main/branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality).
The repository's source description was read, not the original
Alpöge archive in this run. This is an explicit extra conjectural
hypothesis, not an established theorem. The older E6 branch base
does not contain that registered node; integration requires reconciling
with current main and recording E1.43 as a dependency.

Under that exact displayed hypothesis, choose for sufficiently large $r$

$$
j=\left\lfloor\frac{\log_2\log_2 r-90}{12}\right\rfloor\ge0.
$$

Then $\log K_j\le r\log2$, and $4/(j+2)=O(1/\log\log r)$.
Substitute $\epsilon=1/(j+1)$ in (D1). With $\log a_r<2r^2$,
this gives

$$
\log(b_r/\operatorname{rad}(b_r))=O(r^2/\log\log r).
$$

The function $z^2/\log\log z$ is eventually increasing, so by
$\rho_p\to\infty$ and $\rho_p\le p/2$ this implies
$\lambda_p\log p=O(p^2/\log\log p)$.
Use inert cutoff $y=(n\log n\log\log n)^{1/3}$ and the same split
cutoff as above. The inert depth cost is
$O(y^3/(\log y\log\log y))=O(n)$, by splitting the sum at $\sqrt y$
and using $\pi(y)=O(y/\log y)$. The progression prime sums now yield

$$
\boxed{\log R_n\ge\tfrac5{12}\log(n!)+
 \tfrac5{12}n\log\log n+\tfrac16 n\log\log\log n-O(n).}\tag{E2}
$$

This depends on the entire family of inequalities of E1.43 with growing
$j$, not merely its $j=0$ case. It supplies a quantitative secondary
term but no practical onset or leading-exponent improvement. No
formalization or separate verification of the announced conjecture
is claimed. Treat this subsection as a draft conditional lead.

## Draft F. Finite depth scan through 1,000,000

The [new scan](../../scripts/geometry/elliptic_depth_scan.py) and
[certificate](../computations/elliptic-depth-scan-1000000.json)
check every prime $p\le10^6$. The result is 78,498 primes, of which
39,174 split and 39,320 inert primes at least 11 are checked by
both modular methods. The four small primes have the exact witnesses
already established in E6.2. Only $p=211$ has depth greater than one:
$\rho_{211}=53$, $\lambda_{211}=2$. This scan determines depths for
all primes and exact ranks only for exceptions; it is not a full
million-bound rank table or an enumeration of enormous $R_n$.
E6.3 and E6.9 then imply the finite identity

$$
R_n=1\ (0\le n\le2),\quad
R_n=\frac{3n!}{\operatorname{rad}(n!)}\ (3\le n\le421),\quad
R_n=\frac{3n!}{211\operatorname{rad}(n!)}\ (422\le n\le10^6).
$$

No extrapolation beyond the bound is made.

**Arithmetic method A:** a projective x-coordinate differential-addition
ladder. With $x=X/Z$, doubling is

$$
(X:Z)\mapsto((X^2+36Z^2)^2:4XZ(X^2-36Z^2)).
$$

For adjacent multiples with coordinates $(X:Z),(Y:W)$, the coordinate
of their sum is

$$
(4(XY+36ZW)^2:25(XW-YZ)^2).
$$

This is the chord-and-tangent identity
$x(T+V)x(T-V)=(x(T)x(V)+36)^2/(x(T)-x(V))^2$
and $x(T-V)=25/4$. The formulas extend to infinity. For $p\ge11$,
doubling cannot have both coordinates zero modulo $p$: if $XZ=0$ the
numerator is a unit, and if $X^2=36Z^2$ its numerator is nonzero.
For differential addition, a simultaneous zero would force equal
x-coordinates of the adjacent points. They cannot be equal points
since $Q\ne O$ mod $p$, and cannot both be infinity. If opposite
points, the numerator-zero condition implies the doubled point has
x-coordinate zero by the doubling formula, contradicting
$x(Q)=25/4\ne0\bmod p$. Thus the formulas keep primitive projective
coordinates. When the result reduces to infinity, its $Z$ valuation
is twice the denominator-root valuation. Evaluate initially modulo
$p^3$ (distinguishes denominator depth one from at least two), and
increase precision if necessary.

**Arithmetic method B:** the Ward recurrence for
$W_m=2^{m^2-1}\psi_m(Q)$, with $W_1=1$, $W_2=-70$,
$W_3=-1319901$, $W_4=241717895860$, as in E6.10.
At $p\ge11$, $W_2$ is a unit, so the recurrence can be evaluated
modulo $p^t$ with exact integer modular arithmetic. Start at $t=2$.
At a good prime the division-polynomial denominator formula gives
$v_p(W_m)=v_p(b_m)$ at the annihilating multiples here (see the
division-polynomial source linked in E6.5). The two methods compare
the annihilation test mod $p$ and, after adaptively increasing
precision, compare exact valuations $v_p(Z)=2v_p(W_m)$.

**Choice of multiplier:** if $p\equiv3\bmod4$, try $(p+1)/4$.
If $p=a^2+b^2\equiv1\bmod4$ with odd positive $a$ and even $b>0$,
try both $(p+1\pm2a)/4$. These are candidate group-order quarters
from the earlier CM count. Importantly, the program checks
annihilation using both methods and requires $0<m<p$;
it does not assume the sign of the CM trace or need a separate
point-count theorem for the certificate. If the verified
multiplier is $m$, then $\rho_p\mid m$ and $p\nmid m$, so E6.2
identifies the checked valuation with $\lambda_p$. At an exceptional
prime, factor removal determines the exact rank and both methods
test each reduction. All decisions are integer-exact.

**Checks actually executed in this run:**

- Scan through 1,000 as a smoke test, agreeing with E6.5.
- Two complete scans through 1,000,000, with byte-identical JSON.
- Sieve coverage compared against SymPy primerange for all 78,498 primes.
- 2,960 pairs of indices $1\le r\le40$ and primes $11\le p\le400$:
  direct Fraction chord-and-tangent arithmetic gave the exact reduced
  rational x-coordinate and its square denominator root. Compared
  with the ladder modulo $p^5$ and truncated Ward valuation modulo $p^3$.
  All comparisons passed. Reproduction snippet follows.
- No independent agent or human review, no Lean build, no full pytest,
  formatting, typecheck, database, or repository validation run.
  Certificate and script hashes were computed from the local tested files;
  remote blobs were verified to match the local Git object hashes.

Reproduce using Python 3.13 (standard-library scan):

~~~sh
python3 scripts/geometry/elliptic_depth_scan.py --bound 1000000 > /tmp/e6-depth.json
cmp /tmp/e6-depth.json docs/computations/elliptic-depth-scan-1000000.json
~~~

SHA-256 of tested scan:
`377693bd3c4f415ef6e1be8d32764bfa56aa644ddd3b79d72c97b5ce845d59af`.
SHA-256 of JSON:
`8cf9d4b6107a900370147920fc8c23fad30dbe5e3b042e17beaee8b7ae5120c9`.
Canonical depth-table digest (ASCII p,lambda + newline, increasing primes):
`e7cb95415dba8395dabf1e48e537266544c39482b9d10fcaaf0ee68cf4e02be4`.

Independent exact rational comparison, run from scripts/geometry:

~~~python
from fractions import Fraction as F
from math import isqrt
import elliptic_depth_scan as s

P = (F(25, 4), F(-35, 8))


def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and y == -v:
        return None
    t = (3 * x * x - 36) / (2 * y) if P == Q else (v - y) / (u - x)
    xx = t * t - x - u
    return xx, t * (x - xx) - y


T = None
count = 0
for r in range(1, 41):
    T = add(T, P)
    xx = T[0]
    a, b = xx.numerator, xx.denominator
    den = isqrt(b)
    assert den * den == b
    for p in s.primes(400):
        if p < 11:
            continue
        x, z = s.x_ladder(r, p**5, p)
        assert (x * b - z * a) % p**5 == 0 and not (x % p == z % p == 0)
        w = s.ward(r, p**3)
        assert min(s.valuation(den, p), 3) == (s.valuation(w, p) if w else 3)
        count += 1
assert count == 2960
~~~

The sieve cross-check separately used
`s.primes(1000000)==list(sympy.primerange(1,1000001))`.

## Integration / next work

The following are proposed claim groups, not registered IDs. The draft
[Lean source](../../lean/FactorialEllipticDepthDraft.lean) attempts only
finite algebra (cap identity and inequalities, differential-addition
polynomial identity, valuation-one mass). It is not compiled and has no
project import or axiom-audit registration.

| Draft | Dependencies and review requirements |
|---|---|
| A | E6.2, E6.3, E6.9; unconditional CM open-image theorem and fixed-modulus Chebotarev; audit split/inert prime counting and limits |
| B | E6.2, E6.3, E6.9, Legendre, Mertens; A only for the refined second-order formula; review weak convergence and threshold endpoints |
| C | E6.2 and explicit automorphism; check the even-rank torsion alternatives |
| D | Ordinary abc explicitly; E6.1, E6.2, E6.7; review coprime triple, height normalization, Möbius error and factorial uniformity |
| E | Ordinary abc explicitly for (E1), also E6.11; additional E1.43 conjectural family for (E2), not its single exponent-two case |
| F | E6.2, E6.3, E6.9; exact local scan plus replay and independent referee; no range claim beyond 1,000,000 |

The project registry and generated indexes are intentionally untouched
until these obligations can be met in a complete clone. Merge/rebase
against current main only after review, since its separate research
updates and new standing hypothesis should not be overwritten.

The central unresolved target is (B2). Ordinary abc proves (D3) and
the secondary improvement (E1), but does not establish the weighted
sparsity of polynomially deep exceptional primes. The Gaussian method
has the exact obstruction in C at inert primes; do not assume the
linear split bound there. The finite absence of new exceptions supplies
no asymptotic distribution. The split/inert global leading height
exponent remains 5/6 minus epsilon unconditionally.
