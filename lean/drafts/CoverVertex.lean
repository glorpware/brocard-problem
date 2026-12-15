import drafts.CoverRow

/-!
Claim B8.141. In the remaining cube on q coordinates, q rows
with small centers have a simultaneous good vertex when 2q < 2^q.
This applies to q = 3 and q = 4.

Uncompiled draft. The large-center case uses nearest rounding.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

open Finset

theorem small_centers {q : ℕ} (a d : Fin q → ℝ) (b : Fin q → Fin q → ℝ)
    {m : ℝ} (hb : ∀ i j, |b i j| ≤ a j) (ha : ∀ j, m ≤ a j)
    (hd : ∀ i, |d i| ≤ m) (hq : q * 2 < 2 ^ q) :
    ∃ x : Fin q → Bool, ∀ i, |(∑ j, if x j then b i j else -b i j) - d i| ≤
      (∑ j, a j) - m := by
  classical
  let bad := fun i => univ.filter fun x : Fin q → Bool =>
    (∑ j, a j) - m < |(∑ j, if x j then b i j else -b i j) - d i|
  obtain ⟨x, hx⟩ := corner_left bad (fun i => row_card (b i) a (hb i) ha (hd i)) hq
  exact ⟨x, fun i => le_of_not_gt fun h => hx i (mem_filter.mpr ⟨mem_univ _, h⟩)⟩

end Brocard.Draft.Cover
