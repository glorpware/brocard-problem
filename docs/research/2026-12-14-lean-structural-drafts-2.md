# Further Lean structural drafts — 14 December 2026

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> The [claim guide](../../branches/W-structural-drafts.md) identifies
> all nine arguments and the uncompiled declarations. The sequel gives
> [the sharp eight-term result](../../branches/W-eight-successors.md)
> and [arbitrary spans](../../branches/W-long-successors.md).

The [third batch](2026-12-14-lean-structural-drafts-3.md) continues these
results with prime-power formulas, finite incidence bounds, and radius chains.

## Status and relationship to the first batch

This continues [the first batch](2026-12-14-lean-structural-drafts.md) on
`feat/lean-structural-lemmas`, starting from commit
`4b94a18f0b3726624629a52df28e8fedef4323b3`. The original main base is
`b8e880e8832e69f9c555d469284b6b92043a58f6`.

The three new modules add **29 public theorem scripts, two private
supporting proofs, and one definition**. At the end of this batch, the six
conversation modules contained **53 public theorems, three private supporting
theorems, and three definitions**.

Every addition is an **uncompiled draft**. The owner's instruction not to
compile remains in effect. No Lean, Lake, kernel-check, build, or
axiom-audit command was run. No external theorem is assumed: the new
mathematical statements are unconditional. None is promoted to
`formalized`, and the generated library imports and claim records are
unchanged.

## 1. Seven consecutive factorial successors

Source: [FactorialSuccessorWindows.lean](../../lean/drafts/FactorialSuccessorWindows.lean).
Namespace: `Brocard.FactorialSuccessorWindowsDraft`.

The main new statement extends the preceding six-term result:

> If 0 <= i < j < k <= i+6, then
> gcd(gcd(i!+1,j!+1),k!+1)=1.

The source also proves that the two overlaps
gcd(i!+1,j!+1) and gcd(i!+1,k!+1) are coprime. Thus a prime dividing
one overlap cannot divide the other within the stated window.
This does not assert that every pair of factorial successors is coprime.

The quartic tail is
P4(n)=(n+1)(n+2)(n+3)(n+4)-1
=n^4+10n^3+35n^2+50n+23. The new `gcd_gap_four` theorem expresses
gcd(n!+1,(n+4)!+1) as gcd(n!+1,P4(n)); `dvd_gap_four_iff` gives
the corresponding recurrence criterion.

After applying the six-term theorem and eliminating adjacent indices, the
remaining gap patterns are (2,4), (3,3), and (4,2). The proofs consider
a prime divisor p of a hypothetical common divisor. For
Q(n)=n^2+3n+1, P3(n)=n^3+6n^2+11n+5, and
R(n)=n^2+11n+29, exact polynomial identities give:

| Gaps | Simultaneous tail polynomials | Consequences | Only possible start |
| --- | --- | --- | --- |
| (2,4) | Q(n), P4(n+2) | p divides 398 and 108n+286 | p=199, n=60 |
| (3,3) | P3(n), P3(n+3) | p divides 1041 and 16n+53 | p=347, n=322 |
| (4,2) | P4(n), R(n) | p divides 398 and 108n+470 | p=199, n=132 |

The existing bound `index_lt_divisor` gives n+6<p. It excludes the
small factors 2 and 3 of the constants. Multiplying the three linear
congruences by 164, 282, and 164, respectively, gives
p dividing n+139, n+25, and n+67. These residues and the index bound
force the starts in the table.

All elimination identities are explicit identities over natural numbers
in the source; no unverified resultant procedure is part of the proof.
The finite closures use:

| Case | Fixed arithmetic obstruction |
| --- | --- |
| p=199, n=60 | (60!+1) mod 199 = 173 |
| p=347, n=322 | (18!-1) mod 347 = 34 |
| p=199, n=132 | (60!-1) mod 199 = 171 |

For the last two cases, the existing
[signed reflection theorem](../../lean/Brocard/Modular/SignedReflection.lean)
transports a successor at the large endpoint to a predecessor at the small
even endpoint. The pairs (p,a,b) are (347,18,328) and (199,60,138), with
b+a+1=p and sign s=-1. Thus the proof scripts never directly expand
a factorial larger than 60!. The `norm_num` closures have not been run.

Public declarations: `gcd_gap_four`, `dvd_gap_four_iff`,
`no_prime_gaps_two_four`, `no_prime_gaps_three_three`,
`no_prime_gaps_four_two`, `seven_term_overlap`,
`seven_term_gcd_eq_one`, and `pairwise_overlap_coprime`.
The private helpers are `dvd_quadratic` and
`reflected_predecessor_excludes`.

The argument includes index zero. It establishes a uniform short-window
property; it does not prove that there are only finitely many Brocard
solutions.

## 2. Compatibility of signed radius tests

Source: [SignedRadiusCompatibility.lean](../../lean/drafts/SignedRadiusCompatibility.lean).
Namespace: `Brocard.PrimeJets.Draft.SignedRadiusCompatibility`.

Write L_r=(2r-1)!!,
D_r(epsilon)=L_r^2-epsilon*4^r, and let M be the odd product between
radii r and r+d. If epsilon^2=1, the exact identity is

