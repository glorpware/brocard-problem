# A9 continuation: local squareclasses, Eisenstein kernels and class numbers

Continuation from 5772310ed09848864048efe367df44e901d8b32c, 2026-12-09. The standing conditional hypothesis is ordinary integer abc (Brocard.AbcBound); A9.25--A9.29 are unconditional. No claim of priority. The new written arguments are self-checked, not independently hostile-refereed; they remain heuristic under the repository's evidence convention. The two finite scans are computed. Lean checks the finite arithmetic certificate in A9.31.

Write n!=D_n Y_n^2 with D_n squarefree, including D_0=D_1=1. The original Brocard equation is a special case of the positive square-cofactor equation n!=s^2(x^2-1), s>=1, x>=2. A9.22 excludes sufficiently large admissible kernels D_n congruent to 5 modulo 8 that are not Eisenstein. The present continuation quantifies the set on which that obstruction is relevant, develops a complete finite test of Eisenstein status, and transfers the abc height bound to the class number.

### A9.25 Uniform square-root discrepancy for factorial squareclasses at 2

Plain statement: Put E(n)=v_2(n!) mod 2 and U(n)=(n!/2^v_2(n!)) mod 8 in {1,3,5,7}. For every nonnegative integer A, positive integer H and target (e,u), with e in {0,1}, u in {1,3,5,7},

    |#{A<=n<A+H : (E(n),U(n))=(e,u)} - H/8| <= 12 sqrt(H).

In particular D_n=5 mod8 has natural density 1/8, with the same bound on every translated interval. The order sqrt(H) is sharp for this specific residue: for every integer j>=0, at H=2^(7+24j),

    #{0<=n<H : D_n=5 mod8} = H/8 + 4*4096^j.

These assertions require no abc, no statistical assumption about factorials and no assumption concerning Eisenstein discriminants.

Proof idea: Use binary digits to express the squareclass as a finite group-valued recurrence; finite Fourier analysis gives seven four-dimensional signed transition matrices. An exact period up to scaling proves the square-root bound at every aligned binary block. A dyadic covering gives uniform translated-interval control.

**1. Recurrence and squareclasses.** Separating the even factors in (2m+r)!, r in {0,1}, yields

    E(2m+r)=E(m)+m mod2,
    U(2m+r)=U(m) O((2m+r) mod8) mod8,
    O=(1,1,1,3,3,7,7,1).

Here O(j) is the product of odd integers up to j modulo8. Each block of eight contributes 1*3*5*7=1 mod8, so the formula is exact. Both recurrences start at (E(0),U(0))=(0,1). If D_n=2^E d with d odd, stripping all factors of 2 from n!=D_n Y_n^2 shows d=U mod8 because an odd square is 1 mod8. Hence E=0,U=5 is equivalent to D_n=5 mod8. For E=1, D_n mod16 equals 2U. These are exactly the eight Q_2 squareclasses, represented by 1,3,5,7,2,6,10,14.

**2. Fourier recursion.** The group is (Z/2Z) times (Z/8Z)^*. Its eight characters are indexed by bits a,b,c:

    chi(e,u)=(-1)^(a*e + b*[u=3 mod4] + c*[u in {3,5}]).

The two bracket functions are the usual independent quadratic characters on odd residues. For each character, define a linear operator M on four-component integer vectors, indexed by z in {0,1,2,3}:

    (M v)_z = sum_{r=0,1} chi(z mod2,O(2z+r)) v_{(2z+r) mod4}.

Put V_0=(1,1,1,1), V_(t+1)=M V_t. For any prefix m, summing the character over all t-bit suffixes gives exactly

    sum_{m*2^t<=n<(m+1)*2^t} chi(E(n),U(n))
        = chi(E(m),U(m)) V_t(m mod4).

Induction on t proves this identity: the first appended bit multiplies the character by the displayed sign and replaces the prefix residue by (2z+r) mod4. The trivial character has sum 2^t.

**3. Exact finite certificate.** The following table gives the two signs at each row z=0,1,2,3, in order r=0,1, and the vectors at t=4 and t=7. A plus or minus denotes +1 or -1.

