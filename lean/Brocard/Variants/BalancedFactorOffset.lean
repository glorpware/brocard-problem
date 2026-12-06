import Mathlib
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim H2.2: for n ≥ 7 there is t > 0 with n! + t² a square and 4n(n − 1)·t² ≤ n!.
-/

namespace Brocard.DivisorGap

/-- The first-order balancing step uses two adjacent integers and a choice of
orientation. The hypotheses and conclusions are exact cross-products. -/
theorem pair_step {u v k : ℕ} (huv : u≤v) (hk : 4≤k) (hpre : v*(k-2)≤u*(k-1)) :
    let a := min (u*(k+1)) (v*k)
    let b := max (u*(k+1)) (v*k)
    b*k≤a*(k+1) := by
  by_cases h : u*(k+1)≤v*k
  · simp only [min_eq_left h,max_eq_right h]
    have ht : v*(k-2)*k^2 ≤ u*(k-1)*k^2 := Nat.mul_le_mul_right _ hpre
    have hpol : (k-1)*k^2 ≤ (k-2)*(k+1)^2 := by
      obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le hk
      subst k
      simp only [show ∀ j : ℕ, 4+j-1=3+j by omega,show ∀ j : ℕ, 4+j-2=2+j by omega]
      nlinarith
    have hh := ht.trans (by simpa only [Nat.mul_assoc] using Nat.mul_le_mul_left u hpol)
    apply Nat.le_of_mul_le_mul_left (c:=k-2) _ (by omega)
    nlinarith only [hh]
  · have h' : v*k ≤ u*(k+1) := by omega
    simp only [min_eq_right h',max_eq_left h']
    nlinarith only [Nat.mul_le_mul_right (k*(k+1)) huv]

/-- Existence of an explicitly balanced complementary pair for every n at least 7. -/
theorem factorial_pair {n : ℕ} (hn : 7≤n) :
    ∃ u v : ℕ, u≤v ∧ 4*(u*v)=n.factorial ∧ v*(n-1)≤u*n := by
  let P (j : ℕ) := ∃ u v : ℕ, u≤v ∧ 4*(u*v)=(j+7).factorial ∧ v*(j+6)≤u*(j+7)
  have h0 : P 0 := by exact ⟨35,36,by decide,by decide,by decide⟩
  have h1 : P 1 := by exact ⟨96,105,by decide,by decide,by decide⟩
  have hnext (j : ℕ) (hold : P j) (_ : P (j+1)) : P (j+2) := by
    obtain ⟨u,v,huv,hprod,hbal⟩ := hold
    let k := j+8
    let a := u*(k+1)
    let b := v*k
    have hk : v*(k-2)≤u*(k-1) := by simpa [k] using hbal
    have bound := pair_step huv (by dsimp [k]; omega : 4≤k) hk
    refine ⟨min a b,max a b,min_le_max,?_,?_⟩
    · rw [min_mul_max]
      change 4*(u*(k+1)*(v*k))=(j+9).factorial
      rw [Nat.factorial_succ,Nat.factorial_succ,←hprod]
      dsimp [k]
      ring
    · exact bound
  have hj := Nat.twoStepInduction h0 h1 hnext (n-7)
  obtain ⟨u,v,hv,hf,hb⟩ := hj
  refine ⟨u,v,hv,?_,?_⟩
  · simpa [show n-7+7=n by omega] using hf
  · simpa [show n-7+6=n-1 by omega,show n-7+7=n by omega] using hb

/-- A positive square offset exists at the stated effective relative distance.
This integer inequality is equivalent to t ≤ sqrt(n!)/(2 sqrt(n(n-1))). -/
theorem explicit_offset_bound {n : ℕ} (hn : 7≤n) :
    ∃ t m : ℕ, 0<t ∧ n.factorial+t^2=m^2 ∧ 4*n*(n-1)*t^2≤n.factorial := by
  obtain ⟨u,v,huv,hF,hr⟩ := factorial_pair hn
  let t := v-u
  have hv : v=u+t := by dsimp [t]; omega
  have hstep : t*(n-1) ≤ u := by
    obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n≠0)
    rw [hj,Nat.succ_sub_one,hv] at hr
    rw [hj,Nat.succ_sub_one]
    nlinarith only [hr]
  have hstep' : t*n≤v := by
    obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n≠0)
    rw [hj,Nat.succ_sub_one] at hstep
    rw [hv,hj]
    nlinarith only [hstep]
  have hsq : n.factorial+t^2=(u+v)^2 := by rw [←hF,hv]; ring
  have hpos : 0<t := by
    by_contra! hz
    have he : n.factorial=(u+v)^2 := by simpa [show t=0 by omega] using hsq
    obtain ⟨p,hp,hlo,hhi⟩ := Nat.exists_prime_lt_and_le_two_mul (n/2) (by omega)
    have hval := Brocard.factorial_valuation_one_upper_half (n:=n) hp (by omega) (by omega)
    rw [he,Nat.factorization_pow,Finsupp.smul_apply] at hval
    change 2*((u+v).factorization p)=1 at hval
    omega
  refine ⟨t,u+v,hpos,hsq,?_⟩
  rw [←hF]
  nlinarith only [Nat.mul_le_mul hstep hstep']

end Brocard.DivisorGap
