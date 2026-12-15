# Checking H and the exact Brocard classification

**Lean 4.36.0 checked both of these statements** in an isolated build on
December 15, 2026. All quantifiers range over natural numbers, including zero.

$$
\begin{aligned}
n!+1=m^2 &\iff (n,m)\in\lbrace(4,5),(5,11),(7,71)\rbrace,\\
\lbrace n : \exists m,\ n!+1=m^2\rbrace &= \lbrace4,5,7\rbrace.
\end{aligned}
$$

The proof of [H](conditional-height.md#1-the-height-input) uses an
[adaptation of OpenAI Math](../../lean/patches/README.md). The two final
theorems have no H, cyclic, abc or other number-theoretic premise.
The [source comparison](height-sources.md) explains which estimate inside
the Beal proof applies. The [deduction from H](conditional-height.md) is
independent of that source. These are AI-authored deductions with AI review
and the machine checks below. No human verification is recorded.

## What was checked

The separate targets let a reader inspect the exact assumptions at each
step. All names in this table have prefix `Brocard.Draft.ConditionalHeight`.

| Obligation | Target | File |
| --- | --- | --- |
| H implies the classification | `conjecture_of_height` | [Classification](../../lean/drafts/ConditionalHeight/Classification.lean) |
| G implies H | `height_of_cyclic` | [Cyclic](../../lean/drafts/ConditionalHeight/Cyclic.lean) |
| Supply G and apply the two implications | `source_global`, `height_from_source`, `pairs_from_source`, `conjecture_from_source` | [Upstream](../../lean/drafts/ConditionalHeight/Upstream.lean) and [SourceClassification](../../lean/drafts/ConditionalHeight/SourceClassification.lean) |

The crucial step is to use the [cyclic estimate G](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Global.lean#L38-L59)
at $q=3$ for a quadratic unit and its negative. It controls the two local
gains together. This yields H, including the loss at 3 and every choice
of exponent assignment. The proof supplies G by the term in
[OpenAI’s application](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L6-L36).

```lean
theorem source_global : Global Shape.Local :=
  global_of_spectral @Spectral.inequality localBridge

theorem height_from_source : Height :=
  height_of_cyclic source_global

theorem conjecture_from_source : Brocard.Conjecture :=
  conjecture_of_height height_from_source
```

For a hypothetical large solution write $N=a(a+1)=n!/4$ with $a=(m-1)/2$.
The trace $4a+2$ gives $\log N\le W(N)+72$, where a simple prime costs
$11\log p$ and any other prime divisor costs $7\log p$. The
[strict factorial inequality](conditional-height.md#4-the-analytic-comparison)
gives the reverse strict inequality from $n=100{,}000$ onward.
[P4](../../lean/Brocard/Problem/CertifiedSieve.lean) covers the finite range.
The proof uses neither the printed alternative nor the arithmetic reduction
of H to integer traces. The original [definition](../../lean/Brocard/Problem/Statement.lean)
and the project's default Lake targets are unchanged.

### Module and axiom checks

The counts refer to imports from the three indicated trees. They exclude
Mathlib and Lean and **overlap** between rows. Each theorem count includes
private declarations. Multiple declarations can support one claim in the index.

| Target | Brocard | ConditionalHeight | OAI | Theorems | Private |
| --- | ---: | ---: | ---: | ---: | ---: |
| `Classification` | 6 | 8 | 0 | 300 | 213 |
| `Cyclic` | 0 | 5 | 4 | 147 | 52 |
| `Upstream` | 0 | 6 | 798 | 21,532 | 4,991 |
| `SourceClassification` | 6 | 12 | 798 | 21,789 | 5,195 |
| `Normalized` | 0 | 11 | 11 | 768 | 147 |
| All optional height files together | 7 | 23 | 798 | 22,072 | 5,315 |

[AuditHeight.lean](../../lean/AuditHeight.lean) writes out both endpoints,
checks the interfaces and inspects the supporting files as well. For each
imported module in the three trees the audit rejects a direct axiom and
checks every theorem's transitive axioms. It also walks the import graph
backward to count the modules in each row. The only axioms found were
`propext`, `Classical.choice` and `Quot.sound`. The [fingerprint](height-sources.md#reproducing-the-source-inventory)
checks which source files were used. Module counts alone cannot do this.

The audit also proves an equivalence with the [piecewise statement of
H](conditional-height.md#1-the-height-input). It quantifies over all
finitely supported exponent functions whose support consists of primes,
writes out both sign cases for each root and repeats the gain table.
Mathlib's `Nat.factorizationEquiv` recovers a positive integer with exactly
the prescribed exponents. The converse uses its prime factorization.
Neither direction needs the proof of H. Lean checks this equivalence and
the literal formulas in `AuditHeight.lean` as local examples. The table
counts imported theorems, so these examples are outside its counts.
The six checkers replay the dependency closure of the final pair and set
theorems. They do not replay the audit examples.

The independent [arithmetic criterion](height-traces.md) checks in
both logarithmic and multiplicative form. The audit applies `product_of_height`
to the proof of H and repeats the literal product formula, including the
two cases at 2. The reverse implication uses a normalized jet at each
prime. With just eleven OAI modules, `Normalized` constructs a jet
with the exact value $Dp=1$ for each prime $p$.
The [finite tower](height-jets.md) and
[printed route](height-sources.md#the-printed-check) have only partial
Lean counterparts. The [finite-exception argument](height-range.md#how-much-an-abc-bound-would-supply)
still assumes ordinary abc explicitly. These three files compile with
their respective premises. None enters the final classification.

### Statement and proof checks

[HeightReference.lean](../../lean/HeightReference.lean) imports just the
two statement modules. It checks by reflexivity that the project predicates
mean the two arithmetic statements above. It fixes the pair proposition and
the conditional proposition separately. [CompareHeight.lean](../../lean/CompareHeight.lean)
reads two exports with Lake's checker library. It requires theorem entries
with the four expected types, no universe parameters and no definition
holes. It compares the definitions used in those types, including `Height`
and `Brocard.Conjecture`, as well as the kernel primitives. It checks the
permitted axioms and rejects any other axiom in the proof export. It does
not import the proof modules.

The reference comparison passed. Each of three negative controls replaced
one reference proposition by `True` in a fresh in-memory copy. The
comparator rejected the altered pair statement as a type mismatch. It
rejected changes to `Brocard.Conjecture` and `Height` even though the theorem
types still referred to the right names. The export files stayed unchanged.

The proof export contains the two final theorems, their dependencies,
the kernel primitives and only the three permitted axioms. Its **94,398
theorem declarations** include dependencies from Lean and Mathlib. The
module table above omits those two libraries and includes every imported
theorem in the three source trees, even if the final proof does not use it.

| Export in this run | Bytes | SHA-256 |
| --- | ---: | --- |
| `conjecture_of_height` alone, with dependencies | 280,352,705 | `cd1507577d9b6d448be9a5f4307b1c7d52a6434588488c7a7bab9f9b6b8b30bd` |
| Separate statements and primitives | 205,807,713 | `972cd89215678c29ae445f61f6fd1fe01063b6c385fb4616da00ba8058a0099f` |
| Both final theorems and primitives | 1,213,782,980 | `9b72bf68334e1857a54a4e8a00195f9c9c41ad15f76328bb2d3e3800d53ea41d` |

Lean's ordinary kernel replayed both the conditional and the full proof
from an empty environment. A digest identifies the bytes used for a
replay. Different builds can produce different bytes.

### Clean rebuild

A second build on December 15, 2026 started in an empty directory. It
shared only the nine locked packages and their build outputs. Their
Git revisions matched the manifest and their tracked sources were
unchanged. We reapplied all 61 patch hunks to the selected OpenAI
sources and rebuilt the three trees with no earlier Brocard, height or
OAI artifacts and no further downloads.

All 38 local inputs stayed unchanged. These include the toolchain and
Lake files, 30 Brocard and height source files, three verification files,
the patch and the inventory script. A separate traversal of Lake's build
records found the same source hashes and direct imports for all 828
modules in the two builds. It reproduced the five individual rows of
the module table. The axiom audit passed again. **All three exports
matched byte for byte**, including the proof export that passed the
six checks below.

### Kernel replay

All six checkers accepted the same export. On December 15, 2026,
`lake check --paranoid --from-export source.export` exited successfully.
Its final axiom check listed only `propext`, `Quot.sound` and `Classical.choice`.

| Checker | Result on the 1,213,782,980-byte proof export |
| --- | --- |
| Lean default | Accepted from an empty environment |
| Lean paranoid | Accepted |
| lean4lean | Accepted, 118,433 declarations reported |
| nanoda | Accepted |
| con-leche | Accepted in verified mode, 118,432 declarations reported |
| con-ron | Accepted in verified mode, 118,432 declarations reported |

The counts in this table are the checkers' own reports for **declarations**
of all kinds. Both `con-leche` and `con-ron` report modeling the
`Lean.Syntax` inductive block internally and checking 30 generated records
outside their count of records from the file. Acceptance concerns the
exported terms. For the link to the mathematical question, keep the
separate statement comparison and the [audit of the definition of H](height-sources.md#exact-target).

The build emits warnings, notably about Lean's module system, style and
deprecated Mathlib names in the port. The final builds reported no proof
placeholders. Neither an audited theorem nor the proof export depended
on `sorryAx`.

## Reproduction

The project pins [Lean 4.36.0](../../lean/lean-toolchain) and
[Mathlib 4.36.0](../../lean/lake-manifest.json).
Use the [pinned OpenAI sources](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md) from the
[source inventory](height-sources.md#reproducing-the-source-inventory).
The build directory in this example is new. The only external code
used from that checkout is Lean source reachable from the selected
imports. Its package configuration is never executed.

Run these blocks in order in one Bash session. Start at the Brocard
repository root. Set `upstream` to the absolute path of the OpenAI
`lean` directory and `stage` to the absolute path of a new directory
outside any Git checkout. The copy commands use a single Btrfs filesystem.

```bash
set -euo pipefail
export LEAN_NUM_THREADS=2
repo=$(pwd -P)
python3 -I -B scripts/geometry/height_sources.py "$upstream"
mkdir "$stage"
cp --reflink=always lean/lean-toolchain lean/lake-manifest.json "$stage/"
ln -s "$repo/lean/Brocard" "$stage/Brocard"
ln -s "$repo/lean/Brocard.lean" "$stage/Brocard.lean"
ln -s "$repo/lean/drafts" "$stage/drafts"
cat lean/lakefile.toml > "$stage/lakefile.toml"
cat >> "$stage/lakefile.toml" <<'EOF'

[[lean_lib]]
name = "drafts"
leanOptions = { autoImplicit = false }

[[lean_lib]]
name = "OAI"
leanOptions = { autoImplicit = false }
EOF
cd "$stage"
lean --version
lake --version
cmp lean-toolchain "$repo/lean/lean-toolchain"
```

Use the nine package revisions from the copied manifest and their
matching Mathlib artifacts in `$stage/.lake`. Do not reuse artifacts
from 4.24.0 or 4.34.1. In a freshly provisioned environment
`lake exe cache get --cache-from=master` is the upstream command to
populate the Mathlib cache. It requires network access. This project's
checks used local copies of the pinned sources and a paced transfer
of the archives identified by the same Mathlib hashes. The run fetched
9,117 archives (460,999,207 bytes) from the public master cache. Lean was
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Mathlib
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

For an offline rebuild with those nine packages already available,
set `packages` to the absolute path of the existing `.lake/packages`
directory from the pinned build. In a fresh stage, after the first
block, use the commands below to reuse only the dependencies and
confirm that Mathlib is up to date.

```bash
mkdir .lake
ln -s "$packages" .lake/packages
lake --no-cache --no-build build +Mathlib
```

### 1. The classification given H

```bash
lake --no-cache build +drafts.ConditionalHeight.Classification
cat > AuditConditional.lean <<'EOF'
import drafts.ConditionalHeight.Classification
open Brocard.Draft.ConditionalHeight
example : Height → Brocard.Conjecture := conjecture_of_height
#print axioms Brocard.pairs_up_to_100000
#print axioms local_test
#print axioms cost_bound
#print axioms factorial_gap
#print axioms pairs_of_height
#print axioms conjecture_of_height
EOF
lake --no-cache env lean AuditConditional.lean
lake --no-cache env leanexport drafts.ConditionalHeight.Classification \
  -- Brocard.Draft.ConditionalHeight.conjecture_of_height > conditional.export
lake --no-cache env leanchecker --from-export conditional.export
```

The module uses [P4](../../lean/Brocard/Problem/CertifiedSieve.lean)
for small indices and the conditional exclusion above the cutoff.
There is no import of OAI, ordinary abc or the alternative proof of J₁.

### 2. The cyclic interface

Copy exactly the reachable OAI files. Apply the [patch](../../lean/patches/README.md)
to this private copy, verify the result and build just the adapter.
Its four OAI interfaces are unchanged by the patch.

```bash
inventory="$repo/scripts/geometry/height_sources.py"
patch="$repo/lean/patches/openai-math-4.36.0.patch"
python3 -I -B "$inventory" "$upstream" --list > oai-files
(
  cd "$upstream"
  xargs -d '\n' cp --reflink=always --parents -t "$stage" < "$stage/oai-files"
)
git apply --check --whitespace=error "$patch"
git apply --whitespace=error "$patch"
python3 -I -B "$inventory" "$upstream" --verify-port "$stage"
lake --no-cache build +drafts.ConditionalHeight.Cyclic
cat > AuditCyclic.lean <<'EOF'
import drafts.ConditionalHeight.Cyclic
open Brocard.Draft.ConditionalHeight
example : OAI.NumberTheory.Beal.Cyclic.Global OAI.NumberTheory.Beal.Cyclic.Shape.Local →
    Height := height_of_cyclic
#print axioms Brocard.Draft.ConditionalHeight.height_of_cyclic
EOF
lake --no-cache env lean AuditCyclic.lean
```

### 3. The witness and the final composition

```bash
lake --no-cache build +drafts.ConditionalHeight.Upstream
lake --no-cache build +drafts.ConditionalHeight.SourceClassification
lake --no-cache build +drafts.ConditionalHeight.Normalized \
  +drafts.ConditionalHeight.AbcTrace +drafts.ConditionalHeight.JetTower \
  +drafts.ConditionalHeight.Printed
lake --no-cache env lean "$repo/lean/AuditHeight.lean"
cmp "$repo/lean/lake-manifest.json" lake-manifest.json
```

### 4. Compare the statements and replay the proof

These commands export only the roots indicated, together with the
constants the checker needs. The [primitive list](../../lean/CompareHeight.lean)
follows the 4.36.0 release's Lake checker, lines 473–521 of
`$(lean --print-prefix)/src/lean/lake/Lake/CLI/Check.lean`.
The final command uses the checkers bundled with this Linux release.
They run sequentially in Lake's sandbox and need `bwrap`. The proof
comparison checks the link to the question. The checkers validate the
proof terms. Run both steps on the same `source.export`.

```bash
lake --no-cache env lean --run "$repo/lean/CompareHeight.lean" --builtins > builtins
read -ra primitives < builtins
lake --no-cache env lean -R "$repo/lean" \
  -o .lake/build/lib/lean/HeightReference.olean "$repo/lean/HeightReference.lean"
lake --no-cache env leanexport HeightReference -- \
  Brocard.HeightReference.pairs Brocard.HeightReference.conditional \
  "${primitives[@]}" > reference.export
lake --no-cache env leanexport drafts.ConditionalHeight.SourceClassification -- \
  Brocard.Draft.ConditionalHeight.conjecture_from_source \
  Brocard.Draft.ConditionalHeight.pairs_from_source \
  "${primitives[@]}" > source.export
sha256sum conditional.export reference.export source.export
lake --no-cache env lean --run "$repo/lean/CompareHeight.lean" reference.export source.export
lake --no-cache env leanchecker --from-export source.export
lake --no-cache check --paranoid --from-export source.export
```

Keep the local exports for the duration of the checks. All proofs can be
reconstructed from the locked inputs, patch, Lean files and commands above.
No export or proof data needs to be submitted to a service.
