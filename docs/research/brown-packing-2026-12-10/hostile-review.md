# Independent adversarial mathematical review of C5.40–C5.46

**Reviewer:** independent AI reviewer `/root/hostile_review`; not a human referee.
**Review date:** 2026-12-10.
**Repository:** `glorpware/brocard-problem`.
**Selected baseline:** `1b9187c444631a7887f18b80a284ffe490832830`.
**Reviewed worktree:** `/workspace/scratch/ab24ff1f659c/brown-packing`.

## 1. Verdict and exact scope

**Verdict: PASS for the corrected C5.40–C5.46 as written mathematical deductions. I found no remaining fatal gap in either counting proof.** This is an independent mathematical review of the displayed arguments, not a Lean verification, an exhaustive literature review, a publication-priority determination, or a human referee report.

I read the two integrated manuscripts before receiving an author verdict or reading any previous review. I did not read scratch reports or research verification/review records. I independently expanded the algebra, checked the small and degenerate cases, checked the sign of every relevant denominator and coefficient, reconstructed the local-to-global summations, and checked the primary statements of the two cited counting/sieve papers.

The initially read polynomial manuscript omitted the restriction \(d\ge2\) in the standalone one-distinct-root corollary of C5.45. I reported the counterexample \(P(X)=X,\ s=1\). The parent then added that restriction both to the statement and its proof. I read that correction and this final verdict concerns the corrected version.

### Exact reviewed SHA256 values

| Manuscript | SHA256 of reviewed final version |
|---|---|
| `branches/C-brown-index-count-r3.md` | `7e2c42be06efdf14c0670b98e972a281ab65eb856b169b22df7a43761c3b0053` |
| `branches/C-polynomial-factorial-count-r3.md` | `3b1af22a5abdea2e1787202e153dbd0a3ca023b1f8e2466eaaf0906b56d671c8` |

The initially reviewed polynomial version had SHA256 `279fd2323d1e9e110a5b4407d36d617ab9ebab0a98fa7009fea327eac926a317`. Its C5.45 one-root corollary failed literally without the missing degree restriction. The scalar-perfect-power part was already valid. That defect is repaired in the final hash above.

| Claim | Final verdict | Principal reason |
|---|---|---|
| C5.40 | PASS | The signed identity, nonvanishing argument, four positive gcd bounds, and auxiliary prime-power refinements are valid. |
| C5.41 | PASS | The norm and disagreement arguments give the stated real and parity bounds; the integer cap is attained when residual weights and dimension can vary. |
| C5.42 | PASS | The common base modulus, signed dyadic orientation, nonzero differences, signed heights, and explicit constants establish the window theorem. |
| C5.43 | PASS | Integer blocks cover the range correctly; the explicit potential telescopes; the asymptotic error accumulates to \(O((\log X)^2)\). |
| C5.44 | PASS | Compactness gives bounded local loss; the radical discriminant and leading coefficient give a finite exceptional set; multiplicities are retained correctly. |
| C5.45 | PASS after the recorded repair | Bertrand's prime gives a valuation-one obstruction; the one-root reduction is valid for degree at least two. |
| C5.46 | PASS | Multiplicity-weighted Vandermonde divisibility, bounded bad-prime loss, and the retained good-prime class give the required positive \(N\)-scale gain. |

No abc, GRH, announcement hypothesis, finite enumeration, or unverified adjacent-pair cutoff is required for these deductions. C5.40 is auxiliary to the direct difference-divisibility proof of C5.42.

The repository `AGENTS.md` was read. Its two referenced files under `~/workspace` were absent in this environment; I did not substitute another checkout's instructions. This did not prevent reviewing the explicit unconditional mathematics. I did not edit manuscripts, claims, imports, or Git.

## 2. C5.40: signed algebra and factorial blocks

The identity
\[
Ru-v=v^2-Ru^2
\]
follows exactly from \(v(v+1)=Ru(u+1)\). It holds for arbitrary integer signs. If \(g\mid u,v\), each term on the right is divisible by \(g^2\). If \(Ru=v\), substitution gives \(R(R-1)u^2=0\); \(R>1,\ u\ne0\) excludes this. There is no hidden positivity requirement in this algebraic core.

