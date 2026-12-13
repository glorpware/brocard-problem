import Brocard.Modular.ReflectedDoubleLift
import Brocard.Modular.ReflectedFactorialProduct
import Brocard.Modular.WilsonDigits
import Brocard.Modular.WilsonOffset

/-!
Claim U1.11. At two odd reflected indices with an initial hit, the
two tests for simultaneous divisibility modulo p² are a harmonic sum
and one integer that depends only on the radius. The signed transfer
also works with a factorial predecessor.
-/

namespace Brocard.PrimeJets

variable {a b p r j : ℕ}

def oddProduct (r : ℕ) : ℕ := (2 * r - 1).doubleFactorial

def centralConstant (r : ℕ) (e : ℤ) : ℤ :=
  (oddProduct r : ℤ) ^ 2 - (-1) ^ r * e * 4 ^ r

theorem oddProduct_succ (r : ℕ) : oddProduct (r + 1) = (2 * r + 1) * oddProduct r := by
  cases r with
  | zero => rfl
  | succ r =>
    unfold oddProduct
    rw [show 2 * (r.succ + 1) - 1 = 2 * r.succ - 1 + 2 by omega,
      Nat.doubleFactorial_add_two, show 2 * r.succ - 1 + 2 = 2 * r.succ + 1 by omega]

/-- At the first two depths every p² term in the product vanishes. -/
theorem reduced_odd_product (p r : ℕ) (hj : j ≤ 2) :
    (oddSquareProduct p r : ZMod (p ^ j)) = (-1) ^ r * (oddProduct r : ZMod (p ^ j)) ^ 2 := by
  have hp0 : (p : ZMod (p ^ j)) ^ 2 = 0 := by
    rw [← Nat.cast_pow, ZMod.natCast_eq_zero_iff]
    exact pow_dvd_pow _ hj
  induction r with
  | zero => simp [oddSquareProduct, show oddProduct 0 = 1 by rfl]
  | succ r ih =>
    rw [oddSquareProduct, Int.cast_mul, ih, oddProduct_succ]
    push_cast
    rw [hp0, pow_succ (-1 : ZMod (p ^ j))]
    ring

theorem two_unit (hp : p.Prime) (ho : p ≠ 2) (j : ℕ) : IsUnit (2 : ZMod (p ^ j)) := by
  have h : ¬ p ∣ 2 := fun hd => ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp hd)
  simpa only [Nat.cast_ofNat] using
    (ZMod.isUnit_iff_coprime 2 (p ^ j)).mpr (hp.coprime_pow_of_not_dvd h)

/-- The quotient Q = b!/a! has residue e precisely when the
corresponding central constant vanishes. -/
theorem central_constant_iff (hp : p.Prime) (ho : p ≠ 2) (hc : p = 2 * (a + r) + 1)
    (hj : j ≤ 2) (e : ℤ) :
    ((a + 1).ascFactorial (2 * r) : ZMod (p ^ j)) = e ↔
      (p : ℤ) ^ j ∣ centralConstant r e := by
  have hpr := reflected_factorial_product a r
  rw [show 2 * ((a : ℤ) + r) + 1 = p by exact_mod_cast hc.symm] at hpr
  have hmod := congrArg (Int.castRingHom (ZMod (p ^ j))) hpr
  simp only [Int.coe_castRingHom, Int.cast_mul, Int.cast_pow, Int.cast_ofNat,
    Int.cast_natCast, reduced_odd_product p r hj] at hmod
  have hu : IsUnit ((4 : ZMod (p ^ j)) ^ r) := by
    rw [show (4 : ZMod (p ^ j)) = 2 ^ 2 by norm_num]
    exact ((two_unit hp ho j).pow 2).pow r
  have hs : (-1 : ZMod (p ^ j)) ^ r * (-1) ^ r = 1 := by
    rw [← mul_pow]; simp
  rw [← Nat.cast_pow, ← ZMod.intCast_zmod_eq_zero_iff_dvd, centralConstant]
  push_cast
  constructor
  · intro h
    rw [h] at hmod
    linear_combination -((-1 : ZMod (p ^ j)) ^ r) * hmod -
      (oddProduct r : ZMod (p ^ j)) ^ 2 * hs
  · intro h
    apply hu.mul_left_cancel
    linear_combination hmod + (-1 : ZMod (p ^ j)) ^ r * h +
      (e : ZMod (p ^ j)) * 4 ^ r * hs

