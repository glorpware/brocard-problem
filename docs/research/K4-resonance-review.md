# Independent review of K4.18: exact reciprocal-log resonance

**Verdict: passed.** The two Lean declarations match the stated algebraic
claim. No correction to their statements or proof sources is required.

- Reviewed on: 2026-12-09.
- Reviewer: OpenAI ChatGPT, independent agent `/root/branch_audit`; not the
  author of the reviewed source.
- Source: [LogResonance.lean](../../lean/Brocard/Gamma/LogResonance.lean).
- Source SHA-256:
  `b4a8d27a41e917ed0f3f46fd76780d91d50257b05dd46b760829bf98ecd28b5a`.
- Audit source: [AuditK4Round2.lean](../../lean/AuditK4Round2.lean).
- Audit SHA-256:
  `8f09a670d5efcb8bacb85dbf375a03cc3b6de3ee67dc374eecb26ff0d4d13870`.

The reviewed declarations are
`Brocard.FactorialPhase.sum_log_phases_eq_log_mul_sum` and
`Brocard.FactorialPhase.reciprocal_log_resonance`. The audit source imports
the theorem file and requests the transitive axioms of exactly those two
declarations.

## 1. Exact quantified statement

The first identity is quantified over an arbitrary index type, an arbitrary
finite subset \(S\), real-valued functions \(c_i,b_i\), and an arbitrary
real value \(F\):

\[
 \sum_{i\in S}c_i\frac{\log F}{\log b_i}
 =\log F\sum_{i\in S}\frac{c_i}{\log b_i}.
\]

Here the logarithm and division are the total operations in Lean's real
library. No positivity or nonzero-denominator hypotheses are needed for
this algebraic identity. The second declaration adds precisely the
hypothesis

\[
 \sum_{i\in S}\frac{c_i}{\log b_i}=0
\]

and concludes that the left side of the first identity is exactly zero.
Neither declaration takes a limit or reduces its result modulo one.

For the analytic application in K4.12, one specializes to \(F>0\),
\(b_i>1\), and integer coefficients. Then all logarithms have their
ordinary analytic meaning and all denominators are positive. Integer
coefficients make the associated character well-defined after passage to
the torus. The more general real-coefficient algebraic identity does not
assert that arbitrary real coefficients define a torus character.

## 2. Independent algebra and source check

Write \(l=\log F\) and \(d_i=\log b_i\). For each index,

\[
 c_i(l/d_i)=l(c_i/d_i)
\]

follows from commutativity and associativity of multiplication, with
division written as multiplication by the total inverse. This step does
not cancel a denominator. Finite distributivity then proves the first
identity. Substitution of the zero-sum hypothesis and multiplication by
zero prove the second identity.

The Lean proof follows exactly this calculation. `Finset.mul_sum` expands
the common scalar on the right, `Finset.sum_congr` reduces the task to one
index, and the `mul_div_assoc` and `mul_comm` rewrites establish that
index's equality. The second declaration rewrites by the first identity,
the supplied relation, and `mul_zero`.

The source contains no `sorry`, `admit`, new axiom, unsafe declaration, or
numerical decision shortcut. Its theorem statements have no omitted
analytic side condition because no analytic logarithm property is used
in their proofs.

## 3. Boundary cases and analytic interpretation

| Case | Review result |
| --- | --- |
| Empty finite set | Both sums are zero and the first equality is \(0=(\log F)0\). The second declaration is also valid. |
| \(c_i=0\) | The associated term vanishes on both sides. |
| \(\log b_i=0\), including \(b_i=1\) | Total real division makes both corresponding terms zero. The proof does not divide by a quantity later assumed nonzero. |
| \(F=1\) | The common logarithm is zero, so every phase term is zero. |
| Nonpositive \(F\) or a base outside the ordinary positive logarithm domain | The Lean identity remains an equality of its total real operations. The review does not extend an ordinary positive-domain analytic logarithm assertion to these values. |
| Real coefficients | Allowed in the exact real equality; integrality is needed only for the subsequent interpretation as characters on a torus. |
| Exact reciprocal-log relation | Forces an exact real phase relation, and consequently its reduction modulo one. No approximation or limiting argument is involved. |

In particular, for a factorial \(F=n!\) and positive bases greater than
one, the helper captures the exact relation used in the Fourier description
of K4.12. It does not assert a converse from a phase relation at a particular
\(F\), which would require further conditions and can fail when
\(\log F=0\).

## 4. Verification evidence and status limit

The integration agent reports that the two declarations built successfully
with the repository's pinned Lean 4.24.0 target, and that the targeted audit
reported only `propext`, `Classical.choice`, and `Quot.sound` as transitive
axioms. This reviewer independently inspected the source and its English
statement and checked the algebra above; this reviewer did not rerun that
compilation.

The repository's whole-project build and audit gate remains pending because
the available cache space did not permit the full build. Accordingly this
review supports K4.18 as **`derived` with Lean state `draft`**, with the
reported targeted evidence recorded separately. It does not support
`formalized` status until the complete repository gate succeeds.

The helper proves finite algebraic identities only. It does not formalize
Haar convergence, the identification or dimension of the relation subtorus,
the rational-independence criterion, exponential-sum estimates, discrepancy
rates, numerical counts, or any consequence for the Brocard equation.

## 5. Addendum: final claim-header annotation

During integration on 2026-12-09, the source's opening module comment was
changed from

```text
K4.18: the exact algebraic resonance behind the multiple-base phase law.
```

to

```text
Claim K4.18: the exact algebraic resonance behind the multiple-base phase law.
```

This supplies the repository checker's claim-header convention. I independently
reversed exactly this one replacement in memory and obtained the original
reviewed SHA-256
`b4a8d27a41e917ed0f3f46fd76780d91d50257b05dd46b760829bf98ecd28b5a`.
The final source SHA-256 is
`779c1f0958228a25c0f0df172f71561396de4e1a3e4add2712a0c2c557352423`.
This confirms byte-for-byte that the imports, declarations, hypotheses,
theorem statements and proofs are unchanged. The audit source remains at
its original hash recorded above. The passed mathematical and source-review
verdict therefore applies to the final annotated source as well.

The integration agent reports a fresh successful targeted build of these
final bytes and a fresh audit of both declarations, again with only
`propext`, `Classical.choice`, and `Quot.sound`. This reviewer did not rerun
that compilation. The whole-project gate remains pending, so the
`derived` / Lean `draft` restriction is unchanged.
