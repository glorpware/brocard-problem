# A10 final research round — 2026-12-09

## Scope and outcome

This is the requested final continuation of
`research/A10-exceptional-prime-lifting`, following commit
`37d800b3950825dc570a318f84deae3cad1dc645`. The branch was initially
published empty from main at `0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`.
The final branch inventory still places main at that commit. Work on A11,
H3, K4 and M4 concerns different topics; this continuation remains within
the previously selected A10 lower-square problem.

The principal new general result is an explicit bound for a structured
family of lower distances:

\[
n!+1=m^2,\qquad m=w^2+t^2-1,\qquad t\ge2
\quad\Longrightarrow\quad n<2t+3.
\]

For the exceptional-prime window, the work also supplies the missing
companion-prime unit condition, a complete classification of local tests
at primes at most n, and a moving norm argument forcing six specified
expressions to be prime. A targeted actual factorial candidate shows why
the earlier empirical cutoff of 107 cannot replace the moving-prime tests.

All new mathematical conclusions are unconditional. They do not use the
repository's standing abc hypothesis. No novelty, priority, or human
peer-review claim is made. The complete proofs are in
[A-exceptional-prime-coupling.md](../branches/A-exceptional-prime-coupling.md).

| Claim | Result | Final evidence status |
| --- | --- | --- |
| A10.32 | Every available factorial power of an inert companion prime divides the appropriate neighboring factor. | `formalized`: exact finite congruence statement. |
| A10.33 | Complete companion criterion and classification at every prime at most n. | `derived`: independently reviewed written proof. |
| A10.34 | Moving norm witnesses; six necessary prime values and residue restrictions. | `derived`: independently reviewed written proof. |
| A10.35 | Lower distances t²−1 obey n<2t+3; sharper parity and 3-adic bounds. | `derived`: independently reviewed written proof. |
| A10.36 | Two-method comparison on all 4326 earlier Wilson pairs. | `computed`: finite range and exact methods recorded. |
| A10.37 | Actual factorial counterexample to the fixed 107 cutoff; separate prime-only enumeration. | `computed`: exact targeted certificate and two-method finite scan. |
| A10.38 | No fixed finite set of shift primes works for every exceptional residue-class prime. | `derived`: Dirichlet argument, without a factorial existence assertion. |

The four Lean statements from the first round, A10.23–A10.25 and A10.31,
also now satisfy the integrated verification gate and are `formalized`.
Their previously reported build blocker is resolved for this branch using
the documented paging advice below.

## Mathematical content and proof boundaries

For n≥32, p prime, p+2≤n<2p and p≡5,7 modulo 8, write
G(W)=(W²+p+1)²−(n!+1). If an odd prime q divides p+2 and 2 is a
nonsquare modulo q, set r=v_q(p+2) and c=(p+2)/q^r. Then
v_q(n!)>r, and G has a q-adic root precisely when r is even and −c
is a nonzero square modulo q. Failure first occurs at q^(r+1).
The older parity-only companion condition omits the second requirement.

At every other odd prime q≤n except p, either the existing A10.1 test
excludes all roots or a simple root lifts indefinitely. The dyadic branch
always passes in this window. Combining these facts with A10.26 and the
Chinese remainder theorem gives the complete criterion for every modulus
whose prime divisors are at most n. This is a local classification; it
does not imply an integer root or classify primes larger than n.

Under the necessary A10.1 and companion conditions, the norm polynomials
M_r=(2r+1)p−2r², for 1≤r<p, have a prime divisor q_r>n and satisfy
M_r=c_r q_r with c_r positive, odd and less than 2r+1. Jacobi
reciprocity supplies a negative-character factor; the full companion
condition prevents it from being a ramified factor with odd multiplicity.
For r=1 through 5, cofactor elimination proves that

\[
p,\quad3p-2,\quad5p-8,\quad7p-18,\quad9p-32,\quad11p-50
\]

must all be prime. In particular p modulo 120 lies in {47,71,77,101}.
This is necessary, not sufficient: the exact Wilson pair (274,167)
passes both complete companion and exceptional tests and all six prime
conditions, yet has the A10.1 witness 23.

For the lower-distance family t²−1, the proof uses a prime equal to 3
modulo 4 dividing 2t−3 or 2t+3 when 3 does not divide t. That prime
simultaneously makes −t² and 2−t² nonsquares. When 3 divides t, the
identity n!=(w²+t²)(w²+t²−2) instead gives
v_3(n!)≤2v_3(t), hence n≤6v_3(t)+2. Both cases imply n<2t+3.
For n≥3 this yields 4t²>(n−3)². In the close A10.15 window, p+2
therefore cannot be a square.

