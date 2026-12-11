# Brown-number counting: primary literature and polynomial scope

Date of search and derivation: 2026-12-10.
Baseline: 1b9187c444631a7887f18b80a284ffe490832830.

This report verifies the published benchmark, compares relevant counting
machinery, and records an independently developed polynomial extension.
The derivation was made without receiving the coordinator's Brown-number
proof or its verdict. It is an author's source and scope report, not the
independent hostile-referee verdict on either manuscript.

The complete polynomial proof candidate is
[Polynomial–factorial counting from a congruence determinant](../../branches/C-polynomial-factorial-count-fourier.md).
It has explicit constants and an elementary proof of every new inequality.
The candidate is unconditional; no abc assumption or announced December
2026 theorem is used. The project-level standing hypotheses are therefore
irrelevant to these deductions.

## Findings

The version of record of Bui–Pratt–Zaharescu was located in the Oxford
Research Archive and compared with arXiv:2204.08423v1. The journal volume
is **422**, article **109021**, not 426. Theorem 1.1 begins on printed p. 2
and its displayed inequality continues on p. 3; Remark 1.4 is on p. 3.
The equivalent material is on p. 2 of the arXiv version. [BPZ]

The checked theorem covers every fixed integer polynomial of degree at least
two, with every fixed nonzero integer multiplier. Neither monicity,
squarefreeness nor irreducibility is assumed. The sharper exponent in
Remark 1.4 includes a fixed positive epsilon, whose dependence cannot be
discarded.

An elementary route to a polylogarithmic candidate survives the polynomial
scope analysis. Its essential improvement over a naive root-counting sieve
is to retain the **whole factorial modulus** in an evaluation determinant.
One then measures the extra divisibility from one good prime in the
resulting nonzero integer quotient. This handles bad primes, nonmonic
coefficients and repeated polynomial roots in one argument.

The search did not identify a later verified general counting theorem that
supersedes the checked BPZ exponent. This is a statement about the sources
actually retrieved, not a proof of bibliographic completeness or priority.
Several 2026 arXiv leads remained accessible only as indexed abstracts.
No novelty claim is warranted by this search.

## The published theorem: exact scope

For fixed \(P\in\mathbb Z[X]\), \(\deg P=r\ge2\), and
\(s\in\mathbb Z\setminus\{0\}\), BPZ Theorem 1.1 gives
\[
\#\{N\le n<2N:\ s\,n!=P(x)\text{ for some }x\in\mathbb Z\}
\le C(P,s)N^{33/34}
\qquad(N\in\mathbb Z_{>0}).
\tag{L1}
\]
Remark 1.4 replaces the exponent by
\[
12\sqrt2-16+\varepsilon
\tag{L2}
\]
for fixed sufficiently small \(\varepsilon>0\), with the threshold and
implied constant depending on \(\varepsilon\). Proposition 3.2, printed
p. 7, uses the equivalent parameter restriction
\(\theta\le17-12\sqrt2-\varepsilon\). The depressed-polynomial hypothesis
in intermediate propositions is removed in the proof of Theorem 1.1.
Their construction uses simultaneous Diophantine approximation and Padé
polynomials. [BPZ]

The numerical values below are direct evaluations:
\[
\frac{33}{34}=0.9705882352941176\ldots,\qquad
12\sqrt2-16=0.9705627484771406\ldots.
\]
Thus the improvement from the latter base exponent is approximately
\(2.5486817\cdot10^{-5}\), before adding \(\varepsilon\).
An endpoint bound with exponent exactly \(12\sqrt2-16\) is not supplied
by the quoted remark.

Both (L1) and (L2) count indices, not all possible \(x\). For a fixed
degree \(r\), an index has at most \(r\) integer representatives. Dyadic
summation preserves a positive power exponent. Rational coefficients or a
fixed rational multiplier can be cleared by multiplication by a fixed
common denominator; this is an elementary extension, rather than an
extra hypothesis in the published statement.

## Literature after 2023: what was actually checked

