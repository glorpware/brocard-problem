import Mathlib

/-!
Claim W1.15. Suppose two adjacent factorial blocks have an algebraic
integer root in common after taking their mth powers and subtracting
one. Then both lengths are one and m is divisible by six. Conversely,
a primitive cube root gives a common complex root in that case.

Uncompiled draft of the common root criterion. In a number field containing
the root z, set v = −1−z. The lengths are a+1 and b+1. The left factors
are z, z−1, …, z−a, the right ones −v, 1−v, …, b−v. The input that z
is integral follows in the written proof from the monic block equation.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset NumberField

private noncomputable def tailNorm (a : ℕ) (z : ℂ) : ℝ :=
  ∏ i ∈ range a, ‖z - ((i : ℂ) + 1)‖

private theorem tail_gt {a : ℕ} {z : ℂ} (ha : 0 < a) (hz : z.re < 0) :
    1 < tailNorm a z := by
  change 1 < ∏ i ∈ range a, ‖z - ((i : ℂ) + 1)‖
  calc
    (1 : ℝ) = ∏ _i ∈ range a, (1 : ℝ) := by simp
    _ < _ := by
      refine prod_lt_prod_of_nonempty (fun _ _ => zero_lt_one) (fun i _ => ?_)
        ⟨0, mem_range.mpr ha⟩
      rw [norm_sub_rev]
      apply lt_of_lt_of_le _ (Complex.re_le_norm _)
      simp only [Complex.sub_re, Complex.add_re, Complex.one_re, Complex.natCast_re]
      linarith [(Nat.cast_nonneg i : 0 ≤ (i : ℝ))]

