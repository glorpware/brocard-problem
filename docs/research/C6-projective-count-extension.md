# Projective packing with a moving second coordinate — continuation of C6/C7

Status: author-checked written proof candidate, pending independent hostile mathematical review; not a registered derived claim. This note uses no abc or GRH.

Base and delivery: continue the existing research/chatgpt-brown-packing-20261210-r2 branch from the verified commit 2da931ada44a7ba17aa754da9b186cd16b025e64 (tree 99e6592e004620cc24019db6476a463f10fb133f). GitHub branch and commit metadata were read again before work. Main remains 1b9187c444631a7887f18b80a284ffe490832830. The r3, r4, review2 and unsuffixed counting branches have separate commits based on main; their commit summaries and changed-file lists were inspected. Their existing C6/C7 numbering differs. This continuation does not merge them or allocate claim IDs. Related base claims: R2.9–10, A9.12–13, H1.18, M5.2, A11.5; none of their unreviewed conclusions is an input.

## 1. Statements

Let F(U,V) be a fixed homogeneous integral binary form of degree d>=2, with F(1,0) nonzero. Let s be a fixed nonzero integer. Count positive indices n<=X admitting integer m,t with t>=1 and

\[
F(m,t)=s\,n!.
\]

**Candidate A.** For every fixed C>0, the count with t<=exp(Cn) is

\[
O_{F,s,C}((1+\log X)^3).
\]

If F has at least two distinct projective roots, let m_* denote its largest root multiplicity and define \(\delta=1/m_*-1/d>0\), \(\beta=2d-1\). If the representations are restricted to gcd(m,t)=1, use \(\beta=1\) instead.

**Candidate B.** For every \(0<C<\delta/\beta\) and every fixed \(a\in(\beta C/\delta,1)\), the count with \(1\le t\le \exp(Cn\log\log n)\), starting at n>=3, is

\[
O_{F,s,C,a}\big((1+\log X)^3\exp((\log d)(\log X)^a)\big)=X^{o(1)}.
\]

For F with only one distinct root the index set is finite with no bound on t at all. The case F(1,0)=0 is not covered; its growth in m can have smaller degree than the homogeneous degree. Neither the multiplier nor the form may vary in these statements.

In particular, F(U,V)=U²−V², s=1 yields the simultaneous near-square count

\[
\#\{n\le X:\exists m,t\in\mathbb Z,\ 1\le t\le e^{Cn},\
m^2-t^2=n!\}\ll_C(1+\log X)^3
\]

for every fixed C>0. Candidate B applies to that form for C<1/6, or C<1/2 if gcd(m,t)=1. This is a count of **indices**, not of all representations. The fixed polynomial result C7 is the t=1 specialization of Candidate A.

## 2. First obstruction: equal projective directions

The ordinary Vandermonde of the m coordinates is not the appropriate object when t varies. Instead use

\[
D_{ij}=m_i t_j-m_j t_i,\qquad V=\prod_{i<j}|D_{ij}|.
\]

Distinct indices need not give nonzero D_{ij}. An actual counterexample is (n,m,t)=(8,202,22) and (9,606,66), both with m/t=101/11 and m²−t²=n!.

If n_i<n_j and the rational directions m_i/t_i=m_j/t_j coincide, homogeneity and fixed s imply

\[
\frac{n_j!}{n_i!}=\left(\frac{t_j}{t_i}\right)^d.
\]

