# R3.44–R3.50 — Scale-free and mass-weighted interval certificates

Continuation of [R3.40–R3.43](R-binary-interval-certificates.md), 2026-12-10.
Parent: 5bbbeebe6d03cb5dc6155f890573eddd87a8224b. Original branch base: fbbc55d9492c906d889f8704c818c675826cd9e4. Main is not modified.

The main progress is a conditional uniform separation theorem for a weighted version of the CRT lattice, not just another finite search. The finite computations are exact; the new written proofs are classified heuristic pending a separate hostile referee. The theorem R3.48 assumes ordinary integer abc, not E1.43. No claim is made about an effective cutoff or an efficient uniform discovery algorithm.

## Notation

Take a common factorial-prefix modulus M(s,y) at the first index s, with pairwise coprime blocks q_0,...,q_d as in R3.40, including the block 2^(v_2(s!)-2). Reserve one block as anchor (the 2-block unless specified). Write M=prod q_i, H=H_t=max{a>=0:4a(a+1)<=t!}, Q=H+1. Assume Q<M. For each nonanchor block set e_i=(M/q_i)((M/q_i)^(-1) mod q_i). A positive solution of M|a(a+1), a<=H, gives x=-a or a+1, chosen to be zero modulo the anchor. Consequently x=sum b_i e_i-kM, with b_i in {0,1}, not all zero, k an integer, and -H<=x<=Q, x!=0. A test excluding these assignments excludes the entire interval [s,t]. No primality or smoothness of the remaining factors of a(a+1) is required.

## R3.44 — Matrix-free signed CRT multiplier

For any nonzero integer c, let R_i=c e_i mod M (canonical nonnegative residues), m=min R_i, A=sum R_i, U=|c|(H+1_{c>0}), D=|c|(H+1_{c<0}). Then -D<=cx<=U. If m>U and A+D<M, every nonempty binary sum S=sum b_i R_i has 0<S-cx<M. But S-cx is a multiple of M, an impossibility. This uses no invertibility of c. The exact height threshold for this sufficient test is

$$
h_c=\min\left(\left\lfloor\frac{m-1}{|c|}\right\rfloor-1_{c>0},\left\lfloor\frac{M-A-1}{|c|}\right\rfloor-1_{c<0}\right).
$$

When 0<=h_c and h_c+1<M, accept an interval iff t!<4(h_c+1)(h_c+2). The bound is strict and includes the case H=h_c. Verification needs only one multiplier, the prefix parameters and O(d) arithmetic operations in addition to block construction, CRT inverses and factorial/bit arithmetic. It is not a bound polynomial in the binary encoding length of s.

**Peeling generalization.** Restrict A to the still-possible bits. If A+D<M and some R_i>U, then U<M as R_i<M, hence -M<S-cx<M. Divisibility forces S=cx, so every bit with R_i>U is zero. Repeat with other multipliers. Every nontrivial initial step requires |c|H<M. Failure to find a step is not a root witness. This criterion is sufficient, not complete.

## R3.45 — Exact finite multiplier results and a limitation

The multiplier -633 for M(50,17) excludes 50–65; its own maximum endpoint is 65. At endpoint 66, scanning every possible initial multiplier with 1<=|c|<=1238 and both signs, for all seven possible anchor blocks, yields no first positive-residue peeling step. The two independent arithmetic paths (integer residues and rational normalized CRT fractions) agree on 2476 signed multipliers and all anchor choices. Thus neither this single-multiplier scheme nor this positive-peeling scheme can reach 66 for this prefix, even with arbitrary anchor; the previously committed signed-support test does reach 66.

For M(100001,599), a single 1948-bit multiplier excludes **100001–110064 inclusive**, 10064 indices, extending the internally checked R3.23 endpoint by 64. 110064 is the exact endpoint of this multiplier test, not necessarily of this modulus. The old 85070-byte basis file can be replaced for this verification by one integer (244 binary magnitude bytes) and parameters. The full multiplier is in [the certificate data](../docs/data/r3-deep-certificates.json). No lattice or assignment-mask enumeration is required to verify it. Both arithmetic paths reject endpoint 110065 for this multiplier.

Discovery (not verification) used the original R3.23 basis B, T=2^1962, dimension k=d+1=109. Obtain the last row r of T B^(-1) by fraction-free elimination; check r B=T times the last coordinate row exactly. For j=1,...,9 put a_l=round(-j sum_{i<k} B_{li}/(10d)), ties away from zero. Test the nonzero multipliers +/- sum_l r_l a_l, choosing the one with greatest h_c. There were 18 candidates. This is a deterministic finite search over combinations of basis rows, not a general multiplier discovery theorem. The old scaled_inverse in scripts/arithmetic/prefix_lattice_dual.py returns the inverse in columns, so r is recovered as the last entry of each column. The magnitude of the accepted integer and all verification inputs are stored, not just a reported endpoint.

