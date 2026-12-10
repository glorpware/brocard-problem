# Brocard problem exploration

The Brocard–Ramanujan conjecture asks whether $(4,5)$, $(5,11)$ and $(7,71)$
are the only positive integer pairs $(n,m)$ satisfying $n!+1=m^2$. This repository
records reformulations, computations, related problems and Lean proofs. Each claim
has an evidence status.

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

The subsequent E1.18–E1.21 and J2.4/J7.1–J7.6 results retain `derived` status.
The two standalone Lean files check auxiliary algebra and valuation lemmas, not
these complete arguments. The December 8 research merge reviewed the written
proofs and checked the registry and generated-file consistency; it did not
repeat the full Lean build or Python tests. See the [merge review](docs/research-merge-2026-12-08.md)
for verification scope and reproduction commands.

## State

- **Uniform terminal signatures (N4.42–N4.44).** Gallagher's aggregate
  prime-character estimate yields simultaneous signatures in a moving
  power-of-two progression, including control of a possible exceptional
  zero. Signed core differences and nonzero later-stage kernel words
  obey conductor separation; fixed-depth free-block CRT completion
  uses a prefix cutoff exponent above 1/(2(2^k-1)).
  These written deductions await independent review.
  [Supplement](branches/N4-terminal-signature-supplement.md)

- **Final N4 structural/CRT continuation (N4.36–N4.41).** Reciprocity gives
  a deterministic projected rank bound; terminal quadratic characters give a
  small-conductor kernel obstruction. For any signed first-level core, a fixed
  modulus m with m²>V (free product) reconstructs at most two residual
  assignments; eventual dominance follows from B8.23. Dual exact methods
  agree through n=3000 on 3378 signed cores; only the trivial D=1 survives
  at every n=8..3000. No full-rank asymptotic or unrestricted Brocard proof
  is claimed. New written proofs await independent review; Lean is draft.
  [Mathematics and computation](branches/N4-structural-character-crt.md) ·
  [Final research record](docs/research-N4-final-2026-12-10.md)

- **Hierarchical character lifting (N4.31–N4.35).** Signed characters of orders
  2, 4, 8, ... and dyadic log constraints lift through binary systems, leaving
  free blocks only when their exponents are divisible by the next power of two.
  Two exact paths agree through 2000: 113 nonempty signed assignments pass the
  odd-prime power-of-two characters, only 4, 5, 7 pass the full dyadic test.
  The combined lift never retains more than two simultaneous cores in this
  finite range. Projected rank asymptotics remain unproved; written proofs
  await independent review. [Proofs and checks](branches/N4-character-lifting.md)

- **Sign-preserving character/dyadic certificates (N4.25–N4.29).**
  Quadratic-character projection separates independently free even blocks,
  then exact modular half-products or discrete logs test each signed target.
  The two methods agree for every index 4–1200; signed size endpoints remove
  the false survivor at 6, leaving only 4, 5, 7. The projected rank observation
  is finite and the written algorithm proofs await independent review.
  [Proofs and reproducible evidence](branches/N4-character-dyadic-certificates.md)

- **Dyadic gap certificates (N4.19–N4.24).** Two exact algorithms
  agree on signed 2-adic depth through n=180; every n=9..180 has no
  nonempty odd prime-power block product congruent to ±1 modulo the
  full power of two in n!/4. Size-sensitive residue computations
  through n=70 agree on 1,056 queries; at n=70 they certify primitive
  shift parameters above 127,775,076,387,908 and unrestricted positive
  shift parameters above 262,143. The arithmetic proofs remain
  independently unreviewed; the finite computations are reproducible.
  No global depth bound or new Brocard solution is claimed.
  [Proofs and exact tables](branches/N4-dyadic-gap-certificates.md)

- **Joint logarithmic shift/gcd law (N4.4, N4.14–N4.16; written, unreviewed).**
  Under uniform positive-representation sampling the natural joint limit is a
  dependent pair of prime-weighted uniform series, with negative mixed covariance
  and positive analytic signed density. Conditioning on any admissible gcd mixture
  bounded by T with log T=o(n) instead gives a fair-sign limit. At every fixed
  polynomial gcd window the normalized gcd and shift are asymptotically independent.
  N4.17 compares 316,712 exact gcd/ratio records and finite rational moments.
  These results do not detect the shift t=1.
  [Proof attempts and checks](branches/N4-factorial-gcd-joint-law.md)

- **Gcd counts for factorial differences of squares (N4, derived).** The exact
  number of positive representations $n!=m^2-t^2$ with each prescribed gcd is
  determined by the prime support of $n!/g^2$ and a parity condition. An elementary
  prime-band formula holds through $g\le n^2/25$; the constant $1/25$ is optimal
  for that formula. A uniform smooth-number comparison gives a Dickman profile
  on every fixed polynomial gcd window. Independent exact computations cover
  all representations through $n=30$ and more than 25 million count comparisons
  in larger ranges. These unconditional results do not determine whether $t=1$
  occurs. [Proofs and evidence](branches/N4-factorial-gcd-spectrum.md)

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

- **Open:** the exact classification under the working hypothesis, and unconditional finiteness.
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
- **Earlier computations, now heuristic:** no further solution
  for 10¹⁵ < n ≤ 10¹⁵ + 10000 (I5.1); for n ≥ 383 no solution has a square w² with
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

Can the finite cubic exclusions through $10^8$ be connected to the explicit tail
in A8.61? In the doubled Pell case, can the lower bounds on the blocks omitted by
a matrix vector exclude the remaining indices? [Cubic bounds](branches/A-arithmetic.md) · [Doubled case](branches/B-modular.md)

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