The unrestricted witness estimate from the first norm polynomial is
q≤3p−2. It does not force q≤n throughout the close window. The
distinctness of the first (p−1)/2 moving witnesses also supplies no proved
counting contradiction. A simultaneous character bound for an integer
cannot be converted into a prime with the same two characters without
an additional argument: the separate sign patterns (−1,+1) and (+1,−1)
can multiply to (−1,−1). No such inference is used.

## Independent research and referee work

Separate subagents developed the theory, implemented and compared the
computations, and completed the Lean formalization. A fresh-context
hostile referee then examined A10.32–A10.35 and A10.38. A separate code
referee audited the arithmetic implementation and output. These are
independent AI checks, not human peer review.

The mathematical referee passed all five written claims. Review covered
the factorial valuation margin, first impossible companion modulus,
both sign branches, the dyadic construction, exclusion of ramified
Jacobi factors, all five cofactor eliminations, the general lower-distance
proof, and the precise scope of the Dirichlet argument. Minor domain
clarifications were applied: natural-number variables in A10.35 and
explicit odd-prime quantifiers in A10.33–A10.34. The dyadic construction
was expanded to show its root directly.

Independent numerical stress checks by that referee comprised:

- 5406 companion inputs and 12867 exhaustive quartic-root checks,
  including 549 passing and 4857 failing companion inputs.
- 10902 norm and Jacobi identities for primes at most 500.
- 1333 lower-family certificates with t≤2000 and 3 not dividing t.
- 16983 exact 3-adic valuation cases, including w=0.
- Exhaustive verification of the four stated residue classes modulo 120.

These are sanity checks of the proof, not its justification for
unbounded variables.

The code referee replayed all 4326 coupling rows and their canonical
hash, checked the full prime-only report, and independently checked all
2616 distinct p values by trial division over all possible integer
divisors and explicit square-residue sets. The strict factorial valuation
margin was checked using floor(n/q)>r, independently of the two
Legendre-sum implementations. A further 323 direct quartic checks at
decisive moduli at most 5000 agreed with the predicted failures and the
roots at the previous power.

One wording correction was applied: only the odd small-prime roots in
the targeted example are simple; the dyadic branch uses its separate
square criterion. A subsequent line-length issue was fixed by splitting
an unchanged string literal, and the deterministic report was regenerated.
The final source hash below reflects both fixes.

The standard tools were checked in primary sources: Conrad's *Hensel's
lemma* for simple-root lifting and the odd-prime and dyadic square
criteria; Vogan and Charlton for Jacobi factorization and reciprocity;
Sutherland's Lecture 17, Theorem 17.1, for Dirichlet's theorem. Direct
links and precise attributions appear in the proof note. None of those
sources is represented as having published these exact Brocard claims.

## Computation and the fixed-cutoff example

The original two-method Wilson table through 100000 was reused only
after matching its committed canonical hash. This avoids repeating the
already independently audited factorial enumeration. Both new coupling
algorithms were run on every row: one uses trial factorization, Euler
characters and trial primality; the other uses a smallest-factor sieve,
explicit square-residue sets and sieved primality. They agree on every
new field, not just aggregate counts. Without the optional verified CSV,
the reproduction command recomputes both original factorial tables.

All counts in this table are cumulative necessary-filter survivors:

| Inclusive n range | Wilson | Old norm | Full companion | Exceptional | M1 prime | M2 prime | M3 prime | M4 prime | M5 prime |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1001–20000 | 981 | 357 | 283 | 157 | 43 | 14 | 6 | 2 | 2 |
| 20001–100000 | 3278 | 1127 | 954 | 505 | 89 | 22 | 13 | 4 | 2 |
| 32–100000 | 4326 | 1517 | 1258 | 671 | 135 | 38 | 21 | 7 | 5 |

The five final pairs are (274,167), (6950,6101), (11976,6101),
(66598,62927) and (94389,62927). Every original Wilson pair already
has an A10.1 witness, so the new conditions yield **zero additional
finite exclusion coverage beyond the full A10.1 test** in this range.

