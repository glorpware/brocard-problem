# J8 continuation: rough-squarefree gaps, a critical prime-square dichotomy, and the full radical spectrum under bounded-degree abc

Research continuation of J8.15–J8.19 (base
d62929d16f44ad7689250fb60534f0ed53d4625b), 2026-12-09.
No claim of mathematical priority is made. The proofs below await a
separate hostile referee; the registry uses heuristic for new written
claims and computed for the exact finite comparisons. No new Lean
verification is claimed.

**Hypotheses:** J8.20–J8.21 assume only ordinary integer abc as in
Brocard.AbcBound. J8.22–J8.24 are unconditional, apart from the
explicitly marked abc lower bound on a minimum in J8.24. J8.25 uses
an ADDITIONAL conjecture about algebraic points of bounded degree,
not supplied by the repository's standing ordinary abc hypothesis.
J8.26 is finite arithmetic only.

## Setup and shell convention

Fix an integer k>=2. Write

$$
F=n!,\quad L=\log F,\quad R=\prod_{p\le n}p,\quad
D=|m^k-F|,\quad g=\gcd(F,m^k).
$$

For z>0 let $S_n(z)=\prod_{p\le n}p^{v_p(z)}$,
$z_{>n}=z/S_n(z)$, and $r_n(z)=\operatorname{rad}(z_{>n})$.
A rough-squarefree integer means that its part supported on primes
greater than n is squarefree; the part supported on smaller primes
need not be squarefree. Since $R\le4^n$ and $n=o(L)$,
full and rough radicals have the same normalized logarithmic limits.

Use the J8.16 admissible parameters

$$
0\le\gamma<1,\quad c=(1-\gamma)/k,\quad
1-c\le\delta\le1,\quad \sigma=\delta-1+c,\quad
A,B\ge0,\quad A+B\le\sigma.
$$

In the present continuation define

$$
s=\sigma-A-B,\qquad u=c-A,\qquad
v=\delta-\gamma-B=(k-1)c+A+s.
$$

Here s is the unused multiplicity budget, and u,v are the remaining
rough-part capacities. In particular $u+v=kc+s$, $0\le s\le c$,
and if $s>0$ then $u\ge s>0$, $v>0$.

Use exactly the integer construction of J8.16 on any one fixed
good-index set $\mathcal G_{p,k}$ of J8.15, where p is an odd prime
not dividing k and q=2. Thus h^k divides F, $\log h/L\to\gamma/k$,
$Y=F/h^k$, $y=Y^{1/k}$, $t_0=\lfloor y\rfloor$,
$T=\lfloor t_0/(4pq nR)\rfloor$, and

$$
Q=q^{1+\lfloor\log_q T^{A/c}\rfloor},\quad
P=p^{1+\lfloor\log_p T^{B/c}\rfloor},\quad
W=\lfloor T^{s/c}\rfloor,\quad M=QPR.
$$

The congruences of J8.16 prescribe one class $r\bmod M$:
$t\equiv Q\bmod qQ$; $t^k\equiv Y+P\bmod pP$
with a fixed lifted unit root modulo pP; $t\equiv1\bmod\ell$
for all other primes $\ell\le n$.
The construction chose $h$ with maximal kth-power valuation at p,q
and rounded $\gamma e_\ell/k$ at all remaining primes,
where $e_\ell=v_\ell(F)$.

Instead of taking only one representative, take every representative
in either of the two integer intervals

$$
I_+=(t_0+MW,t_0+2MW],\qquad
I_-=(t_0-2MW,t_0-MW].
\tag{1}
$$

Each contains exactly W members of the residue class, by its length
MW, so each signed shell is a sequence of W consecutive terms in
that progression. The bound $MW\le y/(4n)$ and the fact that
$y$ is not an integer imply that every representative has positive
t for sufficiently large n, strict sign, $MW<|t-y|\le2MW$, and
$t/y\to1$ uniformly. (Bertrand's postulate gives a prime in
$(n/2,n]$ of valuation one in F and Y, so Y cannot be a kth power.)
For every candidate set $m=ht$; the exact J8.16 identities hold
uniformly:

$$
g=h^k d_0,\quad d_0=q^{e_q\bmod k},\quad
S_n(m)=hQ,\quad S_n(D)=gP.
$$

Consequently

$$
U(t):=m_{>n}=t/Q,\qquad
V(t):=D_{>n}=\frac{|t^k-Y|}{d_0P}.
$$

Both U(t),V(t) are positive integers coprime to R. The normalized
logs of g,D converge uniformly to gamma,delta, and

$$
W=F^{s+o(1)},\quad U(t)=F^{u+o(1)},\quad
V(t)=F^{v+o(1)}.
\tag{2}
$$

