# Moving-prime smooth support: evidence and handoff

Research branch: `research/side-moving-prime-smooth-support`.
Base main: `1b9187c444631a7887f18b80a284ffe490832830`.
Reservation commit: `76d4280586a68d0fa9f7f6db9ba477dda162791e`.
First mathematical milestone: `06ce31102971eb1f444c62e9e85d6c02010baf94`.

## Completed result and evidence state

The [proof note](../../branches/T-moving-prime-smooth-support.md) gives
T6.1-T6.8. T6.1-T6.5 and T6.7-T6.8 are `derived` after independent hostile
AI proof review. T6.6 is `computed`; T6.8 has an unbuilt `draft` Lean source.
The complete claims were originally registered as T5.1-T5.8 and renamed
after a concurrent branch collision; the
[registration and review map](T6-registration-and-review-map.md) preserves
the exact unchanged mathematical targets and reviewer reports.

The independent full referee passed T6.1-T6.8 at written-proof and exact-code
scope. A second independent referee passed T6.1-T6.3 after separately
checking Yu's original formulas and the complete height/asymptotic argument.
Both reports identify their inputs by SHA-256. No human review is claimed.

The main necessary condition is

    n < 4 C_k (p/log p)^2 (log n)^k log(32 C_k n^2 (log n)^k),
    C_k = 2^(10k+18)(k+1)^5,

for positive n-smooth neighbours X,Y carrying v_p(n!/4) on X, n>=8,
k=omega(Y). It implies growing support uniformly for p<=A*n^alpha,
alpha<1/2. An elementary rank-one proof gives liminf p/sqrt(n)>=1/sqrt(2),
and a sharp single-binary-depth classification excludes rank one at every
n>=10. A Fermat-number counterfamily supplies infinitely many examples
with p=n and rank one. These are necessary allocation restrictions;
they extend no direct Brocard search interval and do not improve R4.7
under its stronger full-factorial-product hypotheses.

More explicitly, the uniform finite-parameter consequence is

    k(loglog n + 23) > log n - 2log p - loglog n - 6,  n>=4.

For fixed A>=2, 0<=alpha<1/2 and eta>0, this forces

    k >= (1-2alpha-eta) log n / loglog n

for all sufficiently large n with p<=A*n^alpha, with an effective onset
depending only on A, alpha and eta. The source referee gives an explicit
large onset. For fixed K and k<=K along any unbounded eligible sequence,

    liminf p (log n)^((K-1)/2) / sqrt(n) >= 1/(4 sqrt(C_K)).

The elementary prime-power result improves the rank-one case to
liminf p/sqrt(n)>=1/sqrt(2). Its binary specialization has exactly one pair
at each n=8,9, namely X=2400,Y=2401=7^4, and none at any n>=10.
The binary cutoff is also independently recorded on the concurrent
sparse-support branch; neither registration claims publication priority.

For the counterfamily, take X=F_j=2^(2^j)+1, Y=F_j-1 and let p_j be the
largest prime divisor of F_j. Then n=p_j gives an eligible rank-one pair,
and the same pair works for every p_j<=n<2p_j. Pairwise coprimality of
Fermat numbers proves these prescribed primes are unbounded. This closes
the attempted extension to arbitrary moving primes without assuming
infinitely many Fermat primes or factoring all Fermat numbers.

## Evidence actually executed

Python 3.12.16 executed the following standard-library-only programs:

```sh
python scripts/arithmetic/moving_prime_support.py
python scripts/arithmetic/verify_moving_prime_support.py
python scripts/arithmetic/moving_prime_support_census.py
```

The first two agree on the entire sorted list of 27 binary tuples from
17,558 signed cases at n=4..23, using a proved exponent bound and no
arbitrary height cap. CSV SHA-256:
`ad704dc4e4ce540463224118ef5316ccab0a0bd18b3884adf1fe279ed064deb1`.
The verifier has 234 binary congruence passes. The independent diagnostic
agrees on 8,270 oriented records at n=4..40 and max(X,Y)<=20,000.
Its record digest is
`873129290bb5fd6dc62553314c8efaa7126a18555e81d7330a3381974f938603`.
The complete binary lists and diagnostic summary are committed in
`docs/data/moving-prime-support/`.

The full hostile referee independently reran all three programs, matched
the complete stored JSON objects and hashes, and checked 329,238 additional
exact factorial-depth instances for n=8..2000. That finite supplement does
not replace the proof of the universal depth inequality or the infinite tail.

Scoped registry validation checked every new claim's evidence requirements,
branch translations and Lean ownership, all generated index/root/audit files,
the digests, and equality of claims.sql with the working database. It found
no issues. Every pre-existing claim, source, dependency, review and computation
row was preserved. `git diff --check` passed. These are scoped validations,
not a full test-suite or workspace-gate claim.
The final scoped validation also checks that claim renaming preserves every
reviewed proof body, every script and every stored computational result.
Its machine-readable record is
[`validation.json`](../data/moving-prime-support/validation.json).

## Literature and correction record

Yu's 2013 original journal PDF was read at printed pages 318-324, with
visual checks of displayed formulas on pp.320,323,324. The full derivation,
download URL, theorem locators and source SHA-256 are in
[T6-yu-source-audit.md](T6-yu-source-audit.md).

A draft transcription confused Euler's e in the source coefficient with
the local ramification index. That omitted e^k. Visual reinspection caught
the error before any proof review or promotion; C_k was increased from
2^(9k+18)(k+1)^5 to the corrected expression above. The source maximum
max(log B,f log p) is also retained. Yu's 2007 original was not obtained;
no claim says it was inspected. The inaccessible 2007 bound and the
project's announced hypotheses are not dependencies of these results.

## Formal and environment limitations

The repository pins Lean 4.24.0 and matching Mathlib. No Lean or Lake
executable is installed here; no build or axiom audit was run. T6.8 is
the scalar multiplication lemma only and remains `draft` in the registry.
The analytic theorem is not a Lean result.

The isolated checkout was reconstructed through authenticated GitHub APIs
and checked against the exact main commit and tree hashes. It is sparse;
unrelated files remain unmaterialized. The project's full Python environment
requires 3.14, whereas the executed standard-library tools used 3.12.16.
No full project or workspace check is claimed. Direct Git transport lacks
credentials; publication uses Git data objects and ref updates with explicit
branch-head read-back. Main is not modified or merged.

## Remaining question

Determine the optimal one-depth obstruction near p on the scale of sqrt(n),
with bounded opposite support. Neither the coefficient 1-2alpha nor the
rank-one constant 1/sqrt(2) has been proved optimal. A separate obstacle is
combining necessary one-prime restrictions into exclusion of every complete
factorial prime-power allocation.
