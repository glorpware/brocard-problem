import Mathlib

/-!
Claim I4.33. Start with the lower weight in each pair. If switching
all the pairs gains strictly more than the deficit, some prefix of
switches finishes strictly above the target with excess at most the
largest allowed increment.

Uncompiled draft. The prime pairs and the estimates on their weights
are inputs of the written construction.
-/

set_option autoImplicit false

namespace Brocard.Draft.Split

theorem swap_prefix {ι : Type*} (hi lo : ι → ℝ) (xs : List ι) {r d : ℝ}
    (hstep : ∀ i ∈ xs, hi i - lo i ≤ d)
    (hlo : (xs.map lo).sum ≤ r) (hhi : r < (xs.map hi).sum) :
    ∃ P Q : List ι, xs = P ++ Q ∧
      0 < (P.map hi).sum + (Q.map lo).sum - r ∧ (P.map hi).sum + (Q.map lo).sum - r ≤ d := by
  induction xs generalizing r with
  | nil =>
    simp only [List.map_nil, List.sum_nil] at hlo hhi
    exact (not_lt.mpr hlo hhi).elim
  | cons x xs ih =>
    rw [List.map_cons, List.sum_cons] at hlo hhi
    by_cases h : r < hi x + (xs.map lo).sum
    · refine ⟨[x], xs, rfl, ?_, ?_⟩
      · simpa using sub_pos.mpr h
      · have hu := hstep x (by simp)
        simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
        linarith only [hlo, hu]
    · obtain ⟨P, Q, he, hp, hq⟩ := ih (r := r - hi x)
        (fun i hi' => hstep i (List.mem_cons_of_mem x hi'))
        (by linarith only [not_lt.mp h]) (by linarith only [hhi])
      refine ⟨x :: P, Q, congrArg (List.cons x) he, ?_, ?_⟩
      · rw [List.map_cons, List.sum_cons]; linarith only [hp]
      · rw [List.map_cons, List.sum_cons]; linarith only [hq]

end Brocard.Draft.Split
