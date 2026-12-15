# Independent literature and fixed-polynomial scope review

Date: 2026-12-10. Repository base supplied by parent: `1b9187c444631a7887f18b80a284ffe490832830`. Scratch review only; no repository source or claim register changed.

## Findings

The transmitted Brown proof is exactly a specialization of Gallagher's larger sieve. I found no unsupported mathematical step in that argument, subject to checking its explicit numerical inequalities. The fixed-polynomial extension is supportable with the local clustering lemma below. Repeated roots require multiplicity weights. Bad primes must be retained with bounded depth losses. A one-distinct-root polynomial is separately finite by Bertrand's postulate. No abc or announcement hypothesis is used.

## 1. BPZ: exact scope and primary retrievals

Hung M. Bui, Kyle Pratt, Alexandru Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, Adv. Math. **422** (2023), 109021, DOI https://doi.org/10.1016/j.aim.2023.109021.

Theorem 1.1: for fixed P in Z[X], degree r>=2, and fixed s in Z\{0}, there is C(P,s)>0 such that for every positive integer N,

$$
\operatorname{card}\lbrace N\le n<2N:s n!=P(x)\text{ for some }x\in\mathbb Z\rbrace
\le C(P,s)N^{33/34}.
$$

It counts indices. The theorem imposes no monicity, squarefreeness, irreducibility, or positivity condition. Remark 1.3 explains sign reductions. Remark 1.4 permits exponent 12 sqrt(2)-16+epsilon for fixed small epsilon>0 and sufficiently large N depending on epsilon. Constants are not uniform in P or s.

Primary sources checked:

- https://arxiv.org/html/2204.08423v1 — ref `turn969674561view1`, lines55–69. PDF https://arxiv.org/pdf/2204.08423 — ref `turn969674561view2`, p.2. This is v1, 18 April 2022, 26 pages.
- Journal version, theorem hypotheses p.2: https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=2 — ref `turn818846208search2`.
- Journal version, formula and Remarks1.2–1.4 p.3: https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=3 — ref `turn439123770search1`.
- Oxford metadata identifies its file as version of record: ref `turn439123770search0`; journal first page metadata: `turn439123770search2`.

Direct Oxford opens and HTTP download returned403, but system1 search returned the actual primary PDF page text. Successful queries were `"Power savings for counting solutions" "Remark 1.4" site:ora.ox.ac.uk` and `"Power savings for counting solutions" "C=C(P,s)" site:ora.ox.ac.uk`. The theorem and remark match the arXiv copy. The complete BPZ proof was not audited here.

## 2. Gallagher: exact equivalence with the Brown bound

P. X. Gallagher, *A larger sieve*, Acta Arith. **18** (1971),77–81, DOI https://doi.org/10.4064/aa-18-1-77-81. Primary PDF https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf. Theorem1 and proof were retrieved as `turn818846208search0`/`turn818846208search1`. A local image scan is `/workspace/scratch/ab24ff1f659c/gallagher-larger-sieve.pdf` (199993 bytes); its text layer is empty. Query `"A larger sieve" "THEOREM" "log" site:matwbn.icm.edu.pl/ksiazki/aa/aa18` retrieved the theorem and proof.

For a set in an interval of length U occupying at most g(q) classes for each prime power q in a finite set S, Theorem1 gives

$$
\operatorname{card}A\le {\sum_{q\in S}\Lambda(q)-\log U\over
\sum_{q\in S}\Lambda(q)/g(q)-\log U},
$$

provided the denominator is positive. Here Lambda(p^j)=log p, not log(p^j).

For Brown put a=(m-1)/2, a(a+1)=n!/4, T=N!/4, M=log T, w2=v2(T)log2. Choose x in {a,-a-1} with 2^{v2(T)} dividing x. Different n>=2 give different x, since x(x+1)=n!/4. Take every prime power p^j dividing T. Then g(2^j)=1 and g(p^j)=2 for odd p, so

$$
\sum\Lambda(q)=M,\qquad \sum\Lambda(q)/g(q)=(M+w_2)/2.
$$

The parent's diameter estimate is log U <= (M+E)/2, with E=H log(2N)+4 log2. The function (M-l)/(S-l) is increasing in l when S<M. Gallagher therefore gives exactly

$$
K\le (M-E)/(w_2-E),\quad w_2>E.
$$

This is the same estimate as the weighted binary Gram/Vandermonde argument. The unaligned denominator would be M/2-log U<=0. Alignment adds w2/2 of order N; H=cN/log N costs only O(cN), while the numerator is O(N log N). This yields O(log N) per short window, O(log^2 N) per dyadic interval, and O((1+log X)^3) cumulatively. This comparison makes no novelty or priority assertion.

## 3. Fixed-polynomial extension: complete derivation

Let P in Z[X] have degree d>=2, and fix s in Z\{0}. First suppose P has at least two distinct roots over an algebraic closure.