The primary and separate rational verifier agree on exact height, and on rejection of a zero multiplier, malformed anchor, and the next endpoint for both positive examples. All eligible initial multipliers/anchors/signs for known solutions 4,5,7 fail the certificate, as they must. Recorded times: small example 0.000041 s and 0.000117 s; large example 3.876 s and 4.703 s, respectively, including arithmetic in-process. The corresponding maximal height bit lengths are 151 and 842285. This is a stronger internal interval certificate, not an extension of the published global computational exclusion range or a Lean-verified result.

## R3.46 — Exact scale-free signed forms and rank-deficient certificates

For integer h_i,c define f(b,k)=sum h_i b_i-c k. Then

$$
M f(b,k)=\sum_i b_i(Mh_i-ce_i)+cx.
$$

Set A_i=Mh_i-ce_i and bound this expression by

$$
\ell=\sum_i\min(0,A_i)+\min(-cH,cQ),\qquad
u=\sum_i\max(0,A_i)+\max(-cH,cQ).
$$

If -M<ell and u<M, integrality forces f=0. This test is independent of the rounding scale or a basis; pool any such forms, including forms discovered from different scales. Full rational rank d+1 suffices for exclusion.

Connection to R3.40: for any signed-test column (c_1,...,c_d,c_z) of C=T B^(-1), set c=c_z and h_i=(c_i+c_z w_i)/T. These are integers since the standard row basis spans the same lattice as B. The resulting forms on (b,k) constitute a full-rank unimodular system if all columns pass; the exact support bounds above are precisely the R3.40 signed bounds after dividing their numerators by T. Conversely this certificate does not require the forms to come from a single reduced basis.

A successful single multiplier also gives d+1 independent scale-free forms: take h_i=floor(c e_i/M), so A_i=-R_i, and add 1 to one h_i at a time. Both original and modified forms satisfy the strict inequalities by m>U, A+D<M (the modified upper bound is at most M-R_i+U; its lower bound only increases). Their differences are the coordinate forms; c!=0 gives full rank.

Rank d suffices in another way. Supply a nonzero integer vector w in the common kernel and prove rank>=d, for example by elimination modulo a prime. The kernel is exactly the rational line spanned by w. If every bit coordinate of w is zero, no admissible candidate exists. Otherwise choose a nonzero bit coordinate w_i. For a nonzero binary assignment on this line that coordinate must equal 1, so the only possible point is w/w_i. Reject if some other bit coordinate is not 0 or w_i, or the last coordinate is not divisible by w_i. Otherwise reconstruct x exactly and reject if x is zero or outside [-H,Q]. No enumeration is involved in this ray check.

More generally, any nonzero valid form must have c!=0 (if c=0, strict support forces all h_i=0). Thus projection of the common kernel to the bit coordinates is injective when there is a nonzero form. For rank deficiency r one can select r independent bit coordinates and reconstruct at most 2^r candidates; this is parameterized enumeration, not a polynomial bound for arbitrary deficiency.

## R3.47 — Complete finite signed-form census and kernel ray

For M(24,23)=155112100433309859840000, H_36=304956278337527106513 and the 2-block anchor, every nonzero valid form up to overall sign has 1<=c<=508: setting all b=0 in the support box implies cQ<M. Each h_i must be floor or ceil of c e_i/M, by the one-hot bit and x=0 bounds. Two exact searches (pruned depth-first construction and direct binary rounding-choice enumeration) agree on the complete 19 forms for all 508 multipliers. All have rank 8 in dimension 9: the stored eight rows have rank 8 modulo 101, and every valid form is orthogonal to the common nonzero vector

$$
w=(1,0,0,1,1,1,1,1,4).
$$

The unique possible nonzero binary point reconstructs x=395267900709928960000>Q. A separate direct enumeration of all 512 unitary splits finds least positive root x-1=395267900709928959999. Endpoint 37 is rejected by the ray certificate. A corrupt kernel is also rejected. Thus [24,36] is certified by an eight-row rank-deficient proof although no full-rank system of strict scale-free signed forms exists for these parameters, regardless of rounding scale/basis. This is not a limitation theorem about other anchors, the old coarse box, or other moduli. Ray check 0.000158 s in the recorded run; exhaustive form census and split oracle are validation only.

## R3.48 — Ordinary abc gives uniform weighted shortest-vector separation

