import Brocard.Arithmetic.UpperCapacity

/-!
Claim B8.42. For either prescribed dyadic mode, one extremal
integer determines whether the quartic has a root in that mode.
-/

namespace Brocard.Upper

variable {F t p n h A C d : ℕ}

/-- At h = 0 take the entire odd capacity. At h > 0 take the
dyadic block only when the exponent and kernel permit it. -/
structure Mode (F h : ℕ) : Prop where
  pos : 0 < F
  four : 4 ∣ F
  height : h = 0 ∨ (TwoEligible F ∧ F.factorization 2 = 2+2*h)

theorem actual_mode (ht : 2 ≤ t) : Mode (phi t) (t.factorization 2) := by
  refine ⟨phi_pos ht,dvd_mul_of_dvd_left (dvd_mul_right 4 _) _,?_⟩
  by_cases he : 2 ∣ t
  · exact Or.inr ⟨two_eligible ht he,two_center ht he⟩
  exact Or.inl (Nat.factorization_eq_zero_of_not_dvd he)

theorem cap_square_dvd (hm : Mode F h) : 4 * capacity F h ^ 2 ∣ F := by
  have hc := capacity_pos F h
  apply (Nat.factorization_le_iff_dvd (by positivity) hm.pos.ne').mp
  intro p
  by_cases hp : p.Prime
  · rw [Nat.factorization_mul (by decide) (by positivity),Finsupp.add_apply,
      Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,cap_val hp]
    by_cases h₂ : p = 2
    · subst p
      rw [if_pos rfl,show Nat.factorization 4 2 = 2 by
        change (2^2 : ℕ).factorization 2 = 2
        exact Nat.factorization_pow_self Nat.prime_two]
      rcases hm.height with rfl|⟨_,hv⟩
      · simpa using (Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) hm.pos.ne').mp hm.four
      omega
    have h₄ : ¬p ∣ 4 := fun hd => h₂
      ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow (show p ∣ 2^2 from hd)))
    rw [if_neg h₂,Nat.factorization_eq_zero_of_not_dvd h₄]
    split_ifs <;> omega
  rw [Nat.factorization_eq_zero_of_non_prime _ hp]
  exact Nat.zero_le _

def Acoef (F h : ℕ) := F / (4 * capacity F h^2)

theorem decomp (hm : Mode F h) : 4 * capacity F h^2 * Acoef F h = F :=
  Nat.mul_div_cancel' (cap_square_dvd hm)

theorem coef_pos (hm : Mode F h) : 0 < Acoef F h := by
  have he := decomp hm
  have hp := hm.pos
  by_contra! hz
  rw [show Acoef F h = 0 by omega,mul_zero] at he
  omega

/-- Bounded search gives the actual maximum of the unbounded set. -/
def endpoint (A C : ℕ) := Nat.findGreatest (fun z => A*z^4 < C^2) (C^2)

theorem endpoint_max (ha : 0 < A) (hc : 0 < C) :
    IsGreatest {z : ℕ | A*z^4 < C^2} (endpoint A C) := by
  constructor
  · exact Nat.findGreatest_spec (P := fun z => A*z^4 < C^2) (Nat.zero_le _)
      (by simp [hc])
  intro z hz
  change A*z^4 < C^2 at hz
  refine Nat.le_findGreatest ?_ hz
  exact (Nat.le_self_pow (by decide : 4 ≠ 0) z).trans
    ((Nat.le_mul_of_pos_left _ ha).trans hz.le)

theorem determined (ha : 0 < A) (hc : 0 < C) (hd : 0 < d)
    (he : C^2 = A*d^4+d^2) : endpoint A C = d := by
  have h := endpoint_max ha hc
  apply le_antisymm _ (h.2 (show A*d^4 < C^2 by rw [he]; exact Nat.lt_add_of_pos_right (by positivity)))
  have hm : A*(endpoint A C)^4 < C^2 := h.1
  by_contra! hn
  have hl : C^2 ≤ A*(d+1)^4 := by
    rw [he]
    have hs : d^2 ≤ A*d^2 := Nat.le_mul_of_pos_left _ ha
    calc
      _ ≤ A*d^4 + A*d^2 := Nat.add_le_add_left hs _
      _ ≤ A*(d+1)^4 := by rw [← mul_add]; gcongr; nlinarith [Nat.zero_le (d^3)]
  exact (not_le.mpr hm) (hl.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hn 4)))

theorem cofactor_eq (ht : 2 ≤ t) (he : F = phi t) (hm : Mode F h)
    (hc : capacity F h = t*d) : Acoef F h*d^2+1 = t^2 := by
  have hx := decomp hm
  rw [hc] at hx
  have hx' := hx.trans he
  have hy : Acoef F h*d^2 = t^2-1 := by
    apply mul_left_cancel₀ (show 4*t^2 ≠ 0 by positivity)
    calc
      _ = 4*(t*d)^2*Acoef F h := by ring
      _ = _ := hx'
  rw [hy,Nat.sub_add_cancel (by nlinarith)]

