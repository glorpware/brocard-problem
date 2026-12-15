import Mathlib

/-!
Claim B8.109 and Claim B8.112, continued fraction input. Actual successive
columns for a positive real have integer coordinates and unit determinant.
Numerator upper bounds are only used for inputs less than one.

Uncompiled draft. The fields record properties of Mathlib's contsAux.
The associated stream is required to be live at the index in use.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

open GenContFract

/-- Integer representatives of two consecutive Mathlib continuants. -/
structure Columns (R : ℝ) (i : ℕ) where
  a : ℤ
  z : ℤ
  b : ℤ
  d : ℤ
  prev : (GenContFract.of R).contsAux i = ⟨(b : ℝ), (d : ℝ)⟩
  curr : (GenContFract.of R).contsAux (i + 1) = ⟨(a : ℝ), (z : ℝ)⟩
  pos : 0 < z
  nonneg : 0 ≤ d
  mono : d ≤ z
  low : 0 ≤ a
  high : R < 1 → a ≤ z
  oldLow : 0 ≤ b
  oldHigh : R < 1 → 0 < d → b ≤ d
  first : d = 0 → z = 1 ∧ (R < 1 → a = 0) ∧ b = 1
  tie : d = z → a * d - b * z = 1
  det : (a * d - b * z) ^ 2 = 1

namespace Columns

variable {R : ℝ} {i : ℕ} {f : IntFractPair ℝ}

theorem den (C : Columns R i) : (GenContFract.of R).dens i = (C.z : ℝ) := by
  rw [den_eq_conts_b, nth_cont_eq_succ_nth_contAux, C.curr]

