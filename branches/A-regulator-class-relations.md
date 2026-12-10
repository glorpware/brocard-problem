# A9 continuation: regulator packing, class relations, and valuation absorption

Continuation of research/A9-square-cofactor-packing from 2d0521c8cf0d9be5bc971baa5471a851281d6f58. Ordinary integer abc means Brocard.AbcBound. The standing factorization is F=n!=D_n Y_n^2 with D_n squarefree and R_n=rad(n!). Write K_n=Q(sqrt D_n), Delta_n for its positive field discriminant, and Reg(K)=log epsilon for the fundamental unit epsilon>1 of the maximal order (norm either sign). A9.12 gives log D_n/n -> log 2, and A9.16 gives the uniform eventual cofactor Pell-index bound k<=2 under abc. New written arguments are heuristic in the repository evidence convention pending independent hostile-referee review; the finite dual scan is computed. No priority claim, human review, complete Lean formalization, or proof of the Brocard conjecture.

### A9.32 Pointwise regulator packing from non-invariant principal ideals

Plain statement: Let K be any real quadratic field of discriminant Delta, fundamental unit epsilon>1, and regulator r=log epsilon. Let I=(alpha) be a nonzero principal integral ideal with I != conjugate(I), and let M=N(I)=|Norm(alpha)|>=2. For every integer v>=2,

    2r + floor(v^2/2)*log M >= v*log(Delta/4).

If log(Delta/4)/log M>=3/2, then

    r >= log(Delta/4)^2/(4*log M) - log M/16.

This requires neither abc nor fixed norms along a sequence, nor a primitive/reduced-ideal hypothesis. The non-invariance condition is essential.

Proof idea: Work modulo the logarithmic unit lattice r Z. For t=log(|alpha|/sqrt M), every beta=alpha^j epsilon^(-ell), j>=1 and ell integer, is an algebraic integer with |Norm(beta)|=M^j. Its principal ideal is I^j. If beta were rational then I^j would be conjugation invariant; uniqueness of ideal factorization in the maximal order would imply I=conjugate(I). Hence beta is nonrational. In the maximal integral basis, the difference of the two embeddings of any nonrational algebraic integer has absolute value at least sqrt(Delta). On the other hand,

    |beta-beta'| <= |beta|+|beta'|
      = sqrt(M^j)*(exp(jt-ell*r)+exp(-jt+ell*r))
      <= 2 sqrt(M^j) exp(|jt-ell*r|).

Thus for every j>=1

    dist(jt,r Z) >= (log(Delta/4)-j log M)/2.                  (1)

The points 0,t,...,(v-1)t modulo r are distinct. If two coincided, an alpha^j times a unit would have embeddings of equal absolute value. The real embeddings would then be equal or opposite, so its principal ideal would be invariant, contrary to I!=I'. Sort these v points on a circle of circumference r. Every forward arc between successive points (including the wraparound arc) is at least the circular distance in (1), with j equal to the absolute difference of the corresponding power indices. Let their cyclic order be i_1,...,i_v, and i_(v+1)=i_1. Sum the arcs:

    2r >= v log(Delta/4) - log M * sum_{h=1}^v |i_(h+1)-i_h|.

For each cut separating {0,...,a-1} from {a,...,v-1}, 1<=a<v, at most 2 min(a,v-a) cyclic edges cross the cut, since every vertex has two incident edges, counted with multiplicity for v=2. An edge contributes its length in integer indices by crossing exactly that many cuts. Therefore

    sum |i_(h+1)-i_h| <= sum_{a=1}^{v-1} 2 min(a,v-a)
                        = floor(v^2/2).

This proves the first inequality. Write d=log(Delta/4)>0, m=log M>0. As floor(v^2/2)<=v^2/2, the lower bound is r>=vd/2-v^2 m/4. Choose a nearest integer v to d/m with v>=2 (possible under the stated ratio condition), then complete the square:

    r >= d^2/(4m) - (m/4)(v-d/m)^2 >= d^2/(4m)-m/16.

In particular along any sequence with Delta growing and m=o(log Delta), r/log Delta -> infinity. This also applies to moving ideals and fields.

