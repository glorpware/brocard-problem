import drafts.FactorialSuccessorWindows
import drafts.ShortBlockCertificates
import drafts.FactorialResidueTree

/-!
Claim W1.10. A prime divides three factorial successors of span
at most eight exactly when p = 23 and (i,j,k) = (14,18,22). Thus every eight
consecutive terms have common-prime multiplicity at most two.

Uncompiled draft. The coefficient cancellations are explicit. The
finite exclusions reduce a single product tree at each possible start.
No assertion is made that any tactic or kernel reduction has run.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

open Brocard.FactorialSuccessor
open Brocard.FactorialSuccessorWindowsDraft

private theorem hit_of_three {p i g h : ℕ} (hp : p.Prime) (hb : i + g + h < p)
    (hi : p ∣ i.factorial + 1) (hj : p ∣ (i + g).factorial + 1)
    (hk : p ∣ (i + g + h).factorial + 1) : Hit p i g h := by
  refine ⟨dvd_block hp (by omega) ?_, dvd_block hp (by omega) ?_⟩
  · exact Nat.ModEq.add_right_cancel' 1 (hi.modEq_zero_nat.trans hj.zero_modEq_nat)
  · exact Nat.ModEq.add_right_cancel' 1 (hj.modEq_zero_nat.trans hk.zero_modEq_nat)

private theorem case25 {p i : ℕ} (hp : p.Prime) (hb : i + 7 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 2 5) : False := by
  rcases e.prime25 hp with rfl
  · exact exclude_start 9365 14 e.gaps25.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case34 {p i : ℕ} (hp : p.Prime) (hb : i + 7 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 3 4) : False := by
  rcases e.primes34 hp with rfl | rfl
  · exact exclude_start 1 0 e.gaps34.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)
  · exact exclude_start 25406 15 e.gaps34.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case43 {p i : ℕ} (hp : p.Prime) (hb : i + 7 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 4 3) : False := by
  rcases e.primes43 hp with rfl | rfl
  · exact exclude_start 4 2 e.gaps43.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)
  · exact exclude_start 29432 15 e.gaps43.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case52 {p i : ℕ} (hp : p.Prime) (hb : i + 7 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 5 2) : False := by
  rcases e.primes52 hp with rfl | rfl
  · exact exclude_start 73 7 e.gaps52.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)
  · exact exclude_start 99 7 e.gaps52.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case26 {p i : ℕ} (hp : p.Prime) (hb : i + 8 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 2 6) : False := by
  rcases e.prime26 hp (by omega) with rfl
  · exact exclude_start 9453 14 e.gaps26.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case35 {p i : ℕ} (hp : p.Prime) (hb : i + 8 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 3 5) : False := by
  rcases e.primes35 hp with rfl | rfl | rfl
  · have hsmall : i ≤ 8 := by omega
    interval_cases i <;> norm_num [Nat.factorial] at hi
  · exact exclude_start 325 9 e.gaps35.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)
  · exact exclude_start 262 9 e.gaps35.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case44 {p i : ℕ} (hp : p.Prime) (hb : i + 8 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 4 4) : p = 23 ∧ i = 14 := by
  rcases e.primes44 hp (by omega) with rfl | rfl
  · have hsmall : i ≤ 14 := by omega
    refine ⟨rfl, ?_⟩
    interval_cases i <;> norm_num [Nat.factorial] at hi ⊢
  · exfalso
    exact exclude_start 40 6 e.gaps44.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case53 {p i : ℕ} (hp : p.Prime) (hb : i + 8 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 5 3) : False := by
  rcases e.primes53 hp with rfl | rfl
  · exact exclude_start 1199 11 e.gaps53.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)
  · exact exclude_start 31876 15 e.gaps53.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem case62 {p i : ℕ} (hp : p.Prime) (hb : i + 8 < p)
    (hi : p ∣ i.factorial + 1) (e : Hit p i 6 2) : False := by
  rcases e.prime62 hp (by omega) with rfl
  · exact exclude_start 9757 14 e.gaps62.2 (by omega) hi
      (by decide) (by decide) (by decide) (by decide) (by decide +kernel)

