import Init

/-!
# Integer auxiliary certificates for the D3 local Wronskian study

This standalone file uses Lean 4.24.0 core only. It proves exact integer
polynomial identities and integer positivity of two reciprocal polynomials.
It does not define the analytic functions f_J, identify their Wronskians,
prove real-interval positivity, establish the ECT statements, or formalize
the complete Padé research theorem. The research note supplies those
separate mathematical arguments.

The audit commands below print the actual dependencies of every exported
theorem. There are no additional axioms or admitted proof holes here.
-/

namespace Brocard.PadeLocalCertificates

/-- Horner evaluation of a polynomial with natural-number coefficients. -/
def evalNatCoeffs : List Nat → Int → Int
  | [], _ => 0
  | c :: cs, y => (c : Int) + y * evalNatCoeffs cs y

/-- Nonnegative coefficients give a nonnegative value at nonnegative integers. -/
theorem evalNatCoeffs_nonneg (coefficients : List Nat) (y : Int) (hy : 0 ≤ y) :
    0 ≤ evalNatCoeffs coefficients y := by
  induction coefficients with
  | nil => simp [evalNatCoeffs]
  | cons c cs ih =>
      exact Int.add_nonneg (Int.natCast_nonneg c) (Int.mul_nonneg hy ih)

/-- A positive constant coefficient makes that value strictly positive. -/
theorem evalNatCoeffs_pos (head : Nat) (tail : List Nat) (y : Int)
    (hhead : 0 < head) (hy : 0 ≤ y) :
    0 < evalNatCoeffs (head :: tail) y := by
  have hcast : (0 : Int) < head := by omega
  have htail := Int.mul_nonneg hy (evalNatCoeffs_nonneg tail y hy)
  simp only [evalNatCoeffs]
  omega

/-- The integer reciprocal polynomial of H_3 from the research note. -/
def j3Reciprocal (n : Int) : Int :=
  4 * n^8 - 96 * n^7 + 808 * n^6 - 3480 * n^5 + 8730 * n^4
    - 13284 * n^3 + 12042 * n^2 - 5940 * n + 1215

/-- The integer reciprocal polynomial of H_4 from the research note. -/
def j4Reciprocal (n : Int) : Int :=
  100 * n^12 - 3040 * n^11 + 41160 * n^10 - 329000 * n^9
    + 1731770 * n^8 - 6329820 * n^7 + 16481530 * n^6
    - 30807100 * n^5 + 41020335 * n^4 - 37924800 * n^3
    + 23086080 * n^2 - 8294400 * n + 1327104

/-- Exact translation of the index-three reciprocal polynomial. -/
theorem j3_translation (y : Int) :
    j3Reciprocal (y + 13) =
      evalNatCoeffs
        [69138959, 137695364, 70125826, 17267668, 2445970,
         210968, 11000, 320, 4] y := by
  simp [j3Reciprocal, evalNatCoeffs]
  grind

/-- Exact translation of the index-four reciprocal polynomial. -/
theorem j4_translation (y : Int) :
    j4Reciprocal (y + 7) =
      evalNatCoeffs
        [1647138159, 6617259360, 10592531820, 9531101520,
         5518621485, 2197336860, 622116630, 126870100,
         18563270, 1905400, 130480, 5360, 100] y := by
  simp [j4Reciprocal, evalNatCoeffs]
  grind

/-- The index-three reciprocal polynomial is positive at every integer n≥13. -/
theorem j3_positive (n : Int) (hn : 13 ≤ n) : 0 < j3Reciprocal n := by
  have hy : 0 ≤ n - 13 := by omega
  have hshift : n = (n - 13) + 13 := by omega
  rw [hshift, j3_translation]
  exact evalNatCoeffs_pos 69138959
    [137695364, 70125826, 17267668, 2445970, 210968, 11000, 320, 4]
    (n - 13) (by decide) hy

/-- The index-four reciprocal polynomial is positive at every integer n≥7. -/
theorem j4_positive (n : Int) (hn : 7 ≤ n) : 0 < j4Reciprocal n := by
  have hy : 0 ≤ n - 7 := by omega
  have hshift : n = (n - 7) + 7 := by omega
  rw [hshift, j4_translation]
  exact evalNatCoeffs_pos 1647138159
    [6617259360, 10592531820, 9531101520, 5518621485, 2197336860,
     622116630, 126870100, 18563270, 1905400, 130480, 5360, 100]
    (n - 7) (by decide) hy

/-- The completed-square moment identity, with all denominators cleared. -/
theorem moment_identity (s1 s2 s3 M : Int) :
    9 * (s1^4 + 12*s2^2 - 16*s1*s3) - s1^2*M^2 =
      s1^2*(3*s1 - 7*M)*(3*s1 + 7*M)
        + 12*(3*s2 - 2*s1*M)^2 + 144*s1*(M*s2 - s3) := by
  grind

#print axioms evalNatCoeffs_nonneg
#print axioms evalNatCoeffs_pos
#print axioms j3_translation
#print axioms j4_translation
#print axioms j3_positive
#print axioms j4_positive
#print axioms moment_identity

end Brocard.PadeLocalCertificates
