import Mathlib

/-!
Claim H2.3: multiplying F by q² carries the square offset t to q·t, and below the square
spacing no smaller offset appears.
-/

namespace Brocard.DivisorGap

/-- A square multiplier carries old shifted squares forward exactly. -/
theorem lift_offset {F m t : ℕ} (h : F+t^2=m^2) (q : ℕ) :
    q^2*F+(q*t)^2=(q*m)^2 := by
  linear_combination q^2*h

/-- Below the elementary square-spacing threshold, a scaled root is unique.
The integer form of the cutoff uses the lifted root itself. -/
theorem isolated_lift {F m t M s q : ℕ} (hq : 0<q) (hm : 0< m)
    (h0 : F+t^2=m^2) (h1 : q^2*F+s^2=M^2)
    (hs : s≤q*t) (hsmall : (q*t)^2<2*(q*m)-1) : M=q*m ∧ s=q*t := by
  have hL := lift_offset h0 q
  have hle : s^2 ≤ (q*t)^2 := Nat.pow_le_pow_left hs 2
  have hM : M≤q*m := (Nat.pow_le_pow_iff_left (by decide : 2≠0)).mp (by omega)
  have hEq : M=q*m := by
    by_contra hn
    have hb := Nat.pow_le_pow_left (by omega : M≤q*m-1) 2
    obtain ⟨u,hu⟩ := Nat.exists_eq_succ_of_ne_zero (by positivity : q*m≠0)
    rw [hu] at hL hb hsmall
    simp only [Nat.succ_sub_one] at hb
    have hgap : (q*t)^2 < 2*u+1 := by omega
    nlinarith only [hgap,hb,hL,h1,Nat.zero_le (s^2)]
  exact ⟨hEq,Nat.pow_left_injective (by decide : 2≠0) (Nat.add_left_cancel ((hEq ▸ h1).trans hL.symm))⟩

end Brocard.DivisorGap
