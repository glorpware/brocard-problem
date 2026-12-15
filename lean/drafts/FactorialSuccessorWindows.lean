import drafts.FactorialSuccessorTransport
import Brocard.Modular.SignedReflection

/-!
Claim W1.7. The gcd of $F_i,F_j,F_k$ is one for $0\le i<j<k\le i+6$.

# Seven-term overlap for factorial successors

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the user explicitly requested additional proofs without compilation.

This extends the six-term draft to seven consecutive factorial successors.
The three new gap patterns (2, 4), (3, 3), and (4, 2) force a common prime
divisor to be 199, 347, and 199, respectively. Linear congruences and the
factorial-successor divisor bound leave only the starts 60, 322, and 132.
Signed Wilson reflection reduces the last two finite checks to 18! - 1
and 60! - 1, so the largest directly expanded factorial is 60!.

All statements are unconditional. This file stays outside the generated
library imports and does not promote any claim's verification status.
-/

set_option autoImplicit false

namespace Brocard.FactorialSuccessorWindowsDraft

open Brocard.FactorialSuccessor
open Brocard.FactorialSuccessorTransportDraft

/-- Four factorial steps give an exact quartic tail polynomial. -/
theorem gcd_gap_four (i : ℕ) :
    (i.factorial + 1).gcd ((i + 4).factorial + 1) =
      (i.factorial + 1).gcd (i ^ 4 + 10 * i ^ 3 + 35 * i ^ 2 + 50 * i + 23) := by
  rw [gcd_eq_tail (by omega : i ≤ i + 4)]
  have hprod : (i + 4).factorial =
      ((i + 4) * (i + 3) * (i + 2) * (i + 1)) * i.factorial := by
    rw [Nat.factorial_succ (i + 3), Nat.factorial_succ (i + 2),
      Nat.factorial_succ (i + 1), Nat.factorial_succ i]
    ring
  rw [hprod, Nat.mul_div_cancel _ (Nat.factorial_pos i)]
  congr 1
  have h : (i + 4) * (i + 3) * (i + 2) * (i + 1) =
      (i ^ 4 + 10 * i ^ 3 + 35 * i ^ 2 + 50 * i + 23) + 1 := by ring
  omega

/-- A divisor of the first successor recurs after four steps exactly
when it divides the quartic tail polynomial. -/
theorem dvd_gap_four_iff {d i : ℕ} (hi : d ∣ i.factorial + 1) :
    d ∣ (i + 4).factorial + 1 ↔
      d ∣ i ^ 4 + 10 * i ^ 3 + 35 * i ^ 2 + 50 * i + 23 := by
  simpa [Nat.dvd_gcd_iff, hi] using
    (congrArg (d ∣ ·) (gcd_gap_four i)).to_iff

private theorem dvd_quadratic {d i : ℕ}
    (hi : d ∣ i.factorial + 1) (hj : d ∣ (i + 2).factorial + 1) :
    d ∣ i ^ 2 + 3 * i + 1 := by
  have hg := Nat.dvd_gcd hi hj
  rw [gcd_gap_two] at hg
  exact hg.trans (Nat.gcd_dvd_right ..)

/-- At an even reflected index, a successor forces the small predecessor. -/
private theorem reflected_predecessor_excludes {p a b : ℕ}
    (hp : p.Prime) (he : b + a + 1 = p) (ha : Even a)
    (hsmall : ¬ (p : ℤ) ∣ (a.factorial : ℤ) - 1) :
    ¬ p ∣ b.factorial + 1 := by
  intro hb
  have hcast : (p : ℤ) ∣ (b.factorial : ℤ) + 1 := by exact_mod_cast hb
  have hsign : (-1 : ℤ) ^ (a + 1) * (-1) = 1 := by
    rw [ha.add_one.neg_one_pow]
    norm_num
  have hreflect := Brocard.PrimeJets.signed_reflection hp he
    (s := (-1 : ℤ)) (by norm_num)
  have hlow := hreflect.mpr (by simpa only [hsign] using hcast)
  apply hsmall
  simpa only [sub_eq_add_neg] using hlow

