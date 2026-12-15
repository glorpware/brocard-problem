# C8/C7 final handoff: layered projective packing and signed offsets

Date: 2026-12-11. Status: author-checked written proof candidates, pending independent hostile mathematical review. No abc, GRH or announced conjectural results are used. This append-only finalization retains the earlier reviewed C8/C7 records and the intermediate projective note; no new claim IDs or status promotions.

Base: research/chatgpt-brown-packing-20261210-r2 at fb4cb04c43ca25823d79d5507b01c120f4fb5070, tree e230bc8a0e63ea9475646a099119bbd8b7f104ae. Its parent 2da931ada44a7ba17aa754da9b186cd16b025e64 contains the original cubic logarithmic count. Main was 1b9187c444631a7887f18b80a284ffe490832830 at session start. The live heads and latest commit messages of the sibling counting branches r3 (4e4b8d920ebc69671c33008bf418aad49f874723), r4 (059e22bc2425b3e0a7e0e3942df4ca973af9d8e1), review2 (5c6bbe13bd2a76f18595ad8d374b1b3c29bcd778) and unsuffixed (8fd75043e968cec1a9997d425253ea92f82d19dd) were checked. In particular r3 addresses growing terminal nonresidues; this note instead uses a least nonresidue and the full prime-power depth. No comprehensive nonoverlap or priority claim.

## 1. Statements

Let F(U,V) be a fixed homogeneous integral binary form of degree d>=2, F(1,0) nonzero, s a fixed nonzero integer. Count positive indices n<=X admitting integer m,t, t>=1, with F(m,t)=s n!. If F has just one distinct projective root, the indices form a finite set even without a height bound. Otherwise let r_* denote the largest root multiplicity and define

$$
\Delta=\min(1/r_\ast,2/d)-1/d=\min(1/r_\ast-1/d,1/d)>0.
$$

For each fixed C>0 the count for t<=exp(Cn) remains O_{F,s,C}((1+log X)^3). For fixed 0<C<Delta the following strengthen the nonprimitive result of the preceding projective note:

- For t<=exp(C n log log n), n>=3, the count is X^{o(1)}.
- For t<=exp(C n log log log n), n>=16, the count is (log X)^{3+o(1)}.

These notations are upper bounds: O_{F,s,C,epsilon}(X^epsilon) and O_{F,s,C,epsilon}((1+log X)^{3+epsilon}), respectively, for each epsilon>0. They do not assert lower bounds. With primitive representations one may use Delta=1/r_*−1/d. For F(U,V)=U²−V², s=1, both growing-height thresholds are C<1/2 without requiring gcd(m,t)=1, improving the preceding sufficient nonprimitive threshold C<1/6. Endpoints and optimality are not claimed.

The separate signed-offset consequence, for each fixed epsilon>0, is

$$
\boxed{\operatorname{card}\lbrace1\le n\le X:\exists m\in\mathbb Z,\space
 |m^2-n!|\le n^{4\sqrt{\mathrm e}-\varepsilon}\rbrace
=O_\varepsilon((1+\log X)^3).}
\tag{A}
$$

This includes arbitrary signed offsets, not just squares. It completes the asymptotic character reduction envisaged in H1.18 and combines it with the moving-square count. It is not a claim that the H1.18 exponent was previously unknown.

## 2. Inherited arithmetic

