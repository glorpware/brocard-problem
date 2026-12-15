import drafts.UnitHeightCommonDivisor
import drafts.UnitHeightThird

/-!
Claim A4.64. For two positive fourth-power differences KA and LB, the
next reduction gives h ∣ p³d(AB⁴ + p⁸d⁵). The retained common divisor
D of h and p³d satisfies D⁴ ≤ (AB)⁹.

Uncompiled draft. The bound is proved by divisibility. The sign and
growth arguments giving the positive regime are in A4.65 and A4.66.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

variable {u v e f K L h j p d A B : ℤ}

private theorem fifth_multiple
    (hk : gcd h (K ^ 2) ∣ p ^ 2)
    (ht : h ∣ K ^ 2 * (p * (-d) + K * L ^ 4))
    (ha : K * A = h * j ^ 4 - p * d ^ 2) (hb : L * B = j * h ^ 4 - p ^ 2 * d) :
    h ∣ p ^ 3 * d * (A * B ^ 4 + p ^ 8 * d ^ 5) := by
  have hc : h ∣ p ^ 2 * (p * (-d) + K * L ^ 4) :=
    (dvd_gcd_mul_of_dvd_mul ht).trans (mul_dvd_mul hk dvd_rfl)
  have hx : -(p * d ^ 2) ≡ K * A [ZMOD h] := by
    rw [Int.modEq_iff_dvd, ha, sub_neg_eq_add, sub_add_cancel]
    exact dvd_mul_right _ _
  have hy : -(p ^ 2 * d) ≡ L * B [ZMOD h] := by
    rw [Int.modEq_iff_dvd, hb, sub_neg_eq_add, sub_add_cancel]
    exact dvd_mul_of_dvd_right (dvd_pow_self _ (by decide : 4 ≠ 0)) _
  have hz := ((hx.mul (hy.pow 4)).mul_left (p ^ 2)).dvd
  have hw := dvd_mul_of_dvd_left hc (A * B ^ 4)
  convert dvd_sub hz hw using 1
  ring

/-- A common factor of K and L divides both middle quotients.
Its square divides both subsequent quotients. -/
private theorem propagation {g : ℤ} (hg : g ∣ K) (hl : g ∣ L)
    (hgu : IsCoprime g u) (hgv : IsCoprime g v)
    (hge : IsCoprime g e) (hgf : IsCoprime g f)
    (hu : e * f * L - K ^ 2 = u * h) (hv : e * f * K + L ^ 2 = v * j)
    (hp : e * p = h * j + K * L ^ 2) (hd : f * d = K ^ 2 * L - h * j) :
    g ∣ h ∧ g ∣ j ∧ g ^ 2 ∣ p ∧ g ^ 2 ∣ d := by
  have hh : g ∣ h := by
    apply hgu.dvd_of_dvd_mul_left
    rw [← hu, pow_two]
    exact dvd_sub (dvd_mul_of_dvd_right hl _) (dvd_mul_of_dvd_left hg _)
  have hj : g ∣ j := by
    apply hgv.dvd_of_dvd_mul_left
    rw [← hv, pow_two]
    exact dvd_add (dvd_mul_of_dvd_right hg _) (dvd_mul_of_dvd_left hl _)
  have hm : g ^ 2 ∣ h * j := by rw [pow_two]; exact mul_dvd_mul hh hj
  refine ⟨hh, hj, ?_, ?_⟩
  · apply (hge.pow_left (m := 2)).dvd_of_dvd_mul_left
    rw [hp]
    exact dvd_add hm (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hl 2) _)
  · apply (hgf.pow_left (m := 2)).dvd_of_dvd_mul_left
    rw [hd]
    exact dvd_sub (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd hg 2) _) hm

private theorem fifth_power {g x y z w a b : ℤ}
    (hx : g ∣ x) (hy : g ∣ y) (hz : g ^ 2 ∣ z) (hw : g ^ 2 ∣ w)
    (he : a * b = x * y ^ 4 - z * w ^ 2) : g ^ 5 ∣ a * b := by
  rw [he]
  apply dvd_sub
  · rw [show g ^ 5 = g * g ^ 4 by ring]
    exact mul_dvd_mul hx (pow_dvd_pow_of_dvd hy 4)
  · have hs : g ∣ z := (dvd_pow_self _ (by decide : 2 ≠ 0)).trans hz
    rw [show g ^ 5 = g * (g ^ 2) ^ 2 by ring]
    exact mul_dvd_mul hs (pow_dvd_pow_of_dvd hw 2)

private theorem fourth_common {g s t : ℤ} (hg : g ≠ 0) (he : g = K * s + L * t)
    (ha : g ^ 5 ∣ K * A) (hb : g ^ 5 ∣ L * B) : g ^ 4 ∣ A * B := by
  apply (mul_dvd_mul_iff_left hg).mp
  rw [show g * g ^ 4 = g ^ 5 by ring]
  calc
    _ ∣ K * A * (s * B) + L * B * (t * A) :=
      dvd_add (dvd_mul_of_dvd_left ha _) (dvd_mul_of_dvd_left hb _)
    _ = g * (A * B) := by rw [he]; ring

