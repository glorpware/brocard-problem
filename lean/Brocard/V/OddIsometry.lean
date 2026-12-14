import Brocard.Arithmetic.InternalValuation
import Brocard.Arithmetic.DilationSpectrum

/-!
Claim V1.31. The odd exponent map is an isometry at every
factorial prime. Its induced map on any smooth quotient is a
bijection onto precisely the residue classes compatible with parity.
-/

namespace Brocard.Orders

open Pell Finset

variable {D : ℤ} {n p i j k M : ℕ}

def B (u : Solution₁ D) (i : ℕ) : ℕ := (u^i).y.natAbs

theorem B_cast {u : Solution₁ D} (hu : IsFundamental u) (i : ℕ) :
    (B u i : ℤ) = (u^i).y := by
  have h := y_mono hu (Nat.zero_le i)
  exact Int.natAbs_of_nonneg (by simpa using h)

theorem B_strict {u : Solution₁ D} (hu : IsFundamental u) : StrictMono (B u) := by
  intro i j h
  rw [← Int.ofNat_lt,B_cast hu,B_cast hu]
  exact y_strict hu h

theorem B_positive {u : Solution₁ D} (hu : IsFundamental u) (hi : 0 < i) : 0 < B u i := by
  simpa [B] using B_strict hu hi

theorem difference_identity (u : Solution₁ D) (j k : ℕ) :
    (u^(j+2*k)).y - (u^j).y = 2*(u^(j+k)).x*(u^k).y := by
  have he : u^j = u^(j+k)*(u^k)⁻¹ := by rw [pow_add,mul_inv_cancel_right]
  rw [show j+2*k=j+k+k by omega,pow_add _ (j+k),he,Solution₁.y_mul,Solution₁.y_mul,
    Solution₁.x_inv,Solution₁.y_inv]
  ring

theorem B_difference {u : Solution₁ D} (hu : IsFundamental u) (j k : ℕ) :
    B u (j+2*k) - B u j = 2*(u^(j+k)).x.natAbs * B u k := by
  have hx := Solution₁.x_pow_pos hu.x_pos (j+k)
  rw [← Int.ofNat_inj,Nat.cast_sub ((B_strict hu).monotone (by omega)),B_cast hu,
    B_cast hu,difference_identity,Nat.cast_mul,Nat.cast_mul,B_cast hu,Int.natAbs_of_nonneg hx.le]
  norm_num

theorem difference_val {u : Solution₁ D} (hu : IsFundamental u)
    (hp : p.Prime) (hd : (p : ℤ) ∣ D) (j : ℕ) (hk : 0 < k) :
    (B u (j+2*k)-B u j).factorization p =
      Nat.factorization 2 p + yVal (u^k) p := by
  have hn := Int.natAbs_ne_zero.mpr (Solution₁.x_pow_pos hu.x_pos (j+k)).ne'
  have hx : ¬p ∣ (u^(j+k)).x.natAbs := mt Int.natCast_dvd.mpr (ramified_x_unit _ hp hd)
  rw [B_difference hu,Nat.factorization_mul (mul_ne_zero (by decide) hn) (B_positive hu hk).ne',
    Nat.factorization_mul (by decide) hn,Finsupp.add_apply,Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hx,add_zero]
  rfl

def SmoothAt (n M : ℕ) : Prop := ∀ p : ℕ, p.Prime → p ∣ M → p ≤ n

theorem smooth_mul {L : ℕ} (hM : SmoothAt n M) (hL : SmoothAt n L) : SmoothAt n (M*L) :=
  fun p hp hd => (hp.dvd_or_dvd hd).elim (hM p hp) (hL p hp)

theorem smooth_factorial (n : ℕ) : SmoothAt n n.factorial :=
  fun _ hp => hp.dvd_factorial.mp

theorem smooth_two (hn : 2 ≤ n) : SmoothAt n 2 :=
  fun _ hp h => (Nat.le_of_dvd (by decide) h).trans hn

theorem smooth_dvd_iff {a : ℕ} (hs : SmoothAt n M) (hM : 0 < M) (ha : 0 < a) :
    M ∣ a ↔ ∀ p : ℕ, p.Prime → p ≤ n → M.factorization p ≤ a.factorization p := by
  rw [← Nat.factorization_le_iff_dvd hM.ne' ha.ne']
  refine ⟨fun h p _ _ => h p,?_⟩
  intro h p
  by_cases hp : p.Prime
  · by_cases hd : p ∣ M
    · exact h p hp (hs p hp hd)
    simp [Nat.factorization_eq_zero_of_not_dvd hd]
  simp [Nat.factorization_eq_zero_of_not_prime _ hp]

