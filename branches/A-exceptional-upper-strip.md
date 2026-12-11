# Exceptional lower offsets: norm quotients, split-prime gaps, and class groups

2026-12-11 continuation of A10.97–104, based on 3da49f41156fa3a09201a879d4dc27ef57d18645. All mathematical deductions below are unconditional; no abc, GRH, announcement hypothesis, or Tatuzawa bound is used. Status: author-checked written proofs, pending independent hostile referee; the finite test is separate. The Lee-based deduction uses the published abstract statement, not an inspected full text. No unrestricted Brocard exclusion is claimed.

## Setup and dependencies

Write the actual lower-square configuration as n!+1=m², m=w²+s, n≥32, 2≤s<n. A10.15 gives s=p+1, p prime, p≡5 or 7 mod 8, p+2≤n<2p, and p|w. In the following use B=p+2, M=p+1, d=pB=M²−1, and g=2M−n (so 3≤g≤M−1). A10.95 implies B is squarefree; hence d is squarefree and d≡3 mod 4. Every odd prime q|B has (2/q)=1: if q is a proper divisor, q≤B/3 and v_q(n!)≥2. The identity n!=(w²+p)(w²+B) and (2/q)=-1 would force the entire q-adic valuation into w²+B, so q²|w²+B and q|w. This would give q²|B, impossible. If B itself is prime, B≡7 or 1 mod 8, giving the same conclusion directly.

Let H denote absence of any odd prime q≤n with both (-p/q) and (-B/q) equal to -1. This follows from A10.1 for an actual configuration. In the abstract arguments only require p≥17, p≡5,7 mod8 prime, B squarefree, all q|B satisfying (2/q)=1, B≤n<2p, and H. In particular these deductions also constrain the local-survivor problem independently of factorial growth.

## Proposed A10.105 — Norm quotients and companion factor pairs

For 0<x<p define V(x)=(d−x²)/e(x) with e(x)=1 for even x and e(x)=2 for odd x. This is a positive odd integer <d<n², prime to p. For even x, V≡3 mod4 and V≡−x² mod p. Quadratic reciprocity in Jacobi form gives
(-p/V)=(V/p)(-1/V)^((p+1)/2)=-1.
For odd x, d≡3 or7 mod8, so V≡p mod4 and (V/p)=(-2/p)=-1; the reciprocity sign is +1. Thus the same Jacobi value holds.

There exists a prime Q|V with (-p/Q)=-1 occurring to odd multiplicity. It is not p, and it does not divide B, since for q|B one has (-p/q)=(2/q)=1. Hence d≡x² mod Q is a nonzero square, giving (-B/Q)=(-p/Q)=-1. By H, Q>n. Since V<n², Q is unique among prime factors >n and has exponent one. Indeed every negative-character prime divisor of V equals Q. This combines and simplifies A10.34 and the even norm argument A10.39 under squarefreeness and the companion character restriction; it is not a promotion of either old claim.

For any proper factor pair B=ab with a,b>1, let x1=B−a (even) and x2=B−2a (odd). Both are positive and <p because a,b≥3. Direct expansion gives
V(x1)=a(2B−a−2b), V(x2)=a(2B−2a−b).
All prime factors of a are ≤n; each quotient contains Q>n. Each quotient is <2p<2n, and therefore is itself a prime >n. The two are distinct because B squarefree gives a≠b. Consequently
  2p+4−n = g+2 > max(a+2b,2a+b) ≥ 3 sqrt(B).
The last inequality follows by averaging and a+b≥2sqrt(B). If k=omega(B)≥2 choose its least prime factor a≤B^(1/k); b=B/a. Since a+2B/a decreases up to sqrt(B), the stronger bound is
  g+2 > B^(1/k)+2 B^(1−1/k).
For k≥3 and B≥19 this yields g>2 M^(2/3), hence g³>8M². These exclude the upper portion of the p+2≤n<2p interval, not the whole interval.

## Proposed A10.106 — Prime-quotient injection and cubic gap

Suppose 1<a<p is odd and all its prime factors satisfy (-p/q)=1. Let h∈[1,a−1] satisfy h(2M−h)≡1 (mod a). It cannot equal 1, since then a divides 2p; set x=M−h, giving 0<x<p. The odd a divides V(x). If h is odd, x is odd and
V(x)/a=(2Mh−h²−1)/(2a)<M<n,
contradicting the Q>n supplied by the norm argument. Hence h is even and x is even. Then
 Q_h=(2Mh−h²−1)/a