The full companion condition rejects 259 pairs after the old norm test,
including 126 of the former 797 norm-plus-exceptional survivors. For
example, (66,61) passes both older filters but fails at 3³: p+2=63=3²·7,
and the required leading unit −7 is nonsquare modulo 3. Direct quartic
enumeration finds roots modulo 9 and none modulo 27.

The targeted extension is the actual Wilson pair
(n,p)=(119191,115781). Both p and p+2=115783 are prime. It passes
the full companion condition, all A10.1 tests through 107, all powers
of those 27 odd primes by explicit simple-root certificates, and the
dyadic square criterion. Nevertheless

\[
\frac{n!-p(p+2)}{p^2}\equiv1348\pmod p,
\qquad 1348/2\equiv674\pmod p,
\]

and 674 is a nonresidue. The exceptional equation first fails at p³.
An independent exact factorial agrees with the modular product:
n! modulo p³ is 18083668938951. The least complete A10.1 witness is
149, so this is not a Brocard solution and does not survive all primes
at most n. It is one targeted example, not an exhaustive factorial
search beyond 100000.

A separate two-method prime-only scan through 10^6 covers 39292 primes
p≡5,7 modulo 8; 46 have least witness above 107. Only (5,13), (7,19)
and (13,37) have least witness larger than p in this finite scan. No
general q<p theorem or factorial Wilson condition is inferred from it.
The lower-distance check additionally verifies 6666 explicit certificates
through t=10000 and 30100 exact valuation identities with 3 dividing t.

The compact output is
[a10-exceptional-prime-coupling.json](data/a10-exceptional-prime-coupling.json).
Its source and serialization hashes are:

| Object | SHA-256 |
| --- | --- |
| Final coupling Python source | `689dfdae2a5d51f2026f0cf0ab831c608580fd5f3ee2ed5be640bbf15c391855` |
| Compact JSON file | `7b41c99543d328e088fe521a5f922a76fb401fb20d5791d6b15f4331468688d3` |
| Original canonical Wilson rows | `72a4394941aaeb47bf0831edd2b0f0ae1b3bb8287ae9f761f47f781fed8b0913` |
| Complete coupling rows | `6c406aaba3a6dedd1678bc0fc53fd40656ae91e1e56ae9e4ff11b9ed1c25fc0f` |
| Complete prime-only rows | `7d9a5a8720f0fba67f7aa2d22af33e51e5679595db31650c7aff18c2b121fe35` |
| Lower-distance certificate rows | `9db9ed2c386f66167c69d41c2f68a08b170bdf2b6899347d3aba38dd35c4a224` |

The coupling hash is SHA-256 of the script's compact ASCII JSON
serialization of the complete row tuples. It is distinct from the
pretty-printed compact report's raw file hash. The baseline uses the
earlier script's documented canonical row serialization.

## Formal verification

