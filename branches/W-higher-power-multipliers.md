# Higher-power multiplier stability and exact local prime-root profiles

Date: 2026-12-11. Continuation of research/side-uniform-sparse-support.
Status: unconditional written candidate deductions, author self-audit only; independent hostile review and Lean build unavailable in this continuation. No claim of novelty over the classical equality exclusion. No abc or GRH.

## Scope and literature

Write F=n!, n>=4, a_p=v_p(F), and suppose x>=2, k>=3 are integers with x^k-1=QF, Q a positive integer. The central result is an eventual uniform lower bound on Q, rather than a new solution classification. Erdos and Oblath, "Uber diophantische Gleichungen der Form n!=x^p +/- y^p und n! +/- m!=x^p", Acta Litt. Sci. Szeged 8 (1937), pp.241–255, pp.250–251 (Satz 1, corollary, Satz 2), already treat odd prime degrees and multiples of eight for equality. Original PDF inspected: https://www.renyi.hu/~p_erdos/1937-09.pdf. The quartic equality result is credited to Pollack–Shapiro (1973), DOI https://doi.org/10.1002/cpa.3160260303; bibliographic record only, full proof unavailable. Berend–Harmse, "On polynomial-factorial Diophantine equations", Trans. AMS 358 (2006), 1741–1779, p.1741, explicitly reports the higher-perfect-power exclusion. Therefore the literature already rules out a composite prime-power Brown root, and in general gcd of its positive prime exponents must be one. J5.9 is left unchanged pending inspection of the original quartic proof. Compare J3.9 (old finite quartic mass checks), J5.5, J5.10, G15 and G21; no claim to restore missing earlier data.

The present question is quantitatively stronger: how far from equality must a higher power be, given exact divisibility by F? We also isolate the inability of the signed internal valuation profile, even without any bound on its prime support, to exclude a prime Brown root.

## W4.6 (candidate): forced block inequalities

For an odd prime l|k let y=x^(k/l), T_l=product of p^a_p over primes p<=n with p=1 mod l, and D_l=F/(T_l*l^[l<=n]). Then

    D_l | y-1,    QF > D_l^l.                       (1)

For every p<=n not 1 mod l, p|y^l-1 implies p does not divide y, and ord_p(y) divides gcd(l,p-1)=1, so p|y-1. Odd-degree LTE gives v_p(y^l-1)=v_p(y-1)+[p=l] (also at p=2). Thus every required block of D_l divides y-1. In particular y>=D_l+1, and (D_l+1)^l-1>D_l^l, including D_l=1.

Define T_4=product of p^a_p for p=1 mod4 and D_4=F/(2T_4). For 4|k, y=x^(k/4) is odd. Each odd p=3 mod4 dividing y^4-1 has its whole valuation in y^2-1, since -1 is not a square modulo p. Moreover v_2(y^2+1)=1. Consequently

    D_4 | y^2-1,    QF >= D_4(D_4+2)>D_4^2.         (2)

For 8|k let y=x^(k/8). For odd p=3 mod4, the order of y divides gcd(8,p-1)<=2, and odd-prime LTE gives v_p(y^8-1)=v_p(y^2-1). At 2, LTE gives v_2(y^8-1)=v_2(y^2-1)+2. Hence

    D_4/2 | y^2-1,    QF > (D_4/2)^4.              (3)

Here a_2>=3. The weaker analogue with D_8=F/(2T_8), T_8 supported on primes 1 mod8, gives D_8|y^4-1 and QF>D_8^2: for odd p not 1 mod8 the order divides 4, and v_2(y^4+1)=1. It is included in the finite tests, but (3) is stronger asymptotically.

## W4.7 (candidate): signed factorial mass to second order

All logarithms natural. Let chi_j be the real nonprincipal character modulo j=3 or 4, and S_j(n)=sum_{p<=n} chi_j(p)*a_p*log p. Then

    S_j(n)/n -> sum_p chi_j(p) log p/(p-1)
              = -L'(1,chi_j)/L(1,chi_j)
                -2 sum_{chi_j(p)=-1} log p/(p^2-1).           (4)

