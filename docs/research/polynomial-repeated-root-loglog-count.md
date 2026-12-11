# Repeated-root valuation deficit on stable factorial bands

Continuation of 032e399e208e48affb2fa2dcf7a24856374ce21d, on the verified
research/chatgpt-brown-packing-20261210-r4 branch. Date 2026-12-11.
Written proof candidate, author-checked, independent review pending.
No abc, GRH, conjectural announcement, or uniform distribution
conjecture for factorial prime exponents is used.

The adjacent r3 branch at 4e4b8d920ebc69671c33008bf418aad49f874723
already develops a gap-weighted leading-constant improvement for Brown
and nonsplit polynomials. Here we use a distinct source of surplus:
exponent divisibility at primes stable throughout a growing window.
It applies even to completely split polynomials with repeated roots.
The previously proved O(log X) bound for nonsplit polynomials is
stronger on their overlap.

## Theorem

Fix P in Z[X] of degree d>=2, fixed nonzero integer s, and suppose P
has a repeated root. Count distinct positive indices n<=X admitting
an integer witness to P(x)=s n!.

If P has no simple root, only finitely many indices occur. Otherwise
write its complex-root multiplicities, with one entry per distinct
root, as m_1,...,m_r. Put

    L=lcm(m_1,...,m_r),
    d_j=sum_{i: m_i divides j} m_i,
    A=(1/L) sum_{j=1}^L (1/d_j-1/d).

The simple-root hypothesis ensures d_j>=1; d_j<=d. A>0 since
some m_i>1 and that root is omitted for j=1. Then

    limsup_{X->infty} B_{P,s}(X) (log log X)^2 / (log X)^3
       <= 4(d-1)/(3 d^2 A^2).

All limits are with the equation fixed. In particular the count is
O_{P,s}((log X)^3/(log log X)^2).

### 1. Stable prime bands and a weighted harmonic gain

Fix any c>0. For sufficiently large integer N choose

    H=floor(c N log log N / log N), J=floor(N/(2H)).

Here H>=1 and H=o(N), J tends to infinity, J=O(log N), and
log J=(1+o(1))log log N. For every integer 1<=j<=J define

    I_j=((N+H)/(j+1), N/j].

Its real length is (N-jH)/(j(j+1))>=N/(2j(j+1)).
The intervals are pairwise disjoint, since the right endpoint of
I_{j+1} is N/(j+1)<=the left endpoint of I_j.
For p in I_j, p^2>N+H for all sufficiently large N uniformly in j,
because p>(N+H)/(J+1) is of order at least N/log N.
For every integer n in [N,N+H],

    jp<=N<=n<=N+H<(j+1)p, so v_p(n!)=floor(n/p)=j.

The open left endpoint and closed right endpoint matter.
This uses Legendre's formula with no contribution from p^2.
In particular p<=N and p is outside any fixed finite bad-prime set
when N is sufficiently large.

Let eta_j=1/d_j-1/d. This sequence is nonnegative, bounded, and periodic
of period L and mean A. Define

    S(N)=sum_{1<=j<=J} eta_j j sum_{p in I_j} log p.

