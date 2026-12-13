import Brocard.Modular.OmittedEndpoint

/-!
Claim B8.43. Exact dyadic labels and two higher-precision
congruences for the endpoint of B8.42.
-/

namespace Brocard.Upper

variable {F h t D C z H a : ℕ}

theorem odd_fourth (ho : ¬2 ∣ z) : z^4 ≡ 1 [MOD 16] := by
  have hs := odd_sq_eight ho
  have h : z^2 = 8*(z^2/8)+1 := by have := Nat.mod_add_div (z^2) 8; omega
  rw [show z^4 = (z^2)^2 by ring,h]
  apply Nat.modEq_iff_dvd.mpr
  refine ⟨-((z^2/8 : ℕ) : ℤ) - 4*((z^2/8 : ℕ) : ℤ)^2,?_⟩
  push_cast
  ring

lemma exact_half (ha : 0 < a) (he : a.factorization 2 = h) :
    a ≡ 2^h [MOD 2*2^h] := by
  have hs := Nat.ordProj_mul_ordCompl_eq_self a 2
  rw [he] at hs
  have ho := Nat.not_dvd_ordCompl Nat.prime_two ha.ne'
  have hu : ordCompl[2] a ≡ 1 [MOD 2] := by
    change (ordCompl[2] a)%2 = 1%2
    omega
  rw [he] at hu
  simpa only [mul_comm 2 (2^h),hs,mul_one] using hu.mul_left' (2^h)