When s>0, W tends to infinity. The endpoint s=0 is already covered
at logarithmic scale by J8.17 and is not included in density
assertions below. The endpoint gamma=1 has only the zero radical
coordinates and can be handled by J8.4/J8.17.

Write the logarithmic rough radical losses

$$
\lambda_U(t)=\log(U(t)/\operatorname{rad}U(t)),\qquad
\lambda_V(t)=\log(V(t)/\operatorname{rad}V(t)).
$$

Ordinary abc, with fixed epsilon and its uniform constant, gives from
J8.5 and J8.16 (the gcd-normalized inequality of J7.1)

$$
\limsup_{n\to\infty}\ \max_{t\ {\rm in\ shell}}
 \frac{\lambda_U(t)+\lambda_V(t)}{L}\le s.
\tag{3}
$$

Indeed the lower bound on the sum of rough radical logs divided by L
is $(1-\gamma)/(1+\varepsilon)-o(1)$; subtract it from
$(u+v)+o(1)$ and then let epsilon decrease to zero. This argument
establishes a uniform limsup, not a numerical error term.

## Main results

### J8.20 Ordinary abc eliminates base square repeats at density one

Plain statement: If s>0, ordinary integer abc implies that the
fraction of candidates in either shell (1) with squarefree U(t)
tends to one. This includes arbitrary fixed A,B allowed by J8.16
with positive unused budget. In particular the base radical attains
u for almost all candidates, even when the gap radical is not
controlled.

Proof idea: an elementary congruence sieve handles primes up to a
small positive power of F. A fixed homogeneous product of linear
forms, evaluated on successive members of the divided progression,
bounds the number of large-square exceptions per fixed block.
This adapts Granville's fixed binary-form abc estimate and the
block argument in Entin's appendix to the present changing modulus.
No varying-coefficient polynomial estimate is assumed.

First, the following elementary root bound is useful for both
coordinates. For a prime $\ell>n$ and sufficiently large n>=k,
the step M is a unit modulo $\ell^2$. The polynomial $T^k-Y$
has at most k roots modulo $\ell$, all simple because
$\ell\nmid kY$. Each root has exactly one lift modulo $\ell^2$.
Thus among W consecutive positions in the progression at most
$k(W/\ell^2+1)$ have $\ell^2\mid V(t)$; the removed factor d_0P
is a unit there. The base U(t) is a progression of step M/Q,
also a unit modulo $\ell^2$, so its analogous count is at most
$W/\ell^2+1$. For any real Z>=1, the union of both kinds of
exceptions with $n<\ell\le Z$ has size at most

$$
(k+1)(W/n+Z). \tag{4}
$$

Here $\sum_{\ell>n}\ell^{-2}\le\sum_{j>n}j^{-2}\le1/n$ and
the number of primes up to Z is at most Z.
If $Z=F^\eta$ with $0<\eta<s$, (4) is o(W).

Now fix a block length N>=3 independent of n. For any full block
of N candidates write their base rough parts as
$x,x+b,\ldots,x+(N-1)b$, where $b=M/Q$.
The exact smooth-part identities imply $\gcd(x,b)=1$:
both x and its successors are coprime to R and b is n-smooth.
Also $b\le y/(4nQ)$, and $x\sim y/Q$ uniformly.
Hence $\max(x,b)=x$ for sufficiently large n and $\log x/L\to u$.

Granville, *ABC Allows Us to Count Squarefrees*, IMRN 1998 no.19,
991–1009, Theorem 5, p.994, gives under ordinary abc, for any fixed
homogeneous squarefree binary form f and fixed epsilon>0,

$$
\operatorname{rad}(f(x,b))\gg_{f,\varepsilon}
\max(|x|,|b|)^{\deg f-2-\varepsilon}
$$

on coprime inputs with nonzero value. Apply it to the SINGLE FIXED
form $f_N(X,Z)=Z\prod_{i=0}^{N-1}(X+iZ)$, of degree N+1,
whose projective linear factors are distinct. It is important that
the coefficients of this form depend only on N, not on n or M.
Since $\log\operatorname{rad}(b)\le\log R=o(L)$ and
$\operatorname{rad}(f_N(x,b))\le\operatorname{rad}(b) \prod_i\operatorname{rad}(x+ib)$, we obtain

$$
\sum_{i=0}^{N-1}\lambda_U(t_i)
 \le ((1+\varepsilon)u+o(1))L.
\tag{5}
$$

For fixed N and epsilon the error is uniform over all full blocks
of the shell, since the size estimates are uniform.

If a base is divisible by the square of a prime $\ell>F^\eta$,
then its loss is at least $\eta L$. Choose epsilon=1/2.
For each fixed N, eventually at most $2u/\eta+1$ positions per
block can have this property. Partition the shell into full blocks
and fewer than N remaining positions. The limsup fraction of
large-square positions is at most $(2u/\eta+1)/N$. Now let
N tend to infinity AFTER taking n to infinity. The fraction is
zero. Combine with (4) at any fixed $0<\eta<s$ to prove the claim.

