import Mathlib
import Brocard.Arithmetic.WeightedPrefixStep

/-!
Claim A8.42: let w(i)≥0, m≥1 and α,β≥0. Write P(j)=sum_{0≤i≤j} w(i), with P(j)≤αj+β√j for
all j≥m. Then for any integer n≥m,

    sum_{m<i≤n} w(i)/i ≤ α(1+log n−log m)+2β/√m.
-/

namespace Brocard.OddCapacity

theorem weighted_tail_bound (w : ℕ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (m k : ℕ) (hm : 0 < m) (α β : ℝ) (ha : 0 ≤ α) (hb : 0 ≤ β)
    (hθ : ∀ j : ℕ, m ≤ j →
      (∑ i ∈ Finset.range (j + 1), w i) ≤ α * (j : ℝ) + β * Real.sqrt (j : ℝ)) :
    (∑ i ∈ Finset.range k, w (m + i + 1) / (↑(m + i + 1) : ℝ)) ≤
      α * (1 + Real.log (↑(m + k) : ℝ) - Real.log (m : ℝ)) +
        2 * β / Real.sqrt (m : ℝ) := by
  let P (j : ℕ) := ∑ i ∈ Finset.range (j + 1), w i
  let T (j : ℕ) := ∑ i ∈ Finset.range j, w (m + i + 1) / (↑(m + i + 1) : ℝ)
  let R (j : ℕ) : ℝ := ↑(m + j)
  have hR (j : ℕ) : 0 < R j := by
    dsimp [R]
    exact_mod_cast (show 0 < m + j by omega)
  have hP0 (j : ℕ) : 0 ≤ P j := Finset.sum_nonneg (fun i _ => hw i)
  have hpot (j : ℕ) : T j - P (m + j) / R j ≤
      α * (Real.log (R j) - Real.log (m : ℝ)) +
      2 * β * (1 / Real.sqrt (m : ℝ) - 1 / Real.sqrt (R j)) := by
    induction j with
    | zero =>
      have h := div_nonneg (hP0 m) (show 0 ≤ (m : ℝ) by positivity)
      simp [T, R]
      exact h
    | succ j ih =>
      have ht : T (j + 1) = T j + w (m + j + 1) / R (j + 1) := by
        dsimp [T, R]
        rw [Finset.sum_range_succ, Nat.add_assoc]
      have hp : P (m + (j + 1)) = P (m + j) + w (m + j + 1) := by
        dsimp [P]
        rw [show m + (j + 1) + 1 = (m + j + 1) + 1 by omega, Finset.sum_range_succ]
      have hr : R (j + 1) = R j + 1 := by
        dsimp [R]
        push_cast
        ring
      have hθ' : P (m + j) ≤ α * R j + β * Real.sqrt (R j) :=
        hθ (m + j) (by omega)
      have hs := weighted_prefix_step (hR j) ha hb hθ'
      have hid : T (j + 1) - P (m + (j + 1)) / R (j + 1) =
          (T j - P (m + j) / R j) +
            (P (m + j) / R j - P (m + j) / (R j + 1)) := by
        rw [ht, hp, hr, add_div]
        ring
      change T (j + 1) - P (m + (j + 1)) / R (j + 1) ≤ _
      rw [hid, hr]
      linarith only [ih, hs]
  have hθ' : P (m + k) ≤ α * R k + β * Real.sqrt (R k) :=
    hθ (m + k) (by omega)
  have hsr : 0 < Real.sqrt (R k) := Real.sqrt_pos.2 (hR k)
  have hpdiv : P (m + k) / R k ≤ α + β / Real.sqrt (R k) := by
    apply (div_le_iff₀ (hR k)).mpr
    have he : (α + β / Real.sqrt (R k)) * R k =
        α * R k + β * Real.sqrt (R k) := by
      field_simp [hsr.ne']; nlinarith [Real.sq_sqrt (hR k).le]
    rw [he]
    exact hθ'
  have hβ : 0 ≤ β / Real.sqrt (R k) := div_nonneg hb hsr.le
  have hh := hpot k
  change T k ≤ _
  change T k ≤ α * (1 + Real.log (R k) - Real.log (m : ℝ)) +
    2 * β / Real.sqrt (m : ℝ)
  have hdiv1 : 2 * β / Real.sqrt (m : ℝ) = 2 * β * (1 / Real.sqrt (m : ℝ)) := by ring
  have hdiv2 : β / Real.sqrt (R k) = β * (1 / Real.sqrt (R k)) := by ring
  rw [hdiv1]
  rw [hdiv2] at hpdiv hβ
  linarith [hh, hpdiv, hβ]

end Brocard.OddCapacity