For a Brown index \(i\ge4\), the square root is odd and \(a_i=(m_i-1)/2\) is a positive integer. Both \(a_i\) and \(-a_i-1\) satisfy \(x(x+1)=i!/4\), and neither is zero. Equality of two chosen integer representatives would force equality of the factorial values. Since the relevant factorials are strictly increasing, representative distinctness is valid even when the signs differ.

The four applications use respectively
\[
(u,v)=(a,c),\quad(a,-d),\quad(-b,c),\quad(-b,-d).
\]
Taking the appropriate positive or negative of \(Ru-v\) produces exactly the four displayed integers. Positivity is justified: \(Ra>c\), and \(Rb=Ra+R\ge c+3>d\), since \(R\ge2\). In fact the manuscript's weaker \(Rb\ge c+2\) is sufficient. The largest target is \(Rb+c\).

With \(F=i!/4\), the bounds \(b\le\sqrt F+1\) and \(c\le\sqrt{RF}\) imply, for \(F,R\ge1\),
\[
Rb+c\le R(\sqrt F+1)+\sqrt R\sqrt F\le3R\sqrt F.
\]
Consequently each common block product \(Q\), whose square divides its target, satisfies
\[
\log Q\le \tfrac14\log F+\tfrac12\log R+\tfrac12\log3.
\]
The asserted \(O(1)\) is therefore absolute and uniform.

The auxiliary gcd decomposition also holds. Each prime divisor of \(ab\) divides exactly one of \(a,b\) and exactly one of \(c,d\); because \(ab\mid cd\), its full exponent from \(ab\) occurs in its unique common gcd. Thus the four gcds have disjoint prime supports and product \(ab\). Dividing \(c,d\) by their respective gcd products gives positive coprime \(r,s\) with \(rs=R\).

The strengthened divisibility by \(g_{00}^2r\), for example, can be checked prime by prime. If a prime occurs to exponent \(e\) in \(g_{00}\) and to exponent \(h\) in \(r\), then \(v_p(a)=e\), \(v_p(c)=e+h\), and \(v_p(R)=h\). The identity shows valuation at least \(2e+h\) in \(Ra-c\). A prime occurring in \(r\) but not \(g_{00}\) already divides both \(Ra\) and \(c\) to its full required exponent. The other three refinements follow by the same signed substitutions. These facts are not needed to rescue a gap later in the proof.

## 3. C5.41: quantifiers, parity, and sharpness

The pairwise hypothesis must be understood as applying to every pair of row indices \(i\ne j\), whether or not the two sign vectors happen to have equal coordinate values. Under that interpretation, which is used explicitly in the displayed sum over \(i<j\), the proof is valid. Replacing the prose “distinct rows” by “rows with distinct indices” would remove a possible linguistic ambiguity.

Set \(T_0=M-w\ge0\) and \(\delta=w-E>0\). The aligned coordinate contributes \(K^2w\) to the squared norm. Other coordinates contribute nonnegative amounts, so
\[
K^2w\le KM+K(K-1)E.
\]
For \(K>0\), rearrangement gives
\[
K\delta\le M-E=T_0+\delta.
\]
The numerator and denominator in the stated ratio have the required signs: \(M-E\ge w-E>0\).

For odd \(K\), each residual coordinate sum is an odd integer, whose square is at least one. Its added contribution is \(T_0\). For \(K\ge3\), division by \(K-1\) gives \(K\delta\le T_0\). The even case gives \((K-1)\delta\le T_0\). The \(K=0\) and \(K=1\) cases are handled separately, without invalid division. In particular a singleton always obeys the real bound because its right side is \(1+T_0/\delta\).

The disagreement proof gives the exact factor \(4\lfloor K^2/4\rfloor\). Each unordered pair has disagreement weight at least \((M-E)/2\). Each residual coordinate contributes to at most \(\lfloor K^2/4\rfloor\) disagreeing unordered pairs, and the aligned coordinate contributes none.