The argument proves actual squarefreeness of the rough part,
not just negligible logarithmic radical loss. It does not assert
that the base is squarefree if its prescribed small-prime part
contains repeated primes. A version for any family of n-smooth
steps with divided progression primitive and the same uniform
size/width conditions follows by the identical proof.

Sources: Granville, Theorem 5 and Section 3 (proof via Belyi),
https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf ;
Alexei Entin, Appendix A, Proposition A.4, in Carmon–Entin,
*On square-free values of large polynomials over the rational
function field*, arXiv:1605.07765, p.18 of v1,
https://arxiv.org/pdf/1605.07765 . The latter uses fixed blocks in
ordinary integer intervals. These source pages and theorem
statements were inspected, including the page images.

### J8.21 Critical isolated prime-square dichotomy under ordinary abc

Plain statement: Fix s>0. For every fixed $0<\eta<s/2$, a fraction
$1-o(1)$ of each shell (1) satisfies the following dichotomy:
U(t) is squarefree, and either V(t) is squarefree, or there is
exactly one repeated prime $\ell>n$ in V(t), with

$$
v_\ell(V(t))=2,\qquad F^{s-\eta}<\ell\le F^{s+o(1)}.
$$

The o(1) in the upper exponent is uniform. In the second case
$\lambda_V(t)=\log\ell$. In particular the random normalized
radical coordinates for uniform t in the shell concentrate in
distance to the two-point set

$$
\lbrace(u,v),\ (u,v-s)\rbrace
=\lbrace(u,v),\ (u,kc-u)\rbrace.
\tag{6}
$$

The second point lies on the previously attained minimal-sum
face. No limiting probability for the two alternatives is asserted.

Proof idea: use the positive-width sieve up to almost the full
progression width and the uniform total loss bound from abc.

Take Z=F^{s-\eta}. Equation (4) shows that the fraction with
any repeated prime in $(n,Z]$ in either coordinate tends to zero.
By J8.20 discard the o(W) base-repeat positions.
If the remaining V has two distinct repeated primes above Z, or
one above Z with valuation at least three, its log loss is greater
than $2(s-\eta)L>sL$. Equation (3) rules this out eventually.
Therefore exactly one square can remain. Its logarithmic loss
is at most $(s+o(1))L$ by (3), proving the bounds. All assertions
are uniform over the remaining positions for a fixed eta.
For every fixed distance tolerance in (6), choose eta sufficiently
small and take n large; this proves concentration in probability
near the two-point set. Full radicals differ by only o(L).
This does not say that the interior alternative has positive
frequency, and does not apply to arbitrary adversarial sequences
of bases outside the CRT families. It reduces the unresolved
density question to a single critical prime-square tail.

### J8.22 Uniform quadratic norm counting near the positive square root

Plain statement (unconditional): for all integers Y>=1 and
nonzero a, the number of pairs of positive integers (t,z) with

$$
t^2-a z^2=Y,\qquad \sqrt Y/2\le t\le3\sqrt Y/2
$$

is at most $6\tau(Y)$, independently of a.
For positive a, $2\tau(Y)$ suffices.

Proof idea: count integral ideals of norm Y and then the units
relating generators within the restricted archimedean range.
This is a local-in-t specialization of the usual quadratic norm
method for controlling large square divisors.

If a is a positive square, factor
$(t-\sqrt a z)(t+\sqrt a z)=Y$ into positive integers
(the first is positive since Y>0). There are at most tau(Y)
ordered divisor choices for the smaller factor, and each
determines at most one pair (t,z).

Otherwise K=Q(sqrt a) is quadratic, and
$\alpha=t+z\sqrt a$ is integral of norm Y. Distinct pairs
give distinct elements. The principal integral ideal $(\alpha)$
has norm Y. There are at most tau(Y) integral ideals of norm Y:
at each rational prime with exponent e in Y, a split prime
gives e+1 exponent allocations, an inert prime gives at most one
allocation, and a ramified prime also at most one. Unique
factorization of IDEALS, not of elements, is used.

Generators of the same ideal differ by a unit. If K is imaginary,
there are at most six units. If K is real, a>0, then t>=sqrt Y and

$$
\sqrt Y\le\alpha=t+\sqrt{t^2-Y}<3\sqrt Y.
$$

Every such alpha is positive with positive conjugate. For two
distinct such generators ordered by their positive real embeddings,
their ratio is a positive unit e>1 of norm one.
Its trace $e+e^{-1}$ is an integer greater than two, so
$e\ge(3+\sqrt5)/2>2$. Three distinct generators in the displayed
range would have extremal ratio greater than four, contradicting
the ratio bound three. Thus there are at most two per ideal.
This proves the asserted estimates, including nonsquare or
negative coefficients with square factors and Y a square.

