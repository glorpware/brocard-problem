# The Lean proof of the height inequality

[H](conditional-height.md#1-the-height-input) is the full quadratic-unit
inequality. The [conditional proof](conditional-height.md) uses **H alone**.
The [source comparison](conditional-height-sources.md) proves the implications
from two inputs G and C. This audit separates the proof of the implication
G → H, the proof of G and the application to Brocard. [All three
checked on Lean 4.36.0](height-verification.md) with the
[compatibility patch](../../lean/patches/README.md). The names below refer
to [OpenAI Math Release, December 14, 2026](conditional-height-sources.md#sources),
commit `d8a83e95f2784780115951f4e26343f0de305676`.

## Exact target

| Written requirement in H | [Height.lean](../../lean/drafts/ConditionalHeight/Height.lean) | Reason for agreement |
| --- | --- | --- |
| Every integer $k\ge2^{36}$ | `k : ℕ` with that same cutoff | All admissible integers are positive. |
| Finitely supported $(e_p)$, $e_3\ge5$ | `0 < N`, `N.factorization p` and `5 ≤ N.factorization 3` | Form the finite product $\prod p^{e_p}$ and use unique factorization in either direction. No condition links $k,N$ before the tests. |
| $V(p)=1$, $V(0)=+\infty$ | `scale p r` is $p^{-r}$ on the right of a norm bound | `norm_nat` in [Local](../../lean/drafts/ConditionalHeight/Local.lean) takes the norm from $\mathbb Q_p$. Both inclusions into the algebraic closure and its completion preserve it. Zero passes every finite bound. |
| Jets on the valuation ring | `Jet.D` on `PadicAlgCl p` with hypotheses $\lVert x\rVert,\lVert y\rVert\le1$ on both rules | The ring is closed under addition and multiplication. Extend by zero elsewhere, or restrict. This preserves every test on an integral argument, including the product rule at zero. |
| All primes and both roots | `∀ p [Fact p.Prime]`, then `∀ z` satisfying $z^2+1=kz$ | The quadratic has roots in each algebraic closure. Both are units, including at 2. |
| At exponent zero test $z$. Otherwise choose a sign per root before testing every jet | `LocalTest` contains `∃ ε` outside `J`, whose last field is `∀ j` | The jet never influences the choice of sign. There is no global sign across places or roots. |
| Weighted sum with the exception at 3 | `gain` summed over `N.primeFactors` | At zero the gain vanishes. For $p\ne3$ the numerator $30g$ at exponent one is $7-22=-15$, at exponent two it is zero. At 3 it is $7e-14-21$ for $e\ge5$. Exponents 1 through 4 there cannot occur. |

The [Lean audit](../../lean/AuditHeight.lean) checks that the formula with
a freely chosen finitely supported exponent function on primes is equivalent
to `Height`. It repeats the tests with `J` and the piecewise gains from (H).
It uses [Mathlib's equivalence](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Data/Nat/Factorization/Defs.lean#L299-L307)
between those assignments and positive integers.

The tests are consistent. The [consecutive-product lemma](conditional-height.md#local-lemma)
gives infinitely many inputs, for example $a=3^j$ with $j\ge23$,
$k=4a+2$ and $N=a(a+1)$. At $k=2^{36}$ itself the two neighbors
are congruent to 134 and 138 modulo 243, so this endpoint admits no
assignment. The [trace calculation](height-traces.md) gives a second
construction and an arithmetic obstruction to H. Neither construction
requires that $N$ come from a factorial.

## Checking the implication from G

The only mathematical premise of
[`height_of_cyclic`](../../lean/drafts/ConditionalHeight/Cyclic.lean)
is [`Global Shape.Local`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Global.lean#L38-L59).
The four files giving this interface are `Cyclic/Global`,
[`Cyclic/Local`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Local.lean#L14-L55),
[`Cyclic/Cover`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Cover.lean#L12-L44) and
[`Jets`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets.lean#L14-L36). The table follows the order of
the Lean file. See [the complete estimates](conditional-height-sources.md#2-the-cyclic-source-statement-implies-h).

| Adapter step | Obligation checked |
| --- | --- |
| `restrictJet` and `bound` | The source controls the additive error by the maximum input norm, hence by one on integral inputs. Its product estimate agrees. Every **source** jet thus supplies an H jet. Universal quantification in H gives the required source bound. The reverse extension is unnecessary. |
| `inactive_gain` | A unit has exact valuation zero. The loss and gain can be zero because $p\ne3$. |
| `score_lower` and `positive_gain` | Use `hex` and $q=3$. Away from 3 take the light rule at $e=1$ and $c=d=e/2-1$ thereafter. At 3 take $c=d=e/2-5/2$ for both signs. The strict depth condition is $1/2<e/2-1$ at 3. The two depth losses there are $3/2,1/2$. Nonnegativity includes equality at $e=2$ away from 3 and $e=5$ at 3. |
| `two_gains` | One embedding gives a root $z$. For $-z$ negate the chosen sign and the tested difference. [`J.neg`](../../lean/drafts/ConditionalHeight/Signs.lean) uses multiplication by $-1$ to retain positive depth. The two credits sum to twice the required gain, including at 2. |
| `root_exists` through `frame_avoid` | Take $t+t^{-1}=k$ and $w^2+w+1=0$. The set $\lbrace t,t^{-1},-t,-t^{-1}\rbrace$ avoids $0,\pm1$ and is stable under conjugation and inversion separately. This covers both cases of the source condition on the image of $w$. |
| `root_large` through `ratios` | If $A^2=t$, use rows $(A,A^{-1})$ and $(A,-A^{-1})$. Their quotients are $t,-t$. The inverse quotients belong to the frame. The squares of both coordinates are roots, hence all finite minima and the cap are zero. The complex estimate $\lvert z\rvert\le 2k$ costs at most $(4/3)\log 2<1$ on top of $(\log k)/3$. |
| `finite_places` and `prime_total` | The source chooses two gains **after** each embedding. Only the lower bound for the average is fixed over a rational prime. The support of the resulting function is a subset of the primes dividing $N$. Zero gains on that set cause no difficulty. Negative gains remain in the sum. |
| `minimum_height`, `overhead` and `apply_global` | Take the real allowance $M=(\log k)/3+1\ge9$. The frame size is positive and at most four. The remaining allowance is $\tfrac12\log3+\max(0,\log6+5\log3-2\log2-4.83)<2$. Both branches of the maximum fit. This gives exactly the right side of H. |

The conditional adapter imports the interface, with no Beal case splits
or proof of G. The separate
[`Upstream.lean`](../../lean/drafts/ConditionalHeight/Upstream.lean)
introduces `source_global` and `height_from_source`.
[`SourceClassification.lean`](../../lean/drafts/ConditionalHeight/SourceClassification.lean)
then applies the very same `pairs_of_height` and `conjecture_of_height`
as the [conditional classification](../../lean/drafts/ConditionalHeight/Classification.lean).
The project definition `Brocard.Conjecture` stays unchanged.

## The witness for G

The useful result in the Beal work occurs **before** the signature
analysis. [`Main.lean`, lines 7–9 and 36](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L6-L44)
supply the imports and this term.

```lean
global_of_spectral @Spectral.inequality localBridge
```

1. [`global_of_spectral`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/Bridge.lean#L18-L65) takes
   [`SpectralInequality`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Spectral.lean#L86-L131) and
   [`LocalBridge`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/LocalBridge.lean#L37-L49) and returns
   exactly G. It adjoins roots of the ratios and the shape root in a
   finite Galois field. The shape root makes the field totally complex.
   The construction supplies the frame and extends the finite and
   infinite embeddings. [`field_bound`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/BridgeBounds.lean#L215-L238)
   chooses gains place by place and combines the row estimates.
2. [`localBridge`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/LocalEstimate.lean#L51-L104) has
   no further mathematical premise. For each root of a ratio it
   supplies the correction and a flag with the specified local fit,
   payment after subtracting twice the correction, nonvanishing and
   support conditions. The inactive branch uses `witness_inactive`.
   The other two use `active_slope`. They end with `Witness.mark`
   and `Witness.zero` respectively. Using the light branch at a
   simple factor is essential.
3. [`Spectral.inequality`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/SpectralBound/Inequality.lean#L21-L31)
   quantifies over totally complex Galois number fields with the
   spectral input, including flags satisfying the specified conditions
   and a matrix carrying the conjugates. Its body supplies the cost,
   Bose, profile, degree, window price and
   [jet data](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/JetBounds/LocalJets.lean#L16-L27).
   Using prime estimates and neutral substitution it constructs
   [`SpectralBound.source`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/SpectralBound/WarmComparisons.lean#L99-L102).
   [`Calibration.calibrate`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Calibration/Calibrate.lean#L22-L28)
   supplies the other bound. [`SpectralBound.bound`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/SpectralBound/GlobalEstimate.lean#L99-L117)
   takes those inputs and the prime estimate to finish by a limit.

This produces a closed term of the required type. The final Beal
assertion, ordinary abc and the announced number field conjectures do
not enter the proof. The inspection above explains the construction.
The [axiom checks](height-verification.md#module-and-axiom-checks) test
the compiled dependencies, including the instances selected by Lean.

## Reproducing the source inventory

Use a local checkout of the [fixed revision](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md).
From the Brocard repository run the following, replacing the two paths.
The optional Git directory needs both Mathlib revisions locally.

```sh
python3 -I -B scripts/geometry/height_sources.py /path/to/openai-math/lean \
  --mathlib-git /path/to/mathlib4
```

The [script](../../scripts/geometry/height_sources.py) reads imports
recursively until Mathlib or Lean. It checks a SHA-256 fingerprint of
the paths and bytes, including `lean-toolchain`, `lake-manifest.json`,
`lakefile.lean`, `ComparatorChallenges/Beal.json` and the upstream
application `OAI/NumberTheory/Beal/Main.lean`. The fingerprint is
`c759f6a941ddad461189dea51eeb7c0ad20e9c3ea792967cacfa5bcf736a8805`.
A second pass read headers up to the first declaration, traversed the
graph in breadth-first order and compared each of the 803 inputs with
its Git blob at this revision. The sets and fingerprint agreed. Use
`--list` to obtain the paths of the OAI modules alone.

| Starting imports | Distinct OAI modules reached |
| --- | ---: |
| Global and Local interfaces for G | 4 |
| FontaineWitt and FontaineDual for the optional [normalized jet](height-traces.md#a-local-source-for-normalized-jets) | 11 |
| Cyclic.Bridge | 23 |
| Cyclic.LocalEstimate | 24 |
| SpectralBound.Inequality | 774 |
| Union of the three proof imports | 798 |

These counts include each starting module and overlap. The union has
528 modules under Beal, 214 under Transcendence, 47 under
ExtendedRiemannHypothesis, 7 under ABC and one each under SetTheory
and Combinatorics. A directory name says nothing about which axioms
a theorem uses. There are 326 distinct direct Mathlib imports and
one Lean import, `Lean.Elab.Tactic.ElabTerm`. The counts describe
imports at file level. They give neither a minimal set of declarations
nor a count of everything inside Mathlib.

A conservative text scan gave nine lines to inspect. Four are comments.
Two are opaque definitions **with bodies**,
[`setup`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Witt/Vec.lean#L45) and
[`evalBundle`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Tensor/Diagonal/BoundCore.lean#L37).
Three are [private partial functions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Tensor/Diagonal/Bound.lean#L191-L280)
for tactics. No explicit proof placeholder or axiom declaration appeared
in the scan of those 798 files. This check cannot see every generated
declaration or certify kernel dependencies. The upstream
[comparator configuration](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/Beal.json)
names `BealConjecture.beal_conjecture`, with `propext`, `Quot.sound`
and `Classical.choice` permitted. It does not audit the Brocard proof.

## Compatibility and the isolated build

| Source | Lean | Mathlib |
| --- | --- | --- |
| [OpenAI](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lean-toolchain) | 4.34.1 | [d13f23b723b8a846827a245b89c10fc7d3f11612](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lake-manifest.json) |
| [Brocard](../../lean/lean-toolchain) | 4.36.0 | [fc4f59e577feb1a4956671bc04ac18aaaf8cd842](../../lean/lake-manifest.json) |

All 326 direct Mathlib paths occur at both commits. A comparison of
declaration names also checked an apparent removal used four times,
`Multiset.exists_mem_of_ne_zero`. It survives as an
[alias in 4.36.0](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Data/Multiset/ZeroCons.lean#L201-L205).
Two older geometry files imported the former combined radical module.
[AbcFiniteness](../../lean/Brocard/Geometry/AbcFiniteness.lean)
and [AdjacentRadicalExcess](../../lean/Brocard/Geometry/AdjacentRadicalExcess.lean)
now refer to [Mathlib.RingTheory.Radical.NatInt](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/Radical/NatInt.lean#L8-L20).
The [primorial estimate](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/Primorial.lean#L142-L145)
in `AbcFiniteness` also uses the new name `primorial_le_four_pow`.
These changes preserve the existing abc statement for the separate
[finite-exception argument](height-range.md#how-much-an-abc-bound-would-supply).
Neither file enters the conditional classification or its cyclic witness.
Seven other files under `lean/Brocard` still use `primorial_le_4_pow`.
That name is absent from the pinned Mathlib sources. Those files lie
outside this build. A check of the entire default library on 4.36.0
would also need to address those references.

The upstream [Lake file](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lakefile.lean#L210-L335) declares
35 package requirements and includes compatibility patching. The isolated
build used the Brocard toolchain and its nine pinned packages. It did not
run the upstream package configuration. We made a separate
[4.36.0 port](../../lean/patches/README.md) of the reachable subset.
All four files for the interface of G and the three proof entry points
are byte-identical to the original. The patch changes 43 transitive
dependencies, including types involving completion and multilinear maps.
Five added Mathlib imports bring the number of distinct direct Mathlib
imports to 328. The OAI edges are unchanged.

The [reproduction guide](height-verification.md#reproduction) checks the
original and adapted trees with `--verify-port` and builds the proofs in
stages. The application of the adapted proof term establishes the original
Brocard definition of H without changing the project pins or making OAI a
default dependency. This run tests the port on 4.36.0. A verbatim build in
OpenAI's own 4.34.1 environment is outside its scope.

The separate [normalized jet](../../lean/drafts/ConditionalHeight/Normalized.lean)
serves the reverse direction of the [arithmetic criterion](height-traces.md)
and the characterization of local assignments. The proof of H takes a direct
route through G.

## The printed check

An independent reading of [S](conditional-height-sources.md#sources),
pp. 1, 7–8 and 19–21, and [B](conditional-height-sources.md#sources),
pp. 9–10 and 16–18, checked the [second argument](conditional-height-sources.md#3-the-printed-inequality-implies-h).
In particular, keep one first-order parameter at each prime when
varying lifts. The loss in taking a cube root over 3 is one, followed
by the signed coordinate correction $1/2-2\xi$, where $\xi$ is the
valuation of the flag content. This yields the same depths
$r-3/2,r-1/2$ as the cyclic computation. At $r=1/2$ one uses a zero
trial weight with a **negative** derivative threshold. The determinant-one
metric, the unit denominator and the sum of normalized local degrees
over each rational prime give the claimed common height budget.

[Printed.lean](../../lean/drafts/ConditionalHeight/Printed.lean)
starts from the integral objective and proves the two evaluations
and a conditional weighted sum. The first missing formal step on this
route is deriving an H jet from the **printed** coefficient rules
with the fixed parameter. The marked point, flag coordinates and
place-wise height hypotheses still have written proofs only. A
separate Lean coefficient constructed from Fontaine data does not
by itself identify the coefficient in the printed corollary.
Both arguments draw on spectral estimates. Their agreement is a check
on the deductions, with no independent verification of the shared theory.

This audit and the accompanying work are AI-authored and AI-reviewed.
No human verification is recorded.