| abc | z=0 | z=1 | z=2 | z=3 | V4 | V7 |
| --- | --- | --- | --- | --- | --- | --- |
| 001 | ++ | +- | -+ | ++ | (-4,-4,-4,-4) | (0,16,16,0) |
| 010 | ++ | +- | -- | -+ | (-4,-4,4,4) | (0,16,0,-16) |
| 011 | ++ | ++ | +- | -+ | (4,4,4,-4) | (0,0,16,-16) |
| 100 | ++ | -- | ++ | -- | (0,0,0,0) | (0,0,0,0) |
| 101 | ++ | -+ | -+ | -- | (4,4,4,4) | (0,16,-16,0) |
| 110 | ++ | -+ | -- | +- | (4,4,-4,-4) | (16,0,-16,0) |
| 111 | ++ | -- | +- | +- | (-4,-4,4,-4) | (-16,16,0,0) |

The two exact implementations in local_squareclasses.py (successive four-vector operations and explicit integer matrix multiplication) agree for all seven nontrivial characters through t=28. They verify the finite statements

    V_28=4096 V_4,
    V_t(z)^2 <= 4*2^t for 0<=t<28 and every z.

The finite assertions and their exact recurrence are checked in Lean in A9.31. Applying M repeatedly to the first equality gives V_(t+24)=4096 V_t for every t>=4. Since 4096^2=2^24, the second inequality holds for all t>=0 by induction/reduction of t by24. Thus the magnitude of every nontrivial character sum on a dyadic block of length h is at most 2 sqrt(h).

Fourier inversion on the eight-element group bounds each class-count discrepancy on an aligned block by (7/4)sqrt(h). A finite interval of H integers is a disjoint union of maximal contained aligned dyadic blocks, at most two per length: a maximal block has a parent not contained in the interval and must lie next to one of the two endpoints of the unfilled region at that scale. Summing the geometric series bounds the total discrepancy by

    (7/4)*2 sqrt(H)/(1-1/sqrt(2)) = (7/2)(2+sqrt(2)) sqrt(H) <12 sqrt(H).

This estimate depends only on H, not A. At prefix 0 and t=7 the seven signed V7(0) values for target (0,5) have sum32 (the entries 110 and 111 supply 16 each). Fourier inversion gives discrepancy4. The 24-step scaling proves the displayed exact subsequence, which in particular rules out o(sqrt(H)) uniformly for this class.

Literature scope: Sobolewski, On the last nonzero digits of n! in a given base (Acta Arith.191 (2019), 173--189), Theorem 2 and Corollary 1 in arXiv:1809.06947v1 p.3, give related digit frequencies. Howe, Huffman, Kohlmeyer, Kruer, Joint distribution of factorial units and valuations in translated intervals, hexagon:2611.00310v1 (2026), Theorem 1.1 p.1, states a substantially more general joint power-saving distribution theorem. Both relevant pages were read and checked on their rendered images. Our proof above is self-contained apart from finite character orthogonality; it does not rely on either theorem or imply the multibase joint result. No priority or optimal-constant claim.

### A9.26 Explicit power saving for each fixed odd-prime squareclass

Plain statement: For a fixed odd prime p, let E_p(n)=v_p(n!) mod2 and C_p(n) be 0 or1 according as the p-free unit of n! is a quadratic residue or nonresidue mod p. For any target pair, its count in [A,A+H) is H/4+O_p(H^beta), uniformly in A, where

    beta=max(1/2, log(p-2)/log p)<1.

In particular the four local squareclasses have density 1/4; the field Q(sqrt D_n) has p ramified at density1/2, split at density1/4 and inert at density1/4. Here n>=2 for the field statement. The estimate is for each fixed p separately.

Proof idea: Wilson's theorem makes the base-p recurrence a two-state signed matrix, and one mixed-sign parity class of digits gives a strict contraction.

For n=pm+r, 0<=r<p, the p-free unit is U_p(m)*(-1)^m*r! mod p. Also E_p(n)=E_p(m)+m mod2. Put h=(p-1)/2 mod2 and f(r)=0 or1 according as r! is a residue or nonresidue. Then

    C_p(pm+r)=C_p(m)+h*m+f(r) mod2.