/-- Under initial divisibility the sum modulo p² can be read from
the sum of the two quotients modulo p. -/
theorem sum_digits_iff (hp : p.Prime) {A B : ℕ} (hA : p ∣ A) (hB : p ∣ B) :
    (A : ZMod (p ^ 2)) + B = 0 ↔
      ((A / p : ℕ) : ZMod p) + ((B / p : ℕ) : ZMod p) = 0 := by
  rw [← Nat.cast_add, ZMod.natCast_eq_zero_iff, ← Nat.cast_add, ZMod.natCast_eq_zero_iff,
    pow_two, show A + B = p * (A / p + B / p) by
      rw [mul_add, Nat.mul_div_cancel' hA, Nat.mul_div_cancel' hB]]
  exact mul_dvd_mul_iff_left hp.ne_zero

/-- Main two-digit criterion with r = (b-a)/2 and the odd-endpoint sign. -/
theorem odd_double_criterion (hp : p.Prime) (ha : Odd a) (hc : p = 2 * (a + r) + 1)
    (hb : b = a + 2 * r) (hd : p ∣ a.factorial + 1) :
    (p ^ 2 ∣ a.factorial + 1 ∧ p ^ 2 ∣ b.factorial + 1) ↔
      harmonicResidue p a = (wilsonQuotient p : ZMod p) ∧ (p : ℤ) ^ 2 ∣ centralConstant r 1 := by
  have ho : p ≠ 2 := by omega
  have hsize : b + a + 1 = p := by omega
  have hdb := (odd_reflection hp hsize ha).mpr hd
  have hsum := reflected_digit_sum hp hsize ha hdb
  have hf : b.factorial = (a + 1).ascFactorial (2 * r) * a.factorial := by
    rw [hb, mul_comm _ a.factorial, Nat.factorial_mul_ascFactorial]
  have hrel : (((b.factorial + 1 : ℕ) : ZMod (p ^ 2)) - 1) =
      ((a + 1).ascFactorial (2 * r) : ZMod (p ^ 2)) *
        (((a.factorial + 1 : ℕ) : ZMod (p ^ 2)) - 1) := by
    rw [hf]
    push_cast; ring
  rw [← ZMod.natCast_eq_zero_iff, ← ZMod.natCast_eq_zero_iff,
    reflected_double_lift _ _ _ (two_unit hp ho 2) hrel,
    sum_digits_iff hp hd hdb, add_comm, hsum, sub_eq_zero, eq_comm (a := (wilsonQuotient p : ZMod p)),
    ← central_constant_iff hp ho hc le_rfl 1, Int.cast_one]

end Brocard.PrimeJets

/-!
Claim U1.11, signed extension. A reflected factorial successor can
have a predecessor as its companion. If either signed endpoint vanishes
at depth one or two, the central constant detects simultaneous vanishing.
The two classes modulo four have different effective spacing bounds.
-/

namespace Brocard.PrimeJets

variable {a b p r j : ℕ}

/-- The sign s is either 1 or -1. The companion sign includes
the parity of the smaller index. -/
theorem signed_reflection (hp : p.Prime) (he : b + a + 1 = p) {s : ℤ} (hs : s ^ 2 = 1) :
    (p : ℤ) ∣ a.factorial + s ↔ (p : ℤ) ∣ (b.factorial : ℤ) + (-1) ^ (a+1) * s := by
  letI : Fact p.Prime := ⟨hp⟩
  let A := (a.factorial : ZMod p)
  let B := (b.factorial : ZMod p)
  let e := (-1 : ZMod p) ^ (a+1)
  have he2 : e ^ 2 = 1 := by unfold e; rw [← pow_mul, mul_comm, pow_mul]; simp
  have hs2 : (s : ZMod p) ^ 2 = 1 := by rw [← Int.cast_pow, hs, Int.cast_one]
  have hw : B * A = e := wilson_tail_mul hp he
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd, ← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  change A + s = 0 ↔ B + e * s = 0
  have hs0 : (s : ZMod p) ≠ 0 := by intro h; simp [h] at hs2
  have he0 : e ≠ 0 := by intro h; simp [h] at he2
  constructor
  · intro h
    apply mul_left_cancel₀ hs0
    rw [mul_zero]
    linear_combination B * h - hw + e * hs2
  · intro h
    apply mul_left_cancel₀ (mul_ne_zero he0 hs0)
    rw [mul_zero]
    linear_combination A * h - hw + e * hs2

