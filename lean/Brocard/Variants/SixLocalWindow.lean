import Mathlib

/-!
Claim H1.5: among offsets from −36 to 36, only the seven squares pass the tests modulo 16, 9
and 5, which divide 6!.
-/

namespace Brocard.FactorialWindow

private def localSix (a q : ℕ) : Bool :=
  (List.range q).any (fun r => (r^2+36)%q == a%q)

/-- At n=6, the three factors 16,9,5 of 6! distinguish every offset
between −36 and 36 from the seven ordinary squares. The index encodes A+36. -/
theorem six_local_table (a : Fin 73) :
    (localSix a.val 16 && localSix a.val 9 && localSix a.val 5) =
      [36,37,40,45,52,61,72].contains a.val := by
  have all_values : ∀ b : Fin 73,
      (localSix b.val 16 && localSix b.val 9 && localSix b.val 5) =
      [36,37,40,45,52,61,72].contains b.val := by decide +kernel
  exact all_values a

end Brocard.FactorialWindow