The entries below are primary publications or primary preprint records.
The final column records the depth of this session's inspection. It is
not an independent verification of those papers' proofs.

| Work | Relation to unrestricted \(P(x)=s\,n!\) counting | Inspection in this session |
|---|---|---|
| Makki Naciri, *On the variant \(Q(n!)=P(x)\) of the Brocard–Ramanujan Diophantine equation*, Ramanujan Journal 65 (2024), 1791–1798, DOI 10.1007/s11139-024-00960-0 | Finiteness for a structured product of homogeneous quadratic forms and a polynomial \(Q\) having zero as a root of odd multiplicity. The displayed abstract does not give a general counting estimate of the form under review. | Publisher abstract and bibliographic record. [N24] |
| Baczkowski–Novaković, *Some Diophantine equations involving arithmetic functions and Bhargava factorials*, Colloquium Mathematicum 177 (2024), 21–30, DOI 10.4064/cm9443-11-2024 | Equations equating products of factorials with arithmetic functions of factorials; additional Bhargava-factorial cases. | Publisher abstract; full text was not accessed. [BN24] |
| Novaković, *A note on some polynomial-factorial Diophantine equations*, Glasnik Matematički 60 (2025), 21–38, DOI 10.3336/gm.60.1.02; arXiv:2308.11002 | Studies broader products and polynomial equations, with both restricted unconditional results and explicitly conditional statements. Its introduction cites BPZ's general counting progress. It does not provide a general replacement count in the theorem statements inspected. | Journal PDF introduction and main theorem statements, especially Theorem 1.5; proof sections sampled for scope, not independently audited. [N25a] |
| Makki Naciri, *On the Brocard–Ramanujan Equation with 7-Free Integers and Prime Powers*, Integers 25 (2025), A71, DOI 10.5281/zenodo.16881781 | Restricts one adjacent factor \(x-1\) or \(x+1\) to a fixed power-free or bounded-prime-support class. Such restrictions are not part of the unrestricted count. | Primary journal PDF, Theorem 1 and generalization in Theorem 2. [N25b] |
| Novaković, *Diophantine equations involving powers of factorials*, Mathematica Bohemica, online 8 September 2026, DOI 10.21136/MB.2026.0151-25 | Equations comparing powers of factorials and ordinary powers. This is a different equation family. | Publisher abstract and references. [N26] |
| Ma Yicen, *Weighted equidistribution of factorial prime valuations in fixed power bands*, arXiv:2609.37460, 27 September 2026 | Indexed abstract advertises prime-valuation distribution and a necessary capacity condition for infinite solution families. | Primary arXiv search record only; opening abstract, HTML, and PDF failed. No theorem or proof from this preprint is used. [Y26] |
| Leandro Vieira Peixoto, *The Brocard Problem: Structural Invariants, p-Adic Density, and the Generative Sieve*, arXiv:2606.23485, 22 June 2026 | Indexed abstract advertises structural reformulations and a computational sieve. | Primary arXiv search record only; full text was inaccessible. No theorem or priority conclusion is drawn from it. [P26] |

The primary dates were distinguished from inconsistent aggregation dates.
For example, the 2025 Glasnik record has a portal date in November 2026
as well as the article's publication date of 10 June 2025. The latter is
the publication date relevant to the citation. [N25a]

Searches covered the exact BPZ title and DOI, “polynomial-factorial” with
2024–2026 and counting terms, Brocard/Ramanujan with logarithmic or
polylogarithmic counting terms, larger-sieve and Vandermonde terms, and
author publication leads. Both available search engines were used, with
the stronger engine used for the primary-source and recent-literature
checks. Secondary summaries and AI research logs were treated as leads,
not as mathematical evidence.

A 2024 DOI surfaced in a secondary citation result as if it belonged to
Takeda's *On the finiteness of solutions for polynomial-factorial
Diophantine equations*. The DOI 10.1007/s41980-024-00906-8 instead concerns
*Product of Factorials Equal Another Product of Factorials*; it was not
used as an updated version of the older finiteness paper. This illustrates
why titles, identifiers and primary records must be matched rather than
copied from citation snippets.

