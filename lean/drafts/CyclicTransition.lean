import Mathlib

/-!
Claim A4.49 (TD13), cyclic certificate. Each class of changing factors
has one surviving term in the cyclic polynomial. Its three local tests
are equivalent to a single congruence and the polynomial is a unit.

Uncompiled draft. Group the two factors missing in each monomial:
A = p₂q₁, B = p₃q₂, C = p₁q₃. Take x = p₁q₂, y = p₂q₃, z = p₃q₁.
The agreement equations that transfer the transitions to the third row
are handled separately in the manuscript.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

def cyclic (A B C x y z : ℕ) : ℕ := x * B * C + y * C * A + z * A * B

theorem cyclic_expansion (p₁ p₂ p₃ q₁ q₂ q₃ : ℕ) :
    cyclic (p₂ * q₁) (p₃ * q₂) (p₁ * q₃) (p₁ * q₂) (p₂ * q₃) (p₃ * q₁) =
      p₁ ^ 2 * p₃ * q₂ ^ 2 * q₃ + p₁ * p₂ ^ 2 * q₁ * q₃ ^ 2 +
        p₂ * p₃ ^ 2 * q₁ ^ 2 * q₂ := by
  unfold cyclic
  ring

private theorem rotate (A B C x y z : ℕ) :
    cyclic A B C x y z = cyclic B C A y z x := by unfold cyclic; ring

private theorem survives (A B C x y z : ℕ) :
    cyclic A B C x y z = x * B * C + (y * C + z * B) * A := by unfold cyclic; ring

private theorem coprime_term {A B C x : ℕ} (y z : ℕ)
    (hab : A.Coprime B) (hac : A.Coprime C) (hx : A.Coprime x) :
    A.Coprime (cyclic A B C x y z) := by
  rw [survives, Nat.coprime_add_mul_right_right]
  exact (hx.mul_right hab).mul_right hac

theorem cyclic_coprime {A B C x y z : ℕ}
    (hab : A.Coprime B) (hac : A.Coprime C) (hbc : B.Coprime C)
    (hx : A.Coprime x) (hy : B.Coprime y) (hz : C.Coprime z) :
    (A * B * C).Coprime (cyclic A B C x y z) := by
  have ha := coprime_term y z hab hac hx
  have hb : B.Coprime (cyclic A B C x y z) := by
    rw [rotate A B C]
    exact coprime_term z x hbc hab.symm hy
  have hc : C.Coprime (cyclic A B C x y z) := by
    rw [← rotate C A B z x y]
    exact coprime_term x y hac.symm hbc.symm hz
  exact (ha.mul_left hb).mul_left hc

private theorem local_test (D A B C x y z : ℕ) :
    A ∣ 1 + D * cyclic A B C x y z ↔ A ∣ 1 + D * (x * B * C) := by
  rw [survives, mul_add, ← add_assoc]
  exact Nat.dvd_add_left (dvd_mul_of_dvd_right (dvd_mul_left _ _) _)

theorem cyclic_iff {A B C : ℕ} (x y z D : ℕ)
    (hab : A.Coprime B) (hac : A.Coprime C) (hbc : B.Coprime C) :
    A * B * C ∣ 1 + D * cyclic A B C x y z ↔
      (A ∣ 1 + D * (x * B * C) ∧ B ∣ 1 + D * (y * C * A)) ∧ C ∣ 1 + D * (z * A * B) := by
  have ha := local_test D A B C x y z
  have hb := local_test D B C A y z x
  have hc := local_test D C A B z x y
  rw [← rotate A B C x y z] at hb
  rw [rotate C A B z x y] at hc
  rw [← ha, ← hb, ← hc]
  constructor
  · intro hd
    exact ⟨⟨(dvd_mul_right A B).trans ((dvd_mul_right _ C).trans hd),
      (dvd_mul_left B A).trans ((dvd_mul_right _ C).trans hd)⟩, (dvd_mul_left C _).trans hd⟩
  · rintro ⟨⟨ha', hb'⟩, hc'⟩
    exact (hac.mul_left hbc).mul_dvd_of_dvd_of_dvd (hab.mul_dvd_of_dvd_of_dvd ha' hb') hc'

end Brocard.Draft.UnitHeight