For the sharp cap, write \(r=T_0/\delta\). Every admissible even \(K\) is at most \(1+r\); an admissible odd \(K\ge3\) is at most \(r\). The largest admissible value is therefore
\[
\max\{1,2\lfloor(1+r)/2\rfloor\},
\]
which is the displayed expression. Uniformly weighting coordinates indexed by subsets of size \(\lfloor K/2\rfloor\) gives residual pairwise correlation \(-1/(K-1)\) for even \(K\), and \(-1/K\) for odd \(K\). The stated construction therefore attains the cap. This is a claim about variable dimension and residual weights; the manuscript correctly does not assert sharpness for every fixed collection of weights.

## 4. C5.42: common modulus, valuations, signs, and constants

Freezing \(T=N!/4\) for the entire window is essential and is done correctly. Each full prime power \(q_p\mid T\) divides exactly one of two consecutive factors. The dyadic exponent is
\[
v_2(T)=v_2(N!)-2=N-s_2(N)-2,
\]
with no missing factor of two. For \(N\ge64\), this exponent is positive. The two signed representatives interchange the sides of every prime-power assignment, so exactly one representative is divisible by \(q_2\).

If assignments agree, the two representatives are congruent either to \(0\) or to \(-1\) modulo the full \(q_p\). The product of the agreeing full prime powers divides the nonzero integer difference. Distinctness of sign rows is unnecessary. The example using indices \(5,7\) and representatives \(5,35\) is correct: modulo \(5!/4=30\), both representatives select the \(5\)-block and neither selects the \(2\)- or \(3\)-block.

The independent factorization
\[
(x_i-x_j)(x_i+x_j+1)=(i!/4)(1-R)
\]
is exact. The sum of its two left factors is \(2x_i+1\), whose square is \(i!+1\); this is a unit at every prime \(p\le i\). Thus at most one left factor is divisible by such a prime. This includes \(p=2\), since \(2x_i+1\) is odd. Equal and unequal full assignments put the whole valuation in the asserted factor.

A minor expository clarification would be useful here: the window's row assignments were defined only for \(p\mid T\). The sentence discussing all \(p\le i\) is valid if the assignments are locally extended using \(i!/4\), or if that sentence is restricted to \(p\mid T\). This is not a gap in the counting argument, which only uses \(p\mid T\).

The signed height bound remains valid after orientation:
\[
|x_i|\le\sqrt{F_i}+1\le2\sqrt T\,e^{D/2},
\qquad
|x_i-x_j|\le4\sqrt T\,e^{D/2}.
\]
Consequently \(2\log|x_i-x_j|-\log T\le D+4\log2\). No estimate valid only for positive representatives is silently reused.

The numerical constants are conservative and correct. The function
\[
N\log2-\log N-3\log2-N/2
\]
has positive derivative on \(N\ge64\), and at \(64\) equals \(55\log2-32>0\). Hence \(w_2\ge N/2\). Also
\[
E\le N/10+4\log2\le N/4
\]
on the narrower windows. Since \(M-E>0\), lowering the denominator from \(w_2-E\) to \(N/2-E\) preserves the desired upper bound. The function
\[
\frac{N\log N-E}{N/2-E}
\]
increases with \(E<N/2\), and substitution of \(E=N/4\) gives \(4\log N-1\).

The reasoning is valid for empty and singleton windows. Existence of two solution indices is not used to obtain the stated window theorem.

## 5. C5.43: actual integer blocks and accumulated error

The shell blocks use length \(\ell_j=h_j+1\), so their closed integer span has \(H\le h_j\). This resolves the common off-by-one error of using an interval of span \(\ell_j\). The minima at the shell endpoint and at \(x=\lfloor X\rfloor\) prevent overlap, overshoot, or a missing final singleton. The monotonicity of \(t/\log(2t)\) ensures admissibility at every actual block start.

Since \(\ell_j>Y_j/(10\log(2Y_j))\), the number of blocks is strictly less than \(10\log(2Y_j)+1\). The shell bound is \(O((j+1)^2)\), and summing dyadic shells gives \(O((1+\log X)^3)\).

For the explicit adaptive estimate, let \(L=\log(2N_i)\). Then
\[
\frac{N_{i+1}-N_i}{N_i}>\frac1{10L}.
\]
Monotonicity of the logarithm and \(\log(1+u)\ge u-u^2/2\) give
\[
\log(2N_{i+1})-\log(2N_i)
\ge\frac1{10L}-\frac1{200L^2}.
\]
Using \((L+t)^3-L^3\ge3L^2t\) proves the displayed increment
\[
\log^3(2N_{i+1})-\log^3(2N_i)
\ge\frac3{10}L-\frac3{200}.
\]
After multiplication by \(40/3\), this exceeds the local cap.