contains Q>n and is <2M(1−1/a)<2p. It is itself prime, not merely a multiple of a prime. Put t=a−h, positive odd. From Q_h>n one obtains
 g>2M−Q_h=a+2(M−a)t/a+(t²+1)/a>a,
 g>2Mt/a.
The second inequality also follows immediately from 2M−Q_h=2Mt/a+(h²+1)/a.

The map (a,h)→Q_h is injective. For a common prime Q>n>p, Q divides both d−x² and d−x'². The difference x−x' has absolute value <p; the sum x+x' is positive even and <2p<2Q, so neither can be a nonzero multiple of Q. Thus x=x', then h=h' and a=a'.

Now suppose an unramified odd prime ell≤n splits in K=Q(sqrt(d)), i.e. (d/ell)=1. The two raw characters at ell agree, so H forces both +1. Take a nonzero root x of d modulo ell in [1,(ell−1)/2]; x<p since n<2p. The norm argument forces a witness Q distinct from ell. Since ell divides V(x), ell<V(x)/n<d/n≤p (use n≥B). Thus a=ell is admissible in the injection. The two distinct roots h1,h2 of h²−2Mh+1=0 modulo ell are nonzero and both even. Their complements t1,t2 are positive distinct odd integers with t1t2≡1 mod ell. The product cannot be 1; since ell is odd, parity gives t1t2≥2ell+1. Therefore
  g² > 4M² t1t2/ell² > 8M²/ell,
  g³ > 8M².
A second inequality follows because max(t1,t2)>sqrt(2ell), ell<g, M−g=n−M>0:
  g > ell + 2(M−g) sqrt(2/ell).
The arithmetic-geometric mean inequality for the three positive terms gives
  g³ > 54(M−g)² = 54(n−M)².
Thus each of the two cubic inequalities is necessary whenever any odd unramified prime ≤n splits. Their contrapositive is a useful exact no-split criterion. The strict inequalities and interval endpoints are retained.

Failure control: even high roots alone do not imply prime quotients. p=239, ell=31, h=22 and 24 give quotients 325=5²·13 and 353 prime. Here 13 has both raw symbols -1; H fails. It is invalid to drop the global witness hypothesis or to multiply Jacobi signs as if they were simultaneous prime witnesses.

## Proposed A10.107 — Ordinary class group obstruction

The field K above has O_K=Z[sqrt(d)] and discriminant 4d. Its unit U=M+sqrt(d) has norm +1. If a nonzero integral element alpha has |Norm(alpha)|=k<2p, multiply by a power of U so its first real embedding has absolute value between sqrt(k/U) (inclusive) and sqrt(kU) (exclusive). The absolute value of the second embedding is then k divided by the first. Writing the balanced element as x+y sqrt(d), the bound
 |y| ≤ sqrt(k)(sqrt(U)+1/sqrt(U))/(2 sqrt(d))
gives y²≤k/(2p)<1, because U+U^(-1)=2M. Thus y=0 and the original norm is a positive integer square. This also covers negative norms, which are impossible in the stated magnitude range.

Minkowski's bound supplies every ordinary (wide) ideal class with an integral representative of norm ≤sqrt(d)<p+1. If no unramified odd prime ≤p splits, all classes are generated by ramified ideals above 2,p, and primes dividing B: inert prime ideals are rational principal ideals. Every ramified prime ideal has class of order dividing two. The principal ideal of p+sqrt(d), whose norm is -2p, gives [P2]=[Pp]; the ideal of sqrt(d) gives [Pp]=product_{q|B}[Pq]. Thus the group is generated by the k=omega(B) companion prime classes. The product of any nonempty subset of those ideals has nonsquare norm ≤B<2p and is nonprincipal by the preceding norm bound. Hence
  Cl(K) ≅ (Z/2Z)^k, h(K)=2^k.
This is the ordinary class group, not the narrow class group; no claim about their equality is needed.

