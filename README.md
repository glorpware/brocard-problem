# Brocard problem exploration

The Brocard–Ramanujan conjecture asks whether $(4,5)$, $(5,11)$ and $(7,71)$
are the only positive integer pairs $(n,m)$ satisfying $n!+1=m^2$. This repository
records reformulations, computations, related problems and Lean proofs. Each claim
has an evidence status.

[Consecutive smooth integers with prescribed powers](docs/prescribed-smooth-neighbours.md) · [Reducing the upper bound](docs/reducing-the-upper-bound.md) · [Proof dependency tree and current research priorities](docs/brocard-proof-tree.md) · [Conditional synthesis](docs/conditional-synthesis.md)

## Working hypothesis

Research in this repository assumes the ordinary integer abc conjecture. For every
$\varepsilon>0$ it supplies a constant $K_\varepsilon>0$ such that for positive
integers $a,b,c$ with $a+b=c$ and $\gcd(a,b)=1$, one has $c<K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$,
where the radical is the product of the distinct prime divisors. Results proved
from this hypothesis may be used directly within that scope, with their other
hypotheses and recorded verification status. The Lean proofs take
`Brocard.AbcBound` as an explicit argument.

Under this assumption there are finitely many Brocard indices (E1.1), and the
nearest perfect powers on either side of a sufficiently large factorial are
squares (E1.5). The exact list of indices remains open. The ordinary conjecture
specifies no numerical value for $K_\varepsilon$.
[Definition, deductions and evidence](branches/E-geometry.md)

By the owner's decision the project also assumes the statements of the December 2026
announcement by Levent Alpöge and an unnamed colleague. They were announced without a
published proof, and the released Lean archive gives each statement with its proof
replaced by a placeholder. Nothing here verifies them. The one used so far is the
explicit rational abc inequality, recorded as the hypothesis E1.43 (status
`conjecture`): $c\le K_j\operatorname{rad}(abc)^{1+1/(j+1)}$ with
$K_j=2^{2^{2^{12j+90}}}$, for every integer $j\ge0$. Conditional on E1.43 at $j=0$,
every Brocard index satisfies $n<2^{2^{90}-88}$ (E1.22; Lean checks the deduction with
the inequality as an explicit hypothesis). The constant $K_0$ is far larger than the
$10^{141698}$ that would close the certified search (E1.23), so the classification
stays open. Each result that uses an announced statement says so and names it.
[E1.43: statement, source and dependent claims](branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)
· [Research synthesis and priorities](docs/conditional-synthesis.md)
· [Working rule](AGENTS.md)

## AI disclosure

The mathematics, the text, the code and the Lean proofs here were written by AI models.
OpenAI ChatGPT generated most of the mathematics, scripts and Lean proofs, and supplied AI
referee reviews of its own work. Anthropic Claude reworked and checked parts of that
material, refereed E1.6–E1.10 again and made the A8 Lean proofs build. On December 9, 2026
fresh Claude agents refereed the A10, A11, H3, K4, M4 and conditional-synthesis research
before it was merged. **No person has checked any of it.** What a machine has checked:
claims marked `formalized` build in Lean with only the standard axioms (this checks the Lean
statement, not that the English translation matches it). Claims marked `computed` agree
between two methods over a stated range, and `published` ones cite a source an AI read.
Claims marked `derived` have a written proof that passed an independent hostile-referee
review by an AI; the claims database records who reviewed each one and what the pass covered.

Verification state on December 9, 2026: Lean 4.24.0 with the pinned Mathlib builds the whole
project (7,638 jobs). The axiom audit covers all 2,283 theorem declarations in its 287
modules, private helpers included; it finds no project axiom, and every dependency is
`propext`, `Classical.choice` or `Quot.sound`. All 279 Python tests pass.
[Reproduce the full axiom audit](lean/AuditAll.lean)