The prefix parity z=m mod2 changes to z+r mod2. For Fourier character (-1)^(u E+v C), u,v in {0,1}, the two-state matrix for appending a digit is

    M = diag(1,(-1)^(u+h*v)) [[P,Q],[Q,P]],
    P=sum_{0<=r<p, r even} (-1)^(v*f(r)),
    Q=sum_{0<=r<p, r odd}  (-1)^(v*f(r)).

The character sum over a p-adic aligned block of length p^t is its prefix character times the corresponding component of M^t(1,1). For (u,v)=(1,0), P=(p+1)/2,Q=(p-1)/2 and M^2=p I, M(1,1)=(p,-p). This gives magnitude at most sqrt(p)*p^(t/2).

For v=1, let r be the least positive quadratic nonresidue; r>=2 and r<p, and f(r)=1 since every smaller positive integer is a residue. Digits 0 and1 have f=0. Thus the parity class containing r contains both signs, proving |P|+|Q|<=p-2. For both values of u the operator norm on the maximum norm is bounded by p-2. The two remaining character sums have magnitude at most (p-2)^t.

Fourier inversion therefore bounds one class discrepancy on an aligned block of length h0 by (sqrt(p)+2) h0^beta/4. At most 2(p-1) maximal contained aligned p-adic blocks occur at each scale. Summing gives an explicit translated-interval error constant (sqrt(p)+2)*(p-1)/(2*(1-p^(-beta))). For odd p the valuation parity is exactly v_p(D_n), and the Legendre sign of the p-free part of D_n is C_p(n) since the remaining factor is a unit square. If p does not divide D_n, the usual quadratic-field splitting criterion gives the two unramified alternatives. This proves the statement. No independence between distinct primes is deduced from the marginal estimates. In particular neither this result nor A9.25 bounds the frequency of Eisenstein status among the D_n=5 mod8 subsequence.

### A9.27 Two exact local squareclass scans

Plain statement: Two methods agree at every index 0<=n<2^20 for each p in {2,3,5,7,11,13,17,19,23,31}. Thus 10,485,760 local states were compared. The full class-count vectors and hashes of the full ordered states are committed. At p=2 the counts in order (e,u)=(0,1),(0,3),(0,5),(0,7),(1,1),(1,3),(1,5),(1,7) are

    131072,131072,131072,131072,130560,131584,131072,131072.

The exact finite Fourier certificate of A9.25 was checked by both vector iteration and matrix multiplication; all aligned blocks of lengths 1,2,...,2^14 in that binary prefix were also checked against the derived block discrepancy inequality.

Proof idea: Method A strips p-powers from each successive integer factor and multiplies the surviving unit modulo8 or p, using a residue set to determine the odd-prime quadratic character. Method B uses the quotient-and-digit recurrence from A9.25--26 with Euler's criterion for the odd-prime digit factorial character. Complete byte arrays agree, not merely counts; the SHA256 hashes encode the ordered squareclass sequence for each prime. Both are exact integer procedures. The finite output is not used as extrapolation beyond its stated range. Python 3.13.5, standard library only; see docs/evidence/A9-local-squareclasses/README.md.

### A9.28 Exact Eisenstein test without large Pell coordinates

Plain statement: For a positive squarefree D=5 mod8, both of the following complete tests decide whether D is Eisenstein (no odd A,B solve A^2-D B^2=4). They require continued quotients and at most one bit of convergent-denominator information, rather than constructing the possibly enormous coordinates of the fundamental unit.

Method A uses the continued fraction of sqrt(D). For D>=21, stop at the first positive norm 4 or positive norm 1 of a convergent: norm 4 means non-Eisenstein, norm1 means Eisenstein. Handle D=5,13 by the odd norm-four witnesses (3,1),(11,3).

Method B uses the continued fraction of omega=(1+sqrt(D))/2. The first positive norm-one convergent error produces the fundamental positive norm-one unit; D is Eisenstein exactly when its convergent denominator is even. A bounded implementation returning before either stopping condition is inconclusive.

Proof idea: The norm of a convergent error of a quadratic irrational is just a signed ratio of complete-quotient denominators. Legendre's criterion guarantees that both tests find the relevant minimal units.

