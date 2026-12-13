import Brocard.Analytic.SignCutBound

/-!
Claim C5.41. For total weight M, aligned weight W and off-diagonal
ceiling E < W, the best possible universal integer cap is the larger of
one and twice the integer part of (M−E)/(2(W−E)). The free choice of the
other columns is essential to attain the cap.
-/

namespace Brocard.Analytic

open Finset

/-- The parity-sensitive upper bound when the remaining column weights are free. -/
noncomputable def packingCap (M W E : ℝ) : ℕ :=
  max 1 (2 * ⌊(M - E) / (2 * (W - E))⌋₊)

namespace SignPacking

/-- The floor inequality as well as the real and integer caps. -/
theorem sharp_bound {ι π : Type*} {rows : Finset ι} {coords fixed : Finset π}
    {sign : ι → π → ℝ} {weight : π → ℝ} {E : ℝ} (h : SignPacking rows coords fixed sign weight E)
    (hgap : E < ∑ p ∈ fixed, weight p) :
    let M := ∑ p ∈ coords, weight p
    let W := ∑ p ∈ fixed, weight p
    let K : ℝ := rows.card
    K * (K - 1) * (M - E) ≤ 4 * ((rows.card ^ 2 / 4 : ℕ) : ℝ) * (M - W) ∧
      K ≤ (M - E) / (W - E) ∧ rows.card ≤ packingCap M W E := by
  intro M W K
  obtain ⟨hb, ho, hc⟩ := h.cut_bound hgap
  refine ⟨hc, hb, ?_⟩
  have hd : 0 < W - E := sub_pos.mpr hgap
  have hpos : 0 < 2 * (W - E) := by positivity
  by_cases hk : rows.card ≤ 1
  · exact hk.trans (le_max_left _ _)
  apply le_trans _ (le_max_right 1 _)
  have heven : ∃ r : ℕ, rows.card ≤ 2 * r ∧ 2 * (r : ℝ) * (W - E) ≤ M - E := by
    obtain ⟨r, hr | hr⟩ := Nat.even_or_odd' rows.card
    · refine ⟨r, hr.le, ?_⟩
      have hh := (le_div_iff₀ hd).mp hb
      rw [hr] at hh
      push_cast at hh
      exact hh
    · have hh := (le_div_iff₀ hd).mp (ho ⟨r, hr⟩ (by omega))
      change (rows.card : ℝ) * (W - E) ≤ M - W at hh
      rw [hr] at hh
      push_cast at hh
      refine ⟨r + 1, by omega, ?_⟩
      push_cast
      linarith only [hh]
  obtain ⟨r, hr, hfit⟩ := heven
  apply hr.trans
  apply Nat.mul_le_mul_left
  apply Nat.le_floor
  apply (le_div_iff₀ hpos).mpr
  linarith only [hfit]

end SignPacking

/-- Permuting a balanced sign column makes every off-diagonal entry
in a given row equal. Its row sum vanishes, fixing this entry exactly. -/
private theorem balanced_correlation {ι : Type} [Fintype ι] [DecidableEq ι]
    (s : ι → ℝ) (hu : ∀ i, s i ^ 2 = 1) (hz : ∑ i, s i = 0)
    (i j : ι) (hne : i ≠ j) :
    ((Fintype.card ι : ℝ) - 1) * (∑ e : Equiv.Perm ι, s (e i) * s (e j)) =
      -(Fintype.card (Equiv.Perm ι) : ℝ) := by
  let c (k : ι) := ∑ e : Equiv.Perm ι, s (e i) * s (e k)
  have heq (k : ι) (hk : i ≠ k) : c k = c j := by
    apply Fintype.sum_equiv (Equiv.mulRight (Equiv.swap j k))
    intro e
    change s (e i) * s (e k) = s (e (Equiv.swap j k i)) * s (e (Equiv.swap j k j))
    rw [Equiv.swap_apply_of_ne_of_ne hne hk, Equiv.swap_apply_left]
  have hdiag : c i = Fintype.card (Equiv.Perm ι) := by
    simp [c, ← pow_two, hu]
  have hsum : ∑ k, c k = 0 := by
    unfold c
    rw [sum_comm]
    apply sum_eq_zero
    intro e _
    rw [← mul_sum, Equiv.sum_comp e s, hz, mul_zero]
  have htotal : ∑ k, c k =
      (Fintype.card ι : ℝ) * c j + (c i - c j) := by
    calc
      _ = ∑ k : ι, (c j + if i = k then c i - c j else 0) := by
        apply sum_congr rfl
        intro k _
        by_cases hk : i = k
        · subst k
          simp
        · simp [heq k hk, hk]
      _ = _ := by simp [sum_add_distrib]
  change ((Fintype.card ι : ℝ) - 1) * c j = _
  linarith only [hsum, htotal, hdiag]

