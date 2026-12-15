import Mathlib

/-!
Claim W1.10, elimination. Three equal nonzero factorial residues force
two adjacent block products to be one. For each pair of gaps at least
two with total at most eight, the prime divides an explicit constant.

Uncompiled draft. The identities also record a necessary linear
congruence for the longer spans. Its leading coefficient need not be a
unit. The exceptional characteristics are handled separately.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

/-- A factorial block of length g, starting just after i, minus one. -/
def block (i g : ℕ) : ℤ := (((i + 1).ascFactorial g : ℕ) : ℤ) - 1

/-- Adjacent block congruences, with the original start retained. -/
def Hit (p i g h : ℕ) : Prop :=
  (p : ℤ) ∣ block i g ∧ (p : ℤ) ∣ block (i + g) h

/-- Cancel the starting factorial before passing to the integers. -/
theorem dvd_block {p i g : ℕ} (hp : p.Prime) (hi : i < p)
    (he : i.factorial ≡ (i + g).factorial [MOD p]) :
    (p : ℤ) ∣ block i g := by
  have hm : i.factorial * 1 ≡ i.factorial * (i + 1).ascFactorial g [MOD p] := by
    rw [mul_one, Nat.factorial_mul_ascFactorial]
    exact he
  have h := Nat.ModEq.cancel_left_of_coprime (hp.coprime_factorial_of_lt hi).gcd_eq_one hm
  simpa only [block, Nat.cast_one] using Nat.modEq_iff_dvd.mp h

/-- Eliminate both polynomial values with an integer linear combination. -/
theorem Hit.combine {p i g h m : ℕ} (e : Hit p i g h) (u v : ℤ)
    (hid : u * block i g + v * block (i + g) h = (m : ℤ)) : p ∣ m := by
  apply Int.natCast_dvd_natCast.mp
  rw [← hid]
  exact dvd_add (dvd_mul_of_dvd_right e.1 u) (dvd_mul_of_dvd_right e.2 v)

private theorem eval2 (i : ℕ) :
    block i 2 = ((i : ℤ) + 1) * (i + 2) - 1 := by
  change (((i + 2) * ((i + 1) * (1)) : ℕ) : ℤ) - 1 = _
  push_cast
  ring

private theorem eval3 (i : ℕ) :
    block i 3 = ((i : ℤ) + 1) * (i + 2) * (i + 3) - 1 := by
  change (((i + 3) * ((i + 2) * ((i + 1) * (1))) : ℕ) : ℤ) - 1 = _
  push_cast
  ring

private theorem eval4 (i : ℕ) :
    block i 4 = ((i : ℤ) + 1) * (i + 2) * (i + 3) * (i + 4) - 1 := by
  change (((i + 4) * ((i + 3) * ((i + 2) * ((i + 1) * (1)))) : ℕ) : ℤ) - 1 = _
  push_cast
  ring

private theorem eval5 (i : ℕ) :
    block i 5 = ((i : ℤ) + 1) * (i + 2) * (i + 3) * (i + 4) * (i + 5) - 1 := by
  change (((i + 5) * ((i + 4) * ((i + 3) * ((i + 2) * ((i + 1) * (1))))) : ℕ) : ℤ) - 1 = _
  push_cast
  ring

private theorem eval6 (i : ℕ) :
    block i 6 = ((i : ℤ) + 1) * (i + 2) * (i + 3) * (i + 4) * (i + 5) * (i + 6) - 1 := by
  change (((i + 6) * ((i + 5) * ((i + 4) * ((i + 3) * ((i + 2) * ((i + 1) *
        (1)))))) : ℕ) : ℤ) - 1 = _
  push_cast
  ring

/-- Elimination for successive gaps 2 and 2. -/
theorem Hit.gaps22 {p i : ℕ} (e : Hit p i 2 2) :
    p ∣ 2 := by
  exact e.combine
      (-9 - 2 * (i : ℤ))
      (1 + 2 * (i : ℤ)) (by
        simp only [eval2]
        push_cast
        ring)

/-- Elimination for successive gaps 2 and 3. -/
theorem Hit.gaps23 {p i : ℕ} (e : Hit p i 2 3) :
    p ∣ 11 := by
  exact e.combine
      (424 + 178 * (i : ℤ) + 19 * (i : ℤ) ^ 2)
      (-7 - 19 * (i : ℤ)) (by
        simp only [eval2, eval3]
        push_cast
        ring)

