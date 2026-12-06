import Mathlib

/-!
Claim A9.9: for the fundamental solution u, the y-coordinate of u^i divides that of u^j
exactly when i divides j.
-/

namespace Brocard.Packing

open Pell

/-- Divisibility of the imaginary coordinate is closed under multiplication. -/
theorem mul_closed {D d : ℤ} {u v : Pell.Solution₁ D}
    (hu : d ∣ u.y) (hv : d ∣ v.y) : d ∣ (u*v).y := by
  rw [Pell.Solution₁.y_mul]
  exact dvd_add (dvd_mul_of_dvd_right hv _) (dvd_mul_of_dvd_left hu _)

/-- Every integer power preserves the congruence. -/
theorem zpow_closed {D d : ℤ} {u : Pell.Solution₁ D} (hu : d ∣ u.y) (z : ℤ) :
    d ∣ (u^z).y := by
  have base : ∀ j : ℕ, d ∣ (u^j).y := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [pow_succ]; exact mul_closed ih hu
  cases z with
  | ofNat j => simpa using base j
  | negSucc j => simpa [zpow_negSucc, Pell.Solution₁.y_inv] using base (j+1)

/-- Bézout turns a common divisor at two indices into one at their gcd. -/
theorem common_at_gcd {D d : ℤ} (u : Pell.Solution₁ D) {i j : ℕ}
    (hi : d ∣ (u^i).y) (hj : d ∣ (u^j).y) : d ∣ (u^(i.gcd j)).y := by
  have h := mul_closed (zpow_closed hi (i.gcdA j)) (zpow_closed hj (i.gcdB j))
  have he : u ^ (i.gcd j) = (u^i) ^ (i.gcdA j) * (u^j) ^ (i.gcdB j) := by
    calc
      u ^ (i.gcd j) = u ^ ((i.gcd j : ℕ) : ℤ) := by simp
      _ = _ := by rw [Nat.gcd_eq_gcd_ab,zpow_add,zpow_mul,zpow_mul]; simp
  rwa [he]

theorem divides_at_multiple {D : ℤ} (u : Pell.Solution₁ D) {i j : ℕ} (h : i ∣ j) :
    (u^i).y ∣ (u^j).y := by
  obtain ⟨k,rfl⟩ := h
  rw [pow_mul]
  simpa using zpow_closed (dvd_refl ((u^i).y)) (k : ℤ)

/-- Exact common-divisor property, without choosing signs for integer gcds. -/
theorem gcd_divisor_iff {D d : ℤ} (u : Pell.Solution₁ D) (i j : ℕ) :
    d ∣ (u^(i.gcd j)).y ↔ d ∣ (u^i).y ∧ d ∣ (u^j).y := by
  constructor
  · intro h
    exact ⟨dvd_trans h (divides_at_multiple u (Nat.gcd_dvd_left i j)),
      dvd_trans h (divides_at_multiple u (Nat.gcd_dvd_right i j))⟩
  · rintro ⟨hi,hj⟩
    exact common_at_gcd u hi hj

/-- For a fundamental positive unit and positive indices, divisibility of
second coordinates is exactly divisibility of the indices. -/
theorem coordinate_dvd_iff {D : ℤ} (u : Pell.Solution₁ D) (hu : Pell.IsFundamental u)
    {i j : ℕ} (hi : 0 < i) : (u^i).y ∣ (u^j).y ↔ i ∣ j := by
  constructor
  · intro h
    have hd := common_at_gcd u (dvd_refl ((u^i).y)) h
    have hg : 0 < i.gcd j := Nat.gcd_pos_of_pos_left j hi
    have hpos : 0 < (u^(i.gcd j)).y := by
      simpa using Pell.Solution₁.y_zpow_pos hu.x_pos hu.2.1 (show (0:ℤ)<(i.gcd j : ℕ) by exact_mod_cast hg)
    have hle := Int.le_of_dvd hpos hd
    have hg' : i ≤ i.gcd j := by
      by_contra! h'
      have hh := hu.y_strictMono (show ((i.gcd j : ℕ):ℤ)<(i:ℤ) by exact_mod_cast h')
      simp only [zpow_natCast] at hh
      omega
    have he := le_antisymm (Nat.le_of_dvd hi (Nat.gcd_dvd_left i j)) hg'
    rw [←he]
    exact Nat.gcd_dvd_right i j
  · exact divides_at_multiple u

end Brocard.Packing