Seven Lean files at the top of `lean/` are standalone: `FactorialPencilIdentities`,
`ShiftValuationBands`, `DependencyArithmetic`, `HeightCutoffBoundary`,
`QuadraticLiftBudgets`, `SmoothDepthLattice` and `SmoothPellDepths`. Each compiles on its
own with `lake env lean`. They check auxiliary algebra and valuation lemmas, not the
complete arguments of the claims they accompany, and they are outside the build, the audit
and the project check. E1.18–E1.21 and J2.4/J7.1–J7.6 keep `derived` status on the
[December 8 review](docs/research-merge-2026-12-08.md).

## State

- **A10 research closeout (A10.51–A10.86).** [Final handoff, evidence inventory and reproduction commands](docs/research/A10-closeout.md). All eight computation pairs are retained; the last four were replayed byte for byte at closeout. The later mathematical deductions and four auxiliary Lean files retain their provisional statuses. The December 9 baseline build/test results above are not a build of the final A10 branch.

- **Class-field obstructions and global special-shift mass (A10.73–A10.86).**
  Written unconditional argument for positive shifts $2\le c<n$ (also odd
  $c<2n$ for $n\ge16$); negative exceptional shifts remain open. Coupled Wilson
  identities give simultaneous sharp subsequences of the two frontiers. Four
  exact comparisons include 498,586 nonspecial raw witnesses, cubic frontiers
  through 100,000, 314,559 block-capacity configurations and 57 positive
  mass classes with a negative control. The explicit $n\ge2^{38}$ tail for
  $u\le32$ assumes Dirichlet GRH. Written deductions await independent hostile
  review; the Lean norm identity is an unbuilt draft.
  [Continuation](branches/A-class-field-shift-obstructions.md) ·
  [Verification record](docs/research/A10-class-field-continuation-verification.md).

- **Arbitrary-depth signed shifts and the quadratic frontier (A10.60–A10.72)**
  — an exact proposed local depth calculus, asymptotic densities, the unconditional
  special-shift radius $u\le n/3$, a GRH-conditional quadratic window, and the
  impossibility of unrestricted finite-modulus compression. Independent arithmetic
  algorithms agree on 508,428 local residue rows and 1,103,668 prime-specific
  failures through $n=5000$. The two computations are recorded as `computed`;
  the new written proofs await independent hostile review, and the Lean bridge
  is an unbuilt draft. [Continuation](branches/A-signed-shift-depth.md) ·
  [Verification record](docs/research/A10-depth-continuation-verification.md).

- **Which squares near a Brown root pass every local test? (A10.51–A10.59)**
  Assuming Dirichlet GRH (B3.15), for every $n\ge8$ and every integer
  $2\le |c|<n$, the congruence $(W^2-c)^2\equiv n!+1\pmod M$ has a root
  for each modulus supported on primes through $n$ exactly when $c=u^2\pm1$
  for a positive integer $u$. With prime tests alone the sharp threshold is
  73 for signed shifts and 61 for positive shifts. At $n=72$ the shift
  $-41$ passes every prime through 72 but fails modulo 9. For all $n\ge8$,
  supplementing the primes through $n$ with just **one fixed modulus**
  suffices: 39200 for both signs or 288 for positive shifts alone. These
  are the smallest choices supported on primes through 8.
  Special shifts lift unconditionally. Passing every test does not supply an
  integer square. The proof combines a conditional analytic bound with
  two exact scans of 524,284 signed shifts and a separate small-index check.
  [Proof and sharp thresholds](branches/A-signed-square-windows.md) ·
  [Independent AI referee report](docs/reviews/A10-chebotarev-fresh-referee.md) ·
  [Build and reproduction record](docs/research/A10-verification.md)

