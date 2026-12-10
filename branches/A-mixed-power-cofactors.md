# A9 continuation: mixed-power cofactors and the maximal order

Continuation of research/A9-square-cofactor-packing from 3b489e25bd5d518ea6c6e3fa10db59e44122d8af, 2026-12-09. Ordinary integer abc is the standing hypothesis, in the precise sense of Brocard.AbcBound. All new asymptotic claims below are heuristic under the repository evidence convention: complete written proofs and self-checks, but no independent hostile-referee review or end-to-end Lean build. No novelty or optimality claim. The finite enumeration has two exact implementations.

### A9.20 Uniform mixed-exponent restriction under ordinary abc

Plain statement: Assuming Brocard.AbcBound, there exists N such that for every n >= N and all integers a >= 1, b >= 2 and q,k >= 2 satisfying

    n! = a^q (b^k - 1),

(q,k) belongs to {(2,2),(3,2),(4,2),(5,2),(6,2),(2,3),(2,4),(3,4)}. This is a necessary restriction, not an existence assertion or a proof of finiteness for the remaining pairs. Both exponents may vary with n. No numerical N is asserted.

Proof idea: Bound the trace height by abc, force the valuation remainder of n! into the residual, and then bound the radical by small cyclotomic factors using prime residue classes. The q=7 and k=6 borderline cases require separate radical savings.

**Notation and fixed-band lower bounds.** Set F=n!, R=rad(F), T=b^k-1, e_p=v_p(F), and C_q=product_{p<=n} p^(e_p mod q). Since a^q divides F, T=C_q h^q for some positive integer h. In particular C_q divides T. For a set I of primes let C_q(I) retain just those factors of C_q in I. Let theta_I(t)=sum_{p<=t,p in I} log p. Logs are natural.

For fixed J, n>(J+1)^2, and 1<=j<=J, the primes in (n/(j+1), n/j] have e_p=j. If I is a union of reduced classes modulo a fixed modulus with density delta among primes (finite exceptional primes may be removed), the fixed-modulus prime number theorem gives theta_I(t)~delta*t, and hence

    log C_q(I) >= (delta*S_q(J)+o(1))*n,
    S_q(J)=sum_{j=1}^J (j mod q)/(j*(j+1)).

This is uniform over a finite set of q. For q>J the weights are simply j, independent of q. For fixed q the omitted primes have weight at most (q-1)*theta(n/(J+1)); taking n to infinity at fixed J and then J to infinity proves log C_q/n -> log q, as in E1.8. Indeed with H_m the harmonic sum, summation by parts gives S_q(J)=H_J-H_floor(J/q)-(J mod q)/(J+1). The analogous radical limit is log rad(C_q)/n -> s_q=sum_{j>=1,q not dividing j}1/(j(j+1)), since each weight is either zero or one.

**1. Uniform height.** Fix eps=1/1000 throughout and one positive abc constant K=max(1,K_eps). Apply abc to (1,b^k-1,b^k), a positive pairwise coprime triple. As rad(b^k-1) divides R and rad(b)<=b, we have

    (k-1-eps)*log b < log K + (1+eps)*log R.
    log T < [k/(k-1-eps)]*[log K+(1+eps)*log R].

The coefficients decrease as k increases, so all k>=2 satisfy limsup log T/n <= 2*(1+eps)/(1-eps), uniformly, using log R~n. This does not assume that b is n-smooth.

**2. Exclude q>=8 uniformly.** For q>=11 the first ten bands give S_q(10)=H_11-1=55991/27720 > 2*(1+eps)/(1-eps). For q=8,9,10, S_q(64) exceeds the same upper coefficient. Therefore C_q|T contradicts the height bound at all sufficiently large n uniformly in q,k. For q=7 and k>=3, S_7(64)>3*(1+eps)/(2-eps), excluding those cases as well. All strict rational comparisons are checked by the evidence script.

**3. Exclude the remaining q=7, k=2 using the radical of the residual itself.** For b even, the pairwise coprime triple (b-1,2,b+1) has radical at most 2*rad(T); for b odd use ((b-1)/2,1,(b+1)/2), with radical at most rad(T). Thus b+1 < 2*K*(2*rad(T))^(1+eps). Put lambda=1/(2*(1+eps)). Since T<(b+1)^2, there is a constant K' independent of n,a,b with T^lambda < K'*rad(T). But rad(T)<=rad(C_7)*h and T=C_7*h^7. Because lambda>1/7 and h>=1, cancellation gives C_7^lambda < K'*rad(C_7). E1.8 therefore requires lambda*log 7<=s_7 along any unbounded sequence of solutions. This fails strictly. In fact

    log 7 > 389/200 = 1.945,
    s_7 <= 1 - sum_{j=1}^{16} 1/(7j*(7j+1)) < 971/1000,
    389/200 - (1001/500)*(971/1000) = 529/500000 > 0.