Literature comparison: Friedlander–Iwaniec, *Square-free values
of quadratic polynomials*, Proc. Edinburgh Math. Soc. 53 (2010),
385–392, Section 2, especially (2.4)–(2.6), p.386, use the same
norm-ideal/unit method for a large-square tail in m^2+D.
DOI https://doi.org/10.1017/S0013091508000989 .
The paper's first-result argument and page image were read.
Our near-root restriction bounds the number of real units per
ideal by two; this adaptation is not a priority claim.
The later square-sieve estimates of that paper concern a different
range and are not assumed here.

### J8.23 Unconditional interior and finite quadratic progression sieve

Plain statement: consider any finite sequence of W consecutive
terms in one progression $t\equiv r\bmod M$, on a fixed strict
side of sqrt Y, in $[\sqrt Y/2,3\sqrt Y/2]$. Here n>=2,
Y,M are positive n-smooth integers, Q divides both the step M
and every t, and C is a positive n-smooth common divisor of
the positive gaps $|t^2-Y|$. Put

$$
U_{\max}=\max_t(t/Q),\quad V_{\max}=\max_t |t^2-Y|/C.
$$

The number of positions with a repeated prime greater than n
in the base quotient or the gap quotient is

$$
O\left(W/n+\sqrt{U_{\max}}+\tau(Y)V_{\max}^{1/3}\right)
\tag{7}
$$

with an absolute constant, when Q is n-smooth (automatic from
Q|M). More precisely, for any cutoff Z>=1 the base bad count
is at most $W/n+\lfloor\sqrt{U_{\max}}\rfloor$ and the gap
bad count is at most

$$
2W/n+2Z+6\tau(Y)\lfloor V_{\max}/Z^2\rfloor.
\tag{8}
$$

All bounds are unconditional; no claim that the quotients
are themselves n-rough is needed for these finite estimates.

Proof idea: use the elementary congruence bound for small square
primes, and for large square primes fix the complementary
cofactor, reducing to J8.22. Optimize the cutoff.

For base repeats, every prime greater than n is a unit in the
divided step M/Q; only primes at most sqrt(U_max) can occur squared.
Their union bound is at most $W/n+\lfloor\sqrt{U_{\max}}\rfloor$.
For gap repeats at primes $\ell>n$ with $\ell\le Z$, the
quadratic polynomial has at most two simple roots modulo $\ell$,
each lifting uniquely modulo $\ell^2$; $\ell\nmid 2YCM$.
Their union bound is $2W/n+2Z$. For $\ell>\max(n,Z)$
with $\ell^2$ dividing the gap quotient, put

$$
d=|t^2-Y|/(C\ell^2),\quad 1\le d\le V_{\max}/Z^2.
$$

With sign $\epsilon_0=1$ above the root and -1 below, the equation is
$t^2-\epsilon_0 C d\ell^2=Y$. For each d the number of all
positive solutions (t,z), allowing arbitrary z rather than just
prime ell and dropping the progression restriction, is at most
$6\tau(Y)$ by J8.22. Summing over d gives (8). This counts
witnesses with possible multiplicity and therefore bounds positions.
Choose Z equal to the floor of $V_{\max}^{1/3}$ (at least one).
It is permitted to be smaller than n: in that case the first
prime range is empty. Since $\lfloor x\rfloor\ge x/2$ for x>=1,
(7) follows.

Apply (7) to the CRT shells (1) at k=2, with
$C=d_0P$, $Q$ as constructed. Here $\tau(Y)\le\tau(F)=F^{o(1)}$.
For example $\tau(N)=O_\varepsilon(N^\varepsilon)$ for every
epsilon>0: at all sufficiently large primes $p$, $e+1\le2^e \le p^{\varepsilon e/2}$; absorb the finitely many remaining
prime factors into a fixed constant times $N^{\varepsilon/2}$.
Together with (2) this gives

$$
\frac{\operatorname{card}\lbrace\text{base or gap rough repeats}\rbrace}W
 \ll 1/n+F^{u/2-s+o(1)}+F^{v/3-s+o(1)}.
\tag{9}
$$

If $v<3s$, then $v=c+A+s$ implies $2s>c+A\ge u$.
Both power terms tend to zero. Thus a fraction $1-o(1)$ of all
candidates simultaneously have squarefree U and V.
This establishes unconditional simultaneous attainment of
$r_m=u,\ r_D=v$ at these prescribed smooth masses.

To project to the joint radical coordinates, start with any fixed
admissible gamma,delta and nonnegative r_m,r_D with
$r_m\le c,\ r_D\le\delta-\gamma,\ r_m+r_D\ge2c$.
Choose $A=c-r_m$, $B=\delta-\gamma-r_D$.
Then $s=r_m+r_D-2c$, $u=r_m$, $v=r_D$.
The strict condition $v<3s$ is precisely

