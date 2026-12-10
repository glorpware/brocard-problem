# A10.73–86 continuation — verification record (2026-12-10)

Base: research/unclaimed-direction-2026-12-10, commit 720afd817136d2474ba674baee2d6fb9ab652590.
The continuation covers positive class-field witnesses, the negative infinite-place
distinction, second-order Wilson frontiers, global factor capacities, rigorous
fixed-character mass signs, an explicit conditional mass tail and the full
large-sieve denominator. See branches/A-class-field-shift-obstructions.md.

The four new scripts were executed locally. Each output is reproduced in full
in docs/data, with Git blob IDs checked against the local executed sources and
outputs. The independent methods are specified in the corresponding claim.
Reproduction from the repository root (Python 3, standard library only):

```sh
python3 scripts/arithmetic/a10_raw_witness.py --through 500000 --prime-cap 512 --output /tmp/A10-raw-witness.json
python3 scripts/arithmetic/a10_frontier_cubic.py --through 100000 --t-cap 512 --edge-prime 10000 --output /tmp/A10-frontier-cubic.json
python3 scripts/arithmetic/a10_mass.py --through 5000 --u-through 32 --output /tmp/A10-mass.json
python3 scripts/arithmetic/a10_mass_constants.py --u-through 32 --periods 32 --prime-cutoff 4096 --output /tmp/A10-mass-constants.json
for name in raw-witness frontier-cubic mass mass-constants; do
  cmp "/tmp/A10-$name.json" "docs/data/A10-$name.json" || exit 1
done
```

Exact source and output Git blob IDs:

| experiment | source | output |
| --- | --- | --- |
| raw witness | 33d0303d5481c660a87dc2719468bcc5b5565d8e | 2c22bbca9cda75372121611360e8cc59bd24d686 |
| cubic frontier | ae9f7d1f148667cc7a1de38f002c1b1014ac5422 | 362286b4d789c32bce57451eb60178f9cc3d709a |
| block capacity | 9e61d314542660f8d053b2c50e459d4357ef3a12 | 5b5fc2a011105d85660ca4b28fd84cc383dee028 |
| mass constants | c206479ae774ecbbc5d65b10a63e0d7c8cece8b3 | b191b46303ccffa23e87e4b785c3f8401ee7c86f |

Scope of checks: complete output equality for the two methods where specified,
exact edge checks and interval overlap, analytic derivation and arithmetic
self-check. The external class-field, Minkowski and Chebotarev statements were
consulted. The new proofs have not received an independent hostile-referee
review; all written claims remain heuristic in the registry, including the
explicit conditional tail. Only the four experiments are marked computed.
A10.84 is conditional on B3.15, not on abc.

Blockers: this session has no previous local checkout, no working direct Git
network access, no available subagent/referee capability and no pinned Lean
toolchain. The parent workspace instructions were not accessible; repository
instructions were read via GitHub. No complete repository test run, Lean build,
or axiom audit was performed. The Lean source is therefore draft, with no
formalization claim. Repository integration uses the GitHub connector, and
the main branch is not changed. The new research direction was selected
by the assistant after checking the available concurrent branch topics.
The raw and cubic scans are finite; the factorial capacity scan is not an
actual Brown-root enumeration. Neither the negative full linear window
nor the unbounded Brocard conjecture is solved here.