private theorem left_strip {a b : ℕ} {z w : ℂ} (hs : z + w = -1)
    (hz : ‖z‖ * tailNorm a z = 1) (hw : ‖w‖ * tailNorm b w = 1) : z.re < 0 := by
  by_contra! he
  have hn : z ≠ 0 := by
    intro h
    simp [h] at hz
  have hn' := Complex.normSq_pos.mpr hn
  have heq : w = -(z + 1) := by
    rw [eq_neg_iff_add_eq_zero, ← add_assoc, add_comm w z, hs, neg_add_cancel]
  have hw' : 1 < ‖w‖ := by
    rw [heq, norm_neg]
    have ht := Complex.norm_mul_self_eq_normSq (z + 1)
    simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.one_re,
      Complex.one_im] at ht hn'
    nlinarith only [he, ht, hn', norm_nonneg (z + 1)]
  have hwre : w.re < 0 := by
    rw [heq, Complex.neg_re, Complex.add_re, Complex.one_re]
    linarith
  have htail : 1 ≤ tailNorm b w := by
    rcases b.eq_zero_or_pos with hb | hb
    · simp [hb, tailNorm]
    exact (tail_gt hb hwre).le
  exact (not_le_of_gt hw') ((le_mul_of_one_le_right (norm_nonneg w) htail).trans hw.le)

private theorem no_tail {K : Type*} [Field K] [NumberField K] (z v : 𝓞 K)
    {a b : ℕ} (hs : (z : K) + (v : K) = -1)
    (hz : ∀ φ : K →+* ℂ, ‖φ z‖ * tailNorm a (φ z) = 1)
    (hv : ∀ φ : K →+* ℂ, ‖φ v‖ * tailNorm b (φ v) = 1) : a = 0 := by
  by_contra han
  obtain ⟨w⟩ := (inferInstance : Nonempty (InfinitePlace K))
  have hz0 : z ≠ 0 := by
    intro h
    have hh := hz w.embedding
    simp [h] at hh
  have ht (t : InfinitePlace K) : t z < 1 := by
    let φ := t.embedding
    have hφ : φ z + φ v = -1 := by
      simpa only [map_add, map_neg, map_one] using congrArg φ hs
    have htail := tail_gt (Nat.pos_of_ne_zero han) (left_strip hφ (hz φ) (hv φ))
    rw [← t.norm_embedding_eq]
    have hh := hz φ
    change ‖φ z‖ < 1
    exact lt_of_not_ge fun hn =>
      (not_le_of_gt htail) ((le_mul_of_one_le_left (zero_le_one.trans htail.le) hn).trans hh.le)
  exact (ht w).not_ge (InfinitePlace.one_le_of_lt_one hz0 (fun {_} _ => ht _))

private theorem unit_norm {m : ℕ} (hm : 0 < m) {z : ℂ} (h : z ^ m = 1) :
    ‖z‖ = 1 := by
  apply (pow_eq_one_iff_of_nonneg (norm_nonneg z) hm.ne').mp
  rw [← norm_pow, h, norm_one]

private theorem circle_order {z : ℂ} {m : ℕ} (hm : 0 < m)
    (hz : z ^ m = 1) (hw : (z + 1) ^ m = 1) : 6 ∣ m := by
  have h₁ := Complex.norm_mul_self_eq_normSq z
  have h₂ := Complex.norm_mul_self_eq_normSq (z + 1)
  rw [unit_norm hm hz, Complex.normSq_apply] at h₁
  rw [unit_norm hm hw, Complex.normSq_apply, Complex.add_re, Complex.add_im,
    Complex.one_re, Complex.one_im] at h₂
  have he : 2 * z.re + 1 = 0 := by linarith only [h₁, h₂]
  have hr : z + 1 = -(z ^ 2) := by
    ext
    · simp only [pow_two, Complex.add_re, Complex.one_re, Complex.neg_re, Complex.mul_re]
      nlinarith only [h₁, he, congrArg (fun t => t * z.re) he]
    · simp only [pow_two, Complex.add_im, Complex.one_im, Complex.neg_im, Complex.mul_im]
      nlinarith only [congrArg (fun t => t * z.im) he]
  have h3 : z ^ 3 = 1 := by
    calc
      _ = z * (-(z + 1)) := by rw [hr, neg_neg]; ring
      _ = -(z ^ 2) - z := by ring
      _ = 1 := by rw [← hr]; ring
  have hn : z ≠ 1 := by
    intro h
    norm_num [h] at he
  have hd : 3 ∣ m := by
    have ho : orderOf z = 3 := orderOf_eq_prime h3 hn
    rw [← ho]
    exact orderOf_dvd_of_pow_eq_one hz
  have h2 : (-1 : ℂ) ^ m = 1 := by
    rw [hr, neg_eq_neg_one_mul, mul_pow, ← pow_mul, mul_comm 2 m, pow_mul, hz,
      one_pow, mul_one] at hw
    exact hw
  have hd' : 2 ∣ m := by
    have ho : orderOf (-1 : ℂ) = 2 := orderOf_eq_prime (by norm_num) (by norm_num)
    rw [← ho]
    exact orderOf_dvd_of_pow_eq_one h2
  exact (show Nat.Coprime 2 3 by decide).mul_dvd_of_dvd_of_dvd hd' hd

/-- All algebraic integer common roots occur at unit gaps and sixth powers. -/
theorem common_root_gaps {K : Type*} [Field K] [NumberField K] (z v : 𝓞 K)
    {a b m : ℕ} (hm : 0 < m) (hs : (z : K) + (v : K) = -1)
    (hf : ((z : K) * ∏ i ∈ range a, ((z : K) - ((i : K) + 1))) ^ m = 1)
    (hg : (-(v : K) * ∏ i ∈ range b, (-((v : K) - ((i : K) + 1)))) ^ m = 1) :
    a = 0 ∧ b = 0 ∧ 6 ∣ m := by
  have hz (φ : K →+* ℂ) : ‖φ z‖ * tailNorm a (φ z) = 1 := by
    have h := congrArg φ hf
    rw [map_pow, map_one] at h
    simpa only [tailNorm, map_mul, map_prod, map_sub, map_add, map_natCast, map_one,
      norm_mul, norm_prod] using unit_norm hm h
  have hv (φ : K →+* ℂ) : ‖φ v‖ * tailNorm b (φ v) = 1 := by
    have h := congrArg φ hg
    rw [map_pow, map_one] at h
    simpa only [tailNorm, map_mul, map_prod, map_sub, map_add, map_natCast, map_one,
      map_neg, norm_mul, norm_prod, norm_neg] using unit_norm hm h
  have ha := no_tail z v hs hz hv
  have hb := no_tail v z ((add_comm _ _).trans hs) hv hz
  refine ⟨ha, hb, ?_⟩
  have he : (z : K) + 1 = -(v : K) := by
    rw [eq_neg_iff_add_eq_zero, add_right_comm, hs, neg_add_cancel]
  obtain ⟨w⟩ := (inferInstance : Nonempty (InfinitePlace K))
  apply circle_order (z := w.embedding z) hm
  · simpa only [ha, range_zero, prod_empty, mul_one, map_pow, map_one] using
      congrArg w.embedding hf
  · have hg' : (-(v : K)) ^ m = 1 := by simpa [hb] using hg
    rw [← he] at hg'
    simpa only [map_pow, map_add, map_one] using congrArg w.embedding hg'

/-- The same polynomial identity supplies the exceptional pair over a prime field. -/
theorem sixth_pair {R : Type*} [CommRing R] {z : R} {m : ℕ}
    (hz : z ^ 2 + z + 1 = 0) (hm : 6 ∣ m) : z ^ m = 1 ∧ (z + 1) ^ m = 1 := by
  have h3 : z ^ 3 = 1 := by
    calc
      _ = 1 + (z ^ 2 + z + 1) * (z - 1) := by ring
      _ = 1 := by rw [hz, zero_mul, add_zero]
  have h6 : z ^ 6 = 1 := by rw [show (6 : ℕ) = 3 * 2 by decide, pow_mul, h3, one_pow]
  have h : z + 1 = -(z ^ 2) := by
    rw [eq_neg_iff_add_eq_zero, add_comm, ← add_assoc, hz]
  have hw : (z + 1) ^ 6 = 1 := by
    calc
      _ = (z ^ 6) ^ 2 := by rw [h]; ring
      _ = 1 := by rw [h6, one_pow]
  obtain ⟨k, rfl⟩ := hm
  constructor
  · rw [pow_mul, h6, one_pow]
  · rw [pow_mul, hw, one_pow]

theorem exceptional_complex_root {m : ℕ} (hm : 6 ∣ m) :
    ∃ z : ℂ, z ^ m = 1 ∧ (z + 1) ^ m = 1 := by
  let z := Complex.exp (2 * Real.pi * Complex.I / 3)
  have hz : IsPrimitiveRoot z 3 := by simpa [z] using Complex.isPrimitiveRoot_exp 3 (by decide)
  have h := hz.geom_sum_eq_zero (by decide)
  refine ⟨z, sixth_pair ?_ hm⟩
  simpa [sum_range_succ, add_assoc, add_comm, add_left_comm] using h

end Brocard.Draft.FactorialGaps