The logarithm lower bound is certified by the first sixteen terms of the positive series 2*atanh(3/4). Thus q<=6 eventually. Using rad(T)<=R alone would miss this q=7 exclusion.

**4. Exclude every prime divisor ell>=5 of k uniformly.** If ell|k is prime, set u=b^(k/ell), so F=a^q(u^ell-1). Every p in (n/2,n] has factorial valuation one, hence divides u^ell-1 because q>=2. If p!=ell and p not congruent to 1 mod ell, the order of u mod p divides gcd(ell,p-1)=1; consequently p|u-1. The logarithm of u-1 is at least the sum of log p for these primes. Meanwhile step 1 gives

    log u <= [log K+(1+eps)*theta(n)]/(ell-1-eps).

For the four fixed primes ell=5,7,11,13 the lower limit of the forced log mass divided by n is (ell-2)/(2*(ell-1)), strictly greater than (1+eps)/(ell-1-eps). For 17<=ell<=sqrt(n), Brun--Titchmarsh gives pi(n;ell,1)<=2n/((ell-1)*log(n/ell)), hence theta(n;ell,1)<=4n/(ell-1)<=n/4. Removing this mass and at most log n for the exceptional prime ell leaves (1/4+o(1))*n forced into u-1. For ell>sqrt(n), the trivial count of integers congruent to one mod ell is at most n/ell+1, so their log mass is O(sqrt(n)*log n)=o(n), including when ell>n. In both moving ranges the uniform upper coefficient (1+eps)/(16-eps) is below 1/4. Thus no prime ell>=5 can divide k at large n. No uniform PNT for moving moduli is invoked.

**5. A cyclotomic radical-saving inequality.** Suppose r|k and d|r, d<r, and set u=b^(k/r), L=log u. Let I be the primes p not dividing r for which gcd(p-1,r)|d. Such primes have fixed density delta = number of reduced classes c modulo r with gcd(c-1,r)|d, divided by phi(r). For p in I dividing u^r-1, the order of u divides d; moreover the quotient (u^r-1)/(u^d-1) is congruent to r/d modulo p, nonzero. Thus the FULL p-adic exponent of T belongs to u^d-1. In particular C_q(I)|u^d-1, so

    d*L > log C_q(I) >= (delta*S_q(64)+o(1))*n.

In addition rad(T)<= (u^d-1)*product_{p<=n,p outside I} p. This is a stronger upper bound than R in the forced classes. Apply abc to (1,u^r-1,u^r), using rad(u)<=u and theta_complement(n)=(1-delta+o(1))*n. We get

    [r-(d+1)*(1+eps)]*L < log K+(1+eps)*theta_complement(n).

When the bracket is positive, the upper coefficient of L/n is (1+eps)*(1-delta)/(r-(d+1)*(1+eps)). Compare with the lower coefficient delta*S_q(64)/d. All entries below have positive margins for the entire listed finite range of q; floors of one million times the minimum margins are recorded.

| r | d | delta | q range | margin times 10^6, rounded down |
|---:|---:|---:|---|---:|
| 3 | 1 | 1/2 | 3..6 | 40070 |
| 6 | 2 | 1/2 | 2..6 | 4348 |
| 8 | 4 | 3/4 | 2..6 | 44955 |
| 9 | 3 | 5/6 | 2..6 | 156994 |

For r=6, for example, primes p≡5 mod 6 are forced into u^2-1, not the other cyclotomic factors. The limiting lower bound for q=2 is log 2/4, while the radical-saving upper bound tends to 1/6 as eps tends to zero. A simple global height bound does not give this contradiction. The displayed fixed-eps margins use just 64 bands, so no limit in the number of bands is needed.

Thus 6,8,9 cannot divide k, and 3 cannot divide k for q>=3. Together with step 4, k has only the prime factors 2,3, and the exclusions force k in {2,3,4}. For k=4 and q=4,5,6 the first 64 bands give S_q(64)>4*(1+eps)/(3-eps), contradicting step 1. The claimed eight pairs remain. All exceptional sets are covered by finitely many fixed estimates and the two uniform large-parameter arguments in steps 2 and 4. One fixed K is used throughout, so taking a common sufficiently large N is legitimate.

### A9.21 Cube square-cofactors cannot have doubled Pell index eventually

