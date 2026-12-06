import Mathlib

/-!
Claim A10.2: for an integer u ≥ 1, a shift c = u² ± 1 and n ≥ 12u, the congruence (w² −
c)² − 1 ≡ n! has a solution modulo every power of every prime p ≤ n.
-/

namespace Brocard.RootShift

/-- Integer lifting for a perturbation of multiplication by a sign.
Works over powers of any integer M, prime or composite. -/
theorem polynomial_lift (M d C : ℤ) (hd : d^2 = 1) (R : Polynomial ℤ) (k : ℕ) :
    ∃ z : ℤ, M^k ∣ d*z+M*R.eval z-C := by
  induction k with
  | zero => exact ⟨0,by simp⟩
  | succ k ih =>
    obtain ⟨z,hz⟩ := ih
    let w := d*(C-M*R.eval z)
    have hw : w-z = -d*(d*z+M*R.eval z-C) := by
      dsimp [w]
      linear_combination z*hd
    have hwz : M^k ∣ w-z := hw ▸ dvd_mul_of_dvd_right hz _
    have hdiff := hwz.trans (Polynomial.sub_dvd_eval_sub w z R)
    obtain ⟨t,ht⟩ := hdiff
    refine ⟨w,t,?_⟩
    dsimp [w] at ht ⊢
    rw [pow_succ]
    linear_combination M*ht + (C-M*R.eval z)*hd

/-- The nonsingular rational branch survives at every power of M
when (4u)^2 M divides the factorial. This includes the primes dividing 4u. -/
theorem simple_branch_lifts (c u F M : ℤ) (h : (u^2-c)^2=1)
    (hdiv : (4*u)^2*M ∣ F) (k : ℕ) :
    ∃ w : ℤ, M^k ∣ (w^2-c)^2-1-F := by
  let d := u^2-c
  let B := 4*u
  let R : Polynomial ℤ := Polynomial.C (2*d+4*u^2)*Polynomial.X^2 +
    Polynomial.C (4*u*B*M)*Polynomial.X^3+Polynomial.C (B^2*M^2)*Polynomial.X^4
  obtain ⟨C,hC⟩ := hdiv
  obtain ⟨z,t,ht⟩ := polynomial_lift M d C h R k
  refine ⟨u+B*M*z,(B^2*M)*t,?_⟩
  simp only [R, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_pow, Polynomial.eval_X] at ht
  dsimp [d,B] at ht hC ⊢
  linear_combination (4*u)^2*M*ht + h - hC

/-- A factorial supplies the divisibility needed to lift even at bad primes. -/
theorem factorial_lift_budget {p n B : ℕ} (hp : p.Prime) (hB : 0<B)
    (hsize : 3*B ≤ n) (hp_le : p ≤ n) : B^2*p ∣ n.factorial := by
  have hb := Nat.dvd_factorial hB (le_refl B)
  have h2 : B^2 ∣ (B+B).factorial := by
    rw [pow_two]
    exact (Nat.mul_dvd_mul hb hb).trans (Nat.factorial_mul_factorial_dvd_factorial_add B B)
  by_cases hpb : p ≤ B
  · have hpB := Nat.dvd_factorial hp.pos hpb
    exact ((Nat.mul_dvd_mul h2 hpB).trans (Nat.factorial_mul_factorial_dvd_factorial_add _ _)).trans
      (Nat.factorial_dvd_factorial (by omega))
  · have hn : ¬ p ∣ B := fun e => hpb (Nat.le_of_dvd hB e)
    have hcop := (hp.coprime_iff_not_dvd.mpr hn).symm.pow_left 2
    exact hcop.mul_dvd_of_dvd_of_dvd (h2.trans (Nat.factorial_dvd_factorial (by omega)))
      (Nat.dvd_factorial hp.pos hp_le)

/-- Every factorial prime to every positive power permits an exceptional
shift once n>=12u. The finite obstruction does not extend to these shifts. -/
theorem factorial_simple_branch {n p u : ℕ} (hu : 0<u) (hsize : 12*u ≤ n)
    (hp : p.Prime) (hn : p ≤ n) (c : ℤ) (hc : ((u:ℤ)^2-c)^2=1) (k : ℕ) :
    ∃ w : ℤ, (p:ℤ)^k ∣ (w^2-c)^2-1-n.factorial := by
  have hb := factorial_lift_budget (B := 4*u) hp (by omega) (by omega) hn
  have hb' : (4*(u:ℤ))^2*(p:ℤ) ∣ (n.factorial:ℤ) := by exact_mod_cast hb
  exact simple_branch_lifts c (u:ℤ) (n.factorial:ℤ) (p:ℤ) hc hb' k

end Brocard.RootShift
