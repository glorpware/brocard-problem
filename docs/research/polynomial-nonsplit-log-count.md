# Logarithmic count for fixed polynomials that do not split over Q

Continuation at 171605174f104ee1765bc6abac8d7850756c720a.
Written proof candidate, author-checked, independent review pending.
No conjectural hypothesis. This strengthens C9.5 for a restricted
polynomial family but does not strengthen the unrestricted Brown count.

## Statement

Let P in Z[X] have degree d>=2, let s be a fixed nonzero integer, and
suppose P has at least one irrational complex root. Then

    #{1<=n<=X : P(x)=s n! for some integer x}
       = O_{P,s}(1+log X).

Repeated roots and nonmonic coefficients are allowed. There exist
fixed c>0,C,N0 depending only on P,s such that every integer window
[N,N+H], N>=N0, 0<=H<=c N, has at most C eligible indices.

## Proof

Write P=c_d product (X-alpha)^{m_alpha}. Use the closest-root bound
of C9.4 in branches/C-polynomial-factorial-count-r4.md, whose constants
C_p vanish away from a fixed finite set. Put C_*=sum C_p log p.
Choose one integer x_i per distinct index i>=N>=2, so the Vandermonde
V=product_{i<j}(x_i-x_j) is nonzero. Put K=#indices, M=log(N!),
D=H log(2N), and assume H<=N. For each prime p the C9.4 argument
gives

    v_p(V) >= v_p(N!) (K^2/d-K)/2 - C_p binom(K,2).

This estimate follows by weighted Cauchy-Schwarz, with each root
color of multiplicity m carrying weight 1/m, as in C9.5.
Keep the bounded corrections even at bad primes.

The splitting field of the squarefree part of P is a nontrivial
finite Galois extension of Q. A nonidentity automorphism moves
at least one root (the action is faithful). Fix its conjugacy
class C. Chebotarev supplies a positive density delta=|C|/|G|
of good primes where the Frobenius has this action, omitting the
finitely many primes dividing s, leading coefficient or discriminant
of the squarefree part. At such a prime, the roots modulo p are
exactly the fixed points of the Frobenius on the distinct roots.
Since at least one root moves, the total multiplicity d_p of
the fixed roots is <=d-1.

At any such good prime p<=N all witnesses satisfy P(x_i)=0 mod p.
If d_p=0 at one such p, no solution index n>=p exists and the
result is immediate. Otherwise each x_i belongs to one fixed-root
color: the simple roots of the squarefree part have unique
Hensel lifts; all other algebraic roots have valuation-zero
distance to x_i. The C9.4 root assignment therefore uses only
the fixed roots. Its weighted collision sum is at least
(K^2/d_p-K)/2 instead of (K^2/d-K)/2. The improvement is at least

    eta K^2/2,       eta=1/(d-1)-1/d>0.

Let S be this positive-density set of good primes and
W(N)=sum_{p in S,p<=N} v_p(N!) log p.
For p<=sqrt(N), v_p(N!)>=N/p-1. The prime number theorem in
Chebotarev form, by partial summation, gives

    sum_{p in S,p<=y} log p/p = (delta+o(1)) log y.

Indeed pi_S(y)~delta Li(y) implies theta_S(y)~delta y, and
sum log p/p = theta_S(y)/y + integral_2^y theta_S(t)/t^2 dt.
The subtracted sum of log p up to sqrt(N) is O(sqrt(N) log N)
by even the trivial bound, so W(N)>=(delta/3)N log N
for all sufficiently large N. Set b=eta delta/3>0.

Summing the collision bounds, with the surplus at S, gives

    log|V| >= (K^2/d-K)M/2 + eta K^2 W(N)/2 - C_* binom(K,2).

For K>=2 weaken K^2/2 to binom(K,2) only in the positive surplus.
The same height estimate as C9.5 gives

    log|V| <= binom(K,2)((M+D)/d+A).

Thus

    (K-1)(eta W(N)-D/d-C_*-A) <= (1-1/d)M.

Choose c<=min(1/2,bd/4). Since log(2N)<=2 log N for N>=2,
H<=cN gives D/d<=b N log N/2. For sufficiently large N also
C_*+A<=b N log N/4. The parenthesis is then at least
b N log N/4. Since M<=N log N, K<=1+4(1-1/d)/b, a fixed
constant. The K=0,1 cases are immediate.

Partition each dyadic shell [A,2A-1] into integer blocks of
floor(cA)+1 integers, clipping the last. Each span <=cA<=cN
at its anchor and there are at most 1+1/c blocks. Each dyadic
shell contains O_{P,s}(1) indices. Summing shells proves
O_{P,s}(1+log X). No uniformity for varying P,s is asserted.

## Isolated-index subclass and Brown application

If some Galois conjugacy class fixes no *simple* root of P,
Chebotarev supplies a good prime p in (n/2,n] of that class for
every sufficiently large n (its positive-density prime asymptotic
gives a positive count in that interval). Its factorial valuation
is exactly one. A witness P(x)=s n! would have to belong to a
simple root modulo p, since its unique factor has valuation
equal to its multiplicity times a positive integer. This is
impossible. In that case the number of eligible indices is finite.
This includes the no-simple-root case in r3 (C5.49) but also
polynomials having simple roots which are all moved by some
Galois element. No assertion that a union of several nonlinear
orbits always admits a simultaneous derangement is made.

For example, the fixed-polynomial theorem applies to Brown roots
m=f(t) whenever f in Z[X] is fixed and f(t)^2-1 does not split
over Q. The unrestricted equation uses P=x^2-1, whose two roots
are rational. It supplies no prime-density surplus of this type,
so its O(log^3 X) bound is unchanged. The result is a separate
restricted counting improvement, not a proof of finiteness for
all split polynomials or for Brocard itself.

## Audit scope

The key check is that only fixed roots occur among local colors
at a good prime p<=N; the repeated-root multiplicities, bounded
bad-prime errors and nonzero Vandermonde from C9.4-C9.5 are
retained. A single fixed good prime would give only order N
surplus, whereas the positive-density prime set supplies order
N log N; this is why the window width changes from N/log N to N.
Chebotarev density theorem: Lenstra, The Chebotarev Density Theorem,
Fact 2.1 and Theorem 3.1, p.3,
https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf.
The prime-number asymptotic for a conjugacy class is the standard
Chebotarev theorem, also stated in Zaman 2017, introduction
https://arxiv.org/pdf/1508.00287. No new literature-priority
claim, formalization, or independent referee pass is asserted.