/-- No prime divides successors with successive gaps two and four. -/
theorem no_prime_gaps_two_four {p n : ℕ} (hp : p.Prime)
    (h₀ : p ∣ n.factorial + 1) (h₂ : p ∣ (n + 2).factorial + 1)
    (h₆ : p ∣ (n + 6).factorial + 1) : False := by
  have hbound := index_lt_divisor hp.one_lt h₆
  have hQ := dvd_quadratic h₀ h₂
  have hB : p ∣ n ^ 4 + 18 * n ^ 3 + 119 * n ^ 2 + 342 * n + 359 := by
    have h := (dvd_gap_four_iff h₂).mp (by simpa [Nat.add_assoc] using h₆)
    have hid : (n + 2) ^ 4 + 10 * (n + 2) ^ 3 + 35 * (n + 2) ^ 2 +
        50 * (n + 2) + 23 =
        n ^ 4 + 18 * n ^ 3 + 119 * n ^ 2 + 342 * n + 359 := by ring
    rwa [hid] at h
  have hlin : p ∣ 108 * n + 286 := by
    apply (Nat.dvd_add_iff_right
      (dvd_mul_of_dvd_right hQ (n ^ 2 + 15 * n + 73))).mpr
    have hid : (n ^ 2 + 15 * n + 73) * (n ^ 2 + 3 * n + 1) +
        (108 * n + 286) =
        n ^ 4 + 18 * n ^ 3 + 119 * n ^ 2 + 342 * n + 359 := by ring
    rw [hid]
    exact hB
  have hconst : p ∣ 398 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hB (54 * n + 19))).mpr
    have hid : (54 * n + 19) *
        (n ^ 4 + 18 * n ^ 3 + 119 * n ^ 2 + 342 * n + 359) + 398 =
        (54 * n ^ 3 + 829 * n ^ 2 + 4227 * n + 7219) *
        (n ^ 2 + 3 * n + 1) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hQ _
  have hp199 : p ∣ 199 := by
    rcases hp.dvd_mul.mp (show p ∣ 2 * 199 from hconst) with htwo | h
    · have := Nat.le_of_dvd (by decide : 0 < 2) htwo
      omega
    · exact h
  have heq : p = 199 :=
    (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 199)).mp hp199
  subst p
  have hsmall : 199 ∣ n + 139 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_right 199 (89 * n + 235))).mpr
    have hid : 199 * (89 * n + 235) + (n + 139) =
        164 * (108 * n + 286) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hlin 164
  obtain ⟨q, hq⟩ := hsmall
  have hn : n = 60 := by omega
  subst n
  norm_num [Nat.factorial] at h₀

/-- No prime divides three successors three indices apart. -/
theorem no_prime_gaps_three_three {p n : ℕ} (hp : p.Prime)
    (h₀ : p ∣ n.factorial + 1) (h₃ : p ∣ (n + 3).factorial + 1)
    (h₆ : p ∣ (n + 6).factorial + 1) : False := by
  have hbound := index_lt_divisor hp.one_lt h₆
  have hA := (dvd_gap_three_iff h₀).mp h₃
  have hB : p ∣ n ^ 3 + 15 * n ^ 2 + 74 * n + 119 := by
    have h := (dvd_gap_three_iff h₃).mp (by simpa [Nat.add_assoc] using h₆)
    have hid : (n + 3) ^ 3 + 6 * (n + 3) ^ 2 + 11 * (n + 3) + 5 =
        n ^ 3 + 15 * n ^ 2 + 74 * n + 119 := by ring
    rwa [hid] at h
  have hnthree : ¬ p ∣ 3 := by
    intro h
    have := Nat.le_of_dvd (by decide : 0 < 3) h
    omega
  have hS : p ∣ 3 * n ^ 2 + 21 * n + 38 := by
    have hprod : p ∣ 3 * (3 * n ^ 2 + 21 * n + 38) := by
      apply (Nat.dvd_add_iff_right hA).mpr
      have hid : (n ^ 3 + 6 * n ^ 2 + 11 * n + 5) +
          3 * (3 * n ^ 2 + 21 * n + 38) =
          n ^ 3 + 15 * n ^ 2 + 74 * n + 119 := by ring
      rw [hid]
      exact hB
    exact (hp.dvd_mul.mp hprod).resolve_left hnthree
  have hlin : p ∣ 16 * n + 53 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hS n)).mpr
    have hid : n * (3 * n ^ 2 + 21 * n + 38) + (16 * n + 53) =
        3 * (n ^ 3 + 6 * n ^ 2 + 11 * n + 5) +
        (3 * n ^ 2 + 21 * n + 38) := by ring
    rw [hid]
    exact dvd_add (dvd_mul_of_dvd_right hA 3) hS
  have hconst : p ∣ 1041 := by
    apply (Nat.dvd_add_iff_right
      (dvd_mul_of_dvd_right hA (48 * n ^ 2 + 561 * n + 1672))).mpr
    have hid : (48 * n ^ 2 + 561 * n + 1672) *
        (n ^ 3 + 6 * n ^ 2 + 11 * n + 5) + 1041 =
        (48 * n ^ 2 + 129 * n + 79) *
        (n ^ 3 + 15 * n ^ 2 + 74 * n + 119) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hB _
  have hp347 : p ∣ 347 :=
    (hp.dvd_mul.mp (show p ∣ 3 * 347 from hconst)).resolve_left hnthree
  have heq : p = 347 :=
    (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 347)).mp hp347
  subst p
  have hsmall : 347 ∣ n + 25 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_right 347 (13 * n + 43))).mpr
    have hid : 347 * (13 * n + 43) + (n + 25) =
        282 * (16 * n + 53) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hlin 282
  obtain ⟨q, hq⟩ := hsmall
  have hn : n = 322 := by omega
  subst n
  have hlow : ¬ (347 : ℤ) ∣ (Nat.factorial 18 : ℤ) - 1 := by
    norm_num [Nat.factorial]
  exact reflected_predecessor_excludes hp
    (by norm_num : 328 + 18 + 1 = 347) (by norm_num : Even 18) hlow h₆

