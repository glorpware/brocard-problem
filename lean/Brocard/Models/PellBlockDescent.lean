import Mathlib

/-!
Claim R4.14. For a radicand 4h with h not divisible by four, the
fundamental Pell unit has a minus sign modulo four or at an odd prime
of h. In the second case the prime divides (x+1)/2.
-/

namespace Brocard.PellBlockSigns

private theorem square_factor {a b z : ℕ} (hc : a.Coprime b)
    (he : a * b = z ^ 2) : ∃ t : ℕ, a = t ^ 2 :=
  exists_eq_pow_of_mul_eq_pow (by simp [gcd_eq_nat_gcd, hc.gcd_eq_one]) he

private theorem square_mod_four (w : ℕ) : w ^ 2 % 4 = 0 ∨ w ^ 2 % 4 = 1 := by
  have eq := (Nat.mod_modEq w 4).pow 2
  change (w % 4) ^ 2 % 4 = w ^ 2 % 4 at eq
  have bound := Nat.mod_lt w (by decide : 0 < 4)
  interval_cases hw : w % 4 <;> simp_all

private theorem smaller_solution {a h z : ℕ} (h4 : ¬4 ∣ h) (ha : 0 < a)
    (heven : 2 ∣ a) (hc : (a + 1).Coprime h) (he : a * (a + 1) = h * z ^ 2) :
    ∃ t s : ℕ, 1 < t ∧ t < 2 * a + 1 ∧ t ^ 2 = 1 + 4 * h * s ^ 2 := by
  have hpos : 0 < h := by omega
  have hdvd : h ∣ a := hc.symm.dvd_mul_right.mp (he ▸ dvd_mul_right h _)
  obtain ⟨k, hk⟩ := hdvd
  have prod : k * (a + 1) = z ^ 2 := by
    apply Nat.eq_of_mul_eq_mul_left hpos
    calc h * (k * (a + 1)) = a * (a + 1) := by rw [← Nat.mul_assoc, ← hk]
         _ = h * z ^ 2 := he
  have cop : k.Coprime (a + 1) := by
    apply Nat.Coprime.of_dvd_left (show k ∣ a by rw [hk]; exact dvd_mul_left _ _)
    simp [Nat.coprime_self_add_right]
  obtain ⟨t, ht⟩ := square_factor cop.symm (by simpa [Nat.mul_comm] using prod)
  obtain ⟨w, hw⟩ := square_factor cop prod
  have a4 : a % 4 = 0 := by
    rcases square_mod_four t with h0 | h1 <;> omega
  have weven : 2 ∣ w := by
    by_contra hn
    have wmod : w ^ 2 % 4 = 1 := by
      rcases square_mod_four w with hz | ho
      · have : 2 ∣ w ^ 2 := by omega
        exact (hn (Nat.prime_two.dvd_of_dvd_pow this)).elim
      · exact ho
    have eq : a % 4 = h % 4 := by rw [hk, hw, Nat.mul_mod, wmod]; simp
    omega
  obtain ⟨s, hs⟩ := weven
  refine ⟨t, s, ?_, ?_, ?_⟩
  · by_contra! hsmall
    interval_cases t <;> omega
  · nlinarith [Nat.le_mul_self t]
  · rw [← ht, hk, hw, hs]
    ring

private theorem fundamental_not_coprime {h : ℕ} (h4 : ¬4 ∣ h)
    {u : Pell.Solution₁ (4 * (h : ℤ))} (hu : Pell.IsFundamental u) :
    u.x % 4 ≠ 1 ∨ ¬(u.x.toNat / 2 + 1).Coprime h := by
  by_contra! hn
  let a := u.x.toNat / 2
  have hx : (u.x.toNat : ℤ) = u.x := Int.toNat_of_nonneg hu.x_pos.le
  have hy : (u.y.toNat : ℤ) = u.y := Int.toNat_of_nonneg hu.2.1.le
  have xval : u.x.toNat = 2 * a + 1 := by dsimp [a]; omega
  have apos : 0 < a := by have := hu.1; omega
  have even : 2 ∣ a := by dsimp [a]; omega
  have norm : u.x.toNat ^ 2 = 1 + 4 * h * u.y.toNat ^ 2 := by
    exact_mod_cast (show (u.x.toNat : ℤ) ^ 2 =
      1 + 4 * (h : ℤ) * (u.y.toNat : ℤ) ^ 2 by rw [hx, hy, u.prop_x])
  rw [xval] at norm
  have product : a * (a + 1) = h * u.y.toNat ^ 2 := by nlinarith only [norm]
  obtain ⟨t, s, ht, hlt, he⟩ := smaller_solution h4 apos even hn.2 product
  have inteq : (t : ℤ) ^ 2 = 1 + 4 * (h : ℤ) * (s : ℤ) ^ 2 := by exact_mod_cast he
  let v : Pell.Solution₁ (4 * (h : ℤ)) := Pell.Solution₁.mk t s (by linarith)
  have hv : 1 < v.x := by change 1 < (t : ℤ); exact_mod_cast ht
  have minimal := hu.x_le_x hv
  change u.x ≤ (t : ℤ) at minimal
  omega

/-- In the integer Pell order with radicand 4h, where four does not divide h,
the fundamental scalar differs from one modulo four or equals minus one
modulo some odd prime dividing h. -/
theorem fundamental_detected {h : ℕ} (h4 : ¬4 ∣ h)
    {u : Pell.Solution₁ (4 * (h : ℤ))} (hu : Pell.IsFundamental u) :
    u.x % 4 ≠ 1 ∨ ∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ∣ h ∧ (p : ℤ) ∣ u.x + 1 := by
  by_cases hx : u.x % 4 = 1
  · right
    have hc := (fundamental_not_coprime h4 hu).resolve_left (by simp [hx])
    obtain ⟨p, hp, hb, hh⟩ := Nat.Prime.not_coprime_iff_dvd.mp hc
    have hxnat : (u.x.toNat : ℤ) = u.x := Int.toNat_of_nonneg hu.x_pos.le
    have half : u.x.toNat + 1 = 2 * (u.x.toNat / 2 + 1) := by omega
    have hd : p ∣ u.x.toNat + 1 := half ▸ dvd_mul_of_dvd_right hb 2
    refine ⟨p, hp, ?_, hh, ?_⟩
    · rintro rfl
      omega
    · rw [← hxnat]
      exact_mod_cast hd
  · exact Or.inl hx

end Brocard.PellBlockSigns
