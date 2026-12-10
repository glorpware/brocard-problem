import Brocard.Side.FactorialSuccessorGapTwo

/-!
Claim W1.4 — Among five consecutive factorial successors, any three at distinct
indices have gcd one. This includes the indices n, n+2 and n+4 for every n.
-/

namespace Brocard.FactorialSuccessor

/-- Eliminate the two gap-two quadratic polynomials with an integer identity. -/
private theorem dvd_four_of_quadratics {d n : ℕ}
    (h₁ : d ∣ n ^ 2 + 3 * n + 1) (h₂ : d ∣ (n + 2) ^ 2 + 3 * (n + 2) + 1) :
    d ∣ 4 := by
  have hid : (4 * n + 18) * (n ^ 2 + 3 * n + 1) + 4 =
      (4 * n + 2) * ((n + 2) ^ 2 + 3 * (n + 2) + 1) := by ring
  apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right h₁ (4 * n + 18))).mpr
  rw [hid]
  exact dvd_mul_of_dvd_right h₂ _

/-- Three successors two indices apart have no common nontrivial divisor. -/
theorem eq_one_of_dvd_three {d n : ℕ} (h₀ : d ∣ n.factorial + 1)
    (h₂ : d ∣ (n + 2).factorial + 1) (h₄ : d ∣ (n + 4).factorial + 1) : d = 1 := by
  have hquad {i : ℕ} (hi : d ∣ i.factorial + 1) (hj : d ∣ (i + 2).factorial + 1) :
      d ∣ i ^ 2 + 3 * i + 1 := by
    have hg := Nat.dvd_gcd hi hj
    rw [gcd_gap_two] at hg
    exact hg.trans (Nat.gcd_dvd_right ..)
  have hle := Nat.le_of_dvd (by decide : 0 < 4)
    (dvd_four_of_quadratics (hquad h₀ h₂) (hquad h₂ h₄))
  have hpos := Nat.pos_of_dvd_of_pos h₀ (Nat.succ_pos _)
  by_contra h
  have := index_lt_divisor (show 1 < d by omega) h₄
  omega

/-- W1.4. At every n the gcd of n!+1, (n+2)!+1 and (n+4)!+1 is one. -/
theorem gcd_gap_two_triple (n : ℕ) :
    ((n.factorial + 1).gcd ((n + 2).factorial + 1)).gcd ((n + 4).factorial + 1) = 1 := by
  have h := Nat.gcd_dvd_left ((n.factorial + 1).gcd ((n + 2).factorial + 1))
    ((n + 4).factorial + 1)
  exact eq_one_of_dvd_three (h.trans (Nat.gcd_dvd_left ..))
    (h.trans (Nat.gcd_dvd_right ..)) (Nat.gcd_dvd_right ..)

/-- Any three distinct indices of span at most four have no common
nontrivial divisor. This includes the equal successors at indices 0 and 1. -/
theorem five_term_overlap {i j k d : ℕ} (hij : i < j) (hjk : j < k) (hspan : k ≤ i + 4)
    (hi : d ∣ i.factorial + 1) (hj : d ∣ j.factorial + 1) (hk : d ∣ k.factorial + 1) :
    d = 1 := by
  by_cases hzero : i = 0
  · subst i
    have hd : d ∣ 2 := hi
    have hle := Nat.le_of_dvd (by decide : 0 < 2) hd
    have hpos := Nat.pos_of_dvd_of_pos hd (by decide : 0 < 2)
    by_contra h
    have := index_lt_divisor (show 1 < d by omega) hk
    omega
  have hadj {m : ℕ} (hm : 0 < m) (hm₀ : d ∣ m.factorial + 1)
      (hm₁ : d ∣ (m + 1).factorial + 1) : d = 1 := by
    have h := Nat.dvd_gcd hm₀ hm₁
    rw [(adjacent_coprime hm).gcd_eq_one] at h
    exact Nat.dvd_one.mp h
  by_cases h : j = i + 1
  · subst j
    exact hadj (by omega) hi hj
  by_cases h' : k = j + 1
  · subst k
    exact hadj (by omega) hj hk
  obtain rfl : j = i + 2 := by omega
  obtain rfl : k = i + 4 := by omega
  exact eq_one_of_dvd_three hi hj hk

end Brocard.FactorialSuccessor
