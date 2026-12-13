import Brocard.V.BinomialReturns

/-!
Claim V1.18. Exact factorial coordinates throughout a chain with
modified radicands. The congruence is solved by a permutation modulo
M n!, so its solutions preserve the valuations at every internal prime.
-/

namespace Brocard.Orders

open Pell Brocard.Carries

variable {n j F G L M t : ℕ}

def GeneratorAt (D a b : ℕ) : Prop :=
  ∃ u : Solution₁ (D : ℤ), IsFundamental u ∧ u.x = a ∧ u.y = b

theorem model_generator (hL : 0 < L) (ht : 0 < t) :
    GeneratorAt (t^2*L^2+2*t) (t*L^2+1) L := by
  let u : Solution₁ ((t^2*L^2+2*t : ℕ) : ℤ) :=
    Solution₁.mk (t*L^2+1 : ℕ) L (by push_cast; ring)
  refine ⟨u,?_,rfl,rfl⟩
  apply fundamental_height
  · simp only [u,Solution₁.x_mk]
    exact_mod_cast (show 1 < t*L^2+1 by simpa using (show 0 < t*L^2 by positivity))
  · change 0 < (L : ℤ)
    exact_mod_cast hL
  change (L : ℤ)^2-4 < 4*((t^2*L^2+2*t : ℕ) : ℤ)
  push_cast
  have h : (1 : ℤ) ≤ t := by exact_mod_cast ht
  nlinarith [le_mul_of_one_le_left (sq_nonneg (L : ℤ)) (one_le_pow₀ (n := 2) h)]

theorem model_permutation (hM : 0 < M)
    (hG : ∀ p : ℕ, p.Prime → p ∣ M → p ∣ G) :
    Function.Bijective (fun x : ZMod M => x * (1 + G*x)) := by
  letI : NeZero M := ⟨hM.ne'⟩
  have inj : Function.Injective (fun x : ZMod M => x * (1 + G*x)) := by
    intro x y h
    have hc : (1+G*(x.val+y.val)).Coprime M := by
      apply Nat.Coprime.symm
      apply Nat.coprime_of_dvd
      intro p hp hpm hg
      have := dvd_mul_of_dvd_left (hG p hp hpm) (x.val+y.val)
      exact hp.not_dvd_one ((Nat.dvd_add_iff_left this).mpr hg)
    have hu : IsUnit (1 + (G : ZMod M)*(x+y)) := by
      have hv := (ZMod.isUnit_iff_coprime _ _).mpr hc
      push_cast at hv
      simpa only [ZMod.natCast_zmod_val] using hv
    apply hu.mul_right_cancel
    dsimp only at h
    linear_combination h
  exact ⟨inj,Finite.surjective_of_injective inj⟩

/-- Every target, including 1, is reached in an unbounded progression. -/
theorem model_progression (hM : 0 < M)
    (hG : ∀ p : ℕ, p.Prime → p ∣ M → p ∣ G) (a B : ℕ) :
    ∃ q : ℕ, B < q ∧ q*(1+G*q) ≡ a [MOD M] := by
  letI : NeZero M := ⟨hM.ne'⟩
  obtain ⟨x,hx⟩ := (model_permutation hM hG).2 (a : ZMod M)
  refine ⟨x.val+(B+1)*M,?_,?_⟩
  · have h : B+1 ≤ (B+1)*M := Nat.le_mul_of_pos_right _ hM
    omega
  apply (ZMod.natCast_eq_natCast_iff _ _ M).mp
  push_cast
  simpa [ZMod.natCast_zmod_val] using hx

theorem prime_dvd_quarter (hn : 4 ≤ n) {p : ℕ} (hp : p.Prime)
    (hd : p ∣ n.factorial) : p ∣ n.factorial/4 := by
  rw [Nat.dvd_div_iff_mul_dvd (Nat.dvd_factorial (by decide) hn)]
  by_cases h : p = 2
  · subst p
    exact (by decide : 2*4 ∣ Nat.factorial 4).trans (Nat.factorial_dvd_factorial hn)
  have hc : p.Coprime 4 := by
    rw [hp.coprime_iff_not_dvd]
    intro hh
    exact h ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow
      (by exact hh : p ∣ 2^2)))
  rw [mul_comm]
  exact hc.mul_dvd_of_dvd_of_dvd hd (Nat.dvd_factorial (by decide) hn)

theorem top_even (hn : 4 ≤ n) : 2 ∣ coefficient n := by
  let k := n / 2
  have he := Nat.two_dvd_centralBinom_of_one_le (show 1 ≤ k by unfold k; omega)
  rw [Nat.centralBinom, two_mul] at he
  exact dvd_mul_of_dvd_right he _