**Multiple independent relations.** Let I_1,...,I_l be principal integral ideals, M_i their positive norms, such that the fractional ideals I_i/conjugate(I_i) are multiplicatively independent. Choose nonnegative integer L_i and N=product_i(L_i+1)>=2. For the box of points sum j_i t_i modulo r, 0<=j_i<=L_i, use for the difference between two points the generator product_i alpha_i^(max(a_i,0)) conjugate(alpha_i)^(max(-a_i,0)), where a_i is the exponent difference. Its norm is product_i M_i^|a_i| and its logarithmic offset is sum a_i t_i. Its ideal is not invariant by independence. Thus all N points are distinct and each cyclic gap is at least [d-sum L_i log M_i]/2. In particular

    r >= (N/2)*(d-sum_i L_i log M_i).

The assertion is trivial if the right side is negative, otherwise follows by packing. Taking L_i=floor(d/(2l log M_i)) when all M_i>=2 gives r>=N d/4 whenever N>=2. This recovers polynomial lower bounds in log Delta for fixed independent norms, and also gives pointwise moving-norm versions. Independence is imposed on the conjugation-quotient ideals, not just on the integers M_i; this avoids cancellation of split-prime orientations.

**Boundary counterexample.** K=Q(sqrt142), Delta=568, alpha=12+sqrt142 has norm 2, and alpha^2/2=143+12sqrt142 is a norm-one unit less than286. Its ideal is invariant under conjugation. Dropping non-invariance at v=7 would require epsilon^2*2^24 >=142^7, but epsilon<286 and 286^2*2^24<142^7. Thus even a principal ramified prime ideal of small norm does not imply this regulator bound.

