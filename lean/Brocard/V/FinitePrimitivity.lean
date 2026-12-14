import Brocard.V.LocalCapacity

/-!
Claim V1.5. The complete prime blocks on the radicand force
primitivity once their product exceeds twice the square root.
All comparisons are over the natural numbers.
-/

namespace Brocard.Orders

open Pell Finset

variable {q n : ℕ} {D : ℤ}

lemma prime_cost (h : 3 ≤ q) : q^2 ≤ 3^(q-1) := by
  induction q, h using Nat.le_induction with
  | base => decide
  | succ q h ih =>
    rw [show q+1-1 = q-1+1 by omega,pow_succ 3 (q-1)]
    nlinarith

lemma odd_block_size (hq : q.Prime) (ho : q ≠ 2) (n : ℕ) :
    (q^n.factorial.factorization q)^2 ≤ 3^n := by
  have h := hq.two_le
  have hv := (Nat.le_div_iff_mul_le (show 0 < q-1 by omega)).mp
    (Nat.factorization_factorial_le_div_pred hq n)
  rw [← pow_mul,mul_comm _ 2,pow_mul]
  calc
    _ ≤ (3^(q-1))^(n.factorial.factorization q) :=
      Nat.pow_le_pow_left (prime_cost (by omega)) _
    _ ≤ 3^n := by
      rw [← pow_mul,mul_comm (q-1)]
      exact Nat.pow_le_pow_right (by decide) hv

theorem factorial_gt_27 (hn : 100 ≤ n) : 27^n < n.factorial := by
  induction n,hn using Nat.le_induction with
  | base => decide +kernel
  | succ n hn ih =>
    rw [pow_succ',Nat.factorial_succ]
    exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (show 27 ≤ n+1 by omega))
      (Nat.mul_lt_mul_of_pos_left ih (by omega))

theorem odd_power_small_support (hn : 100 ≤ n) (u : Solution₁ D) (hx : 1 < u.x)
    (he : (n.factorial : ℤ) = D*(u^q).y^2) (hq : q.Prime) (ho : q ≠ 2) :
    blocks n.factorial D.natAbs.primeFactors ^ 2 < n.factorial := by
  let S := D.natAbs.primeFactors
  let W := blocks n.factorial (S.erase q)
  let A := (u.x^2-1).natAbs
  have ha : 0 < A := by
    have : 1 < u.x^2 := by nlinarith
    unfold A
    omega
  have hw : W ≤ A := Nat.le_of_dvd ha (odd_support u he hq
    (Finset.erase_subset q S) (notMem_erase q _))
  have h₂ := hq.two_le
  have h₃ : W^3 ≤ n.factorial := (Nat.pow_le_pow_left hw 3).trans
    ((Nat.pow_le_pow_right ha (show 3 ≤ q by omega)).trans (power_lower hx hq.one_lt he).le)
  have hb : (q^(if q ∈ S then n.factorial.factorization q else 0))^2 ≤ 3^n := by
    split_ifs
    · exact odd_block_size hq ho n
    rw [pow_zero,one_pow]
    exact Nat.one_le_pow _ _ (by decide)
  change blocks n.factorial S ^ 2 < _
  rw [block_omission n.factorial q S,mul_pow]
  apply lt_of_not_ge
  intro h
  have h₄ : (n.factorial)^3 < n.factorial^3 := by
    calc
      _ ≤ (W^2 * (q^(if q ∈ S then n.factorial.factorization q else 0))^2)^3 :=
        Nat.pow_le_pow_left h 3
      _ ≤ (W^2 * 3^n)^3 := Nat.pow_le_pow_left (Nat.mul_le_mul_left _ hb) _
      _ = (W^3)^2 * 27^n := by
        rw [mul_pow,← pow_mul,← pow_mul,← pow_mul,mul_comm n, pow_mul 3 3 n]
        rfl
      _ ≤ n.factorial^2 * 27^n := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left h₃ _)
      _ < n.factorial^3 := by
        rw [pow_succ _ 2]
        exact Nat.mul_lt_mul_of_pos_left (factorial_gt_27 hn) (by positivity)
  exact h₄.false

theorem finite_primitivity (hn : 100 ≤ n) (u : Solution₁ D) (hx : 1 < u.x) (hy : 0 < u.y)
    (he : (n.factorial : ℤ) = D*u.y^2)
    (hw : 4*n.factorial ≤ blocks n.factorial D.natAbs.primeFactors ^ 2) :
    IsFundamental u := by
  by_contra h
  obtain ⟨v,hv,k,hk,rfl⟩ := proper_power hx hy h
  obtain ⟨q,hq,hd⟩ := Nat.exists_prime_and_dvd (show k ≠ 1 by omega)
  obtain ⟨z,hz,_,he'⟩ := positive_of_index hv (show 0 < k by omega) hd
  rw [he'] at he
  by_cases ho : q = 2
  · exact hw.not_gt ((support_bounds hz he hq).1 ho)
  have hlt := odd_power_small_support hn z hz he hq ho
  omega

end Brocard.Orders
