import Lean

/-!
Auxiliary integer proofs for the large-range T4 certificates.

A congruence x + T y = 0 modulo m, two short signed residues, and strict
bounds on their linear forms force x = y = 0. The multipliers need not
generate a full lattice. The last three lemmas bound the valuation gains
after allowing high-order errors in the two interpolation arguments.
The log maps, determinants as a whole, estimates and computations lie
outside this file. Standalone only, outside the project audit.
-/
namespace Brocard.DepthTransfer

theorem short_multiple {m z : Int} (hm : 0 < m)
    (hz : m ∣ z) (lo : -m < z) (hi : z < m) : z = 0 := by
  obtain ⟨k, rfl⟩ := hz
  by_cases h : k = 0
  · simp [h]
  by_cases hpos : 0 < k
  · have hh := Int.mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (Int.le_of_lt hm)
    simp at hh
    omega
  · have hh := Int.mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (Int.le_of_lt hm)
    simp at hh
    omega

theorem opposed_residues {m x y t h k a b : Int}
    (hm : 0 < m) (hx : m ∣ x + t*y)
    (ha : m ∣ h*t - a) (hb : m ∣ k*t + b)
    (hp : 0 < h) (hdet : 0 < h*b + k*a)
    (al : -m < h*x + a*y) (au : h*x + a*y < m)
    (bl : -m < k*x - b*y) (bu : k*x - b*y < m) :
    x = 0 ∧ y = 0 := by
  obtain ⟨r, hr⟩ := hx
  obtain ⟨s, hs⟩ := ha
  obtain ⟨u, hu⟩ := hb
  have e₁ : h*x + a*y = 0 := short_multiple hm ⟨h*r-s*y, by grind⟩ al au
  have e₂ : k*x - b*y = 0 := short_multiple hm ⟨k*r-u*y, by grind⟩ bl bu
  have prod : (h*b+k*a)*y = 0 := by
    calc
      _ = k*(h*x + a*y) - h*(k*x - b*y) := by grind
      _ = 0 := by simp [e₁, e₂]
  have hy := (Int.mul_eq_zero.mp prod).resolve_left (by omega)
  have hprod : h*x = 0 := by simpa [hy] using e₁
  exact ⟨(Int.mul_eq_zero.mp hprod).resolve_left (by omega), hy⟩

private theorem square_nonneg (v : Int) : 0 ≤ v*v := by
  by_cases h : 0 ≤ v
  · exact Int.mul_nonneg h h
  · have e := Int.mul_nonneg (show 0 ≤ -v by omega) (show 0 ≤ -v by omega)
    grind

/-- When D ≥ 2eK, t error rows leave valuation at least eK². -/
theorem row_error_cost {D K t e : Int} (hd : 2*e*K ≤ D) (ht : 0 ≤ t)
    (he : 0 ≤ e) : e*K^2 ≤ t*D + e*(K-t)^2 := by
  have hs := Int.mul_nonneg he (square_nonneg t)
  have hv := Int.mul_le_mul_of_nonneg_left hd ht
  grind

/-- A division-free squared penalty bound for h error rows. -/
theorem column_error_cost {u n v h d : Int} (hu : 0 ≤ u)
    (hh : 0 ≤ h) (hd : u*n-v ≤ d) :
    u*(u*n*(n-1)) - d^2 ≤ u*(u*(n-h)*(n-h-1) + 2*h*v) := by
  have hs := square_nonneg (u*h-d)
  have hp := Int.mul_nonneg (square_nonneg u) hh
  have hc := Int.mul_le_mul_of_nonneg_left hd (Int.mul_nonneg hu hh)
  grind

/-- A square completion for arbitrary determinant dimension and positive depth. -/
theorem weighted_cost {D K t e : Int} :
    4*e*D*K - D^2 ≤ 4*e*(t*D + e*(K-t)^2) := by
  have hs := square_nonneg (2*e*(K-t)-D)
  grind

end Brocard.DepthTransfer

#print axioms Brocard.DepthTransfer.short_multiple
#print axioms Brocard.DepthTransfer.opposed_residues
#print axioms Brocard.DepthTransfer.row_error_cost
#print axioms Brocard.DepthTransfer.column_error_cost
#print axioms Brocard.DepthTransfer.weighted_cost
