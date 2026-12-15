import drafts.SignedRadiusCompatibility

/-!
Claim U1.21. After one hit, two successive signed block tests detect the next two hits
provided the middle parameter also squares to one. For strictly increasing hits
$r_0,\dots,r_k$ at depth two with fixed effective sign and $p>2r_k+1$, one has
$r_k\ge r_0+3k$.

# Compatibility along chains of reflected radii

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the user explicitly requested further Lean sources without compilation.

The odd block from r to r+d+e factors through r+d. Its signed defect
therefore has an exact composition law. This gives both transitivity
for arbitrary integer divisibility and a cancellation equivalence at
odd prime powers. With an initial radius hit, adjacent block conditions
are an exact certificate for the next two radius hits.

At square depth, increasing chains of hits with one fixed effective sign
have gaps at least three while they remain inside the stated prime bound.
These are unconditional local constraints; no new Brocard solution or
global exclusion is asserted. Future verification requires the earlier
SignedRadiusCompatibility draft and its prerequisites.
-/

set_option autoImplicit false

namespace Brocard.PrimeJets.Draft.RadiusChainCompatibility

open Brocard.PrimeJets.Draft.RadiusSeparation
open Brocard.PrimeJets.Draft.SignedRadiusCompatibility

/-- The odd factors on two consecutive intervals multiply to the whole block. -/
theorem oddBlock_add (r d e : ℕ) :
    oddBlock r (d + e) = oddBlock r d * oddBlock (r + d) e := by
  induction e with
  | zero => simp [oddBlock]
  | succ e ih =>
    change (2 * (r + (d + e)) + 1) * oddBlock r (d + e) =
      oddBlock r d * ((2 * ((r + d) + e) + 1) * oddBlock (r + d) e)
    rw [ih]
    ring

/-- The shorter congruence controlling a transition between effective signs. -/
def blockDefect (r d : ℕ) (ε η : ℤ) : ℤ :=
  (oddBlock r d : ℤ) ^ 2 - ε * η * 4 ^ d

/-- The intermediate sign cancels when its square is one. -/
theorem block_defect_compose (r d e : ℕ) (ε η θ : ℤ) (hη : η ^ 2 = 1) :
    blockDefect r (d + e) ε θ =
      (oddBlock (r + d) e : ℤ) ^ 2 * blockDefect r d ε η +
        ε * η * 4 ^ d * blockDefect (r + d) e η θ := by
  unfold blockDefect
  rw [oddBlock_add, Nat.cast_mul, pow_add]
  linear_combination (ε * θ * (4 : ℤ) ^ d * 4 ^ e) * hη

/-- Vanishing of consecutive transition defects composes for every integer modulus. -/
theorem block_defect_dvd_compose {q ε η θ : ℤ} {r d e : ℕ} (hη : η ^ 2 = 1)
    (hleft : q ∣ blockDefect r d ε η)
    (hright : q ∣ blockDefect (r + d) e η θ) :
    q ∣ blockDefect r (d + e) ε θ := by
  rw [block_defect_compose r d e ε η θ hη]
  exact dvd_add
    (dvd_mul_of_dvd_right hleft ((oddBlock (r + d) e : ℤ) ^ 2))
    (dvd_mul_of_dvd_right hright (ε * η * 4 ^ d))

variable {p r d e j : ℕ} {ε η θ : ℤ}

/-- Given the first transition, the long transition is equivalent to the second one. -/
theorem block_defect_dvd_compose_iff (hp : p.Prime) (ho : p ≠ 2)
    (hε : ε ^ 2 = 1) (hη : η ^ 2 = 1)
    (hleft : (p : ℤ) ^ j ∣ blockDefect r d ε η) :
    (p : ℤ) ^ j ∣ blockDefect r (d + e) ε θ ↔
      (p : ℤ) ^ j ∣ blockDefect (r + d) e η θ := by
  constructor
  · intro hlong
    have hsub := dvd_sub hlong
      (dvd_mul_of_dvd_right hleft ((oddBlock (r + d) e : ℤ) ^ 2))
    have hid : blockDefect r (d + e) ε θ -
        (oddBlock (r + d) e : ℤ) ^ 2 * blockDefect r d ε η =
        ε * η * 4 ^ d * blockDefect (r + d) e η θ := by
      rw [block_defect_compose r d e ε η θ hη]
      ring
    rw [hid] at hsub
    have hunit (s : ℤ) (hs : s ^ 2 = 1) : IsUnit (s : ZMod (p ^ j)) := by
      have htwo : (s : ZMod (p ^ j)) * s = 1 := by
        rw [← Int.cast_mul, ← pow_two, hs, Int.cast_one]
      exact isUnit_of_mul_eq_one _ _ htwo
    have hfour : IsUnit ((4 : ZMod (p ^ j)) ^ d) := by
      rw [show (4 : ZMod (p ^ j)) = 2 ^ 2 by norm_num]
      exact ((two_unit hp ho j).pow 2).pow d
    rw [← Nat.cast_pow, ← ZMod.intCast_zmod_eq_zero_iff_dvd] at hsub ⊢
    push_cast at hsub ⊢
    exact (((hunit ε hε).mul (hunit η hη)).mul hfour).mul_right_eq_zero.mp hsub
  · intro hright
    exact block_defect_dvd_compose hη hleft hright