variable {u : Solution₁ (n.factorial : ℤ)}

theorem odd_gap (hi : Odd i) (hj : Odd j) (h : j < i) :
    ∃ k : ℕ, 0 < k ∧ i = j+2*k := by
  obtain ⟨a,rfl⟩ := hi
  obtain ⟨b,rfl⟩ := hj
  exact ⟨a-b,by omega,by omega⟩

theorem odd_isometry (hu : IsFundamental u) (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 5 ≤ n) (hp : p.Prime) (hl : p ≤ n) (hi : Odd i) (hj : Odd j) (h : j < i) :
    (B u i-B u j).factorization p = (i-j).factorization p := by
  have hd := Nat.dvd_factorial hp.pos hl
  have hn' : ¬p ∣ u.y.natAbs := fun hh => hp.not_dvd_one
    (hc.gcd_eq_one ▸ Nat.dvd_gcd hh hd)
  have hz : yVal u p = 0 := Nat.factorization_eq_zero_of_not_dvd hn'
  obtain ⟨k,hk,rfl⟩ := odd_gap hi hj h
  rw [difference_val hu hp (Int.natCast_dvd_natCast.mpr hd) j hk,
    internal_lift hn hu.x_pos hu.2.1 hp hl hk,hz,zero_add,Nat.add_sub_cancel_left,
    Nat.factorization_mul (by decide) hk.ne',Finsupp.add_apply]

theorem smooth_odd_iff (hu : IsFundamental u) (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 5 ≤ n) (hs : SmoothAt n M) (hM : 0 < M) (hi : Odd i) (hj : Odd j) :
    B u i ≡ B u j [MOD M] ↔ i ≡ j [MOD M] := by
  have h (a b : ℕ) (ha : Odd a) (hb : Odd b) (hl : a < b) :
      B u a ≡ B u b [MOD M] ↔ a ≡ b [MOD M] := by
    rw [Nat.modEq_iff_dvd' ((B_strict hu hl).le),Nat.modEq_iff_dvd' hl.le,
      smooth_dvd_iff hs hM (Nat.sub_pos_of_lt (B_strict hu hl)),
      smooth_dvd_iff hs hM (Nat.sub_pos_of_lt hl)]
    exact forall_congr' fun p => forall_congr' fun hp => forall_congr' fun hn' => by
      rw [odd_isometry hu hc hn hp hn' hb ha hl]
  rcases lt_trichotomy i j with hl|rfl|hl
  · exact h i j hi hj hl
  · exact iff_of_true (Nat.ModEq.refl _) (Nat.ModEq.refl _)
  rw [Nat.ModEq.comm,Nat.ModEq.comm (a := i)]
  exact h j i hj hi hl

/-- Lift into an affine residue class by the finite pigeonhole principle.
The input variable runs over representatives modulo M. -/
theorem progression_surjective {t : ℕ} (hM : 0 < M) (f : ℕ → ℕ)
    (hc : ∀ i, f i ≡ f 0 [MOD t])
    (hi : ∀ i j, f i ≡ f j [MOD t*M] → i ≡ j [MOD M])
    {y : ℕ} (hy : y ≡ f 0 [MOD t]) : ∃ i : ℕ, f i ≡ y [MOD t*M] := by
  let F : Fin M → Fin M := fun i => ⟨f i.val / t % M, Nat.mod_lt _ hM⟩
  have lift {a b : ℕ} (h : a ≡ b [MOD t]) (h' : a/t ≡ b/t [MOD M]) : a ≡ b [MOD t*M] := by
    have he := (h'.mul_left' t).add_left (a%t)
    rw [Nat.mod_add_div,show a%t = b%t from h,Nat.mod_add_div] at he
    exact he
  have inj : Function.Injective F := by
    intro i j h
    have hg : f i.val / t ≡ f j.val / t [MOD M] := congrArg Fin.val h
    have hv := hi _ _ (lift ((hc _).trans (hc _).symm) hg)
    exact Fin.ext (hv.eq_of_lt_of_lt i.isLt j.isLt)
  obtain ⟨i,he⟩ := Finite.surjective_of_injective inj ⟨y/t % M,Nat.mod_lt _ hM⟩
  exact ⟨i.val,lift ((hc _).trans hy.symm) (congrArg Fin.val he)⟩

theorem B_parity (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 2 ≤ n) (hi : Odd i) : Odd (B u i) := by
  have hd := Nat.dvd_factorial (by decide : 0 < 2) hn
  have h₁ : ¬2 ∣ u.y.natAbs := Nat.prime_two.coprime_iff_not_dvd.mp
    (hc.symm.coprime_dvd_left hd)
  have hm : ¬ 2 ∣ (multiplier u.x i).natAbs := by
    intro he
    exact multiplier_odd u.x hi (by simpa using Int.natCast_dvd.mpr he)
  have hl : ¬2 ∣ B u i := by
    rw [B,power_y,Int.natAbs_mul]
    exact fun h => (Nat.prime_two.dvd_or_dvd h).elim h₁ hm
  exact Nat.odd_iff.mpr (by omega)

theorem odd_representative {y : ℕ} (h : 2 ∣ M → Odd y) : ∃ z : ℕ, Odd z ∧ z ≡ y [MOD M] := by
  by_cases hy : Odd y
  · exact ⟨y,hy,Nat.ModEq.rfl⟩
  have hm := mt h hy
  rw [Nat.odd_iff] at hy
  refine ⟨y+M,Nat.odd_iff.mpr (by omega),?_⟩
  exact ((Nat.modEq_iff_dvd' (Nat.le_add_right y M)).mpr (by simp)).symm

theorem odd_surjection {v : Solution₁ D} (hM : 0 < M)
    (hpar : ∀ i : ℕ, Odd i → Odd (B v i))
    (hmap : ∀ i j : ℕ, Odd i → Odd j → B v i ≡ B v j [MOD 2*M] → i ≡ j [MOD 2*M])
    (y : ℕ) (hy : 2 ∣ M → Odd y) : ∃ i : ℕ, Odd i ∧ B v i ≡ y [MOD M] := by
  let f := fun k : ℕ => B v (2*k+1)
  have ho (k : ℕ) : Odd (2*k+1) := ⟨k,rfl⟩
  have hf (k : ℕ) : f k % 2 = 1 := Nat.odd_iff.mp (hpar _ (ho k))
  have h₁ (i : ℕ) : f i ≡ f 0 [MOD 2] := (hf i).trans (hf 0).symm
  have h₂ (i j : ℕ) (h : f i ≡ f j [MOD 2*M]) : i ≡ j [MOD M] :=
    Nat.ModEq.mul_left_cancel' (by decide : 2 ≠ 0) (Nat.ModEq.add_right_cancel
      (Nat.ModEq.refl 1) (hmap _ _ (ho i) (ho j) h))
  obtain ⟨z,hz,hzy⟩ := odd_representative hy
  have hz' : z ≡ f 0 [MOD 2] := (Nat.odd_iff.mp hz).trans (hf 0).symm
  obtain ⟨i,hi⟩ := progression_surjective hM f h₁ h₂ hz'
  exact ⟨_,ho i,(hi.of_mul_left 2).trans hzy⟩

theorem odd_mod_lcm (M : ℕ) (hi : Odd i) (hj : Odd j) :
    i ≡ j [MOD M] ↔ i ≡ j [MOD M.lcm 2] := by
  have ht : i ≡ j [MOD 2] := (Nat.odd_iff.mp hi).trans (Nat.odd_iff.mp hj).symm
  refine ⟨?_,Nat.ModEq.of_dvd (Nat.dvd_lcm_left _ _)⟩
  rw [Nat.modEq_iff_dvd, Nat.modEq_iff_dvd, Int.natCast_dvd, Int.natCast_dvd]
  exact fun h => Nat.lcm_dvd h (Int.natCast_dvd.mp (Nat.modEq_iff_dvd.mp ht))

theorem odd_quotient (hu : IsFundamental u) (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 5 ≤ n) (hs : SmoothAt n M) (hM : 0 < M) :
    (∀ i j : ℕ, Odd i → Odd j → (B u i ≡ B u j [MOD M] ↔ i ≡ j [MOD M.lcm 2])) ∧
    (∀ y : ℕ, (∃ i : ℕ, Odd i ∧ B u i ≡ y [MOD M]) ↔ (2 ∣ M → Odd y)) := by
  have hpar : ∀ i : ℕ, Odd i → Odd (B u i) := fun _ => B_parity hc (by omega)
  refine ⟨fun _ _ hi hj => (smooth_odd_iff hu hc hn hs hM hi hj).trans (odd_mod_lcm M hi hj),?_⟩
  intro y
  have h₂ := smooth_mul (smooth_two (show 2 ≤ n by omega)) hs
  refine ⟨?_,odd_surjection hM hpar (fun _ _ hi hj =>
    (smooth_odd_iff hu hc hn h₂ (by positivity) hi hj).mp) y⟩
  rintro ⟨i,hi,h⟩ hd
  exact Nat.odd_iff.mpr (Eq.trans (h.of_dvd hd).symm (Nat.odd_iff.mp (hpar i hi)))

end Brocard.Orders
