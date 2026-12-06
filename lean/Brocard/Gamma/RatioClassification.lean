import Mathlib

/-!
Claim K5.1: for naturals n ≥ 2 and D > 1, n·D·(E−1) = (n+1)²(D−1) only for (D, E) = (n+1,
n+2) or ((n+1)², n+3).
-/

namespace Brocard.LogRun

/-- The ratio of consecutive factorial differences allows just two integral ratio pairs. -/
theorem ratio_classification {n D E : ℕ} (hn : 2 ≤ n) (hd : 1 < D)
    (h : n*D*(E-1) = (n+1)^2*(D-1)) :
    (D=n+1 ∧ E=n+2) ∨ (D=(n+1)^2 ∧ E=n+3) := by
  have hdivD : D ∣ (n+1)^2 := by
    apply ((Nat.coprime_self_sub_right (by omega : 1 ≤ D)).2 (by simp)).dvd_of_dvd_mul_right (n := D-1)
    exact ⟨n*(E-1), h.symm.trans (by ring)⟩
  have hdivn : n ∣ D-1 := by
    apply (Nat.Coprime.pow_right 2 (Nat.coprime_self_add_right.2 (by simp))).dvd_of_dvd_mul_left (m := (n+1)^2)
    exact ⟨D*(E-1), h.symm.trans (by ring)⟩
  have hdmin := Nat.le_of_dvd (show 0 < D-1 by omega) hdivn
  obtain ⟨C,hC⟩ := hdivD
  have hCpos : 0 < C := by
    by_contra! hz
    have : C=0 := by omega
    simp [this] at hC
  have hCmax : C ≤ n+1 := by
    have hh := Nat.mul_le_mul_right C (show n+1 ≤ D by omega)
    rw [← hC, pow_two] at hh
    exact Nat.le_of_mul_le_mul_left hh (by omega)
  have hmodD := (Nat.modEq_iff_dvd' (by omega : 1 ≤ D)).2 hdivn
  have hmodN : n+1 ≡ 1 [MOD n] := by
    symm
    exact (Nat.modEq_iff_dvd' (by omega : 1 ≤ n+1)).2 (by simp)
  have hmodC : C ≡ 1 [MOD n] := calc
    C = 1*C := by simp
    _ ≡ D*C [MOD n] := hmodD.mul_right C
    _ = (n+1)^2 := hC.symm
    _ ≡ 1^2 [MOD n] := hmodN.pow 2
    _ = 1 := by simp
  by_cases hc : C=1
  · right
    rw [hc, mul_one] at hC
    refine ⟨hC.symm, ?_⟩
    have hm : D-1 = n*(n+2) := by
      have : D = n*(n+2)+1 := hC.symm.trans (by ring)
      omega
    have he : E-1=n+2 := Nat.mul_left_cancel (n:=n*D) (by positivity) (by
      rw [h, hm, hC]
      ring)
    omega
  · left
    have hcmin := Nat.le_of_dvd (show 0 < C-1 by omega)
        ((Nat.modEq_iff_dvd' (by omega : 1 ≤ C)).mp hmodC.symm)
    have hc' : C=n+1 := by omega
    rw [hc', pow_two, mul_comm D] at hC
    have hdeq := (Nat.mul_left_cancel (by omega) hC).symm
    refine ⟨hdeq, ?_⟩
    have he : E-1=n+1 := Nat.mul_left_cancel (n:=n*D) (by positivity) (by
      rw [h, hdeq, Nat.add_sub_cancel]
      ring)
    omega

end Brocard.LogRun