/-- After an initial hit, the two adjacent block tests exactly certify all three radii. -/
theorem three_radius_iff (hp : p.Prime) (ho : p ≠ 2)
    (hε : ε ^ 2 = 1) (hη : η ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε) :
    ((p : ℤ) ^ j ∣ radiusDefect (r + d) η ∧
      (p : ℤ) ^ j ∣ radiusDefect ((r + d) + e) θ) ↔
      ((p : ℤ) ^ j ∣ blockDefect r d ε η ∧
        (p : ℤ) ^ j ∣ blockDefect (r + d) e η θ) := by
  constructor
  · rintro ⟨hmid, hlast⟩
    exact ⟨(signed_radius_iff (r := r) (d := d) (η := η) hp ho hε hr).mp hmid,
      (signed_radius_iff (r := r + d) (d := e) (η := θ) hp ho hη hmid).mp hlast⟩
  · rintro ⟨hleft, hright⟩
    have hmid := (signed_radius_iff (r := r) (d := d) (η := η) hp ho hε hr).mpr hleft
    exact ⟨hmid,
      (signed_radius_iff (r := r + d) (d := e) (η := θ) hp ho hη hmid).mpr hright⟩

/-- Distinct square-depth hits with a fixed effective sign are at least three radii apart. -/
theorem same_sign_square_gap (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    {s : ℕ} (hrs : r < s) (hsize : 2 * s + 1 < p)
    (hr : (p : ℤ) ^ 2 ∣ radiusDefect r ε)
    (hs : (p : ℤ) ^ 2 ∣ radiusDefect s ε) : r + 3 ≤ s := by
  by_contra! hsmall
  have hgap : s - r = 1 ∨ s - r = 2 := by omega
  have heq : r + (s - r) = s := by omega
  have hlast : (p : ℤ) ^ 2 ∣ radiusDefect (r + (s - r)) ε := by
    simpa only [heq] using hs
  exact (no_nearby_radius_square_lifts (r := r) (d := s - r)
    hp ho hε hgap (by simpa only [heq] using hsize)) ⟨hr, hlast⟩

/-- Three same-sign square-depth hits have total span at least six. -/
theorem three_same_sign_square_span (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    {s t : ℕ} (hrs : r < s) (hst : s < t) (hsize : 2 * t + 1 < p)
    (hr : (p : ℤ) ^ 2 ∣ radiusDefect r ε)
    (hs : (p : ℤ) ^ 2 ∣ radiusDefect s ε)
    (ht : (p : ℤ) ^ 2 ∣ radiusDefect t ε) : r + 6 ≤ t := by
  have hfirst := same_sign_square_gap hp ho hε hrs (by omega) hr hs
  have hsecond := same_sign_square_gap hp ho hε hst hsize hs ht
  omega

/-- Every strictly increasing chain pays a gap of three at each square-depth step. -/
theorem same_sign_chain_span (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    (ρ : ℕ → ℕ) (k : ℕ) (hρ : StrictMono ρ) (hsize : 2 * ρ k + 1 < p)
    (hhit : ∀ i : ℕ, i ≤ k → (p : ℤ) ^ 2 ∣ radiusDefect (ρ i) ε) :
    ρ 0 + 3 * k ≤ ρ k := by
  have hgap : ∀ i : ℕ, i < k → ρ i + 3 ≤ ρ (i + 1) := by
    intro i hik
    have hlast := hρ.monotone (show i + 1 ≤ k by omega)
    exact same_sign_square_gap hp ho hε (hρ (Nat.lt_succ_self i))
      (by omega) (hhit i (by omega)) (hhit (i + 1) (by omega))
  have hspan : ∀ n : ℕ, n ≤ k → ρ 0 + 3 * n ≤ ρ n := by
    intro n
    induction n with
    | zero =>
      intro _
      simp
    | succ n ih =>
      intro hn
      have hprev := ih (by omega)
      have hnext := hgap n (by omega)
      omega
  exact hspan k le_rfl

end Brocard.PrimeJets.Draft.RadiusChainCompatibility
