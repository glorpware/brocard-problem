# Independent literature and polynomial-scope review

Date: 2026-12-10. Baseline inspected: glorpware/brocard-problem, commit 1b9187c444631a7887f18b80a284ffe490832830.

## Status and scope

This is an independent mathematical and primary-source review. It does not edit the claims register, commit changes, or claim a Lean verification. No other agent's report was read.

The baseline AGENTS.md was read using git show. Its references to ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md point to files absent on this host; the parent confirmed that absence and instructed the review to continue. No abc assumption or December 2026 announcement is used below.

The source audit confirms the published Bui–Pratt–Zaharescu benchmark. Independently, the supplied Brown-number packing mechanism is consistent with the prime-power larger sieve. A weighted Vandermonde argument also appears to extend the cubic-logarithm bound to every fixed integer polynomial of degree at least two. The extension needs an actual multiplicity argument and control of excluded primes; a naive assertion that one good prime always suffices after deleting the bad primes is insufficient.

## 1. Published benchmark: exact hypotheses

Bui, Pratt and Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, Advances in Mathematics 422 (2023), article 109021, DOI [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021), Theorem 1.1, printed pp. 2–3, states

\[
\#\{N\le n<2N:\ s n!=P(x)\text{ for some }x\in\mathbb Z\}
\le C(P,s)N^{33/34}.
\]

Here \(P\in\mathbb Z[x]\) is fixed, \(\deg P\ge2\), \(s\in\mathbb Z\setminus\{0\}\) is fixed, and the inequality holds for every positive integer \(N\). There is no irreducibility, squarefreeness, monicity, positivity, or distinct-root hypothesis. This counts indices \(n\), not unrestricted tuples.

Remark 1.4, printed p. 3, gives the sharper exponent

\[
\alpha+\varepsilon,\qquad
\alpha=12\sqrt2-16=0.970562748\ldots ,
\]

for each sufficiently small fixed positive \(\varepsilon\), with a correspondingly dependent threshold. Thus the verified global consequence is \(O_{P,s,\varepsilon}(X^{\alpha+\varepsilon})\); the convenient displayed theorem gives \(O_{P,s}(X^{33/34})\). Brocard is \(P(x)=x^2-1,\ s=1\).

Primary copies checked:

