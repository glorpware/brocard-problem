import Brocard.Arithmetic.SharedDivisor
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim A6.3. The two coordinates of a Pell power are given by the
Chebyshev polynomials of the first and second kinds. Any divisor of
the exponent yields a polynomial-factorial equation at the indicated
intermediate solution.
-/

namespace Brocard

open Polynomial Polynomial.Chebyshev Pell

variable {D : ℤ} {n k d p : ℕ}

/-- The index zero case uses U at -1. -/
theorem pell_chebyshev (u : Solution₁ D) (k : ℕ) :
    (u^k).x = (T ℤ k).eval u.x ∧
    (u^k).y = u.y * (U ℤ ((k : ℤ)-1)).eval u.x := by
  induction k with
  | zero => simp
  | succ k ih =>
    have ht : T ℤ (k+1 : ℤ) =
        X * T ℤ k - (1 - X^2) * U ℤ ((k : ℤ)-1) := by
      simpa only [sub_add_cancel, show (k : ℤ)-1+2=k+1 by ring] using
        T_eq_X_mul_T_sub_pol_U ℤ ((k : ℤ)-1)
    have hu : U ℤ k = X * U ℤ ((k : ℤ)-1) + T ℤ k := by
      simpa only [sub_add_cancel] using U_eq_X_mul_U_add_T ℤ ((k : ℤ)-1)
    rw [pow_succ, Solution₁.x_mul, Solution₁.y_mul, ih.1, ih.2, Nat.cast_succ, add_sub_cancel_right,
      ht, eval_sub, eval_mul, eval_mul, eval_sub, eval_one, eval_pow, eval_X, hu,
      eval_add, eval_mul, eval_X]
    constructor
    · linear_combination - (U ℤ ((k : ℤ)-1)).eval u.x * u.prop
    · ring

theorem factorial_at_divisor (u : Solution₁ D) (h : (n.factorial : ℤ) = D*(u^k).y^2)
    (hd : d ∣ k) :
    let t := (u^(k/d)).x
    (u^k).x = (T ℤ d).eval t ∧
      (n.factorial : ℤ) = (t^2-1) * (U ℤ ((d : ℤ)-1)).eval t ^ 2 := by
  let v := u^(k/d)
  have he : u^k = v^d := by unfold v; rw [← pow_mul,Nat.div_mul_cancel hd]
  change (u^k).x = (T ℤ d).eval v.x ∧
    (n.factorial : ℤ) = (v.x^2-1) * (U ℤ ((d : ℤ)-1)).eval v.x ^ 2
  rw [h,he,(pell_chebyshev v d).1,(pell_chebyshev v d).2,← v.prop_y,mul_pow,← mul_assoc]
  exact ⟨rfl,rfl⟩

/-- A valuation-one prime has to divide the unsquared factor. -/
theorem upper_half_unsquared {t a : ℤ} (he : (n.factorial : ℤ) = (t^2-1)*a^2)
    (hp : p.Prime) (h₁ : p ≤ n) (h₂ : n < 2*p) : (p : ℤ) ∣ t^2-1 := by
  have hd : (p : ℤ) ∣ n.factorial :=
    Int.natCast_dvd_natCast.mpr (Nat.dvd_factorial hp.pos h₁)
  have hn : ¬ (p : ℤ)^2 ∣ n.factorial := by
    intro hh
    have h : p^2 ∣ n.factorial := by exact_mod_cast hh
    rw [hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _),
      factorial_valuation_one_upper_half hp h₁ h₂] at h
    omega
  rw [he] at hd hn
  have hp' := Nat.prime_iff_prime_int.mp hp
  rcases hp'.dvd_or_dvd hd with h|h
  · exact h
  exact False.elim (hn (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd (hp'.dvd_of_dvd_pow h) 2) _))

theorem chebyshev_factorial (u : Solution₁ D) (h : (n.factorial : ℤ) = D*(u^k).y^2)
    (hd : d ∣ k) :
    let t := (u^(k/d)).x
    (u^k).x = (T ℤ d).eval t ∧
    (n.factorial : ℤ) = (t^2-1) * (U ℤ ((d : ℤ)-1)).eval t ^ 2 ∧
    (∀ p : ℕ, p.Prime → p ≤ n → n < 2*p → (p : ℤ) ∣ t^2-1) ∧
    (d = 2 → (n.factorial : ℤ) = 4 * t^2 * (t^2-1)) := by
  obtain ⟨hx,he⟩ := factorial_at_divisor u h hd
  refine ⟨hx,he,fun _ => upper_half_unsquared he,?_⟩
  rintro rfl
  rw [he]
  norm_num
  ring

end Brocard