To make the final-block convention completely explicit, take \(t\) to be the largest index with \(N_t\le x\). Sum the potential increments for \(i<t\), and bound the final block beginning at \(N_t\) separately, even when that block happens to end exactly at \(x\). Then the telescoping upper boundary is \(N_t\le x\), not \(x+1\). This supplies the precise interpretation of the manuscript's argument and proves its explicit bound for every integer \(x\ge64\). Monotonicity of the right side extends it to real \(X\ge64\).

For the asymptotic coefficient, Stirling's estimate and the digit-sum bound give
\[
M=NL-N+O(L),\quad w_2=(\log2)N+O(L),
\quad E=\theta N+O_\theta(N/L).
\]
Division by the positive denominator gives
\[
K(N)\le\frac{L}{\log2-\theta}+O_\theta(1).
\]
The two displayed logarithmic increments are correct, including the rounding contribution from \(h(N)+1\). The increment of \((\log N)^2\) is bounded below by a positive constant after a fixed threshold; hence there are \(O_\theta((\log X)^2)\) blocks. The \(O_\theta(1)\) local errors and the \(O_\theta(1)\) errors in the cubic potential therefore accumulate to \(O_\theta((\log X)^2)\), rather than an uncontrolled error. The final block contributes only \(O_\theta(\log X)\).

Optimizing the fixed parameter \(\theta\) at \((\log2)/2\) gives exactly \(4/[3(\log2)^2]\). No uniformity in a parameter tending to an endpoint is being assumed.

## 6. C5.44: compactness, multiplicity, and bad-prime losses

For a fixed prime, there are finitely many integral \(p\)-adic roots. Around a root \(\alpha\) of multiplicity \(m\), division by \((X-\alpha)^m\) gives a polynomial \(U_\alpha\) with nonzero value at \(\alpha\). Continuity and the ultrametric inequality make \(v_p(U_\alpha(z))\) constant on a sufficiently small ball. The balls can be chosen disjoint. On their compact complement, the continuous function \(P\) has no zero, so its absolute value is bounded away from zero and \(v_p(P(z))\) is bounded above.

Taking an integer \(C_p\) at least these finitely many bounds gives
\[
v_p(z-\alpha)
=\frac{v_p(P(z))-v_p(U_\alpha(\alpha))}{m}
\ge\frac{v_p(P(z))-C_p}{m}.
\]
If there are no integral roots, the high-valuation implication is vacuous. If \(P(z)=0\), choosing \(\alpha=z\) gives the stated infinite-valuation interpretation. In the factorial application, zero polynomial values never occur.

For primes outside
\[
c\,\operatorname{lc}(F)\,\operatorname{disc}(F),
\qquad F=\prod_\nu F_\nu,
\]
the radical has squarefree reduction and unit leading coefficient. A root residue belongs to one irreducible factor, lifts uniquely, and the other factors are units. Its multiplicity in \(P\) is the exponent of that factor. This proves the exact equality \(v_p(P(z))=m\,v_p(z-\alpha)\) and allows \(C_p=0\). Cross-factor resultants are indeed included in the radical discriminant.

The proof therefore loses only the fixed sum \(C_P=\sum C_p\log p\), even at primes whose factorial exponents grow linearly with \(N\). It does not discard those primes.

For complete literal coverage of the phrase “nonzero of degree \(d\),” a nonzero constant polynomial can be handled first by \(C_p=v_p(P)\). That avoids any convention about the discriminant of an empty radical. The lemma itself is valid in this case, and the later counting theorem only uses degree at least two.

## 7. C5.45: perfect powers and the repaired one-root statement

For sufficiently large \(n\), Bertrand's postulate gives \(p\in(n/2,n]\). Requiring \(n>2|cs|+4\) ensures \(p\nmid cs\) and \(v_p(n!)=1\). A solution would require
\[
1=v_p(sn!)=v_p(cQ(x)^r)=r\,v_p(Q(x)),
\]
which is impossible for integer \(r\ge2\). A solution cannot have \(Q(x)=0\), because \(sn!\ne0\). Constant or zero \(Q\) does not create an exception to the finite-index conclusion.

