# Sharp exponent capacity: research handoff

Date: 2026-12-10. Branch: `research/side-exponent-capacity-sharpness`.
Base main: `1b9187c444631a7887f18b80a284ffe490832830`.
Reservation: `1d5beeae6d1997384b3891d29290c8f5ff70f387`.

## Result and relevance to the factorial equation

For a hypothetical solution `n!+1=m^2` with `n>=10^9`, the odd and even
members of `{(m-1)/2,(m+1)/2}` have an odd-prime exponent strictly greater
than `.924 sqrt(n)` and `.462 sqrt(n)`, respectively. These bounds are
unconditional and hold over the entire infinite range. They imply the
29220-free neighbor and 14610-free odd-part classifications when combined
with the repository's published finite input P2.1.

The complementary result identifies the exact leading threshold of this
capacity argument. Let `N=n!/4` and `c_delta=exp(1/2-gamma)/2^delta`, with
`delta=0` specifying an odd selected factor and `delta=1` an even one.
For each choice separately, explicit unitary factorizations `N=u_n v_n`
exist at every sufficiently large integer n such that

    gcd(u_n,v_n)=1, |u_n-v_n|>1,
    u_n/sqrt(N)->1, v_n/sqrt(N)->1,
    K_odd(u_n)/sqrt(n)->c_delta.

For any fixed positive c below this threshold, an eligible selected factor
with `K_odd(u)<=c sqrt(n)` instead has

    log(u/sqrt(N)) <= n log(c/c_delta)+o(n).

Thus it cannot even have logarithmic balance with error `o(n)`. The matching
construction proves that complete-block capacity and relative balance have
reached their leading-constant limit. It supplies no bound of order one on
the integer gap. The two parity constructions are separate; both factors
cannot have square-root-scale exponent caps, since one contains the entire
3-block.

The existing unregistered
[capacity extension](H-exponent-capacity-extension.md) already supplied
the layer identity, the leading constants and proposed `.91/.455` bounds.
This branch contributes the stronger explicit estimates, their independent
certificates and reviews, and the constructive converse with relative
balance tending to one. No publication-priority claim is made.

## Registered evidence

| Claim | Status | Scope |
| --- | --- | --- |
| H5.8 | derived | `S(x)>log(x)-.5782` for all real `x>=34000` |
| H5.9 | computed | Exact weighted-prime prefix through 3600000 and 19615 finite layer profiles |
| H5.10 | derived | Strict `.924 sqrt(n)` / `.462 sqrt(n)` odd-exponent bounds for all `n>=10^9` |
| H5.11 | derived | Restricted classifications using H5.10 and the accepted published P2.1 input |
| H5.12 | derived | Sharp capacity converse, relative balance, and explicit nonconsecutive selection |
| H5.13 | computed | Twelve exact nonconsecutive balanced factor pairs at three finite indices |

The [branch note](../../branches/H-sharp-exponent-capacity.md) gives the
plain statements and proof ideas. The
[canonical proof](H5-sharp-capacity-proof.md) has SHA-256

    eed6b5e678d430b53c6778dc0e484bd925d3832441edcd060cee60d353e9b8fd

The complete manuscript passed an independent hostile review by the
`independent_certificate` agent. That agent authored the separate finite
prefix verifier but did not author the analytic deductions or converse.
A second agent, `explicit_capacity`, independently reviewed Part III only;
it had authored Part I and does not claim an independent review of that
part. Both are AI reviews, with their scope and source inspections recorded:

- [Full hostile review](H5-sharp-capacity-hostile-review.md).
- [Independent converse review](H5-sharp-capacity-converse-referee.md).
- [Claim translation and registration audit](H5-sharp-capacity-registration-audit.md).
- [Published inputs, inherited results and source-read boundaries](H5-sharp-capacity-source-audit.md).

No human review or Lean verification is claimed. The standalone
`lean/SharpExponentCapacityDraft.lean` contains three auxiliary proof
attempts, outside the generated Brocard module imports. Lean and Lake,
including the usual elan executables, were unavailable. The file remains
an unbuilt draft, and no claim was promoted to `formalized`.

## Exact computation and failure controls

The C++ producer and independent Python verifier certify
`S(x)>log(x)-.57721` for every real x in `[34000,3600000]`. They enumerate
256726 primes and test 253089 endpoints, including left limits before prime
jumps. The minimum is at `3593311^-`. The two exact outward intervals
overlap and lie above `.0002211699758` for the residual
`S(x)-log(x)+.57721`. No floating-point inequality determines a pass.

The producer uses ordinary Eratosthenes with 25 atanh terms and outward
fixed-point arithmetic on a `10^18` grid. The independent verifier uses a
segmented sieve with trial-divided base primes and 24 separately rounded
exact rational terms on a `10^20` grid. The root rerun of the verifier
reproduced the committed report byte for byte. The analytic tail beyond
3600000 uses inspected published theta estimates; it is a proof, not an
extrapolation of this finite computation.

Independent exact factorial-valuation and primorial-product computations
agree on all 19615 profiles with `4<=n<=1000` and
`1<=k<floor(sqrt(n))`. Their shared digest is

    201a86037ba34bf098aca6a1fc1d5b43b62a00b751184f38f3ea1432fc7af6d9