theorem strict (C : Columns R i) (hR' : R < 1) (hz : 1 < C.z) : C.a < C.z := by
  refine lt_of_le_of_ne (C.high hR') ?_
  intro h
  have hd : C.z ∣ (C.a * C.d - C.b * C.z) ^ 2 := by
    rw [h]
    exact dvd_pow (dvd_sub (dvd_mul_right _ _) (dvd_mul_left _ _)) (by decide)
  rw [C.det] at hd
  exact hz.not_ge (Int.le_of_dvd (by decide : (0 : ℤ) < 1) hd)

theorem start (hR : 0 < R) :
    ∃ C : Columns R 0, C.z = 1 ∧ C.d = 0 := by
  have hfloor : R < 1 → ⌊R⌋ = 0 := fun h => Int.floor_eq_zero_iff.mpr ⟨hR.le, h⟩
  have hprev : (GenContFract.of R).contsAux 0 = ⟨(1 : ℝ), 0⟩ := rfl
  have hcurr : (GenContFract.of R).contsAux 1 = ⟨(⌊R⌋ : ℝ), 1⟩ := by
    simp [contsAux, of_h_eq_floor]
  let C : Columns R 0 := {
    a := ⌊R⌋
    z := 1
    b := 1
    d := 0
    prev := by simpa using hprev
    curr := by simpa using hcurr
    pos := by decide
    nonneg := by decide
    mono := by decide
    low := Int.floor_nonneg.mpr hR.le
    high := fun h => by rw [hfloor h]; decide
    oldLow := by decide
    oldHigh := by intro _ h; omega
    first := fun _ => ⟨rfl, hfloor, rfl⟩
    tie := by intro h; omega
    det := by simp
  }
  exact ⟨C, rfl, rfl⟩

/-- Advance by an actual digit. The equality cases fix the two possible
determinant signs at the ends of the range of the old denominator. -/
theorem advance (C : Columns R i) (hs : IntFractPair.stream R i = some f)
    (hf : f.fr ≠ 0) :
    ∃ Q : Columns R (i + 1), Q.a = ⌊f.fr⁻¹⌋ * C.a + C.b ∧
      Q.z = ⌊f.fr⁻¹⌋ * C.z + C.d ∧ Q.d = C.z := by
  let A : ℤ := ⌊f.fr⁻¹⌋
  have hA : 1 ≤ A :=
    IntFractPair.one_le_succ_nth_stream_b (IntFractPair.stream_succ_of_some hs hf)
  have hget := get?_of_eq_some_of_get?_intFractPair_stream_fr_ne_zero hs hf
  have hcurr : (GenContFract.of R).contsAux (i + 2) =
      ⟨((A * C.a + C.b : ℤ) : ℝ), ((A * C.z + C.d : ℤ) : ℝ)⟩ := by
    rw [contsAux_recurrence hget C.prev C.curr]
    simp only [A, IntFractPair.of, Int.cast_add, Int.cast_mul, one_mul]
  have hz := C.pos
  have hd := C.nonneg
  have hAz : C.z ≤ A * C.z := le_mul_of_one_le_left hz.le hA
  have hnew : C.z ≤ A * C.z + C.d := by omega
  have hhi : R < 1 → A * C.a + C.b ≤ A * C.z + C.d := by
    intro hR'
    by_cases h : C.d = 0
    · obtain ⟨h₁, h₂, h₃⟩ := C.first h
      rw [h₁, h₂ hR', h₃, h, mul_zero, mul_one]
      omega
    exact add_le_add (mul_le_mul_of_nonneg_left (C.high hR') (by omega))
      (C.oldHigh hR' (by omega))
  have hsign : (A * C.a + C.b) * C.z - C.a * (A * C.z + C.d) =
      -(C.a * C.d - C.b * C.z) := by ring
  let Q : Columns R (i + 1) := {
    a := A * C.a + C.b
    z := A * C.z + C.d
    b := C.a
    d := C.z
    prev := C.curr
    curr := hcurr
    pos := hz.trans_le hnew
    nonneg := hz.le
    mono := hnew
    low := add_nonneg (mul_nonneg (by omega) C.low) C.oldLow
    high := hhi
    oldLow := C.low
    oldHigh := fun h _ => C.high h
    first := by intro h; omega
    tie := by
      intro h
      have hzero : C.d = 0 := by omega
      obtain ⟨h₁, _, h₃⟩ := C.first hzero
      rw [hsign, h₁, hzero, h₃]
      ring
    det := by rw [hsign, neg_sq, C.det]
  }
  exact ⟨Q, rfl, rfl, rfl⟩

theorem of_stream (hR : 0 < R)
    (hs : IntFractPair.stream R i = some f) : Nonempty (Columns R i) := by
  induction i generalizing f with
  | zero =>
    obtain ⟨C, _⟩ := start hR
    exact ⟨C⟩
  | succ i ih =>
    obtain ⟨g, hg, hn, _⟩ := IntFractPair.succ_nth_stream_eq_some_iff.mp hs
    obtain ⟨C⟩ := ih hg
    obtain ⟨Q, _⟩ := C.advance hg hn
    exact ⟨Q⟩

/-- Finite correctness in integer coordinates, including a final column. -/
theorem final_error (C : Columns R i) (hs : IntFractPair.stream R i = some f)
    (hf : f.fr = 0) : (C.a : ℝ) = R * C.z := by
  have he := compExactValue_correctness_of_stream_eq_some hs
  rw [C.prev, C.curr, GenContFract.compExactValue, if_pos hf] at he
  have hz : (0 : ℝ) < C.z := by exact_mod_cast C.pos
  exact ((eq_div_iff hz.ne').mp he).symm

/-- The relation with the next complete quotient before termination. -/
theorem equation (C : Columns R i) (hs : IntFractPair.stream R i = some f)
    (hf : f.fr ≠ 0) : 0 < f.fr⁻¹ ∧
      R * (f.fr⁻¹ * C.z + C.d) = f.fr⁻¹ * C.a + C.b := by
  have hfr := (IntFractPair.nth_stream_fr_nonneg hs).lt_of_ne' hf
  have ht := inv_pos.mpr hfr
  have hd : (0 : ℝ) ≤ C.d := by exact_mod_cast C.nonneg
  have hz : (0 : ℝ) < C.z := by exact_mod_cast C.pos
  have hpos := add_pos_of_pos_of_nonneg (mul_pos ht hz) hd
  refine ⟨ht, (eq_div_iff hpos.ne').mp ?_⟩
  have he := compExactValue_correctness_of_stream_eq_some hs
  rw [C.prev, C.curr] at he
  simpa only [GenContFract.compExactValue, if_neg hf, nextConts, nextNum, nextDen,
    one_mul] using he

end Columns

/-- The three-denominator test on Mathlib's continued fraction.
contsAux i is the previous column, including 1/0 when i = 0. -/
def HasMiddleHit (R : ℝ) (V : ℕ) : Prop :=
  ∃ i : ℕ, (GenContFract.of R).dens i ^ 2 < (V : ℝ) ∧
    (V : ℝ) ≤ (GenContFract.of R).dens (i + 1) ^ 2 ∧
    (GenContFract.of R).dens i *
        ((GenContFract.of R).dens (i + 1) + ((GenContFract.of R).contsAux i).b) =
      2 * (V : ℝ)

end Brocard.Draft.Middle
