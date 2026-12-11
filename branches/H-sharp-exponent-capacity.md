# Sharp exponent capacity and nearly equal whole-block factors

Date: 2026-12-10. Branch: `research/side-exponent-capacity-sharpness`.
This work is unconditional. It uses no abc, GRH or announcement hypothesis.
AI-authored mathematics and AI reviews; no human review is claimed.

At a hypothetical solution n!+1=m^2, let N=n!/4 and let d_o,d_e be the odd
and even members of {(m-1)/2,(m+1)/2}. Their coprimality allocates each
prime-power block of N wholly to one side. Write K_odd(d) for the largest
exponent of an odd prime in d, with the empty maximum equal to zero.

The full proof is [H5-sharp-capacity-proof.md](../docs/research/H5-sharp-capacity-proof.md).
The [source audit](../docs/research/H5-sharp-capacity-source-audit.md) separates
published inputs, inherited research, exact computation and the new deductions.
The preceding [unregistered capacity draft](../docs/research/H-exponent-capacity-extension.md)
already supplied the layer identity and asymptotic constants. This branch
improves its explicit .91/.455 constants and supplies the matching constructive
converse; no claim of publication priority is made.

### H5.8 A uniform weighted-prime lower bound from a finite prefix

**Plain statement:** For every real x>=34000,

    sum_{p<=x} log(p)/(p-1) > log x - 0.5782.

**Proof idea:** H5.9 proves the stronger constant .57721 through 3600000.
For larger x, the exact weighted-prime identity and the published one-sided
theta estimates give

    S(x) > log x-gamma-.212167/log^2 x-(log x+2)/(x-1).

Both errors decrease; exact scalar certificates make their sum less than
.000937 at the endpoint, and certify gamma<.57722. This leaves a strict
margin to .5782. The asymmetric use of the two theta bounds is essential.

### H5.9 Exact prime-sum and layer certificates

**Plain statement:** Two independently written exact programs agree on the
weighted-prime inequality over every real x in [34000,3600000], using 256726
primes and 253089 right-endpoint checks. Independent factorial-valuation and
primorial-product methods agree on 19615 layer profiles for 4<=n<=1000 and
1<=k<floor(sqrt(n)).

**Proof idea:** Between primes the weighted sum is constant and log x increases,
so the left limit at the next prime is the worst endpoint. The producer uses
Eratosthenes and outward fixed-point logarithm intervals; the verifier uses a
segmented sieve with trial-divided base primes and separately rounded exact
rational terms. Their minimum-margin intervals overlap at x=3593311 from below,
with margin greater than .0002211699758. The independent layer digest is
`201a86037ba34bf098aca6a1fc1d5b43b62a00b751184f38f3ea1432fc7af6d9`.

The domain of the exact layer identity matters. At n=9,k=3, outside
n>=(k+1)^2, the actual odd-block product is 35 while the invalid tail product
is 945. Further boundary controls are retained. The C++ certificate also
refutes theta(x)>=.993x for every x>=34000: theta(40751-)<.993*40751.
None of these finite checks is a new Brocard search.

### H5.10 Explicit square-root-scale odd exponents

**Plain statement:** Every solution n!+1=m^2 with n>=10^9 satisfies

    K_odd(d_o) > (231/250)sqrt(n) = .924sqrt(n),
    K_odd(d_e) > (231/500)sqrt(n) = .462sqrt(n).

**Proof idea:** A cap k=floor(csqrt(n)) excludes every odd prime at most
y=n/(k+1) from the selected factor. The excluded complete blocks have mass
at least nS(y)-pi(y)log n-theta(y), by Legendre's formula. Apply H5.8,
the elementary bound pi(y)<=y/3+2, and the published global theta bound.
The remaining capacity is strictly smaller than the factor height forced by
a(a+1)=n!/4. The even side adds the whole normalized 2-block. Uniform error
majorants leave a certified positive contradiction margin exceeding
.000226680703623. The proof covers every n>=10^9, not only the endpoint.

### H5.11 The 29220-free and odd-part 14610-free classifications

**Plain statement:** The only positive solutions for which either m-1 or m+1,
or either normalized neighbor, is 29220-free are (4,5),(5,11),(7,71).
The same list is complete if the odd part of either neighbor is 14610-free.
Here k-free means that every prime exponent is less than k.

**Proof idea:** H5.10 forces odd exponents at least 29220 and 14610 on the
respective normalized sides throughout n>=10^9. The even side also has a
2-exponent at least floor(n/2)-2, which exceeds 29220. Unnormalizing preserves
odd exponents. P2.1 supplies the published finite complement through 10^9;
P1 supplies the three known pairs. That historical search was not rerun.
The separately reported 10^15 range is not used.