The final import graph built successfully with the pinned Lean 4.24.0
toolchain, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, and Mathlib
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`.

| Gate | Observed result |
| --- | --- |
| Final `lake build` | Exit 0; 7614 jobs. |
| Generated `Audit.lean` | Exit 0; all 262 registered declarations present. |
| Claim-to-audit comparison | Zero missing declarations; zero unexpected axioms. |
| `AuditAll.lean` | Exit 0; 263 project modules, 1549 theorem-or-axiom declarations, including 377 private declarations. |
| Direct project axioms | None. |
| Transitive axioms | Exactly `propext`, `Classical.choice`, `Quot.sound`. |

The root independently parsed the actual claim-audit output using the
repository's `parse_axiom_report` and `judge_axioms`, matched all 262
registry declarations, and confirmed the complete audit output before
updating the claim states. The generated import and audit files are
byte-identical to those used in the successful final run.

Only these five exact Lean statements are promoted in this round:

| Claim | Declaration | Scope |
| --- | --- | --- |
| A10.23 | `Brocard.ExceptionalPrime.exceptional_factorial_expansion` | Exact displacement identity and justified division. |
| A10.24 | `Brocard.ExceptionalPrime.lower_square_third_digit` | A10.15 integration and necessary square residue. |
| A10.25 | `Brocard.ExceptionalPrime.exceptional_displacement_valuation` | Exact valuation identity, with totalized zero convention. |
| A10.31 | `Brocard.ExceptionalPrime.exceptional_nonsingular_lifts` | Finite lifting above a prescribed nonzero initial root. |
| A10.32 | `Brocard.ExceptionalPrime.companion_prime_power` | Necessary finite companion divisibility and square congruence, including k=0. |

The broader singular classification, fiber counts and Haar measure from
the first round, and the companion sufficiency, norm-prime and general
lower-distance arguments in this round, remain reviewed written proofs.
The finite experiments are not Lean certificates for their entire ranges.

Machine-readable evidence, input hashes, command exits and complete-audit
output are in
[a10-final-lean-verification.json](data/a10-final-lean-verification.json).
The full claim-axiom output is preserved in
[a10-final-claim-audit.txt](data/a10-final-claim-audit.txt).

### Resource workaround

The prior import stall recurred under ordinary paging. A diagnostic
observed approximately 119 GB of reads in 195 seconds against roughly
4.3 GB of cached `.olean` files. This is evidence of severe read
amplification, not a fully established diagnosis of the underlying
resource cause. A final ordinary-paging complete-audit attempt was
bounded at 60 seconds and timed out without a reported proof error.

Successful final verification used the independently reviewed optional
Linux x86_64 interposer in
[lean_mmap_random.c](../scripts/lean_mmap_random.c). It preserves mmap's
syscall arguments, result and errno, adding only ignored-error
`MADV_RANDOM` advice to read-only `.olean` mappings. It changes neither
imported bytes nor Lean proof checking. No cache traces or compiled proof
artifacts were fabricated. Only regenerable setup manifests in this
branch's private copied cache were removed after checking the pinned Lake
implementation; the other checkout was not modified.

The final registered build, claim audit and complete audit completed in
86.03, 122.04 and 118.07 seconds, respectively, using that advice. These
times follow the genuine prerequisite compilation; they are not cold
build timings. The source hash is
`f64fbfa8e81642336eb205f02fae1c00a24276e153807da364ac436439200e77`.
No successful ordinary-paging audit is claimed.

## Tests and reproduction

The complete final Python suite passed: **86 tests in 10.76 seconds**.
Ruff and Mypy passed for the new arithmetic program and its tests.
The repository consistency checker reported **0 errors and 0 warnings**;
the generated files, source hashes and audit-log hash matched, and
`git diff --check` passed. The eight new arithmetic tests
compare independent formulations, including direct quartic residues,
norm-witness identities, the targeted factorial calculation and the
lower-distance certificates.

With the repository's pinned dependencies installed:

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python scripts/arithmetic/exceptional_prime_coupling.py \
  --start 32 --through 100000 --prime-through 1000000 \
  --witness-through 1000 \
  --output docs/data/a10-exceptional-prime-coupling.json
uv run pytest
uv run ruff check scripts/arithmetic/exceptional_prime_coupling.py \
  tests/test_exceptional_prime_coupling.py
uv run mypy scripts/arithmetic/exceptional_prime_coupling.py \
  tests/test_exceptional_prime_coupling.py
python3 -I scripts/check.py
uv run claims lean-verify
cd lean
lake env lean AuditAll.lean
```

`restore_db.py` is needed only for a fresh checkout. The computation
command recomputes both baseline tables; a locally retained CSV may be
reused with `--verified-rows PATH`, which accepts only the exact committed
range and canonical baseline hash. The committed report records the
portable full-recomputation command.

On Linux x86_64, the optional paging advice used for this verification
can be built from the committed source:

```sh
cc -O2 -Wall -Wextra -Werror -fPIC -shared \
  scripts/lean_mmap_random.c -o /tmp/brocard-lean-mmap-random.so
LD_PRELOAD=/tmp/brocard-lean-mmap-random.so uv run claims lean-verify
cd lean
LD_PRELOAD=/tmp/brocard-lean-mmap-random.so lake env lean AuditAll.lean
```

The repository `AGENTS.md` was followed. Its referenced external
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent
in this environment. Python used CPython 3.14.6 and the unchanged lockfile.

## Stopping decision

This final round closes the selected coupling investigation with written
proofs, independent review, reproducible exact computations and a completed
formal-verification gate for its five Lean statements. It gives a stronger
structural description of any close lower square and a general theorem
for the square-minus-one distance family.

It does not prove that the close exceptional-prime window is empty, improve
the already certified finite Brocard search range, or establish a global
bound for the necessary moving prime. The fixed-cutoff example and
Dirichlet argument explain why a finite small-prime list is insufficient;
the completed local classifications explain why repeatedly increasing
precision at a passing prime cannot supply a new obstruction. Further
progress would require an additional global constraint. No such conclusion
is asserted in this completed round.
