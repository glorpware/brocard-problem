import Brocard.Modular.OmittedEndpoint

/-!
Claim B8.44. A whole block can be forced into t by its size.
The two required congruences follow from exact identities, without
invoking a root lift. Iteration gives higher precision as well.
-/

namespace Brocard.Upper

variable {F h t p A C D M : ℕ}

theorem precision_identity (he : A*D^2+1 = t^2) (hc : C = t*D) :
    A*(D^2+C^2)+1 = t^4 := by
  rw [hc,mul_pow,show t^4 = (t^2)^2 by ring,← he]
  ring

theorem inverse_residue {X : ℕ} (hd : M ∣ A*X+1) :
    IsUnit (A : ZMod M) ∧ (X : ZMod M) = -(A : ZMod M)⁻¹ := by
  have he := (ZMod.natCast_eq_zero_iff _ _).mpr hd
  push_cast at he
  have hu : IsUnit (A : ZMod M) :=
    isUnit_of_mul_eq_one _ (-(X : ZMod M)) (by linear_combination -he)
  refine ⟨hu,?_⟩
  have h := congrArg (fun x => (A : ZMod M)⁻¹*x) he
  simp only [mul_add,← mul_assoc,ZMod.inv_mul_of_unit _ hu,one_mul,mul_one,mul_zero] at h
  exact eq_neg_of_add_eq_zero_left h

theorem selected (ht : 2 ≤ t) (he : F = phi t) (hp : p.Prime)
    (ho : p ≠ 2) (hd : p ∣ t) (hA : A*D^2+1 = t^2) (hc : C = t*D) :
    let e := F.factorization p
    (A*D^2+1).factorization p = e ∧
    (A*(D^2+C^2)+1).factorization p = 2*e ∧
    IsUnit (A : ZMod (p^(2*e))) ∧
    (D : ZMod (p^(2*e)))^2 = -(A : ZMod (p^(2*e)))⁻¹ - (C : ZMod (p^(2*e)))^2 := by
  dsimp only
  have hv := (odd_center ht hp ho hd).2
  rw [← he] at hv
  have h₁ : (A*D^2+1).factorization p = F.factorization p := by
    rw [hA,Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,hv]
  have h₂ : (A*(D^2+C^2)+1).factorization p = 2*F.factorization p := by
    rw [precision_identity hA hc,Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,hv]
    omega
  have hpow := Nat.ordProj_dvd (A*(D^2+C^2)+1) p
  rw [h₂] at hpow
  obtain ⟨hu,hz⟩ := inverse_residue hpow
  push_cast at hz
  exact ⟨h₁,h₂,hu,eq_sub_of_add_eq hz⟩

