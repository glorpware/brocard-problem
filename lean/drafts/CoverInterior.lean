import drafts.CoverFace

/-!
Claim B8.140. A combination of columns in a space of dimension q
with coefficients in [−1,1] can be preserved leaving at most q
coefficients strictly inside the interval.

Uncompiled draft. Repeated columns have separate indices.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

variable {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V] [Module.Finite ℝ V]

theorem few_interior (A : ι → V) (x : ι → ℝ) (hx : ∀ i, |x i| ≤ 1) :
    ∃ y : ι → ℝ, (∀ i, |y i| ≤ 1) ∧ (∑ i, y i • A i) = (∑ i, x i • A i) ∧
      (univ.filter fun i => |y i| < 1).card ≤ Module.finrank ℝ V := by
  classical
  let free := fun z : ι → ℝ => univ.filter fun i => |z i| < 1
  have ex : ∃ m : ℕ, ∃ y : ι → ℝ, (∀ i, |y i| ≤ 1) ∧
      (∑ i, y i • A i) = (∑ i, x i • A i) ∧ (free y).card = m :=
    ⟨_, x, hx, rfl, rfl⟩
  obtain ⟨y, hy, he, hsize⟩ := Nat.find_spec ex
  refine ⟨y, hy, he, ?_⟩
  let s := free y
  change s.card ≤ Module.finrank ℝ V
  by_contra! hbig
  have hdep : ¬LinearIndepOn ℝ A s := by
    intro h
    change LinearIndependent ℝ (fun i : s => A i.val) at h
    have hcard := h.fintype_card_le_finrank
    rw [Fintype.card_coe] at hcard
    exact hbig.not_ge hcard
  obtain ⟨g, hg, i, hi, hgi⟩ := not_linearIndepOn_finset_iff.mp hdep
  let v := fun j => if j ∈ s then g j else 0
  have hv : (∑ j, v j • A j) = 0 := by
    rw [← sum_subset (subset_univ s) (f := fun j => v j • A j)
      (fun j _ hj => by simp [v, hj])]
    refine Eq.trans ?_ hg
    exact sum_congr rfl fun j hj => by simp [v, hj]
  obtain ⟨t, _, hb, k, hk, hface⟩ := first_face s y v
    (fun j hj => (mem_filter.mp hj).2) ⟨i, hi, by simpa [v, hi] using hgi⟩
  let z := fun j => y j + t * v j
  have hout : ∀ j, j ∉ s → z j = y j := by
    intro j hj
    simp [z, v, hj]
  have hz : ∀ j, |z j| ≤ 1 := by
    intro j
    by_cases hj : j ∈ s
    · exact hb j hj
    · rw [hout j hj]; exact hy j
  have hz' : (∑ j, z j • A j) = ∑ j, x j • A j := by
    have h0 : (∑ j, (t * v j) • A j) = 0 := by
      simpa only [smul_sum, smul_smul, smul_zero] using congrArg (fun a : V => t • a) hv
    simp only [z, add_smul, sum_add_distrib, h0, add_zero, he]
  have hlt : free z ⊂ s := by
    constructor
    · intro j hj
      by_contra hn
      have hh : |z j| < 1 := (mem_filter.mp hj).2
      rw [hout j hn] at hh
      exact hn (mem_filter.mpr ⟨mem_univ _, hh⟩)
    · intro hs
      have hh : |z k| < 1 := (mem_filter.mp (hs hk)).2
      exact (ne_of_lt hh) hface
  have hmin : Nat.find ex ≤ (free z).card := Nat.find_min' ex ⟨z, hz, hz', rfl⟩
  exact (card_lt_card hlt).not_ge (hsize.le.trans hmin)

end Brocard.Draft.Cover