> D_(r+d)(eta)-M^2 D_r(epsilon)
> = epsilon*4^r*(M^2-epsilon*eta*4^d).

For an odd prime p, once p^j divides D_r(epsilon), cancellation of the
unit epsilon*4^r makes the later hit equivalent to

> p^j divides M^2-epsilon*eta*4^d.

This equivalence only requires epsilon^2=1; it does not require
eta^2=1. The effective-sign comparison theorems impose square-one
hypotheses on both signs where needed.

For opposite signs, the block condition is p^j dividing M^2+4^d,
and the positive sum gives p^j <= M^2+4^d. At positive depth, reducing
modulo p makes one square the negative of another nonzero square.
Mathlib's pinned `ZMod.mod_four_ne_three_of_sq_eq_neg_sq'` excludes
p congruent to 3 modulo 4.

Consequences include:

- Opposite effective signs cannot occur at two tested radii when
  p is congruent to 3 modulo 4 and j>0.
- At any odd prime, one radius at positive depth cannot accept both signs.
- A hit therefore uniquely determines its effective sign.
- For p congruent to 3 modulo 4, every hit has effective sign +1.
- For the existing `centralConstant r e`, the last statement reads
  (-1)^r e=1.

Public declarations: `signed_radius_transfer`, `signed_radius_iff`,
`opposite_radius_iff`, `opposite_radius_bound`,
`opposite_radius_mod_four`, `no_opposite_radius_lifts`,
`no_both_signs_at_radius`, `effective_sign_unique`,
`effective_sign_eq_one`, and `central_effective_sign_eq_one`.

These remain local necessary conditions. They do not supply the initial
factorial hit or prove that a rejecting prime exists at every unknown index.

## 3. Least consecutive-product completion

Source: [LeastRootCompletion.lean](../../lean/drafts/LeastRootCompletion.lean).
Namespace: `Brocard.RootTransport.CompletionDraft`.

For M>0, define C(M)=M h(M)=r(M)(r(M)+1), using the existing least
positive root r(M) and its height h(M). The new `completion_isLeast`
theorem identifies C(M) as the minimum of the set

> {T : T>0, M divides T, and T=x(x+1) for some natural x}.

The proof uses the least-root property and monotonicity of x(x+1).
Further results describe its structure:

- M divides C(M), and C(M)>0.
- If M divides N, then r(M)<=r(N) and C(M)<=C(N).
- If M divides N, then r(N)=r(M) exactly when N divides C(M).
- C(M)=M exactly when M is itself a consecutive product.
- Passing to C(M) preserves the root, and C(C(M))=C(M).
- For positive multipliers a,b, preservation under lcm(a,b) is equivalent
  to preservation under a and under b separately.
- If a and b are coprime, their product replaces the lcm in that criterion.

The monotonicity conclusion is an ordinary numerical inequality. The
source does not assert that M dividing N makes C(M) divide C(N).

There is one noncomputable definition, `completion`, and eleven public
theorems: `completion_pos`, `dvd_completion`, `completion_isLeast`,
`first_mono_of_dvd`, `completion_le_of_dvd`,
`first_eq_iff_dvd_completion`, `completion_eq_self_iff`,
`first_completion`, `completion_idempotent`, `first_lcm_eq_iff`,
and `first_coprime_mul_eq_iff`.

## 4. Reuse of canonical existing proofs

Further inspection located the already existing R3.7 `plateau_iff`,
R3.8 `plateau_height`, and R3.3 `brown_iff_height_one`. Three
statements from the first draft batch coincide with them.

`LeastRootLifting.lean` now imports the canonical modules and replaces
those three repeated arguments with direct applications. Its theorem names
and statements are unchanged. The first note was corrected to make this
existing provenance explicit; these wrappers are not counted as new
mathematical results in this second batch.

## 5. Review and future verification

Independent static review found no definite mathematical or Lean-source
defect in the new modules or the three refactored wrappers. It checked
all ten elimination and inversion identities in the seven-term proof
with exact coefficient arithmetic, confirmed the three fixed residues,
and reviewed both the zero-index and signed-reflection cases.

Relevant signatures were inspected in Lean `v4.24.0` and pinned Mathlib
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`, including the ZMod
sum-of-squares result, cast divisibility, prime-divisor extraction,
LCM positivity, and LCM divisibility. Source checks cover declaration
counts, import paths, proof placeholders, additional axioms, unsafe
declarations, native decision procedures, whitespace, and conflict markers.

No toolchain execution occurred. The source review does not establish
successful elaboration or a clean kernel/axiom audit. Those remain the
first verification steps before any promotion or generated-import change.

The two dependent standalone drafts need their prerequisites available
when future compilation is authorized:

| New module | Earlier draft dependency |
| --- | --- |
| `FactorialSuccessorWindows.lean` | `FactorialSuccessorTransport.lean` |
| `SignedRadiusCompatibility.lean` | `ReflectedRadiusSeparation.lean` |
| `LeastRootCompletion.lean` | None; it imports the existing canonical library |

All sources remain outside the generated library root and audit records.