theorem forced_omission (hm : Mode F h) (he : F = phi t) (hv : t.factorization 2 = h)
    (hp : p ∈ eligible F) :
    let D := endpoint (Acoef F h) (capacity F h)
    let e := F.factorization p
    (p ∣ t → IsUnit (Acoef F h : ZMod (p^(2*e))) ∧
      (D : ZMod (p^(2*e)))^2 = -(Acoef F h : ZMod (p^(2*e)))⁻¹ -
          (capacity F h : ZMod (p^(2*e)))^2) ∧
    (D < p^(e/2) → p ∣ t ∧ (-(Acoef F h : ZMod (p^e))⁻¹).val = D^2) := by
  dsimp only
  obtain ⟨d,hc,hd,_,_,_,_,_,hD⟩ := full_omission hm he hv
  rw [hD]
  obtain ⟨hpr,_,ho,heven,_⟩ := (eligible_spec hm.pos.ne').mp hp
  have ht := phi_ge_two (he ▸ hm.pos : 0 < phi t)
  have ha := cofactor_eq ht he hm hc
  refine ⟨fun hpt => (selected ht he hpr ho hpt ha hc).2.2,fun hlt => ?_⟩
  have hpt : p ∣ t := by
    by_contra hn
    have hh := cap_val hpr F h
    rw [hc,Nat.factorization_mul (by omega) hd.ne',Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd hn,zero_add,if_neg ho,if_pos hp] at hh
    have hdiv := Nat.ordProj_dvd d p
    rw [hh] at hdiv
    exact hlt.not_ge (Nat.le_of_dvd hd hdiv)
  have hpow := Nat.ordProj_dvd (Acoef F h*d^2+1) p
  rw [(selected ht he hpr ho hpt ha hc).1] at hpow
  have hx := (inverse_residue hpow).2
  have h₁ := Nat.pow_lt_pow_left hlt (by decide : 2 ≠ 0)
  rw [← pow_mul, Nat.div_mul_cancel (even_iff_two_dvd.mp heven)] at h₁
  rw [← hx,ZMod.val_natCast_of_lt h₁]
  exact ⟨hpt,rfl⟩

/-- Approximate the root near zero of y²-y=N. Only the known
parameter N is supplied to the recurrence. -/
def iterateRoot (N : ℕ) : ℕ → ℤ
  | 0 => 0
  | k+1 => (iterateRoot N k)^2 - N

/-- Exact error factorization. At odd primes of Y the residual
factor cannot cancel even one additional digit. -/
theorem iteration_error {N Y : ℕ} (he : Y^2 = Y+N) (k : ℕ) :
    ∃ w : ℤ, (Y : ℤ) - iterateRoot N (k+1) = (Y : ℤ)^(k+2)*w ∧
      w ≡ (2 : ℤ)^k [ZMOD Y] := by
  have h : (Y : ℤ)^2 = (Y : ℤ)+N := by exact_mod_cast he
  induction k with
  | zero =>
    refine ⟨1,?_,by simp⟩
    simp [iterateRoot,h]
  | succ k ih =>
    obtain ⟨w,hw,hw'⟩ := ih
    refine ⟨w*(2-(Y : ℤ)^(k+1)*w),?_,?_⟩
    · rw [iterateRoot]
      calc
        _ = ((Y : ℤ)-iterateRoot N (k+1)) * (Y+iterateRoot N (k+1)) := by
          linear_combination -h
        _ = _ := by
          rw [hw,show iterateRoot N (k+1) = (Y : ℤ)-(Y : ℤ)^(k+2)*w by omega]
          ring
    · have hz : (Y : ℤ)^(k+1)*w ≡ 0 [ZMOD Y] :=
        Int.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left (dvd_pow_self _ (by omega)) _)
      rw [pow_succ]
      exact hw'.mul (by simpa using (Int.ModEq.refl (2 : ℤ)).sub hz)

theorem higher_precision (ht : 2 ≤ t) (he : F = phi t) (hp : p.Prime)
    (ho : p ≠ 2) (hd : p ∣ t) (hA : A*D^2+1 = t^2) (hc : C = t*D) (k : ℕ) :
    ((t : ℤ)^2 - iterateRoot (A*C^2) (k+1)).natAbs.factorization p =
      (k+2)*F.factorization p := by
  have hy : (t^2)^2 = t^2 + A*C^2 := by
    rw [hc,mul_pow,← hA]
    ring
  obtain ⟨w,hw,hm⟩ := iteration_error hy k
  have hn : ¬p ∣ w.natAbs := by
    intro h
    have hw' := Int.natCast_dvd.mpr h
    have hdp := Int.natCast_dvd_natCast.mpr (dvd_pow hd (by decide : 2 ≠ 0))
    have h₂ : (p : ℤ) ∣ (2 : ℤ)^k :=
      Int.modEq_zero_iff_dvd.mp ((hm.of_dvd hdp).symm.trans (Int.modEq_zero_iff_dvd.mpr hw'))
    exact ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp
      (hp.dvd_of_dvd_pow (show p ∣ (2 : ℕ)^k by exact_mod_cast h₂)))
  have h₀ : w.natAbs ≠ 0 := fun hz => hn (by rw [hz]; exact dvd_zero _)
  have hv := (odd_center ht hp ho hd).2
  rw [← he] at hv
  rw [← Nat.cast_pow,hw,Int.natAbs_mul,Int.natAbs_pow,Int.natAbs_natCast,
    Nat.factorization_mul (by positivity) h₀,Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hn,add_zero,Nat.factorization_pow,
    Nat.factorization_pow,Finsupp.smul_apply,Finsupp.smul_apply,smul_eq_mul,smul_eq_mul,hv]

end Brocard.Upper
