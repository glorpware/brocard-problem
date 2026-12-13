import Brocard.Modular.NormalizedBranches

/-!
Claim B8.22. The normalized dyadic check and its application to
the two indices supplied by the separate B8.21 computation.
-/

namespace Brocard.Upper

open PadicInt

def TwoPass (N : ℕ) : Prop :=
  3 ≤ N.factorization 2 ∨
  (0 < N.factorization 2 ∧ Even (N.factorization 2) ∧
    ordCompl[2] N ≡ 2^(N.factorization 2)-1 [MOD 8])

theorem dyadic_check {N t : ℕ} (hn : 0 < N) (he : N = t^2*(t^2-1)) :
    (2 ∣ t → N.factorization 2 = 2*t.factorization 2 ∧ 0 < N.factorization 2 ∧
      Even (N.factorization 2) ∧ ordCompl[2] N ≡ 2^(N.factorization 2)-1 [MOD 8]) ∧
    (¬2 ∣ t → 3 ≤ N.factorization 2) := by
  have hf : 4*N = phi t := by rw [he,phi,mul_assoc]
  have ht := phi_ge_two (hf ▸ (show 0 < 4*N by positivity))
  have hv : (phi t).factorization 2 = 2+N.factorization 2 := by
    rw [← hf,Nat.factorization_mul (by decide) hn.ne',Finsupp.add_apply]
    change (2^2 : ℕ).factorization 2 + _ = _
    rw [Nat.factorization_pow_self Nat.prime_two]
  constructor
  · intro h
    have hh := two_center ht h
    have hd : 2 ∣ N := by rw [he]; exact dvd_mul_of_dvd_left (dvd_pow h (by decide)) _
    refine ⟨by omega,Nat.prime_two.factorization_pos_of_dvd hn.ne' hd,?_⟩
    apply (two_normal hn.ne' hd).mp
    refine ⟨t,?_,by exact_mod_cast (map_dvd (Nat.castRingHom ℤ_[2]) h)⟩
    rw [NormalRoot,he,Nat.cast_mul,Nat.cast_sub (by nlinarith : 1 ≤ t^2),Nat.cast_one,Nat.cast_pow]
  · intro h
    have := (two_outer ht h).1
    omega

theorem check_pair :
    (∀ n ∈ ({6,7} : Finset ℕ), TwoPass (n.factorial/4) ↔ n = 7) ∧
    (Nat.factorial 7 / 4 = 6^2*(6^2-1)) := by
  have hv (a : ℕ) (ha : ¬2 ∣ a) : (4*a).factorization 2 = 2 := by
    rw [Nat.factorization_mul (by decide) (by omega),Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd ha,add_zero]
    change (2^2 : ℕ).factorization 2 = 2
    exact Nat.factorization_pow_self Nat.prime_two
  refine ⟨?_,by decide⟩
  intro n hn
  simp only [Finset.mem_insert,Finset.mem_singleton] at hn
  rcases hn with rfl|rfl
  · rw [TwoPass,show Nat.factorial 6/4 = 4*45 by decide,hv _ (by decide)]
    decide
  rw [TwoPass,show Nat.factorial 7/4 = 4*315 by decide,hv _ (by decide)]
  decide

theorem upper_dyadic_check :
    (∀ N t : ℕ, 0 < N → N = t^2*(t^2-1) → TwoPass N) ∧
    (∀ n ∈ ({6,7} : Finset ℕ), TwoPass (n.factorial/4) ↔ n = 7) ∧
    (Nat.factorial 7 / 4 = 6^2*(6^2-1)) := by
  refine ⟨?_,check_pair⟩
  intro N t hn he
  by_cases h : 2 ∣ t
  · exact Or.inr ((dyadic_check hn he).1 h).2
  exact Or.inl ((dyadic_check hn he).2 h)

end Brocard.Upper