Plain statement: Assuming Brocard.AbcBound, for all sufficiently large n, every representation n!=s^2(x^2-1), s>=1,x>=2, in which s is a perfect cube has integer-coordinate norm-one Pell index one. A perfect-power cofactor of exponent at least four is impossible at sufficiently large n, uniformly in that exponent. If s is a square or a cube, the trace x cannot be a perfect power of exponent >=2. If s is arbitrary, x cannot be a perfect power of exponent >=3. These are necessary conditions, not existence statements.

Proof idea: A9.20 applies to s=t^h by taking q=2h,k=2, and to x=w^j by taking k=2j. This excludes h>=4, j>=3, and simultaneously h>=2,j>=2. A9.16 already excludes Pell indices >=3 eventually. To exclude index 2 when s=t^3, write x=2u^2-1, where u is the fundamental Pell trace. The exact identity is

    n! = 4*t^6*u^2*(u^2-1).

Every odd prime with odd factorial valuation e_p is coprime to u and has valuation in u^2-1 congruent to e_p modulo 6. (If it divided u, its factorial exponent would be even.) For n>144, primes in the six odd bands j=1,3,5,7,9,11 above n/(j+1) are odd, exceed sqrt(n), and have e_p=j. Their forced logarithmic mass yields

    log(u^2-1)/n >= sum_{j=1,3,...,11} (j mod 6)/(j*(j+1)) + o(1)
                  = 9293/9240 + o(1).

On the other hand x is odd, and abc on ((x-1)/2,1,(x+1)/2) gives u^2=(x+1)/2 < K*R^(1+eps). Its upper coefficient is 1+eps=1001/1000. The rational margin is 547/115500>0. This excludes the doubled case for cube cofactors uniformly. The s=1 case is included; it is already eventually absent under abc.

### A9.22 A maximal-order obstruction for all square-cofactor representations

Plain statement: Under ordinary abc, for sufficiently large n, if n!=s^2(x^2-1) has a positive representation and D_n≡5 mod 8, then the maximal real quadratic order has no norm-one unit with both half-integral coordinates odd in the numerator. Equivalently D_n must be an Eisenstein discriminant in the terminology of Breuer--Punch, i.e. a squarefree d≡5 mod8 for which A^2-d B^2=4 has no solution in odd integers A,B.

Proof idea: Let eta>1 be the positive norm-one generator in O_K of K=Q(sqrt D_n). If any norm-one unit lies outside Z[sqrt D_n], eta lies outside (otherwise all its positive and negative powers are in the suborder). For D≡5 mod8, 2 is inert: O_K/2 O_K is F_4 since omega=(1+sqrt D)/2 has irreducible minimal polynomial modulo 2, omega^2-omega+(1-D)/4. Integer-coordinate units reduce to 1, because the image of Z[sqrt D] is F_2, and a unit cannot reduce to zero. Conversely a unit with reduction 1 is in the suborder, since the coefficient of omega is then even. A half-integral eta reduces to an element of order 3 in F_4^*. Thus every positive integer-coordinate norm-one unit is eta^j with 3|j, j>=3.

