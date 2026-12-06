import Mathlib
import Brocard.Arithmetic.CofactorNormalization

/-!
Claim H1.4: if n ≥ 6, 0 < t ≤ n and n! + t² = x², then x = t·y and n! = t²(y² − 1).
-/

namespace Brocard.FactorialWindow

/-- Every actual square shift with t ≤ n supplies its own square divisibility.
For composite t>4 use the factorials of the two proper factors. -/
theorem small_square_divides {n x t : ℕ} (hn : 6≤n) (ht : 0<t) (hl : t≤n)
    (he : n.factorial+t^2=x^2) : t^2 ∣ n.factorial := by
  by_cases hh : 2*t≤n
  · exact Brocard.Stability.small_shift_square_dvd ht hh
  by_cases hp : t.Prime
  · have hd : t ∣ x^2 := he ▸ dvd_add (Nat.dvd_factorial ht hl) (dvd_pow_self t (by decide))
    have hx := hp.dvd_of_dvd_pow hd
    have hs : t^2 ∣ x^2 := pow_dvd_pow_of_dvd hx 2
    rw [←he] at hs
    exact (Nat.dvd_add_left (dvd_refl (t^2))).mp hs
  by_cases four : t=4
  · subst t
    exact (by decide : 4^2 ∣ Nat.factorial 6).trans (Nat.factorial_dvd_factorial hn)
  obtain ⟨a,⟨b,hab⟩,ha,halt⟩ := Nat.exists_dvd_of_not_prime2 (by omega : 2≤t) hp
  have hb : 2≤b := by
    by_contra! h
    interval_cases b <;> omega
  have hsum : a+b<t := by
    by_cases ea : a=2
    · subst a
      omega
    have hb' : b-1+1=b := by omega
    have hmul := Nat.mul_le_mul (by omega : 2≤a-1) (by omega : 1≤b-1)
    have ha' : a-1+1=a := by omega
    nlinarith [ha', hb', mul_self_nonneg (a:ℤ)]
  have hprod := (Nat.mul_dvd_mul (Nat.dvd_factorial (by omega : 0<a) (le_refl a))
                  (Nat.dvd_factorial (by omega : 0<b) (le_refl b))).trans
    (Nat.factorial_mul_factorial_dvd_factorial_add a b)
  have hm0 := hprod.trans (Nat.factorial_dvd_factorial (by omega : a+b ≤ t-1))
  have hm : t ∣ (t-1).factorial := by simpa only [←hab] using hm0
  have hid : t.factorial=t*(t-1).factorial := by
    conv_lhs => rw [←Nat.sub_add_cancel ht, Nat.factorial_succ, Nat.sub_add_cancel ht]
  apply dvd_trans _ (Nat.factorial_dvd_factorial hl)
  rw [hid,pow_two]
  exact Nat.mul_dvd_mul_left t hm

theorem normalize_quadratic_window {n x t : ℕ} (hn : 6≤n) (ht : 0<t) (hl : t≤n)
    (he : n.factorial+t^2=x^2) :
    ∃ y : ℕ, x=t*y ∧ n.factorial=t^2*(y^2-1) := by
  obtain ⟨y,hy,heq⟩ := (Brocard.Stability.normalize_shift (small_square_divides hn ht hl he)).mp he
  refine ⟨y,hy,?_⟩
  have hy0 : y≠0 := by
    rintro rfl
    have hpos := Nat.factorial_pos n
    simp at heq
    omega
  rw [Nat.mul_sub, mul_one]
  omega

end Brocard.FactorialWindow
