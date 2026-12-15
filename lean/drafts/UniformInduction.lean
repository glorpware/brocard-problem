import Mathlib

/-!
Claim E3.115. A symmetric squared norm satisfying the short-edge
and long-edge bounds, together with the stated recursive estimate
with relative coefficient at most one half, satisfies the same
bound at all lengths.

Uncompiled draft. Take w X = X^θ and T = X_θ. The three estimates
are inputs. The induction, its uniform constant and the choice of
the enlarged scale are included.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

noncomputable def envelope (w : ℝ → ℝ) (P X : ℝ) : ℝ :=
  P * w X + X * w P + min P X * (w (min P X)) ^ 2

private lemma enlarge_scale (w : ℝ → ℝ) (P X : ℝ) (hx : 0 ≤ X) (ho : X ≤ P)
    (ha : 0 ≤ w P) (hb : 0 ≤ w X) :
    max P (X * w X) * w X ≤ envelope w P X := by
  unfold envelope
  rw [min_eq_right ho]
  rcases le_total P (X * w X) with h | h
  · rw [max_eq_right h]
    linarith only [mul_nonneg (hx.trans ho) hb, mul_nonneg hx ha]
  · rw [max_eq_left h]
    linarith only [mul_nonneg hx ha, mul_nonneg hx (sq_nonneg (w X))]

def Through (B w₁ : ℝ → ℝ → ℝ) (T : ℝ) : Prop :=
  ∀ P X, 1 / 2 ≤ P → 1 / 2 ≤ X → min P X ≤ T → B P X ≤ w₁ P X

theorem uniform_induction (B : ℝ → ℝ → ℝ) (w : ℝ → ℝ)
    {T C F : ℝ} (ht : 0 < T) (hc : 0 ≤ C) (hf : 2 * C ≤ F)
    (hw : ∀ X, 1 / 2 ≤ X → 0 ≤ w X) (hw' : ∀ X, T < X → 1 ≤ w X)
    (hsym : ∀ P X, B P X = B X P)
    (hbase : Through B (fun P X => F * envelope w P X) T)
    (hlong : ∀ P X, 1 / 2 ≤ X → X ≤ P → X ^ 2 ≤ P → B P X ≤ F * envelope w P X)
    (hstep : ∀ P X, 1 / 2 ≤ X → X ≤ P → T < X → P < X ^ 2 →
      Through B (fun p x => F * envelope w p x) (X / 2) →
      let M := max P (X * w X)
      B P X ≤ C * M + F * M * w X / 2)
    (P X : ℝ) (hp : 1 / 2 ≤ P) (hx : 1 / 2 ≤ X) :
    B P X ≤ F * envelope w P X := by
  have hF : 0 ≤ F := by linarith
  have hi (j : ℕ) : Through B (fun p x => F * envelope w p x) (2 ^ j * T) := by
    induction j with
    | zero => simpa using hbase
    | succ j ih =>
      have ordered (p x : ℝ) (h : 1 / 2 ≤ x) (ho : x ≤ p)
          (hl : x ≤ 2 ^ (j + 1) * T) : B p x ≤ F * envelope w p x := by
        rcases le_or_gt x T with he | he
        · exact hbase p x (h.trans ho) h ((min_le_right _ _).trans he)
        rcases le_or_gt (x ^ 2) p with hd | hd
        · exact hlong p x h ho hd
        have hu : x / 2 ≤ 2 ^ j * T := by rw [pow_succ] at hl; linarith only [hl]
        have hu' : Through B (fun a b => F * envelope w a b) (x / 2) :=
          fun a b ha hb hab => ih a b ha hb (hab.trans hu)
        let M := max p (x * w x)
        have hm : 0 ≤ M := (le_trans (by linarith : 0 ≤ p) (le_max_left _ _))
        have hm' : M ≤ M * w x := le_mul_of_one_le_right hm (hw' x he)
        calc
          _ ≤ C * M + F * M * w x / 2 := hstep p x h ho he hd hu'
          _ ≤ F * (M * w x) := by
            linarith only [mul_le_mul_of_nonneg_right hf hm, mul_le_mul_of_nonneg_left hm' hF]
          _ ≤ _ := mul_le_mul_of_nonneg_left
            (enlarge_scale w p x (by linarith) ho (hw p (h.trans ho)) (hw x h)) hF
      intro p x h₁ h₂ hl
      rcases le_total x p with ho | ho
      · rw [min_eq_right ho] at hl
        exact ordered p x h₂ ho hl
      · rw [min_eq_left ho] at hl
        have he : envelope w p x = envelope w x p := by
          unfold envelope
          rw [min_comm p x, add_comm (p * w x) (x * w p)]
        change B p x ≤ F * envelope w p x
        rw [hsym p x, he]
        exact ordered x p h₁ ho hl
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (min P X / T) (by norm_num : (1 : ℝ) < 2)
  exact hi j P X hp hx ((div_lt_iff₀ ht).mp hj).le

end Brocard.Draft.QuadraticSieve
