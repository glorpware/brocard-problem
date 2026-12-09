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

The project also assumes the mathematical claims in the December 2026 announcement
by Levent Alpöge and an unnamed colleague, at the strength stated there. The
released rational abc formula gives an explicit, very large upper bound for the
last possible index. Its constant exceeds the one needed to close the certified
search. Further deductions identify the particular hypothesis they use.
[Working rule](AGENTS.md) · [Research synthesis and priorities](docs/conditional-synthesis.md)

## AI disclosure

The mathematics, the text, the code and the Lean proofs here were written by AI models.
OpenAI ChatGPT generated most of the original mathematics, scripts and Lean proofs,
including the abc branch (E1) and the odd-exponent results (A8.20–A8.45), and supplied AI
referee reviews. Anthropic Claude reworked and checked that material, refereed E1.6–E1.10
again and made the A8 Lean proofs build. **No person has checked them.** What a machine
has checked: claims marked `formalized` build in Lean with only the standard axioms (this checks the Lean statement, not that the English translation
matches it). Claims marked `computed` agree between two methods over a stated range, and
`published` ones cite a source an AI read. Claims marked `derived` have a written proof that
passed an independent hostile-referee review.

The recorded December 8, 2026 explicit-abc build ([commit 41002b2](https://github.com/glorpware/brocard-problem/commit/41002b2863ad2007125bbd0bd86e1f217783f03a)) used Lean 4.24.0 and the pinned Mathlib
revision. A separate audit covered all 1,536 theorem declarations in the compiled
project, including private helpers. Their dependencies were confined to
`propext`, `Classical.choice` and `Quot.sound`. All 71 Python tests passed.
[Reproduce the full axiom audit](lean/AuditAll.lean)

The final A10 round on December 9, 2026 completed a further pinned build
and audit: all 262 registered Lean declarations, 1,549 project theorem-or-axiom
declarations, and 377 private declarations were covered. No direct project
axioms were found; dependencies remained confined to the same three standard
axioms. All 86 Python tests passed. The report records the optional paging
advice used in this environment and the exact scope of the five A10 formalizations.
[Final A10 verification record](docs/research-review-A10-final-round-2026-12-09.md#formal-verification)

The subsequent E1.18–E1.21 and J2.4/J7.1–J7.6 results retain `derived` status.
The two standalone Lean files check auxiliary algebra and valuation lemmas, not
these complete arguments. The December 8 research merge reviewed the written
proofs and checked the registry and generated-file consistency; it did not
repeat the full Lean build or Python tests. See the [merge review](docs/research-merge-2026-12-08.md)
for verification scope and reproduction commands.

The proof-tree expansion adds two independent verifiers for a 10,000-index lattice certificate, three checked auxiliary Lean implications, and 18 registered claims. [Evidence and reproduction](docs/brocard-proof-tree.md#evidence-and-reproduction)

The preceding conditional synthesis repeated the full pinned build, axiom audit and Python suite.
[Verification scope and results](docs/conditional-synthesis.md#verification)

## State

- **Replayed frontier interval (I5.1).** Two independent methods exclude all
  10,000 indices immediately above $10^{15}$. Twelve of the fourteen original
  witness primes suffice. The earlier continuous search to $10^{15}$ has
  separate provenance. [Methods and witness set](branches/B-witness-scales.md#finite-checks)

- **Two factorials shifted to powers of one base (M4).** Two independently
  implemented exact computations classify every index gap `1<=t<=100` with
  unrestricted bases. For positive integers `n,t,p,i,d` and `b>=2`,
  the only `(n,t,p,b,i,d)` tuples in this gap range satisfying
  `n!+p=b^i`, `(n+t)!+p=b^(i+d)` are `(2,1,2,2,2,1)`, `(3,1,3,3,2,1)`,
  `(4,1,8,2,5,2)` and `(5,3,81,201,1,1)`. Separately, the complete
  classification for bases supported on 2 and 3 is checked in Lean, and two
  exact computations classify all bases whose prime divisors are at most 500.
  A reviewed unconditional argument now forces
  $t>(1-\varepsilon)n\log\log n/\log n$ for every fixed positive
  $\varepsilon$ and all sufficiently large $n$, uniformly in the other
  parameters. An explicit bound makes every fixed-gap problem finite.
  The weighted valuation obstruction behind this argument is checked in Lean.
  Under ordinary abc, each sufficiently large pair of factorial indices
  admits at most one positive shift, with unrestricted base support.
  [Unrestricted-base results](branches/M-unrestricted-gap-classification.md)
  · [Prime-support classification](branches/M-smooth-base-classification.md)
  · [Verification scope](docs/research-review-M4-final-2026-12-09.md)

- **Joint factorial squarefree kernels (reviewed A11 results).** The prime-valuation
  parity profiles of n!, (2n)!, … have explicit logarithmic-support constants.
  For a fixed number of scales, the complete prime-power blocks of n!
  instead divide equally among all profiles in the limit (A11.3).
  In particular, log gcd(D_n,D_2n) = (3 log 2/2 − π/4)n + o(n), and the
  squarefree part of (2n)!/n! has logarithm asymptotic to πn/2. A relative
  profile-mass law remains uniform through a stated growing range. A separate
  short-interval-prime argument realizes every profile in (n/4,n/2] when
  2^s ≤ 2^(−39/20)n^(19/40), for all sufficiently large n. The prime-interval
  input used here supplies no numerical onset.
  The equality of two factorial squarefree kernels is also classified exactly
  by a reviewed application of Erdős–Selfridge (A11.5).
  Exact arithmetic lemmas and dual finite tables have separate verification
  records. Targeted Lean checks passed; the full project build was blocked by
  paging, so the seven new Lean claims retain draft status.
  [Proofs and scope](branches/A-dyadic-squarefree.md) ·
  [Research review](docs/a11-research-review.md)

- **Certified even products (H3).** For every even length $k\ge6$, a positive
  start solving $a(a+1)\cdots(a+k-1)+1=y^2$ satisfies
  $a<2^{5k}k^{k+1}$, by a reviewed elementary argument. Exact polynomial
  certificates and two independent finite checks give no positive starts at
  lengths 10, 12, 14, 16, 18, 20, 24, 28 and 32. Keeping the denominator's
  residue reduces the length-18 calculation from an interval of roughly 153
  billion starts to 28,879,693 explicit exceptions. The complete classifications
  for lengths 10, 12 and 16 also have Lean proofs; the pinned project build
  and full axiom audit passed. Lengths 22, 26 and 30
  remain incomplete. These results concern fixed lengths; they do not settle
  Brocard with unbounded length. [Proofs and verification](branches/H-even-products.md)
  · [Run record and reproduction](docs/research-h3-2026-12-09.md)

- **Factorial logarithms and dependence (K4, derived/computed).** For each fixed
  base $b>1$, the normalized discrepancy of $\log_b(n!)\bmod1$ is
  $O_b(N^{-1/3})$. Relative tolerances $c n^{-\alpha}$ have a proved counting
  asymptotic when $0<\alpha<1/3$. Consecutive factorial phases have an explicit
  family of subsequential laws, and adjacent nontrivial proximity events have
  no natural-density limit. Weighting indices by $1/n$ restores pairwise
  independence, while longer blocks retain an arithmetic-progression constraint.
  The final round gives adjacent rectangle error
  $O_b(N^{-1/3}(\log(2N))^{2/3})$, shrinking horizon-window pair laws for
  $\alpha<1/6$, and the exact joint law for any finite family of bases.
  Two independent integer bases have an effective $O(1/\log N)$ discrepancy
  bound; the faster polynomial bound K4.14 explicitly requires a Diophantine
  hypothesis. All fixed power-weight regimes are classified, and any exponent
  sequence $s_N\to1$ gives the same progression-Haar law.
  Two certified methods reproduce 16 million marginal indicators and a
  separate 16 million adjacent indicators through $10^6$ starting indices.
  Written proofs passed independent AI review. Lean checks the exact window
  and reciprocal-log resonance helpers; the whole-project promotion gate
  remains pending. These results concern fixed bases and relative windows.
  [Claims and proofs](branches/K-gamma.md#k4-relative-distance-to-powers-of-a-fixed-base)
  · [First verification](docs/research/K4-verification.md)
  · [Final-round verification](docs/research/K4-final-round.md)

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

- **Open:** exact classification under the standing hypotheses, and unconditional finiteness. The announced rational abc formula bounds the remaining interval explicitly.
- **Local classification and lower-square bounds (A10).** If n!+1=m² and
  m=w²+t²−1 with t≥2, then n<2t+3. In the close-square window, the exceptional
  prime p must make p, 3p−2, 5p−8, 7p−18, 9p−32 and 11p−50 all prime.
  The exceptional-prime and companion-prime criteria together complete the
  classification of tests at primes at most n. Two exact methods reduce the
  4326 Wilson candidates through n=100000 to 671 after both local criteria
  and five after the auxiliary prime tests; existing A10.1 tests already
  exclude all of them. The actual factorial candidate (119191,115781) shows
  that the empirical fixed cutoff 107 is insufficient. The general theorems
  passed independent AI review, and five precisely scoped Lean statements
  passed the full build and audits.
  [Exceptional-prime classification](branches/A-exceptional-prime-lifting.md)
  · [Final coupling results and limits](branches/A-exceptional-prime-coupling.md)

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

The highest-priority target is a practical bound for consecutive smooth integers
carrying just the powers of 2 and 3 in $n!/4$. Ordinary abc already gives an
eventual obstruction, and the complete 100-smooth catalogue supplies two
false-positive indices for testing stronger criteria. The elliptic-curve model
gives an independent formulation in terms of the smallest possible conductor.
The cubic and doubled-Pell questions remain useful for their specific subclasses.
[Ranked questions and prior research](docs/conditional-synthesis.md) · [Two-prime theorem](branches/E-two-prime-obstruction.md) · [Catalogue experiment](branches/T-smooth-profiles.md)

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
| `docs/` | How to work here (`guides/research-prompts.md`) and the literature index (`reference/literature.md`) |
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