The classical unconditional PNT error
theta(y)=y+O(y exp(-a sqrt(log y))) for some absolute a>0
gives, uniformly for these bands,

    sum_{p in I_j} log p
      = N/(j(j+1))-H/(j+1)
        +O((N/j) exp(-a' sqrt(log N))).

Both arguments of theta are at least of order N/log N; a'>0 is fixed.
After multiplying by eta_j j and summing, the total error is
O(J N exp(-a' sqrt(log N)))=o(N). The H term is O(HJ)=O(N).
For a bounded periodic sequence of mean A, partial summation using
bounded partial sums of eta_j-A yields
sum_{j<=J} eta_j/(j+1)=A log J+O_P(1). Consequently

    S(N)=A N log J+O_P(N)+o(N)
        =(A+o(1)) N log log N.                    (1)

No uniform equidistribution of parity at small primes is assumed.
The bands contain only large primes where the valuation is constant
at every index of this entire window. The standard PNT error is
more than enough even at the smallest band length of order
N/(log N)^2.

### 2. A local degree deficit

Exclude the finitely many primes dividing the leading coefficient,
the multiplier s, and the discriminant of the primitive squarefree
part of P. At a remaining prime, roots of the squarefree part are
separated modulo p; all algebraic roots are integral in the splitting
field over Q_p. If an integer x satisfies p|P(x), exactly one root
has positive valuation of x-alpha. It reduces to a simple root of
the squarefree part over F_p, so Hensel lifting gives alpha in Z_p.
Thus v_p(x-alpha) is an integer and

    v_p(P(x))=m_i v_p(x-alpha).

For every p in I_j the exact valuation of P(x)=s n! is j.
Only roots whose multiplicity divides j are available to integer
witnesses. Their total multiplicity is at most d_j (some of those
roots might not reduce to F_p roots, which can only help). If the
available set is empty, the window has no witnesses. When no simple
root exists, choose a large terminal prime in (n/2,n] by Bertrand;
j=1 there, and no solution can exist for all sufficiently large n.

For a nonempty window of K distinct solution indices, choose one
witness x_i per index. For N>=2 the witnesses are distinct by strict
factorial growth and s!=0. At any p in I_j let k_alpha be the number
assigned to an available root of multiplicity m_alpha. Differences
within one such class have valuation at least j/m_alpha.
For V=product_{i<l}(x_i-x_l) the resulting collision bound is

    v_p(V)>= j sum_alpha binom(k_alpha,2)/m_alpha
           >= (j/2)(K^2/d_j-K).

The second inequality is weighted Cauchy--Schwarz, since
sum k_alpha=K, sum m_alpha<=d_j, and sum k_alpha/m_alpha<=K.
It supplies a gain of at least (j/2)K^2 eta_j over the ordinary
degree-d collision lower bound.

### 3. Retain all other prime mass and compare heights

Use the all-prime local lemma of C9.4-C9.5 (proof in
branches/C-polynomial-factorial-count-r4.md). Its fixed correction
constants C_p are nonnegative, zero outside a fixed finite set,
and C_*=sum_p C_p log p is finite. At every p<=N the usual bound is

    2 v_p(V) >= v_p(N!)(K^2/d-K)-C_p K(K-1).

The nonnegative factorial term is separated from the bounded error;
one must not multiply a Cauchy--Schwarz bound by a negative threshold.
At stable primes p in I_j, C_p=0 and the improved local bound is
valid. Put M=log(N!), D_H=H log(2N). Summing prime valuations gives

    2 log|V| >= (K^2/d-K) M + K^2 S(N)- C_* K(K-1).

The fixed-polynomial height bound |x_i|<=C_{P,s}(n_i!)^(1/d)
holds for both signs of x_i. Since H<=N eventually, this implies

    2 log|V| <= K(K-1)((M+D_H)/d+A_0)

with fixed A_0>=0. For K>=2, subtract and divide by K to get
K S(N)-(K-1)(D_H/d+C_*+A_0)<=(1-1/d)M.
Weakening K S(N) to (K-1)S(N) yields

    (K-1)(S(N)-D_H/d-C_*-A_0) <= (1-1/d)M.        (2)

Empty and singleton windows are trivial. If 0<c<d A, (1) and
D_H=(c+o(1))N log log N give a positive denominator in (2).
Since M<=N log N, we conclude, uniformly at sufficiently large N,

    K <= ((1-1/d)/(A-c/d)+o(1)) log N/log log N.  (3)

### 4. Integer covering and optimization

Start at a sufficiently large integer N_0, and cover consecutively
by the actual closed integer blocks [N,N+H(N)], replacing N by
N'=N+H(N)+1 at every step. Truncate the last block at floor X.
Write t=log N, and let G(t)=t^3/(log t)^2. Then

    log N'-log N=(c+o(1))log t/t,
    G'(t)=(3+o(1)) t^2/(log t)^2,
    G(log N')-G(log N)=(3c+o(1)) t/log t.

Dividing (3) by this positive potential increment gives an eventual
uniform upper ratio (1-1/d)/(3c(A-c/d))+o(1). For any epsilon>0,
fix the starting threshold so all later ratios are at most that
constant plus epsilon. Telescoping and absorbing the finitely many
earlier indices prove the limsup inequality with that constant.
Charging even the entire last block costs no asymptotic factor:
the next anchor is at most X+o(X) since H(N)=o(N).
Optimize at c=dA/2, which maximizes c(A-c/d) at d A^2/4.
This gives the displayed coefficient. No rounding or partial-block
assumption is needed.

### 5. Application to the square-upper-neighbor Brown subclass

If n!+1=m^2, m>0 and (m+1)/2=t^2, then n!=4t^2(t-1)(t+1).
Conversely t>=2 solving this equation gives m=2t^2-1.
This polynomial is completely split, d=4, multiplicities (2,1,1).
Here d_j=2 for odd j, 4 for even j, and A=1/8.
Therefore

    B_upper-square(X) <= (16+o(1)) (log X)^3/(log log X)^2.

This is a saving of a factor (log log X)^2 relative to C9.3/C9.5
in order of growth, not necessarily a better numerical bound at
practical X. The unrestricted Brown polynomial x^2-1 has no
repeated root, so A=0 and the argument genuinely supplies no gain.
The combined internal-external character manuscript explains why
this upper-square subclass matters when the internal kernel vanishes,
but the eventual rank assertion has not been proved.

## Scope, checks and literature

The established primary PNT input is the classical de la Vallee Poussin
theta error; a modern reference giving even explicit variants is
Matt Visser, Effective de la Vallee Poussin style bounds on the first
Chebyshev function, arXiv:2211.00840, equations (1.1),(1.3),(1.4).
The HTML statement was inspected:
https://arxiv.org/abs/2211.00840
Only the classical big-O estimate is used; no numerical onset extracted.

Berend--Harmse, On polynomial-factorial Diophantine equations,
Trans. AMS 358 (2006), 1741-1779, DOI 10.1090/S0002-9947-05-03780-3,
study factor multiplicity/degree capacity exclusions. The institutional
abstract and repository discussion of their fixed-polynomial results
were inspected. We do not claim priority, reverify their full proof,
or use their finiteness criteria as input here.
https://www.bgu.ac.il/en/researcher/daniel-berend/publications/349157475/
For unrestricted published counting benchmarks see C5.1 and the
previous literature audit. The main new ingredient is the use of
exact valuations stable on an interval in the determinant count.

The decisive checks are the open left band endpoint, the disjointness
of bands, the uniform p^2 cutoff, integral valuation in the Hensel root
class, use of total multiplicity rather than root count, retention of
all prime mass with bounded bad-prime errors, and a positive denominator.
The diagnostic script scripts/analysis/check_continuation.py checks
finite instances of stable-band valuations and collision inequalities,
as well as the separate internal character matrix construction.
It is not a proof of (1) or of the asymptotic count.

This continuation is an unregistered written proof candidate.
No independent referee/subagent tool, authenticated checkout of the
private repository, pinned Lean/Lake environment or full owner
workspace checker is available. The project claims register, indexes,
imports and previous evidence statuses are untouched. No new finite
Brown search range, unconditional finiteness, or priority claim.