- [Journal version of record, Oxford repository](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=1).
- [Authors' arXiv paper, 2204.08423v1](https://arxiv.org/pdf/2204.08423).
- [Authors' arXiv HTML](https://arxiv.org/html/2204.08423v1).

The preceding paragraph and formulas are a statement-level verification, not a reconstruction of the paper's full Padé-approximation proof.

### Literature since 2023

The following later primary sources were inspected for scope:

| Source | Material checked | Relevance to an unrestricted Brocard count |
| --- | --- | --- |
| A. Makki Naciri, *On the variant \(Q(n!)=P(x)\) of the Brocard–Ramanujan Diophantine equation*, Ramanujan J. 65 (2024), 1791–1798, [DOI and publisher abstract](https://link.springer.com/article/10.1007/s11139-024-00960-0) | Publisher abstract only; full article requires access | Finiteness under structural hypotheses on \(Q\) and a product of binary quadratic forms. The inspected abstract does not state a new unrestricted counting estimate. |
| A. Makki Naciri, *On the Brocard–Ramanujan equation with 7-free integers and prime powers*, Integers 25 (2025), A71, [primary journal PDF](https://math.colgate.edu/~integers/z71/z71.pdf#page=1), [DOI](https://doi.org/10.5281/zenodo.16881781) | Theorem 1 and surrounding definitions, pp. 1–2; later generalization inspected | Restricts \(x-1\) or \(x+1\) to a fixed power-free class or a bounded number of distinct prime divisors. It does not give an unrestricted count of all solution indices. |
| S. Novaković, *A note on some polynomial-factorial Diophantine equations*, Glasnik Matematički 60 (2025), 21–38, [journal PDF](https://hrcak.srce.hr/file/480955), [DOI](https://doi.org/10.3336/gm.60.1.02) | Introduction and main statements, especially Theorems 1.3, 1.5, 1.8, 1.10; BPZ citation | Various unconditional special cases and abc-conditional generalizations involving several factorials. Its introduction cites BPZ for counting. It does not supply a stronger unrestricted Brocard count in the inspected statements. |
| W. Takeda, *Brocard–Ramanujan problem for polynomials over finite fields*, Finite Fields Appl. 110 (2026), 102731, [DOI](https://doi.org/10.1016/j.ffa.2025.102731), [author publication page](https://sites.google.com/site/watarutakedamath/paper) | Publisher-indexed abstract and author record; full paper not retrieved | The ambient ring is a polynomial ring over a finite field. This is a different problem from counting integer indices in \(n!+1=m^2\). |

Searches also found the preprints arXiv:2606.23485 and arXiv:2609.37460. Their primary arXiv endpoints were inaccessible during this review, so no theorem from them is imported. The former concerns a structural sieve; the latter concerns factorial valuations according to secondary search metadata. Those descriptions are leads, not verified theorem inputs.

The defensible literature conclusion is: **the strongest published unconditional unrestricted benchmark directly verified in this review is BPZ's \(X^{12\sqrt2-16+\varepsilon}\) bound.** Targeted searches through 2026-12-10 did not locate a later primary source proving a stronger unrestricted count. This is not an exhaustive bibliographic certification and makes no priority claim for the proposed cubic-logarithm estimate.

## 2. Gallagher's theorem and the Brown-number packing

Gallagher's original paper is [*A larger sieve*, Acta Arith. 18 (1971), 77–81](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1), [DOI 10.4064/aa-18-1-77-81](https://doi.org/10.4064/aa-18-1-77-81). Theorem 1, pp. 77–78, permits a finite set of prime-power moduli. If the retained set in an interval of length \(B\) occupies at most \(g(q)\) classes modulo each selected \(q\), its size is at most

\[
\frac{\sum_q\Lambda(q)-\log B}
     {\sum_q\Lambda(q)/g(q)-\log B},
\]

provided the denominator is positive. The weight for \(q=p^j\) is \(\Lambda(q)=\log p\).

To obtain weight \(E\log p\), one can select all \(p,p^2,\ldots,p^E\). Equivalently, a direct Vandermonde proof can use divisibility by the maximal power \(p^E\). Selecting only \(p^E\) while silently replacing Gallagher's weight by \(E\log p\) needs that separate coprime-modulus/determinant justification.

### Direct reconstruction of the supplied quadratic mechanism

The following is an independent derivation, not a theorem attributed to Gallagher or BPZ.

Let \(N\ge4\), \(0\le H\le N\), and suppose \(n_i\in[N,N+H]\) are distinct Brown indices, so \(m_i^2=n_i!+1\) with \(m_i>0\). Put

\[
F=N!/4,\quad E=v_2(N!),\quad
w_p=v_p(F)\log p,\quad W=\log F.
\]

Choose \(r_i\in\{m_i,-m_i\}\) with \(r_i\equiv1\pmod4\), and set

\[
u_i=(r_i-1)/2,\qquad v_i=(r_i+1)/2.
\]

Then \(u_i v_i=n_i!/4\), \(v_i-u_i=1\), and \(\gcd(u_i,v_i)=1\), with the gcd understood for absolute values. The entire \(p\)-power in \(F\) belongs to exactly one side. The \(2\)-power always belongs to \(u_i\). Let \(\epsilon_i(p)\in\{+1,-1\}\) record the side, and form \(z_i(p)=\sqrt{w_p}\epsilon_i(p)\).

For \(i\ne j\), the product of those prime powers on the same side for both indices divides \(u_i-u_j\). The signed choices remain distinct, because their absolute values are distinct. Consequently

\[
\frac{W+\langle z_i,z_j\rangle}{2}
\le \log|u_i-u_j|
\le \log\sqrt{(N+H)!+1}.
\]

It follows that

\[
\langle z_i,z_j\rangle
\le \log\frac{(N+H)!+1}{N!/4}
\le H\log(2N)+4\log2.
\]

Thus the supplied pairwise inequality has the correct direction and scale.

The common \(2\)-coordinate has squared norm

\[
w_2=(E-2)\log2.
\]

Deleting that coordinate gives vectors \(y_i\) of squared norm

\[
W_{\rm odd}=W-w_2=\log(N!)-E\log2,
\]

and, for \(i\ne j\),

\[
\langle y_i,y_j\rangle
\le H\log(2N)+4\log2-w_2.
\]

If \(D=w_2-H\log(2N)-4\log2>0\), summing inner products yields

\[
0\le \Big\|\sum_i y_i\Big\|^2
\le K W_{\rm odd}-K(K-1)D,
\qquad
K\le1+\frac{W_{\rm odd}}D.
\]

Since \(E=N+O(\log N)\), \(H=cN/\log(2N)\) with any sufficiently small fixed \(c<\log2\) gives \(D\gg N\) and \(K=O(\log N)\). Covering a dyadic interval requires \(O(\log N)\) windows; summing dyadic intervals gives \(O((1+\log X)^3)\).

No unsupported step was found in this reconstruction. In particular, the orientation is applied to the signed root before defining the two consecutive factors, and absolute values are used for their sizes. Treating both factors as positive after the sign change would be an error, but positivity is unnecessary.

The same quadratic argument can be expressed as a Vandermonde/larger-sieve calculation: retain at most two root classes at each odd prime power and first restrict to one suitably deep \(2\)-adic class. The extra single-class mass at \(2\) supplies the positive denominator that is absent from an ungrouped degree-two estimate.

## 3. Why a naive generalization is not yet justified

Three points must be checked before asserting a polynomial extension.

1. **Repeated roots change the lifting depth.** For \(P(x)=x^2\), the solutions of \(P(x)\equiv0\pmod{p^E}\) occupy \(p^{\lfloor E/2\rfloor}\) classes modulo \(p^E\), not at most two. The useful single class is modulo \(p^{\lceil E/2\rceil}\). A root with multiplicity \(e\) supplies depth about \(E/e\), not \(E\).

2. **Bad primes have linear mass.** For any fixed finite set \(\mathcal B\),

   \[
   \sum_{p\in\mathcal B}v_p(N!)\log p
   =N\sum_{p\in\mathcal B}\frac{\log p}{p-1}
     +O_{\mathcal B}(\log N).
   \]

   Deleting them incurs an \(O(N)\) loss, not an \(O(1)\) loss. That is exactly the scale of a proposed one-prime gain.

3. **The selected root must have multiplicity smaller than the total degree.** If all roots coalesce into one root of multiplicity \(d\), grouping gives depth \(E/d\), equal to the archimedean \(d\)-th-root scale. There is no strict improvement from that grouping alone.

For a concrete one-prime failure, take \(P(x)=x(x-2)\), \(d=2\). Delete the bad prime \(2\), and group at the good prime \(3\). Before allowing any positive window length, the leading denominator increment is

\[
\frac{\log3}{4}N-\frac{\log2}{2}N<0.
\]

Thus “choose any one good prime and delete the bad primes” does not establish positivity. This is a failure of that proposed estimate, not a counterexample to the counting conclusion. One can retain bad-prime information with a stronger local lemma, or use the finite-prime repair proved next.

## 4. A complete finite-prime Vandermonde repair

### Proposed unconditional statement

For each fixed \(P\in\mathbb Z[x]\) of degree \(d\ge2\) and fixed nonzero \(s\in\mathbb Z\), the following independently derived argument proves the candidate bound

\[
\#\{n\le X:\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
\ll_{P,s}(1+\log X)^3.
\]

This statement is a written mathematical deduction in this review. It is not attributed to a published paper, not formally verified, and not a priority claim. It should receive independent proof review before promotion in the claims register.

### 4.1 Factorization and the finite exceptional set

By factorization over \(\mathbb Q\) and Gauss's lemma, write

\[
P(x)=c\prod_{j=1}^t f_j(x)^{e_j},
\qquad
d=\sum_{j=1}^t e_jd_j,\quad d_j=\deg f_j,
\]

where \(c\in\mathbb Z\setminus\{0\}\), the \(f_j\in\mathbb Z[x]\) are distinct primitive irreducible polynomials, and \(e_j\ge1\).

Let \(\mathcal B\) contain every prime dividing \(cs\), every leading coefficient, every nonzero discriminant of \(f_j\), and every nonzero pairwise resultant \({\rm Res}(f_i,f_j)\). For degree-one factors one may use \({\rm Res}(f_j,f_j')\) instead of a discriminant convention. This is a finite set depending only on \(P,s\).

At \(p\notin\mathcal B\), the reductions of the \(f_j\) are squarefree, have their expected degrees, and share no root. Every root of \(P\) modulo \(p\) belongs to exactly one \(f_j\), has multiplicity \(e_j\), and lifts uniquely as a root of \(f_j\) to every power of \(p\).

The elementary lifting assertion follows inductively from

\[
f(a+p^k t)\equiv f(a)+p^k t f'(a)\pmod{p^{k+1}}.
\]

If \(f'(a)\) is a unit modulo \(p\), exactly one \(t\bmod p\) produces the next lift.

### 4.2 Local labels and the weighted collision estimate

Choose \(K\) distinct solution indices in \([N,N+H]\), and one corresponding integer \(x_i\) for each index. For \(N\ge2\) these \(x_i\) are distinct, since \(P(x_i)=s n_i!\) and factorial is strictly increasing there. Let

\[
\Delta=\prod_{i<j}(x_i-x_j)\ne0,\qquad E_p=v_p(N!).
\]

For each good prime \(p\le N\), label \(x_i\) by the unique simple root of some \(f_j\bmod p\) to which it reduces. Let \(e_a\) denote the multiplicity attached to label \(a\), and \(k_a\) its occupancy. The sum of the label multiplicities is at most \(d\).

For a solution with label \(a\), all other factors are \(p\)-adic units, so

\[
e_a v_p(f_j(x_i))=v_p(P(x_i))\ge E_p.
\]

Unique lifting then puts every member of that label in the same class modulo \(p^{\lceil E_p/e_a\rceil}\). Therefore

\[
v_p(\Delta)
\ge\sum_a\binom{k_a}{2}\frac{E_p}{e_a}.
\]

Weighted Cauchy–Schwarz gives

\[
\sum_a\frac{k_a^2}{e_a}\ge
\frac{K^2}{\sum_a e_a}\ge \frac{K^2}{d},
\qquad
\sum_a\frac{k_a}{e_a}\le K,
\]

and hence

\[
2v_p(\Delta)\ge E_p\left(\frac{K^2}{d}-K\right).
\tag{4.1}
\]

This preserves the correct \(1/d\) leading coefficient even when root multiplicities differ. Replacing every \(e_a\) by the largest multiplicity before applying Cauchy–Schwarz can lose that coefficient and is not an adequate substitute.

### 4.3 Grouping at finitely many good primes

Assume first that \(P\) has at least two distinct complex roots. Then

\[
e_*=\max_j e_j<d,\qquad
\delta=\frac1{e_*}-\frac1d>0.
\]

Fix a finite set \(S\) of good primes. Partition the solution set by its root label at every \(p\in S\). There are at most \(d^{|S|}\) groups, independently of \(N\).

Within one group all \(K\) points share a label at \(p\in S\), so

\[
2v_p(\Delta)\ge \frac{E_p}{e_a}K(K-1)
\ge E_p\left[\left(\frac1d+\delta\right)K^2-K\right].
\tag{4.2}
\]

Put

\[
L=\log(N!),\qquad
F_N=\sum_{\substack{p\le N\\p\notin\mathcal B}}E_p\log p,
\qquad
L_S=\sum_{p\in S}E_p\log p.
\]

Combining (4.1) and (4.2), and discarding the nonnegative bad-prime valuations of the integer \(\Delta\), yields

\[
2\log|\Delta|
\ge K^2\left(\frac{F_N}{d}+\delta L_S\right)-K F_N.
\tag{4.3}
\]

### 4.4 Archimedean size and the exact denominator

Polynomial growth supplies a constant \(C=C(P,s)\ge1\) such that every solution satisfies

\[
|x|\le C(n!)^{1/d}.
\]

Increasing \(C\) absorbs the finitely many bounded values of \(x\). Thus all the chosen \(x_i\) lie in an interval of length

\[
B_N=2C((N+H)!)^{1/d},\qquad
b_N=\log B_N=\frac1d\log((N+H)!)+\log(2C).
\]

The elementary Vandermonde upper bound is

\[
2\log|\Delta|\le K(K-1)b_N.
\tag{4.4}
\]

From (4.3)–(4.4), if

\[
D_N=\frac{F_N}{d}+\delta L_S-b_N>0,
\]

then

\[
K D_N\le F_N-b_N,\qquad
K\le\frac{F_N-b_N}{D_N}.
\tag{4.5}
\]

This is the exact comparison that must be made before claiming a one-prime or finite-prime gain.

### 4.5 Choosing the finite set once and for all

Define

\[
C_{\mathcal B}=\sum_{p\in\mathcal B}\frac{\log p}{p-1},
\qquad
C_S=\sum_{p\in S}\frac{\log p}{p-1}.
\]

Legendre's formula gives

\[
L-F_N\le NC_{\mathcal B},\qquad
L_S=NC_S+O_S(\log N).
\]

The sum \(\sum_p\log p/(p-1)\) diverges. No prime number theorem is needed: for integers \(T\ge2\),

\[
\log(T!)=\sum_{p\le T}v_p(T!)\log p
\le T\sum_{p\le T}\frac{\log p}{p-1},
\]

while \(\log(T!)/T\to\infty\). Removing the fixed finite set \(\mathcal B\) preserves divergence.

Choose \(S\), depending only on \(P,s\), large enough that

\[
\delta C_S>\frac{C_{\mathcal B}+1}{d}+2.
\tag{4.6}
\]

If a selected prime has no root label, there are no solution indices beyond that prime, and the conclusion already holds. Otherwise the partition above is available.

Take

\[
H=\left\lfloor\frac N{\log(2N)}\right\rfloor.
\]

For sufficiently large \(N\), \(H\le N\) and

\[
\log((N+H)!)-\log(N!)\le H\log(2N)\le N.
\]

Consequently

\[
\begin{aligned}
D_N
&=\delta L_S-\frac{L-F_N}{d}
  -\frac{\log((N+H)!)-L}{d}-\log(2C)\\
&\ge N\left(\delta C_S-\frac{C_{\mathcal B}+1}{d}\right)
  -O_{P,s,S}(\log N)
\ge N
\end{aligned}
\]

once \(N\) exceeds a fixed threshold. Equation (4.5) now gives

\[
K\le \frac{F_N}{N}\le\frac{\log(N!)}N\le\log N.
\]

Multiplying by the fixed number \(d^{|S|}\) of groups proves

\[
\#\{N\le n\le N+H:\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
\ll_{P,s}\log N.
\tag{4.7}
\]

The constants can be very large; they are fixed because \(P,s\) are fixed.

### 4.6 Covering and the one-distinct-root exception

Each dyadic interval \([M,2M)\) can be covered by \(O(\log M)\) integer windows of length at most the length allowed in (4.7). The count in the dyadic interval is therefore \(O_{P,s}((\log M)^2)\). Summing over dyadic intervals up to \(X\) gives \(O_{P,s}((1+\log X)^3)\).

If \(P\) has only one distinct complex root, that root is rational: it equals \(-a_{d-1}/(d a_d)\). Clearing its fixed denominator writes the equation in the form

\[
A(vx-u)^d=B s n!
\]

with fixed nonzero integers \(A,B,v\) and fixed integer \(u\). For sufficiently large \(n\), Bertrand's postulate supplies a prime \(p\in(n/2,n]\) avoiding \(ABs\). The left-hand valuation is a multiple of \(d\), while the right-hand valuation is \(1\), a contradiction. Hence this exceptional case has only finitely many indices.

More generally, \(P=cQ^k\) with \(k\ge2\) is already eventually impossible by the same prime valuation argument after clearing fixed denominators. Also, if every root multiplicity \(e_j\) is at least two, a sufficiently large prime in \((n/2,n]\), outside \(\mathcal B\), gives an immediate contradiction. These special cases do not obstruct the general counting statement.

## 5. Scope, limitations, and the first unsupported step

| Issue | Correct treatment | First failure in an unchecked shortcut |
| --- | --- | --- |
| Squarefree \(P\), all primes good | One selected prime produces a strict \(E_p(1-1/d)\)-type gain; a sufficiently short window works. | No failure identified once the root-lifting and positive-denominator calculations are supplied. |
| Squarefree \(P\), bad primes simply discarded | Compare the selected-prime coefficient against the entire excluded mass. Use sufficiently many fixed good primes, or prove a stronger bad-prime clustering lemma. | Declaring that any one good prime supplies enough gain. |
| Repeated roots | Use root labels with multiplicities and weighted Cauchy–Schwarz, as in (4.1). | Claiming at most \(d\) classes modulo \(p^{E_p}\), or depth \(E_p\) at a root of multiplicity \(e>1\). |
| One distinct root | Separate it and use the large prime of factorial valuation one. | Claiming the grouped depth is strictly better than \(E_p/d\). |
| Nonmonic leading coefficient | Put its prime divisors in \(\mathcal B\); use the polynomial growth constant in the archimedean bound. | Treating every prime as a good simple-root prime without excluding leading-coefficient divisors. |
| Rational coefficients / denominator-clearing substitutions | Multiply by a fixed common denominator and absorb it into \(s\) and \(\mathcal B\). | Allowing denominators depending on \(N\) while still claiming a fixed exceptional set or fixed implied constant. |
| Primes dividing resultants | Exclude them or supply a separate local estimate. At good primes, exactly one factor vanishes. | Adding factor valuations as if the factors were pairwise \(p\)-adically coprime at those primes. |
| \(P\) or \(s\) varying with \(X\) | The proof above asserts no uniformity in such variation. | Treating \(d^{|S|}\), the exceptional set, or the threshold as absolute. |

The resulting scope is all fixed \(P\in\mathbb Z[x]\) of degree at least two and fixed \(s\ne0\), with integer \(x\). Fixed rational coefficients can also be included by clearing denominators. The proof is unconditional and uses elementary factorization, unique lifting of simple roots, weighted Cauchy–Schwarz, valuations of factorials, and a Vandermonde product. It neither proves finiteness for the remaining Brocard case nor provides a bound on the largest possible solution.

The finite-prime grouping is a repair to the unsupported arbitrary-one-good-prime step; it is not an external theorem being cited. A one-good-prime proof of the full scope may be possible by retaining bad-prime clusters with bounded precision losses, but that stronger local lemma was not needed or assumed here.

## 6. Retrieval ledger for the integrating agent

The following references were generated by this review's web retrievals. The parent should open the corresponding primary URL or ref before citing it in its own answer.

| Primary source | Retrieved web refs | Exact inspected location |
| --- | --- | --- |
| BPZ journal version | turn454125262view0; turn440954633view1 | Theorem 1.1, printed pp. 2–3; Remark 1.4, p. 3; latter ref is a find result containing the complete statement. |
| BPZ arXiv PDF | turn955601930view1 | PDF p. 2, Theorem 1.1 and Remark 1.4; PDF p. 5, reduction handling nonmonic coefficients. |
| BPZ arXiv HTML | turn955601930view2; turn454125262view3 | Theorem 1.1 and Remark 1.4. |
| Gallagher original paper | turn752620233view0 | Theorem 1 and proof, printed pp. 77–78. The indexed PDF begins with the previous article's final page. |
| Gallagher publisher record | turn752620233view1 | Bibliographic details and DOI. |
| Naciri 2025 | turn565396042view0 | Theorem 1, journal PDF pp. 1–2. |
| Novaković 2025 | turn440954633view0; turn385435305view3; turn385435305view4 | Introduction, main theorem statements, and BPZ reference. |
| Naciri 2024 | turn565396042view1 | Publisher abstract, subscription preview. |
| Takeda 2026 | turn199561132search9; turn565396042view3 | Publisher-indexed abstract and author's publication record; no full-paper theorem is used. |

Search terms included the exact BPZ title, Brocard counting solutions with 2024–2026 date constraints, polynomial-factorial with counting/sieve/polylogarithmic, factorial with larger sieve, Brocard with Vandermonde, and exact titles of relevant later works. Searches returned unrelated Brocard geometry and prime-gap material; those were not used as evidence about the factorial equation.