There is also a global counting refinement under H, without assuming no split. Choose a Minkowski representative norm ≤p, remove rational principal prime factors (including both conjugate factors at a split prime or squares of ramified primes), and remove its possible ramified factor at 2 or p at the cost of the same single class [P2]. What remains is an odd primitive ideal of norm a<p. For a>1 its prime factors are split primes with both raw symbols +1, or ramified primes q|B also with (-p/q)=1. Primitive here means not divisible by an integer ideal >1. For each split prime power there are two root choices for d modulo that prime power; for each ramified prime the exponent is at most one with root zero. CRT identifies the ideal with one root of d modulo a, hence one h satisfying h(2M−h)≡1 mod a. h=0,1 impossible for a>1. This is the usual elementary ideal description (a,sqrt(d)−r), r²≡d mod a, in the maximal quadratic order, verified locally at its prime powers. The injection in the preceding section supplies at most π(2p)−π(n) such ideals. Including a=1 and the possible extra factor [P2] gives
  h(K) ≤ 2(1 + π(2p)−π(n)).
This upper bound is not a contradiction to Tatuzawa; the latter's possible exceptional character has unusually small L(1), so a small class number is not in itself contradictory.

## Proposed A10.108 — Cubic strip exclusions

(1) If p≡7 mod8 then all primes dividing d split in Q(sqrt(2)). The ring Z[sqrt(2)] is norm-Euclidean: rounding both rational coordinates makes the absolute norm of the error at most 1/2. For each odd prime q with (2/q)=1, a prime ideal of norm q is principal, and multiplication by 1+sqrt(2) changes the sign of the norm if necessary. Multiplying generators yields A²−2Z²=d in integers. Balance the first embedding by the norm-one unit (1+sqrt(2))² into [sqrt(d)/(1+sqrt(2)), sqrt(d)(1+sqrt(2))) and change overall sign if necessary. Because the conjugate is positive, |Z|≤sqrt(d/2)<p. From d≡7 mod8, Z is odd. It cannot be zero and |Z|=1 would imply A²=d+2=M²+1, impossible. Hence an odd prime ell divides Z with ell<p. Since d squarefree, ell cannot divide A or d. Therefore d is a nonzero square modulo ell and the two cubic inequalities of A10.106 follow.

(2) If B is prime and no unramified odd prime ≤p splits, A10.107 gives h(K)=2. Jungyun Lee's published paper, "The complete determination of narrow Richaud–Degert type which is not 5 modulo 8 with class number two", J. Number Theory 129 (2009), 604–620, DOI 10.1016/j.jnt.2008.09.011, states in its abstract that there are precisely three real quadratic fields of the form Q(sqrt(j²−1)), with j²−1 squarefree, of ordinary class number two. The exact family formula is visible in the author's abstract reproduced on ResearchGate; the publisher's HTML abstract drops displayed mathematics. The full article PDF was inaccessible in this session. The three fields are identified without relying on an unseen list: d=15,35,143 arise from p=3,5,11 respectively, have no odd unramified split prime ≤p (direct residue check), and the class-group proof above works for these three values, including p=3, since B<2p. Thus h=2 for each. The Lee statement then rules out any further such field, and in particular rules out h=2 for p≥17. Therefore there exists a split prime ell≤p, and both cubic bounds follow. This application is contingent on the stated published classification; independent full-text source verification is still requested before promotion.

Combining either composite B (factor-pair bound) or prime B (Lee-based cubic bound) gives for every actual configuration
  (2p+4−n)² > 9(p+2).
Indeed M≥18 implies (2M^(2/3))^6=64M^4>729(M+1)^3, since M+1≤10M/9 and 64M≥1152>1000. Thus the cubic bound implies g>3sqrt(B). In particular the entire upper strip n≥2p+4−3sqrt(p+2) is excluded, even without evaluating the effective witness constants in A10.99. This uniform statement uses Lee only for the prime-companion case.

If g³≤8M², A10.105 excludes omega(B)≥3, (1) excludes p≡7 mod8 and (2) excludes prime B. Only p≡5 mod8 and B=ab with distinct primes a≡7, b≡1 mod8 remain, as their product is 7 mod8 and each is ±1 mod8. Moreover no odd unramified split prime ≤n is allowed, so h(K)=4 and Cl(K)≅(Z/2Z)^2.

## Proposed A10.109 — Residual semiprime character condition