- **Frontier interval above $10^{15}$ (I5.1, computed).** Two independent computations
  exclude all 10,000 indices $10^{15}<n\le10^{15}+10000$: each has a prime $p>n$ modulo
  which $n!+1$ is a nonsquare. Twelve of the fourteen original witness primes suffice.
  This says nothing about smaller indices: the search reported up to $10^{15}$ (P2) was
  not repeated here and stays `heuristic`.
  [Methods and witness set](branches/B-witness-scales.md#finite-checks)

- **Two factorials shifted to powers of one base (M4).** For positive integers
  `n,t,p,i,d` and `b>=2`, the equations `n!+p=b^i`, `(n+t)!+p=b^(i+d)` have
  exactly four solutions `(n,t,p,b,i,d)` with gap `t<=100`: `(2,1,2,2,2,1)`,
  `(3,1,3,3,2,1)`, `(4,1,8,2,5,2)` and `(5,3,81,201,1,1)`. Two exact programs
  compute this; they share the index cutoff and the filters, which are written
  proofs. The same four are the only solutions whose base has no prime factor
  above 500 (computed). For bases with prime factors 2 and 3 the list of three
  is checked in Lean. A written proof gives
  $t>(1-\varepsilon)n\log\log n/\log n$ for all solutions with $n$ large.
  Under ordinary abc, each large pair of indices admits at most one positive
  shift; this is a published corollary (Dubickas–Sha) applied to $m!-n!$.
  The written proofs were refereed by a fresh AI agent, not by a person.
  [Unrestricted bases](branches/M-unrestricted-gap-classification.md)
  · [Bounded prime support](branches/M-smooth-base-classification.md)

- **Joint factorial squarefree kernels (A11).** Let D_n be the squarefree part of n!.
  The parity profiles of the prime valuations of n!, (2n)!, …, (2^(s−1)n)! have explicit
  logarithmic-support constants: log gcd(D_n, D_2n) = (3 log 2/2 − π/4)n + o(n), and the
  squarefree part of (2n)!/n! has logarithm asymptotic to πn/2. For fixed s, the complete
  prime-power blocks of n! divide equally among the profiles in the limit (A11.3, using
  Sander's exponential-sum theorem as published; convergence is slow).
  Baker–Harman–Pintz gives every profile at a prime in (n/4, n/2] when
  2^s ≤ 2^(−39/20)n^(19/40), for large n, with no numerical onset. D_a = D_b for
  2 ≤ a < b exactly when b = a + 1 is a square. These proofs are `derived` (AI referee,
  no person). Seven arithmetic lemmas are formalized in Lean; the finite tables are
  computed by two methods.
  [Proofs and scope](branches/A-dyadic-squarefree.md)

- **Certified even products (H3).** For every even length $k\ge6$, a positive
  start $a$ with $a(a+1)\cdots(a+k-1)+1=y^2$ satisfies $a<2^{5k}k^{k+1}$
  (H3.7, a refereed written proof). A residue refinement of the square-bracket
  method (H3.19, also a refereed proof) confines solutions to an explicit finite
  set. Lengths 10, 12 and 16 have no positive start; this is checked completely
  in Lean (H3.9–H3.12). Lengths 14, 18, 20, 24, 28 and 32 have none either, but
  that is computed (H3.8, H3.18, H3.20, H3.21): beyond an explicit cutoff a
  refereed proof applies, and the starts below it are excluded by two
  independent programs and a third check. Lengths 22, 26 and 30 remain open.
  These results concern fixed lengths; they do not settle Brocard's equation,
  where the length grows.
  [Proofs, data and reproduction](branches/H-even-products.md)

- **Factorial logarithms near powers of a fixed base (K4).** For a fixed base $b>1$ the
  phases $\log_b(n!)$ mod 1 are equidistributed with discrepancy $O_b(N^{-1/3})$. This
  gives counting laws for relative windows, including windows $c n^{-\alpha}$ with
  $\alpha<1/3$. Consecutive factorials are dependent: adjacent-window frequencies
  oscillate with $\log_b N$ and have no limit, while weights $1/n$ restore one. Several
  bases follow Haar measure on a relation subtorus; for bases 2 and 3 the effective rate
  $O(1/\log N)$ is very weak, and a faster rate (K4.14) needs a stated Diophantine
  hypothesis. Fourteen statements are written proofs, refereed on 2026-12-09 by a fresh
  Claude agent. Two exact identities (K4.8, K4.18) are checked in Lean. Counts through
  $n=10^6$ (K4.4, K4.17) are computed by three methods, one using integers only. Nothing
  here excludes a solution of $n!+1=m^2$.
  [Claims and proofs](branches/K-gamma.md#k4-relative-distance-to-powers-of-a-fixed-base)
  · [Counts](docs/data/k4-counts-1000000.json)
  · [Pair counts](docs/data/k4-pairs-1000000.json)

- **Arbitrary integer shifts in $n!+p=m^k$.** Under ordinary abc each fixed positive $p$
  has finitely many solutions across all $k\ge2$. The least positive composite shift
  has size $(n!)^{1/2+o(1)}$, while the least positive powerful shift has size
  $(n!)^{1+o(1)}$. For all sufficiently large $n$, every exponent $k\ge10$ forces
  a prime greater than $1.001n$ in the shift. [Statements and proofs](branches/J-integer-shifts.md)

- **Coupled squares and higher powers.** For every $n$, infinitely many coprime positive $a,b$
  with $n!\mid b$ make both $a^2-6b^2$ and $a^2+6b^2$ squares. Under ordinary abc
  their heights eventually exceed every fixed power of $n!$. Requiring $a^2+6b^2=d^k$
  for any $k\ge3$ gives finitely many solutions in total across all such exponents.
  The proof also handles the varying coefficient $6n!$ under its stated primitivity condition.
  [The systems, hypotheses and proofs](branches/E-factorial-binary-forms.md)

- **Explicit abc criterion for the three Brown pairs.** A valid abc constant
  at exponent $3/2$ of at most $10^{163347}$ suffices for the exact classification.
  The proof combines the finite search through $100000$ with a bound on the product of
  primes up to $n$. A comparison over 30 consecutive indices controls the whole tail.
  Ordinary abc supplies a constant whose numerical size is unknown.
  [Argument, hypotheses and certificates](branches/E-geometry.md#explicit-constants-after-the-verified-search)

- **Exact solution pairs through 100,000 (P4, checked in Lean).** For every
  natural $n\le100000$, the only pairs satisfying $n!+1=m^2$ are $(4,5)$,
  $(5,11)$ and $(7,71)$. Lean verifies modular certificates for this bounded
  classification. [Proof and certificate design](branches/P-problem.md#p4-proof)

- **How far a modular search must look (B3).** Through $n=100000$, the
  least uniform width that finds a prime witness for every nonsolution is
  **215**, attained only at $n=99888$. The first nonsolution missed by width
  256 is **462915**. Its first witness is the prime **463181**, at offset 266.
  Two independent computations agree on the first witness at every index in
  the stated ranges. For growing $X$, a proportion tending to one of all
  indices $n$ in $[X,2X)$ are nonsolutions whose factorial plus one is
  congruent to 1 modulo every positive modulus through $n+H$, whenever
  $H=o(\log X)$. [Finite witnesses](branches/B-modular.md#b33) · [Density bound](branches/B-modular.md#b36) · [First width-256 failure](branches/B-modular.md#b37)

- **Solution pairs at gaps two and four (C5.6, derived).** The only two indices
  at distance two for which both factorials plus one are squares are **5 and 7**.
  No two solution indices differ by four. For a starting index at least one billion,
  a 2-adic estimate gives a contradiction. Berndt and Galway’s published search
  covers the smaller indices (P2.1). Independent AI review covered both parts of
  the argument. Lean checks the congruences of the two roots and the numerical
  inequality used at the cutoff. [Classification and proof](branches/C-analytic.md#c56)

- **Counts in short intervals (C5.4, derived).** For any interval of length
  $H\ge N^{31/34}$ inside $[N,2N)$, the proportion of indices where $n!+1$
  is a square is $O((\log N)^{-1/3})$, uniformly in the interval. The proof
  uses Bui, Pratt and Zaharescu’s bound for three solutions at prescribed
  offsets and a finite counting lemma checked in Lean (C5.5).
  [Estimate and proof](branches/C-analytic.md#c54)

- **Pell indices (A6.23–A6.36).** An unreviewed argument would restrict
  integer-coordinate Pell indices to divisors of six. Two valuation scans exclude
  indices divisible by three for $n\le10^8$ under the A6.26 criterion. A second
  written argument gives $k\le2$ for $\log n\ge7440$. The gap between the finite
  search and the large-index bound remains unresolved. The analytic arguments
  await independent proof review.
  Lean verifies the scalar inequalities A6.29, A6.33 and A6.36.

- **Normalized cubic tail.** A8.61 gives a reviewed written bound of log n ≥ 13500
  (in particular, n ≥ 2^20000) for excluding n!/4 = u³(u³±1), u ≥ 2.
  It averages the third-derivative estimates over all nonzero separations in
  Vaughan's identity. A8.62 checks its final scalar inequality in Lean. The
  earlier two-band argument A8.54 has also received independent AI review.
  A7.7–A8.49 give a separate qualitative result for exponents k≥3.

- **Cubic local obstructions.** Lifting the forced divisor gives a complete
  test for each individual n≥4. Moduli D² or D³ eliminate the nine A8.56
  candidates (A8.57–A8.59). At n=p−2 and p−3 the cubic Wilson congruence
  excludes both indices for a set of primes of density 5/9 (A8.60).
  The interval between the finite searches and the analytic bound remains open.

- **Doubled case.** Write N=n!/4=AW², with A the product of the full prime-power
  blocks of odd exponent. A solution N=t²(t²−1) must have z=W/t with
  W²=Az⁴+z². For all sufficiently large n, the residue of W² modulo an
  initial product of odd-exponent blocks recovers the only possible z². The
  largest prime needed is at most n^ε eventually for every fixed ε>0.
  The analytic argument passed a separate AI review. Two computations and
  a certificate modulo 457 leave only n=7 through 10,000. Eventual
  exclusion by this method remains open.
  [Proof and finite comparison](branches/B-modular.md#b828-recovering-the-omitted-cofactor-from-small-primes-derived)

- **Connections to other fields (T).** The largest pair of consecutive smooth integers
  gives a precise bound that would imply finiteness, and Lehmer’s table recovers
  the exclusion for $23\le n\le42$. Writing $n!=du^3$ gives a prescribed point on
  a Mordell curve and a rational cube-sum condition. The group-order analogue
  $|\mathrm{GL}_2(\mathbb F_q)|+1$ is square exactly at $q=3$.
  [Proofs, worked examples and open questions](branches/T-cross-field-connections.md)
  · [Takeda’s classification for polynomial factorials](branches/F-models.md#f41-takedas-polynomial-analogue)

- **Absolute odd-exponent restriction (written proof, heuristic):** explicit Ramaré–Rumely
  and Brun–Titchmarsh estimates give contradictions for all odd primes q≥5 and n≥10^6;
  the replayed dual A8.36 scan covers smaller n. Thus only q=3 can remain for normalized
  odd-prime-power neighbors, if the written argument is accepted (A8.37–A8.45).
  Published theorem statements were inspected. The conditional final contradiction
  (A8.44) is checked in Lean; the analytic assembly that supplies its hypotheses is not,
  and no independent review is recorded.

- **Uniform odd-exponent bound (checked in Lean):** for a normalized
  odd-prime-power neighbor and L=ceil(log₂ n)≥4, (q−1)(L−3)≤L(L+1)+2, in particular
  q≤2L for n>128 (A8.31–A8.35). Elementary cyclotomic and dyadic bounds, no prime-
  distribution assumption. Dual scans through n=10^6 cover all odd prime q, leaving
  nine cubic pairs with empty residual checks (A8.36). No unrestricted conclusion.

- **Large odd prime exponents (computed filter):** through n = 10^7, two integer-only
  methods agree on 101,335 valuation candidates with q > 2ceil(log₂ n); tests at
  7, 11, 13, 17 leave none. The implication uses A8.24–A8.25, which are checked in Lean.

- **Cubic normalized neighbors (computed filter):** through n = 10^8, two exact
  C++ valuation scans agree on all three candidate lists, leaving 225 cube-capacity
  survivors (maximum 882902), 17 linear-capacity survivors, and nine joint indices,
  all below 350. Both exact residual checks are empty (A8.56). The finite exclusion
  uses the q = 3 case of Lean-checked A8.29–A8.30; the unrestricted conjecture remains open.

- **Open:** the exact classification, with or without the project's hypotheses, and
  unconditional finiteness. Conditional on E1.43 (announced, no published proof, assumed
  here) the open interval is explicit: $110000<n<2^{2^{90}-88}$ on the evidence in this
  repository (P4 in Lean through 100000, the computed lattice certificate R3.23 through
  110000), or $10^9<n<2^{2^{90}-88}$ if the published Berndt–Galway search is accepted.
- **Squares just below the root (A10.23–A10.39).** Suppose n!+1=m² with n≥32 and m=w²+s
  with 2≤s<n, so that a square lies at distance at least 2 and less than n below m. Then
  s=p+1 for a prime p dividing w. A complete test decides
  whether this is possible modulo every number whose prime factors are at most n (A10.26,
  A10.33, derived). Such a p would make 3p−2, 5p−8, 7p−18, 9p−32 and 11p−50 prime (A10.34,
  derived); an unrefereed extension adds 4p−1 and 8p−9 (A10.39, heuristic). If m=w²+t²−1
  with t≥2, then n<2t+3 (A10.35, derived). Five auxiliary statements are checked in Lean.
  Through n=100000 two computations find 4326 candidate pairs (n,p); the older prime test
  A10.1 already excludes every one, so the new tests exclude nothing further there. An
  unconditional exclusion of the whole close window remains open.
  [Local classification](branches/A-exceptional-prime-lifting.md)
  · [Companion test, norm primes and distance bound](branches/A-exceptional-prime-coupling.md)

- **Other Lean results:** for n ≥ 32 a square below
  the root m cannot be closer than n/2 + 1 unless at distance 0 or 1 (A10.16); two
  exclusion criteria from primes near 2n (B7.2; that each applies infinitely often is
  Dirichlet's theorem, not part of the Lean statement); lemmas about the factors, the Pell
  equation and character matrices. Some conclusions are conditional on published prime
  bounds (A8.8).
- **Assuming abc (E1.1–E1.5):** only finitely many indices solve Brocard’s equation.
  More generally, for each η > 0 and all sufficiently large n, every positive integer m
  and every k ≥ 2 satisfy |mᵏ − n!| ≥ (n!)^(1 − 1/k − η). Consequently, the closest
  perfect power on each side of n! is eventually the adjacent square. All five are
  checked in Lean, with abc as an explicit hypothesis. The proofs give no numerical
  cutoff. [Proofs and verification](branches/E-geometry.md)
- **Sums and differences of equal powers (E1.6–E1.8).** Assuming abc, every
  positive-base representation n! = xᵏ ± yᵏ with k ≥ 5 requires
  n < max(363058741, 125 log K), where K is the abc constant at ε = 1/999.
  Unconditionally, the only even-power sum with k ≥ 4 is 2! = 1ᵏ + 1ᵏ.
  At large n the conditional classification therefore leaves cubic sums, cubic
  differences and quartic differences. [Proofs](branches/E-geometry.md#e16-conditional-exponent-cap-for-sums-and-differences-of-powers)
- **Common divisor for cubes (E1.9–E1.10).** Let G³ be the largest cube
  dividing n!. If n ≥ 7,000,000 and n! = x³ ± y³ for positive integers x,y,
  then gcd(x,y) < G exp(−n/10), unconditionally. The proof uses the primes
  congruent to 2 modulo 3 that must divide the sum or difference of the
  reduced bases. Under abc, E1.9 also bounds the upper limit of
  $\log(G/\gcd(x,y))/n$ by $1-(\log 3)/3$ along any unbounded sequence of
  such representations. E1.6–E1.10 passed two independent AI proof reviews (ChatGPT and
  Claude) and have no Lean declarations. [Proof and explicit constants](branches/E-geometry.md#e19-the-common-divisor-in-cubic-representations)
- **Probability:** two explicit models give the chance at n of roughly 1/(2√n!) or
  2^π(n)/√n! (branch I). These are model outputs (the analysis behind them is unreviewed),
  not facts about any particular n.
- **Generalized, n! + A = m^k (branch J):** a prime shift p forces n < 2p (formalized).
  For k ≥ 3 and |m| ≥ 2 an argument in the repository gives 2|m^k − n!| > n; it uses
  published estimates that have not been read here, so it is not established.
- **Gamma and logarithms (branch K):** formalized: for n ≥ 1 no shift makes n!, (n+1)!,
  (n+2)! all powers of one base b ≥ 2, and the exact precision a logarithmic test would
  need.
- **Distances to powers (branch M):** formalized: if one positive shift takes two
  factorials to different powers of one base, bounds in the base's largest prime limit the
  indices, with the complete list for base 2; and 7! is exactly 127 from the nearest cube.
  A written argument here, not yet reviewed, says no later factorial does better per unit
  of n.
- **Side problems (branch N):** formalized: |7! − m⁴| ≥ 944; a shift p that makes two
  neighbouring factorials in a k-th power ratio into k-th powers satisfies (n−1)! < p²,
  and the smallest such shifts are −10044 and 11664. The bounds for even powers near n! at
  all n are unreviewed written proofs.
- **Shift 1 (branch R):** formalized: a product of four consecutive integers plus 1 is a
  square (the three known solutions have this form); if every prime exponent of n! is
  matched exactly, the leftover factor is 1 or at least the next prime after n. For n ≥ 9
  local tests at primes up to n cannot distinguish the four-factor family (unreviewed).
- **Elsewhere (branch S):** another repository states in Lean that a 27-state Turing
  machine halts exactly if there is a further solution (read, not built here).
- **Other branches:** a refuted approach (D3.3), other models (F) and a list of
  blocked approaches (G). A search up to n = 10¹⁵ is reported
  elsewhere and was not repeated here (P2).
- **Variants:** for fixed non-square offsets, products of 6 or 8 consecutive integers and
  related equations, several complete answers are proved or found by computation
  (branch H).
- **Earlier computations, now heuristic:** for n ≥ 383 no solution has a square w² with
  m − w² from 2 to 10⁸, or w² − m in that range and not of the form u² ± 1 (A10.17);
  neighbors near perfect powers up to n = 2^256 (A8.18). For these and other claims,
  scripts of the computation were removed on 2026-12-07, so two methods no longer stand in
  the repository; each becomes `computed` again when two methods reproduce it.
- **Claimed but not verified:** large solutions have Pell index 1 or 2 (A6.14);
  perfect-power restrictions on the neighbors (A8.10, A8.17). These rest on unread
  published theorems.
- **Not verified:** apart from the pages listed as read in `docs/reference/literature.md`,
  every literature result is a lead whose source has not been read here.

### Where to look next

The highest-priority target is a practical bound for consecutive $n$-smooth integers
carrying just the powers of 2 and 3 in $n!/4$. Under ordinary abc these two valuations
already force a prime above $n$ for all large $n$ (E1.25, derived), with no numerical
onset. Without any hypothesis, such pairs with at most four distinct primes, and with at
most five when 2 and 3 divide opposite neighbours, occur only for $n\le8$ (T1.15, T1.20,
derived); five primes with both powers on one side is open beyond the ranges checked in
T1.21. The 100-smooth catalogue gives the false-positive indices 6 and 8 for testing
stronger criteria (T1.2, computed). A second route extends the lattice certificate R3.23
to a uniform bound over index intervals. The elliptic-curve model restates the problem
through the smallest possible conductor (E3.1, derived).
[Ranked questions and prior research](docs/conditional-synthesis.md) ·
[Proof dependency tree](docs/brocard-proof-tree.md) ·
[Two-prime theorem](branches/E-two-prime-obstruction.md) ·
[Prescribed smooth neighbours](docs/prescribed-smooth-neighbours.md)

## How it is organized

The rules are in the workspace's `rules/mathematics.md`. In short:

| Path | What it holds |
| --- | --- |
| `claims.sql` | The source of truth: every claim, its status, sources, dependencies, reviews and computations, as a text dump of the claims database. `claims.sqlite3` is the working copy, built from it with `python3 scripts/restore_db.py` and never committed |
| `INDEX.md` | The claim tree, generated from the database (`claims index`); never edited by hand |
| `branches/` | One file per research branch, written by hand: definitions, proofs, failed approaches, related problems, and for each Lean-backed claim a plain-language translation |
| `lean/` | The Lean 4 project. One theorem per file, in a tree that follows the index |
| `ai/` | Dense digests for AI sessions: `DIGEST.md` for the whole project, `<ID>.md` per claim |
| `parking-lot.md` | Side findings and dropped ideas |
| `scripts/` | `check.py` (the workspace's project check), `restore_db.py` (builds `claims.sqlite3` from `claims.sql`), `run_dataset.py`, `latex_to_md.py` (a paper's LaTeX source to bare-bones Markdown for AI sessions), `digest_progress.py` (progress of the paper digests in `docs/reference/papers/`, made by its `PROTOCOL.md`), and the scripts that reproduce the computations |
| `src/brocard_tools/` | The `claims` command and the project check |
| `docs/` | Four overview documents; `research/` (proof and computation notes, one per topic, `<GROUP>-<topic>.md`, with the K4 figures and the two Matplotlib scripts that draw them); `data/` (small committed data and certificates, file names starting with the claim group); `guides/research-prompts.md` (how to work here); `reference/literature.md` (the literature index) |
| `assets.json` | Large input files kept outside Git (path, size, SHA-256); working copies go to the ignored `assets/fetched/` |
| `tests/` | Tests of the tooling |

Large results live outside the repository, in `../results/`: one SQLite database per
computation, each with a README giving the command, commit and inputs.

### Claim statuses

formalized (Lean-checked) · published (source read, theorem cited) · derived (informal
proof, passed a hostile-referee review) · computed (finite check, two independent
methods, range stated) · heuristic · conjecture · refuted or blocked. The database refuses
a status its evidence doesn't support. A finite computation is never a proof.

## Tools

```sh
python3 scripts/restore_db.py            # in a fresh checkout: build claims.sqlite3 from claims.sql
uv sync                                  # create the environment (a symlink into ~/.cache/ws)
uv run claims --help                     # add claims, record evidence, change statuses
uv run claims index                      # regenerate INDEX.md
uv run claims lean-files                 # regenerate lean/Brocard.lean and lean/Audit.lean
uv run claims lean-verify                # build the Lean project and audit its axioms
python3 -I scripts/check.py              # project check (the workspace checker runs it too)
python3 -I scripts/latex_to_md.py SRC OUT.md --source-label 'Source: arXiv:…'  # paper source to Markdown
uv run pytest                            # tests of the tooling
uv run ruff format && uv run ruff check && uv run mypy
```

Lean 4.24.0 and the matching Mathlib are pinned in `lean/lean-toolchain` and
`lean/lake-manifest.json`; Lean is installed with elan (in `~/.elan`, not on `PATH`).
`lean/.lake` is a symbolic link to a build folder in `~/.cache/ws`, never part of the
repository. To set it up in a fresh checkout:

```sh
C=~/.cache/ws/brocard-problem-exploration
mkdir -p $C/lake && ln -s $C/lake lean/.lake
cd lean && MATHLIB_CACHE_DIR=$C/mathlib-cache ~/.elan/bin/lake exe cache get
```
