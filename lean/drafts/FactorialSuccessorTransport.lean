import Brocard.Side.FactorialSuccessorTriple

/-!
Claim W1.6. The gcd of $F_i,F_j,F_k$ is one for $0\le i<j<k\le i+5$.

# Six-term overlap for factorial successors

Standalone proof draft, 2026-12-14. Not compiled or audited: the user
explicitly requested source additions without compilation.

This extends the five-term overlap theorem W1.4 to six consecutive
factorial successors. The new nonadjacent gap patterns are (2, 3) and
(3, 2). Explicit polynomial identities force every common divisor to
divide 11 or 101, respectively; the factorial-successor divisor bound
then leaves only the indices 2 or 18, which fail directly.

These are unconditional algebraic deductions. No abc or announced
external hypothesis is used. This file is deliberately separate from
the generated library imports and claim-verification records.
-/

set_option autoImplicit false

namespace Brocard.FactorialSuccessorTransportDraft

open Brocard.FactorialSuccessor

/-- Three factorial steps give the exact cubic tail polynomial. -/
theorem gcd_gap_three (i : ℕ) :
    (i.factorial + 1).gcd ((i + 3).factorial + 1) =
      (i.factorial + 1).gcd (i ^ 3 + 6 * i ^ 2 + 11 * i + 5) := by
  rw [gcd_eq_tail (by omega : i ≤ i + 3)]
  have hprod : (i + 3).factorial =
      ((i + 3) * (i + 2) * (i + 1)) * i.factorial := by
    rw [Nat.factorial_succ (i + 2), Nat.factorial_succ (i + 1),
      Nat.factorial_succ i]
    ring
  rw [hprod, Nat.mul_div_cancel _ (Nat.factorial_pos i)]
  congr 1
  have h : (i + 3) * (i + 2) * (i + 1) =
      (i ^ 3 + 6 * i ^ 2 + 11 * i + 5) + 1 := by ring
  omega

/-- A divisor of the first successor recurs after three steps exactly
when it divides the cubic tail polynomial. -/
theorem dvd_gap_three_iff {d i : ℕ} (hi : d ∣ i.factorial + 1) :
    d ∣ (i + 3).factorial + 1 ↔ d ∣ i ^ 3 + 6 * i ^ 2 + 11 * i + 5 := by
  simpa [Nat.dvd_gcd_iff, hi] using
    (congrArg (d ∣ ·) (gcd_gap_three i)).to_iff

private theorem dvd_quadratic_of_gap_two {d i : ℕ}
    (hi : d ∣ i.factorial + 1) (hj : d ∣ (i + 2).factorial + 1) :
    d ∣ i ^ 2 + 3 * i + 1 := by
  have hg := Nat.dvd_gcd hi hj
  rw [gcd_gap_two] at hg
  exact hg.trans (Nat.gcd_dvd_right ..)

/-- For gaps two and three, polynomial elimination leaves only the
prime 11 as a possible common factor, and fixes a linear residue. -/
theorem obstruction_gaps_two_three {d n : ℕ}
    (h₀ : d ∣ n.factorial + 1) (h₂ : d ∣ (n + 2).factorial + 1)
    (h₅ : d ∣ (n + 5).factorial + 1) :
    d ∣ 11 ∧ d ∣ 19 * n + 50 := by
  have hquad := dvd_quadratic_of_gap_two h₀ h₂
  have hcubic : d ∣ (n + 2) ^ 3 + 6 * (n + 2) ^ 2 + 11 * (n + 2) + 5 :=
    (dvd_gap_three_iff h₂).mp (by simpa [Nat.add_assoc] using h₅)
  have hlin : d ∣ 19 * n + 50 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hquad (n + 9))).mpr
    have hid : (n + 9) * (n ^ 2 + 3 * n + 1) + (19 * n + 50) =
        (n + 2) ^ 3 + 6 * (n + 2) ^ 2 + 11 * (n + 2) + 5 := by ring
    rw [hid]
    exact hcubic
  refine ⟨?_, hlin⟩
  apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hlin (19 * n + 7))).mpr
  have hid : (19 * n + 7) * (19 * n + 50) + 11 =
      361 * (n ^ 2 + 3 * n + 1) := by ring
  rw [hid]
  exact dvd_mul_of_dvd_right hquad 361