theorem modified_top (hn : 4 ≤ n) {q : ℕ} (hq : 0 < q) :
    ∃ a : ℕ, GeneratorAt (q*(1+n.factorial/4*q) * coefficient n) a (n/2).factorial := by
  obtain ⟨c,hc⟩ := top_even hn
  have hf := top_factorization n
  have h₄ : n.factorial/4 * 4 = n.factorial :=
    Nat.div_mul_cancel (Nat.dvd_factorial (by decide) hn)
  have hc' : 0 < c := Nat.pos_of_ne_zero (by
    intro he
    rw [hc,he,mul_zero,zero_mul] at hf
    exact Nat.factorial_ne_zero _ hf.symm)
  have he : q*(1+n.factorial/4*q) * coefficient n =
      (c*q)^2*(n/2).factorial^2+2*(c*q) := by
    rw [hc] at hf ⊢
    have hd : n.factorial/4*2 = c*(n/2).factorial^2 := by linarith only [hf,h₄]
    linear_combination (norm := ring_nf) (c*q^2)*hd
  rw [he]
  exact ⟨_,model_generator (Nat.factorial_pos _) (mul_pos hc' hq)⟩

theorem common_coordinates {S a : ℕ}
    (h : GeneratorAt (S * coefficient n) a (n/2).factorial)
    (hj : j ≤ n/2) : GeneratorAt (S * (n.factorial / j.factorial^2)) a j.factorial := by
  obtain ⟨u,hu,hx,hy⟩ := h
  have hq := ratio_pos hj
  have hd : (ratio n j : ℤ) ∣ u.y := by
    rw [hy]; exact Int.natCast_dvd_natCast.mpr (ratio_dvd hj)
  have hr := row_generator hu hq
  unfold RowGenerator at hr
  rw [(rho_one_iff _ hq).mpr hd,pow_one] at hr
  obtain ⟨v,hv,hvx,hvy⟩ := hr
  unfold GeneratorAt
  rw [← row_radicand hj,← mul_assoc,Nat.cast_mul (S * coefficient n),Nat.cast_pow]
  refine ⟨v,hv,hvx.trans hx,?_⟩
  apply mul_left_cancel₀ (show (ratio n j : ℤ) ≠ 0 by positivity)
  rw [hvy,hy,← Nat.cast_mul,ratio_mul hj]

theorem modified_chain :
    (∀ L t : ℕ, 0 < L → 0 < t → GeneratorAt (t^2*L^2+2*t) (t*L^2+1) L) ∧
    (∀ n M : ℕ, 4 ≤ n → 0 < M → (∀ p : ℕ, p.Prime → p ∣ M → p ≤ n) →
      {S : ℕ | 1 < S ∧ S.Coprime n.factorial ∧ S ≡ 1 [MOD M] ∧
        ∃ a : ℕ, ∀ j : ℕ, 1 ≤ j → j ≤ n/2 →
          GeneratorAt (S*(n.factorial / j.factorial^2)) a j.factorial}.Infinite) := by
  refine ⟨fun _ _ => model_generator,?_⟩
  intro n M hn hM hs
  have hF := Nat.factorial_pos n
  have hp (p : ℕ) (hp : p.Prime) (hd : p ∣ M*n.factorial) : p ∣ n.factorial/4 := by
    apply prime_dvd_quarter hn hp
    exact (hp.dvd_or_dvd hd).elim (fun hm => Nat.dvd_factorial hp.pos (hs _ hp hm)) id
  apply Set.infinite_of_forall_exists_gt
  intro B
  obtain ⟨q,hq,he⟩ := model_progression (mul_pos hM hF) hp 1 (B+1)
  let S := q*(1+n.factorial/4*q)
  have h₁ : q ≤ S := Nat.le_mul_of_pos_right _ (by omega)
  have hc : S.Coprime n.factorial := by
    have h : S ≡ 1 [MOD n.factorial] := he.of_dvd (dvd_mul_left _ _)
    exact Nat.coprime_iff_gcd_eq_one.mpr (by rw [h.gcd_eq,Nat.gcd_one_left])
  obtain ⟨a,ha⟩ := modified_top hn (show 0 < q by omega)
  exact ⟨S,⟨by omega,hc,he.of_dvd (dvd_mul_right _ _),a,fun _ _ hj =>
    common_coordinates ha hj⟩,by omega⟩

end Brocard.Orders