theorem odd_labels (ht : 2 ≤ t) (ho : ¬2 ∣ t) (hd : 0 < D) (hD : ¬2 ∣ D)
    (hc : C = t*D) :
    let H := 2^((phi t).factorization 2-3)
    D ≡ H + C [MOD 2*H] ∨ D + C ≡ H [MOD 2*H] := by
  let H := 2^((phi t).factorization 2-3)
  have hdv := Nat.factorization_eq_zero_of_not_dvd hD
  rcases (two_outer ht ho).2 with ⟨_,he⟩|⟨_,he⟩
  · right
    have heq : D+C = (t+1)*D := by rw [hc]; ring
    apply exact_half (by omega)
    rw [heq,Nat.factorization_mul (by omega) hd.ne',Finsupp.add_apply,hdv,add_zero,he]
  · left
    have hl : (t-1)*D ≡ H [MOD 2*H] := by
      apply exact_half (mul_pos (by omega) hd)
      rw [Nat.factorization_mul (by omega) hd.ne',Finsupp.add_apply,hdv,add_zero,he]
    have hu := (hl.add_right (H+D)).symm
    have heq : (t-1)*D + (H+D) = H+C := by
      rw [hc,Nat.sub_mul,one_mul]
      have := Nat.le_mul_of_pos_left D (show 0 < t by omega)
      omega
    rw [heq,show H+(H+D) = 2*H+D by omega] at hu
    exact (show D ≡ 2*H+D [MOD 2*H] by simp [Nat.ModEq]).trans hu

theorem odd_precision (hm : Mode F 0) (hD : ¬2 ∣ D)
    (he : capacity F 0 ^ 2 = Acoef F 0 * D^4 + D^2) :
    D^2 + Acoef F 0 ≡ capacity F 0 ^ 2 [MOD 2^(F.factorization 2+2)] := by
  have hv := congrArg (fun a : ℕ => a.factorization 2) (decomp hm)
  have hc := capacity_pos F 0
  dsimp only at hv
  rw [Nat.factorization_mul (by positivity) (coef_pos hm).ne',Finsupp.add_apply,
    Nat.factorization_mul (by decide) (by positivity),Finsupp.add_apply,
    show Nat.factorization 4 2 = 2 by
      change (2^2 : ℕ).factorization 2 = 2
      exact Nat.factorization_pow_self Nat.prime_two,
    Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,cap_val Nat.prime_two,if_pos rfl] at hv
  have hdv : 2^(F.factorization 2+2) ∣ Acoef F 0 * 16 := by
    rw [show F.factorization 2+2 = (Acoef F 0).factorization 2+4 by omega,pow_add]
    exact mul_dvd_mul (Nat.ordProj_dvd _ _) (show 2^4 ∣ 16 by decide)
  have hl := ((odd_fourth hD).mul_left' (Acoef F 0)).symm.of_dvd hdv
  rw [he,add_comm (Acoef F 0 * D^4)]
  rw [mul_one] at hl
  exact hl.add_left _

theorem even_precision (ht : 2 ≤ t) (he : F = phi t) (hv : t.factorization 2 = h)
    (hpos : 0 < h) (hc : capacity F h = t*D) :
    let M := 2^(2*h)
    let U := (ordCompl[2] F : ℕ)
    IsUnit ((U : ZMod (16*M)) - M) ∧
      (D : ZMod (16*M))^2 =
        -((V F : ZMod (16*M))^2) * ((U : ZMod (16*M)) - M)⁻¹ := by
  let M := 2^(2*h)
  let z := ordCompl[2] t
  let U := ordCompl[2] F
  have hz : ¬2 ∣ z := Nat.not_dvd_ordCompl Nat.prime_two (by omega)
  have htz : t = 2^h*z := by rw [← hv]; exact (Nat.ordProj_mul_ordCompl_eq_self t 2).symm
  have h₂ : 2 ∣ t := (Nat.prime_two.dvd_iff_one_le_factorization (by omega)).mpr (by omega)
  have hV : V F = z*D := by
    apply mul_left_cancel₀ (show (2 : ℕ)^h ≠ 0 by positivity)
    rw [← mul_assoc,← htz,← hc,capacity]
  have hE : F.factorization 2 = 2+2*h := by rw [he,two_center ht h₂,hv]
  have hU : U = z^2*(t^2-1) := by
    have hu := Nat.ordProj_mul_ordCompl_eq_self F 2
    change 2^(F.factorization 2)*U = F at hu
    rw [hE,pow_add] at hu
    apply mul_left_cancel₀ (show (2 : ℕ)^2*2^(2*h) ≠ 0 by positivity)
    calc
      _ = F := hu
      _ = 4*t^2*(t^2-1) := he
      _ = _ := by rw [htz,mul_comm 2 h,pow_mul]; ring
  have hsum : U+z^2 = M*z^4 := by
    rw [hU,← mul_add_one,Nat.sub_add_cancel (by nlinarith : 1 ≤ t^2),htz]
    dsimp [M]
    rw [mul_comm 2 h,pow_mul]
    ring
  have hcon : U+z^2 ≡ M [MOD 16*M] := by
    rw [hsum,mul_comm 16 M]
    simpa using (odd_fourth hz).mul_left' M
  have hcast := (ZMod.natCast_eq_natCast_iff _ _ _).mpr hcon
  push_cast at hcast
  have hmul : ((U : ZMod (16*M))-M)*(D : ZMod (16*M))^2 = -((V F : ZMod (16*M))^2) := by
    rw [hV,Nat.cast_mul]
    linear_combination (D : ZMod (16*M))^2 * hcast
  have hu : IsUnit ((U : ZMod (16*M))-M) := by
    apply isUnit_of_mul_isUnit_left (y := (D : ZMod (16*M))^2)
    rw [hmul]
    have huV : IsUnit (V F : ZMod (16*M)) := by
      apply (ZMod.isUnit_iff_coprime _ _).mpr
      rw [show 16*M = 2^(4+2*h) by rw [pow_add]; rfl]
      exact Nat.prime_two.coprime_pow_of_not_dvd (V_odd F)
    exact (huV.pow 2).neg
  exact ⟨hu,by
    change (D : ZMod (16*M))^2 = -((V F : ZMod (16*M))^2)*((U : ZMod (16*M))-M)⁻¹
    rw [← hmul,mul_comm _ (_⁻¹),← mul_assoc,ZMod.inv_mul_of_unit _ hu,one_mul]⟩

theorem dyadic_precision (hm : Mode F h) (he : F = phi t) (hv : t.factorization 2 = h) :
    let D := endpoint (Acoef F h) (capacity F h)
    let E := F.factorization 2
    let H := 2^(E-3)
    let M := 2^(2*h)
    let U := (ordCompl[2] F : ℕ)
    (h = 0 →
      (D ≡ H + capacity F h [MOD 2*H] ∨ D + capacity F h ≡ H [MOD 2*H]) ∧
      D^2 + Acoef F h ≡ capacity F h ^ 2 [MOD 2^(E+2)]) ∧
    (0 < h → IsUnit ((U : ZMod (16*M)) - M) ∧
      (D : ZMod (16*M))^2 =
        -((V F : ZMod (16*M))^2) * ((U : ZMod (16*M)) - M)⁻¹) := by
  dsimp only
  have ht := phi_ge_two (he ▸ hm.pos : 0 < phi t)
  obtain ⟨d,hc,hd,ho,_,_,_,hs,hD⟩ := full_omission hm he hv
  rw [hD]
  refine ⟨?_,fun hh => even_precision ht he hv hh hc⟩
  rintro rfl
  have hn := mt even_iff_two_dvd.mpr (Nat.not_even_iff_odd.mpr ho)
  have ht' : ¬2 ∣ t := by
    rw [Nat.prime_two.dvd_iff_one_le_factorization (by omega),hv]
    omega
  refine ⟨?_,odd_precision hm hn hs⟩
  simpa only [← he] using odd_labels ht ht' hd hn hc

end Brocard.Upper