## Comparison with the larger sieve

Gallagher's Theorem 1 allows a finite collection \(\mathcal S\) of prime
powers. If a set of integers in an interval of length \(B\) occupies at
most \(g(q)\) residue classes modulo each \(q\in\mathcal S\), then its
cardinality is at most
\[
\frac{\sum_{q\in\mathcal S}\Lambda(q)-\log B}
     {\sum_{q\in\mathcal S}\Lambda(q)/g(q)-\log B},
\tag{S1}
\]
provided the denominator is positive. Here
\(\Lambda(p^j)=\log p\). The proof sums collisions of residue classes and
uses the sizes of nonzero pairwise differences. [G]

For a squarefree polynomial and good primes, a congruence
\(N!\mid P(x)\) puts \(x\) in at most \(r\) classes modulo each
\(p^j\), \(j\le v_p(N!)\). Summing all these levels supplies a leading
weight about \(\log(N!)/r\). But a solution with
\(n\in[N,N+H]\) has size about \(((N+H)!)^{1/r}\), whose logarithm is
at least this scale. Consequently, a positive denominator cannot be
claimed merely from the unconditioned \(r\)-class estimate.

Conditioning on one good prime's root changes the number of classes at
all its relevant levels from at most \(r\) to one, in the squarefree case.
The extra logarithmic weight is of order \(N\), whereas increasing the
factorial index across a window costs order \(H\log N\) in the size bound.
This explains why \(H\) of order \(N/\log N\) is a natural window length.
The remaining counting cost is of order \(\log(N!)/N=O(\log N)\).
These observations are deductions in this report, not claims quoted from
Gallagher.

### The first unsupported steps in naive implementations

There are two separate problems.

First, a degree-\(r\) polynomial need not have at most \(r\) roots modulo
\(p^E\). For example,
\[
X^2\equiv0\pmod {p^E}
\]
has \(p^{\lfloor E/2\rfloor}\) residue classes modulo \(p^E\).
The same obstruction occurs near a repeated factor of a polynomial with
several distinct roots. Counting roots modulo a prime and then asserting
the same count at every prime-power level is invalid without simple-root
hypotheses.

Second, discarding a fixed finite set of bad primes does not produce a
bounded loss in the logarithm of a factorial. For each fixed prime \(q\),
\[
v_q(N!)\log q=
\frac{\log q}{q-1}N+O_q(\log N).
\tag{S2}
\]
For the polynomial \(X^2-1\), discarding \(2\) loses
\((\log2)N/2+O(\log N)\) in the normalized baseline. Conditioning only at
\(3\) supplies \((\log3)N/4+O(\log N)\). Since
\(\log3/4<\log2/2\), that particular incomplete argument has no positive
margin. This does not refute a correctly handled larger sieve; it identifies
why ignoring bad primes and retaining only that gain is insufficient.

One can in principle condition on a fixed finite set of good primes large
enough to recover the omitted loss. A cleaner route is the evaluation
determinant below, which never omits the bad-prime part of the modulus.

## Konyagin–Steger and the evaluation-basis bound

The proof of Theorem 3 in Konyagin–Steger explicitly changes columns of a
Vandermonde matrix to polynomial multiples and compares divisibility
with the product of pairwise differences. Coppersmith's own lecture
displays the basis \(X^iP(X)^j\), describes the resulting integer
determinant divisibility, and attributes the existential construction to
Konyagin–Steger. [KS, C]

For this application, a useful exact version is as follows. For distinct
integers \(x_1,\ldots,x_k\) with \(M\mid P(x_i)\), write
\[
D=\prod_{i<j}(x_j-x_i),\qquad
J=\sum_{j=0}^{k-1}\lfloor j/r\rfloor.
\]
The basis
\[
q_j(X)=X^{j-r\lfloor j/r\rfloor}P(X)^{\lfloor j/r\rfloor}
\]
has degree \(j\) and leading coefficient \(a^{\lfloor j/r\rfloor}\).
Factoring \(M^{\lfloor j/r\rfloor}\) from each evaluation column gives
\[
M^J\mid a^JD.
\tag{V1}
\]
This elementary identity is proved in full in the companion manuscript.
No nondegeneracy assumption is needed on any reduction of \(P\).

