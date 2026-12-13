import Mathlib
import Brocard.Arithmetic.BlockCapacity

/-!
Claim A8.51. When N = u³v and v = u³ ± 1, every prime p dividing u
has a full exponent divisible by three. The p-free part of N is a cube
modulo p³. The tests modulo nine and at primes congruent to one modulo
three retain u³ in the selected product C and force N ≤ 2C².
-/

namespace Brocard.OddCapacity

theorem cubic_unit_cube {m u w v U : ℕ} (hm : m ∣ u ^ 3)
    (hU : U = w ^ 3 * v) (hadj : v = u ^ 3 + 1 ∨ v + 1 = u ^ 3) :
    ∃ z : ZMod m, (U : ZMod m) = z ^ 3 := by
  have hz : (u : ZMod m) ^ 3 = 0 := by
    simpa only [Nat.cast_pow] using (ZMod.natCast_eq_zero_iff (u ^ 3) m).mpr hm
  have hcast : (U : ZMod m) = (w : ZMod m) ^ 3 * (v : ZMod m) := by
    simpa only [Nat.cast_mul, Nat.cast_pow] using
      congrArg (fun x : ℕ => (x : ZMod m)) hU
  rcases hadj with h | h
  · have hv : (v : ZMod m) = 1 := by
      simpa [hz] using congrArg (fun x : ℕ => (x : ZMod m)) h
    exact ⟨(w : ZMod m), by rw [hcast, hv, mul_one]⟩
  · have hh : (v : ZMod m) + 1 = 0 := by
      simpa [hz] using congrArg (fun x : ℕ => (x : ZMod m)) h
    have hv : (v : ZMod m) = -1 := by linear_combination hh
    refine ⟨-(w : ZMod m), ?_⟩
    rw [hcast, hv]
    ring

/-- The mask implemented in the integer capacity test. The tests at three
and at split primes are separate and use only the prime-free part of N. -/
abbrev cubicEligible (N p : ℕ) : Prop :=
  3 ∣ N.factorization p ∧
  (p = 3 → ((ordCompl[p] N : ℕ) : ZMod 9) = 1 ∨ ((ordCompl[p] N : ℕ) : ZMod 9) = -1) ∧
  (3 ∣ p - 1 → ((ordCompl[p] N : ℕ) : ZMod p) ^ ((p - 1) / 3) = 1)

/-- The only possible unit cubes modulo nine. -/
private theorem cube_mod_nine (x : ZMod 9) : x ^ 3 = 0 ∨ x ^ 3 = 1 ∨ x ^ 3 = -1 := by
  revert x
  decide +kernel

