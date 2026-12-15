import Brocard.Geometry.AbcFiniteness
import Mathlib

/-!
Claim A4.78. Under ordinary integer abc, an ordered pair of positive
integers x < y satisfies y < C (rad(x y) (y-x))^(1+ε) for each fixed
ε > 0, with one C for all pairs. No coprimality of x,y is required.

Uncompiled draft of the finite inequality. This uses the same gcd
reduction as the private gap lemmas for V3.10 and the factorial case.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

open UniqueFactorizationMonoid

private theorem pairwise_gap {u v : ℕ} (h : u < v) (hc : Nat.Coprime u v) :
    ({u, v - u, v} : Set ℕ).Pairwise Nat.Coprime := by
  have hd := (Nat.coprime_sub_self_right h.le).mpr hc
  have he := (Nat.coprime_self_sub_right h.le).mpr hc.symm
  intro x hx y hy hne
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | hx | hx <;> rcases hy with hy | hy | hy <;> subst_vars <;>
    first | exact (hne rfl).elim | exact hc | exact hc.symm | exact hd |
      exact hd.symm | exact he | exact he.symm

private theorem radical_after_cancelling {x y u v g : ℕ} (hx : 0 < x) (hxy : x < y)
    (hu : u * g = x) (hv : v * g = y) :
    radical (u * (v - u) * v) * g ≤ radical (x * y) * (y - x) := by
  have hd : (v - u) * g = y - x := by rw [Nat.sub_mul, hu, hv]
  have h₁ : u * v ∣ x * y :=
    Nat.mul_dvd_mul ⟨g, hu.symm⟩ ⟨g, hv.symm⟩
  have h₂ := radical_dvd_radical h₁ (Nat.mul_pos hx (hx.trans hxy)).ne'
  have h₃ : radical (u * (v - u) * v) ∣ radical (x * y) * (v - u) := by
    rw [show u * (v - u) * v = u * v * (v - u) by ring]
    exact radical_mul_dvd.trans (Nat.mul_dvd_mul h₂ radical_dvd_self)
  apply Nat.le_of_dvd (Nat.mul_pos (Nat.radical_pos _) (by omega))
  have h₄ := Nat.mul_dvd_mul_right h₃ g
  rwa [mul_assoc (radical (x * y)) (v - u) g, hd] at h₄

/-- Ordered endpoints give the absolute gap by taking the smaller endpoint first. -/
theorem relative_gap_of_abc (habc : Brocard.AbcBound) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ x y : ℕ, 0 < x → x < y →
      (y : ℝ) < C * ((radical (x * y) * (y - x) : ℕ) : ℝ) ^ (1 + ε) := by
  obtain ⟨K, hK⟩ := habc ε hε
  let C := max 1 K
  have hC : 1 ≤ C := le_max_left _ _
  refine ⟨C, hC, ?_⟩
  intro x y hx hxy
  let g := x.gcd y
  let u := x / g
  let v := y / g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hx
  have hgu : u * g = x := Nat.div_mul_cancel (Nat.gcd_dvd_left ..)
  have hgv : v * g = y := Nat.div_mul_cancel (Nat.gcd_dvd_right ..)
  have hu : 0 < u := Nat.div_pos (Nat.le_of_dvd hx (Nat.gcd_dvd_left ..)) hg
  have huv : u < v := lt_of_mul_lt_mul_right (show u * g < v * g by rwa [hgu, hgv]) hg.le
  have hp := pairwise_gap huv (Nat.coprime_div_gcd_div_gcd hg)
  let W := radical (u * (v - u) * v)
  have hb : (v : ℝ) < C * (W : ℝ) ^ (1 + ε) :=
    (hK u (v - u) v hu (by omega) (hu.trans huv) hp (by omega)).trans_le
      (mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity))
  have hgr : 1 ≤ (g : ℝ) := by exact_mod_cast (show 1 ≤ g by omega)
  have hW : (W : ℝ) * g ≤ ((radical (x * y) * (y - x) : ℕ) : ℝ) := by
    exact_mod_cast radical_after_cancelling hx hxy hgu hgv
  calc
    (y : ℝ) = v * (g : ℝ) := by exact_mod_cast hgv.symm
    _ < C * (W : ℝ) ^ (1 + ε) * g :=
      mul_lt_mul_of_pos_right hb (by linarith)
    _ ≤ C * (W : ℝ) ^ (1 + ε) * (g : ℝ) ^ (1 + ε) :=
      mul_le_mul_of_nonneg_left (Real.self_le_rpow_of_one_le hgr (by linarith))
        (mul_nonneg (by linarith) (by positivity))
    _ = C * ((W : ℝ) * g) ^ (1 + ε) := by
      rw [Real.mul_rpow (by positivity : 0 ≤ (W : ℝ)) (by positivity), mul_assoc]
    _ ≤ _ := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (by positivity) hW
      (by linarith)) (by linarith)

open Real

/-- B is the logarithm of the changing base. Along arbitrarily large B,
the endpoint height is at most C B on the log scale, and u is an
asymptotic upper bound for the normalized log of the relative gap
times the radical. -/
def GapExponent (u : ℝ) : Prop :=
  ∃ C : ℝ, 0 ≤ C ∧ ∀ δ : ℝ, 0 < δ → ∀ M : ℝ,
    ∃ (B : ℝ) (x y : ℕ), 0 < B ∧ M < B ∧ 0 < x ∧ x < y ∧
      log y ≤ C * B ∧
      log ((radical (x * y) * (y - x) : ℕ) : ℝ) - log y ≤ (u + δ) * B

/-- In particular a fixed negative upper bound on a subsequence is impossible. -/
theorem GapExponent.nonneg {u : ℝ} (h : GapExponent u) (habc : Brocard.AbcBound) :
    0 ≤ u := by
  by_contra! hu
  obtain ⟨C, hC, hseq⟩ := h
  let δ := -u / 4
  have hd : 0 < δ := by dsimp [δ]; linarith
  let ε := δ / (C + 1)
  have he : 0 < ε := by dsimp [ε]; positivity
  have hsmall : ε * C < δ := by
    have h₀ : ε * (C + 1) = δ := div_mul_cancel₀ _ (by linarith)
    linarith
  obtain ⟨K, hK, hbound⟩ := relative_gap_of_abc habc he
  obtain ⟨B, x, y, hb, hb', hx, hxy, hy, hh⟩ := hseq δ hd (log K / δ)
  have hw : 0 < (radical (x * y) * (y - x) : ℕ) :=
    Nat.mul_pos (Nat.radical_pos _) (by omega)
  have hc : 0 < K := by linarith
  have hlog := log_lt_log (show 0 < (y : ℝ) by exact_mod_cast hx.trans hxy)
    (hbound x y hx hxy)
  rw [log_mul hc.ne' (by positivity), log_rpow (by positivity)] at hlog
  have h₀ : u + δ = -3 * δ := by dsimp [δ]; ring
  rw [h₀] at hh
  have h₁ := mul_lt_mul_of_pos_right hsmall hb
  have h₂ := mul_le_mul_of_nonneg_left hy he.le
  have h₃ := mul_le_mul_of_nonneg_left hh he.le
  have h₄ := (div_lt_iff₀ hd).mp hb'
  linarith only [h₁, h₂, h₃, h₄, hlog, hh, mul_pos hd hb, mul_pos he (mul_pos hd hb)]

end Brocard.Draft.UnitHeight.Exchange