**Norm identity.** For initial quadratic irrational alpha_0=(P_0+sqrt(D))/Q_0 with Q_0>0, take P_0=0,Q_0=1 or P_0=1,Q_0=2. Put

    a_i=floor(alpha_i), P_(i+1)=a_i Q_i-P_i,
    Q_(i+1)=(D-P_(i+1)^2)/Q_i,
    alpha_(i+1)=1/(alpha_i-a_i).

These are exact integer recurrences: the denominators are positive and divide D-P_i^2; a_i=(P_i+isqrt(D))//Q_i. If H_i/K_i is the i-th convergent (starting i=0), the recurrence for convergent errors gives

    H_i-K_i alpha_0=(-1)^(i+1)/(alpha_1...alpha_(i+1)).

For i=0 this is a_0-alpha_0; the induction uses the two-term convergent recurrence and alpha_i-a_i=1/alpha_(i+1). Norm(alpha_j)=-Q_(j-1)/Q_j for j>=1 by the quotient recurrence. Multiplication telescopes, so

    Norm(H_i-K_i alpha_0)=(-1)^(i+1) Q_(i+1)/Q_0.

Only odd i can give positive norms in either test.

**Method A.** Every positive integral norm-one Pell point x,y has coprime coordinates and satisfies |x/y-sqrt(D)|<1/(2y^2). An odd positive norm-four point A,B has gcd(A,B)=1 (a common divisor would have square dividing4 and the coordinates are odd). Its approximation error is 4/[B^2(A/B+sqrt(D))]<2/[sqrt(D) B^2]<1/(2B^2) for D>16. Both are convergents by Legendre's criterion. Conversely a positive norm-four convergent has coprime coordinates, and since D is odd, both coordinates must have the same parity; even-even is impossible. If any odd norm-four point exists, the maximal-order positive norm-one generator eta=(A+B sqrt(D))/2 lies outside the integer order and its reduction mod2 has order3 (A9.22, or Breuer--Punch Lemma1.1). The first positive integer-coordinate Pell unit is eta^3, with denominator B*(A^2-1)/2>B. Thus its preceding odd norm-four convergent must be found before the first norm-one convergent (positive norm convergents have strictly increasing denominators). If no such point exists the first positive norm-one convergent occurs by Pell's theorem. The exceptional smaller squarefree D=5,13 have the stated witnesses. The norm identity gives the precise tests Q_(i+1)=4 or1 at odd i.

**Method B.** A positive maximal-order norm-one unit eta=(A+B sqrt(D))/2>1 with B>0 has A,B integers of equal parity. Set H=(A+B)/2, K=B. Then

    H-K omega=eta^(-1), H-K omega'=eta,

where omega'=(1-sqrt(D))/2. Therefore Norm(H-K omega)=1 and gcd(H,K)=1. Also |H/K-omega|=1/(eta B)<1/(sqrt(D) B^2)<1/(2B^2), since eta>B sqrt(D), D>=5. Legendre's criterion gives a convergent. Conversely a positive norm-one convergent with K>0 gives eta=H-K omega'>1. Thus the first positive norm-one convergent finds the least B, equivalently the fundamental positive norm-one unit. It is an integer-coordinate unit exactly when B is even; any odd norm-four unit exists iff the generator lies outside the integer order. In the omega continued fraction the norm-one test is Q_(i+1)=2 at odd i. Track only K_i mod2 by K_i=a_i K_(i-1)+K_(i-2), with K_(-2)=1,K_(-1)=0. This proves completeness without assuming numerical sizes of Pell units.

The two implementations use different quadratic irrationals and different stopping conditions, but share the general continued-fraction completeness theorem and norm identity. Legendre's criterion is the same classical input as A9.18 (pinned Mathlib Real.exists_rat_eq_convergent). The maximal-order equivalence is in Breuer and Punch, Quadratic Units and Cubic Fields, Lemma1.1, arXiv:2507.06579v2 p.1, reread on the rendered page; the positive norm-one group argument is given above.

### A9.29 Dual Eisenstein classification of factorial kernels through 85