/-- Adjacency makes the second factor a unit at p. The full valuation
therefore belongs to the cube, leaving the cube of the p-free part of u. -/
theorem cubic_unit_placement {N u v p : ℕ} (hu : 2 ≤ u) (hv : 0 < v)
    (hN : N = u ^ 3 * v) (hadj : v = u ^ 3 + 1 ∨ v + 1 = u ^ 3)
    (hp : p.Prime) (hd : p ∣ u) :
    cubicEligible N p ∧
    (∃ z : ZMod (p ^ 3), ((ordCompl[p] N : ℕ) : ZMod (p ^ 3)) = z ^ 3) ∧
    (∃ z : ZMod p, ((ordCompl[p] N : ℕ) : ZMod p) = z ^ 3) := by
  have hn : N ≠ 0 := by rw [hN]; positivity
  have hcop : (u ^ 3).Coprime v := by
    rcases hadj with h | h
    · rw [h]; simp
    · rw [← h, Nat.coprime_comm]; simp
  have hpu : p ∣ u ^ 3 := dvd_pow hd (by decide)
  have hnv : ¬ p ∣ v := fun h =>
    (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpu, h⟩) hcop
  have he : 3 ∣ N.factorization p := by
    rw [hN, Nat.factorization_mul_apply_of_coprime hcop,
      Nat.factorization_eq_zero_of_not_dvd hnv, add_zero, Nat.factorization_pow]
    simp
  have hv' : ordCompl[p] v = v := by
    simp [Nat.factorization_eq_zero_of_not_dvd hnv]
  have hU : ordCompl[p] N = (ordCompl[p] u) ^ 3 * v := by
    rw [hN, Nat.ordCompl_mul, hv', pow_succ u 2, Nat.ordCompl_mul, pow_two u,
      Nat.ordCompl_mul]
    ring
  have hz := cubic_unit_cube hpu hU hadj
  refine ⟨⟨he, ?_, ?_⟩, cubic_unit_cube (pow_dvd_pow_of_dvd hd 3) hU hadj, hz⟩
  · intro h
    subst p
    have h9 : 9 ∣ u ^ 3 := (pow_dvd_pow_of_dvd hd 2).trans (pow_dvd_pow u (by decide))
    obtain ⟨x, hx⟩ := cubic_unit_cube h9 hU hadj
    have hc : ((ordCompl[3] N : ℕ) : ZMod 9) ≠ 0 := by
      intro hzero
      have hh := (ZMod.natCast_eq_zero_iff _ _).mp hzero
      exact Nat.not_dvd_ordCompl Nat.prime_three hn ((by decide : 3 ∣ 9).trans hh)
    rw [hx] at hc ⊢
    exact (cube_mod_nine x).resolve_left hc
  · intro h3
    letI : Fact p.Prime := ⟨hp⟩
    obtain ⟨x, hx⟩ := hz
    have h0 : ((ordCompl[p] N : ℕ) : ZMod p) ≠ 0 :=
      fun h => Nat.not_dvd_ordCompl hp hn ((ZMod.natCast_eq_zero_iff _ _).mp h)
    have hx0 : x ≠ 0 := by rintro rfl; simp [hx] at h0
    rw [hx, ← pow_mul, Nat.mul_div_cancel' h3, ZMod.pow_card_sub_one_eq_one hx0]

/-- Every block of the cubed factor survives both unit tests. The selected
product divides the unrestricted capacity and still gives the size bound. -/
theorem refined_cubic_capacity {N u v : ℕ} (hu : 2 ≤ u) (hv : 0 < v)
    (hN : N = u ^ 3 * v) (hadj : v = u ^ 3 + 1 ∨ v + 1 = u ^ 3) :
    let C := blockCapacity N (cubicEligible N)
    (∀ p : ℕ, p.Prime → p ∣ u → cubicEligible N p ∧
      (∃ z : ZMod (p ^ 3), ((ordCompl[p] N : ℕ) : ZMod (p ^ 3)) = z ^ 3) ∧
      ∃ z : ZMod p, ((ordCompl[p] N : ℕ) : ZMod p) = z ^ 3) ∧
    u ^ 3 ∣ C ∧ C ∣ blockCapacity N (fun p => 3 ∣ N.factorization p) ∧ N ≤ 2 * C ^ 2 := by
  intro C
  have hc := block_capacity_factorization N (cubicEligible N)
  have hb := block_capacity_factorization N (fun p => 3 ∣ N.factorization p)
  have hn : N ≠ 0 := by rw [hN]; positivity
  have hu3 : u ^ 3 ≠ 0 := by positivity
  have hdiv : u ^ 3 ∣ C := by
    apply (Nat.factorization_prime_le_iff_dvd hu3 hc.1).mp
    intro p hp
    by_cases hd : p ∣ u
    · rw [hc.2, Finsupp.filter_apply, if_pos (cubic_unit_placement hu hv hN hadj hp hd).1]
      exact ((Nat.factorization_le_iff_dvd hu3 hn).mpr ⟨v, hN⟩) p
    · rw [Nat.factorization_eq_zero_of_not_dvd (mt hp.dvd_of_dvd_pow hd)]
      exact Nat.zero_le _
  refine ⟨fun p hp hd => cubic_unit_placement hu hv hN hadj hp hd, hdiv, ?_, ?_⟩
  · apply (Nat.factorization_prime_le_iff_dvd hc.1 hb.1).mp
    intro p _
    rw [hc.2, hb.2, Finsupp.filter_apply, Finsupp.filter_apply]
    by_cases h : cubicEligible N p
    · rw [if_pos h, if_pos h.1]
    · rw [if_neg h]
      exact Nat.zero_le _
  · have hh : u ^ 3 ≤ C := Nat.le_of_dvd (Nat.pos_of_ne_zero hc.1) hdiv
    have hle : v ≤ 2 * u ^ 3 := by rcases hadj with h | h <;> omega
    calc
      N = u ^ 3 * v := hN
      _ ≤ u ^ 3 * (2 * u ^ 3) := Nat.mul_le_mul_left _ hle
      _ = 2 * (u ^ 3) ^ 2 := by ring
      _ ≤ 2 * C ^ 2 := by gcongr

end Brocard.OddCapacity