/-- Elimination for successive gaps 3 and 2. -/
theorem Hit.gaps32 {p i : ℕ} (e : Hit p i 3 2) :
    p ∣ 101 := by
  exact e.combine
      (-109 - 19 * (i : ℤ))
      (34 + 52 * (i : ℤ) + 19 * (i : ℤ) ^ 2) (by
        simp only [eval3, eval2]
        push_cast
        ring)

/-- Elimination for successive gaps 2 and 4. -/
theorem Hit.gaps24 {p i : ℕ} (e : Hit p i 2 4) :
    p ∣ 398 := by
  exact e.combine
      (7219 + 4227 * (i : ℤ) + 829 * (i : ℤ) ^ 2 + 54 * (i : ℤ) ^ 3)
      (-19 - 54 * (i : ℤ)) (by
        simp only [eval2, eval4]
        push_cast
        ring)

/-- Elimination for successive gaps 3 and 3. -/
theorem Hit.gaps33 {p i : ℕ} (e : Hit p i 3 3) :
    p ∣ 1041 := by
  exact e.combine
      (-1672 - 561 * (i : ℤ) - 48 * (i : ℤ) ^ 2)
      (79 + 129 * (i : ℤ) + 48 * (i : ℤ) ^ 2) (by
        simp only [eval3]
        push_cast
        ring)

/-- Elimination for successive gaps 4 and 2. -/
theorem Hit.gaps42 {p i : ℕ} (e : Hit p i 4 2) :
    p ∣ 398 := by
  exact e.combine
      (359 + 54 * (i : ℤ))
      (-271 - 559 * (i : ℤ) - 305 * (i : ℤ) ^ 2 - 54 * (i : ℤ) ^ 3) (by
        simp only [eval4, eval2]
        push_cast
        ring)

/-- Elimination for successive gaps 2 and 5. -/
theorem Hit.gaps25 {p i : ℕ} (e : Hit p i 2 5) :
    p ∣ 28661 ∧ p ∣ 719 * i + 1900 := by
  constructor
  · exact e.combine
      (676044 + 490807 * (i : ℤ) + 133636 * (i : ℤ) ^ 2 + 16075 * (i : ℤ) ^ 3 + 719 * (i : ℤ) ^ 4)
      (-257 - 719 * (i : ℤ)) (by
        simp only [eval2, eval5]
        push_cast
        ring)
  · exact e.combine
      (-619 - 178 * (i : ℤ) - 22 * (i : ℤ) ^ 2 - (i : ℤ) ^ 3)
      (1) (by
        simp only [eval2, eval5]
        push_cast
        ring)

/-- Elimination for successive gaps 3 and 4. -/
theorem Hit.gaps34 {p i : ℕ} (e : Hit p i 3 4) :
    p ∣ 1259641 ∧ p ∣ 13801 * i + 44895 := by
  constructor
  · exact e.combine
      (-3425241 - 1622162 * (i : ℤ) - 258727 * (i : ℤ) ^ 2 - 13801 * (i : ℤ) ^ 3)
      (21914 + 37911 * (i : ℤ) + 13801 * (i : ℤ) ^ 2) (by
        simp only [eval3, eval4]
        push_cast
        ring)
  · exact e.combine
      (4784 + 1127 * (i : ℤ) + 72 * (i : ℤ) ^ 2)
      (25 - 72 * (i : ℤ)) (by
        simp only [eval3, eval4]
        push_cast
        ring)

/-- Elimination for successive gaps 4 and 3. -/
theorem Hit.gaps43 {p i : ℕ} (e : Hit p i 4 3) :
    p ∣ 730273 ∧ p ∣ 15145 * i + 68151 := by
  constructor
  · exact e.combine
      (696998 + 204459 * (i : ℤ) + 15145 * (i : ℤ) ^ 2)
      (-73209 - 151766 * (i : ℤ) - 83299 * (i : ℤ) ^ 2 - 15145 * (i : ℤ) ^ 3) (by
        simp only [eval4, eval3]
        push_cast
        ring)
  · exact e.combine
      (-599 - 72 * (i : ℤ))
      (392 + 23 * (i : ℤ) + 72 * (i : ℤ) ^ 2) (by
        simp only [eval4, eval3]
        push_cast
        ring)

