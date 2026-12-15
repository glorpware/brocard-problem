import drafts.MiddleColumns
import drafts.MiddleInterval

/-!
Claim B8.112, reverse implication. A hit on the actual Mathlib
denominators gives a square. This includes rational input and handles
the case in which the following digit is the last one.

Uncompiled draft. Use the exact complete quotient to supply the two
endpoint comparisons in the integral certificate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

open GenContFract

private theorem square_order {U V : ℕ} {R : ℝ} {x y : ℤ}
    (hR : 0 < R) (he : R ^ 2 * V = (U : ℝ)) (hx : 0 ≤ x) (hy : 0 < y) :
    ((x : ℝ) - R * y ≤ 0 → (V : ℤ) * x ^ 2 ≤ (U : ℤ) * y ^ 2) ∧
    (0 ≤ (x : ℝ) - R * y → (U : ℤ) * y ^ 2 ≤ (V : ℤ) * x ^ 2) := by
  have h : (V : ℝ) * (R * y) ^ 2 = (U : ℝ) * (y : ℝ) ^ 2 := by
    rw [← he]
    ring
  have hv : 0 ≤ (V : ℝ) := by positivity
  constructor
  · intro ht
    have hh := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) (sub_nonpos.mp ht) 2) hv
    rw [h] at hh
    exact_mod_cast hh
  · intro ht
    have hh := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) (sub_nonneg.mp ht) 2) hv
    rw [h] at hh
    exact_mod_cast hh

private theorem straddle {a b c z d w A : ℤ} {R θ : ℝ}
    (hrec : w = A * z + d) (hnum : c = A * a + b)
    (hθ : ⌊θ⌋ = A) (he : R * (θ * z + d) = θ * a + b) :
    ((c : ℝ) - R * w) * (((c + a : ℤ) : ℝ) - R * ((w + z : ℤ) : ℝ)) ≤ 0 := by
  have h₁ : (c : ℝ) - R * w = ((A : ℝ) - θ) * (a - R * z) := by
    rw [hrec, hnum]
    push_cast
    linarith only [he]
  have h₂ : ((c + a : ℤ) : ℝ) - R * ((w + z : ℤ) : ℝ) =
      ((A : ℝ) + 1 - θ) * (a - R * z) := by
    rw [hrec, hnum]
    push_cast
    linarith only [he]
  have ht := Int.floor_eq_iff.mp hθ
  have hv := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht.1) (sub_nonneg.mpr ht.2.le)
  rw [h₁, h₂]
  linarith only [mul_nonpos_of_nonpos_of_nonneg hv (sq_nonneg ((a : ℝ) - R * z))]

private theorem live_at_crossing {V i : ℕ} {R : ℝ}
    (hl : (GenContFract.of R).dens i ^ 2 < (V : ℝ))
    (hu : (V : ℝ) ≤ (GenContFract.of R).dens (i + 1) ^ 2) :
    ∃ f : IntFractPair ℝ, IntFractPair.stream R i = some f ∧ f.fr ≠ 0 := by
  have hne : IntFractPair.stream R (i + 1) ≠ none := by
    intro h
    have ht : (GenContFract.of R).TerminatedAt i :=
      of_terminatedAt_n_iff_succ_nth_intFractPair_stream_eq_none.mpr h
    rw [dens_stable_of_terminated (Nat.le_succ i) ht] at hu
    exact hl.not_ge hu
  obtain ⟨_, h⟩ := Option.ne_none_iff_exists'.mp hne
  obtain ⟨f, hs, hf, _⟩ := IntFractPair.succ_nth_stream_eq_some_iff.mp h
  exact ⟨f, hs, hf⟩

/-- Only actual digits count. Mathlib repeats the final column after
termination, so require a nonzero fractional part at this index. -/
def LiveHit (R : ℝ) (V i : ℕ) : Prop :=
  (∃ f : IntFractPair ℝ, IntFractPair.stream R i = some f ∧ f.fr ≠ 0) ∧
    (GenContFract.of R).dens i *
      ((GenContFract.of R).dens (i + 1) + ((GenContFract.of R).contsAux i).b) =
      2 * (V : ℝ)

private theorem crossing_of_even {z d w A V : ℤ}
    (hz : 1 ≤ z) (hd : 0 ≤ d) (hdz : d ≤ z) (hzw : z < w)
    (hA : 1 ≤ A) (heven : Even A) (hw : w = A * z + d)
    (hV : z * (w + d) = 2 * V) (hv : 1 < V) (hzero : d = 0 → z = 1) :
    z ^ 2 < V ∧ V ≤ w ^ 2 := by
  obtain ⟨m, hm⟩ := heven
  have h₂ : 2 ≤ A := by omega
  have h₁ := mul_le_mul_of_nonneg_right h₂ (show 0 ≤ z by omega)
  have hgt : 2 * z < w + d := by
    by_cases h : d = 0
    · rw [hzero h, h] at hV ⊢
      omega
    · omega
  have hlow := mul_lt_mul_of_pos_left hgt (show 0 < z by omega)
  have hupp := mul_le_mul hzw.le (show w + d ≤ 2 * w by omega)
    (show 0 ≤ w + d by omega) (show 0 ≤ w by omega)
  constructor <;> linarith only [hlow, hupp, hV]

