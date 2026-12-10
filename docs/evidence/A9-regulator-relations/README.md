# A9 regulator-relation evidence

Run from this directory (C++17 and GMP development headers/libraries required):

    g++ -O3 -std=c++17 -Wall -Wextra regulator_threshold.cpp -lgmpxx -lgmp -o /tmp/regulator_threshold
    /tmp/regulator_threshold 1000 16 > /tmp/regulator_1000_16.csv
    cmp /tmp/regulator_1000_16.csv regulator_1000_16.csv
    python3 packing_checks.py > /tmp/packing_checks.json
    cmp /tmp/packing_checks.json packing_checks.json

The two exact bounded methods compare maximal-order fundamental units of
either norm sign against R_n^e for every 2<=n<=1000, e=1..16. Bit e-1 of
mask is one iff epsilon_n<=R_n^e. Zero mask and zero trace/sign mean the
unit exceeds every tested threshold, not that the unit group is trivial.
Both algorithms share Legendre CF completeness; they independently use
quadratic vs rational continued fractions and norm identity vs quadratic
form recurrence, and independently reconstruct D_n and R_n.

999 indices, 15,984 threshold decisions; 6,234,945 vs 6,234,947 convergent
iterations. Same mask for every index, identical trace/sign for every
unit in range. For n=42..1000 every regulator exceeds13 log R_n, and for
n=44..1000 every regulator exceeds16 log R_n. No numerical abc constant
or eventual threshold inferred.

Python 3.13.5 exact scalar diagnostics: 182 fields, 149,240 elements,
145,148 non-invariant, 1,306,332 packing tests; all passed. Invariance
predicates agree; cyclic maxima v=2..10 checked by permutations and cut
formula. The scalar check does not verify the general analytic proof.
The explicit invariant-principal-ideal counterexample is retained.

SHA256 of executed sources and completed outputs:

    a4198a359a443bb1c6f4b44a9bcbf9d2c1683f7ac7b8c7ca48160e91f9e9f74c  regulator_threshold.cpp
    32a38e36e28099aa0d25365263427de3b4dbaab123e856be98167fcbcc911f45  regulator_1000_16.csv
    65bf773edbe4aaa3202aa2db2bb64b7024dc3919019fbdb505d34b1e0b254ea6  packing_checks.py
    958567f9ee76fe27ba92108f40821f9aa202bce9a71439aff55c19f042d23804  packing_checks.json

The Git blob hashes match the locally tested files. C++ compiled with
warnings enabled and completed with assertions enabled; no full-project
test/lint/checker, independent referee review, or pinned Lean build
performed. The draft scalar lemma is not promoted to formalized.

## Archived preliminary runs (2026-12-10 closeout)

Two surviving earlier local CSVs are now archived in original form:

    /tmp/regulator_threshold 100 8 > /tmp/regulator_100_8.csv
    /tmp/regulator_threshold 1000 8 > /tmp/regulator_1000_8.csv

They are supplementary, not independent new computations or additional
claim promotions. During closeout all their masks matched the low eight
bits of the full 16-threshold run, and every recorded in-range trace/sign
matched that run.

SHA256:

    37a52b85cb4d798b4476edeb517da0a7bbebe5ab971bc293dfa73214e792a91e  regulator_100_8.csv
    8c0860b15be84d893daf3b657270925212ba615631bae21181749a54741aa554  regulator_1000_8.csv

The [closeout report](../../research-A9-closeout-2026-12-10.md) and
[read-back checks](../A9-closeout/numeric-readback.json) describe final
verification scope; no new full pinned Lean build or independent
mathematical review is claimed.