private theorem no_adjacent {p i : ℕ} (hp : p.Prime) (hi : 0 < i)
    (h : p ∣ i.factorial + 1) (h' : p ∣ (i + 1).factorial + 1) : False := by
  have hd := Nat.dvd_gcd h h'
  rw [(adjacent_coprime hi).gcd_eq_one] at hd
  exact hp.ne_one (Nat.dvd_one.mp hd)

/-- The only triple in any nine successive indices, including index zero. -/
theorem unique_triple {p i j k : ℕ} (hp : p.Prime) (hij : i < j) (hjk : j < k)
    (hs : k ≤ i + 8) :
    (p ∣ i.factorial + 1 ∧ p ∣ j.factorial + 1 ∧ p ∣ k.factorial + 1) ↔
      p = 23 ∧ i = 14 ∧ j = 18 ∧ k = 22 := by
  constructor
  · rintro ⟨hi, hj, hk⟩
    have hb := index_lt_divisor hp.one_lt hk
    by_cases hshort : k ≤ i + 6
    · exact (hp.ne_one (seven_term_overlap hij hjk hshort hi hj hk)).elim
    by_cases hiz : i = 0
    · subst i
      have := Nat.le_of_dvd (by decide : 0 < 2) (show p ∣ 2 from hi)
      omega
    by_cases hleft : j = i + 1
    · subst j
      exact (no_adjacent hp (by omega) hi hj).elim
    by_cases hright : k = j + 1
    · subst k
      exact (no_adjacent hp (by omega) hj hk).elim
    rcases (show k = i + 7 ∨ k = i + 8 by omega) with rfl | rfl
    · have hcases : j = i + 2 ∨ j = i + 3 ∨ j = i + 4 ∨ j = i + 5 := by omega
      rcases hcases with rfl | rfl | rfl | rfl
      · have e := hit_of_three (i := i) (g := 2) (h := 5) hp hb hi hj hk
        exact (case25 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 3) (h := 4) hp hb hi hj hk
        exact (case34 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 4) (h := 3) hp hb hi hj hk
        exact (case43 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 5) (h := 2) hp hb hi hj hk
        exact (case52 hp hb hi e).elim
    · have hcases : j = i + 2 ∨ j = i + 3 ∨ j = i + 4 ∨ j = i + 5 ∨ j = i + 6 := by omega
      rcases hcases with rfl | rfl | rfl | rfl | rfl
      · have e := hit_of_three (i := i) (g := 2) (h := 6) hp hb hi hj hk
        exact (case26 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 3) (h := 5) hp hb hi hj hk
        exact (case35 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 4) (h := 4) hp hb hi hj hk
        obtain ⟨rfl, rfl⟩ := case44 hp hb hi e
        exact ⟨rfl, rfl, rfl, rfl⟩
      · have e := hit_of_three (i := i) (g := 5) (h := 3) hp hb hi hj hk
        exact (case53 hp hb hi e).elim
      · have e := hit_of_three (i := i) (g := 6) (h := 2) hp hb hi hj hk
        exact (case62 hp hb hi e).elim
  · rintro ⟨rfl, rfl, rfl, rfl⟩
    norm_num [Nat.factorial]

/-- Every common divisor of three terms in eight consecutive positions is one. -/
theorem eight_term_overlap {i j k d : ℕ} (hij : i < j) (hjk : j < k)
    (hs : k ≤ i + 7) (hi : d ∣ i.factorial + 1) (hj : d ∣ j.factorial + 1)
    (hk : d ∣ k.factorial + 1) : d = 1 := by
  by_contra hd
  obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd hd
  obtain ⟨_, hi', _, hk'⟩ := (unique_triple hp hij hjk (by omega)).mp
    ⟨hpd.trans hi, hpd.trans hj, hpd.trans hk⟩
  omega

end Brocard.Draft.ShortBlocks
