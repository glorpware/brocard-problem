import Mathlib
import Brocard.Gamma.RatioClassification

/-!
Claim K5.2: for n ≥ 1 and b ≥ 2, no integer shift makes three consecutive factorials all
powers of b.
-/

namespace Brocard.LogRun

/-- Consecutive ratios in a sequence of powers of one integer are comparable under
divisibility. Neither ratio pair allowed by the factorial differences has this property. -/
theorem ratio_powers_impossible {n b d e : ℕ} (hn : 2 ≤ n) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (h : n*b^d*(b^e-1) = (n+1)^2*(b^d-1)) : False := by
  have hD : 1 < b^d := Nat.one_lt_pow (by omega) (by omega)
  have hcmp : b^d ∣ b^e ∨ b^e ∣ b^d :=
    (le_total d e).imp (pow_dvd_pow b) (pow_dvd_pow b)
  rcases ratio_classification hn hD h with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · rw [h1,h2] at hcmp
    rcases hcmp with hsmall | hbig
    · have hh := Nat.dvd_sub hsmall (dvd_refl (n+1))
      have : n+1 ∣ 1 := by simpa using hh
      have := Nat.le_of_dvd (by decide : 0 < 1) this
      omega
    · have := Nat.le_of_dvd (by omega : 0 < n+1) hbig
      omega
  · rw [h1,h2] at hcmp
    rcases hcmp with hsmall | hbig
    · have := Nat.le_of_dvd (by omega : 0 < n+3) hsmall
      nlinarith
    · have hrep : (n+1)^2 = (n+3)*(n-1)+4 := by
        obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
        simp
        ring
      rw [hrep] at hbig
      have hd4 := (Nat.dvd_add_right (dvd_mul_right (n+3) (n-1))).mp hbig
      have := Nat.le_of_dvd (by decide : 0<4) hd4
      omega

/-- A single signed shift cannot give powers of one fixed positive integer base at
three consecutive factorial indices starting with n ≥ 2. The exponents may vary freely. -/
theorem no_three_common_base {n b i j l : ℕ} {p : ℤ} (hn : 2 ≤ n) (hb : 2 ≤ b)
    (h₀ : (n.factorial : ℤ) + p = (b : ℤ)^i)
    (h₁ : ((n+1).factorial : ℤ) + p = (b : ℤ)^j)
    (h₂ : ((n+2).factorial : ℤ) + p = (b : ℤ)^l) : False := by
  have hn' : (2 : ℤ) ≤ n := by exact_mod_cast hn
  have hb' : (1 : ℤ) < b := by exact_mod_cast (show 1 < b by omega)
  have hF : (0 : ℤ) < n.factorial := by positivity
  simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add_one] at h₁ h₂
  have hij : i < j := (pow_lt_pow_iff_right₀ hb').1 (by nlinarith only [h₀, h₁, mul_pos (by omega : (0:ℤ) < n) hF])
  have hjl : j < l := (pow_lt_pow_iff_right₀ hb').1 (by
    nlinarith only [h₁, h₂, mul_pos (sq_pos_of_pos (by omega : (0:ℤ) < n+1)) hF])
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hij.le
  obtain ⟨e,rfl⟩ := Nat.exists_eq_add_of_le hjl.le
  rw [pow_add] at h₁
  rw [pow_add, pow_add] at h₂
  have hA : (b:ℤ)^i*((b:ℤ)^d-1) = n*(n.factorial:ℤ) := by
    linarith only [h₀,h₁]
  have hB : (b:ℤ)^i*(b:ℤ)^d*((b:ℤ)^e-1) = ((n:ℤ)+1)^2*(n.factorial:ℤ) := by
    linarith only [h₁,h₂]
  have hR : (n:ℤ)*(b:ℤ)^d*((b:ℤ)^e-1) = ((n:ℤ)+1)^2*((b:ℤ)^d-1) := by
    apply mul_right_cancel₀ (b := (n.factorial : ℤ)) hF.ne'
    linear_combination ((b:ℤ)^d-1)*hB - (b:ℤ)^d*((b:ℤ)^e-1)*hA
  apply ratio_powers_impossible (b:=b) (d:=d) (e:=e) hn hb (by omega)
  have hd : 1 ≤ b^d := Nat.one_le_pow _ _ (by omega)
  have he : 1 ≤ b^e := Nat.one_le_pow _ _ (by omega)
  zify [hd,he]
  exact hR

/-- The initial triple also fails. This includes exponent zero as well as all positive exponents. -/
theorem no_three_from_one {n b i j l : ℕ} {p : ℤ} (hn : 1 ≤ n) (hb : 2 ≤ b)
    (h₀ : (n.factorial : ℤ) + p = (b : ℤ)^i)
    (h₁ : ((n+1).factorial : ℤ) + p = (b : ℤ)^j)
    (h₂ : ((n+2).factorial : ℤ) + p = (b : ℤ)^l) : False := by
  by_cases hn' : 2 ≤ n
  · exact no_three_common_base hn' hb h₀ h₁ h₂
  have heqn : n=1 := by omega
  subst n
  norm_num [Nat.factorial] at h₀ h₁ h₂
  have hb' : (1 : ℤ) < b := by exact_mod_cast (show 1 < b by omega)
  have hij : i<j := (pow_lt_pow_iff_right₀ hb').1 (by omega)
  have hd1 : (b:ℤ)^i ∣ 1 := by
    have hdiff := dvd_sub (pow_dvd_pow (b:ℤ) hij.le) (dvd_refl ((b:ℤ)^i))
    have : (b:ℤ)^j - b^i = 1 := by omega
    rwa [this] at hdiff
  have hone := Nat.dvd_one.mp (show b^i ∣ 1 by exact_mod_cast hd1)
  have hbi : (b:ℤ)^i=1 := by exact_mod_cast hone
  have hbj : b^j=2 := by exact_mod_cast (show (b:ℤ)^j=2 by omega)
  have hbl : b^l=6 := by exact_mod_cast (show (b:ℤ)^l=6 by omega)
  have hd2 : b ∣ 2 := hbj ▸ dvd_pow_self b (by omega : j≠0)
  have hb2 := Nat.le_of_dvd (by decide : 0 < 2) hd2
  have heqb : b=2 := by omega
  rw [heqb] at hbl
  have hd3 : 3 ∣ 2^l := hbl ▸ (by decide : 3 ∣ 6)
  exact (by decide : ¬3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow hd3)

end Brocard.LogRun
