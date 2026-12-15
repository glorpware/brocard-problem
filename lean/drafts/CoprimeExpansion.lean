import Mathlib

/-!
Claim E3.111. Once the coefficient weights are separated, the
coprime double sum is a sum over common multiple conditions, each
term a product of two single sums with a Möbius coefficient.

Uncompiled draft. The index set and the coefficients are arbitrary.
No multiplicativity at noncoprime pairs is assumed.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Finset ArithmeticFunction

private lemma moebius_sum (g : ℕ) : (∑ c ∈ g.divisors, (μ c : ℂ)) =
    if g = 1 then 1 else 0 := by
  have h : (∑ c ∈ g.divisors, μ c) = if g = 1 then 1 else 0 := by
    rw [← coe_mul_zeta_apply, moebius_mul_coe_zeta, one_apply]
  rw [← Int.cast_sum, h]
  split <;> simp

private lemma common_symbol (u v : ℕ) (hu : u ≠ 0) (D : Finset ℕ)
    (hd : u.divisors ⊆ D) (a b : ℂ) :
    (if Nat.gcd u v = 1 then a * b else 0) =
      ∑ c ∈ D, (μ c : ℂ) * ((if c ∣ u then a else 0) * (if c ∣ v then b else 0)) := by
  have he : D.filter (fun c => c ∣ Nat.gcd u v) = (Nat.gcd u v).divisors := by
    ext c
    rw [mem_filter, Nat.mem_divisors]
    exact ⟨fun h => ⟨h.2, Nat.gcd_ne_zero_left hu⟩,
      fun h => ⟨hd (Nat.mem_divisors.mpr ⟨dvd_trans h.1 (Nat.gcd_dvd_left _ _), hu⟩), h.1⟩⟩
  calc
    _ = (∑ c ∈ (Nat.gcd u v).divisors, (μ c : ℂ)) * (a * b) := by
      rw [moebius_sum]
      split <;> simp
    _ = _ := by
      rw [← he, sum_mul, sum_filter]
      apply sum_congr rfl
      intro c _
      by_cases hx : c ∣ u <;> by_cases hy : c ∣ v <;>
        simp [Nat.dvd_gcd_iff, hx, hy]

theorem coprime_expansion (S D : Finset ℕ) (a b : ℕ → ℂ)
    (hu : ∀ u ∈ S, u ≠ 0) (hd : ∀ u ∈ S, u.divisors ⊆ D) :
    (∑ u ∈ S, ∑ v ∈ S, if Nat.gcd u v = 1 then a u * b v else 0) =
      ∑ c ∈ D, (μ c : ℂ) * ((∑ u ∈ S, if c ∣ u then a u else 0) *
        (∑ v ∈ S, if c ∣ v then b v else 0)) := by
  let f := fun c u v => (μ c : ℂ) *
    ((if c ∣ u then a u else 0) * (if c ∣ v then b v else 0))
  calc
    _ = ∑ u ∈ S, ∑ v ∈ S, ∑ c ∈ D, f c u v :=
      sum_congr rfl fun u h => sum_congr rfl fun v _ =>
        common_symbol u v (hu u h) D (hd u h) (a u) (b v)
    _ = ∑ u ∈ S, ∑ c ∈ D, ∑ v ∈ S, f c u v :=
      sum_congr rfl fun _ _ => sum_comm
    _ = _ := by
      rw [sum_comm]
      simp only [Finset.sum_mul_sum]
      simp only [f, Finset.mul_sum]

end Brocard.Draft.QuadraticSieve