/-- Elimination for successive gaps 5 and 2. -/
theorem Hit.gaps52 {p i : ℕ} (e : Hit p i 5 2) :
    p ∣ 31951 ∧ p ∣ 719 * i + 3850 := by
  constructor
  · exact e.combine
      (-5497 - 719 * (i : ℤ))
      (16734 + 33517 * (i : ℤ) + 23936 * (i : ℤ) ^ 2 + 6935 * (i : ℤ) ^ 3 + 719 * (i : ℤ) ^ 4) (by
        simp only [eval5, eval2]
        push_cast
        ring)
  · exact e.combine
      (1)
      (91 - 18 * (i : ℤ) - 2 * (i : ℤ) ^ 2 - (i : ℤ) ^ 3) (by
        simp only [eval5, eval2]
        push_cast
        ring)

/-- Elimination for successive gaps 2 and 6. -/
theorem Hit.gaps26 {p i : ℕ} (e : Hit p i 2 6) :
    p ∣ 153752 ∧ p ∣ 5496 * i + 14488 := by
  constructor
  · exact e.combine
      (5193502 + 4406727 * (i : ℤ) + 1492041 * (i : ℤ) ^ 2 + 250698 * (i : ℤ) ^ 3 + 20860 *
        (i : ℤ) ^ 4 + 687 * (i : ℤ) ^ 5)
      (-250 - 687 * (i : ℤ)) (by
        simp only [eval2, eval6]
        push_cast
        ring)
  · exact e.combine
      (-5671 - 2043 * (i : ℤ) - 354 * (i : ℤ) ^ 2 - 30 * (i : ℤ) ^ 3 - (i : ℤ) ^ 4)
      (1) (by
        simp only [eval2, eval6]
        push_cast
        ring)

/-- Elimination for successive gaps 3 and 5. -/
theorem Hit.gaps35 {p i : ℕ} (e : Hit p i 3 5) :
    p ∣ 15968593 ∧ p ∣ 601324 * i + 1908947 := by
  constructor
  · exact e.combine
      (-71873637 - 42587460 * (i : ℤ) - 9528846 * (i : ℤ) ^ 2 - 948869 * (i : ℤ) ^ 3 -
        35372 * (i : ℤ) ^ 4)
      (55862 + 99941 * (i : ℤ) + 35372 * (i : ℤ) ^ 2) (by
        simp only [eval3, eval5]
        push_cast
        ring)
  · exact e.combine
      (357601 + 119768 * (i : ℤ) + 14406 * (i : ℤ) ^ 2 + 601 * (i : ℤ) ^ 3)
      (18 - 601 * (i : ℤ)) (by
        simp only [eval3, eval5]
        push_cast
        ring)

/-- Elimination for successive gaps 4 and 4. -/
theorem Hit.gaps44 {p i : ℕ} (e : Hit p i 4 4) :
    p ∣ 32752 ∧ p ∣ 2944 * i + 13248 := by
  constructor
  · exact e.combine
      (55225 + 23093 * (i : ℤ) + 3225 * (i : ℤ) ^ 2 + 150 * (i : ℤ) ^ 3)
      (-737 - 1493 * (i : ℤ) - 825 * (i : ℤ) ^ 2 - 150 * (i : ℤ) ^ 3) (by
        simp only [eval4]
        push_cast
        ring)
  · exact e.combine
      (-300 - 68 * (i : ℤ) - 4 * (i : ℤ) ^ 2)
      (12 + 4 * (i : ℤ) + 4 * (i : ℤ) ^ 2) (by
        simp only [eval4]
        push_cast
        ring)

/-- Elimination for successive gaps 5 and 3. -/
theorem Hit.gaps53 {p i : ℕ} (e : Hit p i 5 3) :
    p ∣ 172145119 ∧ p ∣ 695164 * i + 3840647 := by
  constructor
  · exact e.combine
      (-41910859 - 10757797 * (i : ℤ) - 695164 * (i : ℤ) ^ 2)
      (15401604 + 31388415 * (i : ℤ) + 22549737 * (i : ℤ) ^ 2 + 6586813 * (i : ℤ) ^ 3 +
        695164 * (i : ℤ) ^ 4) (by
        simp only [eval5, eval3]
        push_cast
        ring)
  · exact e.combine
      (5373 + 599 * (i : ℤ))
      (9556 - 6697 * (i : ℤ) - 1779 * (i : ℤ) ^ 2 - 599 * (i : ℤ) ^ 3) (by
        simp only [eval5, eval3]
        push_cast
        ring)