Without an additional local condition, (V1) has the same degree-\(r\)
size threshold as the unconditioned larger-sieve comparison. Its benefit
here is that it gives a **nonzero integer quotient**
\[
U=a^JD/M^J.
\tag{V2}
\]
It is in this quotient that the extra valuation from the conditioned prime
is measured. This is the step that preserves the whole factorial baseline
while avoiding double counting.

## Polynomial scope: independent derivation

Here is the argument in a form that exposes the required assumptions.
The companion manuscript supplies the exact constants and every transition.

Factor
\[
P=c\prod_j F_j^{e_j},\qquad R=\prod_jF_j,\qquad \deg P=r,
\]
with primitive distinct irreducible \(F_j\in\mathbb Z[X]\).
If \(R\) has degree at least two, then \(e_*=\max_j e_j<r\).
Choose a fixed prime
\[
p\nmid a\,\operatorname{disc}(R).
\]
If \(R\) has no root modulo \(p\), all sufficiently large indices are
excluded. Otherwise divide the integer representatives into at most
\(\deg R\) root classes modulo \(p\).

In one class, suppose the root belongs to \(F_j\), with multiplicity \(e=e_j\).
For \(E=v_p(N!)\), simple-root lifting applied to \(F_j\), not to \(P\),
shows that every two representatives differ by a multiple of
\(p^{\lceil E/e\rceil}\). With \(T=\binom{k}{2}\),
\[
v_p(D)\ge T\lceil E/e\rceil.
\]
Since \(p\nmid a\), (V2) gives
\[
v_p(U)\ge T\lceil E/e\rceil-JE.
\tag{V3}
\]
The baseline \(JE\) has been subtracted. The remaining positive amount
has a leading coefficient proportional to \(1/e-1/r>0\).

Writing \(k=rq+u\), \(0\le u<r\), gives the exact identities
\[
J=\frac{rq(q-1)}2+qu
=\frac{k(k-r)+u(r-u)}{2r},
\qquad
0\le\frac1r-\frac JT\le\frac{r-1}{r(k-1)}.
\tag{V4}
\]
From \(|D|\le B^T\) and the nonzero integer \(U\), one obtains
\[
\left(\frac1e-\frac1r\right)E\log p
\le
\log B-\frac{\log(N!)}r+\frac{\log|a|}r
+\frac{(r-1)\log(N!)}{r(k-1)}.
\tag{V5}
\]
Here
\[
B\le C(P,s)((N+H)!)^{1/r},\qquad
E\ge\lfloor N/p\rfloor.
\]
For a sufficiently small fixed \(c(P)>0\) and
\(H\le c(P)N/\log(2N)\), (V5) forces \(k=O_{P,s}(\log N)\).
There are only a fixed number of root classes. Covering \([N,2N)\) by
\(O_{P,s}(\log N)\) such windows gives the dyadic log-squared bound, and
dyadic summation gives the cumulative log-cubed bound.

The case of one distinct complex root is
\(P(X)=c(uX+v)^r\). A prime \(q\in(n/2,n]\) avoiding the fixed factors of
\(cs\) has \(v_q(s\,n!)=1\), whereas \(v_q(P(x))\) is a multiple of \(r\).
Bertrand's theorem therefore proves eventual impossibility in this case.

### Scope audit

