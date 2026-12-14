import Brocard.V.FixedField

/-!
Claim V1.43. Exact ratios of nested admissible exponents. An odd
exponent giving a second coefficient congruent to one modulo M
can be extended precisely at the ratios 1 + stepMod n M * t.
-/

namespace Brocard.Orders

open Pell Brocard.Packing

variable {n M a b c : ℕ} {u : Solution₁ (n.factorial : ℤ)}

theorem B_dvd (hu : IsFundamental u) (ha : 0 < a) :
    B u a ∣ B u b ↔ a ∣ b := by
  rw [B,B,Int.natAbs_dvd_natAbs]
  exact coordinate_dvd_iff u hu ha

theorem step_even (hn : 4 ≤ n) (hd : n.factorial ∣ M) : 2 ∣ stepMod n M := by
  have hl := (Nat.dvd_factorial (by decide : 0 < 2) (by omega : 2 ≤ n)).trans hd
  unfold stepMod reduced
  split_ifs <;> omega

theorem exponent_coprime (u : Solution₁ (n.factorial : ℤ))
    (hd : n.factorial ∣ M) (hs : SmoothAt n M) (h : B u a ≡ 1 [MOD M]) :
    a.Coprime M ∧ a.Coprime n.factorial ∧ u.y.natAbs.Coprime n.factorial := by
  have hc : (u^a).y.natAbs.Coprime n.factorial :=
    Nat.coprime_iff_gcd_eq_one.mpr ((h.of_dvd hd).gcd_eq.trans (Nat.gcd_one_left _))
  have hl := (coprime_coefficient u (Nat.factorial_pos _) a).mp hc
  refine ⟨Nat.coprime_of_dvd (fun p hp hpa hpm => ?_),hl⟩
  exact hp.not_dvd_one (hl.1.gcd_eq_one ▸ Nat.dvd_gcd hpa (Nat.dvd_factorial hp.pos (hs _ hp hpm)))

theorem exponent_odd (u : Solution₁ (n.factorial : ℤ)) (hn : 4 ≤ n)
    (hd : n.factorial ∣ M) (hs : SmoothAt n M) (h : B u a ≡ 1 [MOD M]) : Odd a := by
  have hl := (exponent_coprime u hd hs h).2.1
  have ht : ¬2 ∣ a := Nat.prime_two.coprime_iff_not_dvd.mp
    (hl.symm.coprime_dvd_left (Nat.dvd_factorial (by decide) (by omega)))
  exact Nat.odd_iff.mpr (by omega)

theorem ratio_iff (hu : IsFundamental u) (hn : 4 ≤ n) (hd : n.factorial ∣ M)
    (hs : SmoothAt n M) (hM : 0 < M) (h : B u a ≡ 1 [MOD M]) (c : ℕ) :
    B u (a*c) ≡ 1 [MOD M] ↔ c ≡ 1 [MOD stepMod n M] := by
  have h₁ := exponent_odd u hn hd hs h
  obtain ⟨hc,_,hc'⟩ := exponent_coprime u hd hs h
  have hv := (hc.coprime_dvd_right (stepMod_dvd n M)).symm.gcd_eq_one
  constructor
  · intro ht
    have h₂ := exponent_odd u hn hd hs ht
    have h₃ := (all_odd_congr hu hc' hn hM hs h₂ h₁).mp (ht.trans h.symm)
    exact Nat.ModEq.cancel_left_of_coprime hv (by rwa [mul_one])
  intro he
  have h₂ : Odd c := Nat.odd_iff.mpr (he.of_dvd (step_even hn hd))
  have h₃ : a*c ≡ a [MOD stepMod n M] := by simpa using he.mul_left a
  exact ((all_odd_congr hu hc' hn hM hs (h₁.mul h₂) h₁).mpr h₃).trans h

theorem least_dilation_ratio (hu : IsFundamental u) (hn : 4 ≤ n)
    (hd : n.factorial ∣ M) (hs : SmoothAt n M) (hM : 0 < M)
    (ha : 0 < a) (h : B u a ≡ 1 [MOD M]) :
    (∀ b : ℕ, (a < b ∧ B u a ∣ B u b ∧ B u b ≡ 1 [MOD M]) ↔
      ∃ t : ℕ, 0 < t ∧ b = a*(1 + stepMod n M * t)) ∧
    IsLeast {c : ℕ | 1 < c ∧ B u (a*c) ≡ 1 [MOD M]} (1 + stepMod n M) := by
  have h₁ := Nat.pos_of_dvd_of_pos (stepMod_dvd n M) hM
  have he (c : ℕ) (hc : 1 < c) (h' : B u (a*c) ≡ 1 [MOD M]) :
      ∃ t : ℕ, 0 < t ∧ c = 1 + stepMod n M * t := by
    obtain ⟨t,ht⟩ := (Nat.modEq_iff_dvd' hc.le).mp ((ratio_iff hu hn hd hs hM h c).mp h').symm
    refine ⟨t,?_,by omega⟩
    exact Nat.pos_of_ne_zero (by intro hz; rw [hz,mul_zero] at ht; omega)
  constructor
  · intro b
    rw [B_dvd hu ha]
    constructor
    · rintro ⟨hl,⟨c,rfl⟩,hc⟩
      have h₂ : 1 < c := by simpa using (Nat.lt_of_mul_lt_mul_left
        (show a*1 < a*c by simpa using hl))
      obtain ⟨t,ht,h₃⟩ := he c h₂ hc
      exact ⟨t,ht,by rw [h₃]⟩
    rintro ⟨t,ht,rfl⟩
    refine ⟨lt_mul_of_one_lt_right ha (by have := mul_pos h₁ ht; omega),dvd_mul_right _ _,?_⟩
    apply (ratio_iff hu hn hd hs hM h _).mpr
    exact ((Nat.modEq_iff_dvd' (Nat.le_add_right _ _)).mpr
      (by rw [Nat.add_sub_cancel_left]; exact dvd_mul_right _ _)).symm
  refine ⟨⟨by omega,?_⟩,?_⟩
  · apply (ratio_iff hu hn hd hs hM h _).mpr
    exact ((Nat.modEq_iff_dvd' (Nat.le_add_right _ _)).mpr (by simp)).symm
  rintro c ⟨hc,h'⟩
  obtain ⟨t,ht,rfl⟩ := he c hc h'
  exact Nat.add_le_add_left (Nat.le_mul_of_pos_right _ ht) _

end Brocard.Orders