Write eta=(A+B sqrt D)/2 with A,B positive integers (positivity follows from eta>1 and eta'=eta^-1), and B>=1. Then eta>B sqrt D>=sqrt D. Any admissible integer-coordinate trace satisfies x=(eta^j+eta^-j)/2>D^(3/2)/2. The abc bound of A9.16, x+1<2K_eps R^(1+eps), contradicts this whenever D^(3/2)>=4 K_eps R^(1+eps). For fixed eps=1/100 the condition eventually holds by the sixteen-band margin of A9.16. No information about how often D_n is Eisenstein is assumed. For D not congruent to 5 mod8, a norm-one half-integral unit cannot exist (reduce A^2-D B^2=4 modulo8, or use the integral basis when D not ≡1 mod4). The equivalence to the Eisenstein terminology is Breuer--Punch, Quadratic Units and Cubic Fields (2026), Lemma 1.1, statement read: https://doi.org/10.1080/10586458.2026.2633713. The cyclic positive norm-one unit group and reduction argument give the proof directly. Do not use the conjectured density of Eisenstein discriminants as a theorem about factorial kernels.

Small examples: n=6 has D=5, eta=(3+sqrt5)/2, eta^3=9+4sqrt5; n=11 has D=77, eta=(9+sqrt77)/2, eta^3=351+40sqrt77. These explain the half-integral-unit origins of the two cofactor solutions from A9.18 with D≡5 mod8. They do not contradict the eventual assertion.

### A9.23 Scalar margin for the degree-six radical saving

Plain statement: For positive rational n and rational L, the inequalities L >= 17*n/100 and (2997/1000)*L <= 101*n/200 cannot both hold.

Proof idea: The first gives (2997/1000)*L >= 50949*n/100000, strictly larger than 101*n/200. These relaxed hypotheses hold eventually in step 5 for r=6: the fixed-band lower coefficient exceeds 17/100 and the limiting upper right-hand coefficient is 1001/2000 < 101/200. The analytic hypotheses are not proved by this scalar lemma.

Lean: Brocard.Packing.mixed_degree_six_margin in Brocard/Arithmetic/MixedDegreeSixMargin.lean. The scalar declaration passed the pinned project build and axiom audit. The abc argument is separate. The scalar Python evidence checks the underlying fixed-band margins exactly.

### A9.24 Dual exact mixed-power enumeration through 30

Plain statement: For 4<=n<=30 and a,b,q,k>=2 there are exactly 23 tuples (n,a,q,b,k) with n!=a^q(b^k-1); the last index is 27. For a=1 the separate pure-power list (n,b,k) is (4,5,2),(5,11,2),(7,71,2); q is arbitrary in that case and is not counted as a finite tuple list.

Proof idea: Since a>=2, a prime dividing a gives q<=max_p v_p(n!). At each q method A factors the exact integer n! by trial division and enumerates possible cofactors a via e_p(a)<=floor(e_p(n!)/q). It tests all k<=floor(log_2(T+1)) by exact binary integer roots. Method B builds the factorial via Legendre valuations, enumerates residual divisors T by exponent progressions e_p(T)≡e_p(F) mod q, and recovers a by Newton integer roots. It enumerates all powers of T+1 by recursive extraction of exact prime roots; every exponent>=2 has a prime divisor. Both root routines start from a strict integer upper bound on the root. Newton iterates decrease while above the floor root and cannot undershoot it: the real weighted AM-GM inequality for ((k-1)b+x/b^(k-1))/k bounds it below by x^(1/k); flooring preserves the integer floor bound. An iterate at the floor root has next iterate at least as large. No floating-point decisions. The methods compare complete tuple sets at each index; every returned tuple is checked by multiplication. The same two power methods compare the pure powers separately.

The two completed runs (Python 3.13.5, standard library) produced identical full-range tuple hash 72329e539f01bcdfbc76dac5c791934e2d3e15fc6c00efa7d23324359fb0fb7d; full data and tested source are in docs/evidence/A9-mixed-powers/. These are computed finite results, not proof of any asymptotic assertion. In particular 10! = 240^2*(2^6-1) is an explicit finite exception to the eventual degree-six exclusion. For n=8,9 the odd cofactor exponent q=3 also supplies examples absent from the square-only A9.18 table.

## Source and verification scope

- Fixed-modulus prime number theorem: Kedlaya, Notes on analytic number theory, section 5.4, Theorem 5.10 (https://kskedlaya.org/ant/chapter-5.html), read theorem statement; partial summation gives theta in a fixed reduced class asymptotic to x/phi(r). E1.8 supplies the unweighted valuation-remainder argument. No GRH.
- Montgomery--Vaughan Brun--Titchmarsh as stated in Maynard, arXiv:1201.1777v2, p.2, unnumbered Proposition; theorem and rendered page inspected: https://arxiv.org/pdf/1201.1777. Only this classical inequality is used, not Maynard's stronger large-modulus results.
- Breuer and Punch, Quadratic Units and Cubic Fields (2026), Lemma 1.1, article HTML statement read; DOI above. No claimed density theorem is imported.
- The self-review checked positivity of all denominators, the a=1 degeneracy, the q=7 radical cancellation, both parity triples, the exact valuation transfer (the quotient is a p-unit), the exceptional primes p|r, moving ell, and the distinction between a Pell index and the power exponent k. The finite counterexample at degree six confirms that the large-n qualifier is needed.
- No independent subagent/referee tool, local Git checkout, workspace parent rules, pinned Lean, or full project check was available in this continuation. The written arguments remain heuristic. The later project build and audit verified the scalar Lean declaration. The connector publishes directly to the existing research branch with an expected-head lease; no merge or main change. The previous verification statuses are untouched. Exact arithmetic scripts were executed in the current container; their Git blob hashes match the tested source. The original continuation did not run the full project checks.

Next: among the eight exponent pairs, (2,2) contains the unresolved fundamental Pell case. A9.22 identifies a genuinely different obstruction: factorial kernels congruent to 5 modulo 8 must satisfy a restrictive maximal-order unit condition, not merely a local congruence. Determining its frequency on the factorial-kernel sequence, or proving a sufficiently strong denominator nondivisibility theorem, remains open. Neither the finite scan nor the exponent classification proves the Brocard conjecture.
