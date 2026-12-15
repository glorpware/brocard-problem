# OpenAI Math on Lean 4.36.0

[This compatibility patch](openai-math-4.36.0.patch) applies to the
`lean` directory of [OpenAI Math](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/README.md) at
`d8a83e95f2784780115951f4e26343f0de305676`. It is for the
[isolated verification of E8.1](../../docs/research/height-verification.md).
Keep the original tree for the [source comparison](../../docs/research/height-sources.md).
Upstream uses Lean 4.34.1. The overlay uses the same Lean and Mathlib
4.36.0 as Brocard.

## What changed

A local AI port changes 43 of the 798 reachable files. The patch adds
117 lines and removes 82. The OAI import graph is identical. It leaves the
four files defining the cyclic interface and all three direct proof imports
unchanged. There is no change to Brocard's project dependencies.

* Mathlib wraps the uniform completion in a separate type.
  `Place/Defs.lean` inserts the canonical ring homomorphism
  `AbsoluteValue.Completion.toCompletion` in `Place.extend` and
  proves its isometry and its value on the embedded field. See
  [WithAbs](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Analysis/Normed/Field/WithAbs.lean#L137-L219).
  The infinite-place embedding uses the corresponding algebra map.
* In `MatrixApprox/PiKronecker.lean` the multilinear map type now
  takes the scalar homomorphism. Three definitions and the type of a
  lemma use `RingHom.id R`, the ordinary linear case of
  [the current definition](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/LinearAlgebra/Multilinear/Basic.lean#L91-L121).
* `Nat.padicValNat_def` identifies the computational valuation with
  multiplicity, including the exceptional inputs. See
  [PadicValNat](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Data/Nat/PadicValNat.lean#L17-L43).
  The jet and multinomial proofs use this equality. The ideal norms in
  `Frobenius` and `Width/Shape` use `Ideal.absNorm_eq_natCard`.
* Other changes make coercions or sets explicit, use current names
  for induction cases and lemmas, qualify overloaded names, or adapt
  tactics. In particular, the finite-generation arguments pass through
  `Submonoid.isMulFG_iff`.
* Five direct Mathlib imports restore facts previously available
  transitively. They concern square roots, improper integrals, removable
  singularities, functoriality of adic completion and maxima of finite
  sets. Only the third and fourth are new to the union of direct imports.
  The resulting union is 328 Mathlib modules and one Lean module.

## How to check the patch

The [recipe](../../docs/research/height-verification.md#reproduction)
checks the input and result with [height_sources.py](../../scripts/geometry/height_sources.py).
The two OAI hashes below cover just the paths and file bytes of the 798 modules.
The source inventory also gives a separate hash including five upstream metadata
or application files.

| Input | SHA-256 |
| --- | --- |
| Original 798 files | `af97bfc522094a3e96b6af6599ae36ebce9138c897e24114a33f6afb12001afd` |
| Patch | `36e1d049312792d8df571d6697ad01a8f122b02b321bfd470aecb984de1efdb9` |
| Adapted 798 files | `d7fccc7d95a212ec07445211275d62d6e1f420749b6ccbd6a5697e2833dbf3e4` |

The patch contains excerpts of upstream files. The upstream
[Apache License 2.0](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/LICENSE) is reproduced in
[OpenAI-LICENSE](OpenAI-LICENSE). Original notices stay in the source files.
All changes shown in the patch are local. No upstream endorsement is implied.
