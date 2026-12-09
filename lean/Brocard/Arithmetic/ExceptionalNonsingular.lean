import Mathlib.Algebra.Polynomial.Identities
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-!
Claim A10.31: let p be an odd prime and A, a integers with p not dividing a and
2a² ≡ A (mod p). Then for every k ≥ 0 there is an integer z ≡ a (mod p) with
z²(2(p + 1) + p²z²) ≡ A (mod p^k). So no higher power of the same prime rejects a
nonsingular third-digit survivor.
The proof uses integer polynomial Taylor expansion to construct finite Hensel lifts.
-/

namespace Brocard.ExceptionalPrime

private theorem polynomial_simple_lifts {p : ℕ} [Fact p.Prime]
    (F : Polynomial ℤ) (a : ℤ) (hroot : (p : ℤ) ∣ F.eval a)
    (hder : ((F.derivative.eval a : ℤ) : ZMod p) ≠ 0) (k : ℕ) :
    ∃ z : ℤ, (p : ℤ) ^ k ∣ F.eval z ∧ (p : ℤ) ∣ z - a := by
  have positive : ∀ j : ℕ, ∃ z : ℤ,
      (p : ℤ) ^ (j + 1) ∣ F.eval z ∧ (p : ℤ) ∣ z - a := by
    intro j
    induction j with
    | zero => exact ⟨a, by simpa using hroot, by simp⟩
    | succ j ih =>
      obtain ⟨z, hz, hza⟩ := ih
      have hdiff : (p : ℤ) ∣ F.derivative.eval z - F.derivative.eval a :=
        hza.trans (Polynomial.sub_dvd_eval_sub z a F.derivative)
      have heq := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr hdiff
      push_cast at heq
      have hdz : ((F.derivative.eval z : ℤ) : ZMod p) ≠ 0 := by
        rw [sub_eq_zero.mp heq]
        exact hder
      obtain ⟨t, ht⟩ := hz
      obtain ⟨v, hv⟩ := ZMod.intCast_surjective
        (-((t : ℤ) : ZMod p) / ((F.derivative.eval z : ℤ) : ZMod p))
      have hcor : (p : ℤ) ∣ t + F.derivative.eval z * v := by
        apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mp
        push_cast
        rw [hv]
        field_simp [hdz]
        ring
      obtain ⟨r, hr⟩ := F.binomExpansion z ((p : ℤ) ^ (j + 1) * v)
      have hlin : (p : ℤ) ^ (j + 2) ∣
          (p : ℤ) ^ (j + 1) * (t + F.derivative.eval z * v) := by
        obtain ⟨b, hb⟩ := hcor
        refine ⟨b, ?_⟩
        rw [hb, show j + 2 = (j + 1) + 1 by omega, pow_succ]
        ring
      have hquad : (p : ℤ) ^ (j + 2) ∣ r * ((p : ℤ) ^ (j + 1) * v) ^ 2 := by
        have hpow : (p : ℤ) ^ (j + 2) ∣ (p : ℤ) ^ (2 * (j + 1)) :=
          pow_dvd_pow _ (by omega)
        have hm := dvd_mul_of_dvd_left hpow (r * v ^ 2)
        convert hm using 1
        ring
      refine ⟨z + (p : ℤ) ^ (j + 1) * v, ?_, ?_⟩
      · convert hlin.add hquad using 1
        rw [hr, ht]
        ring
      · have hvp : (p : ℤ) ∣ (p : ℤ) ^ (j + 1) * v :=
          dvd_mul_of_dvd_left (dvd_pow_self _ (by omega)) _
        convert hza.add hvp using 1
        ring
  cases k with
  | zero => exact ⟨a, by simp, by simp⟩
  | succ j => simpa [Nat.succ_eq_add_one] using positive j

/-- A nonzero root of the third-digit condition lifts to a solution of the
normalized quartic congruence at every prime-power precision. Thus deeper tests
at this same prime cannot reject a nonsingular third-digit survivor. -/
theorem exceptional_nonsingular_lifts {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (A a : ℤ) (ha : ¬ (p : ℤ) ∣ a)
    (hres : (p : ℤ) ∣ 2 * a ^ 2 - A) (k : ℕ) :
    ∃ z : ℤ, (p : ℤ) ∣ z - a ∧
      (p : ℤ) ^ k ∣ z ^ 2 * (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * z ^ 2) - A := by
  letI : Fact p.Prime := ⟨hp⟩
  let F : Polynomial ℤ := Polynomial.C ((p : ℤ) ^ 2) * Polynomial.X ^ 4 +
    Polynomial.C (2 * ((p : ℤ) + 1)) * Polynomial.X ^ 2 - Polynomial.C A
  have evalF (z : ℤ) : F.eval z =
      z ^ 2 * (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * z ^ 2) - A := by
    simp only [F, Polynomial.eval_sub, Polynomial.eval_add, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]
    ring
  have derivF (z : ℤ) : F.derivative.eval z =
      4 * (p : ℤ) ^ 2 * z ^ 3 + 4 * ((p : ℤ) + 1) * z := by
    simp [F, Polynomial.derivative_mul, Polynomial.derivative_pow]
    ring
  have hroot : (p : ℤ) ∣ F.eval a := by
    rw [evalF]
    have hrest : (p : ℤ) ∣
        a ^ 2 * (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * a ^ 2) - A -
          (2 * a ^ 2 - A) := by
      refine ⟨2 * a ^ 2 + (p : ℤ) * a ^ 4, ?_⟩
      ring
    convert hrest.add hres using 1
    ring
  have ha0 : (a : ZMod p) ≠ 0 := by
    intro h
    exact ha ((ZMod.intCast_zmod_eq_zero_iff_dvd a p).mp h)
  have htwo : (2 : ZMod p) ≠ 0 := by
    intro h
    have hd : p ∣ 2 := (ZMod.natCast_eq_zero_iff 2 p).mp h
    rcases (Nat.dvd_prime Nat.prime_two).mp hd with he | he
    · exact hp.ne_one he
    · exact hp2 he
  have hder : ((F.derivative.eval a : ℤ) : ZMod p) ≠ 0 := by
    rw [derivF]
    push_cast
    simp only [ZMod.natCast_self, zero_add, zero_pow (by decide : 2 ≠ 0),
      mul_zero, zero_mul, mul_one]
    have hfour : (4 : ZMod p) ≠ 0 := by
      convert mul_ne_zero htwo htwo using 1
      norm_num
    exact mul_ne_zero hfour ha0
  obtain ⟨z, hz, hza⟩ := polynomial_simple_lifts F a hroot hder k
  exact ⟨z, hza, (evalF z) ▸ hz⟩

end Brocard.ExceptionalPrime