| Potential obstruction | Treatment in the proof candidate |
|---|---|
| Repeated roots | Lift the relevant squarefree factor and retain its original multiplicity \(e\); use \(e<r\). |
| Pure power of one linear factor | Separate finite argument using a prime in \((n/2,n]\); do not use a zero gain \(1/e-1/r\). |
| Other polynomial perfect powers | Already covered if the squarefree part has degree at least two; an optional Bertrand argument proves finiteness as well. |
| Nonmonic leading coefficient | Keep \(a^J\) in (V1), hence \(\log|a|/r\) in the size inequality. |
| Content primes and primes dividing resultants | Included with their full powers in \(M=N!\); no good-reduction estimate is used at them. |
| Zero discriminant of \(P\) | Use the nonzero discriminant of \(R\), not that of \(P\). |
| Rational coefficients or fixed rational multiplier | Clear a fixed common denominator before applying the integer theorem. |
| Integer representatives after a rational affine substitution | Multiply by a fixed denominator to obtain an integer variable; any enlarged residue domain only enlarges the count. |
| Arbitrary rational representatives | Not covered when denominators are unbounded. |
| Several integer \(x\) for one \(n\) | Choose one; distinct indices \(n\ge2\) give distinct \(x\). |
| Root class changing with \(N\) | Classes are indexed by the fixed roots modulo the fixed prime \(p\); only their lifting precision depends on \(N\). |
| Double counting the conditioned prime | Subtract the baseline \(JE\) in the valuation of \(U\), as in (V3). |
| Uniformity in varying \(P\) | Not claimed. All constants depend on the fixed polynomial and multiplier. |
| General unconditional finiteness | Not implied by a polylogarithmic count. |

This independent derivation found no algebraic scope barrier requiring
squarefreeness, irreducibility, monicity, or an abc hypothesis. That is an
author's assessment of the displayed proof candidate, not a substitute for
the requested independent review.

## Exact finite sanity checks

These checks address arithmetic transcription and the integer quotient,
not the universal theorem. They were executed with exact Python integer
and rational arithmetic on 2026-12-10.

- The floor identity and both inequalities in (V4) were checked for every
  \(2\le r\le20\) and \(2\le k\le1000\): **18,981 cases**.
- For the four polynomial/modulus settings below, eight distinct
  representatives from each listed root class were selected by exact
  congruence search in \([-M,2M]\). For every prefix size \(2\le k\le8\),
  the program checked that \(U=a^JD/M^J\) is a nonzero integer and that
  \(v_p(U)\ge T\lceil E/e\rceil-JE\): **56 cases**.

| Polynomial \(P(X)\) | \(M\) | Conditioned prime | Root classes and multiplicities |
|---|---:|---:|---|
| \(X^2-1\) | 10800 | 5 | \(1\) and \(4\), both multiplicity 1 |
| \(6(X-1)^2(X+2)\) | 5400 | 5 | \(1\), multiplicity 2; \(3\), multiplicity 1 |
| \(-10(2X+1)^3(X-3)^2\) | 34848 | 11 | \(5\), multiplicity 3; \(3\), multiplicity 2 |
| \((3X+2)^2(5X-7)\) | 28224 | 7 | \(4\), multiplicity 2; \(0\), multiplicity 1 |

The examples deliberately include negative leading coefficients, repeated
roots, content primes, leading-coefficient primes and primes where distinct
factors meet. Only the conditioned prime is required to be good.

During the fresh review of the companion manuscript, the referee identified
four missing plus signs in displayed formulas. They were corrected in
(P1), (P2), the epsilon expansion, and (H9). Every display in the actual
file was then re-extracted and inspected. The integer quantifier on \(H\)
was made explicit, and the abstract root-class lemma was clarified for the
case \(P(x)=0\). Those are revisions made after this report's independent
derivation; the separate referee document controls the final review verdict.

## Primary source register