Justification of the limit: for Legendre's terms at powers p^h with h>=2, dominated convergence applies to the absolutely summable log(p)/p^h. For h=1, put theta_chi(t)=sum_{p<=t}chi_j(p)log p. Fixed-modulus PNT in progressions gives theta_chi(t)=O(t/log^2 t). The contribution of primes p>Y, for fixed Y>e^2 and n>=Y, to the first-floor sum is sum_{h<=n/Y}(theta_chi(n/h)-theta_chi(Y)). Divide by n: its absolute value is O(sum_{h<=n/Y}1/[h log^2(n/h)]+1/log^2 Y)=O(1/log Y), by the integral comparison for the decreasing integrand on this range. The finitely many p<=Y tend termwise to chi_j(p)log(p)/p. Partial summation proves convergence of that signed prime series, and also the uniform tail convergence for real s>=1 near 1. Thus the Euler-product logarithmic derivative, first at s>1 and then at s=1 by continuity, is sum_p chi_j(p)log(p)/(p-chi_j(p)); higher powers are absolutely convergent. Subtract the difference for chi=-1 to obtain (4).

The fixed-modulus estimate and the uniform Siegel–Walfisz version needed below are classical. A published statement inspected in Ben Green, "Roth's theorem in the primes", Ann. Math. 161 (2005), Proposition 4.2, p.1617: https://annals.math.princeton.edu/wp-content/uploads/annals-v161-n3-p11.pdf. Passing from the weighted von Mangoldt estimate to theta removes O(sqrt(t) log^2 t), which is absorbed by t/log^2 t. No effective numerical Siegel–Walfisz constant is used.

For j=3, log(D_3^2/F)=(a_3-2)log3-S_3(n); for j=4, log(D_4^2/F)=(a_2-2)log2-S_4(n). By Legendre, a_p/n -> 1/(p-1). It follows that

    log(D_j^2/F)=c_j*n+o(n),

where

    c_3 = log(3)/2 + L'(1,chi_3)/L(1,chi_3)
          + 2 sum_{p=2 mod3} log(p)/(p^2-1),
    c_4 = log(2) + L'(1,chi_4)/L(1,chi_4)
          + 2 sum_{p=3 mod4} log(p)/(p^2-1).

The paired series shows L(1,chi_3)>0. Write f(t)=log(t)/t, strictly decreasing for t>=3. Differentiating the Dirichlet series at 1 (Dirichlet test, uniformly for s near 1) gives L'(1,chi_3)=f(2)-sum_{r>=1}(f(3r+1)-f(3r+2)). The sum is strictly less than f(4), by telescoping the decreases including the omitted intervening intervals. Since f(4)=f(2), the derivative is positive. Keeping just the p=2 term proves c_3>log(3)/2+(2/3)log2. In particular (3/2)c_3>log4, since 27>16.

For chi_4, L=Dirichlet beta, beta(1)=pi/4<11/14. Its derivative at 1 is the alternating sum from j=1 of (-1)^(j+1) log(2j+1)/(2j+1); the terms decrease to zero. The first 2000 terms give a positive lower bound. Keeping only primes <=1000 in the positive correction gives a rigorous lower bound for c_4-log4. Two interval constructions at scale 10^15 give respectively

    7530150377757/10^15 and 7530150376940/10^15,

both strictly above 0.0075. The code uses integer division for every directed rounding. To enclose log(x), reduce by a power of 2 to r in [1,2), then use either 16 terms of 2*atanh((r-1)/(r+1)) with argument <=1/3, or 60 terms of -log(1-(1-1/r)) with argument <=1/2. Each tail is strictly below 1 scale unit, and each summand incurs less than 1 scale unit. The upper log bounds are subtracted, lower bounds added; division is rounded in the unfavorable direction. All omitted prime terms are positive. Positivity of the derivative lower bound licenses division by the upper bound 11/14 for beta(1). No floating-point result or truncation without a tail bound enters the certificate.