If \(P\) has degree \(d\ge2\) and only one distinct complex root \(\alpha\), the coefficient of \(X^{d-1}\) gives \(\alpha\in\mathbb Q\). Write \(\alpha=-b/a\) with \(\gcd(a,b)=1\). Then \(P=c(aX+b)^d\) for rational \(c\); primitivity of \((aX+b)^d\) and Gauss's lemma force \(c\in\mathbb Z\). This is a valid reduction to the perfect-power case.

The initially missing degree condition was a genuine standalone defect: for \(d=1\), \(P(X)=X\) and \(s=1\) give a witness \(x=n!\) for every index. The corrected manuscript expressly excludes that counterexample. Signs of \(c,s\) are irrelevant to the valuation proof.

## 8. C5.46: Vandermonde lower bound and one-prime gain

Choosing one witness for each index is sufficient. For all sufficiently large indices, distinct factorials and \(s\ne0\) force distinct witnesses, so the integer Vandermonde product is nonzero. Taking \(N\) past all prime divisors of \(s\) makes
\[
\sum_{p\le N} e_p\log p=\log(|s|N!)
\]
exact. Since \(e_p-E_p\le C_p\), the bounded-loss inequality \(S\ge M-C_P\) follows.

At a prime with \(E_p>0\), every witness is eligible for C5.44. Two assigned to the same root satisfy
\[
v_p(x_j-x_i)\ge
\min\{v_p(x_i-\alpha),v_p(x_j-\alpha)\}
\ge E_p/m_\alpha.
\]
Integer valuations cause no rounding loss when used as real lower bounds. Differences between groups have nonnegative valuation, so discarding them is safe.

Cauchy–Schwarz with the multiplicity weights gives
\[
\sum_\alpha k_\alpha^2/m_\alpha\ge k^2/d,
\qquad
\sum_\alpha k_\alpha/m_\alpha\le k.
\]
The coefficient \(k^2/d-k\) is nonnegative in the range \(k\ge d\) used when replacing \(S\) by \(M-C_P\). The separate treatment of \(k<d\) is necessary and present.

The prime \(p_0\) is fixed independently of \(N\), outside a fixed finite set and outside the prime divisors of \(s\). If there is no root modulo \(p_0\), divisibility of \(sn!\) by \(p_0\) eventually gives an immediate obstruction. Otherwise there are at most \(d\) root classes, so the retained class has \(k\ge K/d\). At a good prime each class lifts to a unique root. A root multiplicity is at most \(d-1\) when there are at least two distinct roots, even if only one of those roots lies in \(\mathbb Q_{p_0}\).

At this prime \(C_{p_0}=0\) and \(p_0\nmid s\), so its contribution to the baseline uses exactly \(W=v_{p_0}(N!)\log p_0\). Replacing that baseline contribution by the actual same-root contribution produces
\[
\frac W2\left[
\left(\frac1m-\frac1d\right)k^2+
\left(1-\frac1m\right)k
\right].
\]
The linear term is nonnegative. Thus the quadratic gain is valid and is not double counted with the baseline sum.

A fixed polynomial's leading term supplies \(|x|\le C|P(x)|^{1/d}\) for sufficiently large \(|P(x)|\), uniformly for both integer signs and for a nonmonic leading coefficient. One may take \(A=d\log(2C)\) after increasing \(C\ge1\). The upper bound on the Vandermonde product follows.

I expanded the comparison independently. It gives exactly
\[
k\left(\delta W-\frac{D+C_P+A}{d}\right)
\le(1-1/d)M-C_P-\frac{D+A}{d},
\]
with the signs and factors of \(d\) shown in the manuscript.

Finally \(W=c_0N+O_{p_0}(\log N)\) and
\(\delta\ge1/[d(d-1)]\). With \(D\le c_0N/[4(d-1)]\), the bracket is at least
\[
\frac{3c_0N}{4d(d-1)}-O_{P,s}(\log N)-\frac{C_P+A}{d},
\]
and hence at least \(c_0N/[2d(d-1)]\) eventually. This proves \(k=O_{P,s}(\log N)\), uniformly over the possible retained root multiplicities. If \(k<d\), then \(K\le dk<d^2\), already sufficient.