/-- Elimination for successive gaps 6 and 2. -/
theorem Hit.gaps62 {p i : ℕ} (e : Hit p i 6 2) :
    p ∣ 153752 ∧ p ∣ 5496 * i + 34976 := by
  constructor
  · exact e.combine
      (5933 + 687 * (i : ℤ))
      (-74765 - 178878 * (i : ℤ) - 147075 * (i : ℤ) ^ 2 - 56208 * (i : ℤ) ^ 3 - 10055 *
        (i : ℤ) ^ 4 - 687 * (i : ℤ) ^ 5) (by
        simp only [eval6, eval2]
        push_cast
        ring)
  · exact e.combine
      (-1)
      (649 - 45 * (i : ℤ) + 30 * (i : ℤ) ^ 2 + 6 * (i : ℤ) ^ 3 + (i : ℤ) ^ 4) (by
        simp only [eval6, eval2]
        push_cast
        ring)

private theorem two_primes {p q r : ℕ} (hp : p.Prime) (hq : q.Prime) (hr : r.Prime)
    (hd : p ∣ q * r) : p = q ∨ p = r := by
  rwa [hp.dvd_mul, Nat.prime_dvd_prime_iff_eq hp hq, Nat.prime_dvd_prime_iff_eq hp hr] at hd

private theorem strip_twos {p m k : ℕ} (hp : p.Prime) (h : 2 < p)
    (hd : p ∣ 2 ^ k * m) : p ∣ m := by
  rcases hp.dvd_mul.mp hd with ha | hb
  · have := Nat.le_of_dvd (by decide : 0 < 2) (hp.dvd_of_dvd_pow ha)
    omega
  · exact hb

/-- Prime factors for successive gaps three and four. -/
theorem Hit.primes34 {p i : ℕ} (e : Hit p i 3 4) (hp : p.Prime) :
    p = 23 ∨ p = 54767 :=
  two_primes (q := 23) (r := 54767) hp (by norm_num) (by norm_num)
    e.gaps34.1

theorem Hit.primes43 {p i : ℕ} (e : Hit p i 4 3) (hp : p.Prime) :
    p = 23 ∨ p = 31751 :=
  two_primes (q := 23) (r := 31751) hp (by norm_num) (by norm_num)
    e.gaps43.1

theorem Hit.primes52 {p i : ℕ} (e : Hit p i 5 2) (hp : p.Prime) :
    p = 89 ∨ p = 359 :=
  two_primes (q := 89) (r := 359) hp (by norm_num) (by norm_num)
    e.gaps52.1

theorem Hit.prime25 {p i : ℕ} (e : Hit p i 2 5) (hp : p.Prime) : p = 28661 :=
  (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 28661)).mp e.gaps25.1

/-- The factor 2 cannot occur in a nonzero row of span eight. -/
theorem Hit.prime26 {p i : ℕ} (e : Hit p i 2 6) (hp : p.Prime) (h : 2 < p) :
    p = 19219 :=
  (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 19219)).mp
    (strip_twos (k := 3) hp h e.gaps26.1)

theorem Hit.primes35 {p i : ℕ} (e : Hit p i 3 5) (hp : p.Prime) :
    p = 17 ∨ p = 347 ∨ p = 2707 := by
  have hd : p ∣ 17 * (347 * 2707) := e.gaps35.1
  rcases hp.dvd_mul.mp hd with ha | hb
  · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 17)).mp ha)
  · exact Or.inr (two_primes hp (by norm_num) (by norm_num) hb)

theorem Hit.primes44 {p i : ℕ} (e : Hit p i 4 4) (hp : p.Prime) (h : 2 < p) :
    p = 23 ∨ p = 89 :=
  two_primes (q := 23) (r := 89) hp (by norm_num) (by norm_num)
    (strip_twos (k := 4) hp h e.gaps44.1)

theorem Hit.primes53 {p i : ℕ} (e : Hit p i 5 3) (hp : p.Prime) :
    p = 3299 ∨ p = 52181 :=
  two_primes (q := 3299) (r := 52181) hp (by norm_num) (by norm_num)
    e.gaps53.1

theorem Hit.prime62 {p i : ℕ} (e : Hit p i 6 2) (hp : p.Prime) (h : 2 < p) :
    p = 19219 :=
  (Nat.prime_dvd_prime_iff_eq hp (by norm_num : Nat.Prime 19219)).mp
    (strip_twos (k := 3) hp h e.gaps62.1)

end Brocard.Draft.ShortBlocks