Use the notation of [C8-projective-count-extension.md](C8-projective-count-extension.md). Select one representation per eligible index in an integer window [N,N+H]. If two directions m/t at indices i<j agree, then (t_j/t_i)^d=j!/i! is integral, hence the reduced denominator of t_j/t_i is 1. Erdős–Selfridge, *Illinois J. Math.* 19 (1975), 292–301, Theorem 1 ([primary PDF](https://users.renyi.hu/~p_erdos/1975-46.pdf), first page inspected), excludes a d-th power of two or more consecutive positive factors. Thus j=i+1 and a direction accounts for at most two indices. Retain one row per direction before grouping. In the primitive case t>0 determines the representation uniquely along a direction. The repeated-direction example (8,202,22), (9,606,66) in the preceding note explains the necessity of this step. For a one-root form F=c(aU+bV)^d, a prime p in (n/2,n] avoiding the fixed constants has v_p(s n!)=1, incompatible with a d-th power. These are inherited reductions.

For each rational prime p choose one extension of the valuation v_p to a splitting field of F(U,1), normalized by v_p(p)=1. Normalize the linear factors L_{p,r} to have integral coefficients with at least one unit, writing F=c_p product L_{p,r}^{m_r}, with distinct roots and sum m_r=d. Let b_p be the maximum valuation of the nonzero determinants of different normalized factors, and C_p=|v_p(c_p)|+d b_p. Then C_p>=0 and C_F=sum_p C_p log p is finite: the fixed roots, their nonzero differences and inverses, and leading coefficient are units or integral as required outside finitely many rational primes. No bad primes are discarded, and the valuations of algebraic elements can be fractional.

For a row (m_i,t_i) let g_i=gcd(|m_i|,t_i)>0, z_i=(m_i/g_i,t_i/g_i), h_i=v_p(g_i), e=v_p(N!) at the prime in question. Then F(z_i) is a nonzero integer of valuation at least e−d h_i since s is integral. Label r_i maximizes v_p(L_{p,r}(z_i)), ties settled consistently. Cramer's identities applied to z_i show that at most one linear form has valuation above b_p: two such values force both primitive coordinates times the coefficient determinant to have valuation strictly above b_p, contradicting a unit coordinate. Consequently

$$
v_p(L_{p,r_i}(z_i))\ge w_i/m_{r_i},
\qquad w_i=\max(0,e-C_p-dh_i).
\tag{1}
$$

Clipping at zero is justified by integrality. Write $D_{ij}=m_it_j-m_jt_i\ne0$ and $V=\prod_{i<j}|D_{ij}|$. Every pair has valuation at least h_i+h_j. For equal labels r the primitive determinant is an integral linear combination of the L-values after multiplication by a unit coefficient; hence

$$
v_p(D_{ij})\ge h_i+h_j+\min(w_i,w_j)/m_r .
\tag{2}
$$

This does not require the labels to be rational p-adic roots or bound the number of modular roots. Fixed F, fixed s, t>0, nonzero F values and nonzero determinants are essential.

## 3. Recovering nonprimitive mass by layers

Consider K>=1 rows in a group. At an arbitrary p<=N let H_p=sum_i h_i. For real u in (0,e] let k_r(u) count rows of label r with w_i>=u, and k(u)=sum_r k_r(u). Endpoint conventions do not affect the integral. The identity min(w_i,w_j)=integral from 0 to e of the indicator that both depths are at least u gives from (2)

$$
2v_p(V)\ge 2(K-1)H_p+
\int_0^e\left(\sum_r k_r(u)^2/m_r-\sum_r k_r(u)/m_r\right)du.
\tag{3}
$$

The first term includes **every** pair, even different labels. Weighted Cauchy gives sum k_r²/m_r>=k²/d and sum k_r/m_r<=k<=K. Use k²>=K²−2K(K−k), and

$$
\int_0^e(K-k(u))du=\sum_i(e-w_i)\le KC_p+dH_p.
$$

Then the generic prime bound is

$$
\boxed{2v_p(V)\ge eK^2/d-eK-(2C_p/d)K^2-2H_p.}
\tag{4}
$$

The quadratic common-divisor loss cancels. Only the linear loss -2H_p remains. This includes K=1 (empty product one).

## 4. Aligned depth bins

Grouping solely by a common root label can lose the gain when h_i vary. Choose a fixed integer B>=2 with gamma=Delta−1/(dB)>0, and gamma>C for either growing-height result. For each selected p define $\rho_i=\min(dh_i/e,1)\in[0,1]$, e>=1. Group by the joint tuple of labels and bins $\min(B-1,\lfloor B\rho_i\rfloor)$ at each selected prime. Thus at those primes all K rows have label r and |rho_i−rho_j|<=1/B, including the last closed bin. For a prime set S there are at most (dB)^{|S|} groups.

For two such rows put rho=max(rho_i,rho_j). Then h_i+h_j>=e(2rho−1/B)/d and min(w_i,w_j)>=e(1−rho)−C_p, even if the right-hand side is negative. By (2),

$$
\begin{aligned}
v_p(D_{ij})&\ge e\big((1-\rho)/m_r+2\rho/d-1/(dB)\big)-C_p/m_r\\
&\ge e(1/d+\gamma)-C_p.
\end{aligned}
\tag{5}
$$

The last line uses interpolation between 1/m_r and 2/d, m_r<=r_*, and C_p>=0. Clipping is safe even if dh_i greatly exceeds e because the excess contributes to h_i+h_j. The coefficient 1/d+gamma is positive and at most one. Sum pairs and weaken the linear and constant terms:

$$
2v_p(V)\ge eK^2/d+\gamma eK^2-eK-C_pK^2.
\tag{6}
$$

Use (6) **instead of** (4) at selected primes. In the primitive case all h_i=0; the direct same-label estimate yields (6) with gamma=1/r_*−1/d and no depth bins. For comparison, without bins, h_i=0 and h_j=e/2 at d=2 can reduce the equal-label pair lower bound from e to e/2.

## 5. Final window and global bounds

Put $M=\log N!$, $R=\log((N+H)!/N!)$, $L=\max_i\log t_i$, and $G=\gamma\sum_{p\in S}v_p(N!)\log p$. Since 2/d<=1, unify the constant terms of (4),(6) as -C_pK²; also weaken (6) by subtracting 2H_p. Sum over p<=N, with nonnegative valuations of remaining primes, and use sum H_p log p<=sum_i log g_i<=KL:

$$
2\log V\ge(M/d+G-C_F)K^2-MK-2KL .
\tag{7}
$$

For all sufficiently large n in the stated regimes t<=(n!)^{1/d}, since log n! grows like n log n and the three height scales are o(n log n). The fixed degree-d polynomial F(U,1) grows at least as a positive constant times |U|^d outside a fixed interval; divide the equation by t^d there, or use |m|<=const*t inside the interval. Thus $|m_i|\le C_0(n_i!)^{1/d}$ with fixed C_0 depending on F,s. The determinant bound is $2\log V\le K(K-1)((M+R)/d+L+A)\le K^2((M+R)/d+L+A)$, where A=log(2C_0)>=0. Comparing with (7),

$$
\boxed{K(G-C_F-R/d-L-A)\le M+2L .}
\tag{8}
$$

This replaces the preceding window bound with loss coefficient 2d−1. Use a quotient only when its denominator is positive.

Take 0<=H<=N/log(2N), so R<=N. For S all primes p<=y<=N, Legendre's digit formula gives

$$
\sum_{p\le y}v_p(N!)\log p
\ge N\sum_{p\le y}\frac{\log p}{p-1}
-y(\log N+\log y)
\ge N(\log y-1)-y(\log N+\log y).
\tag{9}
$$

Here y is an integer >=2. The second inequality bounds log(y!) above by y times the prime sum and below by the integral of log x. No PNT or Mertens theorem is needed.

For t<=exp(Cn), choose fixed y with gamma(log y−1)>2C+2. The denominator in (8) eventually exceeds a positive constant times N, since L<=2CN. K=O(log N) per group and the grouping cost is constant.

For t<=exp(C n log log n) choose gamma>C and fix a in (C/gamma,1). Take y=floor((log N)^a). Then (9) gives G>=(gamma a−o(1))N log log N while L<=(C+o(1))N log log N uniformly in the window. Thus the denominator is bounded below by a positive constant times N log log N; K=O(log N/log log N) per group. Grouping costs at most exp(log(dB)(log N)^a). For t<=exp(C n log log log n), instead choose y=floor((log log N)^a). The corresponding gain and L estimates have scale N log log log N. Then K=O(log N/log log log N), grouping costs at most exp(log(dB)(log log N)^a)=(log N)^{o(1)}. For both y choices the error y(log N+log y) is o(N); log floor changes log y by o(1). Uniformity of L uses H/N<=1/log(2N) and the relative o(1) variation of the iterated logarithms in such windows. Also M+2L=O(N log N).

Cover each dyadic range [A,2A−1] with disjoint consecutive closed integer blocks of floor(A/log(2A))+1 points, truncating the last block and any last partial dyadic range at floor(X). Their actual span obeys H<=N/log(2N) by monotonicity of x/log(2x) for x>=3. Each range needs O(log A) blocks and there are O(1+log X) ranges. The direction multiplicity costs at most two. Using K=O(log N) in all cases and absorbing the fixed prefix gives respectively

$$
O((1+\log X)^3),\quad
O((1+\log X)^3 e^{\log(dB)(\log X)^a}),\quad
O((1+\log X)^3 e^{\log(dB)(\log\log X)^a}).
$$

The constants depend on the fixed form, multiplier, height constant, and chosen B,a. These imply the three upper bounds in section 1.

## 6. Uniform signed-offset obstruction using Burgess–Norton

Let A be a nonzero signed integer that is not an integer square and suppose m² ≡ A mod n!. Write A=D_0 t² with D_0 signed squarefree, D_0!=1, t>=1. Let D be the fundamental discriminant of Q(sqrt(D_0)), so D=D_0 if D_0≡1 mod4 and 4D_0 otherwise; 1<q=|D|<=4|D_0|. The Kronecker character chi_D is nonprincipal quadratic modulo q, including the negative case D_0=-1.

For every eta>0 the composite-modulus Burgess–Norton bound gives a prime p with

$$
\chi_D(p)=-1,\qquad p\ll_\eta q^{1/(4\sqrt{\mathrm e})+\eta}.
\tag{10}
$$

Source: Paul Pollack, *Bounds for the first several prime character nonresidues*, [author PDF](https://www.pollack-math.net/hudson.pdf), introduction p. 1 attributes the least-nonresidue result to Norton, Theorem 1.30; Pollack's Theorem 1.1 p. 2 gives the stronger many-nonresidue result for every nontrivial character modulo m above a threshold depending only on eta. Both pages were inspected visually. Small moduli can be absorbed in the implied constant: nonprincipality yields an integer unit of nontrivial value and a prime factor is a character nonresidue. Norton, *Numbers with Small Prime Factors, and the Least kth Power Non-Residue*, Mem. Amer. Math. Soc. 106 (1971), [DOI](https://doi.org/10.1090/memo/0106), Theorem 1.30, is cited via Pollack; Norton's full original text was not inspected. The estimate applies to composite moduli and excludes chi_D(p)=0.

For odd p, D_0 is a nonresidue modulo p. If p=2, chi_D(2)=-1 implies D odd, D_0≡5 mod8; D_0 is an odd nonsquare unit mod8. In both cases p does not divide D_0. Put k=v_p(A)=2v_p(t). If e_p=v_p(n!)>=k+3, the congruence implies v_p(m²)=k by the ultrametric inequality (m=0 is ruled out as well). Write m=p^{k/2}u, t=p^{k/2}t', and divide by p^k. Then u²≡D_0(t')² mod p^{e_p-k}, and p does not divide t'. Invert t', which is legal. For odd p this contradicts the Legendre symbol mod p; for p=2 it contradicts odd squares being 1 mod8. The uniform margin 3 suffices in both cases. This cancellation avoids the invalid shortcut of treating A mod p as a nonresidue when p divides t.

Thus e_p<=k+2, also valid for p>n. Since e_p>=floor(n/p), we obtain the quantitative necessary condition for a nonsquare offset that is a square modulo n!:

$$
n<p(k+3)\ll_\eta |D_0|^{1/(4\sqrt{\mathrm e})+\eta}(1+\log|A|).
\tag{11}
$$

Constants are uniform in the signed offset. More sharply retain k<=log|A|/log p before weakening. For fixed 0<b<4sqrt(e) and 0<|A|<=n^b, choose eta>0 with b(1/(4sqrt(e))+eta)<1. Since |D_0|<=|A|, (11) would imply n=O_eta(n^{b(1/(4sqrt(e))+eta)}(1+b log n))=o(n), contradiction for all sufficiently large n uniformly in A. Consequently all integer A in the signed window |A|<=n^b that are squares modulo n! are nonnegative integer squares once n is sufficiently large. This supplies a complete written asymptotic derivation of the earlier H1.18 heuristic, without finite pseudosquare tables or an explicit cutoff. Negative offsets are ruled out there, but not the endpoint exponent.

For actual m²=n!+A, A=0 is impossible for n>=2 (Bertrand gives a prime dividing n! exactly once for n>=4; n=2,3 checked directly). Hence the small offset is t² with 1<=t<=n^{b/2}<=exp(n) for all sufficiently large n. Apply section 5 with C=1, F=U²−V², s=1, and absorb the finite prefix. This yields (A) for 0<epsilon<4sqrt(e); larger epsilon follows by monotonicity of the windows. The unique zero-offset positive index n=1 contributes at most one.

More generally (11) excludes nonsquare congruence offsets for sufficiently large n if |D_0|<=n^b and log|A|<=n^c for fixed b,c>=0 with b/(4sqrt(e))+c<1: choose eta small enough that b(1/(4sqrt(e))+eta)+c<1. The proof does not give a uniform bound for arbitrary offsets as large as exp(Cn), since the squarefree kernel can then be too large for (10) to force a small witness. Terminal-prime obstructions are a distinct approach.

## 7. Final conclusion and integration gate

C8 and C7 remain earlier reviewed written deductions: neither counting theorem is fully formalized in Lean. The layered projective argument sharpens the sufficient nonprimitive height constant; the preceding note is retained, not erased. The signed-offset result controls the nearest-square distance through the polynomial threshold from Burgess–Norton. The earlier C8.4 scalar-density obstruction remains: no sparsity estimate here rules out an isolated Brown solution. H1.18 and H6.1 should be reconciled in any integrated claim register. No solution search extension, numerical cutoff on all remaining Brown solutions, optimality or publication priority is asserted.

Executed scripts/arithmetic/check_projective_final.py using Python 3.13.5, normal and -O modes, with byte-identical output. All tests use explicit exceptions, not assertions disabled by optimization. The finite replay comprises:
- 5,000 deterministic synthetic groups (seed 20261211), with arbitrary multiplicities, integral row depths and rational losses. Pairwise minimum sums agree with layer sums computed via sorted breakpoints.
- 17,780 aligned subgroups of synthetic groups.
- 215,342 actual nonzero determinant-pair checks on four split integral forms (nonmonic, negative content, repeated roots and resultant primes included), m in [-10,10], t in [1,10], p in {2,3,5,7,11}, common e in [1,6], bin counts 3 and 7, one retained row per direction. Also 168 generic and 582 aligned actual-group checks.
- 19,637 exhaustive checks comparing the local square predicate with enumerated modular square sets for powers p^e<=4096 of the five primes, all residues including zero and correct dyadic unit depth.
- 7,535 masked-witness checks with signed integers D_0 in [-40,40] prime to the witness, t in [1,20], e>=v_p(D_0 t²)+3. Squarefreeness is unnecessary for this finite unit obstruction.
- Script SHA-256 deed33ab03476f83992dccf74916e44cda3d2e41f9fdf00fc3ea178bc2d30c47, output SHA-256 649115df44a0b7748f2b93301eaea7a0681e5e4b732a214950aec499ac2d6a78; Git blob IDs 88746981846b86de4eec77e0edb57361020b550d and dff5a01bd1e81626ea600ef7f6cdc9a9b2b5a24b matched the executed files when uploaded.

Reproduce from a checkout:

    python3 scripts/arithmetic/check_projective_final.py > /tmp/projective-final.json
    python3 -O scripts/arithmetic/check_projective_final.py > /tmp/projective-final-opt.json
    cmp /tmp/projective-final.json /tmp/projective-final-opt.json
    cmp /tmp/projective-final.json docs/data/C8-projective-final-diagnostics.json

No independent mathematical subagents are exposed in this session. Two arithmetic evaluations of the layer sum are not independent mathematical reviews. Finite forms are split; synthetic fractional C_p tests do not verify ramified number-field factorization. The standalone lean/ProjectiveLayerFinalDraft.lean supplies scalar kernels and is not imported in the main target. The current container has no authenticated local checkout, owner workspace, claims CLI, Lake or Lean. Full project checks, legacy test suite, pinned Lean build and axiom audit were not run for this continuation. Accordingly do not mark the new candidates derived/formalized on the basis of these diagnostics. No claim SQL, generated index or existing Lean import was changed. Independent review should reconstruct sections 2–5 (clipping, bad primes, grouping cost) and 6 (composite conductor, dyadic witness and negative kernel) before promotion.

This is the final handoff for this run. Verify the remote branch update by live ref, parent and tree readback. The resulting commit SHA is recorded externally in the delivery response rather than circularly in its own content. No changes to main, other researchers' refs or PR state.