The shell argument uses actual integer block span at most \(\lfloor\eta Y/\log(2Y)\rfloor\), so the same monotonicity check as in C5.43 applies. There are \(O_{P,s}(\log Y)\) blocks and \(O_{P,s}(\log Y)\) indices per block, giving the claimed global cubic logarithm.

## 9. Published inputs and the limits of this review

The primary [BPZ arXiv text, Theorem 1.1 and Remark 1.4](https://arxiv.org/html/2204.08423v1) agrees with the manuscript's description. It treats fixed integral \(P\) of degree at least two, fixed nonzero integral \(s\), and counts indices in \([N,2N)\); its displayed exponent is \(33/34\), with the stated \(12\sqrt2-16+\varepsilon\) refinement. No monicity or squarefreeness assumption appears. The journal identification [DOI 10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021) was independently corroborated by the indexed Oxford repository journal pages. I did not re-prove or audit the full BPZ argument.

Gallagher's primary [“A larger sieve,” Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf), Acta Arithmetica 18 (1971), explicitly permits a finite set of prime-power moduli with von Mangoldt weights. Its indexed primary text supplied the theorem statement; direct PDF opens failed in this environment. The [journal record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/18/0/97714/a-larger-sieve) confirms the bibliographic identification.

For the Brown specialization, allowing one class at each dyadic level and two classes at each other prime-power level gives sums \(M\) and \((M+w_2)/2\). With interval log-length bounded by \((M+E)/2\), Gallagher's quotient simplifies to \((M-E)/(w_2-E)\). Nested prime-power levels are allowed; there is no requirement that those moduli be pairwise coprime. The self-contained proof in C5.41–C5.42 avoids relying on this external comparison for validity.

The newly derived bounds are stronger than the inherited published upper bound. This does not contradict BPZ's theorem; a stronger upper bound implies a weaker one. This review establishes neither novelty nor the absence of later or earlier literature containing an equivalent argument.

The finite computations performed here were limited to checking the four gcd targets and the refined divisibility for the actual pairs \((4,5),(4,7),(5,7)\), and checking the numerical margins at \(N=64\). They were consistency checks of the written inequalities, not a search establishing all Brown indices through any cutoff.

No Lean build or proof-kernel audit was performed by this reviewer. The manuscripts correctly distinguish their unbuilt algebraic drafts from the prime-block, logarithmic, and counting arguments. A written pass must not be relabeled as a formalized result on the strength of this report.

The count remains compatible with infinitely many very sparse indices. It does not give a largest Brown index, unconditional finiteness, the exact solution list, or a completed finite interval below a separate cutoff. Constants in C5.46 depend on the fixed data; there is no uniform theorem for varying polynomials, varying multipliers, or unbounded rational denominators.

## 10. Optional stronger consequences, outside the present verdict

These observations are not required repairs and do not change the verdict on the reviewed hashes. They should receive their own claim registration and independent review if promoted.

### 10.1 Finiteness when every complex root is multiple

C5.45 extends beyond scalar perfect powers. Suppose
\[
P=c\prod_\nu F_\nu^{e_\nu},
\qquad e_\nu\ge2
\]
for every nonconstant irreducible factor. This is equivalent in characteristic zero to having no simple complex root. For a prime \(p\nmid cs\),
\[
v_p(P(x))=\sum_\nu e_\nu v_p(F_\nu(x))
\]
can never equal one. Bertrand supplies a prime \(p\in(n/2,n]\) avoiding \(cs\) for all sufficiently large \(n\), while \(v_p(sn!)=1\). Thus there are only finitely many indices.

No discriminant restriction or \(p\)-adic compactness lemma is needed for this extension: all valuations in the sum are nonnegative integers. For example, \(P=X^2(X-1)^3\) is covered although its two multiplicities have gcd one, so it is not a scalar perfect power.

### 10.2 A smaller Brown leading coefficient from two coordinates

After dyadic orientation, partition rows by their sign at the \(3\)-coordinate. In each of the at most two classes, both coordinates are aligned. The norm proof works with aggregate aligned weight
\[
w_2+w_3=
\left(\log2+\tfrac12\log3\right)N+O(\log N).
\]
Set \(b=\log2+\tfrac12\log3\). For span \(\theta N/\log N\), each class has at most \((\log N)/(b-\theta)+O(1)\) rows, so the total local bound is twice this quantity. The same adaptive summation gives
\[
B(X)\le\frac{2}{3\theta(b-\theta)}(\log X)^3
+O((\log X)^2).
\]
Choosing \(\theta=b/2\) yields
\[
B(X)\le
\frac{8}{3(\log2+\tfrac12\log3)^2}(\log X)^3
+O((\log X)^2),
\]
whose leading coefficient is approximately \(1.7274622558\). The existing coefficient is valid and expressly not claimed optimal, so this is an optional refinement rather than a defect.

## 11. Final assessment

The only necessary statement repair found in this review was the explicit degree-at-least-two restriction in the standalone C5.45 one-root corollary; it has been applied and rechecked. The remaining wording suggestions concern explicit row-index quantification, the scope of the auxiliary valuation assignments, the constant-polynomial convention in C5.44, and a fully explicit last-block indexing convention. None changes the mathematical conclusions.

For the final SHA256 versions listed above, C5.40–C5.46 pass as unconditional written deductions. The claims should retain their distinction from inherited published results, finite arithmetic evidence, and formally checked theorems.

## 12. Final-text addendum after the clarity edits

**Addendum date:** 2026-12-10.
**Verdict:** the edits preserve **PASS for each of C5.40, C5.41, C5.42, C5.43, C5.44, C5.45, and C5.46**.

I reread both current manuscripts in full for this narrow final pass. I also reversed only the five declared edits in memory and recomputed the two SHA256 values. The reconstructed texts matched exactly the previously reviewed hashes in Section 1. Thus there were no undeclared textual changes between those reviewed versions and the versions below. No manuscript, registry, or Git state was modified by this reviewer.

### Final manuscript hashes covered by this addendum

| Manuscript | Final reviewed SHA256 |
|---|---|
| `branches/C-brown-index-count-r3.md` | `36ab3f7d3bf368b094d4d834b8aadcef577c36588f5ef0ff88a121c0c2421f3f` |
| `branches/C-polynomial-factorial-count-r3.md` | `6c31c4365a82d44581a44260573748eb37b7e27c567ef78c2a2f18971b98c6d5` |

These hashes supersede the earlier version hashes for identifying the final reviewed texts. Sections 1–11 retain the history and mathematical analysis of the preceding versions.

The four mathematical clarity edits are correct:

1. **C5.41 now quantifies over distinct row indices.** This makes the pairwise hypothesis exactly the one used in the norm expansion, without assuming injectivity of the vector assignment.
2. **The auxiliary C5.42 valuation check now uses \(p\mid T\).** Every referenced assignment is therefore defined, and the complete valuation allocation remains valid. This restricts only the scope of an auxiliary sentence; the window theorem and its proof are unchanged.
3. **C5.43 now defines the last block by the greatest \(t\) with \(N_t\le x\).** Summing the full blocks for \(i<t\) telescopes to \(N_t\le x\). The final block is handled separately even when it has full length, so the previously implicit boundary convention is now explicit.
4. **C5.44 now handles nonzero constant polynomials first.** Taking \(C_p=v_p(P)\) makes the strict high-valuation premise false and gives finitely supported nonnegative integer constants. The remaining proof then correctly assumes positive degree and needs no empty-radical discriminant convention.

The degree-at-least-two repair in C5.45 remains present in both the one-root statement and its proof.

The fifth edit changes the **Lean evidence-status paragraph**, from an unbuilt draft to a reported successful pinned auxiliary-module build and standard-axiom audit. That is a substantive update to the reported verification status, not a change to the written mathematical assertions or their dependencies. The paragraph still expressly excludes the prime-block construction, logarithmic estimates, and counting theorem from the Lean coverage. This reviewer did not rerun that build or audit, and this addendum does not certify the separately delegated full-project gate. The mathematical PASS verdict is independent of the outcome of that gate.

No further mathematical repair is required for these final texts. The distinction among inherited published results, the newly derived written counting arguments, finite checks, and formal verification is preserved.
