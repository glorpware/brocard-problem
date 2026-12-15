-- --- Imports --- --

import drafts.ConditionalHeight.Assignments
import OAI.NumberTheory.Beal.Jets.FontaineWitt
import OAI.NumberTheory.Beal.Jets.FontaineDual

/-!
Claim E8.14. The local Fontaine construction supplies a jet taking the
value one at p for each prime p.

Uncompiled external-source draft. Compare FontaineBase, FontaineDual and
FontaineWitt in openai/math at d8a83e95f2784780115951f4e26343f0de305676.
This local witness is independent of the cyclic height proof.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

open OAI.NumberTheory.Beal.Jets
open OAI.NumberTheory.Transcendence.Arith.Local
open TrivSqZeroExt

-- --- Local coefficient --- --

----------------------------------------------------------------
/-- Restrict the coefficient from the completion to the inputs in H. -/
def coefficientJet {p : Nat.Primes} (F : Fontaine p) : Jet p.val where
  D x := F.D (x : ℂ_[p])
  add x y hx hy := by
    have h := F.D_add (x : ℂ_[p]) (y : ℂ_[p])
    rw [PadicComplex.norm_extends, PadicComplex.norm_extends] at h
    simpa only [PadicComplex.coe_eq, map_add] using h.trans (max_le hx hy)
  mul x y _ _ := by
    have h := F.D_mul (x : ℂ_[p]) (y : ℂ_[p])
    rw [PadicComplex.norm_extends, PadicComplex.norm_extends] at h
    simpa only [PadicComplex.coe_eq, map_mul] using h

----------------------------------------------------------------
/-- The parameter p minus the bracket of p has second component minus one. -/
theorem coefficient_at_prime {p : Nat.Primes} (F : Fontaine p) :
    (coefficientJet F).D p.val = 1 := by
  change F.D ((p.val : PadicAlgCl p.val) : ℂ_[p.val]) = 1
  rw [PadicComplex.coe_natCast]
  have h := F.snd_dual_param
  rw [Fontaine.param, map_sub, map_natCast, snd_sub, snd_natCast,
    F.D_of (norm_p_lt_one _ _).le, zero_sub, neg_inj] at h
  exact h

----------------------------------------------------------------
/-- The source supplies the extra existence statement used in the converse to (T). -/
theorem normalized_from_source : NormalizedJets := by
  intro p hp
  let q : Nat.Primes := ⟨p, hp.out⟩
  obtain ⟨F⟩ := nonempty_fontaine q
  refine ⟨coefficientJet F, ?_⟩
  change ‖(coefficientJet F).D q.val‖ = 1
  rw [coefficient_at_prime, norm_one]

----------------------------------------------------------------
/-- The optional source witness discharges only the normalized jet premise of E8.15. -/
theorem height_iff_arithmetic_from_source : Height ↔ ArithmeticCriterion :=
  height_iff_arithmetic normalized_from_source

----------------------------------------------------------------
/-- The same source also supplies the normalized jet for the exact assignment test. -/
theorem tests_iff_from_source {k N : ℕ} (hk : 2 < k) (hn : 0 < N) :
    Tests k N ↔ ¬4 ∣ k ∧ N ∣ A k ∧
      ∀ p : ℕ, p.Prime → (A k).factorization p = 1 → p ∣ N :=
  tests_iff normalized_from_source hk hn

end Brocard.Draft.ConditionalHeight.Traces