$$
3r_m+2r_D>6c=3(1-\gamma). \tag{10}
$$

Every point satisfying (10) is attained without abc, on both
sides, along each fixed good-index set of J8.15.
The realized points need not lie on the minimal-sum face.
There are such points for a given gamma<1,delta iff
$\sigma>c/2$, i.e. $\delta>(3+\gamma)/4$:
the maximum of the left side in (10) is at the top corner
$(c,c+\sigma)$, where it equals $5c+2\sigma$.
The closed attainable limit set also contains the boundary of
this strict subregion by diagonal selection; the density
assertion (9) is only made with strict exponents.
For k>2 the quadratic cofactor argument here is not applied.
The condition (10) is sufficient, not proved necessary.

### J8.24 All-index squarefree square-gap shells and a minimum bound

Plain statement: fix $0\le\gamma<1$, $k=2$,
$c=(1-\gamma)/2$ and $\delta>(3+\gamma)/4$ with $\delta\le1$.
Let $h=\prod_{p\le n}p^{\lfloor\gamma v_p(F)/2\rfloor}$,
$Y=F/h^2$, $y=\sqrt Y$, $t_0=\lfloor y\rfloor$, and
$H=\lfloor F^\sigma/n\rfloor$, $\sigma=\delta-1+c$.
In either integer interval $(t_0+H,t_0+2H]$ or
$(t_0-2H,t_0-H]$, the number of t with $\gcd(t,R)=1$ and both
t and $|t^2-Y|$ squarefree is

$$
(1+o(1))H\prod_{p\le n}(1-1/p).
\tag{11}
$$

This holds on ALL sufficiently large factorial indices, with no
abc hypothesis and no local good-index condition. These bases
$m=ht$ have exact gcd $h^2$, $m^2/F\to1$, $\log D/L\to\delta$,
and rough radical exponents $c,\delta-\gamma$.

Proof idea: choose only the original valuation rounding, so all
small primes remain in Y and the coprime t condition forces
both quotients to be n-rough. Sieve for repeats on the whole
interval, then compare the error with the coprime count.

Since $\gamma<1$, every $e_p-2\lfloor\gamma e_p/2\rfloor\ge1$;
hence every prime p<=n divides Y. If t is coprime to R then
both t and $|t^2-Y|$ are n-rough, and the exact gcd and
smooth-part identities follow. Valuation rounding gives
$\log y/L\to c$ and $y\ge F^c$. As $\sigma\le c$,
$H\le y/n$, so both shell intervals lie in the near-root range
eventually, with gap exponent delta uniformly.
Apply (7) to all H integer t on the chosen side with
M=Q=C=1, $U_{\max}=F^{c+o(1)}$, $V_{\max}=F^{c+\sigma+o(1)}$.
This bounds the total positions with repeated primes >n by

$$
O(H/n+F^{c/2+o(1)}+F^{(c+\sigma)/3+o(1)}).
$$

Inclusion-exclusion gives $H\prod_{p\le n}(1-1/p)+O(2^{\pi(n)})$
coprime positions. The product is $\gg n^{-1/2}$ even without
Mertens' theorem: replace the odd prime factors by all odd
integers 3,5,...,<=n and use
$\log(2j/(2j+1))\ge-1/(2j)$.
Since $\sigma>c/2$, both power errors are
$o(H\prod_{p\le n}(1-1/p))$, as are H/n and the
inclusion-exclusion error $2^{\pi(n)}\le2^n=F^{o(1)}$.
This proves (11).

In particular take gamma=0, h=1. Both m and the ORIGINAL D are
then squarefree and $\gcd(m,F)=1$. For each sign define
$S_k^\pm(n)$ as the minimum positive gap of that sign among
$m\ge1$ with m and D squarefree and $\gcd(m,F)=1$.
For k=2 the minima exist eventually and

$$
\limsup_n \log S_2^\pm(n)/L\le3/4
$$

unconditionally, by (11) for every fixed delta>3/4.
Ordinary abc and J8.2 give the additional lower bound
$\liminf_n\log S_2^\pm(n)/L\ge1/2$.
These are statements about a constrained minimum, not a claim
that squarefree gaps attain exactly the unrestricted exponent
under ordinary abc. J8.25 gives that conclusion under an
additional conjecture.

### J8.25 Full joint radical spectrum under an explicit bounded-degree hypothesis

Plain statement: assume ordinary integer abc AND the following
bounded-degree version of Vojta's truncated counting inequality
on P^1, for algebraic points of degree at most k. For each fixed
N>=3, fixed distinct integer targets i=0,...,N-1 and epsilon>0,
there is a constant C and a finite exceptional set of algebraic
points such that outside that set

