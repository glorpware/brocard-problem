import Brocard.V.PrimePowerReturns

/-!
Claim V1.20. At the last removal of an odd unramified conductor
prime, the relative index divides half the split or inert torus order.
The Lucas multiplier then has exactly the prescribed depth at p.
-/

namespace Brocard.Orders

open Pell

variable {D : ℤ} {u : Solution₁ D} {p r L : ℕ}

theorem row_generator_unique (hu : IsFundamental u) (hp : 0 < p)
    (h : RowGenerator u p r) : r = rho u p := by
  obtain ⟨v,hv,_,hy⟩ := h
  obtain ⟨w,hw,_,hy'⟩ := row_generator hu hp
  obtain rfl := hv.subsingleton hw
  have h := hy.symm.trans hy'
  rcases lt_trichotomy r (rho u p) with hl|hl|hl
  · exact False.elim ((y_strict hu hl).ne h)
  · exact hl
  exact False.elim ((y_strict hu hl).ne h.symm)

section Embedding

variable {K : Type*} [Field K]

def value (z : K) (u : Solution₁ D) : K := u.x + u.y * z

theorem value_mul {z : K} (hz : z^2 = D) (u v : Solution₁ D) :
    value z (u*v) = value z u * value z v := by
  unfold value
  rw [Solution₁.x_mul,Solution₁.y_mul]
  push_cast
  rw [← hz]
  ring

theorem value_power {z : K} (hz : z^2 = D) (u : Solution₁ D) (r : ℕ) :
    value z (u^r) = value z u ^ r := by
  induction r with
  | zero => simp [value]
  | succ r ih => rw [pow_succ,pow_succ,value_mul hz,ih]

theorem value_conjugate {z : K} (hz : z^2 = D) (u : Solution₁ D) :
    value z u * value z u⁻¹ = 1 := by
  rw [← value_mul hz,mul_inv_cancel]
  simp [value]

theorem value_scalar {z : K} (hz : z^2 = D) (hz0 : z ≠ 0) (h₂ : (2 : K) ≠ 0)
    (h : value z u ^ 2 = 1) : (u.y : K) = 0 := by
  have hv : value z u ≠ 0 := by intro he; simp [he] at h
  have he : value z u = value z u⁻¹ :=
    mul_left_cancel₀ hv ((sq _).symm.trans (h.trans (value_conjugate hz u).symm))
  have hh : 2 * (u.y : K) * z = 0 := by
    unfold value at he
    rw [Solution₁.x_inv,Solution₁.y_inv,Int.cast_neg] at he
    linear_combination he
  exact (mul_eq_zero.mp ((mul_eq_zero.mp hh).resolve_right hz0)).resolve_left h₂

end Embedding

variable [Fact p.Prime]

noncomputable def torusHalf (D : ℤ) (p : ℕ) [Fact p.Prime] : ℕ :=
  ((p : ℤ) - legendreSym p D).toNat / 2