Literature: Yamamoto, Real quadratic number fields with large fundamental units (Osaka J. Math. 8 (1971), 261--270), Theorem3.1 p.265, uses fixed split principal prime ideals to obtain regulator lower bounds polynomial in log Delta. Reiter, Effective lower bounds on large fundamental units of real quadratic fields (Osaka J. Math. 22 (1985), 755--765), Theorem1.7 pp.756--757, makes this approach effective with independence and coprimality hypotheses. Both statements were inspected on the rendered PDF pages (https://doi.org/10.18910/5199; https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-02204-7.pdf). Bernardini, Upper bounds on class numbers of real quadratic fields (Monatsh. Math.210 (2026),371--392), Theorem3 and Remark5, discusses corrected hypotheses for related criteria, including reduced principal ideals and split factors (https://doi.org/10.1007/s00605-026-02202-5, HTML read). The argument here is direct; the literature is context, not an asserted novelty comparison. The scalar cut identity and small-field stress tests are in A9.37.

### A9.33 Uniform abc obstruction to short split class-group relations

Plain statement: Assume Brocard.AbcBound. Uniformly along all square-cofactor representations n!=s^2(x^2-1), s>=1, x>=2, with n growing, the Pell index k is eventually 1 or2. Every non-conjugation-invariant principal integral ideal of K_n has norm M satisfying

    log M/n >= c_k-o(1),
    c_1=(5 log2-2)/12 = 0.122144658566643...,
    c_2=(3 log2-1)/4  = 0.269860385419958....

For any distinct rational primes p_i splitting in K_n, choose one prime ideal P_i over each. Every nonzero integer vector (a_i) satisfying product_i [P_i]^a_i=1 in the ordinary ideal class group obeys

    sum_i |a_i| log p_i >= (c_k-o(1))*n.

This also holds for primes and number of terms varying with n. In particular ord([P]) log p >= (c_k-o(1))*n for every split prime. A relation with product class in Cl(K_n)[2] instead of 1 has the same bound with c_k/2. These are necessary conditions, not assertions about existence of small relations.

Proof idea: Write alpha_1 for the fundamental positive norm-one unit in Z[sqrt D_n], and x+y sqrt D_n=alpha_1^k. A9.16 gives for every fixed eps>0 and its positive constant K>=1

    k Reg(K_n) <= log(alpha_1^k) < log(4K)+(1+eps)log R_n.

Use log R_n/n->1 and log Delta_n/n->log2. First take n large at fixed eps, then eps decreasing to zero; for any specified positive error the resulting bounds are uniform over all representations and k=1,2. A9.32 with v=5 when k=1 and v=3 when k=2 gives the two constants. To convert a relation into a principal ideal, take P_i^a_i for positive a_i and conjugate(P_i)^(-a_i) for negative a_i, and multiply them. The class of a conjugate ideal is the inverse because P_i conjugate(P_i)=(p_i). Its norm is exp(sum |a_i|log p_i); distinct split primes and nonzero vector ensure non-invariance. Doubling a vector whose class is in Cl[2] gives a principal relation, proving the half-constant variant. No assumption on class-group rank or generators is needed.

In particular for any fixed delta>0, a witness nonzero relation of weight <(c_1-delta)n excludes every square-cofactor representation at all sufficiently large n under abc. A witness of weight o(n) along an unbounded sequence even proves Reg(K_n)/n -> infinity on that sequence unconditionally by A9.32. For fixed p splitting along a subsequence, order o(n) suffices. A sufficient global target is a uniformly short relation at every large index. Neither the local splitting distributions of A9.26 nor the genus-theory order-two relations of ramified primes supply it. The field discriminants are exponentially sparse among all discriminants, so generic-field density theorems cannot be specialized without a new argument. In the weighted l1 metric the relation lattice has the displayed minimum weight; products of split ideal powers whose exponent vectors have pairwise distance less than that bound must represent distinct classes. This does not contradict the large class numbers required by A9.30.

**Sharpness within the relaxed one-relation model.** The constants cannot be increased by imposing more of the scalar inequalities (1) alone with the limiting regulator cap. Let d=log2 and normalize all logs by n. For k=1 choose r=1, m=(5d-2)/12, t=(10-d)/24. For k=2 choose r=1/2, m=(3d-1)/4, t=(d+1)/8. In both cases for every integer j>=1,

    j*m+2 dist(j*t,r Z)>=d.

For k=1, equality occurs at j=2,3; for k=2 at j=1,2. To verify all j, use 6931/10000<d<6932/10000, check j=1..6 on the rational endpoints with the sign of j*t-ell*r fixed throughout the interval for each candidate nearest multiple (ell=-1..7 suffice). For j>=6, j*m>=d. The exact certificate is in packing_checks.py. Thus this scalar relaxation admits points with the stated m. This is not a construction of ideals or factorial fields attaining either coefficient. Improving the constants requires additional arithmetic or multiple independent relations, not merely more powers of the same hypothetical principal generator.

### A9.34 Radical deficit and fixed-prime valuation absorption under abc

Plain statement: Assume Brocard.AbcBound. At a positive square-cofactor representation write y=Y_n/s (A9.13), so x^2-1=D_n y^2, and define

    rho=product_{p|y, p not dividing D_n} p,
    E=y/rho.

For each fixed eps>0 and K>=1 valid for abc at eps,

    E < 2^(1+eps) K sqrt(D_n) R_n^eps.

Consequently log E/n<=log2/2+o(1) uniformly over all positive cofactor representations. For every fixed finite set S of primes,

    sum_{p in S} v_p(y) log p <= (log2/2+o(1))*n,
    sum_{p in S} v_p(s) log p >=
       (sum_{p in S} log p/(2(p-1)) - log2/2 - o(1))*n.

If s is odd along an unbounded sequence of representations, then for every fixed odd prime p,

    v_p(s)=n/(2(p-1))+o(n),

and the odd part of E is exp(o(n)). In particular an odd cofactor must eventually be divisible by every prescribed fixed odd prime on that sequence.

Proof idea: The radical of x^2-1 is D_n rho, which divides R_n. For x even use the positive pairwise coprime abc triple (x-1,2,x+1), with radical 2 D_n rho; for x odd use ((x-1)/2,1,(x+1)/2), with radical at most D_n rho. Thus x+1<2^(1+eps) K (D_n rho)^(1+eps) in both cases. Since sqrt(D_n)y < x, divide by sqrt(D_n)rho to get the strict bound on E, using (D_n rho)^eps<=R_n^eps. The prime exponent in E is v_p(y) minus at most one, so the finite-prime sum is at most log E+sum_{p in S}log p. Legendre's formula gives v_p(Y_n)=n/(2(p-1))+O_p(log n) for each fixed p. Taking limits with fixed eps then eps decreasing proves the uniform statements. If s odd, v2(y)=v2(Y_n)=n/2-O(log n), so the 2-adic contribution to log E equals (log2/2)n+O(log n), leaving o(n) for every odd-prime contribution combined. Hence each fixed odd p has v_p(y)=o(n).

**Exact prime-pair consequences.** If s is coprime to every p in a fixed finite set S with sum_{p in S} log p/(p-1)>log2, representations are eventually impossible. For pairs of distinct primes, strict inequality holds precisely for {2,p} with p odd, {3,p} with p=5,7,11,13,17,19, and {5,7}. The weights log p/(p-1) decrease strictly for p>1 (differentiate and use log p>1-1/p); for p=3 the cutoff is between19 and23, for p=5 between7 and11, and for p>=7 the largest remaining pair is7,11. Compare the weights without rounding by raising to L=lcm(p-1,q-1), testing p^(L/(p-1))*q^(L/(q-1))>2^L. Thus for each fixed listed pair the cofactor must eventually absorb a positive linear-in-n total valuation weight from that pair; no uniform cutoff over all moving pairs is inferred.

### A9.35 Additional fixed-prime restrictions at Pell index two

Plain statement: Assume Brocard.AbcBound and consider an unbounded sequence of square-cofactor representations at integer-coordinate Pell index2. Write alpha_1=u+v sqrt D_n, so y_2=2uv and x=2u^2-1. Let S be any fixed finite set of primes. At each index retain in S' the odd p in S for which the Legendre symbol (-D_n/p) is not1 (including0), and retain2 if 2 in S and D_n is not7 mod8. Then uniformly

    sum_{p in S'} v_p(y_2) log p <= ((1-log2)/2+o(1))*n.

In particular on the indicated local subpopulations,

    D_n not congruent to7 mod8:
      v2(s)/n >= 1-1/(2 log2)-o(1) = 0.2786524795555...-o(1),
    D_n=0 or1 mod3:
      v3(s)/n >= 1/4-(1-log2)/(2 log3)-o(1)
              = 0.1103452634723...-o(1).

Hence an odd cofactor at index2 requires D_n congruent to7 mod8 for all sufficiently large such n. This narrows the possible local population; it does not prove that the remaining residue admits or excludes representations.

Proof idea: The Pell equation u^2-D_n v^2=1 implies for odd p dividing u that -D_n is a nonzero square mod p. So every retained odd prime has v_p(y_2)=v_p(v). If 4 divides u then D_n v^2=-1 mod8 forces v odd and D_n=7 mod8; thus for a retained2 the extra valuation v2(2u) is at most2. The sum is bounded by log v+2 log2. From A9.16 or abc on (u^2-1,1,u^2), log u<=n/2+o(n) since x+1=2u^2 and the radical divides R_n. The norm equation gives log v < log u-(log D_n)/2, proving the bound. Apply Legendre's factorial valuation formula for the corollaries. All local conditions are necessary, not sufficient, and the proof is for fixed S, not growing weighted sets.

### A9.36 Dual exact maximal-order regulator threshold scan through 1000

Plain statement: For all 2<=n<=1000, two exact complete bounded methods agree on each threshold epsilon_n <= R_n^e, e=1,...,16, where epsilon_n is the fundamental unit of the maximal order, norm either sign, and R_n=rad(n!). The number of indices at or below these thresholds and the last such index are:

| e | count | last n |
|---:|---:|---:|
| 1 |16|27|
| 2 |27|40|
| 3 |30|40|
| 4 |31|41|
| 5 |32|41|
| 6 |32|41|
| 7 |34|41|
| 8 |35|41|
| 9 |35|41|
| 10 |36|41|
| 11 |38|41|
| 12 |38|41|
| 13 |39|41|
| 14 |40|43|
| 15 |40|43|
| 16 |40|43|

In particular Reg(K_n)>13 log R_n for all42<=n<=1000, and Reg(K_n)>16 log R_n for all44<=n<=1000. This verifies 15,984 threshold classifications, not a full regulator computation for each field or a proof of an asymptotic threshold. The range is distinct from the full cofactor enumeration A9.18.

Proof idea: Use a certified finite bound for the denominator of any unit at or below a specified integer threshold T. Construct D and R independently (incremental SPF parity and Legendre valuations). In the maximal order let omega=sqrt D if D not congruent to1 mod4, otherwise omega=(1+sqrt D)/2. Put q0=1 or2 respectively. Any unit eta>1, norm sign sigma=+1 or-1, is eta=h-b*omega' for integers h,b with b>=1. Its norm polynomial is h^2-D b^2 if q0=1, else h^2-h*b+(1-D)b^2/4. Also eta-sigma/eta=(2/q0)*b sqrt D. If eta<=T, then b <= (T+1)/((2/q0)*sqrt D). Using s0=floor(sqrt D), a safe integer denominator cap is B=floor((T+1)/((2/q0)*s0)). T=R^16 covers all 16 thresholds. This includes negative norm units, which are important at n=2,6.

**Completeness of the convergent test.** If eta is a unit with b>0, the approximation error is |h/b-omega|=1/(eta*b). For q0=1, eta/b>=sqrt D+sqrt(D-1)>=sqrt2+1, so the error is at most (sqrt2-1)/b^2. For q0=2 and D>=13, eta/b>=(sqrt D+sqrt(D-4))/2>3, so the error is less than 1/(3b^2). The possible exceptional D=5 has explicit smallest unit (1+sqrt5)/2, corresponding to h=b=1, the first convergent of omega. All other candidates satisfy Legendre's strict criterion, since the norm condition also implies gcd(h,b)=1. Increasing b increases the unit size across both signs: for fixed b and sign the relevant unit is between (2/q0)*b sqrt D-1 and (2/q0)*b sqrt D+1; the increment in b raises the middle term by more than2. At equal denominators, the negative-norm unit is smaller, and the only possible duplicated convergent denominator (1) occurs at the first two convergents, with the negative error norm first. Thus the first norm +/-1 convergent gives the least positive unit. The floor rational approximation used below also has increasing convergent denominators and first lower error candidate in this possible tie; alternatively the two unit values for b=1 may be compared directly. For the rational method, any earlier convergent with norm +/-1 is a genuine unit, so cannot be less than the true minimum. In the b=1 tie, if a negative-norm unit of denominator1 exists, its numerator is floor(omega), also the initial convergent of the rational bracket since the bracket contains that integer; this follows from its negative error and the explicit bound 1/(eta*b) plus the strict separation to the preceding integer. For D=5 this is direct.

Method A uses the quadratic complete quotients with initial (P,Q)=(0,1) or(1,2), exact floor a=(P+s0)//Q, and updates P'=aQ-P, Q'=(D-P'^2)/Q. As in A9.28, Norm(h_i-b_i omega)=(-1)^(i+1) Q_(i+1)/q0. Stop at norm +/-1 or as soon as the convergent denominator exceeds B. Monotonic denominators ensure no later admissible unit below T has been missed.

Method B uses a different, rational CF: let L=16*(B+1)^2, N=floor(L sqrt D) from an integer square root of D L^2. Use N/L or (N+L)/(2L). For any candidate b<=B the extra approximation error is <=1/L<1/(16b^2); even the weakest bound above gives (sqrt2-1+1/16)/b^2 < 1/(2b^2). Thus every unit except the explicit D=5 case is a convergent of the rational bracket as well (the first convergent handles D=5). Enumerate these rational convergents until exhausted or b>B. Test the norm directly by the quadratic form, not the complete-quotient identity. To avoid huge cancellation in each evaluation, store f on the last two convergents and twice the bilinear pairing g. For next digit a the new norm is a^2 f_current+a*g+f_previous and the new pairing is 2a f_current+g. At norm +/-1 also check the full polynomial. Both methods compare all 16 unit thresholds exactly by trace: if A=Trace(eta) and sigma=Norm(eta), eta<=T iff A*T<=T^2+sigma, since t+sigma/t strictly increases for t>1. Both methods use Legendre's criterion; they differ in surd vs rational CF generation and norm detection. The algorithms do not rely on floating-point estimates or the truth of abc.

**Recorded run.** C++17 with GMP, built with g++ -O3 -std=c++17 -Wall -Wextra and assertions enabled. Both completed through1000 with 6,234,945 and 6,234,947 convergent iterations (including stopping checks), identical masks at every index and identical trace/sign for each unit within the highest threshold. All 999 rows are committed in regulator_1000_16.csv; mask bit e-1 is1 iff epsilon<=R_n^e. Rows with zero mask have zero trace/sign, meaning all thresholds exceeded, not that no unit exists. CSV SHA256 32a38e36e28099aa0d25365263427de3b4dbaab123e856be98167fcbcc911f45. See docs/evidence/A9-regulator-relations.

For connection to abc, if a representation existed at one of these indices then epsilon_n^k < 4 K_eps R_n^(1+eps); epsilon_n>R_n^a would force K_eps>R_n^(ka-1-eps)/4. No numerical upper bound on the ordinary abc constant is known here, and a finite scan cannot establish eventual growth. This conditional interpretation is not needed for the computed regulator thresholds themselves.

### A9.37 Scalar packing margins and finite stress tests

Plain statement: For rational d,r,m with d>=6931/10000, each of the following systems is inconsistent:

    r<=10001/10000, m<=122/1000, 5d<=2r+12m;
    r<=5001/10000, m<=269/1000, 3d<=2r+4m.

Proof idea: In the first system the left side is at least3.4655 and right side at most3.4642; in the second left side at least2.0793 and right side at most2.0762. Here d corresponds to log(Delta/4)/n. The analytic input is not proved in the scalar lemma. Lean: Brocard.Packing.regulator_relation_margins in Brocard/Arithmetic/RegulatorRelationMargins.lean (verified by the pinned project build and axiom audit). The exact Python script certifies the log2 interval by a positive atanh series with tail bound, exhaustively checks cyclic maxima for v=2..10 against the cut-sum formula, and checks the abstract sharpness endpoints of A9.33 and the pair cutoffs of A9.34.

The script also stress-tests A9.32 on every squarefree 2<=D<=300 (182 fields) and algebraic integer alpha=a+b omega, -20<=a<=20,1<=b<=20 (149,240 elements, using the maximal integral basis as above). It computes |Norm(alpha)|=M, checks two invariance predicates agree (alpha^2/Norm(alpha) integral, versus M/gcd(a,b)^2 dividing rad(Delta)), and tests 1,306,332 instances of the packing inequality at v=2..10 on the 145,148 non-invariant elements. The second predicate follows because primitive alpha/g cannot have inert factors or both primes over a split prime in its ideal, and each ramified exponent is at most one. Therefore its ideal is invariant exactly when its norm is a squarefree divisor of Delta. The comparison uses the exact algebraic inequality 4^v M^floor(v^2/2) epsilon^2>=Delta^v with epsilon=(trace+sqrt(trace^2-4 sigma))/2, comparing after isolation and squaring of a nonnegative radical. This is a finite diagnostic (the fundamental unit calculation uses CF), not independent proof of the general inequality. The no-invariance counterexample D=142 is checked separately. The general inequality still awaits independent hostile-referee review.

## Scope and next steps

The class-relation criterion is a change of obstruction, not a resolution: there is no proof here that the factorial fields always possess sufficiently short non-invariant principal relations. The class-number lower bound of A9.30 and the local splitting frequencies of A9.26 cannot imply that premise. Nor can one use small ramified ideals, as the explicit counterexample shows. The exact sharpness models expose the limitation of the one-ideal height inequalities. The local-depth result gives additional restrictions directly on cofactor valuations without treating prime values as random. A strong next direction is a method constructing short split-ideal relations or a certified regulator lower bound growing superlinearly specifically on the factorial sequence; generic distribution results require a transfer theorem. Finite threshold scans support but do not prove that tail hypothesis.

The remote A9 head and main were inspected; main's A6.37--39 on local scalar orders and class-number plateaus concerns conductor growth at Brown indices, not this non-invariant principal ideal bound. The previous branch results and statuses were preserved. The local container has no authenticated Git access (DNS failure), pinned Lean toolchain, parent workspace rules, or subagent facility. Repository AGENTS.md and research evidence rules were available from the connector. The written proofs remain heuristic. The original continuation did not run the full project checks or obtain an independent review. The later project audit verified the scalar declaration in A9.37. The exact scripts ran in the container; published Git blobs were matched to the local git hash-object results, and the registry and generated roots/index were rendered after verifying exact agreement with the previous versions. Publication uses the existing A9 branch with an expected-head lease; no merge or main write.