/-- For gaps three and two, the corresponding constant is 101. -/
theorem obstruction_gaps_three_two {d n : ℕ}
    (h₀ : d ∣ n.factorial + 1) (h₃ : d ∣ (n + 3).factorial + 1)
    (h₅ : d ∣ (n + 5).factorial + 1) :
    d ∣ 101 ∧ d ∣ 19 * n + 62 := by
  have hcubic := (dvd_gap_three_iff h₀).mp h₃
  have hquad : d ∣ n ^ 2 + 9 * n + 19 := by
    have h := dvd_quadratic_of_gap_two h₃
      (by simpa [Nat.add_assoc] using h₅)
    have hid : (n + 3) ^ 2 + 3 * (n + 3) + 1 = n ^ 2 + 9 * n + 19 := by ring
    rw [hid] at h
    exact h
  have hlin : d ∣ 19 * n + 62 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hquad n)).mpr
    have hid : n * (n ^ 2 + 9 * n + 19) + (19 * n + 62) =
        (n ^ 3 + 6 * n ^ 2 + 11 * n + 5) + 3 * (n ^ 2 + 9 * n + 19) := by ring
    rw [hid]
    exact dvd_add hcubic (dvd_mul_of_dvd_right hquad 3)
  refine ⟨?_, hlin⟩
  apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hlin (19 * n + 109))).mpr
  have hid : (19 * n + 109) * (19 * n + 62) + 101 =
      361 * (n ^ 2 + 9 * n + 19) := by ring
  rw [hid]
  exact dvd_mul_of_dvd_right hquad 361

/-- Three successors with successive gaps two and three have gcd one. -/
theorem eq_one_of_dvd_gaps_two_three {d n : ℕ}
    (h₀ : d ∣ n.factorial + 1) (h₂ : d ∣ (n + 2).factorial + 1)
    (h₅ : d ∣ (n + 5).factorial + 1) : d = 1 := by
  obtain ⟨hd, hlin⟩ := obstruction_gaps_two_three h₀ h₂ h₅
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 11)).mp hd with hd | hd
  · exact hd
  · subst d
    have hbound : n + 5 < 11 := index_lt_divisor (by norm_num) h₅
    have hsmall : 11 ∣ n + 9 := by
      apply (Nat.dvd_add_iff_right (dvd_mul_right 11 (12 * n + 31))).mpr
      have hid : 11 * (12 * n + 31) + (n + 9) = 7 * (19 * n + 50) := by ring
      rw [hid]
      exact dvd_mul_of_dvd_right hlin 7
    obtain ⟨q, hq⟩ := hsmall
    have hn : n = 2 := by omega
    subst n
    norm_num [Nat.factorial] at h₀

/-- Three successors with successive gaps three and two have gcd one. -/
theorem eq_one_of_dvd_gaps_three_two {d n : ℕ}
    (h₀ : d ∣ n.factorial + 1) (h₃ : d ∣ (n + 3).factorial + 1)
    (h₅ : d ∣ (n + 5).factorial + 1) : d = 1 := by
  obtain ⟨hd, hlin⟩ := obstruction_gaps_three_two h₀ h₃ h₅
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 101)).mp hd with hd | hd
  · exact hd
  · subst d
    have hbound : n + 5 < 101 := index_lt_divisor (by norm_num) h₅
    have hsmall : 101 ∣ n + 83 := by
      apply (Nat.dvd_add_iff_right (dvd_mul_right 101 (3 * n + 9))).mpr
      have hid : 101 * (3 * n + 9) + (n + 83) = 16 * (19 * n + 62) := by ring
      rw [hid]
      exact dvd_mul_of_dvd_right hlin 16
    obtain ⟨q, hq⟩ := hsmall
    have hn : n = 18 := by omega
    subst n
    norm_num [Nat.factorial] at h₀

/-- Any three distinct indices among six consecutive factorial
successors have no common nontrivial divisor, including index zero. -/
theorem six_term_overlap {i j k d : ℕ} (hij : i < j) (hjk : j < k)
    (hspan : k ≤ i + 5) (hi : d ∣ i.factorial + 1)
    (hj : d ∣ j.factorial + 1) (hk : d ∣ k.factorial + 1) : d = 1 := by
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
  by_cases htwo : j = i + 2
  · subst j
    by_cases hfour : k = i + 4
    · subst k
      exact eq_one_of_dvd_three hi hj hk
    · have hfive : k = i + 5 := by omega
      subst k
      exact eq_one_of_dvd_gaps_two_three hi hj hk
  · have hthree : j = i + 3 := by omega
    subst j
    have hfive : k = i + 5 := by omega
    subst k
    exact eq_one_of_dvd_gaps_three_two hi hj hk

/-- The same six-term result in the direct gcd form. -/
theorem six_term_gcd_eq_one {i j k : ℕ} (hij : i < j) (hjk : j < k)
    (hspan : k ≤ i + 5) :
    ((i.factorial + 1).gcd (j.factorial + 1)).gcd (k.factorial + 1) = 1 := by
  have h := Nat.gcd_dvd_left ((i.factorial + 1).gcd (j.factorial + 1))
    (k.factorial + 1)
  exact six_term_overlap hij hjk hspan (h.trans (Nat.gcd_dvd_left ..))
    (h.trans (Nat.gcd_dvd_right ..)) (Nat.gcd_dvd_right ..)

end Brocard.FactorialSuccessorTransportDraft