**Statement (conditional on ordinary integer abc).** Fix real 1<beta<2 and beta/2<alpha<1, and positive fixed comparison constants for y comparable to s^alpha. For integers s<=t<=beta s and such cutoffs y, use the maximal admissible power of two T with TQ<=M. Let w_i=round(Te_i/M), with the original nearest-integer rounding. Consider the lattice of arbitrary integer vectors

$$
\Lambda=\lbrace(u,z)\in\mathbb Z^{d+1}:z\equiv\sum_i u_iw_i\pmod T\rbrace.
$$

Set ell_i=bit_length(q_i), W=sum_{i=0}^d ell_i, L=1+floor(d/2), and

$$
\mathcal N(u,z)=L^2\sum_{i=1}^d \ell_i u_i^2+Wz^2.
$$

Then, uniformly over these endpoint and cutoff choices,

$$
\frac{\min_{v\in\Lambda\setminus\lbrace0\rbrace}\mathcal N(v)}{WL^2}\longrightarrow+\infty \quad(s\to\infty).
$$

In particular the entire weighted candidate ellipsoid eventually contains no nonzero vector. Every binary assignment has N<=2WL^2 by R3.40, regardless of the scale at which the basis was discovered. The uniform theorem requires the maximal admissible T (or an appropriately controlled comparable T).

**Proof.** Fix K>0. Suppose a nonzero lattice vector satisfies N<=KWL^2. Then sum ell_i u_i^2<=KW, |z|<=sqrt(K)L and |u_i|<=sqrt(KW). Write k=(sum u_i w_i-z)/T, an integer, and x=sum u_i e_i-kM. We have q_0|x, q_i|x-u_i and, using |w_i-Te_i/M|<=1/2 and M/T<2Q,

$$
|x|\le 2Q(\sqrt K L+(d/2)\sqrt{KW}).
$$

The size estimates of R3.20/R3.24 (Legendre valuations and weighted Mertens) imply log M=(alpha+o(1))s log s uniformly for the specified cutoffs. Also W log 2=log M+O(d+1), log Q<=(beta/2+o(1))s log s, d<=y=O(s^alpha), log rad(M)<=y log y=o(s log s). These prove existence of maximal T>=2 for large s and log max(1,|x|)<=(beta/2+o(1))s log s.

For fixed integer R>=1 the bad coordinates |u_i|>R have total bit mass <=KW/(R+1)^2. Let M_G be the product of the remaining blocks including anchor. Since log q_i<=ell_i log 2,

$$
\log(M_G/\operatorname{rad}M_G)\ge
[\alpha(1-K/(R+1)^2)+o(1)]s\log s.
$$

If x is an integer in [-R,R], q_0>R eventually forces x=0. Every block q_i is at least 2^(floor(s/y)-2), eventually greater than sqrt(KW) since alpha<1. Then each u_i=0 by divisibility and its size bound. The equations for x and z force k=z=0, contradiction.

