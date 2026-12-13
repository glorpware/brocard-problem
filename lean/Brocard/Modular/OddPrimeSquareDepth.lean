import Mathlib

/-!
Claim B3.17. Write A = p^v u with p odd prime and p ∤ u. Modulo p^k,
A is a square exactly when k ≤ v or both v is even and u is square
modulo p. In the latter case the roots can be taken from one p-adic integer.
-/

namespace Brocard.LocalSquares

open Polynomial

variable {p A u v k : ℕ}

theorem hensel_square [Fact p.Prime] {a x : ℤ_[p]}
    (h : ‖x ^ 2 - a‖ < ‖2 * x‖ ^ 2) : IsSquare a := by
  let f : Polynomial ℤ_[p] := X ^ 2 - C a
  have hh : ‖f.aeval x‖ < ‖f.derivative.aeval x‖ ^ 2 := by
    simpa [f, derivative_X_pow, one_add_one_eq_two] using h
  obtain ⟨z, hz, _⟩ := hensels_lemma hh
  refine (isSquare_iff_exists_sq _).mpr ⟨z, ?_⟩
  simpa [f, sub_eq_zero, eq_comm] using hz

/-- A nonzero root modulo an odd prime has invertible derivative. -/
theorem lift_unit_square [hp : Fact p.Prime] (ho : p ≠ 2) (hu : ¬ p ∣ u)
    (hs : IsSquare (u : ZMod p)) : IsSquare (u : ℤ_[p]) := by
  obtain ⟨a, ha⟩ := (isSquare_iff_exists_sq _).mp hs
  have ha0 : a ≠ 0 := by
    intro hz
    apply hu
    apply (ZMod.natCast_eq_zero_iff u p).mp
    rw [ha, hz]; simp
  have hna : ¬ p ∣ a.val := by
    intro hh
    exact ha0 ((ZMod.natCast_zmod_val a).symm.trans ((ZMod.natCast_eq_zero_iff _ _).mpr hh))
  have h2 : p.Coprime 2 := hp.out.coprime_iff_not_dvd.mpr
    (fun h => ho ((Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_two).mp h))
  have hd : ‖2 * (a.val : ℤ_[p])‖ = 1 := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using
      (PadicInt.norm_natCast_eq_one_iff (p := p)).mpr
        (h2.mul_right (hp.out.coprime_iff_not_dvd.mpr hna))
  apply hensel_square (x := (a.val : ℤ_[p]))
  rw [hd, one_pow, PadicInt.norm_lt_one_iff_dvd, ← Ideal.mem_span_singleton,
    ← PadicInt.maximalIdeal_eq_span_p, ← PadicInt.ker_toZMod, RingHom.mem_ker]
  simp [ha]

theorem square_at_power [Fact p.Prime] (hs : IsSquare (A : ℤ_[p])) (k : ℕ) :
    IsSquare (A : ZMod (p ^ k)) := by
  simpa using hs.map (PadicInt.toZModPow k)

/-- From an even valuation and a square residue of the unit, lift the
unit and then multiply the root by the appropriate power of p. -/
theorem lift_factored_square [Fact p.Prime] (ho : p ≠ 2) (hA : A = p ^ v * u)
    (hu : ¬p ∣ u) (hv : Even v) (hs : IsSquare (u : ZMod p)) :
    IsSquare (A : ℤ_[p]) := by
  obtain ⟨r, hr⟩ := hv
  rw [hA, Nat.cast_mul, Nat.cast_pow, hr, pow_add]
  exact (show IsSquare ((p : ℤ_[p]) ^ r * (p : ℤ_[p]) ^ r) from ⟨_, rfl⟩).mul (lift_unit_square ho hu hs)