In that last case necessarily (a/b)=-1. Suppose instead it equals +1. We show b is a rational norm from K:
- At 2, b≡1 mod8 is a square in Q_2.
- At p, reciprocity gives (b/p)=(p/b)=(-2/b)=1; at a, (b/a)=(a/b)=1. Thus b is a local square at both.
- At b, Norm(sqrt(d))=-d and b/(-d)=-1/(pa) is a b-adic unit square because (-1/b)=(p/b)=(a/b)=1.
- At every other odd prime the quadratic algebra is split or unramified, and every unit is a norm. This follows by the surjectivity of the finite field norm in the nonsplit case (the split case uses the product), followed by Hensel lifting: a solution mod q of x²−dy²=b has at least one of the two partial derivatives nonzero mod q.
- At the real place b>0 is a square.
Hasse–Minkowski for the ternary form X²−dY²−bZ² yields a rational nonzero solution. Z cannot be zero since d is nonsquare, hence b=Norm(alpha) for a nonzero alpha∈K.

Factor the fractional ideal (alpha). At the unique ramified prime above b its exponent is 1, since norm b has valuation 1. At all other ramified/inert primes the exponents are zero (norm valuations f times exponent), whereas conjugate split factors have opposite integer exponents. Thus in the ordinary class group [Pb] is a square (inverse of a product of squares of split ideal classes). But Cl(K) has exponent two and [Pb] is nontrivial by the small norm lemma. Contradiction.

This is a residual restriction, not a proof of nonexistence of such semiprimes. For a hypothetical actual configuration in the cubic strip the only shape left is p≡5 mod8, p+2=ab squarefree, a≡7, b≡1 mod8, (a/b)=-1 and h(K)=4. Outside that strip the preceding conditions alone do not eliminate any remaining prime parameter. The prior Tatuzawa exceptional discriminant might lie in either region. Neither an explicit global cutoff nor the full Brocard conjecture follows.

## Sources and evidence scope

- Existing claims A10.1, A10.15, A10.32–34, A10.39, A10.95, A10.97–104; the two norm half-family arguments are explicitly antecedents.
- Jungyun Lee (2009), DOI https://doi.org/10.1016/j.jnt.2008.09.011; publisher https://www.sciencedirect.com/science/article/pii/S0022314X08001996 and author abstract https://www.researchgate.net/publication/243003980_The_complete_determination_of_narrow_Richaud-Degert_type_which_is_not_5_modulo_8_with_class_number_two . Full PDF retrieval failed. No full theorem-proof audit claimed.
- Standard Minkowski bound for a real quadratic field (e.g. W. Stein, Algebraic Number Theory, Theorem 7.1.2, https://wstein.org/books/ant/ant/ ); Hasse–Minkowski for conics (https://docs.magma-maths.org/ArithmeticGeometry/RationalCurvesAndConics/local-global.html). These standard results are applied to ordinary ideal classes and rational norms, respectively; the norm Euclidean and balancing arguments above are included explicitly.

Finite audit: scripts/arithmetic/exceptional_upper_strip.py and docs/data/A10-exceptional-upper-strip.json. At limit 2000, trial vs sieve primes, reciprocity vs factored Euler signs, explicit residue sets vs witness divisor factorization, and constructive products of norm-2 representations vs independent bounded exact square search. There are 36 eligible primes, 30,984 norm values, 34,415 negative-character divisor rows, 2,394 split roots, 191 prime quotients, 7 pairs testing both cubic inequalities, 9 proper companion divisor pairs (none with both quotients prime above B), and 16 norm-2 fields with 40 bounded representations. The only abstract H survivor through this range is p=5, outside the actual n≥32 domain. The nonvacuous individual-V tests are deliberately distinguished from H. p=797, ell=31, h=22,24 yield Q=1117,1217; both meet the individual-V condition, not the full global H. The script tests the arithmetic pieces, not the class-number or local-global theorems. Exact output replayed byte-for-byte locally. No new factorial search or independent full proof review.

## Handoff

Most valuable next target: eliminate the class-number-four near-square semiprime family in the cubic strip (or obtain an effective lower bound on h(K) using the prescribed factorization); outside the strip exploit the quotient injection's lower bound on prime mass or the existing Wilson constraints at p. The full unknown Tatuzawa parameter has not been eliminated. Avoid identifying the square-root-width exclusion with a global cutoff.

Pending registration: proposed A10.105–109 are local research identifiers, not inserted in claims.sql. The active branch INDEX files were checked immediately before drafting: none had A10.105–119. See the accompanying pending-registration note. The current isolated container lacks the workspace, repository checkout, pinned Lean toolchain and independent subagent execution. A standalone Lean algebra draft is provided; not built. No generated index edits or formalized status promotions are made.
