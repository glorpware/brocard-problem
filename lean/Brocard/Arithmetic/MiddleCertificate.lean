import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Ring

/-!
Claim A4.30: Fix positive integers B, h and r with B and h coprime. Among positive
coprime pairs D, s satisfying s ≤ DB, hD³ < B², rD³ < B² and hs ≡ Dr² modulo B²,
there is at most one pair, and it has D² < B.
-/

namespace Brocard

/-- Scalar consequences of the cyclic congruence and the two size bounds. -/
structure MiddleCertificate (B h r D s : ℕ) : Prop where
  den_pos : 0 < D
  num_pos : 0 < s
  reduced : D.Coprime s
  num_le : s ≤ D * B
  first_lt : h * D ^ 3 < B ^ 2
  second_lt : r * D ^ 3 < B ^ 2
  congr : h * s ≡ D * r ^ 2 [MOD B ^ 2]

variable {B h r D s E t : ℕ}

private lemma middle_den_sq_lt (hB : 0 < B) (hh : 0 < h) (hr : 0 < r)
    (u : MiddleCertificate B h r D s) : D ^ 2 < B := by
  by_contra! hle
  have bound (z : ℕ) (hz : z * D ^ 3 < B ^ 2) : z * D < B := by
    apply Nat.lt_of_mul_lt_mul_right (a := D ^ 2)
    calc
      z * D * D ^ 2 = z * D ^ 3 := by ring
      _ < B ^ 2 := hz
      _ = B * B := pow_two _
      _ ≤ B * D ^ 2 := Nat.mul_le_mul_left _ hle
  have hhD := bound h u.first_lt
  have hrD := bound r u.second_lt
  have hleft : h * s < B ^ 2 := by
    calc
      h * s ≤ h * (D * B) := Nat.mul_le_mul_left _ u.num_le
      _ = h * D * B := by ring
      _ < B * B := Nat.mul_lt_mul_of_pos_right hhD hB
      _ = B ^ 2 := (pow_two _).symm
  have hright : D * r ^ 2 < B ^ 2 := by
    have hrD' : r ≤ r * D := by
      simpa using Nat.mul_le_mul_left r (show 1 ≤ D from u.den_pos)
    have hrB : r < B := lt_of_le_of_lt hrD' hrD
    calc
      D * r ^ 2 = r * D * r := by ring
      _ < B * r := Nat.mul_lt_mul_of_pos_right hrD hr
      _ < B * B := Nat.mul_lt_mul_of_pos_left hrB hB
      _ = B ^ 2 := (pow_two _).symm
  have hd : D ∣ h * s := ⟨r ^ 2, u.congr.eq_of_lt_of_lt hleft hright⟩
  have hDh := Nat.le_of_dvd hh (u.reduced.dvd_of_dvd_mul_right hd)
  exact hhD.not_ge (hle.trans (by rw [pow_two]; exact Nat.mul_le_mul_right _ hDh))

private lemma middle_cross_lt (hB : 0 < B)
    (hu : s ≤ D * B) (hDE : D * E < B) : s * E < B ^ 2 := by
  calc
    s * E ≤ D * B * E := Nat.mul_le_mul_right _ hu
    _ = D * E * B := by ring
    _ < B * B := Nat.mul_lt_mul_of_pos_right hDE hB
    _ = B ^ 2 := (pow_two _).symm

/-- There is a unique reduced pair if a middle certificate exists. -/
theorem middle_certificate_unique (hB : 0 < B) (hh : 0 < h) (hr : 0 < r)
    (hcop : B.Coprime h) (u : MiddleCertificate B h r D s) :
    D ^ 2 < B ∧ ∀ {E t}, MiddleCertificate B h r E t → D = E ∧ s = t := by
  have hd := middle_den_sq_lt hB hh hr u
  refine ⟨hd, ?_⟩
  intro E t v
  have he := middle_den_sq_lt hB hh hr v
  have hDE : D * E < B := by
    by_contra! hn
    have hs : B ^ 2 ≤ D ^ 2 * E ^ 2 := by
      rw [← mul_pow, pow_two, pow_two]
      exact Nat.mul_le_mul hn hn
    exact (Nat.mul_lt_mul_of_le_of_lt hd.le he hB).not_ge (by rwa [← pow_two])
  have hm : h * (s * E) ≡ h * (t * D) [MOD B ^ 2] := by
    rw [← mul_assoc, ← mul_assoc]
    apply (u.congr.mul_right E).trans
    rw [show D * r ^ 2 * E = E * r ^ 2 * D by ring]
    exact (v.congr.mul_right D).symm
  have hc := Nat.ModEq.cancel_left_of_coprime (hcop.pow_left 2) hm
  have eq := hc.eq_of_lt_of_lt (middle_cross_lt hB u.num_le hDE)
    (middle_cross_lt hB v.num_le (by rwa [mul_comm]))
  have h₁ : D ∣ E :=
    u.reduced.dvd_of_dvd_mul_left (by rw [eq]; exact dvd_mul_left _ _)
  have h₂ : E ∣ D :=
    v.reduced.dvd_of_dvd_mul_left (by rw [← eq]; exact dvd_mul_left _ _)
  obtain rfl := Nat.dvd_antisymm h₁ h₂
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right u.den_pos eq⟩

end Brocard
