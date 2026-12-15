import Mathlib

/-!
Claim A4.84. The coefficients e and f make both coordinates integral
and pass the remaining loss test precisely when A divides f(BU)³ + e
and B divides fU³ − eA³.

Uncompiled draft. We take AG = B² U V + 1 and the other two pair
divisibilities as hypotheses. Primitivity is a separate condition.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

variable {A B G U V e f u v : ℤ}

private theorem cancel_test {m d x y : ℤ} (hc : IsCoprime m d) (hd : m ∣ d * x - y) :
    m ∣ x ↔ m ∣ y := by
  constructor
  · intro h
    simpa only [sub_sub_cancel] using dvd_sub (h.mul_left d) hd
  · intro h
    exact hc.dvd_of_dvd_mul_left (by simpa only [sub_add_cancel] using dvd_add hd h)

theorem integral_coefficients (h : A * G = B ^ 2 * U * V + 1) :
    A ∣ f * (B * U) ^ 3 + e ↔ A ∣ f * B * U ^ 2 - e * V ∧ A ∣ e * B * V ^ 2 + f * U := by
  have hc : IsCoprime A (B ^ 2 * U) := ⟨G, -V, by nlinarith only [h]⟩
  have ht : A ∣ B ^ 2 * U * (f * B * U ^ 2 - e * V) - (f * (B * U) ^ 3 + e) := by
    refine ⟨-e * G, ?_⟩
    calc
      _ = -e * (B ^ 2 * U * V + 1) := by ring
      _ = _ := by rw [← h]; ring
  rw [← cancel_test hc ht]
  refine ⟨fun hd => ⟨hd, ?_⟩, And.left⟩
  rw [show e * B * V ^ 2 + f * U =
        f * U * (A * G) - B * V * (f * B * U ^ 2 - e * V) by rw [h]; ring]
  exact dvd_sub ((dvd_mul_right _ _).mul_left _) (hd.mul_left _)

private theorem loss_test (h : A * G = B ^ 2 * U * V + 1) (hU : IsCoprime B U)
    (hB : B ∣ G ^ 2 * U * V + 1) (hu : A * u = f * B * U ^ 2 - e * V)
    (hv : A * v = e * B * V ^ 2 + f * U) :
    B ∣ v * (G * U) - u ↔ B ∣ f * U ^ 3 - e * A ^ 3 := by
  have ha : IsCoprime B A := ⟨-(B * U * V), G, by nlinarith only [h]⟩
  have h₁ : B ∣ U * V + A ^ 2 := by
    rw [show U * V + A ^ 2 = A ^ 2 * (G ^ 2 * U * V + 1) -
          B * (B * (U * V) ^ 2 * (A * G + 1)) by
      rw [show A ^ 2 * (G ^ 2 * U * V + 1) = (A * G) ^ 2 * (U * V) + A ^ 2 by ring, h]
      ring]
    exact dvd_sub (hB.mul_left _) (dvd_mul_right _ _)
  apply cancel_test ((ha.mul_right ha).mul_right hU)
  rw [show A * A * U * (v * (G * U) - u) =
        A * U * ((A * v) * G * U - A * u) by ring, hu, hv]
  rw [show A * U * ((e * B * V ^ 2 + f * U) * G * U - (f * B * U ^ 2 - e * V)) -
        (f * U ^ 3 - e * A ^ 3) =
        f * U ^ 3 * (A * G - 1) + e * A * (U * V + A ^ 2) +
          B * (A * U * (e * G * U * V ^ 2 - f * U ^ 2)) by ring, h, add_sub_cancel_right, pow_two B]
  exact dvd_add (dvd_add ((((dvd_mul_left B B).mul_right U).mul_right V).mul_left _)
    (h₁.mul_left _)) (dvd_mul_right _ _)

theorem coefficient_tests (h : A * G = B ^ 2 * U * V + 1) (hA : A ≠ 0)
    (hU : IsCoprime B U) (hV : IsCoprime B V)
    (hB : B ∣ G ^ 2 * U * V + 1) (hC : U * V ∣ G - B) :
    (A ∣ f * (B * U) ^ 3 + e ∧ B ∣ f * U ^ 3 - e * A ^ 3) ↔
      ∃ u v : ℤ, A * u = f * B * U ^ 2 - e * V ∧ A * v = e * B * V ^ 2 + f * U ∧
        v * (B * U) - u = e * (G * V) ∧ u * (B * V) + v = f * (G * U) ∧
        B * V ∣ v * (G * U) - u ∧ B * U ∣ u * (G * V) + v := by
  rw [integral_coefficients h]
  constructor
  · rintro ⟨⟨⟨u, hu⟩, ⟨v, hv⟩⟩, hd⟩
    have he : v * (B * U) - u = e * (G * V) := by
      apply mul_left_cancel₀ hA
      rw [show A * (v * (B * U) - u) = (A * v) * B * U - A * u by ring,
        show A * (e * (G * V)) = e * (A * G) * V by ring, ← hu, ← hv, h]
      ring
    have hf : u * (B * V) + v = f * (G * U) := by
      apply mul_left_cancel₀ hA
      rw [show A * (u * (B * V) + v) = (A * u) * B * V + A * v by ring,
        show A * (f * (G * U)) = f * (A * G) * U by ring, ← hu, ← hv, h]
      ring
    have hb := (loss_test h hU hB hu.symm hv.symm).mpr hd
    refine ⟨u, v, hu.symm, hv.symm, he, hf, hV.mul_dvd hb ?_, hU.mul_dvd ?_ ?_⟩
    · rw [show v * (G * U) - u = v * U * (G - B) + (v * (B * U) - u) by ring, he]
      exact dvd_add (((dvd_mul_left _ _).trans hC).mul_left _) ((dvd_mul_left _ _).mul_left _)
    · rw [show u * (G * V) + v = v * (G ^ 2 * U * V + 1) -
          G * V * (v * (G * U) - u) by ring]
      exact dvd_sub (hB.mul_left _) (hb.mul_left _)
    · rw [show u * (G * V) + v = u * V * (G - B) + (u * (B * V) + v) by ring, hf]
      exact dvd_add (((dvd_mul_right _ _).trans hC).mul_left _) ((dvd_mul_left _ _).mul_left _)
  · rintro ⟨u, v, hu, hv, _, _, hd, _⟩
    exact ⟨⟨⟨u, hu.symm⟩, ⟨v, hv.symm⟩⟩,
      (loss_test h hU hB hu hv).mp ((dvd_mul_right _ _).trans hd)⟩

end Brocard.Draft.UnitHeight.Pair
