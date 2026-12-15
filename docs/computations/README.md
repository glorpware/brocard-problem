# Rebuilding the computation reports

The files below are optional outputs. The repository keeps the arguments,
the scripts, the [expected hashes and run summaries](report-manifest.json),
and the inputs needed to recompute them. Lean does not read these reports.

From the repository root, run one report or all five. Use the pinned
Python version and Node.js 22 or later for the JavaScript audits. The two
longest audits can take several minutes.

```sh
python3 scripts/rebuild_reports.py --only profiles
python3 scripts/rebuild_reports.py
```

The [driver](../../scripts/rebuild_reports.py) checks each regenerated file
against its original SHA-256 before writing it. If an existing file differs,
it stops and leaves that file alone. All five output paths are ignored by Git.

| Argument for `--only` | File under `docs/computations/` | What the check covers |
| --- | --- | --- |
| `profiles` | `gcd-gap-frontier/profiles.csv` | [J8.7](gcd-gap-frontier/README.md), including the summary used by the figure script |
| `factor-assignment` | `n4-factor-assignment-audit.json` | [N4.45](../../branches/N4-factor-assignment-obstruction.md), terminal tests through 3,000 |
| `free-mass` | `n4-free-mass-audit.json` | [N4.56](../../branches/N4-free-block-mass.md), compared with `character-core-crt.csv` |
| `core-syndrome` | `n4-core-syndrome-audit.json` | [N4.65](../../branches/N4-dyadic-root-and-core-syndromes.md), signed counts |
| `dyadic-root` | `n4-dyadic-root-audit.json` | [N4.64](../../branches/N4-dyadic-root-and-core-syndromes.md), root reconstruction |

The last two reports originally combined [several runs](../research/N4-dyadic-root-verification.md).
The driver regenerates every row for indices 4 through 8,000 and attaches
the preserved headers, including the original batch statistics. The hash
compares this reconstruction with the complete original report. It does
not independently recalculate every historical summary field.

## Research context pack

To make a single Markdown file for an AI session, run the following commands
from the repository root. No online service is involved.

```sh
python3 scripts/fable/build_pack.py
python3 scripts/fable/build_pack.py --check
```

The [builder](../../scripts/fable/build_pack.py) joins the
[handwritten overview](../fable/header.md) with the claims, literature
and parking lot entries. It writes `docs/fable/PACK.md`, also ignored by Git.
