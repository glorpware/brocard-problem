import Brocard.V.BinomialReturns

/-!
Claim V1.19. A flat chain need not have the target coefficient.
At eleven the five orders share a fundamental generator. Its second
coordinate in the bottom order is 39. One more enlargement has index two.
-/

namespace Brocard.Orders

open Pell Brocard.Carries

/-- Below the cube, a nonfundamental positive unit must be a square. -/
theorem square_below_cube {D : ℤ} {u : Solution₁ D}
    (hx : 1 < u.x) (hy : 0 < u.y) (h : u.y < 4*D+3) (hu : ¬ IsFundamental u) :
    ∃ v : Solution₁ D, IsFundamental v ∧ u = v^2 := by
  obtain ⟨v,hv,k,hk,he⟩ := proper_power hx hy hu
  refine ⟨v,hv,?_⟩
  suffices k = 2 by rw [he,this]
  by_contra h₂
  have h₃ : (v^3).y ≤ u.y := by rw [he]; exact y_mono hv (by omega)
  have hh : (v^3).y = v.y*(4*D*v.y^2+3) := by
    rw [show (3 : ℕ) = 2+1 by decide,pow_succ,sq v]
    simp only [Solution₁.y_mul,Solution₁.x_mul]
    linear_combination 3 * v.y * v.prop
  have hD := hv.d_pos
  have h₁ : 1 ≤ v.y := hv.2.1
  have h₄ : 1 ≤ v.y^2 := by nlinarith
  have h₅ : 4*D+3 ≤ 4*D*v.y^2+3 := by nlinarith
  rw [hh] at h₃
  nlinarith [le_mul_of_one_le_left (show 0 ≤ 4*D*v.y^2+3 by omega) h₁]

def extendedEleven : Solution₁ 77 := Solution₁.mk 351 40 (by decide)

def topEleven : Solution₁ 2772 := Solution₁.mk 246401 4680 (by decide)

theorem extended_fundamental : IsFundamental extendedEleven := by
  by_contra h
  obtain ⟨v,hv,he⟩ := square_below_cube (u := extendedEleven) (by decide) (by decide)
    (by decide) h
  have hx := congrArg Solution₁.x he
  rw [show extendedEleven.x = 351 by rfl,sq,Solution₁.x_mul] at hx
  have h₁ : v.x^2 = 176 := by linarith [v.prop]
  have h₂ := hv.x_pos
  rcases le_or_gt v.x 13 with h₃|h₃
  · nlinarith
  have : 14 ≤ v.x := by omega
  nlinarith

theorem top_eleven_fundamental : IsFundamental topEleven := by
  by_contra h
  obtain ⟨v,hv,he⟩ := square_below_cube (u := topEleven) (by decide) (by decide)
    (by decide) h
  have hx := congrArg Solution₁.x he
  rw [show topEleven.x = 246401 by rfl,sq,Solution₁.x_mul] at hx
  have h₁ : v.x^2 = 351^2 := by linarith [v.prop]
  have h₂ : v.x = 351 := (sq_eq_sq₀ hv.x_pos.le (by norm_num)).mp h₁
  have hy := congrArg Solution₁.y he
  rw [show topEleven.y = 4680 by rfl,square_y,h₂] at hy
  omega

theorem flat_at_eleven :
    coefficient 11 = 2772 ∧
    IsFundamental topEleven ∧ topEleven.x = 246401 ∧ topEleven.y = 4680 ∧
    (∀ j : ℕ, 1 ≤ j → j ≤ 5 →
      ∃ u : Solution₁ ((Nat.factorial 11 / j.factorial^2 : ℕ) : ℤ),
        IsFundamental u ∧ u.x = 246401 ∧ u.y = 39 * (j.factorial : ℤ)) ∧
    Flat topEleven 11 ∧ topEleven.y = 120 * 39 ∧ ¬ (∃ m, IsSolution 11 m) ∧
    IsFundamental extendedEleven ∧ rho extendedEleven 6 = 2 ∧
    (extendedEleven^2).x = topEleven.x ∧ (extendedEleven^2).y = 6 * topEleven.y := by
  have hv := top_eleven_fundamental
  have hr : rho topEleven 120 = 1 := (rho_one_iff _ (by decide)).mpr (by decide)
  refine ⟨by decide,hv,rfl,rfl,?_,(flat_iff _ (by decide)).mpr (by decide),by decide,
    ?_,extended_fundamental,?_,by decide,by decide⟩
  · intro j hj hj'
    have hj₂ : j ≤ 11/2 := hj'
    have hq := ratio_pos hj₂
    have hd : (ratio 11 j : ℤ) ∣ topEleven.y :=
      (Int.natCast_dvd_natCast.mpr (ratio_dvd hj₂)).trans (by decide)
    have hh := row_generator hv hq
    rw [(rho_one_iff _ hq).mpr hd] at hh
    obtain ⟨v,hv',hx,hy⟩ := hh
    have ha : ((Nat.factorial 11 / j.factorial^2 : ℕ) : ℤ) =
        2772 * (ratio 11 j : ℤ)^2 := by
      rw [← row_radicand hj₂,show coefficient 11 = 2772 by decide]
      push_cast
      rfl
    rw [ha]
    refine ⟨v,hv',by rw [hx,pow_one]; rfl,?_⟩
    apply mul_left_cancel₀ (show (ratio 11 j : ℤ) ≠ 0 by positivity)
    have hg : (ratio 11 j : ℤ) * j.factorial = 120 := by
      exact_mod_cast (show ratio 11 j * j.factorial = 120 from ratio_mul hj₂)
    rw [hy,pow_one,show topEleven.y = 4680 by rfl]
    linarith only [hg]
  · rw [exact_coefficient hv (show 0 < 120 by decide) (by decide),hr,pow_one]
    decide
  · have hle : rho extendedEleven 6 ≤ 2 :=
      rho_le (by decide) (by decide) (by decide)
    have hne : rho extendedEleven 6 ≠ 1 :=
      fun he => (by decide : ¬(6 : ℤ) ∣ extendedEleven.y)
        ((rho_one_iff extendedEleven (by decide : 0 < 6)).mp he)
    have hpos := (rho_spec extendedEleven (by decide : 0 < 6)).1
    omega

end Brocard.Orders
