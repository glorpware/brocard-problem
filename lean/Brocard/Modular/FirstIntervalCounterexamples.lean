import Brocard.Modular.SmoothLocalSquares

/-!
Claim B3.18. For n = 12, 15, 23 the successor n!+1 is a nonsquare
even though it has square roots modulo every positive 2n-smooth modulus.
This also refutes the universal assertion in B3.16.
-/

namespace Brocard.LocalSquares

/-- Only simple roots are needed outside the single singular row. Each
bounded search checks a natural congruence, including nonvanishing. -/
private theorem short_table {n p : ℕ} (hn : n = 12 ∨ n = 15 ∨ n = 23)
    (hp : p.Prime) (hl : n < p) (hu : p ≤ 2 * n) :
    (n = 12 ∧ p = 13) ∨ (¬ p ∣ n.factorial + 1 ∧
      ∃ x : Fin p, n.factorial + 1 ≡ x.val ^ 2 [MOD p]) := by
  let q : Fin (2 * n + 1) := ⟨p, by omega⟩
  suffices ∀ r : Fin (2 * n + 1), r.val.Prime → n < r.val →
      (n = 12 ∧ r.val = 13) ∨ (¬ r.val ∣ n.factorial + 1 ∧
        ∃ x : Fin r.val, n.factorial + 1 ≡ x.val ^ 2 [MOD r.val]) from this q hp hl
  rcases hn with rfl | rfl | rfl <;> decide +kernel

/-- The nonunit row has even valuation and unit 4 modulo 13. -/
theorem first_interval_square {n p : ℕ} (hn : n = 12 ∨ n = 15 ∨ n = 23)
    (hp : p.Prime) (hl : n < p) (hu : p ≤ 2 * n) (k : ℕ) :
    IsSquare ((n.factorial + 1 : ℕ) : ZMod (p ^ k)) := by
  letI : Fact p.Prime := ⟨hp⟩
  have ho : p ≠ 2 := by omega
  rcases short_table hn hp hl hu with ⟨rfl, rfl⟩ | ⟨h0, x, hx⟩
  · apply (odd_prime_square_depth hp ho
      (by decide : (12 : ℕ).factorial + 1 = 13 ^ 2 * 2834329) (by decide)).1.mpr _ k
    have h4 := (ZMod.natCast_eq_natCast_iff' 2834329 (2 * 2) 13).mpr (by decide)
    exact ⟨even_two, ⟨(2 : ZMod 13), by simpa only [Nat.cast_mul, Nat.cast_ofNat] using h4⟩⟩
  · apply square_at_power _ k
    apply lift_unit_square ho h0
    exact (isSquare_iff_exists_sq _).mpr ⟨x.val, by
      simpa only [Nat.cast_pow] using (ZMod.natCast_eq_natCast_iff' _ _ _).mpr hx⟩

private theorem exterior_control {A p : ℕ} (hp : p.Prime)
    (hne : ¬ p ∣ A) (hf : A ^ (p / 2) % p ≠ 1 % p) : ¬ IsSquare A := by
  letI : Fact p.Prime := ⟨hp⟩
  intro hs
  have hh : IsSquare (A : ZMod p) := hs.map (Nat.castRingHom (ZMod p))
  have hz : (A : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff A p).mp hne
  apply hf
  apply (ZMod.natCast_eq_natCast_iff' _ _ p).mp
  rw [Nat.cast_pow, Nat.cast_one]
  exact (ZMod.euler_criterion _ hz).mp hh

/-- The primes 29, 37 and 59 independently reject the three successors. -/
theorem first_interval_counterexamples {n : ℕ} (hn : n = 12 ∨ n = 15 ∨ n = 23) :
    ¬ IsSquare (n.factorial + 1) ∧
    ∀ Q : ℕ, 0 < Q → (∀ p : ℕ, p.Prime → p ∣ Q → p ≤ 2 * n) →
      IsSquare ((n.factorial + 1 : ℕ) : ZMod Q) := by
  constructor
  · rcases hn with rfl | rfl | rfl
    · exact exterior_control (by decide : Nat.Prime 29) (by decide) (by decide +kernel)
    · exact exterior_control (by decide : Nat.Prime 37) (by decide) (by decide +kernel)
    · exact exterior_control (by decide : Nat.Prime 59) (by decide) (by decide +kernel)
  · intro Q hQ h
    apply square_of_prime_powers hQ.ne'
    intro p hp hd k
    rcases le_or_gt p n with hle | hlt
    · letI : Fact p.Prime := ⟨hp⟩
      exact square_at_power (old_prime_padic_square (by omega : 4 ≤ n) hle) k
    exact first_interval_square hn hp hlt (h p hp hd) k

end Brocard.LocalSquares