Otherwise P_R(X)=prod_{j=-R}^R(X-j) is a fixed squarefree polynomial with P_R(x)!=0, and M_G divides P_R(x) by the CRT constraints. Hence M_G/rad M_G divides |P_R(x)|/rad |P_R(x)|. Use Granville, *ABC Allows Us to Count Squarefrees*, IMRN 1998(19), 991–1009, Corollary 1 p.995 (Theorem 5 p.994), DOI 10.1155/S1073792898000592, [author PDF](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf#page=5). Under ordinary abc, the radical of a nonzero value of a fixed squarefree polynomial of degree D is bounded below by a positive constant times |x|^(D-1-epsilon) for each fixed epsilon>0. (Apply to |x| if x is negative, using P_R(-x)=-P_R(x).) Thus

$$
\log(M_G/\operatorname{rad}M_G)\le (1+\varepsilon)\log|x|+O_{R,\varepsilon}(1).
$$

Choose R sufficiently large and epsilon sufficiently small, both fixed before s tends to infinity, so that alpha(1-K/(R+1)^2)>(1+epsilon)beta/2. This is possible by alpha>beta/2. The two logarithmic inequalities contradict one another uniformly for large s. Since K is arbitrary, the ratio tends to infinity.

For the existing 11/10 recurrence and exponent 3/5, take K=2, R=5, epsilon=1/50: the margin is 17/3000>0. This proves eventual exclusion of arbitrary integer vectors in the weighted candidate region, a stronger geometric assertion than the eventual absence of binary roots from R3.24. It does not show that the original unweighted lattice has this property.

**Limitations.** Granville's constant depends on the fixed polynomial and epsilon. The proof does not give a numerical onset, a bound for K growing with dimension, or an approximation-factor guarantee for LLL/BKZ. The actual weighted shortest-vector minimum can exceed the candidate budget while an available Gram certificate fails. A new effective number-theoretic input or sharper reduction bound would be needed for uniform efficiently discoverable certificates. No new explicit abc constant or conjectural E1.43 application is claimed.

## R3.49 — Strict finite weighted-versus-Euclidean separation

For the weighted diagonal matrix D=diag(L^2 ell_1,...,L^2 ell_d,W), set G=B D B^T for the integer row basis. Verify lattice membership and det G=T^2 prod D_ii (full covolume). Each ratio of successive leading Gram determinants is a squared Gram–Schmidt length for this metric. Their minimum bounds the norm of every nonzero lattice vector: use the last nonzero integer coefficient in the row basis and orthogonal projection. The strict comparison with 2WL^2 supplies a finite unconditional certificate.

For M(32,19), interval 32–41, T=2^20 maximal, d=7, L=4, W=107. The budget is 3424. Exact lower bound from both fraction-free Gram elimination and direct rational Gram–Schmidt:

$$
\min \Vert b_i^\ast\Vert_D^2=17396544/4667>3424.
$$

Yet (2,0,2,0,2,0,1,3) is a nonbinary lattice row of old Euclidean squared norm 22<=23, the old candidate budget. The weight change, not just a better basis, therefore matters. A separate direct bounded-integer-coordinate oracle enumerated 320160 nodes and 267633 leaves, checking the last coordinate by modular arithmetic, and found only zero in the weighted ellipsoid. Singular and modified-residual matrices were rejected. Recorded time including oracle 0.1074 s. Basis discovery used SymPy LLL with columns scaled by ceiling square roots of the diagonal weights; the verification uses only standard-library exact arithmetic. The saved proof object is the matrix, not the oracle transcript. The prototype control program runs the small exhaustive oracle in addition to checking the matrix; it is not a general nonenumerating production verifier. The matrix phase itself requires polynomially many arithmetic operations in dimension.

### R3.50 Weighted mass bound for large coordinates

**Plain statement:** Suppose each selected natural-number coordinate has magnitude at least $r$. Its total weighted square mass is at least $r^2$ times the sum of its nonnegative weights.

**Proof idea:** Squaring preserves the lower bound on each coordinate. Multiplication by its weight preserves the inequality. Sum these inequalities over the selected coordinates.

**Lean:** `Brocard.binary_bad_mass_budget`. [Proof source](../lean/Brocard/Arithmetic/BinaryMassBudget.lean)

## Reproduction and evidence

From the repository root:

~~~sh
python3 -I scripts/arithmetic/prefix_deep_certificates.py
~~~

Compare exact fields with [recorded output](../docs/data/r3-deep-validation.json); timings may vary. The prototype uses standard-library Python; finite controls were executed with Python 3.13. Certificate inputs, exact matrix/linear-form checks, integer and rational paths, and validation enumerations are available in [the script](../scripts/arithmetic/prefix_deep_certificates.py). The source and JSON contents used in the run match the Git blob objects 4bc741b2462eca2fcd93bf9de3ce126b283ec32a, 0fa657012305b4c331ff8bb5ce50cda4c1b61cca and 4a3eeb6dc9779c2b219e84dc878eb617ad870f96 respectively.

Prior R3.40–R3.43 evidence is unchanged. Written R3.44, R3.46 and conditional R3.48 have not had a separate hostile referee; their registry status remains heuristic. R3.45, R3.47 and R3.49 are finite computed claims, with separately implemented arithmetic methods described above. R3.50 is heuristic / unbuilt Lean draft. Native authenticated git, workspace-wide AGENTS and mathematics rules, Lean/Lake and the pinned dependency environment were unavailable. The available repository guidance was read. The full repository metadata checker, pinned lint/type checks and Lean build/axiom audit were not run in this continuation. The index and Lean import/audit metadata are updated from the registered additions using the existing rendering conventions. No status is promoted on the basis of an unrun check.

The branch now contains an explicit finite extension of the original interval, unconditional finite examples of two other strict certificate improvements, and a conditional eventual weighted-shortest-vector result. It does not settle Brocard's problem.

## Further continuation

[R3.51–R3.58](R-binary-contraction.md) proves the anchor-independent balanced-rounding criterion, derives monotone block contraction, gives a complete finite census with strict separations and limitations, and extends the internal large certificate to 110142 with one 1287-bit multiplier. It also identifies the generic LLL-gap obstruction and a direct ordinary-abc centered-ellipsoid gap. The written proofs await separate hostile review.