theorem signed_transfer (hp : p.Prime) (ho : p ≠ 2) (hc : p = 2 * (a + r) + 1)
    (hb : b = a + 2 * r) (hj : j ≤ 2) {s : ℤ} (hs : s ^ 2 = 1) :
    let e := (-1 : ℤ) ^ (a + 1)
    let F := (a.factorial : ℤ) + s
    let G := (b.factorial : ℤ) + e * s
    (p : ℤ) ^ j ∣ F ∨ (p : ℤ) ^ j ∣ G →
      ((p : ℤ) ^ j ∣ F ∧ (p : ℤ) ^ j ∣ G ↔ (p : ℤ) ^ j ∣ centralConstant r e) := by
  intro e F G
  let Q := (a + 1).ascFactorial (2*r)
  have hf : b.factorial = Q * a.factorial := by
    unfold Q; rw [hb, mul_comm _ a.factorial, Nat.factorial_mul_ascFactorial]
  have hq : ¬ p ∣ Q := by
    intro hd
    have hh : p ∣ b.factorial := hf.symm ▸ dvd_mul_of_dvd_left hd _
    have := hp.dvd_factorial.mp hh
    omega
  have hu : IsUnit (Q : ZMod (p ^ j)) :=
    (ZMod.isUnit_iff_coprime _ _).mpr (hp.coprime_pow_of_not_dvd hq)
  have hsu : IsUnit (s : ZMod (p ^ j)) := by
    have h2 : (s : ZMod (p ^ j)) * s = 1 := by
      rw [← Int.cast_mul, ← pow_two, hs, Int.cast_one]
    exact isUnit_of_mul_eq_one _ _ h2
  have hr : (G : ZMod (p ^ j)) = Q * (F : ZMod (p ^ j)) + s * ((e : ZMod (p ^ j)) - Q) := by
    unfold G F
    rw [hf]
    push_cast; ring
  rw [← central_constant_iff hp ho hc hj e, ← Nat.cast_pow, ← ZMod.intCast_zmod_eq_zero_iff_dvd,
    ← ZMod.intCast_zmod_eq_zero_iff_dvd]
  change ((F : ZMod (p ^ j)) = 0 ∨ (G : ZMod (p ^ j)) = 0) →
    ((F : ZMod (p ^ j)) = 0 ∧ (G : ZMod (p ^ j)) = 0 ↔ (Q : ZMod (p ^ j)) = e)
  intro h
  constructor
  · rintro ⟨hF,hG⟩
    rw [hF, hG, mul_zero, zero_add] at hr
    exact (sub_eq_zero.mp (hsu.mul_right_eq_zero.mp hr.symm)).symm
  · intro hQ
    rw [← hQ, sub_self, mul_zero, add_zero] at hr
    rcases h with h | h
    · exact ⟨h, by rw [hr, h, mul_zero]⟩
    exact ⟨hu.mul_right_eq_zero.mp (hr.symm.trans h), h⟩

theorem odd_oddProduct (r : ℕ) : Odd (oddProduct r) := by
  induction r with
  | zero => exact ⟨0, rfl⟩
  | succ r ih => rw [oddProduct_succ]; exact Odd.mul ⟨r, rfl⟩ ih

