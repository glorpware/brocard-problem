import Mathlib

/-!
Claim A5.5: let b = a + 1 and let a prime p divide ab exactly once. If a = cu² then −c is a
square mod p; if b = cu² then c is a square mod p.
-/

namespace Brocard.InertKernel

/-- A prime occurring once in the product forces the indicated signed
coefficients to be square residues for its consecutive factors. -/
theorem kernel_square_classes {a b p c u : ℕ} [inst : Fact p.Prime]
    (hab : b = a+1) (hd : p ∣ a*b) (honce : ¬p^2 ∣ a*b) :
    (a = c*u^2 → IsSquare (-(c : ZMod p))) ∧
    (b = c*u^2 → IsSquare (c : ZMod p)) := by
  by_cases hc : p ∣ c
  · have hz := (ZMod.natCast_eq_zero_iff c p).mpr hc
    simp [hz]
  constructor
  · intro ha
    rcases inst.out.dvd_mul.mp hd with hl | hh
    · rw [ha] at hl honce
      have hsq := (inst.out.dvd_mul.mp hl).resolve_left hc
      have hu := inst.out.dvd_of_dvd_pow hsq
      exact False.elim (honce (dvd_mul_of_dvd_left
        (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hu 2) c) b))
    · have hz := (ZMod.natCast_eq_zero_iff b p).mpr hh
      rw [hab, ha] at hz
      push_cast at hz
      refine ⟨(c : ZMod p)*u, ?_⟩
      linear_combination -(c : ZMod p)*hz
  · intro hb
    rcases inst.out.dvd_mul.mp hd with hl | hh
    · have hlz := (ZMod.natCast_eq_zero_iff a p).mpr hl
      have he : a+1=c*u^2 := hab.symm.trans hb
      have hz := congrArg (fun x : ℕ => (x : ZMod p)) he
      push_cast at hz
      rw [hlz,zero_add] at hz
      refine ⟨(c : ZMod p)*u, ?_⟩
      linear_combination (c : ZMod p)*hz
    · rw [hb] at hh honce
      have hsq := (inst.out.dvd_mul.mp hh).resolve_left hc
      have hu := inst.out.dvd_of_dvd_pow hsq
      exact False.elim (honce (dvd_mul_of_dvd_right
        (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hu 2) c) a))

end Brocard.InertKernel