/-- With freely chosen dimension and weights, the universal bound is attained.
All permutations are allowed to repeat the same column, keeping the weights equal. -/
theorem packing_cap_attained {M W E : ℝ} (hw : 0 ≤ W) (hm : W ≤ M) (hg : E < W) :
    ∃ (ι π : Type) (rows : Finset ι) (coords : Finset π) (p₀ : π) (sign : ι → π → ℝ)
      (weight : π → ℝ), SignPacking rows coords {p₀} sign weight E ∧
        rows.card = packingCap M W E ∧ weight p₀ = W ∧ ∑ p ∈ coords, weight p = M := by
  classical
  let r := ⌊(M - E) / (2 * (W - E))⌋₊
  by_cases hr : r = 0
  · have hcap : packingCap M W E = 1 := by unfold packingCap; change max 1 (2 * r) = 1; simp [hr]
    refine ⟨Unit, Bool, univ, univ, true, fun _ _ => 1,
      fun p => if p then W else M - W, ?_, by simp [hcap], rfl, ?_⟩
    · refine ⟨subset_univ _, ?_, by simp, by simp, ?_⟩
      · intro p _
        cases p <;> simp [hw, sub_nonneg.mpr hm]
      · intro i _ j _ hij
        exact (hij (Subsingleton.elim i j)).elim
    · simp
  have hr' : 1 ≤ r := Nat.one_le_iff_ne_zero.mpr hr
  let ι := Bool × Fin r
  let s (i : ι) : ℝ := if i.1 then 1 else -1
  have hunit (i : ι) : s i ^ 2 = 1 := by simp [s]
  have hzero : ∑ i, s i = 0 := by
    change (∑ i : Bool × Fin r, if i.1 then (1 : ℝ) else -1) = 0
    simp [Fintype.sum_prod_type]
  let d : ℝ := Fintype.card (Equiv.Perm ι)
  have dp : 0 < d := by unfold d; positivity
  let weight : Option (Equiv.Perm ι) → ℝ
    | none => W
    | some _ => (M - W) / d
  let sign (i : ι) : Option (Equiv.Perm ι) → ℝ
    | none => 1
    | some e => s (e i)
  have hsize : Fintype.card ι = 2 * r := by simp [ι]
  have hK : 1 < (Fintype.card ι : ℝ) := by exact_mod_cast (show 1 < Fintype.card ι by omega)
  have hfit : (Fintype.card ι : ℝ) * (W - E) ≤ M - E := by
    have hg' := sub_pos.mpr hg
    have hf : (r : ℝ) * (2 * (W - E)) ≤ M - E :=
      (le_div_iff₀ (by positivity : 0 < 2 * (W - E))).mp
        (Nat.floor_le (div_nonneg (sub_nonneg.mpr (hg.le.trans hm)) (by positivity)))
    rw [hsize]
    push_cast
    linarith only [hf]
  refine ⟨ι, Option (Equiv.Perm ι), univ, univ, none, sign, weight, ?_, ?_, rfl, ?_⟩
  · refine ⟨subset_univ _, ?_, ?_, ?_, ?_⟩
    · intro p _
      cases p
      · exact hw
      · exact div_nonneg (sub_nonneg.mpr hm) dp.le
    · intro i _ p _
      cases p
      · norm_num [sign]
      · exact hunit _
    · intro i _ j _ p hp
      rw [mem_singleton.mp hp]
    · intro i _ j _ hij
      have hc := balanced_correlation s hunit hzero i j hij
      rw [Fintype.sum_option]
      change W * (1 * 1) + (∑ e : Equiv.Perm ι, (M - W) / d * (s (e i) * s (e j))) ≤ E
      rw [← mul_sum]
      apply (mul_le_mul_iff_right₀ (sub_pos.mpr hK)).mp
      rw [one_mul, mul_one, mul_add, mul_left_comm _ ((M - W) / d) _, hc]
      change _ + (M - W) / d * -d ≤ _
      rw [mul_neg, div_mul_cancel₀ _ dp.ne']
      linarith only [hfit]
  · rw [card_univ, hsize]
    exact (max_eq_right (by omega : 1 ≤ 2 * r)).symm
  · rw [Fintype.sum_option]
    change W + (∑ _e : Equiv.Perm ι, (M - W) / d) = M
    rw [sum_const, nsmul_eq_mul, card_univ]
    change W + d * ((M - W) / d) = M
    rw [mul_div_cancel₀ _ dp.ne']
    ring

end Brocard.Analytic