theorem full_omission (hm : Mode F h) (he : F = phi t) (hv : t.factorization 2 = h) :
    ∃ d : ℕ, capacity F h = t*d ∧ 0 < d ∧ Odd d ∧ Nat.Coprime d t ∧
      d ∣ V F ∧ Nat.Coprime d (V F/d) ∧
      capacity F h ^ 2 = Acoef F h * d^4 + d^2 ∧ endpoint (Acoef F h) (capacity F h) = d := by
  have ht := phi_ge_two (he ▸ hm.pos : 0 < phi t)
  have hdv := mode_dvd ht
  rw [← he,hv] at hdv
  obtain ⟨d,hc⟩ := hdv
  have hd : 0 < d := Nat.pos_of_ne_zero (by
    intro hz
    have hh := capacity_pos F h
    rw [hc,hz,mul_zero] at hh
    omega)
  have hval : ∀ p : ℕ, (capacity F h).factorization p =
      t.factorization p + d.factorization p := fun p => by
    rw [hc,Nat.factorization_mul (by omega) hd.ne', Finsupp.add_apply]
  have ho : ¬2 ∣ d := by
    have hh := hval 2
    rw [cap_val Nat.prime_two,if_pos rfl] at hh
    rw [Nat.prime_two.dvd_iff_one_le_factorization hd.ne']
    omega
  have hcop : Nat.Coprime d t := by
    apply Nat.coprime_of_dvd
    intro p hp hpd hpt
    have hx := selected_val ht hp hpt
    rw [← he,hv,hval] at hx
    have := hp.factorization_pos_of_dvd hd.ne' hpd
    omega
  have hvd : d ∣ V F := by
    have hh := (Nat.prime_two.coprime_iff_not_dvd.mpr ho).symm.pow_right h
    exact hh.dvd_of_dvd_mul_left (show d ∣ capacity F h by rw [hc]; exact dvd_mul_left _ _)
  have hu : Nat.Coprime d (V F/d) := by
    apply Nat.Coprime.of_dvd_right _ hcop
    refine ⟨2^h,?_⟩
    apply mul_left_cancel₀ hd.ne'
    calc
      d*t = capacity F h := by rw [hc,mul_comm]
      _ = 2^h*(d*(V F/d)) := by rw [Nat.mul_div_cancel' hvd,capacity]
      _ = _ := by ring
  have ha := cofactor_eq ht he hm hc
  have hs : capacity F h ^ 2 = Acoef F h*d^4+d^2 := by
    rw [hc,mul_pow,← ha]
    ring
  exact ⟨d,hc,hd,Nat.not_even_iff_odd.mp (mt even_iff_two_dvd.mp ho),hcop,hvd,hu,hs,
    determined (coef_pos hm) (capacity_pos _ _) hd hs⟩

theorem recover (hm : Mode F h) (hd : 0 < d) (ho : Odd d)
    (he : capacity F h ^ 2 = Acoef F h*d^4 + d^2) :
    ∃ t : ℕ, F = phi t ∧ t.factorization 2 = h ∧ capacity F h = t*d := by
  have hdv : d^2 ∣ capacity F h ^ 2 := by
    rw [he]
    exact dvd_add (dvd_mul_of_dvd_right (pow_dvd_pow d (by decide : 2 ≤ 4)) _) dvd_rfl
  obtain ⟨t,hc⟩ := (Nat.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hdv
  rw [mul_comm] at hc
  have ht : 0 < t := Nat.pos_of_ne_zero (by
    have hh := capacity_pos F h
    intro he
    rw [hc,he,zero_mul] at hh
    omega)
  have hs : t^2 = Acoef F h*d^2 + 1 := by
    apply mul_right_cancel₀ (show d^2 ≠ 0 by positivity)
    rw [← mul_pow,← hc,he]
    ring
  have hv := cap_val Nat.prime_two F h
  rw [if_pos rfl,hc,Nat.factorization_mul ht.ne' hd.ne',Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd (mt even_iff_two_dvd.mpr (Nat.not_even_iff_odd.mpr ho)),
    add_zero] at hv
  refine ⟨t,?_,hv,hc⟩
  calc
    F = 4 * capacity F h^2 * Acoef F h := (decomp hm).symm
    _ = phi t := by
      rw [hc,mul_pow,phi,show t^2-1 = Acoef F h*d^2 by omega]
      ring

/-- A criterion with no unknown t in the right hand side. -/
theorem omitted_endpoint (hm : Mode F h) :
    let D := endpoint (Acoef F h) (capacity F h)
    (∃ t : ℕ, F = phi t ∧ t.factorization 2 = h) ↔
    0 < D ∧ Odd D ∧ capacity F h ^ 2 = Acoef F h * D^4 + D^2 := by
  dsimp only
  constructor
  · rintro ⟨t,he,hv⟩
    obtain ⟨d,_,hd,ho,_,_,_,hs,hh⟩ := full_omission hm he hv
    rw [hh]
    exact ⟨hd,ho,hs⟩
  rintro ⟨hd,ho,he⟩
  obtain ⟨t,h₁,h₂,_⟩ := recover hm hd ho he
  exact ⟨t,h₁,h₂⟩

end Brocard.Upper