### H5.12 A matching constructive threshold for nearly equal coprime factors

**Plain statement:** Let c_delta=exp(1/2-gamma)/2^delta, with delta=0 for an
odd selected factor and delta=1 for an even selected factor. For each parity
separately, there are explicitly constructed whole-block factorizations

    n!/4=u_n v_n,  gcd(u_n,v_n)=1,  |u_n-v_n|>1,
    u_n/sqrt(n!/4)->1,  v_n/sqrt(n!/4)->1,
    K_odd(u_n)/sqrt(n)->c_delta.

Conversely, for each fixed 0<c<c_delta, any selected whole-block factor
with K_odd(u)<=csqrt(n) satisfies

    log(u/sqrt(n!/4)) <= n log(c/c_delta)+o(n),

so it cannot even have logarithmic balance o(n).

**Proof idea:** The capacity of all permitted blocks has relative logarithmic
mass n log(c/c_delta)+o(n). Choose its first exponent cutoff exceeding the
target size by the exact reserve n^(10ceil(log2 n)); the cutoff divided by
sqrt(n) tends to c_delta. Each layer jump near it has logarithmic mass
O(sqrt(n)log n). Remove a suitable fixed-cardinality product of primes in
(n/2,n]. Adjacent-prime exchanges make their product mesh tend to one by PNT,
giving factors asymptotically equal in relative size. Two straddling choices
have the same prescribed parity and give different unordered factor pairs;
at most one can be consecutive, so an exact comparison chooses the other.

This proves optimality of the leading constants for whole-block capacity and
relative size balance. It does not obstruct arguments using exact residues,
characters, Pell compatibility or the unit gap. The two parity constructions
are separate: one cannot cap both sides simultaneously, because one side
must contain the full 3-block of exponent about n/2.

### H5.13 Exact finite balanced constructions

**Plain statement:** At n=10000,20000,100000, both prescribed parity choices
give two exactly certified whole-block splits straddling sqrt(n!/4).
All twelve displayed pairs are nonconsecutive. The selected maximal odd
exponents are respectively (121,55), (153,74), and (320,155).

**Proof idea:** The producer uses Legendre valuations and an exact minimal
capacity crossing, followed by a monotone terminal-prime exchange with binary
search. An independent replay accumulates factorial valuations from the
factorizations of successive integers and checks the supplied products,
minimal cutoffs, parity, coprimality, exponents and rational size enclosures.
The certificates record the removed prime sets and exact integer hashes.
These are illustrative finite constructions, not an asymptotic proof or a
search for solutions. In particular the first two odd cutoffs, and the odd
cutoff 320 at n=100000, exceed sqrt(n); the programs use exact valuations
instead of applying the eventual tail identity outside its domain.

## Lean scope

`lean/SharpExponentCapacityDraft.lean` contains three auxiliary statements:
the elementary normalized-factor height, uniqueness of a consecutive pair,
and transfer of a product bracket to a squared relative-size bracket.
Lean/Lake were unavailable, so this source remains an unbuilt standalone draft.
No claim in this note is marked formalized, and no full build or axiom audit
is asserted. The draft does not prove the analytic theorems or the certificates.

## Remaining question

Can the exact unit gap force an additional exponent or allocation restriction
that the constructed near-balanced nonconsecutive factors cannot satisfy?
The explicit constants can also be tightened by better prime-count/floor
estimates, but that numerical task does not resolve the unit-gap obstruction.

## Continuation (2026-12-11)

[Signed-gap reconstruction and restricted logarithmic counting](../docs/research/H5-unit-gap-continuation.md): new candidate proofs and two-method finite certificates, pending independent review and registration. The results retain the exact unit gap and apply the concurrent C6 agreement argument to forced prime prefixes. The previous H5.8–13 claims and statuses are unchanged.

## Final continuation and handoff (2026-12-11)

[Variable-gap determinant packing](../docs/research/H5-gap-packing-final.md) extends the candidate counting argument to all primitive factorial splits and reaches the moving-prefix endpoint at half n log log n. The cap separation also extends to factorial-power gap tolerances. The arbitrary-depth nonfactorial false survivors delimit the signed-residue method. See the [consolidated final handoff](../docs/research/H5-final-handoff.md) for all evidence and review gates. The UGC and GP statements are unregistered written proof candidates, not independently reviewed or formalized; H5.8–13 are unchanged. This closes the branch's research delivery without a merge or a proof of the conjecture.