- **[BPZ]** Hung M. Bui, Kyle Pratt, Alexandru Zaharescu,
  *Power savings for counting solutions to polynomial-factorial equations*,
  Advances in Mathematics **422** (2023), 109021.
  [Publisher](https://www.sciencedirect.com/science/article/pii/S0001870823001640),
  [DOI](https://doi.org/10.1016/j.aim.2023.109021),
  [journal PDF in Oxford repository](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x),
  [arXiv version](https://arxiv.org/abs/2204.08423v1).
- **[G]** P. X. Gallagher, *A larger sieve*, Acta Arithmetica **18**
  (1971), 77–81, Theorem 1.
  [Publisher](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/18/0/97714/a-larger-sieve),
  [DOI](https://doi.org/10.4064/aa-18-1-77-81),
  [primary PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf).
- **[KS]** S. V. Konyagin, T. Steger, *On polynomial congruences*,
  Matematicheskie Zametki **55** (1994), no. 6, 73–79;
  Mathematical Notes **55** (1994), 596–600.
  [Journal archive](https://www.mathnet.ru/eng/mzm2210),
  [DOI](https://doi.org/10.1007/BF02110354).
- **[C]** Don Coppersmith, *Solving low degree polynomials*, IACR
  Distinguished Lecture, Asiacrypt 2003.
  [Author slides](https://iacr.org/publications/dl/coppersmith03/dcasia.pdf).
- **[N24]** Abderrahim Makki Naciri, *On the variant \(Q(n!)=P(x)\)
  of the Brocard–Ramanujan Diophantine equation*.
  [Publisher and DOI](https://link.springer.com/article/10.1007/s11139-024-00960-0).
- **[BN24]** Daniel M. Baczkowski, Saša Novaković,
  *Some Diophantine equations involving arithmetic functions and Bhargava factorials*.
  [Publisher](https://www.impan.pl/en/publishing-house/journals-and-series/colloquium-mathematicum/online/115816/some-diophantine-equations-involving-arithmetic-functions-and-bhargava-factorials),
  [DOI](https://doi.org/10.4064/cm9443-11-2024).
- **[N25a]** Saša Novaković, *A note on some polynomial-factorial Diophantine equations*.
  [Journal record](https://hrcak.srce.hr/en/clanak/480955),
  [journal PDF](https://hrcak.srce.hr/file/480955),
  [DOI](https://doi.org/10.3336/gm.60.1.02),
  [arXiv](https://arxiv.org/abs/2308.11002).
- **[N25b]** Abderrahim Makki Naciri,
  *On the Brocard–Ramanujan Equation with 7-Free Integers and Prime Powers*.
  [Journal PDF](https://math.colgate.edu/~integers/z71/z71.pdf),
  [journal repository](https://zenodo.org/records/16881781).
- **[N26]** Saša Novaković, *Diophantine equations involving powers of factorials*.
  [Publisher and DOI](https://articles.math.cas.cz/10.21136/MB.2026.0151-25).
- **[Y26]** Ma Yicen,
  *Weighted equidistribution of factorial prime valuations in fixed power bands*.
  [Primary preprint record](https://arxiv.org/abs/2609.37460).
  Only its indexed abstract was retrieved.
- **[P26]** Leandro Vieira Peixoto,
  *The Brocard Problem: Structural Invariants, p-Adic Density, and the Generative Sieve*.
  [Primary preprint record](https://arxiv.org/abs/2606.23485).
  Only its indexed abstract was retrieved.

## Reproducibility and access limits

The arXiv BPZ PDF and Gallagher scan were downloaded to temporary working
space as source copies. Direct downloads of the Oxford version of record,
the Konyagin–Steger PDF, and Coppersmith slides returned HTTP 403, although
their substantive text was retrievable through the web-source tool. The
Russian Konyagin–Steger extraction has imperfect OCR; the relevant column
operation and determinant-divisibility passage was corroborated by
Coppersmith's explicit displayed construction, and the needed lemma was
proved independently here.

The instructions referenced from the repository's AGENTS.md at
/home/agent/workspace/AGENTS.md and /home/agent/workspace/rules/mathematics.md
were not present at the start of this task. The repository AGENTS.md was
read; its instruction to assume abc was superseded by the explicit
unconditional scope of the active research task. No proof, build, commit,
push, human review, or literature completeness is claimed beyond the work
specifically recorded above.