$$
(N-2-\varepsilon)h_{\rm W}(\alpha)
\le \frac{1}{[K:\mathbb Q]}
\sum_{i=0}^{N-1}\sum_{\mathfrak p:\operatorname{ord} _ {\mathfrak p}
(\alpha-i)>0}\log N\mathfrak p
 +\frac{\log|\operatorname{Disc}K|}{[K:\mathbb Q]}+C,
\quad K=\mathbb Q(\alpha).
\tag{12}
$$

Here $h_{\rm W}$ is the absolute logarithmic Weil height and
$N\mathfrak p$ denotes absolute ideal norm. The constants and
exceptional set must be independent of K within the degree bound.
This follows as the indicated case of Vojta, *A More General
ABC Conjecture* (2 Dec 1998), Conjecture 2.3, (2.3.1), p.6,
https://swc-math.github.io/aws/1998/98Vojta.pdf ,
using X=P^1, the reduced divisor of the N finite rational
targets, A=O(1), S={infinity}. The canonical bundle has degree
-2. The truncated divisor counting function is at most the sum
of the individual truncated point counting functions in (12);
coincident reductions of targets cannot invalidate this upper
bound. The source statement and page image were inspected.
This is an additional conjectural hypothesis, NOT a proved
consequence of the standing ordinary integer abc.

Under (12), in every positive-width shell (1), a fraction
$1-o(1)$ of candidates have BOTH U and V squarefree, for every
fixed degree k. Consequently the entire joint radical region

$$
0\le\gamma\le1,\quad 1-c\le\delta\le1,\quad
0\le r_m\le c,\quad 0\le r_D\le\delta-\gamma,\quad
r_m+r_D\ge1-\gamma \tag{13}
$$

is attained on both signs (and is necessary by ordinary abc).
The construction works on every sufficiently large index of
each fixed local good set of J8.15, with the original J8.17
logarithmic endpoint construction when s=0. Also for every
fixed k>=2 the minima $S_k^\pm(n)$ from J8.24 exist eventually
on all indices and have exponent $1-1/k$ under (12) and abc.

Proof idea: express consecutive gap values as norms of distances
from a single algebraic point to fixed rational targets. The
pure factorial root field has subfactorial discriminant even
though the normalized gap is factorial-scale. Inequality (12)
then bounds the SUM of large-prime losses across a fixed block,
exactly the ingredient missing from ordinary abc.

For a fixed full block of N terms $t_i=t+iM$, put
$\theta=Y^{1/k}$ and $\alpha=(\theta-t)/M$.
Bertrand's postulate supplies a prime in $(n/2,n]$ of valuation
one in F and Y, so $X^k-Y$ is Eisenstein at that prime.
Thus $K=\mathbb Q(\theta)=\mathbb Q(\alpha)$ has degree exactly k.
Write $Y=\ell_0^k Y_0$, where
$Y_0=\prod_{p\le n}p^{v_p(Y)\bmod k}\le R^{k-1}$.
Then $K=\mathbb Q(Y_0^{1/k})$. Its field discriminant divides
the discriminant of the integral power basis of $Y_0^{1/k}$,
whose absolute value is $k^kY_0^{k-1}$. In particular

$$
\log|\operatorname{Disc}K|
 \le k\log k+(k-1)^2\log R=o(L).
\tag{14}
$$

We do NOT use the possibly much larger discriminant of the
power basis of theta for this bound.

For each i,
$\alpha-i=(\theta-t_i)/M$ and
$|N_{K/\mathbb Q}(\theta-t_i)|=|t_i^k-Y|$.
For every rational prime $p'>n$, $p'\nmid kYM$ for large n.
In particular $p'$ does not divide the discriminant of
$X^k-Y$ and does not divide the index of the order
$\mathbb Z[\theta]$ in the full ring of integers.
By factorization modulo p' of the minimal polynomial, the
prime ideals above p' correspond to its distinct irreducible
factors. A prime ideal dividing $\theta-t_i$ must correspond
to the linear factor $X-t_i\bmod p'$, and at most one such
prime exists, with norm p'. Conversely if p' divides
$|t_i^k-Y|$, that linear factor and its prime ideal exist.
Hence, exactly,

$$
\sum_{\mathfrak p\thinspace|\thinspace p'>n:\operatorname{ord} _ {\mathfrak p}
(\alpha-i)>0}\log N\mathfrak p
=\log r_n(D_i).
\tag{15}
$$

The notation in the sum means prime ideals lying above rational
primes greater than n; the factor h^k in D_i has no such primes.
For primes above rational primes <=n, even summing all prime
ideals gives at most $k\log R$ per target: their total residue
degrees over one rational prime are at most k.
Thus the small-prime contribution over N fixed targets is o(L).