theorem value_frobenius {K : Type*} [Field K] [Algebra (ZMod p) K] [CharP K p]
    (ho : Odd p) {z : K} (hz : z^2 = D) (u : Solution₁ D) :
    value z u ^ p = u.x + (legendreSym p D : K) * u.y * z := by
  have hl := congrArg (algebraMap (ZMod p) K) (legendreSym.eq_pow p D)
  rw [map_intCast,map_pow,map_intCast] at hl
  have hz' : z^p = (legendreSym p D : K)*z := by
    rw [hl,← hz,← pow_mul,← pow_succ]
    congr 1
    exact (show p = 2*(p/2)+1 by have := Nat.odd_iff.mp ho; omega)
  change frobenius K p (u.x + u.y * z) = _
  rw [map_add,map_intCast,map_mul,map_intCast, frobenius_def,hz']
  ring

theorem return_divides_half (ho : Odd p) (hd : ¬ (p : ℤ) ∣ D) (u : Solution₁ D) :
    rho u p ∣ torusHalf D p := by
  have hp : p.Prime := Fact.out
  have hn := hp.two_le
  have he := Nat.odd_iff.mp ho
  have hD : (D : ZMod p) ≠ 0 := mt (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hd
  let K := AlgebraicClosure (ZMod p)
  let f := algebraMap (ZMod p) K
  have hf : Function.Injective f := f.injective
  have hd' : (D : K) ≠ 0 := by
    rw [← map_intCast f]
    exact (map_ne_zero_iff _ hf).mpr hD
  have h₂ : (2 : K) ≠ 0 := by
    have h₂' : (2 : ZMod p) ≠ 0 := by
      intro h
      have hh := (ZMod.natCast_eq_zero_iff 2 p).mp (by simpa using h)
      have := Nat.le_of_dvd (by decide : 0 < 2) hh
      omega
    have hm := (map_ne_zero_iff _ hf).mpr h₂'
    rw [map_ofNat] at hm
    exact hm
  obtain ⟨z,hz⟩ := IsAlgClosed.exists_pow_nat_eq (D : K) (by decide : 0 < 2)
  have hz0 : z ≠ 0 := fun he => hd' (by rw [← hz,he]; simp)
  have hfr := value_frobenius ho hz u
  have hg : value z (u ^ torusHalf D p) ^ 2 = 1 := by
    rw [value_power hz,← pow_mul]
    rcases legendreSym.eq_one_or_neg_one p hD with hs|hs
    · rw [hs,Int.cast_one,one_mul] at hfr
      have hl : torusHalf D p * 2 + 1 = p := by unfold torusHalf; rw [hs]; omega
      have hnz : value z u ≠ 0 := by
        intro h
        have hh := value_conjugate hz u
        simp [h] at hh
      apply mul_right_cancel₀ hnz
      rw [← pow_succ,hl,hfr,one_mul]
      rfl
    have hl : torusHalf D p * 2 = p+1 := by unfold torusHalf; rw [hs]; omega
    rw [hs,Int.cast_neg,Int.cast_one,neg_mul,one_mul] at hfr
    rw [hl,pow_succ,hfr,mul_comm]
    convert value_conjugate hz u using 2
    simp [value]
    ring
  apply (return_iff u hp.pos _).mp
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  apply hf
  rw [map_intCast,map_zero]
  exact value_scalar hz hz0 h₂ hg

/-- The y multiplier is the Lucas term Uᵣ(2x,1), equivalently the
second-kind Chebyshev polynomial Uᵣ₋₁(x). The coefficient identity is
automatic for the given Brown unit at the smaller order. -/
theorem last_prime_return (hu : IsFundamental u) (ho : Odd p)
    (hd : ¬ (p : ℤ) ∣ D) (hgen : RowGenerator u p r)
    (hr : 1 < r) (hL : 0 < L) (he : (u^r).y = p * (L : ℤ)) :
    ¬ (p : ℤ) ∣ u.y ∧ r ∣ torusHalf D p ∧
    (multiplier u.x r).natAbs.factorization p = 1 + L.factorization p := by
  have hp : p.Prime := Fact.out
  have hρ := row_generator_unique hu hp.pos hgen
  have hn : ¬ (p : ℤ) ∣ u.y :=
    fun hh => hr.ne ((hρ.trans ((rho_one_iff u hp.pos).mpr hh)).symm)
  refine ⟨hn,by rw [hρ]; exact return_divides_half ho hd u,?_⟩
  have hm := multiplier_ne_zero hu.x_pos hu.2.1 (show 0 < r by omega)
  rw [power_y] at he
  have h := congrArg Int.natAbs he
  rw [Int.natAbs_mul,Int.natAbs_mul,Int.natAbs_natCast,Int.natAbs_natCast] at h
  have ht := congrArg (fun n : ℕ => n.factorization p) h
  dsimp only at ht
  rw [Nat.factorization_mul (Int.natAbs_ne_zero.mpr hu.2.1.ne') (Int.natAbs_ne_zero.mpr hm),
    Nat.factorization_mul hp.ne_zero hL.ne', Finsupp.add_apply,Finsupp.add_apply,
    hp.factorization_self, Nat.factorization_eq_zero_of_not_dvd
      (mt Int.natCast_dvd.mpr hn),zero_add] at ht
  exact ht

end Brocard.Orders