The encoding is ASCII `n,k,product` followed by a newline, ordered by n and
then k. Out-of-domain controls include `(n,k)=(9,3)`, where the actual odd
capacity is 35 while the incorrectly applied tail formula gives 945.
The C++ program also certifies `theta(40751^-)<.993*40751`, closing the
unsuccessful uniform-theta shortcut. The weighted-prime route avoids that
false intermediate claim.

Exact scalar intervals certify a uniform contradiction margin exceeding
`.000226680703623`. The independent reviewer separately recomputed the
scalar inequalities, obtaining the positive rational lower bound

    7521265746226911767 / 33180000000000000000000.

The balanced producer supplies both size orientations for each of six
`(n,parity)` cases. Its independently written SPF replay verifies the full
integer products and all complete blocks, minimal capacity cutoff, minimal
removed-prime count, parity, gcd, exponent maxima, hashes, bit counts and
rational relative-size enclosures. All twelve pairs are nonconsecutive.

| n | Odd selected-factor maximum | Even selected-factor maximum | Pairs |
| ---: | ---: | ---: | ---: |
| 10000 | 121 | 55 | 4 |
| 20000 | 153 | 74 | 4 |
| 100000 | 320 | 155 | 4 |

All three odd finite cutoffs are outside the eventual simplified-tail
domain; both programs correctly use exact valuations there. Five controls
corrupting a prime set, enclosure, hash, gap bit count or cutoff are rejected.
The root rerun reproduces the independent replay report byte for byte.
These examples test the construction; the written proof establishes the
asymptotic theorem and its every-sufficiently-large-n quantifier.

## Reproduction

Run from a complete checkout of this branch. The new arithmetic scripts
use only the Python standard library; they ran here with Python 3.12.16.
The repository's development environment separately specifies Python 3.14.
The C++ program ran after compilation with g++ using C++17.

```sh
g++ -O2 -std=c++17 scripts/arithmetic/sharp_capacity_prime_sum.cpp -o /tmp/sharp-capacity-prime-sum
/tmp/sharp-capacity-prime-sum > /tmp/prime-sum-producer.json
cmp /tmp/prime-sum-producer.json docs/data/sharp-exponent-capacity/prime-sum-producer.json
python3 scripts/arithmetic/verify_sharp_capacity.py --output /tmp/prime-sum-verifier.json
cmp /tmp/prime-sum-verifier.json docs/data/sharp-exponent-capacity/prime-sum-verifier.json
python3 scripts/arithmetic/sharp_capacity_scalars.py > /tmp/scalar-margins.json
cmp /tmp/scalar-margins.json docs/data/sharp-exponent-capacity/scalar-margins.json
python3 scripts/arithmetic/sharp_capacity_balanced.py --output /tmp/balanced-splits.json
cmp /tmp/balanced-splits.json docs/data/sharp-exponent-capacity/balanced-splits.json
python3 scripts/arithmetic/verify_balanced_capacity_splits.py /tmp/balanced-splits.json --output /tmp/balanced-verifier.json
cmp /tmp/balanced-verifier.json docs/data/sharp-exponent-capacity/balanced-verifier.json
```

All five report files are deterministic. Certificate schemas, source hashes
and targeted metadata checks are recorded in
`docs/data/sharp-exponent-capacity/verification.json`.
The prime-sum verifier's implementation notes are
[retained separately](H5-prime-sum-certificate-notes.md).

## Coordination and integration scope

The reservation commit was published before substantial research. Current
main, live branches, open pull requests/issues, and nearby research plans
were inspected. The independently claimed Frey-isogeny, moving-prime smooth
support, sparse support, Pell-dilation and Pade-cutoff problems are distinct.
The later effective signed-witness plan was also read. Immediately before
registration, all live claim dumps were inspected and H5.8 through H5.13
were free. Exact observed heads and the no-collision result are retained in
`docs/data/sharp-exponent-capacity/registration-heads.json`.

Authenticated GitHub reads and writes were available; shell Git transport
had no credentials. Work used an isolated sparse checkout reconstructed
from the exact main Git objects. Publication uses the authenticated GitHub
Git-data API with an expected-head lease. The final publication record
identifies the verified research commit. No merge is performed.

Targeted checks cover SQLite integrity and foreign keys, preservation of
every pre-existing claim/evidence row, evidence requirements, generated
index consistency, translations for the six new claims, digest limits,
proof-review hashes and independent report agreement. The sparse checkout
does not support an honest full-project check: unmaterialized historical
source files, the full test suite and the Lean build/audit were not run.
No earlier main-branch build is represented as validation of this branch.

## Main unresolved question

Can the exact condition `|u-v|=1` force an additional exponent or allocation
restriction that these nonconsecutive near-balanced constructions cannot
satisfy? Any improvement beyond the leading capacity constants must use
information stronger than complete-block availability and relative size.
The explicit numerical constants can still be improved toward their
asymptotic limits, but that alone will not settle the unrestricted equation.

## Final continuation pointer

The 2026-12-11 [consolidated final handoff](H5-final-handoff.md) adds the two continuation phases, their evidence, limitations and the final open problem. The original evidence and its statuses above are unchanged.
