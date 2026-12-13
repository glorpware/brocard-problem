import Brocard.Arithmetic.SharedDivisor

/-!
Claim V1.21. A sharp height criterion for the fundamental positive
norm-one solution in the integral order. Equality occurs for the
square of every Pell unit with second coordinate one.
-/

namespace Brocard.Orders

open Pell

variable {D : ℤ} {u v : Solution₁ D} {i j : ℕ}

theorem y_strict (h : IsFundamental u) (hi : i < j) : (u^i).y < (u^j).y := by
  simpa using h.y_strictMono (by exact_mod_cast hi : (i : ℤ) < (j : ℤ))

theorem y_mono (h : IsFundamental u) (hi : i ≤ j) : (u^i).y ≤ (u^j).y := by
  rcases hi.eq_or_lt with rfl|hlt
  · exact le_rfl
  exact (y_strict h hlt).le

theorem positive_power (hx : 1 < u.x) (hy : 0 < u.y) :
    ∃ v : Solution₁ D, IsFundamental v ∧ ∃ k : ℕ, 0 < k ∧ u = v ^ k := by
  obtain ⟨v,hv⟩ := IsFundamental.exists_of_not_isSquare (Solution₁.d_pos_of_one_lt_x hx)
    (Solution₁.d_nonsquare_of_one_lt_x hx)
  obtain ⟨k,hk⟩ := hv.eq_pow_of_nonneg (zero_lt_one.trans hx) hy.le
  refine ⟨v,hv,k,?_,hk⟩
  by_contra! h
  have : k = 0 := by omega
  simp [hk,this] at hx

theorem proper_power (hx : 1 < u.x) (hy : 0 < u.y) (hu : ¬IsFundamental u) :
    ∃ v : Solution₁ D, IsFundamental v ∧ ∃ k : ℕ, 2 ≤ k ∧ u = v ^ k := by
  obtain ⟨v,hv,k,hk,he⟩ := positive_power hx hy
  refine ⟨v,hv,k,?_,he⟩
  by_contra h
  have ht : k = 1 := by omega
  exact hu (by rw [he,ht,pow_one]; exact hv)

theorem square_y (u : Solution₁ D) : (u^2).y = 2 * u.x * u.y := by
  rw [sq,Solution₁.y_mul]
  ring

theorem fundamental_height (hx : 1 < u.x) (hy : 0 < u.y)
    (h : u.y^2 - 4 < 4 * D) : IsFundamental u := by
  by_contra hh
  obtain ⟨v,hv,k,hk,he⟩ := proper_power hx hy hh
  have hd := hv.d_pos
  have hvy := hv.2.1
  have hvx := hv.x_pos
  have h₁ : 1 ≤ v.y^2 := by nlinarith
  have h₂ : 1 + D ≤ v.x^2 := by
    rw [v.prop_x]
    linarith [mul_le_mul_of_nonneg_left h₁ hd.le]
  have h₃ : 2 * v.x ≤ u.y := by
    rw [he]
    apply le_trans _ (y_mono hv hk)
    rw [square_y]
    nlinarith
  nlinarith [pow_le_pow_left₀ (by positivity) h₃ 2]

theorem sharp_generator_height :
    (∀ (D : ℤ) (u : Solution₁ D), 1 < u.x → 0 < u.y → 4*D > u.y^2 - 4 →
      IsFundamental u) ∧
    (∀ x : ℤ, 2 ≤ x →
      let D := x^2-1
      let u := (pellBase x)^2
      1 < D ∧ ¬IsSquare D ∧ 1 < u.x ∧ 0 < u.y ∧ 4*D = u.y^2-4 ∧ ¬IsFundamental u) := by
  refine ⟨fun _ _ => fundamental_height,?_⟩
  intro x hx
  have hx' : 1 < (pellBase x).x := by simpa [pellBase] using (show 1 < x by omega)
  have hxx : ((pellBase x)^2).x = 2*x^2-1 := by simp [sq,pellBase]; ring
  have hyy : ((pellBase x)^2).y = 2*x := by rw [square_y]; simp [pellBase]
  refine ⟨by nlinarith, Solution₁.d_nonsquare_of_one_lt_x hx', ?_, ?_, ?_, ?_⟩
  · rw [hxx]; nlinarith
  · rw [hyy]; omega
  · rw [hyy]; ring
  intro hu
  have he := hu.2.2 hx'
  rw [hxx] at he
  simp [pellBase] at he
  nlinarith

end Brocard.Orders
