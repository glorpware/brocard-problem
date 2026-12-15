import drafts.ReflectedGapCertificates
import Brocard.Modular.WilsonOffset

/-!
Claim U1.26. Suppose that p is an odd prime. An index x in the lower
half is a hit if p² divides the factorial successors at both x and its
reflection p - 1 - x. Any two distinct hits are at least 18 apart,
including when one is the midpoint.

Uncompiled draft. Wilson's theorem supplies the parity.
-/

set_option autoImplicit false

namespace Brocard.Draft.ReflectedGap

private theorem residue {p a : ℕ} (h : p ^ 2 ∣ a + 1) : (a : ZMod p) = -1 := by
  have hd : p ∣ a + 1 := (dvd_pow_self p (by decide : 2 ≠ 0)).trans h
  have he := (ZMod.natCast_eq_zero_iff _ _).mpr hd
  rw [Nat.cast_add, Nat.cast_one] at he
  exact eq_neg_of_add_eq_zero_left he

theorem hit_odd {p x : ℕ} (hp : p.Prime) (ho : 2 < p) (hu : x < p)
    (hx : p ^ 2 ∣ x.factorial + 1)
    (hr : p ^ 2 ∣ (p - 1 - x).factorial + 1) : Odd x := by
  letI : Fact (2 < p) := ⟨ho⟩
  rcases Nat.even_or_odd x with he | he
  · have hw := Brocard.wilson_tail_mul (n := p - 1 - x) (k := x) hp (by omega)
    simp only [residue hr, residue hx, pow_succ, he.neg_one_pow, neg_mul_neg, one_mul] at hw
    exact (ZMod.neg_one_ne_one hw.symm).elim
  · exact he

private theorem same_residue {p a b : ℕ} (ha : p ^ 2 ∣ a + 1)
    (hb : p ^ 2 ∣ b + 1) : a ≡ b [MOD p ^ 2] :=
  Nat.ModEq.add_right_cancel' 1
    ((Nat.modEq_zero_iff_dvd.mpr ha).trans (Nat.modEq_zero_iff_dvd.mpr hb).symm)

/-- Equalities across the reflected blocks suffice once the parity is known. -/
theorem even_gap {p x y : ℕ} (hp : p.Prime) (hxy : x < y) (hu : 2 * y < p)
    (he : Even (y - x)) (h₁ : x.factorial ≡ y.factorial [MOD p ^ 2])
    (h₂ : (p - 1 - y).factorial ≡ (p - 1 - x).factorial [MOD p ^ 2]) :
    18 ≤ y - x := by
  obtain ⟨m, hm⟩ := he
  let z := p - 1 - y
  have hy : y = x + 2 * m := by omega
  have hz : p - 1 - x = z + 2 * m := by unfold z; omega
  rw [hy] at h₁
  rw [hz] at h₂
  have hxz : x < z := by unfold z; omega
  have hs : x + z + 2 * m + 1 = p := by unfold z; omega
  obtain ⟨ha, hb⟩ := stationary hp hxz hs h₁ h₂
  by_contra ht
  exact no_short hp (by omega) (by omega) (by omega) ha hb

/-- Two reflected pairs of factorial successors divisible by p² have separated radii. -/
theorem endpoint_gap {p x y : ℕ} (hp : p.Prime) (ho : 2 < p)
    (hxy : x < y) (hu : 2 * y < p)
    (hx : p ^ 2 ∣ x.factorial + 1) (hr : p ^ 2 ∣ (p - 1 - x).factorial + 1)
    (hy : p ^ 2 ∣ y.factorial + 1) (hs : p ^ 2 ∣ (p - 1 - y).factorial + 1) :
    18 ≤ y - x := by
  have hx' := Nat.odd_iff.mp (hit_odd hp ho (by omega) hx hr)
  have hy' := Nat.odd_iff.mp (hit_odd hp ho (by omega) hy hs)
  exact even_gap hp hxy hu (Nat.even_iff.mpr (by omega)) (same_residue hx hy)
    (same_residue hs hr)

end Brocard.Draft.ReflectedGap
