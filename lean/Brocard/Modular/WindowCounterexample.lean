import Brocard.Modular.CompositeDividesFactorial
import Brocard.Modular.WilsonOffset
import Brocard.Problem.Statement
import Mathlib.NumberTheory.LegendreSymbol.Basic

/-! Claim B3.8. All positive moduli up to 462915 + 265 accept this nonsolution.
For nearby primes Wilson's theorem reduces the computations to at most 265
factorial factors. -/

namespace Brocard

private theorem short_factorial_residue {n k p r : ℕ} (hp : p.Prime)
    (hsize : n + k + 1 = p) (hodd : Odd k) (hr : (r * k.factorial) % p = 1 % p) :
    (n.factorial : ZMod p) = r := by
  letI : Fact p.Prime := ⟨hp⟩
  have hprod : (n.factorial : ZMod p) * k.factorial = 1 := by
    simpa only [pow_succ, hodd.neg_one_pow, neg_mul_neg, one_mul] using wilson_tail_mul hp hsize
  have hr' : (r : ZMod p) * k.factorial = 1 := by
    simpa only [Nat.cast_mul, Nat.cast_one] using
      ((ZMod.natCast_eq_natCast_iff' (r * k.factorial) 1 p).2 hr)
  have hz : (k.factorial : ZMod p) ≠ 0 := by
    intro hz
    simp [hz] at hr'
  exact mul_right_cancel₀ hz (hprod.trans hr'.symm)

private def rootInWindow : ℕ → ℕ
  | 462937 => 112007
  | 462947 => 214208
  | 462953 => 96302
  | 462983 => 95072
  | 463003 => 3398
  | 463031 => 198142
  | 463033 => 151293
  | 463093 => 75244
  | 463103 => 161791
  | 463157 => 96354
  | _ => 0

private def proposedResidue (p : ℕ) : ℕ := (rootInWindow p ^ 2 + p - 1) % p

-- Each composite in this finite interval has a proper divisor in this list.
private def hasDivisor (p : ℕ) : Bool :=
  ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 43, 47, 53, 61, 67, 71, 73, 79,
    107, 139, 151, 173, 193, 197, 233, 269, 271, 311, 331, 349, 449, 457, 571, 599, 653] : List ℕ).any
    (fun d => decide (1 < d ∧ d < p ∧ p % d = 0))

private theorem no_divisor_of_prime {p : ℕ} (hp : p.Prime) : hasDivisor p ≠ true := by
  intro hc
  obtain ⟨d, _, h⟩ := List.any_eq_true.mp hc
  have hd : 1 < d ∧ d < p ∧ p % d = 0 := of_decide_eq_true h
  rcases (Nat.dvd_prime hp).mp (Nat.dvd_of_mod_eq_zero hd.2.2) with h | h <;> omega

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
private theorem window_table : ∀ i : Fin 265, let p := 462916 + i.val
    hasDivisor p = true ∨ i.val % 2 = 1 ∧ (proposedResidue p * i.val.factorial) % p = 1 % p ∧
      (proposedResidue p + 1) % p = rootInWindow p ^ 2 % p := by
  decide +kernel

private instance witness_is_prime : Fact (Nat.Prime 463181) := ⟨by norm_num⟩

/-- The nearby prime 463181, at offset 266, witnesses this nonsolution. -/
theorem first_outside_window_462915 :
    Nat.Prime 463181 ∧ ((462915 : ℕ).factorial + 1) % 463181 = 17390 ∧
      ¬ IsSquare (17390 : ZMod 463181) := by
  have hp : Nat.Prime 463181 := Fact.out
  have hr := short_factorial_residue (n := 462915) (k := 265) (p := 463181)
    (r := 17389) hp (by decide) (by exact ⟨132, rfl⟩) (by decide +kernel)
  have hre : (((462915 : ℕ).factorial + 1 : ℕ) : ZMod 463181) = (17390 : ℕ) := by
    rw [Nat.cast_add, Nat.cast_one, hr]
    decide +kernel
  refine ⟨hp, ?_, ?_⟩
  · exact (ZMod.natCast_eq_natCast_iff' _ _ _).1 hre
  · rw [ZMod.euler_criterion _ (by decide : (17390 : ZMod 463181) ≠ 0)]
    intro h
    have hn : (17390 ^ 231590 : ℕ) % 463181 = 1 % 463181 :=
      (ZMod.natCast_eq_natCast_iff' (17390 ^ 231590) 1 463181).1 (by
        simpa only [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one] using h)
    exact (by decide +kernel : ¬ (17390 ^ 231590 : ℕ) % 463181 = 1 % 463181) hn

/-- Every positive modulus through n + 265 gives a square residue, yet n! + 1
is not an integer square for n = 462915. -/
theorem window_counterexample_462915 :
    (∀ m : ℕ, ¬ IsSolution 462915 m) ∧
    ∀ p : ℕ, 0 < p → p ≤ 462915 + 265 →
      ∃ w : ℕ, ((462915 : ℕ).factorial + 1) % p = w ^ 2 % p := by
  constructor
  · intro m hs
    obtain ⟨_, hres, hns⟩ := first_outside_window_462915
    apply hns
    change (462915 : ℕ).factorial + 1 = m ^ 2 at hs
    rw [hs] at hres
    have h := (ZMod.natCast_eq_natCast_iff' (m ^ 2) 17390 463181).2 hres
    rw [Nat.cast_pow] at h
    exact (isSquare_iff_exists_sq _).2 ⟨(m : ZMod 463181), h.symm⟩
  · intro p hpos hbound
    by_cases hsmall : p ≤ 462915
    · obtain ⟨k, hk⟩ := Nat.dvd_factorial hpos hsmall
      exact ⟨1, by rw [hk, Nat.add_comm, Nat.add_mul_mod_self_left]; simp⟩
    by_cases hp : p.Prime
    · let i : Fin 265 := ⟨p - 462916, by omega⟩
      have hi : 462916 + i.val = p := by dsimp [i]; omega
      have ht := window_table i
      dsimp only at ht
      rw [hi] at ht
      obtain ⟨hodd, hprod, hroot⟩ := ht.resolve_left (no_divisor_of_prime hp)
      have hr := short_factorial_residue (n := 462915) hp (by omega : 462915 + i.val + 1 = p)
        (Nat.odd_iff.mpr hodd) hprod
      refine ⟨rootInWindow p, ?_⟩
      rw [← hroot]
      apply (ZMod.natCast_eq_natCast_iff' _ _ _).1
      simpa only [Nat.cast_add, Nat.cast_one] using congrArg (fun z : ZMod p => z + 1) hr
    · obtain ⟨k, hk⟩ := composite_dvd_factorial (n := 462915) (by decide)
        (by omega : 2 ≤ p) (by omega) hp
      exact ⟨1, by rw [hk, Nat.add_comm, Nat.add_mul_mod_self_left]; simp⟩

end Brocard
