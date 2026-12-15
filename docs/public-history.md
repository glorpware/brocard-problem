# Reading the public history

This edition preserves 854 research and maintenance commits, their dates
and their merge relationships. The public repository has one branch,
`main`. Earlier references to branches, pull requests and review status
describe the research process at the time.

Internal commit citations point to the corresponding public revisions.
Some links to retired branches open the relevant manuscript on `main`.
In the [PRO source table](research/2026-12-12-pro-sources.md), the original
pull request numbers link to the reviewed commits.

## Checking the evidence

Historical byte counts, file and tree hashes, and SHA-256 checksums describe
the inputs and outputs at the time of each run. Updating a citation changes
the bytes of a file and may also change the digest of a report that records
that file's hash. The Lean sources are unchanged.

Two checks compare exact file hashes during replay. The public checks use
the right column below. Both changes to the inputs were substitutions of
the base commit ID. The recorded numerical results are unchanged.

| Input | Original SHA-256 | Public SHA-256 |
| --- | --- | --- |
| [check_same_side_results.py](../scripts/arithmetic/check_same_side_results.py) | `3cab12168fdcece5b8f50d06519606a4f7249866bc5392e7e5c212b2fc5d3603` | `ed12beee9fe607f187b0fc040b191ae14f1e8d9e04d5552ba2d8150419518220` |
| [A6-plateau-certificates.json](../docs/data/A6-plateau-certificates.json) | `37eb3c108a52ae81387a8c8f025eaa9a6cd95abb34213ee0ff10009f6c5d38c4` | `56a540967d36dcd0aa6fae92ddd17d57d3a28a174ce2f291e705d65b8909e058` |

Run the checks from the repository root.

```sh
python3 -I scripts/arithmetic/check_same_side_results.py
python3 -I scripts/arithmetic/verify_pell_plateau_certificate.py
python3 -I scripts/arithmetic/pell_exact_valuation_signature.py --check-output docs/data/A6-exact-valuation-signatures.json
```

The [replay guide](research/consolidation.md) describes the computations
and their limits. The [optional report builder](computations/README.md)
checks five regenerated reports against their original SHA-256 values.
The [Lean verification record](research/height-verification.md) gives the
toolchain and commands for the classification proof.