## W4.8 (candidate): uniform multiplier theorem

There exists an absolute integer N such that for every n>=N and every x>=2, k>=3 with n! | x^k-1, one has

    Q > 4^n.
    If k != 4, Q > 4^n * sqrt(n!).                         (5)

Proof: if k=4, apply (2) and c_4>log4. If 3|k, (1) gives log Q>log(D_3^3/F)=(1/2)log F+(3/2)c_3*n+o(n), proving the stronger bound. If 8|k, (3) gives log Q>log F+2*c_4*n+o(n)-4log2, again stronger.

It remains to handle any odd prime l>=5 dividing k. For 5<=l<=6 log n, set Z=exp(sqrt(log n)). Use a_p<=n/(p-1); the primes <=Z contribute O(log Z) to sum log(p)/(p-1) by Chebyshev and partial summation, and replacing 1/(p-1) with 1/p introduces O(1). For t>=Z, l<=6log n<=(log t)^3 eventually. Uniform Siegel–Walfisz (fixed log-power modulus bound 3, error exponent 2) gives theta(t;l,1)=t/(l-1)+O(t/log^2 t) uniformly. Partial summation on (Z,n] gives the contribution log(n/Z)/(l-1)+O(1/log Z) (endpoint main terms cancel). Therefore

    log T_l <= n*(log n/(l-1)+O(sqrt(log n)))

uniformly for these l. The division by l in D_l loses at most log n. Stirling then gives log(D_l)/log F >= 1-1/(l-1)-O(1/sqrt(log n)) >= 2/3 uniformly eventually. By (1), log Q > (2l/3-1)log F >= (7/3)log F.

For l>6log n the block 2^a_2 divides y-1. Since a_2>=n/2, log Q>l*a_2*log2-log F>2n log n-log F>=log F, using log2>2/3 and log F<=n log n. Both bounds exceed log(4^n sqrt F) eventually. All k>=3 either have an odd prime divisor or are powers of two, in which latter case k=4 or 8|k. The thresholds are independent of k and x. This establishes (5) with no assumption on the prime support or coprimality of Q. No numerical N or optimality of the multiplier scale is asserted. The result is a stability bound, not a proof of the k=2 classification.

For a relaxed Brown equation m^2=QF+1 with m=x^h, h>=2, put k=2h. Eventually Q>4^n, and for h>=3 the stronger bound holds. In the actual Brown equation the non-perfect-power conclusion is already classical. The new contribution is a quantitative obstruction for the relaxed equation.

## W4.9 (candidate): exact internal valuation counts

Fix n>=4, k>=1, a_p=v_p(F) for every p<=n. Count unit residues x mod p^(a_p+1) with v_p(x^k-1)=a_p (equivalently divisibility by p^a_p but not p^(a_p+1)). For a generic positive target a and b=v_p(k), the count is:

* p odd: zero if a<=b; otherwise gcd(k,p-1)*(p-1)*p^b. Indeed when p divides x^k-1, p divides x^(k/p^b)-1; odd-prime LTE adds b. There are gcd(k,p-1) roots mod p, each lifts uniquely for the prime-to-p exponent, then p-1 choices of the digit to make the depth exact and p^b free trailing digits.
* p=2, k odd: one residue, x=1+2^a mod 2^(a+1), by LTE.
* p=2, k even: zero if a<b+2, otherwise 2^(b+1). The formula v_2(x^k-1)=v_2(x^2-1)+b-1 gives minimum b+2, and the two possible high sides x-1 or x+1 have exact depth a-b>=2. Each gives one residue mod 2^(a-b+1), then 2^b free lifts.

CRT combines these conditions independently modulo M=F*rad(F). All allowed residues are units. PNT in fixed arithmetic progressions therefore gives the product of the local counts divided by phi(p^(a_p+1)) as the relative density among primes, positive exactly when every local count is nonzero. These are precisely the prime x with n!|x^k-1 and gcd((x^k-1)/n!,n!)=1. The conclusion fixes n,k before taking the prime-density limit; it does not assert uniformity when n grows, or a prime in a specified height interval.