### Local clustering, including bad primes

For each prime p there is an integer C_p>=0, zero outside a finite set depending only on P, such that whenever e>C_p, every z in Z_p with v_p(P(z))>=e is assigned to a root alpha_j in Z_p of P, of multiplicity m_j, and

$$
v_p(z-\alpha_j)\ge (e-C_p)/m_j.
$$

There are at most d such roots and their multiplicities sum to at most d.

Proof at a fixed prime: choose small disjoint balls around the roots alpha_j in Z_p on which P(z)=(z-alpha_j)^{m_j}U_j(z) and v_p(U_j(z)) is constant, using continuity and U_j(alpha_j)!=0. The compact complement contains no root, so v_p(P(z)) is bounded there. Let C_p be at least this bound and all the constants v_p(U_j), and at least zero. If P has no root in Z_p, compactness bounds v_p(P(z)) on all of Z_p; high divisibility then has no solutions.

To show C_p=0 outside finitely many primes, factor P=c product_i F_i^{m_i} with primitive, distinct irreducible F_i in Z[X]. Exclude primes dividing c, leading coefficients, discriminants of the F_i, or pairwise resultants. All these integers are nonzero. At other primes the reduced factors preserve degrees and are squarefree and pairwise coprime. Every root modulo p lifts uniquely by Hensel's lemma; on its residue class the other factors and derivative quotient are units. Thus v_p(P(z))=m_i v_p(z-alpha) exactly and C_p=0 works.

Write C_P=sum_p C_p log p<infinity. This is a loss independent of N. Deleting the entire bad-prime set would instead lose O_P(N), and is not enough for this proof. For repeated roots one must use the squarefree radical's discriminant or factor discriminants/resultants; disc(P)=0 is not a usable exceptional-prime definition.

### Global Vandermonde lower bound

Choose one integer representative x_n for each soluble n in [N,N+H], N>=2. They are distinct, since s n! is distinct for n>=2. Let

$$
e_p=v_p(|s|N!),\quad E_p=\max(e_p-C_p,0),\quad
L=\log(|s|N!).
$$

For any subset of k representatives, define V=product_{i<j}(x_i-x_j), a nonzero integer. At each prime with E_p>0, group by the root in the local lemma, with occupancies k_j and multiplicities m_j. A same-root pair has difference valuation at least E_p/m_j. Therefore

$$
v_p(V)\ge {E_p\over2}\left(\sum_j{k_j^2\over m_j}-\sum_j{k_j\over m_j}\right)
\ge {E_p\over2}(k^2/d-k).
$$

This uses weighted Cauchy, sum m_j<=d, and sum k_j/m_j<=k. Partitions at different primes need not be independent. If k>=d, summation and sum E_p log p>=L-C_P give

$$
\log|V|\ge \tfrac12(k^2/d-k)(L-C_P).
$$

Separate k<d before this replacement: the coefficient would be negative, so substitution of the lower bound L-C_P would be invalid. The small-k case is already bounded.

### Alignment at one good prime

Choose a fixed p0 outside the finite bad set and not dividing s. If P has no root modulo p0, there are no solutions with n>=p0. Otherwise partition all K representatives by their at most d local roots at p0 and retain a largest class, of size k>=K/d. Its root multiplicity m is at most d-1 because P has at least two distinct roots. Set

$$
w_0=v_{p_0}(N!)\log p_0,\qquad
\delta=1/m-1/d\ge1/[d(d-1)].
$$

At p0 every pair in this class contributes e_{p0}/m. The gain above the generic lower bound is

$$
{w_0\over2}\left[\delta k^2+(1-1/m)k\right]
\ge\tfrac12\delta w_0 k^2.
$$

Consequently, for k>=d,

$$
\log|V|\ge\tfrac12(k^2/d-k)(L-C_P)+\tfrac12\delta w_0k^2.
$$

### Signed archimedean height and cancellation

For fixed P and s, there exists A_{P,s}>=0 such that every pairwise difference of representatives, including opposite signs, is at most

$$
\exp\left(L/d+H\log(2N)/d+A_{P,s}\right)
$$

when H<=N. Indeed |P(x)|>=c_P|x|^d outside a bounded interval, so |x|<=C_{P,s}(|s|n!)^{1/d}; include the bounded interval and the factor2 in A. Thus

$$
\log|V|\le\tfrac12(k^2-k)\left[L/d+H\log(2N)/d+A_{P,s}\right].
$$

Combining and cancelling k^2 L/d gives

$$
\delta w_0 k^2\le k(1-1/d)L+(k^2/d-k)C_P
 +(k^2-k)\left[H\log(2N)/d+A_{P,s}\right].
$$

Discarding negative linear terms in the safe direction yields

$$
k\left[\delta w_0-H\log(2N)/d-C_P/d-A_{P,s}\right]
\le(1-1/d)L.
$$

