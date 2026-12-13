import Brocard.Modular.OddPrimeSquareDepth

/-!
Claim B1.2. For every n ≥ 4, every prime at most n admits a p-adic
square root of n!+1. A square root modulo every positive modulus
supported on those primes follows without a restriction on exponents.
-/

namespace Brocard.LocalSquares

variable {p n A Q : ℕ}

/-- Combine square roots of arbitrary prime-power precision. -/
theorem square_of_prime_powers (hq : Q ≠ 0)
    (h : ∀ p : ℕ, p.Prime → p ∣ Q → ∀ k : ℕ, IsSquare (A : ZMod (p ^ k))) :
    IsSquare (A : ZMod Q) := by
  induction Q using Nat.recOnPosPrimePosCoprime with
  | prime_pow p k hp hk => exact h p hp (dvd_pow_self p hk.ne') k
  | zero => exact (hq rfl).elim
  | one => exact ⟨0, Subsingleton.elim _ _⟩
  | coprime a b ha hb hc ia ib =>
    have sa := ia (by omega) (fun p hp hd => h p hp (dvd_mul_of_dvd_left hd _))
    have sb := ib (by omega) (fun p hp hd => h p hp (dvd_mul_of_dvd_right hd _))
    obtain ⟨x, hx⟩ := sa
    obtain ⟨y, hy⟩ := sb
    let e := ZMod.chineseRemainder hc
    refine ⟨e.symm (x, y), ?_⟩
    apply e.injective
    rw [map_natCast, map_mul, e.apply_symm_apply]
    exact Prod.ext hx hy

theorem two_adic_square_of_eight_dvd (ha : 8 ∣ A) :
    IsSquare ((A + 1 : ℕ) : ℤ_[2]) := by
  apply hensel_square (x := 1)
  have he : ‖(2 : ℤ_[2])‖ = 1 / 2 := by simpa using (PadicInt.norm_p (p := 2))
  obtain ⟨b, rfl⟩ := ha
  have hc : (1 : ℤ_[2]) ^ 2 - ↑(8 * b + 1 : ℕ) = -(2 ^ 3 * (b : ℤ_[2])) := by
    push_cast; ring
  rw [hc, norm_neg, norm_mul, norm_pow, mul_one, he]
  linarith [PadicInt.norm_le_one (b : ℤ_[2])]

theorem old_prime_unit (hp : p.Prime) (hle : p ≤ n) : ¬ p ∣ n.factorial + 1 :=
  fun hd => hp.not_dvd_one ((Nat.dvd_add_right (hp.dvd_factorial.mpr hle)).mp hd)

theorem old_prime_padic_square (hn : 4 ≤ n) [hp : Fact p.Prime] (hle : p ≤ n) :
    IsSquare ((n.factorial + 1 : ℕ) : ℤ_[p]) := by
  by_cases ho : p = 2
  · subst p
    exact two_adic_square_of_eight_dvd ((by decide : 8 ∣ Nat.factorial 4).trans
      (Nat.factorial_dvd_factorial hn))
  apply lift_unit_square ho (old_prime_unit hp.out hle)
  rw [Nat.cast_add, (ZMod.natCast_eq_zero_iff _ _).mpr (hp.out.dvd_factorial.mpr hle),
    zero_add, Nat.cast_one]
  exact IsSquare.one

/-- All old primes admit compatible lifts. Combine them for every smooth modulus. -/
theorem smooth_local_squares (hn : 4 ≤ n) :
    (∀ p : ℕ, ∀ [Fact p.Prime], p ≤ n → IsSquare ((n.factorial + 1 : ℕ) : ℤ_[p])) ∧
    ∀ Q : ℕ, 0 < Q → (∀ p : ℕ, p.Prime → p ∣ Q → p ≤ n) →
      IsSquare ((n.factorial + 1 : ℕ) : ZMod Q) := by
  refine ⟨fun _ _ => old_prime_padic_square hn, fun Q hq h => square_of_prime_powers hq.ne' ?_⟩
  intro p hp hd k
  letI : Fact p.Prime := ⟨hp⟩
  exact square_at_power (old_prime_padic_square hn (h p hp hd)) k

end Brocard.LocalSquares