/-- At odd p the factors L−2^r and L+2^r cannot share p. -/
theorem odd_difference_bound (hp : p.Prime) (ho : p ≠ 2) {x y : ℕ} (hpar : Odd x)
    (hy : Even y) (hy0 : ¬ p ∣ y) (hd : (p : ℤ) ^ j ∣ (x : ℤ) ^ 2 - (y : ℤ) ^ 2) :
    p ^ j ≤ x + y := by
  rw [sq_sub_sq] at hd
  have h := Int.natAbs_dvd_natAbs.mpr hd
  rw [Int.natAbs_pow, Int.natAbs_natCast, Int.natAbs_mul, ← Nat.cast_add, Int.natAbs_natCast] at h
  have hx : x ≠ y := by
    obtain ⟨u,hu⟩ := hpar
    obtain ⟨v,hv⟩ := hy
    omega
  by_cases hs : p ∣ x + y
  · have hn : ¬ p ∣ ((x : ℤ) - y).natAbs := by
      intro hh
      have hh' : (p : ℤ) ∣ (x : ℤ) - y := Int.natAbs_dvd_natAbs.mp (by simpa using hh)
      have hd' : (p : ℤ) ∣ ((x + y : ℕ) : ℤ) := Int.natCast_dvd_natCast.mpr hs
      have h2 : p ∣ 2 * y := Int.natCast_dvd_natCast.mp (by
        rw [show ((2 * y : ℕ) : ℤ) = ↑(x + y : ℕ) - ((x : ℤ) - y) by push_cast; ring]
        exact dvd_sub hd' hh')
      exact ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ((hp.dvd_mul.mp h2).resolve_right hy0))
    have ht : p ^ j ∣ x + y := (hp.coprime_pow_of_not_dvd hn).symm.dvd_of_dvd_mul_right h
    exact Nat.le_of_dvd (by omega) ht
  · have ht : p ^ j ∣ ((x : ℤ) - y).natAbs :=
      (hp.coprime_pow_of_not_dvd hs).symm.dvd_of_dvd_mul_left h
    exact (Nat.le_of_dvd (by omega) ht).trans (by simpa using Int.natAbs_sub_le (x : ℤ) (y : ℤ))

theorem central_spacing (hp : p.Prime) (ho : p ≠ 2) (hr : 0 < r)
    (hc : p = 2 * (a + r) + 1) (hd : (p : ℤ) ^ j ∣ centralConstant r ((-1) ^ (a + 1))) :
    (p % 4 = 3 → p ^ j ≤ oddProduct r + 2 ^ r) ∧
    (p % 4 = 1 → p ^ j ≤ oddProduct r ^ 2 + 4 ^ r) := by
  rw [centralConstant, ← pow_add] at hd
  constructor
  · intro hm
    have he : Even (r + (a + 1)) := ⟨(r + (a + 1)) / 2, by omega⟩
    rw [he.neg_one_pow, one_mul] at hd
    have h2 : ¬ p ∣ 2 ^ r := fun h =>
      ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow h))
    apply odd_difference_bound hp ho (odd_oddProduct r) (even_two.pow_of_ne_zero hr.ne') h2
    rw [Nat.cast_pow, Nat.cast_ofNat, ← pow_mul, mul_comm r 2, pow_mul]
    norm_num
    exact hd
  · intro hm
    have he : Odd (r + (a + 1)) := ⟨(r + (a + 1)) / 2, by omega⟩
    rw [he.neg_one_pow, neg_one_mul, sub_neg_eq_add] at hd
    apply Nat.le_of_dvd (by positivity)
    exact Int.natCast_dvd_natCast.mp (by push_cast; exact hd)

theorem reflected_two_digits (hp : p.Prime) (ha : Odd a) (hb : Odd b) (hab : a < b)
    (hsize : a + b = p - 1) (hd : p ∣ a.factorial + 1) :
    let r := (b - a) / 2
    (p ^ 2 ∣ a.factorial + 1 ∧ p ^ 2 ∣ b.factorial + 1) ↔
      harmonicResidue p a = (wilsonQuotient p : ZMod p) ∧
        (p : ℤ) ^ 2 ∣ ((2 * r - 1).doubleFactorial : ℤ) ^ 2 -
          (-1) ^ ((p + 1) / 2) * 4 ^ r := by
  intro r
  obtain ⟨x, hx⟩ := ha
  obtain ⟨y, hy⟩ := hb
  have hpos := hp.pos
  have hc : p = 2 * (a + r) + 1 := by unfold r; omega
  have he : b = a + 2 * r := by unfold r; omega
  have ho : Odd a := ⟨x, hx⟩
  have hpar : (-1 : ℤ) ^ ((p + 1) / 2) = (-1) ^ r := by
    rw [show (p + 1) / 2 = (a + 1) + r by omega, pow_add, ho.add_one.neg_one_pow, one_mul]
  rw [hpar, odd_double_criterion hp ho hc he hd, centralConstant, mul_one]
  rfl

end Brocard.PrimeJets