The key height lower bound needs no archimedean approximation
or estimate on the fundamental units of the varying fields.
From $h_{\rm W}(\alpha)=h_{\rm W}(1/\alpha)$ and the nonnegative
finite-place summands in the height formula,

$$
k h_{\rm W}(\alpha)
 \ge \sum_{\mathfrak p\thinspace|\thinspace p'>n}
     \operatorname{ord} _ {\mathfrak p}(\theta-t)
       \log N\mathfrak p
 =\log V(t)=(v+o(1))L. \tag{16}
$$

At these primes M is a unit, theta-t is integral, and the sum
with multiplicities is the rough part of its norm. All errors
in (14)–(16) are uniform in the block. As v>0, the height
tends uniformly to infinity; the fixed finite exceptional set
in (12) can therefore be omitted for sufficiently large n.

Apply (12) and multiply by k. Using (14)–(16) gives

$$
(N-2-\varepsilon)(v+o(1))L
 \le \sum_{i=0}^{N-1}\log r_n(D_i)+o(L).
$$

Since $\log V(t_i)=(v+o(1))L$, this is

$$
\sum_{i=0}^{N-1}\lambda_V(t_i)
\le((2+\varepsilon)v+o(1))L. \tag{17}
$$

Fix epsilon=1/2 and any $0<\eta<s$.
A position with a square of a prime greater than $F^\eta$ uses
at least $\eta L$ of this total loss; thus for each fixed N
eventually at most $3v/\eta+1$ positions per full block can be
such exceptions. As in J8.20, partition into full blocks,
take n to infinity first, then N to infinity.
The density of these exceptions is zero. Equation (4) handles
primes up to $F^\eta$, giving gap rough-squarefreeness at density
one. Together with J8.20 this proves the simultaneous assertion.

For an arbitrary point of (13) with gamma<1 choose
$A=c-r_m,\ B=\delta-\gamma-r_D$, so
$s=r_m+r_D-(1-\gamma)\ge0$. If s>0 the density result realizes
both capacities $u=r_m,v=r_D$. If s=0 use the saturation proof
of J8.17 (ordinary abc alone). The sole gamma=1 point is already
realized by J8.4 with both radical exponents zero. This completes
the joint spectrum under the explicit stronger hypothesis.

For the all-index constrained minima, fix any
$1-1/k<\delta\le1$, put $h=Q=C=1,Y=F$ and
$t_0=\lfloor F^{1/k}\rfloor$; take the class $t\equiv1\bmod R$
in the two intervals in (1) with $M=R$ and
$W=\lfloor F^{\delta-(1-1/k)}/(nR)\rfloor$.
There are exactly W candidates per sign; $W$ grows at a fixed
positive factorial exponent and $MW\le y/n$.
Every t and original D are n-rough and gcd(F,t)=1.
All hypotheses of the block and sieve proofs remain valid
(in particular $Y=F$ has the required valuation-one prime),
with $u=1/k,v=\delta,s=\delta-(1-1/k)$.
No p-adic local-root condition is needed in this special family.
Thus there are fully squarefree bases and gaps on both sides
for all sufficiently large n at every such delta. The ordinary
abc lower bound J8.2 and delta decreasing to $1-1/k$ prove
the asserted minimum exponent. This stronger hypothesis is
recorded explicitly and is not inserted into Brocard.AbcBound.

### J8.26 Exact finite norm and sieve comparisons

Plain statement: two finite enumeration algorithms agree for
every $1\le Y\le1200$, $1\le|a|\le80$ in the near-root norm
problem of J8.22: 192000 coefficient-target cells,
15121 nonempty cells and 17217 total positive solution pairs.
All bounds of J8.22 pass (the largest observed count/tau(Y)
ratio is 1, not a claimed optimal constant).

A second experiment covers 607 nonempty near-root progression
intervals and 14229 candidate positions from n=4..13,
Y=F/h^2 with h among 1, the square root of the maximal
2-power square divisor, and the maximal square-divisor root.
Steps 1,2,6,12,30, residues 0,1 mod step,floor(step/2),step-1,
both signs and at most 64 consecutive near-root terms are used
(after omitting steps not n-smooth). Q=gcd(r,M),
C=gcd(M,r^2-Y). This wider finite setting is exactly within
J8.23, but need not have the full exact smooth identities
of the asymptotic CRT construction. The prime cutoff is
max(n,floor(V_max^(1/3))).
Trial factoring agrees with modular base/root sieving and
complementary cofactor reconstruction on EVERY (t,prime) hit.
The latter tests 34222 cofactor cells, with 717 reconstructed
large-square norm solutions (including composite square roots);
135 large-prime-square hits occur in 92 nonempty large tails.
There are 377 small-gap prime-square hits, 262 base prime hits,
and 502 distinct gap-repeat positions counted with interval
multiplicity. The finite inequalities (8) and the separate
base and large-tail bounds all pass.

Proof idea: in the first experiment enumerate Y,a,t and use an
exact integer square root of (t^2-Y)/a; independently enumerate
a,t,z with exact bounds, derive Y, and test the near-root range.
Check divisor counts by a divisor sieve and divisor pairing.
In the progression experiment compare factor stripping with
linear congruences in the progression index, simple-root
Hensel lifts for small gap squares, and cofactor enumeration
plus integer-root reconstruction for large gap squares.
The prime sieve covers every possible repeated prime because
all normalized values are at most 2*13!, and the largest
possible repeated prime is at most the square root of that.
No floating-point acceptance condition is used.

Reproduction:
    python3 scripts/generalized/gcd_gap_rough.py
Requires Python >=3.12; run without -O. Executed locally with
Python 3.13.5, repeated after type annotations and formatting.
The final uploaded script and JSON output were matched by
Git blob SHA against the local files.
Data: docs/computations/gcd-gap-rough/summary.json.
Canonical norm stream SHA-256:
aacae0224d8950f1c142c0f166323da61295890c3bd8d16d2e608b161372d25e
Canonical progression stream SHA-256:
a1e5abdd80e6e3f09da72b51c0d4eb9ee39a0b71cff2e8208f9eec42729af197
Streams are compact JSON arrays, one per line in the script's
documented iteration/sort order. This finite experiment does
not verify abc, (12), density assertions or asymptotic exponents.

## Referee checklist, branch separation and blockers

Self-review only; no independent hostile-referee result is claimed.
Checks made in the written argument:
- s>0 is essential to all proportion statements; s=0 uses J8.17
  only at logarithmic scale. gamma=1 is a separate endpoint.
- At delta=1 the factors n and the primorial in the scale maintain
  strict relative proximity; no assumption that D/F tends to
  a nonzero constant.
- Fixed N is chosen before n tends to infinity, then N tends
  to infinity. No uniformity of Granville constants in N is used.
- J8.21's dichotomy is a density-one claim within the prescribed
  shells, not a universal per-base classification.
- In J8.22 positive square coefficients, imaginary fields,
  nonfundamental square factors and norm-one unit ratios are
  separately covered. No uniform class number or regulator bound
  is used. Counting ideals of prescribed norm is independent
  of the discriminant.
- For (7), Q,C and the step are n-smooth; all primes above n
  see invertible step and simple roots. Large-square cofactor
  enumeration may count a position several times, which is safe
  for an upper bound.
- The degree of the field in J8.25 is k, not merely <=k in
  the discriminant/height/norm normalization. The reduction
  of Y to its kth-power-free part is needed for (14).
  The large-prime ideal residue degree is one in (15) because
  the power basis index is prime to p', not because every prime
  splits completely. The height bound (16) uses the reciprocal
  height, not a lower bound from just the real embedding.
- Fixed-polynomial squarefree theorems cannot be invoked for
  changing $T^k-Y$ with constants depending on Y. Similarly
  abc over a single fixed number field cannot justify (12)
  with a uniform constant over the changing pure fields.
  No claim is made that ordinary abc implies (12) in degree k>1.
- The ordinary-abc question left open is whether the isolated
  critical prime-square tail of J8.21 has density zero for all
  positive-width parameters; J8.23 proves it in the strict
  quadratic subregion. The stronger conjecture settles it
  via fixed rational targets. Improving the unconditional
  quadratic exponent using a short-interval square/determinant
  sieve adapted to both signs and the prescribed progression
  is a concrete next problem.
- The nearby A9 branch at 2d0521c8cf0d9be5bc971baa5471a851281d6f58
  concerns square cofactors, Pell indices, local squareclasses
  and class numbers; N4 at 0df932a887f7086ceffc7287f8fdd9976833f9cb
  concerns square shifts and divisor/dyadic distributions.
  E6 concerns elliptic denominators; C5 concerns factorial
  polynomial equations and Brown-index counts in intervals.
  This continuation treats generic signed gaps with rough
  squarefreeness and variable smooth masses, not those equations.
  Uncommitted work elsewhere is not visible.
- Direct git host access is unavailable in this execution
  environment, as are Lean/Lake and subagent execution.
  Repository reads/writes use the authorized GitHub connection.
  Workspace AGENTS.md/mathematics.md parent files are unavailable;
  repository AGENTS.md and documented claim status requirements
  are followed. No full local clone, pinned project build,
  full checker, lint/typecheck or independent review is claimed.
  The standalone scalar Lean draft is deliberately not imported.
  Previously verified Lean files remain unchanged.
- None of the results gives an effective ordinary-abc cutoff for
  Brown pairs, a new Brown pair, or an unrestricted solution
  of the Brocard–Ramanujan conjecture.
