# A10.60–72: continuation verification record

2026-12-10. Parent 8851218ff70263f0a51377f128e923369e724d71 on
research/unclaimed-direction-2026-12-10. The branch list was checked at
selection and again before integration. The concurrent structural-obstruction
branch remained at bda85f61f756a6a65ff4bd1ec20fdb51c723908b (lower-square
A10.40–49), and the new prime-support-frameworks branch covers outside-prime
Wilson/reflection methods, not this arbitrary-shift local calculus.

## Evidence boundary

This environment has GitHub connector read/write access but cannot resolve
github.com for direct Git, has no prior checkout, no elan/lake/Lean and no
subagent-spawning tool. The required parent workspace AGENTS.md and mathematics
rules could not be inspected locally. Repository AGENTS.md and the source of
the project checker, registry and generated-file renderer were read. New
mathematical proofs were adversarially self-checked (not independently AI
refereed). They remain heuristic in the claim registry, regardless of the
written proof arguments. A10.63 and A10.66 are computed: independent algorithms
agree on explicitly bounded ranges. A10.72 is a draft Lean proof, not compiled.
The project-wide build, axiom audit, full tests and formatting/type checks
were not performed in this runtime. No independent review or successful
build is claimed.

The primary analytic source for A10.68 is the already-recorded A10.51.
For A10.70 the Xylouris Theorem 1 page and Harper Theorem 6.11 page
were inspected, and for A10.62 the classical fixed-modulus prime
number theorem in Harper section 7 was inspected. The new proofs use
B3.15 explicitly only in A10.68–69, and ordinary abc only in A10.71.
No announced theorem is added. No human review is claimed.

## Reproduction (Python standard library)

~~~sh
python3 scripts/arithmetic/a10_local_depth.py --output /tmp/A10-local-depth.json
cmp /tmp/A10-local-depth.json docs/data/A10-local-depth.json
python3 scripts/arithmetic/a10_special_frontier.py --through 5000 --output /tmp/A10-special-frontier.json
cmp /tmp/A10-special-frontier.json docs/data/A10-special-frontier.json
~~~

Both exact programs ran successfully under Python 3.13.5. Complete
local image lists, finite density counts and literal quartic checks agreed.
The special frontier comparison enumerated primes independently,
used Wilson block reduction versus p-adic digit lifting, and compared
every failing row and depth. Git blob hashes of the executed code and
JSON reports were verified against the uploaded blobs. No results were
inferred beyond the stated finite ranges.

A separate all-prime small replay, run from the scripts directory:

~~~python
import a10_special_frontier as b
import a10_local_depth as a
from math import factorial
from hashlib import sha256

N = 160
band = {row for p in b.trial_primes(N) if 3 * p > 16 for row in b.wilson_rows(p, N)}
rows = set()
checks = 0
for n in range(16, N + 1):
    t = factorial(n) + 1
    for u in range(1, n + 1):
        for s in (-1, 1):
            c = u * u + s
            for p in a.primes(n):
                d = a.first_failure(t, c, p)
                checks += 1
                if d is not None:
                    rows.add((n, u, s, p, d))
assert rows == band
assert checks == 690864 and len(rows) == 2027
assert (
    sha256(
        "".join(",".join(map(str, row)) + "\n" for row in sorted(rows)).encode()
    ).hexdigest()
    == "023d344ad2da2f8fc4ef288ce045c40af563ee49a5a169c4ccd24736a0ef422a"
)
~~~

The band reduction is also proved independently in A10.64 in prose.
This extra small test checks that no lower-band or dyadic failure
was missed at the tested indices.

## Hostile self-check and unresolved review obligations

* The two-adic quartic does not reduce to a square test at the same
  exponent; factor separation has valuation exactly one, producing
  the one-bit correction. The finite enumeration checks that correction.
* Zero norm is handled separately, and negative integer leading
  units are reduced modulo the relevant prime or 8. The inverse
  leading unit at odd p has the same Legendre symbol as the unit.
* E=2 is not an automatic lift: Wilson's formula yields j^2-epsilon r!
  and cancellation needs additional precision. Five finite rows
  first fail at exponent 5; no unconditional depth cap is claimed.
* The singular construction for unrestricted shifts is at fixed n
  but arbitrarily large u; it does not contradict the previous
  bounded-window fixed-modulus theorem.
* Local density has a fixed-n limit in the shift variable. The
  separate large-sieve bound is needed for moving windows.
* In the discriminant calculation, 2 already ramifies, the third
  square root is only added when a raw odd divisor is missing, and
  the odd modulo-4 character is counted only on its parity kernel.
  A lifted Frobenius has no independently prescribed third sign.
* The abc filter has two normalized positive triples and an
  unspecified constant. It is not a new effective Brocard cutoff.

An independent mathematical referee should review these arguments
and the exact source hypotheses before changing their status.
Re-run the repository check and pinned build/audit in a complete
checkout before promoting the Lean draft. Brocard's problem itself
is not solved by this continuation.
