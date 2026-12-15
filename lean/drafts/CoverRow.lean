import drafts.CoverCorners

/-!
Claim B8.141. In the small-center case, one row of signed weights
rules out at most two vertices at the threshold given by the sum
of the weight bounds minus a common lower bound for those bounds.

Uncompiled draft. Use the smallest of the free weights for m.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {ι : Type*} [Fintype ι]

private theorem remove_one (s : Finset ι) (f a : ι → ℝ)
    (h : ∀ i, |f i| ≤ 2 * a i) {i : ι} (hi : i ∈ s) (hz : f i = 0) :
    |∑ j ∈ s, f j| ≤ 2 * ((∑ j ∈ s, a j) - a i) := by
  classical
  rw [← sum_erase_add s f hi, hz, add_zero, ← sum_erase_add s a hi, add_sub_cancel_right,
    mul_sum]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => h j)

private theorem remove_two (f a : ι → ℝ) (h : ∀ i, |f i| ≤ 2 * a i)
    {i j : ι} (hne : i ≠ j) (hi : f i = 0) (hj : f j = 0) :
    |∑ k, f k| ≤ 2 * ((∑ k, a k) - a i - a j) := by
  classical
  rw [← sum_erase_add univ f (mem_univ i), hi, add_zero,
    ← sum_erase_add univ a (mem_univ i), add_sub_cancel_right]
  exact remove_one _ _ _ h (mem_erase.mpr ⟨hne.symm, mem_univ _⟩) hj

theorem row_card [DecidableEq ι] (b a : ι → ℝ) {d m : ℝ} (hb : ∀ i, |b i| ≤ a i)
    (ha : ∀ i, m ≤ a i) (hd : |d| ≤ m) :
    (univ.filter fun x : ι → Bool =>
      (∑ i, a i) - m < |(∑ i, if x i then b i else -b i) - d|).card ≤ 2 := by
  classical
  let v := fun (x : ι → Bool) i => if x i then b i else -b i
  let F := fun x => (∑ i, v x i) - d
  let W := (∑ i, a i) - m
  let B := univ.filter fun x => W < |F x|
  let c := fun x => decide (0 ≤ F x)
  have hv : ∀ x i, |v x i| ≤ a i := by
    intro x i
    dsimp only [v]
    split <;> simpa using hb i
  have hp : ∀ x ∈ B, c x = true → W < F x := by
    intro x hx h
    have h' : W < |F x| := (mem_filter.mp hx).2
    have he : 0 ≤ F x := of_decide_eq_true h
    rwa [abs_of_nonneg he] at h'
  have hn : ∀ x ∈ B, c x = false → F x < -W := by
    intro x hx h
    have h' : W < |F x| := (mem_filter.mp hx).2
    have he : F x ≤ 0 := (lt_of_not_ge (of_decide_eq_false h)).le
    rw [abs_of_nonpos he] at h'
    linarith only [h']
  change B.card ≤ 2
  apply forbidden_card B c
  · intro x hx y hy he i j hi hj
    by_contra hne
    let f := fun k => v x k + v y k
    have h : ∀ k, |f k| ≤ 2 * a k := by
      intro k
      exact (abs_add_le (v x k) (v y k)).trans (by linarith only [hv x k, hv y k])
    have hz : ∀ k, x k ≠ y k → f k = 0 := by
      intro k
      dsimp only [f, v]
      cases x k <;> cases y k <;> simp
    have ht := remove_two f a h hne (hz i hi) (hz j hj)
    have ht' : |F x + F y| ≤ 2 * W := by
      dsimp only [f] at ht
      rw [sum_add_distrib] at ht
      dsimp only [F, W]
      obtain ⟨h₁, h₂⟩ := abs_le.mp ht
      obtain ⟨h₃, h₄⟩ := abs_le.mp hd
      exact abs_le.mpr ⟨by linarith only [h₁, h₄, ha i, ha j],
        by linarith only [h₂, h₃, ha i, ha j]⟩
    cases hc : c x with
    | false => linarith only [(abs_le.mp ht').1, hn x hx hc, hn y hy (he.symm.trans hc)]
    | true => linarith only [(abs_le.mp ht').2, hp x hx hc, hp y hy (he.symm.trans hc)]
  · intro x hx y hy he i hi
    let f := fun k => v x k - v y k
    have h : ∀ k, |f k| ≤ 2 * a k := by
      intro k
      exact (abs_sub (v x k) (v y k)).trans (by linarith only [hv x k, hv y k])
    have ht := remove_one univ f a h (mem_univ i) (by simp [f, v, hi])
    have ht' : |F x - F y| ≤ 2 * W := by
      dsimp only [f] at ht
      rw [sum_sub_distrib] at ht
      dsimp only [F, W]
      rw [sub_sub_sub_cancel_right]
      linarith only [ht, ha i]
    cases hx' : c x <;> cases hy' : c y
    · exact he (hx'.trans hy'.symm)
    · linarith only [(abs_le.mp ht').1, hn x hx hx', hp y hy hy']
    · linarith only [(abs_le.mp ht').2, hp x hx hx', hn y hy hy']
    · exact he (hx'.trans hy'.symm)

end Brocard.Draft.Cover
