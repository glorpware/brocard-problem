import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.PellStrongDivisibility
import Brocard.Arithmetic.PellDouble

/-!
Claim A9.10: write n! = DY² with D squarefree, and suppose (m, Y) is the first or second
power of the fundamental solution of x² − Dy² = 1. If also n! = s²(x² − 1) with s ≥ 1 and
x ≥ 2, then s = 1 or s·x = m + 1.
-/

namespace Brocard.Packing

open Pell

/-- The additional cofactor at a doubled point reaches the next square exactly. -/
theorem next_square_at_double {D : ℤ} (u : Pell.Solution₁ D) :
    (2*u.x)*u.x = (u^2).x+1 ∧ (u^2).y=(2*u.x)*u.y := by
  constructor
  · rw [Brocard.pell_double_upper]
    ring
  · rw [pow_two,Pell.Solution₁.y_mul]
    ring

/-- A square dividing a squarefree number times a square divides the square part. -/
theorem square_cofactor_divides {s D Y : ℕ} (hd : D ≠ 0) (hy : Y ≠ 0) (hs : s ≠ 0)
    (hfree : Squarefree D) (h : s^2 ∣ D*Y^2) : s ∣ Y := by
  apply (Nat.factorization_le_iff_dvd hs hy).mp
  intro p
  have h1 := (Nat.factorization_le_iff_dvd (pow_ne_zero 2 hs)
    (mul_ne_zero hd (pow_ne_zero 2 hy))).mpr h p
  have h2 := (Nat.squarefree_iff_factorization_le_one hd).mp hfree p
  simp [Nat.factorization_mul hd (pow_ne_zero 2 hy),Nat.factorization_pow,two_mul] at h1
  omega

/-- Exact classification of secondary square cofactors when the Brown point
is fundamental or doubled. Mathlib supplies the positive Pell power parametrization. -/
theorem cofactor_next_square {D : ℤ} (u v : Pell.Solution₁ D) (hu : Pell.IsFundamental u)
    (hx : 0 < v.x) (hy : 0 < v.y) (s : ℤ) {k : ℕ} (hk : k = 1 ∨ k = 2)
    (hs : (u^k).y = s*v.y) :
    s=1 ∨ (s=2*v.x ∧ s*v.x=(u^k).x+1) := by
  obtain ⟨j,rfl⟩ := hu.eq_pow_of_nonneg hx hy.le
  have hj : 0 < j := by
    by_contra! h
    have hj0 : j=0 := by omega
    simp [hj0] at hy
  have hd : (u^j).y ∣ (u^k).y := ⟨s,by rw [hs,mul_comm]⟩
  have hdj := (coordinate_dvd_iff u hu hj).mp hd
  by_cases heq : j=k
  · subst k
    left
    exact (mul_right_cancel₀ hy.ne' (show s*(u^j).y=1*(u^j).y by simpa using hs.symm))
  · have hkpos : 0 < k := by omega
    have hle := Nat.le_of_dvd hkpos hdj
    have hk2 : k=2 := by omega
    have hj1 : j=1 := by omega
    subst k
    subst j
    simp only [pow_one] at hs hy ⊢
    obtain ⟨hn,ht⟩ := next_square_at_double u
    have hval : s=2*u.x := mul_right_cancel₀ hy.ne' (hs.symm.trans ht)
    exact Or.inr ⟨hval,hval ▸ hn⟩

/-- The secondary-shift classification in factorial variables.  The sole
Pell-index input is that the displayed Brown point is the first or second power. -/
theorem factorial_cofactor_classification {n m D Y s x k : ℕ}
    (hs : 0 < s) (hx : 2 ≤ x) (hd : D ≠ 0) (hy : Y ≠ 0) (hfree : Squarefree D)
    (hF : n.factorial = D*Y^2) (hshift : n.factorial = s^2*(x^2-1))
    (u : Pell.Solution₁ (D:ℤ)) (hu : Pell.IsFundamental u) (hk : k=1 ∨ k=2)
    (hm : (u^k).x=(m:ℤ)) (hY : (u^k).y=(Y:ℤ)) :
    s=1 ∨ (s=2*x ∧ s*x=m+1) := by
  obtain ⟨v,hv⟩ := square_cofactor_divides hd hy hs.ne' hfree
    (show s^2 ∣ D*Y^2 from ⟨x^2-1,hF.symm.trans hshift⟩)
  have hvpos : 0 < v := by
    by_contra! hz
    have : v=0 := by omega
    simp [this] at hv
    exact hy hv
  have hprod : s^2*(D*v^2) = s^2*(x^2-1) := by
    calc
      s^2*(D*v^2) = D*Y^2 := by rw [hv];ring
      _ = _ := hF.symm.trans hshift
  have hcancel := Nat.eq_of_mul_eq_mul_left (pow_pos hs 2) hprod
  have hx2 : 1 ≤ x^2 := by nlinarith
  have he : D*v^2+1=x^2 := by omega
  have he' : (D:ℤ)*(v:ℤ)^2+1=(x:ℤ)^2 := by exact_mod_cast he
  let w : Pell.Solution₁ (D:ℤ) := Pell.Solution₁.mk x v (by linarith)
  have hwy : w.y=(v:ℤ) := rfl
  have hwx : w.x=(x:ℤ) := rfl
  have hs' : (u^k).y=(s:ℤ)*w.y := by rw [hY,hwy,hv];push_cast;rfl
  rcases cofactor_next_square u w hu (hwx ▸ (by positivity)) (hwy ▸ (by positivity)) s hk hs'
    with h | ⟨ha,hb⟩
  · left; exact_mod_cast h
  · rw [hwx] at ha hb
    rw [hm] at hb
    right; exact ⟨by exact_mod_cast ha,by exact_mod_cast hb⟩

end Brocard.Packing