Plain statement: Among 2<=n<=85, exactly eleven indices have D_n=5 mod8. Exactly n=37,41 are Eisenstein, and the other nine (6,11,20,30,40,47,69,80,81) are not. There are ten distinct kernels, since D_80=D_81. Both methods in A9.28 complete and agree at each eligible index. At a cap of 2,000,000 continued-quotient steps per method, a separate trial to n=150 leaves exactly ten eligible indices unresolved by both (86,90,93,103,106,108,115,117,126,133); they are not classified.

Proof idea: Independently compute D_n by incremental trial-factor parity updates and Legendre valuations, then apply the two complete continued-quotient tests of A9.28. The norm identity and completeness proof explain why a stopping condition certifies the status. The two methods processed 3,806,142 and 3,804,420 quotient steps respectively over the completed prefix. All integer arithmetic, no floating-point log or approximate period calculation. The two full output tables record D_n, both classifications, and both step counts. The larger trial is diagnostic, not a completed classification beyond 85. This does not assert any density of Eisenstein kernels along factorial indices, or any new unrestricted Brown search beyond A9.18.

### A9.30 Class-number transfer of the abc height bound

Plain statement: Assume Brocard.AbcBound. For n>=2 let Delta_n be the discriminant of K_n=Q(sqrt D_n), h_n its ordinary ideal class number, eps_n>1 its fundamental unit (norm either sign), L_n=L(1,chi_Delta_n)>0 its quadratic Dirichlet L-value, and R_n=rad(n!). Fix any eps>0 and a corresponding abc constant K>=1. If n admits a square-cofactor representation with integer-coordinate Pell index k>=1, then

    h_n > k*sqrt(Delta_n)*L_n / (2*(log(4K)+(1+eps)*log R_n)).

Thus violation of this inequality for k=1 is a sufficient conditional exclusion of all positive cofactors. Along any unbounded sequence of such representations, the normalized quantity T_n=n*h_n/(sqrt(Delta_n)*L_n) satisfies

    k/2 - o(1) <= T_n <= 1/log 2 + o(1),

where the lower bound is interpreted uniformly after A9.16 gives k<=2, and

    log h_n/n -> (log 2)/2.

Equivalently h_n=Delta_n^(1/2+o(1)) on any such sequence. No lower bound on h_n of this size is asserted for all n; the limits concern only hypothetical admissible sequences.

Proof idea: Use A9.16's abc height bound and the analytic class number formula, then Siegel's lower bound and the squarefree-kernel asymptotic of A9.12.

Indeed the admissible integer-coordinate unit is alpha^k=x+y sqrt(D_n). Its size is less than 2(x+1)<4K R_n^(1+eps). Since the positive integer-coordinate norm-one generator alpha is a positive integral power of eps_n, k log eps_n <= log(alpha^k) < log(4K)+(1+eps)*log R_n. The ordinary real quadratic class number formula is h_n log eps_n = sqrt(Delta_n)*L_n/2. Substitution proves the strict inequality. This formula is for the ordinary (not narrow) class number and the fundamental unit without a norm-sign restriction; see Bernardini, Upper bounds on class numbers of real quadratic fields, Monatshefte fuer Mathematik 210 (2026), 371--392, equation(1), https://doi.org/10.1007/s00605-026-02202-5 (HTML equation read).

For the upper bound on T_n, write eps_n=(a+b sqrt D_n)/2 with b>=1 and integer a,b, valid also if the ring of integers is Z[sqrt D_n]. If its norm is positive, eps_n>sqrt D_n; if negative, eps_n+1/eps_n=b sqrt D_n gives eps_n>sqrt D_n-1. Thus log eps_n >= (1/2)log D_n+o(1) as D_n grows. Since log D_n~n log2 by A9.12, this gives T_n=n/(2 log eps_n)<=1/log2+o(1). The lower bound follows from the strict inequality and log R_n~n, taking n to infinity for a fixed eps, then letting eps decrease. A single cutoff for each desired error works for both k=1,2; no uniform numerical K_eps is assumed.