/-- A root at depth v+1 has square of exact valuation v. Dividing the
congruence by p^v then leaves a square root of the unit modulo p.
This direction holds at two as well. -/
theorem square_after_zero (hp : p.Prime) (hA : A = p ^ v * u) (hu : ¬p ∣ u)
    (hs : IsSquare (A : ZMod (p ^ (v + 1)))) :
    Even v ∧ IsSquare (u : ZMod p) := by
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨z, hz⟩ := (isSquare_iff_exists_sq _).mp hs
  have hmod : z.val ^ 2 ≡ p ^ v * u [MOD p ^ (v + 1)] := by
    apply (ZMod.natCast_eq_natCast_iff' _ _ _).mp
    rw [← hA, Nat.cast_pow, ZMod.natCast_zmod_val, hz]
  have hlarge : p ^ v ∣ z.val ^ 2 :=
    (hmod.dvd_iff (pow_dvd_pow p (Nat.le_succ v))).mpr (dvd_mul_right _ _)
  have hsmall : ¬ p ^ (v + 1) ∣ z.val ^ 2 := by
    intro hd
    apply hu
    have hh := (hmod.dvd_iff (dvd_refl _)).mp hd
    rw [pow_succ] at hh
    exact Nat.dvd_of_mul_dvd_mul_left (pow_pos hp.pos _) hh
  have hzn : z.val ^ 2 ≠ 0 := by rintro h; exact hsmall (h.symm ▸ dvd_zero _)
  rw [hp.pow_dvd_iff_le_factorization hzn, Nat.factorization_pow, Finsupp.smul_apply,
    smul_eq_mul] at hlarge hsmall
  let r := z.val.factorization p
  have hv : v = r + r := by unfold r; omega
  have hz0 : z.val ≠ 0 := by intro h; simp [h] at hzn
  obtain ⟨w, hw⟩ := (hp.pow_dvd_iff_le_factorization hz0).mpr (le_refl r)
  have hpow : (p ^ r) ^ 2 = p ^ v := by rw [pow_two, ← pow_add, ← hv]
  rw [hw, mul_pow, hpow, pow_succ] at hmod
  have hh : w ^ 2 ≡ u [MOD p] := Nat.ModEq.mul_left_cancel' (pow_ne_zero _ hp.ne_zero) hmod
  refine ⟨⟨r, hv⟩, (isSquare_iff_exists_sq _).mpr ⟨w, ?_⟩⟩
  simpa only [Nat.cast_pow] using ((ZMod.natCast_eq_natCast_iff' _ _ _).mpr hh).symm

theorem square_depth_iff (hp : p.Prime) (ho : p ≠ 2) (hA : A = p ^ v * u)
    (hu : ¬ p ∣ u) (k : ℕ) :
    IsSquare (A : ZMod (p ^ k)) ↔ k ≤ v ∨ (Even v ∧ IsSquare (u : ZMod p)) := by
  letI : Fact p.Prime := ⟨hp⟩
  constructor
  · intro hs
    by_cases h : k ≤ v
    · exact Or.inl h
    · have hdiv := pow_dvd_pow p (show v + 1 ≤ k by omega)
      have hr := hs.map (ZMod.castHom hdiv (ZMod (p ^ (v + 1))))
      exact Or.inr (square_after_zero hp hA hu (by simpa using hr))
  · rintro (hk | ⟨hv, hs⟩)
    · have hd : p ^ k ∣ A := hA.symm ▸ dvd_mul_of_dvd_left (pow_dvd_pow p hk) u
      rw [(ZMod.natCast_eq_zero_iff _ _).mpr hd]
      exact IsSquare.zero
    · exact square_at_power (lift_factored_square ho hA hu hv hs) k

/-- A single test at v+1 detects every obstruction at arbitrary depth. -/
theorem odd_prime_square_depth (hp : p.Prime) (ho : p ≠ 2) (hA : A = p ^ v * u)
    (hu : ¬ p ∣ u) :
    ((∀ k : ℕ, IsSquare (A : ZMod (p ^ k))) ↔ Even v ∧ IsSquare (u : ZMod p)) ∧
    (∀ k : ℕ, IsSquare (A : ZMod (p ^ k)) ↔ k ≤ v ∨ (Even v ∧ IsSquare (u : ZMod p))) := by
  refine ⟨⟨fun h => square_after_zero hp hA hu (h _), ?_⟩, square_depth_iff hp ho hA hu⟩
  intro h k
  exact (square_depth_iff hp ho hA hu k).mpr (Or.inr h)

end Brocard.LocalSquares