/-- A hit anywhere gives a square and locates the cutoff. -/
theorem square_and_cut_of_live {U V i : ℕ} {R : ℝ} (hv : 1 < V)
    (hR : 0 < R) (hR' : R < 1) (hR₂ : R ^ 2 * V = (U : ℝ)) (hit : LiveHit R V i) :
    (∃ m : ℤ, 4 * ((U : ℤ) * V) + 1 = m ^ 2) ∧
      (GenContFract.of R).dens i ^ 2 < (V : ℝ) ∧
        (V : ℝ) ≤ (GenContFract.of R).dens (i + 1) ^ 2 := by
  obtain ⟨⟨f, hs, hf⟩, hden⟩ := hit
  obtain ⟨C⟩ := Columns.of_stream hR hs
  obtain ⟨Q, ha, hz, _⟩ := C.advance hs hf
  have hA : 1 ≤ ⌊f.fr⁻¹⌋ :=
    IntFractPair.one_le_succ_nth_stream_b (IntFractPair.stream_succ_of_some hs hf)
  have hV : C.z * (Q.z + C.d) = 2 * (V : ℤ) := by
    rw [C.den, Q.den, C.prev] at hden
    change (C.z : ℝ) * ((Q.z : ℝ) + C.d) = 2 * (V : ℝ) at hden
    exact_mod_cast hden
  have hzn : 1 ≤ C.z := by have := C.pos; omega
  have hzw : C.z < Q.z := by
    by_contra! h
    have hl := le_mul_of_one_le_left C.pos.le hA
    have hd := C.nonneg
    have hzero : C.d = 0 := by omega
    have heq : Q.z = C.z := by omega
    rw [heq, (C.first hzero).1, hzero] at hV
    omega
  have hw : 1 < Q.z := hzn.trans_lt hzw
  have he := straddle hz ha (show ⌊f.fr⁻¹⌋ = ⌊f.fr⁻¹⌋ from rfl) (C.equation hs hf).2
  have h₁ := square_order hR hR₂ Q.low Q.pos
  have h₂ := square_order hR hR₂ (add_nonneg Q.low C.low) (add_pos Q.pos C.pos)
  have hmid :
      ((V : ℤ) * Q.a ^ 2 ≤ (U : ℤ) * Q.z ^ 2 ∧
        (U : ℤ) * (Q.z + C.z) ^ 2 ≤ (V : ℤ) * (Q.a + C.a) ^ 2) ∨
      ((U : ℤ) * Q.z ^ 2 ≤ (V : ℤ) * Q.a ^ 2 ∧
        (V : ℤ) * (Q.a + C.a) ^ 2 ≤ (U : ℤ) * (Q.z + C.z) ^ 2) := by
    rcases mul_nonpos_iff.mp he with h | h
    · exact Or.inr ⟨h₁.2 h.1, h₂.1 h.2⟩
    · exact Or.inl ⟨h₁.1 h.1, h₂.2 h.2⟩
  obtain ⟨_, heven, hsq⟩ := denominator_certificate hA hzn C.nonneg C.mono hzw
    C.low (C.high hR') Q.low (Q.strict hR' hw) hz ha C.det hV hmid
  have hb := crossing_of_even hzn C.nonneg C.mono hzw hA heven hz hV
    (by exact_mod_cast hv) (fun h => (C.first h).1)
  refine ⟨⟨_, hsq⟩, ?_⟩
  rw [C.den, Q.den]
  exact_mod_cast hb

/-- Specialization to a hit already located at the cutoff. -/
theorem square_of_hit {U V : ℕ} {R : ℝ} (hv : 1 < V) (hR : 0 < R) (hR' : R < 1)
    (hR₂ : R ^ 2 * V = (U : ℝ)) (hit : HasMiddleHit R V) :
    ∃ m : ℤ, 4 * ((U : ℤ) * V) + 1 = m ^ 2 := by
  obtain ⟨i, hl, hu, hden⟩ := hit
  exact (square_and_cut_of_live (i := i) hv hR hR' hR₂
    ⟨live_at_crossing hl hu, hden⟩).1

/-- The cutoff test is equivalent to one and only one hit anywhere. -/
theorem unique_position {U V : ℕ} {R : ℝ} (hv : 1 < V) (hR : 0 < R) (hR' : R < 1)
    (hR₂ : R ^ 2 * V = (U : ℝ)) :
    HasMiddleHit R V ↔ ∃! i : ℕ, LiveHit R V i := by
  have mono : Monotone (GenContFract.of R).dens :=
    monotone_nat_of_le_succ fun _ => of_den_mono
  have strict {i j : ℕ} (hi : LiveHit R V i) (hj : LiveHit R V j) : ¬i < j := by
    intro hij
    have hl := (square_and_cut_of_live hv hR hR' hR₂ hi).2.2
    have hu := (square_and_cut_of_live hv hR hR' hR₂ hj).2.1
    exact hu.not_ge (hl.trans (pow_le_pow_left₀ zero_le_of_den
      (mono (show i + 1 ≤ j by omega)) 2))
  constructor
  · rintro ⟨i, hl, hu, he⟩
    have hi : LiveHit R V i := ⟨live_at_crossing hl hu, he⟩
    refine ⟨i, hi, ?_⟩
    intro j hj
    exact le_antisymm (not_lt.mp (strict hi hj)) (not_lt.mp (strict hj hi))
  · rintro ⟨i, hi, _⟩
    obtain ⟨_, hl, hu⟩ := square_and_cut_of_live hv hR hR' hR₂ hi
    exact ⟨i, hl, hu, hi.2⟩

end Brocard.Draft.Middle