The class-number size follows from Siegel's theorem L_n >= C(delta)*Delta_n^(-delta) for every fixed delta>0 (ineffective constant; Ian Petrow, Introduction to Analytic Number Theory, Theorem10.3 p.77, https://www.homepages.ucl.ac.uk/~ucahpet/IANTnotes2018.pdf, statement and rendered page read). On admissible indices log eps_n=O(n), hence h_n >>_delta Delta_n^(1/2-delta)/n. For the opposite bound L_n=O(log Delta_n) follows by summing the first Delta_n terms of the Dirichlet series and applying partial summation to its bounded-periodic tail (partial sums bounded by Delta_n since the nonprincipal character has zero sum over a period). Combine with log eps_n >= (1/2)log D_n+o(1). Since Delta_n is D_n or4D_n and log D_n~n log2, letting delta decrease proves the stated limit. No GRH is used.

**Maximal-order and cubic-field interpretation.** If alpha=eps_n^j (j positive integer), the same comparison actually yields k*j<=2 eventually, since (k*j) log eps_n <= log(4K)+(1+eps)*log R_n and 2/log2<3. Negative norm is impossible for all sufficiently large factorial kernels: the fixed-modulus PNT supplies a prime p=3 mod4 in (n/2,n], hence p|D_n, and norm -1 in either order would force -1 to be a square modulo p. Thus j=1 for every sufficiently large admissible kernel: otherwise j=3 in the D_n=5 mod8 non-Eisenstein case by the reduction of units modulo2, while for other D there is no odd norm-four point (mod8 or the integral basis). In particular A9.22 is recovered, and the admissible fundamental Pell regulator equals the field regulator in this tail.

For D_n=5 mod8, A9.22 together with Breuer--Punch Lemma1.1 gives the necessary class-number identity h(Z[sqrt D_n])=3h(O_K). If additionally 3 does not divide h_n, the exact sequence with kernel of order3 splits (finite abelian groups of coprime orders), and their Proposition2.1 gives exactly one isomorphism class of real cubic fields of discriminant 4D_n. Without the coprimality assumption the extension need not split. This is a further necessary structure, not a proof of an abundance of such cubic fields in the factorial sequence. Their conjectured density over all squarefree discriminants cannot be transferred to this exponentially sparse sequence.

### A9.31 Finite binary Fourier period and norm certificate

Plain statement: For the seven four-component signed recurrences in A9.25, the vectors satisfy V_28=4096 V_4, every component of V_t for 0<=t<28 has square at most 4*2^t, and the signed sum of the seven first components at t=7 for target (0,5) is32.

Proof idea: Exact integer vector recursion with the seven sign tables. The Lean statement encodes only this finite calculation, not the factorial recurrences or interval-covering arguments. Lean: Brocard.Packing.binary_fourier_certificate in Brocard/Arithmetic/BinarySquareclassCertificate.lean. The declaration passed the pinned project build and axiom audit. Python evidence is the independent direct-vector and matrix check in A9.27.

## Verification and next steps

The two exact scripts and all three completed output files are recorded in docs/evidence/A9-local-squareclasses. Their Git blob hashes were checked against the locally executed files. The claim registry, generated index and Lean import/audit roots are updated using a renderer that first reproduces the previous branch files exactly. No claim promotion from heuristic to derived or formalized is justified on the basis of the finite certificate alone. Independent review of the written arguments remains outstanding.

The parent workspace instruction files, local authenticated Git checkout, subagent facility and pinned Lean environment were unavailable in this continuation. The repository's AGENTS.md, research guide, evidence checks and relevant main-branch A11 digest were inspected; A11 studies correlations across dyadic factorial indices rather than these local squareclasses. The original continuation did not run the full project checks or obtain an independent hostile-referee review. Publication uses the connector and expected-head lease on the existing A9 branch; no main write or merge.

The principal open problem remains eventual nondivisibility of the fundamental Pell denominator into Y_n, or a sufficiently strong regulator/class-number bound along the factorial-kernel sequence. This run makes the 2-adic subpopulation quantitative and gives an exact algorithm for the maximal-order obstruction, but does not solve its density, the unrestricted cofactor problem, or Brocard's conjecture. A practical next step is to use infrastructure algorithms (Breuer--Punch's computational approach) to classify much larger factorial kernels, while seeking a proof that the regulators on the factorial sequence exceed the abc height threshold. The two continued-quotient scans already expose the cost of full-period certification; an unresolved step cap is not evidence of a particular status.