For sufficiently large N, w0>=floor(N/p0)log p0>=a_P N for a fixed a_P>0. Choosing fixed c_P>0 small enough, H<=c_P N/log(2N) makes the bracket at least a positive multiple of N after absorbing C_P/d+A. Thus k=O_{P,s}(log N), and K<=d k is the same order. If k<d, K<d^2, already bounded. The dyadic covering then gives O_{P,s}((1+log X)^3) indices up to X.

All constants depend on the fixed polynomial and multiplier. This proof supplies no uniform bound in coefficient height, no explicit general cutoff, and no finiteness conclusion for the remaining polynomial shapes.

### One distinct root and pure powers

If P has one distinct root, it is rational (read it from its X^{d-1} coefficient). Gauss's lemma yields P=c(aX+b)^d with integer c!=0, a!=0, gcd(a,b)=1. For sufficiently large n, a Bertrand prime q in (n/2,n] avoids cs, giving v_q(s n!)=1 while v_q(c(ax+b)^d)=d v_q(ax+b), a contradiction. More generally P=cQ^r, r>=2, is also eventually excluded by this argument. The aligned-root margin itself vanishes only in the one-distinct-root case.

Fixed rational denominators can be cleared once on both P and s. Nonmonic leading coefficients only change the bad-prime set and height constant. Negative s and negative x are included via absolute values. Allowing P or s to vary with N is outside the claim.

## 4. Earliest unsupported shortcuts

- A degree-d polynomial need not have <=d roots mod p^e: X^2=0 mod p^e has p^{floor(e/2)} roots. Even squarefree X^2-1 has four roots mod2^e for e>=3. Multiplicity-weighted clustering repairs this earliest possible generalization gap.
- Replacing required depth by floor(e/m) and charging one log p at every prime creates an avoidable O(N) loss. Use the real inequality v>=e/m (equivalently a ceiling) at good primes.
- Discarding bad primes, or using disc(P)=0 for repeated roots, destroys the needed valuation mass.
- Gallagher's weights are Lambda(p^j)=log p at every included level. A single largest prime power may receive log(p^e) only in the independently proved coprime-modulus formulation.
- Polylogarithmic counting permits a sparse infinite set and does not classify Brown solutions.

## 5. Later literature: retrieved scope, no priority claim

Searches included title/citation searches and Brocard with counting, larger sieve, Vandermonde, logarithmic/polylogarithmic, and2024–2026. No retrieved primary theorem supplied a stronger unrestricted integer count. This is a limited search record, not a priority determination.

1. Saša Novaković, *A note on some polynomial-factorial Diophantine equations*, Glas. Mat.60 (2025),21–38, DOI https://doi.org/10.3336/gm.60.1.02. Publisher: https://web.math.pmf.unizg.hr/glasnik/vol_60/no1_02.html (`turn438342333view2`); author preprint https://arxiv.org/pdf/2308.11002 (`turn966682075view0`, v3 25Sep2023). It treats products of factorial/exponential terms, conditional finiteness and selected unconditional classes, and cites BPZ. Its proofs were not audited here and its broad assertions are not used.
2. Abderrahim Makki Naciri, *On the variant Q(n!)=P(x) of the Brocard–Ramanujan Diophantine equation*, Ramanujan J.65 (2024),1791–1798. https://link.springer.com/article/10.1007/s11139-024-00960-0 (`turn123429041view1`). Only the publisher abstract was read: products of binary quadratics with nonpositive discriminants and odd multiplicity of zero as a root of Q; this is a restricted finiteness result.
3. Abderrahim Makki Naciri, *On the Brocard–Ramanujan equation with7-free integers and prime powers*, Integers25 (2025),A71, DOI https://doi.org/10.5281/zenodo.16881781. Primary PDF https://math.colgate.edu/~integers/z71/z71.pdf (`turn123429041view0`), Theorem1 p.2. It restricts a neighbor x-1 or x+1 to fixed-k-free integers or boundedly many distinct prime factors, including classifications for7-free and prime-power neighbors; it is not an unrestricted counting theorem.
4. Wataru Takeda, *Brocard–Ramanujan problem for polynomials over finite fields*, Finite Fields Appl.110 (2026),102731, DOI https://doi.org/10.1016/j.ffa.2025.102731. Primary publisher abstract https://www.sciencedirect.com/science/article/pii/S1071579725001613 (`turn230071854search2`) concerns Carlitz factorials, not the integer equation.
5. Indexed arXiv metadata also surfaced2609.37460, *Weighted equidistribution of factorial prime valuations in fixed power bands*, and2606.23485, *The Brocard Problem: Structural Invariants, p-Adic Density, and the Generative Sieve*. Direct arXiv opens failed. Only indexed abstracts (`turn227067154academia9`/`turn227067154academia10`) were available; neither was used as a theorem source or evidence ruling out a later count.

Parent must independently open/search+find any source before citing it in the final response. Exact source refs here are audit locators.