/-- The extra square in D is paid for by cubing a linear combination.
This avoids assuming that A or B is a unit. -/
private theorem cube_bound {D a b : ℤ} (hh : D ∣ h) (hd : D ∣ p ^ 3 * d) :
    D ^ 2 ∣ (a * h - b * (p ^ 2 * d)) ^ 3 := by
  have hp : D ∣ (p ^ 2 * d) ^ 2 := hd.trans ⟨p * d, by ring⟩
  have hq : D ^ 2 ∣ (p ^ 2 * d) ^ 3 :=
    (pow_dvd_pow_of_dvd hd 2).trans ⟨d, by ring⟩
  rw [show (a * h - b * (p ^ 2 * d)) ^ 3 =
      h ^ 2 * (a ^ 3 * h - 3 * a ^ 2 * b * (p ^ 2 * d)) +
      h * (p ^ 2 * d) ^ 2 * (3 * a * b ^ 2) - (p ^ 2 * d) ^ 3 * b ^ 3 by ring]
  have hr : D ^ 2 ∣ h * (p ^ 2 * d) ^ 2 := by rw [pow_two]; exact mul_dvd_mul hh hp
  exact dvd_sub (dvd_add (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd hh 2) _)
    (dvd_mul_of_dvd_left hr _)) (dvd_mul_of_dvd_left hq _)

private theorem retained {D g s t : ℤ}
    (hh : D ∣ h) (hd : D ∣ p ^ 3 * d)
    (he : g = K * s + L * t) (hg : g ^ 4 ∣ A * B)
    (hu : e * f * L - K ^ 2 = u * h) (hb : L * B = j * h ^ 4 - p ^ 2 * d) :
    D ^ 4 ∣ (A * B) ^ 9 := by
  let b := s ^ 2 * e * f + 2 * K * s * t + L * t ^ 2
  have hi : g ^ 2 * B = (b * j * h ^ 3 - s ^ 2 * B * u) * h - b * (p ^ 2 * d) := by
    rw [he]
    dsimp only [b]
    linear_combination -(s ^ 2 * B) * hu +
      (s ^ 2 * e * f + 2 * K * s * t + L * t ^ 2) * hb
  have hc : D ^ 2 ∣ (g ^ 2 * B) ^ 3 := by
    rw [hi]
    exact cube_bound hh hd
  calc
    D ^ 4 = (D ^ 2) ^ 2 := by ring
    _ ∣ ((g ^ 2 * B) ^ 3) ^ 2 := pow_dvd_pow_of_dvd hc 2
    _ = (g ^ 4) ^ 3 * B ^ 6 := by ring
    _ ∣ (A * B) ^ 3 * (A * B) ^ 6 :=
      mul_dvd_mul (pow_dvd_pow_of_dvd hg 3) (pow_dvd_pow_of_dvd (dvd_mul_left B A) 6)
    _ = _ := by ring

/-- The first further reduction and the bound on its common divisor. -/
theorem fifth_exchange (hK : 0 < K) (hA : 0 < A) (hB : 0 < B)
    (hP : 0 < p) (hD : 0 < d) (hh : 0 < h)
    (hku : IsCoprime K u) (hlv : IsCoprime L v)
    (hke : IsCoprime K e) (hlf : IsCoprime L f)
    (hu : e * f * L - K ^ 2 = u * h) (hv : e * f * K + L ^ 2 = v * j)
    (hp : e * p = h * j + K * L ^ 2) (hd : f * d = K ^ 2 * L - h * j)
    (ha : K * A = h * j ^ 4 - p * d ^ 2) (hb : L * B = j * h ^ 4 - p ^ 2 * d) :
    h ∣ p ^ 3 * d * (A * B ^ 4 + p ^ 8 * d ^ 5) ∧
    h ≤ gcd h (p ^ 3 * d) * (A * B ^ 4 + p ^ 8 * d ^ 5) ∧
    gcd h (p ^ 3 * d) ^ 4 ≤ (A * B) ^ 9 := by
  have hq : f * (-d) = h * j - K ^ 2 * L := by rw [mul_neg, hd, neg_sub]
  have hm := fifth_multiple (common_divisors hke hlf hp hq).1 (third_pair hu hv hp hq).1 ha hb
  refine ⟨hm, ?_, ?_⟩
  · have hpos : 0 < gcd h (p ^ 3 * d) := by
      rw [← Int.coe_gcd]
      exact Int.natCast_pos.mpr (Int.gcd_pos_of_ne_zero_left _ hh.ne')
    exact Int.le_of_dvd (by positivity) (dvd_gcd_mul_of_dvd_mul hm)
  · let g := gcd K L
    have hg : g ≠ 0 := fun hz => hK.ne' ((gcd_eq_zero_iff K L).mp hz).1
    have hgK : g ∣ K := gcd_dvd_left _ _
    have hgL : g ∣ L := gcd_dvd_right _ _
    have hbez : g = K * Int.gcdA K L + L * Int.gcdB K L := Int.gcd_eq_gcd_ab K L
    obtain ⟨hx, hy, hz, hw⟩ := propagation hgK hgL
      (hku.of_isCoprime_of_dvd_left hgK) (hlv.of_isCoprime_of_dvd_left hgL)
      (hke.of_isCoprime_of_dvd_left hgK) (hlf.of_isCoprime_of_dvd_left hgL) hu hv hp hd
    have h1 := fifth_power hx hy hz hw ha
    have h2 := fifth_power hy hx hw hz
      (show L * B = j * h ^ 4 - d * p ^ 2 by rw [hb, mul_comm d])
    have hab := fourth_common hg hbez h1 h2
    exact Int.le_of_dvd (by positivity)
      (retained (gcd_dvd_left _ _) (gcd_dvd_right _ _) hbez hab hu hb)

end Brocard.Draft.UnitHeight
