# Hostile review of the H3 multistep reduction

Date: 2026-12-10. Reviewer: a separate OpenAI ChatGPT research subagent,
`formal_and_literature`. This is an AI review; no human review is claimed.
The reviewer wrote the preliminary standalone Lean source and literature note,
but did not write the mathematical design note, certificate generator, or
independent verifier being reviewed here.

## Decision and scope

**Pass for the written finite-reduction and modular-obstruction proofs, and
for the soundness of the two implementations inspected below.** No unresolved
mathematical or implementation defect was found in this scope. The algebraic
argument can support `derived` status after this review is recorded. A complete
numerical classification additionally requires a successful full-range run of
both programs; the small checks in this review do not substitute for that run.

The standalone Lean source remains an **unbuilt draft**. Neither its absence
of proof placeholders nor this informal review establishes a formalized claim.
No complete fixed-length classification is encoded in that Lean file.

The review covered:

- `docs/research/H3-multistep-theory.md`, all seven sections;
- `scripts/variants/multistep_even_products.py`;
- `scripts/variants/verify_multistep_even_products.py`;
- the positive, endpoint, and corruption controls in
  `tests/test_verify_multistep_even_products.py`, and the subsequently added
  `tests/test_multistep_even_products.py`;
- correspondence of `lean/MultistepEvenProducts.lean` with the elementary
  integer gap argument.

The existing generator `even_product_certificates.py` was inspected for its
role in constructing the polynomial. Its output is independently constrained
by the verifier's complete coefficient identity; soundness does not require
trusting the square-root expansion routine.

## Mathematical audit

### Reduction to two finite domains

Write `D^2 F = Z^2-B`, with positive integer coefficients of `Z`, a nonzero
coefficientwise nonnegative `B` of smaller degree, and `D>0`. For a positive
integer start, `Z>0` and `B>0`. A square therefore gives
`q=D*abs(y)` with `0<=q<Z`, so `j=Z-q` is a positive integer.

The coefficient bound

\[
C=\max_i\left\lceil b_i/(2z_{i+1})\right\rceil
\]

is positive. For `1<=J<2z0`, `A=ceil(C/J)` is at least one. If `a>=A`,
each `2Ja*z_(i+1)-b_i` is nonnegative, while `J*(2z0-J)` is strictly
positive. Thus `2JZ-J^2-B>0`, including the endpoint `aJ=C`.

The square comparison requires attention when `Z<J`. The design note handles
this correctly: then `j<=Z<J` directly. When `Z>=J`, both `q` and `Z-J`
are nonnegative, so the strict squared inequality implies `q>Z-J`, again
giving `j<J`. An additional check `Z(A)>=J` is unnecessary.

The resulting domains are exactly the prefix `[1,A)` and the gap interval
`[1,J)`. There is no missing start at `A-1`, and no tail gap at `J`. The
identities `D | Z-j` and `2jZ-j^2=B` were checked algebraically. Allowing
negative roots does not change the reduction.

### Modular projections

For each modulus, the projected set contains `Z(u)-Dv` for **every** modular
root `v` of `F(u)`. A genuine integer square supplies one such pair by
reduction, so removing a gap outside the projected set is sound. Different
moduli need not supply compatible witnesses: incompatibility can create
false positives, but cannot remove a genuine solution. The code correctly
requires an empty final gap list before claiming a complete tail exclusion.

No division by `D` occurs. The argument therefore also works when the modulus
divides the denominator, and when `D=1`. The modulus-two condition was checked
explicitly. Primality is not needed by the mathematical projection but is
validated by the implementations that use prime-specific square-root methods.

### Auxiliary extensions

The derivative calculation for `(B+j^2)/Z` is correct under its stated ratio
certificate. Positivity of `Z'` makes the derivative strictly negative, even
when `B'Z-BZ'` vanishes. This gives at most one positive root; it does not by
itself certify an integer root or eliminate it.

The half-unit brackets preserve the signs required before taking square
roots. Their strict inequalities give an open interval of width one half
for the starting value, and hence at most one integer candidate. All nine
listed rational constants and sufficient thresholds were independently
reproduced with exact `Fraction` coefficient matching and translation.

The power-of-two inverse-table argument is valid: the polynomial obtained
after dividing `Z-z0` by two has odd linear coefficient, even higher
coefficients, and odd derivative. The two possible lifts have opposite
images modulo the next power of two. The stated coefficient hypotheses were
checked at lengths 18, 22, and 26.

These extensions are not used by the committed empty-gap sieve method. Their
design calculations must not be described as the computation that establishes
the fixed-length classifications.

## Implementation audit

The primary interval sieve represents a full odd-prime period in `p` bytes
(eight repetitions of a `p`-bit pattern). It constructs the repeated byte
pattern and converts it to an integer once per modulus. At a block start
divisible by eight, shifting that integer right by
`8*((start//8) mod period_bytes)` gives the correct global residue phase.
The precomputed pattern has at least one complete extra byte period beyond
the block width, so the largest possible shift still leaves a full block.
The modulus-two pattern has one byte. Initial masks remove zero and discard
bits beyond the exclusive final endpoint. Lowest-set-bit extraction visits
each survivor once, in increasing order.

The independent verifier constructs its periodic mask as a geometric sum of
powers of `2^p`. Distinct period copies occupy disjoint bit positions, so
multiplication causes no carries between copies. The allocated width exceeds
the block size by at least one period, which makes every phase shift safe.
The independent traversal starts directly at the requested interval start,
uses arbitrary block sizes, and reverses the modulus order.