/-- No prime divides successors with successive gaps four and two. -/
theorem no_prime_gaps_four_two {p n : ℕ} (hp : p.Prime)
    (h₀ : p ∣ n.factorial + 1) (h₄ : p ∣ (n + 4).factorial + 1)
    (h₆ : p ∣ (n + 6).factorial + 1) : False := by
  have hbound := index_lt_divisor hp.one_lt h₆
  have hA := (dvd_gap_four_iff h₀).mp h₄
  have hR : p ∣ n ^ 2 + 11 * n + 29 := by
    have h := dvd_quadratic h₄ (by simpa [Nat.add_assoc] using h₆)
    have hid : (n + 4) ^ 2 + 3 * (n + 4) + 1 = n ^ 2 + 11 * n + 29 := by ring
    rwa [hid] at h
  have hlin : p ∣ 108 * n + 470 := by
    apply (Nat.dvd_add_iff_right
      (dvd_add hA (dvd_mul_of_dvd_right hR n))).mpr
    have hid : ((n ^ 4 + 10 * n ^ 3 + 35 * n ^ 2 + 50 * n + 23) +
        n * (n ^ 2 + 11 * n + 29)) + (108 * n + 470) =
        (n ^ 2 + 17) * (n ^ 2 + 11 * n + 29) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hR _
  have hconst : p ∣ 398 := by
    apply (Nat.dvd_add_iff_right
      (dvd_mul_of_dvd_right hR (54 * n ^ 3 + 305 * n ^ 2 + 559 * n + 271))).mpr
    have hid : (54 * n ^ 3 + 305 * n ^ 2 + 559 * n + 271) *
        (n ^ 2 + 11 * n + 29) + 398 =
        (54 * n + 359) * (n ^ 4 + 10 * n ^ 3 + 35 * n ^ 2 + 50 * n + 23) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hA _
  have hp199 : p ∣ 199 := by
    rcases hp.dvd_mul.mp (show p ∣ 2 * 199 from hconst) with htwo | h
    · have := Nat.le_of_dvd (by decide : 0 < 2) htwo
      omega
    · exact h
  have heq : p = 199 :=
    (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 199)).mp hp199
  subst p
  have hsmall : 199 ∣ n + 67 := by
    apply (Nat.dvd_add_iff_right (dvd_mul_right 199 (89 * n + 387))).mpr
    have hid : 199 * (89 * n + 387) + (n + 67) =
        164 * (108 * n + 470) := by ring
    rw [hid]
    exact dvd_mul_of_dvd_right hlin 164
  obtain ⟨q, hq⟩ := hsmall
  have hn : n = 132 := by omega
  subst n
  have hlow : ¬ (199 : ℤ) ∣ (Nat.factorial 60 : ℤ) - 1 := by
    norm_num [Nat.factorial]
  exact reflected_predecessor_excludes hp
    (by norm_num : 138 + 60 + 1 = 199) (by norm_num : Even 60) hlow h₆