A rational number whose d-th power is integral is itself integral, by cancellation of its reduced denominator. The product of two or more consecutive positive integers is not a perfect power, by Erdős–Selfridge, *Illinois J. Math.* 19 (1975), 292–301, Theorem 1 on p. 292 ([primary text](https://users.renyi.hu/~p_erdos/1975-46.pdf)). The theorem statement and hypotheses were checked on the actual first page. Therefore j and i must correspond to adjacent factorial indices (n_j=n_i+1); the single factor n_j must be a d-th power. Each direction occurs at at most two distinct indices, including when many t values are eligible at an index.

Choose one representation per eligible index, then retain one per distinct rational direction. The resulting number of rows is at least half the number of eligible indices; all D_{ij} are nonzero. In the primitive case t>0 also makes the representation unique along a direction. This selection is made before grouping by local labels.

If F has only one distinct projective root, then \(F=c(aU+bV)^d\) with a,b integers and nonzero rational c: the root is rational by comparison of the two highest coefficients of F(U,1). At sufficiently large n, a prime p in (n/2,n] avoids the finitely many prime divisors of numerator and denominator of c and of s. Bertrand's postulate supplies p (use floor(n/2) for odd n). The p-adic valuation of s n! is 1, but that of the form is a multiple of d, impossible. Hence assume at least two distinct roots below.

## 3. Local root labels without deleting bad primes

Fix a splitting number field for F(U,1), and write over it

\[
F(U,V)=a_d\prod_{r=1}^q(U-\alpha_r V)^{m_r},
\qquad \sum_r m_r=d.
\]

The alpha_r are distinct, q>=2 and a_d=F(1,0). At each rational prime p choose any one extension of v_p to the splitting field, normalized by v_p(p)=1. Different p need not use compatible choices.

Normalize each linear form by a scalar so that its two coefficients lie in the valuation ring and at least one is a unit. Explicitly, leave U−alpha_r V unchanged when v_p(alpha_r)>=0 (including alpha_r=0), and divide by alpha_r otherwise. Call the resulting form \(L_{p,r}=A_{p,r}U+B_{p,r}V\). Then \(F=c_p\prod_r L_{p,r}^{m_r}\) for a fixed nonzero c_p. Write

\[
b_p=\max_{r\ne l}v_p(A_{p,r}B_{p,l}-A_{p,l}B_{p,r}),\qquad
C_p=|v_p(c_p)|+d b_p .
\]

All determinants defining b_p are nonzero, and b_p>=0. For all but finitely many rational primes the original alpha_r are integral at every place, every difference alpha_r−alpha_l is a unit, and a_d is a unit. Indeed a fixed nonzero algebraic number and its inverse are integral outside finitely many rational primes, by clearing denominators of their monic rational equations. Thus

\[
C_F:=\sum_p C_p\log p<\infty .
\]

Let \(g_i=\gcd(|m_i|,t_i)>0\), and \(z_i=(m_i/g_i,t_i/g_i)\) be primitive. At a given p at least one coordinate of z_i is a unit. Cramer's two identities express the root-coefficient determinant times each coordinate as an integral linear combination of the two linear-form values. Consequently, for distinct r,l,

\[
\min(v_p(L_{p,r}(z_i)),v_p(L_{p,l}(z_i)))\le b_p.
\]

For example, if both valuations exceeded b_p, the two expressions would force the determinant times the unit coordinate to have valuation strictly above b_p, contradicting its definition. All form values here are nonzero since F(z_i) is nonzero. Choose the root label r_i at p having maximal valuation, resolving ties by a fixed order. Every other linear-form valuation is at most b_p. This remains true if all valuations are small; no Hensel threshold is required because the labels are roots in a splitting field, not necessarily rational p-adic roots.

Now fix a closed integer window [N,N+H], with N>=3 and \(0\le H\le N/\log(2N)\). Define \(e_p=v_p(N!)\) for p<=N, \(h_{i,p}=v_p(g_i)\). Since s is integral and n_i>=N,

\[
v_p(F(z_i))=v_p(s n_i!)-d h_{i,p}\ge e_p-dh_{i,p}.
\]

The maximal label therefore satisfies

\[
v_p(L_{p,r_i}(z_i))
\ge \frac{e_p-dh_{i,p}-C_p}{m_{r_i}}.
\tag{1}
\]

This can be negative, which does not invalidate it.

For two distinct directions with the same label r, if A_{p,r} is a unit then A_{p,r}det(z_i,z_j) is the difference of the two L-values multiplied by the other integer coordinates. The analogous identity for B_{p,r} applies if that coefficient is a unit. In either case

\[
v_p(\det(z_i,z_j))\ge
\min(v_p(L_{p,r}(z_i)),v_p(L_{p,r}(z_j))).
\]

Multiplying by g_i g_j recovers D_{ij}; thus (1) gives

\[
\begin{aligned}
v_p(D_{ij})&\ge \frac{e_p-C_p-d\max(h_{i,p},h_{j,p})}{m_r}+h_{i,p}+h_{j,p}\\
&\ge \frac{e_p}{m_r}-C_p-(d-1)(h_{i,p}+h_{j,p}).
\end{aligned}
\tag{2}
\]

The second inequality uses m_r>=1, C_p>=0 and max(h_i,h_j)<=h_i+h_j. This is an upper bound on the loss; it deliberately does not assume primitivity of the original pair. For pairs with different labels, use the nonnegative valuation of the integer determinant. The normalizing valuations may be fractional in the number field; all inequalities are real inequalities, and the final determinant valuation is the usual integral rational valuation.

For the Brown specialization an additional elementary check is possible directly over the integers: choose the larger valuation of m_i±t_i; the smaller is at most v_p(2t_i). If the selected sign agrees at p for i and j, then \(D_{ij}=t_j(m_i-\sigma t_i)-t_i(m_j-\sigma t_j)\) has valuation at least \(e_p-v_p(2)-|v_p(t_i)-v_p(t_j)|\). This verifies that no assumption that t is coprime to p or that the 2-adic roots have full depth is needed. The general proof uses (2), which also retains the content and repeated-root losses.

## 4. Grouped projective Vandermonde comparison

Choose a set S of primes at most N, and partition the retained directions by their entire tuple of root labels at those primes. There are at most \(q^{|S|}\le d^{|S|}\) groups. Fix a group of K>=1 rows, and let k_r be the label occupancies at an arbitrary prime p<=N (whether or not p is in S).

Summation of (2) over same-label pairs gives

\[
2v_p(V)\ge e_p\left(\sum_r k_r^2/m_r-\sum_r k_r/m_r\right)
-C_pK(K-1)-2(d-1)(K-1)\sum_i h_{i,p}.
\]

The losses were bounded above using the number of all pairs and at most K−1 pair incidences per row. They are nonnegative, so extending the losses to other pairs weakens the lower bound. Weighted Cauchy and \(\sum m_r=d\) yield \(\sum k_r^2/m_r\ge K^2/d\) and \(\sum k_r/m_r\le K\). At each grouped prime p in S, all K labels agree at some r. The main term increases, relative to \(e_p(K^2/d-K)\), by

\[
e_p\left[(1/m_r-1/d)K^2+(1-1/m_r)K\right]\ge \delta e_p K^2.
\]

The linear correction has a positive sign. Use the same loss bound there; do not double count the generic valuation. Put

\[
M=\log N!,\quad R=\log((N+H)!/N!),\quad
G=\delta\sum_{p\in S}e_p\log p,\quad L=\max_i\log t_i.
\]

Since \(g_i\mid t_i\), the sum of h_{i,p} log p over p<=N is at most log g_i<=L. Therefore the nonzero integer V obeys

\[
2\log V\ge (M/d+G-C_F-2(d-1)L)K^2-MK.
\tag{3}
\]

When all original pairs are primitive, the loss 2(d−1)L is absent. Empty products for K=1 have value one and obey the same lower bound.

For the archimedean comparison, fixed P(x)=F(x,1) has degree d and nonzero leading coefficient. Outside a fixed interval |P(x)|>=c|x|^d for some c>0. Thus the equation implies \(|m_i|\le C_0\max(t_i,(n_i!)^{1/d})\) for a constant C_0 depending on F,s. In both candidate regimes, eventually \(t_i\le(n_i!)^{1/d}\), by the lower bound \(\log n!\ge\lfloor n/2\rfloor\log(n/2)\). Increase C_0 so A=log(2C_0)>=0. Then

\[
|D_{ij}|\le 2C_0 e^{(M+R)/d+L},
\quad
2\log V\le K^2((M+R)/d+L+A).
\tag{4}
\]

The product has K(K−1)/2 factors; replacing K(K−1) by K² is permissible since the upper-bound coefficient is nonnegative. Subtract (4) from (3). For every nonempty group with positive denominator,

\[
\boxed{K\le\frac{M}{G-C_F-R/d-\beta L-A}},
\tag{5}
\]

where beta=2d−1 in general and beta=1 for primitive representations.

## 5. Growing the aligned mass

For Candidate A, choose S to be all primes through a sufficiently large fixed integer y, depending on F,C. The elementary estimate

\[
\sum_{p\le y}\frac{\log p}{p-1}
\ge \frac{\log(y!)}{y}\ge\log y-1
\tag{6}
\]

follows from Legendre's upper bound on each factorial valuation and integration of log x. In particular the sum diverges, with no prime-distribution hypothesis. Choose y so that delta times this sum exceeds \(2\beta C+2\). For all sufficiently large N, N>=y and Legendre's digit formula gives

\[
G\ge (2\beta C+3/2)N .
\]

For the specified window, R<=H log(2N)<=N and L<=C(N+H)<=2CN. Since d>=2 and C_F+A is fixed, the denominator of (5) is at least N/2 for all sufficiently large N. M<=N log N yields O(log N) rows in each group. The number of groups is a constant depending on F,C. The direction multiplicity costs at most a factor two.

For Candidate B, fix a with \(\beta C/\delta<a<1\). Take \(y=\lfloor(\log N)^a\rfloor\) and S all primes through y. Legendre's formula gives

\[
e_p\log p\ge \frac{N\log p}{p-1}-(\log N+\log p).
\]

Summing, using (6), and bounding the error by \(y(\log N+\log y)\), proves

\[
G\ge(\delta a-o(1))N\log\log N.
\]

Because H/N<=1/log(2N), the second-coordinate bound gives \(L\le (C+o(1))N\log\log N\). Meanwhile R/d<=N/d, so the denominator of (5) is at least a positive constant times \(N\log\log N\). Each group has \(O(\log N/\log\log N)\) rows. At most \(d^y\le\exp((\log d)(\log N)^a)\) groups are needed.

For both regimes, cover each dyadic integer range [A,2A−1] with disjoint consecutive closed blocks of \(\lfloor A/\log(2A)\rfloor+1\) points, truncating the last block and any last partial dyadic range at floor(X). Their actual spans obey the window hypothesis by monotonicity of x/log(2x) for x>=3. There are O(log A) blocks per range and O(1+log X) ranges. The small prefix is absorbed in the constant. Candidate A follows, and Candidate B has the stated bound after bounding the exponential grouping factor by its value at X. In particular for every epsilon>0 the latter count is O_{F,s,C,a,epsilon}(X^epsilon).

## 6. Consequences and limits

For n>=4, at least one square gap representation exists (use factors 2 and n!/2). Let t_min(n) be the smallest positive t admitting m²−t²=n!. Candidate B would give, for every fixed C<1/6, outside a set of indices of subpower counting function,

\[
\log t_{\min}(n)> Cn\log\log n.
\]

Equivalently the least positive **square-valued** gap would exceed exp(2Cn log log n). This does not cover nonsquare offsets, squares below n!, varying shifts with a different squarefree part, or all possible near-square gaps. In particular it must not be used as a proof of H1.18 (the separate nonsquare-offset question). The earlier Brown proof remains untouched.

The same-direction obstruction and the need to sum nonprimitive valuation losses are the two strongest failure modes tested. The argument does not force any individual row to disappear; a single isolated large Brown solution remains compatible with these counts. There is no claim of unconditional finiteness, an explicit search extension, an optimal coefficient, or literature priority. The coefficients in Candidate B are sufficient, not claimed sharp. Independent review should reconstruct the local labeling over a splitting field (especially at ramified and content primes), the weighted loss, the grouping cost, and the exact fixed-s direction multiplicity before promotion.

## 7. Verification and handoff

The standalone exact diagnostic script scripts/arithmetic/check_projective_packing.py was executed with Python 3.13.5. It checks four split integral forms (including nonmonic, negative content, repeated roots, and resultant primes), m in [-12,12], t in [1,12], primes 2,3,5,7,11, excluding zero form values. It includes nonprimitive rows and excludes repeated projective directions when forming determinants. It verifies the local label and pair inequalities and the grouped per-prime inequality for common valuation thresholds 0..5. Two different exact valuation implementations (successive division versus divisibility by successive powers) produced identical reports and the same ordered pair-stream hash. These are two arithmetic implementations sharing the mathematical reductions, not independent mathematical referees.

- Local label assignments: 5,690.
- Same-label nonzero determinant pairs: 559,956.
- Grouped inequalities: 280.
- Factorial-ratio control: 1,711 pairs with 2<=i<j<=60, six square ratios, all adjacent as required. The actual repeated-direction example is checked.
- Script SHA-256: fd1b4dc7708f271401b1b1c525de7df6116ea329d6144f0cc90890869d68f826.
- Full output SHA-256: bb65b71c7f6d1eba456ccbe5ebedbf0f983886cc5b44a8e47d651897feb3d1ae.
- Ordered pair-stream SHA-256: e7e0e0eba5e381eaddcd9c323db749b817e77aa9aeddd8f8b7123f2385950ba7.

Reproduce with:
    python3 scripts/arithmetic/check_projective_packing.py > /tmp/projective.json
    sha256sum /tmp/projective.json

No independent subagents are exposed in this session. Sequential author audit and finite tests are not sufficient for the project's derived or formalized status. The full authenticated checkout, owner workspace, claims CLI and Lake are unavailable in the container; repository checker, complete test suite, pinned Lean build and axiom audit were not run for this continuation. No claim SQL, generated index, or existing Lean imports were changed. The standalone lean/ProjectivePackingDraft.lean supplies only integer identities and a divisibility helper, unbuilt. A later integrator should obtain independent review, run the project tooling, and allocate claim IDs before integrating the draft. The publication is an API-backed append-only commit to the verified r2 branch; no other ref is advanced.
