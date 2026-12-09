# Square-cofactor evidence

These compact files record the complete finite range and all positive
representations found for `n! = s²(x²-1)`, with `s>=1,x>=2`. The JSON
lists the two full-range agreement hashes and the separate divisor-prefix
hash, including empty solution lists in the full-range hash inputs.

## Reproduce the completed 1000-index scan

From the repository root:

```sh
python3 scripts/arithmetic/square_cofactor_scan.py --limit 1000 --divisor-limit 50 --output /tmp/scan-1000.json
cmp /tmp/scan-1000.json docs/evidence/A9-square-cofactor/scan-1000.json
```

The deterministic output contains 16 solutions on 14 indices, maximum
multiplicity two and last index 27. The full-range result hash is
`456183df589bcb47ce2efd86e18e4840b4ad1956479e04455d19f6e0a09eae98`.

## Reproduce the complete 5000-index result

```sh
python3 scripts/arithmetic/square_cofactor_scan.py --limit 5000 --divisor-limit 50 --progress-every 500 --output /tmp/scan-5000.json
cmp /tmp/scan-5000.json docs/evidence/A9-square-cofactor/scan-5000.json
```

Both methods agree at all **4997 indices**, from 4 through 5000. The
solution table is the same 16 representations on 14 indices; there are
no representations for 28 through 5000. The maximum multiplicity is two
at 7 and 10.

| Method | Convergents processed | Result SHA256 |
| --- | ---: | --- |
| Quadratic CF and unit powers | 33,409,379 | `f8ed6b9ec09d812763a644890f22b7eb56ab05dc15e00b73b397ac4e706942b3` |
| Rational bracket and Euclidean CF | 33,409,432 | `f8ed6b9ec09d812763a644890f22b7eb56ab05dc15e00b73b397ac4e706942b3` |

The independent square-divisor prefix through 50 has result SHA256
`3ad22e85a14f608eefbee8fe796e9a11886b4d244a230f737c89c3c7f529d0e6`.
The full `scan-5000.json` file has SHA256
`57d2465403948fddee444d2198bd87e3e285b20b0adcca53148212b26e7a2ed8`.

The larger run performs tens of millions of exact convergent steps; it
is a research computation rather than a routine unit test. The progress
flag changes terminal output only, leaving the deterministic JSON unchanged.

The committed script is self-contained and uses exact integer arithmetic.
Its SHA256 and validation environment are recorded in `verification.json`.
The code and evidence are published together in the research branch; the
base commit recorded there predates the new code.

## Independence and completeness

Method A uses the quadratic continued fraction and powers of the
fundamental Pell unit. Method B uses a finite rational square-root bracket,
the Euclidean algorithm and direct norm tests. They independently build
the factorial squarefree decomposition, by trial-factor updates and by
Legendre valuations respectively. Both rely on the mathematical
continued-fraction completeness criterion; their arithmetic implementations
are separate. The exact square-divisor check through 50 uses no Pell theory.

For a Pell point `x/y` with `y<=Y`, the rational bracket
`r=floor(sqrt(D*(8Y²)²))/(8Y²)` satisfies

```
|x/y-r| < (1/(2sqrt(2))+1/8)/y² < 1/(2y²).
```

Thus it must be a convergent of that rational number. The exact hypotheses
are present in the pinned Mathlib statements
`Real.exists_rat_eq_convergent` and `Real.exists_convs_eq_rat`.
The congruence prefilter modulo 64 only rejects pairs whose norm cannot
equal one, then every surviving pair receives an exact norm test.

The two completed 1000-index scans, before and after this performance
filter, produced byte-identical deterministic JSON. Six new scientific
tests include exhaustive small denominator enumeration, which also checks
the completeness theorem's use in boundary cases.

## Evidence limits

Only complete output files establish a checked range. Progress messages
from a running scan and an interrupted slower attempt are not certificates.
No finite computation in this directory proves an eventual assertion.
The conditional infinite result is a separate reviewed proof using abc
with an unspecified constant and sixteen fixed prime bands.

## Lean verification scope

All four new Lean files compiled individually with the pinned Lean 4.24.0
and Mathlib revision. The three structural modules are recorded in
`lean-targeted-build.txt`; the scalar certificate's successful build is
recorded in `lean-full-build-initial.txt`. The targeted audit in
`lean-targeted-axioms.txt` covers six new declarations and four existing
dependency theorems, using only `propext`, `Classical.choice` and
`Quot.sound`. All four files also passed a final recheck with the exact
project option `-DautoImplicit=false`, recorded in
`lean-project-options-build.txt`.

The full project gate is **incomplete**. The final attempt did not produce
a completed build or project audit, and its final exit status was not
captured after its process session became unavailable. The available raw
output is `lean-full-build-incomplete.txt`; `lean-checks.json` records
commands, observations and the boundary of the successful checks.
The original imports of five temporarily narrowed dependency files were
restored before that full attempt and are unchanged in the branch.

Claims A9.13, A9.14, A9.15 and A9.19 therefore remain reviewed `derived`
claims with draft Lean build records. The main abc/PNT theorem A9.16 is
a written derivation, not an end-to-end Lean theorem. Reproduction on an
environment that completes the full build and audits is required before
formal status can be promoted.
