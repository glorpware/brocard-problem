import Brocard.Variants.EvenProductCertificate

/-!
Claim H3.10.

Length twelve: the product of twelve consecutive positive integers, plus one,
is never square.  A polynomial approximation at scale two excludes every
start at least 88.  The remaining 87 starts have explicit square brackets,
checked by the Lean kernel.
-/

namespace Brocard.Windows

/-- One below twice the polynomial part of the square-root expansion. -/
def twelveApprox (a : ℕ) :=
  2*a^6 + 66*a^5 + 836*a^4 + 5082*a^3 + 14993*a^2 + 18513*a + 4850

/-- An exact tail certificate; the shift by 88 makes every lower-gap
coefficient positive. -/
theorem twelve_bracket (a : ℕ) (ha : 88 ≤ a) :
    (twelveApprox a)^2 < 4*(a.ascFactorial 12+1) ∧
    4*(a.ascFactorial 12+1) < (twelveApprox a+1)^2 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp [twelveApprox, Nat.ascFactorial]
  constructor <;> ring_nf <;> omega

private def twelveSmallRoot (a : ℕ) : ℕ :=
  [
  1, 21886, 78911, 208780, 466846, 933693, 1721645, 2981976,
  4912833, 7767871, 11865620, 17599558, 25448919, 35990207, 49909438, 68015099,
  91251831, 120714826, 157664948, 203544572, 259994148, 328869475, 412259704, 512506060,
  632221280, 774309770, 941988491, 1138808556, 1368677547, 1635882561, 1945113966, 2301489883,
  2710581382, 3178438408, 3711616417, 4317203737, 5002849648, 5776793183, 6647892644, 7625655848,
  8720271083, 9942638789, 11304403958, 12817989254, 14496628853, 16354403003, 18406273304, 20668118708,
  23156772239, 25890058434, 28886831499, 32167014195, 35751637434, 39662880600, 43924112589, 48559933569,
  53596217460, 59060155134, 64980298335, 71386604319, 78310481214, 85784834100, 93844111809, 102524354445,
  111863241624, 121900141434, 132676160115, 144234192459, 156618972930, 169877127504, 184057226229, 199209836505,
  215387577084, 232645172790, 251039509959, 270629692599, 291477099270, 313645440684, 337200818025, 362211781989,
  388749392544, 416887279410, 446701703259, 478271617635, 511678731594, 547007573064, 584345552925, 623783029809
  ][a]?.getD 0

private theorem twelve_small : ∀ a : Fin 88, 0 < a.val →
    ((twelveSmallRoot a)^2 < a.val.ascFactorial 12+1 ∧
     a.val.ascFactorial 12+1 < (twelveSmallRoot a+1)^2) := by decide +kernel

/-- The complete classification at length twelve: no positive start. -/
theorem twelve_no_solution (a y : ℕ) (ha : 0 < a) :
    a.ascFactorial 12 + 1 ≠ y^2 := by
  by_cases hbig : 88 ≤ a
  · obtain ⟨hl,hu⟩ := twelve_bracket a hbig
    exact not_square_of_scaled_bracket (a.ascFactorial 12+1) 2 (twelveApprox a) y hl hu
  · intro he
    obtain ⟨hl,hu⟩ := twelve_small ⟨a,by omega⟩ ha
    change (twelveSmallRoot a)^2 < a.ascFactorial 12+1 at hl
    change a.ascFactorial 12+1 < (twelveSmallRoot a+1)^2 at hu
    exact no_square_between (he ▸ hl) (he ▸ hu)

end Brocard.Windows
