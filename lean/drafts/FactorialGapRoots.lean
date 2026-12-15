import Mathlib

/-!
Claim W1.12. Fix a prime modulus and positive integers m and d. A fixed
nonzero residue of the mth power of the factorial gives at most m d
pairs at gap d. For a set of nonzero factorial residues, the corresponding
bound is d times the size of the quotient set.

Uncompiled draft. The polynomial for the next d factors is Mathlib's
ascending Pochhammer polynomial evaluated at i+1.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset Polynomial

variable {p d : ℕ}

private theorem factorial_lt_prime (hp : p.Prime) {i : ℕ}
    (hi : (i.factorial : ZMod p) ≠ 0) : i < p :=
  lt_of_not_ge fun h => hi ((ZMod.natCast_eq_zero_iff _ _).mpr (Nat.dvd_factorial hp.pos h))

private theorem starts_bound (hp : p.Prime) (s : Finset ℕ) {m : ℕ} (hm : 0 < m)
    (hd : 0 < d) (c : ZMod p) (hsmall : ∀ i ∈ s, i < p)
    (he : ∀ i ∈ s, ((i + 1).ascFactorial d : ZMod p) ^ m = c) :
    s.card ≤ m * d := by
  letI : Fact p.Prime := ⟨hp⟩
  let F : (ZMod p)[X] := ascPochhammer (ZMod p) d ^ m - C c
  have hdeg : F.natDegree = m * d := by
    dsimp only [F]
    rw [natDegree_sub_C, natDegree_pow, ascPochhammer_natDegree]
  have hne : F ≠ 0 := by
    intro h
    rw [h, natDegree_zero] at hdeg
    exact (Nat.mul_pos hm hd).ne hdeg
  let f (i : ℕ) := ((i + 1 : ℕ) : ZMod p)
  have hc : (s.image f).card = s.card := by
    apply card_image_iff.mpr
    intro i hi j hj hij
    have h := (ZMod.natCast_eq_natCast_iff (i + 1) (j + 1) p).mp hij
    exact (Nat.ModEq.add_right_cancel' 1 h).eq_of_lt_of_lt (hsmall i hi) (hsmall j hj)
  rw [← hc, ← hdeg]
  apply card_le_degree_of_subset_roots
  intro r hr
  obtain ⟨i, hi, rfl⟩ := mem_image.mp (show r ∈ s.image f from hr)
  apply (mem_roots hne).mpr
  rw [IsRoot.def]
  dsimp only [F, f]
  rw [eval_sub, eval_pow, eval_C, ascPochhammer_nat_eq_natCast_ascFactorial, he i hi, sub_self]

theorem powered_gap (hp : p.Prime) (T : Finset ℕ) {m : ℕ} (hm : 0 < m)
    (hd : 0 < d) {z : ZMod p} (hz : z ≠ 0)
    (hh : ∀ i ∈ T, (i.factorial : ZMod p) ^ m = z) :
    (T.filter fun i => i + d ∈ T).card ≤ m * d := by
  letI : Fact p.Prime := ⟨hp⟩
  apply starts_bound hp _ hm hd 1
  · intro i hi
    apply factorial_lt_prime hp
    intro h
    have he := hh i (mem_filter.mp hi).1
    rw [h, zero_pow hm.ne'] at he
    exact hz he.symm
  · intro i hi
    obtain ⟨hi, hj⟩ := mem_filter.mp hi
    have h := hh (i + d) hj
    rw [← Nat.factorial_mul_ascFactorial, Nat.cast_mul, mul_pow, hh i hi] at h
    exact mul_left_cancel₀ hz (h.trans (mul_one z).symm)

/-- Denominators in A are assumed nonzero. -/
def ratios (A : Finset (ZMod p)) : Finset (ZMod p) :=
  (A ×ˢ A).image fun t => t.2 * (t.1)⁻¹

theorem set_gap (hp : p.Prime) (T : Finset ℕ) (hd : 0 < d)
    (A : Finset (ZMod p)) (hz : 0 ∉ A) (hh : ∀ i ∈ T, (i.factorial : ZMod p) ∈ A) :
    (T.filter fun i => i + d ∈ T).card ≤ (ratios A).card * d := by
  letI : Fact p.Prime := ⟨hp⟩
  let S (c : ZMod p) := T.filter fun i => ((i + 1).ascFactorial d : ZMod p) = c
  have hne {i : ℕ} (hi : i ∈ T) : (i.factorial : ZMod p) ≠ 0 := by
    intro h
    exact hz (h ▸ hh i hi)
  have hsub : (T.filter fun i => i + d ∈ T) ⊆ (ratios A).biUnion S := by
    intro i hi
    obtain ⟨hi, hj⟩ := mem_filter.mp hi
    let x := (i.factorial : ZMod p)
    let y := ((i + d).factorial : ZMod p)
    have hc : y / x ∈ ratios A :=
      mem_image.mpr ⟨(x, y), mem_product.mpr ⟨hh i hi, hh _ hj⟩, (div_eq_mul_inv _ _).symm⟩
    refine mem_biUnion.mpr ⟨_, hc, mem_filter.mpr ⟨hi, ?_⟩⟩
    apply (eq_div_iff (hne hi)).mpr
    dsimp only [x, y]
    rw [← Nat.factorial_mul_ascFactorial, Nat.cast_mul, mul_comm]
  apply (card_le_card hsub).trans
  apply card_biUnion_le_card_mul _ _ _
  intro c _
  have hs : ∀ i ∈ S c, i < p := fun i hi =>
    factorial_lt_prime hp (hne (mem_filter.mp hi).1)
  simpa only [one_mul] using starts_bound hp (S c) (m := 1) (by decide) hd c hs
    (fun i hi => by rw [pow_one]; exact (mem_filter.mp hi).2)

end Brocard.Draft.FactorialGaps