/-- Any three distinct indices among seven consecutive factorial
successors have no common nontrivial divisor, including index zero. -/
theorem seven_term_overlap {i j k d : ℕ} (hij : i < j) (hjk : j < k)
    (hspan : k ≤ i + 6) (hi : d ∣ i.factorial + 1)
    (hj : d ∣ j.factorial + 1) (hk : d ∣ k.factorial + 1) : d = 1 := by
  by_cases hshort : k ≤ i + 5
  · exact six_term_overlap hij hjk hshort hi hj hk
  by_contra hd
  obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd hd
  have hpi := hpd.trans hi
  have hpj := hpd.trans hj
  have hpk := hpd.trans hk
  have hbound := index_lt_divisor hp.one_lt hpk
  have hk6 : k = i + 6 := by omega
  subst k
  by_cases hzero : i = 0
  · subst i
    have htwo : p ∣ 2 := hpi
    have := Nat.le_of_dvd (by decide : 0 < 2) htwo
    omega
  have hadj {m : ℕ} (hm : 0 < m) (hm₀ : p ∣ m.factorial + 1)
      (hm₁ : p ∣ (m + 1).factorial + 1) : False := by
    have h := Nat.dvd_gcd hm₀ hm₁
    rw [(adjacent_coprime hm).gcd_eq_one] at h
    have := Nat.dvd_one.mp h
    have := hp.one_lt
    omega
  by_cases h : j = i + 1
  · subst j
    exact hadj (by omega) hpi hpj
  by_cases h' : i + 6 = j + 1
  · apply hadj (by omega) hpj
    simpa only [h'] using hpk
  have hcases : j = i + 2 ∨ j = i + 3 ∨ j = i + 4 := by omega
  rcases hcases with rfl | rfl | rfl
  · exact no_prime_gaps_two_four hp hpi hpj hpk
  · exact no_prime_gaps_three_three hp hpi hpj hpk
  · exact no_prime_gaps_four_two hp hpi hpj hpk

/-- Direct gcd form of the seven-term theorem. -/
theorem seven_term_gcd_eq_one {i j k : ℕ} (hij : i < j) (hjk : j < k)
    (hspan : k ≤ i + 6) :
    ((i.factorial + 1).gcd (j.factorial + 1)).gcd (k.factorial + 1) = 1 := by
  have h := Nat.gcd_dvd_left ((i.factorial + 1).gcd (j.factorial + 1))
    (k.factorial + 1)
  exact seven_term_overlap hij hjk hspan (h.trans (Nat.gcd_dvd_left ..))
    (h.trans (Nat.gcd_dvd_right ..)) (Nat.gcd_dvd_right ..)

/-- The overlaps with two later successors use disjoint prime supports. -/
theorem pairwise_overlap_coprime {i j k : ℕ} (hij : i < j) (hjk : j < k)
    (hspan : k ≤ i + 6) :
    ((i.factorial + 1).gcd (j.factorial + 1)).Coprime
      ((i.factorial + 1).gcd (k.factorial + 1)) := by
  change (((i.factorial + 1).gcd (j.factorial + 1)).gcd
    ((i.factorial + 1).gcd (k.factorial + 1))) = 1
  have hleft := Nat.gcd_dvd_left ((i.factorial + 1).gcd (j.factorial + 1))
    ((i.factorial + 1).gcd (k.factorial + 1))
  have hright := Nat.gcd_dvd_right ((i.factorial + 1).gcd (j.factorial + 1))
    ((i.factorial + 1).gcd (k.factorial + 1))
  exact seven_term_overlap hij hjk hspan (hleft.trans (Nat.gcd_dvd_left ..))
    (hleft.trans (Nat.gcd_dvd_right ..)) (hright.trans (Nat.gcd_dvd_right ..))

end Brocard.FactorialSuccessorWindowsDraft
