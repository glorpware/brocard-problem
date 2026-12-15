-- --- Imports --- --

import drafts.ConditionalHeight.TraceCriterion

/-!
Claim E8.20. With normalized jets, all the local tests hold exactly when
four does not divide the trace, N divides A(k) and every simple prime
of A(k) occurs in N.

Uncompiled draft. This characterization needs neither the minimum trace in H
nor the minimum exponent at three. The forward direction uses normalized jets.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

variable {k N p a e : ℕ}

-- --- Lowering a local exponent --- --

----------------------------------------------------------------
/-- A positive exponent may be decreased. Moving to zero requires either starting
at zero or an integral derivative at the selected sign. -/
private theorem lower [Fact p.Prime] (ht : LocalTest p k a)
    (hle : e ≤ a) (hs : a = 1 → e = 1) : LocalTest p k e := by
  by_cases ha : a = 0
  · rwa [show e = a by omega]
  intro z hz
  have h := ht z hz
  rw [ite_eq_right ha] at h
  obtain ⟨ε, hε, hi, hv, hD⟩ := h
  by_cases he : e = 0
  · rw [ite_eq_left he, J, scale_zero]
    have hu := root_unit hz
    refine ⟨hu.le, hu.le, fun j => ?_⟩
    have ha' : (2 : ℝ) ≤ a := by exact_mod_cast (show 2 ≤ a by omega)
    have hl : ‖j.D (z - ε)‖ ≤ 1 := (hD j).trans (scale_le_one p (by linarith))
    have h' := add_le (shift_error j hu hε) hl
    rwa [sub_add_cancel] at h'
  rw [ite_eq_right he]
  have hle' : (e : ℝ) ≤ a := by exact_mod_cast hle
  refine ⟨ε, hε, hi, hv.trans ((scale_strict p).antitone (by linarith)), fun j => ?_⟩
  exact (hD j).trans ((scale_strict p).antitone (by linarith))

----------------------------------------------------------------
/-- Every assignment satisfying the numerical requirements works for all jets. -/
theorem tests_of_dvd (hk : 2 < k) (hn : 0 < N) (hd : ¬4 ∣ k) (hdiv : N ∣ A k)
    (hs : ∀ p : ℕ, p.Prime → (A k).factorization p = 1 → p ∣ N) : Tests k N := by
  have hle := (Nat.factorization_le_iff_dvd hn.ne' (A_pos hk hd).ne').mpr hdiv
  intro p hp
  refine lower (canonical_tests hk hd p) (hle p) ?_
  intro ha
  have hl := hp.out.factorization_pos_of_dvd hn.ne' (hs p hp.out ha)
  have hu := hle p
  omega

----------------------------------------------------------------
/-- Complete description of the tests at both roots, with the original quantifier order. -/
theorem tests_iff (hj : NormalizedJets) (hk : 2 < k) (hn : 0 < N) :
    Tests k N ↔ ¬4 ∣ k ∧ N ∣ A k ∧
      ∀ p : ℕ, p.Prime → (A k).factorization p = 1 → p ∣ N := by
  refine ⟨fun ht => ?_, fun h => tests_of_dvd hk hn h.1 h.2.1 h.2.2⟩
  have hd := admissible hj hk ht
  refine ⟨hd, ?_, ?_⟩
  · apply (Nat.factorization_le_iff_dvd hn.ne' (A_pos hk hd).ne').mp
    intro p
    by_cases hp : p.Prime
    · exact (exponent_limit hj hk ht hp).1
    rw [Nat.factorization_eq_zero_of_not_prime _ hp]
    exact Nat.zero_le _
  · intro p hp ha
    exact Nat.dvd_of_factorization_pos (by rw [(exponent_limit hj hk ht hp).2 ha]; decide)

end Brocard.Draft.ConditionalHeight.Traces