## W4.11 (candidate): signed prime-root barrier

For k even define m=x^(k/2). At odd p split the count into sign m=+1 or -1 mod p. If a>b, set d0=gcd(k/2,p-1). The plus sign contributes d0*(p-1)*p^b; the minus sign contributes the same iff (p-1)/d0 is even, and zero otherwise. This follows by solving the two equations in the cyclic group of order p-1; lifting preserves the sign. If a<=b both counts vanish. At 2 use the sign of m modulo 4. When a>=b+2, for b=1 each sign contributes half the count; for b>=2 only plus is possible since m is an even power of an odd integer.

Specialize to k=2, n>=4. Every assignment of the independent signs at the primes p<=n is feasible, with relative density 1/p^a_p among prime roots at each specified odd-prime sign and 2/2^a_2 at either specified dyadic sign. Thus the relative prime density for any one sign vector is exactly

    2/F, and the union of all sign vectors has density 2^(pi(n)+1)/F.

For each sign vector there are infinitely many prime roots m of m^2=QF+1 satisfying gcd(Q,F)=1 and precisely the assigned internal valuations. Every allowed CRT residue class also contains infinitely many squarefree integers with any prescribed positive number r of distinct prime factors: fix r-1 distinct primes equal to 1 modulo M, vary the remaining prime in the chosen class, and exclude those fixed primes. Dirichlet's theorem supplies these primes (the r=1 case has no fixed factors). Extra fixed unit congruences of modulus coprime to M can also be imposed by CRT.

This is not a Brown solution construction: Q is unbounded, and there is no control at m=sqrt(F+1). It demonstrates a precise limitation of G21-style exact internal valuation methods: even adding primality, squarefreeness, a fixed support size, or every prescribed allocation of the full factorial blocks cannot in itself contradict the relaxed equations. A global height or multiplier argument is indispensable. The density is not a probability that F+1 is square.

## W4.10 (finite evidence)

Reproduction: python3 scripts/arithmetic/higher_power_multiplier.py > /tmp/higher-power-multiplier.json; compare to docs/data/higher-power-multiplier.json. The two interval certificates were executed, as were the following exact checks:
- 1392 (p,a,k) rows for primes p<=19, 1<=a<=5, p^(a+1)<=40000, 1<=k<=48. Literal unit enumeration and valuation/sign formulas agree on 4,229,856 unit probes; 1274 nonempty cases. Ordered count checksum mod 2^61-1 is 2007727019472004224.
- For every 4<=n<=2000, two constructions (incremental prime factorization and Legendre) agree on D3,D4,D8, and each squared block exceeds F. The minimum D4^2/F is 6/5 at n=5. The first n with D4^2/F>4^n is 1008, but n=2000 still fails that block inequality. Thus the finite mass check gives no eventual threshold for (5).
- CRT gives the least base for 207 cases 4<=n<=12, 2<=k<=24, with independent global brute-force comparison on 92 cases n<=7. All higher-power multipliers exceed one in these finite cases. All forced-block inequalities tested there pass. The smallest-base test includes n=5,k=4,x=7,Q=20, a concrete counterexample to claiming Q>4^n at every small n.

Checks do not replace the analytic argument. Finite tests are author-executed, not an independent hostile review. A standalone auxiliary Lean draft is supplied, not compiled; no new axioms or formalized status. The workspace-level rules, full checkout, and pinned Lean build are unavailable here. No new search frontier or unconditional classification of Brown indices is claimed.

## Next obstruction

For actual Brown roots only k=2 matters. The prime-root subcase remains entirely open beyond the known search. Every exact signed internal profile permits infinitely many primes of unrestricted size; the missing ingredient is a bound connecting that profile to the unique Brown height sqrt(n!+1), not another finite internal valuation constraint. An additional analytic question is whether the quartic exponential bound can be strengthened to a factorial-scale one. The second-order signed mass alone yields only an exponential bound for degree four.
