import Brocard.Modular.SignedReflection

/-!
Claim U1.19. Two hits at $r,r+d$ with the same effective sign and $d>0$ require
$p^j\le B+2^d$. At depth two, if $p>2(r+d)+1$, gaps one and two are impossible.

# Separation of two reflected radii at a fixed prime

Draft proof source. Not compiled or axiom-audited, at the user's request.
This file is deliberately outside the generated `Brocard` import root.

Write `L r = (2r-1)!!`. For one fixed sign `ε` with `ε^2 = 1`, put
`D r = (L r)^2 - ε * 4^r`. If two radii `r` and `r+d` vanish modulo
the same odd prime power, the intervening odd product `M` satisfies
`p^j ∣ M^2 - 4^d`. For a positive gap `d`, consequently `p^j ≤ M + 2^d`.

At depth two this excludes gaps one and two when `p > 2(r+d)+1`.
The sign must stay fixed between the two radii; merely repeating the
same argument of `centralConstant` would not express that condition.
These are unconditional local statements, not a classification of
Brocard solutions. They extend the transfer identities already in
`Brocard.Modular.SignedReflection` and question 4 of `lean-ideas.md`.
-/

set_option autoImplicit false

namespace Brocard.PrimeJets.Draft.RadiusSeparation

/-- The odd factors between radii `r` and `r+d`. -/
def oddBlock (r : ℕ) : ℕ → ℕ
  | 0 => 1
  | d + 1 => (2 * (r + d) + 1) * oddBlock r d

/-- The double factorial splits at any radius. -/
theorem oddProduct_add (r d : ℕ) :
    oddProduct (r + d) = oddBlock r d * oddProduct r := by
  induction d with
  | zero => simp [oddBlock]
  | succ d ih =>
    rw [show r + (d + 1) = (r + d) + 1 by omega,
      oddProduct_succ, oddBlock, ih]
    ring

theorem oddBlock_odd (r d : ℕ) : Odd (oddBlock r d) := by
  induction d with
  | zero => exact ⟨0, rfl⟩
  | succ d ih =>
    rw [oddBlock]
    exact Odd.mul ⟨r + d, rfl⟩ ih

/-- A central defect with the center's effective sign held fixed. -/
def radiusDefect (r : ℕ) (ε : ℤ) : ℤ :=
  (oddProduct r : ℤ) ^ 2 - ε * 4 ^ r

/-- Adapter to the existing signed central constant. -/
theorem radiusDefect_centralConstant (r : ℕ) (e : ℤ) :
    radiusDefect r ((-1) ^ r * e) = centralConstant r e := by
  rfl

/-- Subtracting the first defect cancels the double factorial. -/
theorem radiusDefect_transfer (r d : ℕ) (ε : ℤ) :
    radiusDefect (r + d) ε - (oddBlock r d : ℤ) ^ 2 * radiusDefect r ε =
      ε * 4 ^ r * ((oddBlock r d : ℤ) ^ 2 - 4 ^ d) := by
  unfold radiusDefect
  rw [oddProduct_add, Nat.cast_mul, pow_add]
  ring

variable {p r d j : ℕ} {ε : ℤ}

/-- Every common odd prime-power divisor passes to the shorter block. -/
theorem common_radius_dvd (hp : p.Prime) (ho : p ≠ 2)
    (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε)
    (hrd : (p : ℤ) ^ j ∣ radiusDefect (r + d) ε) :
    (p : ℤ) ^ j ∣ (oddBlock r d : ℤ) ^ 2 - 4 ^ d := by
  have hsub := dvd_sub hrd (dvd_mul_of_dvd_right hr ((oddBlock r d : ℤ) ^ 2))
  rw [radiusDefect_transfer] at hsub
  have hεu : IsUnit (ε : ZMod (p ^ j)) := by
    have h2 : (ε : ZMod (p ^ j)) * ε = 1 := by
      rw [← Int.cast_mul, ← pow_two, hε, Int.cast_one]
    exact isUnit_of_mul_eq_one _ _ h2
  have h4 : IsUnit ((4 : ZMod (p ^ j)) ^ r) := by
    rw [show (4 : ZMod (p ^ j)) = 2 ^ 2 by norm_num]
    exact ((two_unit hp ho j).pow 2).pow r
  rw [← Nat.cast_pow, ← ZMod.intCast_zmod_eq_zero_iff_dvd] at hsub ⊢
  push_cast at hsub ⊢
  exact (hεu.mul h4).mul_right_eq_zero.mp hsub

/-- Opposite parity prevents the two factors from vanishing as integers. -/
theorem common_radius_bound (hp : p.Prime) (ho : p ≠ 2)
    (hd : 0 < d) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε)
    (hrd : (p : ℤ) ^ j ∣ radiusDefect (r + d) ε) :
    p ^ j ≤ oddBlock r d + 2 ^ d := by
  have htwo : ¬ p ∣ 2 ^ d := fun h =>
    ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow h))
  apply odd_difference_bound hp ho (oddBlock_odd r d)
    (even_two.pow_of_ne_zero hd.ne') htwo
  rw [Nat.cast_pow, Nat.cast_ofNat, ← pow_mul, mul_comm d 2, pow_mul]
  norm_num
  exact common_radius_dvd hp ho hε hr hrd

/-- Depth two cannot recur at a radius gap of one or two inside the center. -/
theorem no_nearby_radius_square_lifts (hp : p.Prime) (ho : p ≠ 2)
    (hε : ε ^ 2 = 1) (hd : d = 1 ∨ d = 2)
    (hsize : 2 * (r + d) + 1 < p) :
    ¬ ((p : ℤ) ^ 2 ∣ radiusDefect r ε ∧
      (p : ℤ) ^ 2 ∣ radiusDefect (r + d) ε) := by
  rintro ⟨hr, hrd⟩
  rcases hd with rfl | rfl
  · have hbound := common_radius_bound hp ho (by decide : 0 < 1) hε hr hrd
    have hmin : 2 * r + 3 ≤ p := by omega
    have hsq := Nat.mul_le_mul hmin hmin
    norm_num [oddBlock, pow_two] at hbound
    nlinarith [Nat.zero_le (r * r)]
  · have hbound := common_radius_bound hp ho (by decide : 0 < 2) hε hr hrd
    have hmin : 2 * r + 5 ≤ p := by omega
    have hsq := Nat.mul_le_mul hmin hmin
    norm_num [oddBlock, pow_two] at hbound
    nlinarith

end Brocard.PrimeJets.Draft.RadiusSeparation