The verifier reconstructs `F` by balanced polynomial multiplication and
checks every coefficient of `D^2 F=Z^2-B`. It checks the signs, degree
inequality, exact coefficient bound, strict constant-term bound, both domain
endpoints, and distinct valid primes. Its modular root construction uses
Euler's criterion and Tonelli–Shanks; the primary method enumerates squares.
The two programs share the mathematical target and certificate data, but no
implementation imports. Sharing `Z` and `B` is acceptable because the
independent identity check validates all their coefficients.

Every prefix survivor receives an exact integer square-root test. The
verifier uses a balanced integer product and binary square root, independently
of the primary direct product and `math.isqrt`. Nonempty gap lists are
rejected even when both methods reproduce them. Empty lists are recomputed;
they are not trusted as assertions in the input document.

## Checks actually run by the reviewer

Runtime: Python 3.14.6 from `uv run`.

`uv run pytest -q tests/test_verify_multistep_even_products.py` passed all
22 tests at the reviewed snapshot. These include the genuine length-six
solution, exact-square length-four rejection, coefficient corruption,
endpoint omissions, invalid primes, false solution lists, and unresolved
gap rejection.

After the primary mask precomputation optimization and the addition of the
primary test module, a fresh process ran both modules together:
`uv run pytest -q tests/test_multistep_even_products.py tests/test_verify_multistep_even_products.py`.
All **41 tests passed**. The reviewer reread the optimized function directly
from disk and performed **600 further pointwise mask comparisons** in another
fresh process. These passed, including varied byte-aligned block widths and
partial final blocks. The primary SHA-256 below was reread after this check
and matches the optimized file. The performance change preserves the finite
coverage argument; no additional full-range rerun was needed for this review.

A separate deterministic pointwise audit, seeded with `20261210`, performed
77,447 checks:

- 1,200 comparisons of the two interval implementations against direct
  pointwise membership, with randomly selected residue conditions, short
  intervals, and different block boundaries;
- 96 comparisons of modular projections with direct enumeration of every
  pair `(u,v)`, for lengths 6, 8, 10, 22, 26, and 30 and moduli
  2, 3, 5, 7, 11, 17, 29, and 47;
- every residue at every prime below 1,000, comparing the independent modular
  square-root function with exhaustive root enumeration;
- full polynomial identities and strict tail inequalities at the cutoff,
  its neighboring points, twice the cutoff, and its square for the five
  records then available (lengths 6, 8, 10, 22, and 26).

Independent rational calculations reproduced the nine half-unit bracket rows
for lengths 6, 10, 14, 18, 22, 26, 30, 34, and 38, including each displayed
`lambda` and `L`. They also reproduced the seven coefficientwise ratio
certificates and the three power-of-two coefficient conditions stated in the
design note. These were scratch review calculations, not additional
registered full-range classification computations.

The review did not rerun a third full interval search for lengths 22, 26, or
30. Final classification evidence must identify the complete primary artifact
and its independent verification artifact, with hashes and ranges.

## Findings and resolutions

1. **Formal-source correspondence, resolved.** The first Lean draft imposed
   the unnecessarily strong assumption `J<=Z`. It was generalized to `Z>0`
   and a split on `Z<J`, matching the written reduction. This change has not
   been compiled; its draft status is unchanged.
2. **Scope of optional calculations, preserved.** The root-isolation and
   inverse-table material is a further design route. It is not a dependency
   of the executed empty-gap method and must remain separate in claims and
   reporting. Its numerical instances passed the review calculations above.
3. **Formal verification blocker, unresolved and disclosed.** `lean` and
   `lake` are absent, as is the pinned build cache. Compilation and axiom audit
   remain required before any formalized status. The referenced parent files
   `/home/agent/workspace/AGENTS.md` and
   `/home/agent/workspace/rules/mathematics.md` are also absent; the checkout's
   actual `AGENTS.md` was read, and no contents of those missing files were
   assumed or invented.

## Reviewed snapshot identifiers

These SHA-256 values identify the inspected snapshot. Later formatting or
additional tests can change a hash without invalidating the mathematical
review, but substantive changes require another review of the changed parts.

| File | SHA-256 |
| --- | --- |
| `scripts/variants/multistep_even_products.py` | `5cfab08c1a41ed0a7f15025a2fc81e37b676fca07d1f4ca4122bbd9e838de5ce` |
| `scripts/variants/verify_multistep_even_products.py` | `44c3363fc1670ae3129a9faa3adbd23417be0a23c583eb5ec77f504def35bf25` |
| `docs/research/H3-multistep-theory.md` | `2d54dcc395d9a238794c5af380a9bdc7888d2bf0381a5a1e9f44ba0b6b3e6bfe` |
| `lean/MultistepEvenProducts.lean` | `32dbd250a7fd90d6e82ecba6d11f4f10d87183a90731922707cd66a5735b9d64` |
| `tests/test_verify_multistep_even_products.py` | `d00f5d1a81b5c3f827f36a025f9c72b0eafa542f28d0c23b3528d7ddcaabf5c8` |
| `tests/test_multistep_even_products.py` | `4b9f3adcfcd0d2f0069c1ce9bb6e890a5ccfa4846826f63cc79c5ad160f4e71b` |

## Priority and literature limitation

This pass checks correctness and reproducibility, not novelty. The branch's
separate primary-source literature audit determines which classifications
were previously known. Neither an absence from the repository nor a source
that left a case open in 2003 establishes global novelty in 2026. No theorem
or classification in this review is asserted to be the first such result.
