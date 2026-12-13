import Brocard.V.OddIsometry

/-!
Claim V1.42. Exact image and preimage count for the exceptional
bottom unit at n = 4. The fiber cardinality counts odd representatives
in a complete period modulo lcm(M,2).
-/

namespace Brocard.Orders

open Pell Finset

variable {p M i j y : ℕ}

def reduced (M : ℕ) := if 9 ∣ M then M/3 else M

theorem reduced_dvd (M : ℕ) : reduced M ∣ M := by
  unfold reduced
  split_ifs with h
  · exact Nat.div_dvd_of_dvd ((by decide : 3 ∣ 9).trans h)
  exact dvd_refl _

theorem four_difference (hp : p.Prime) (hl : p ≤ 4)
    (hi : Odd i) (hj : Odd j) (h : j < i) :
    (B fourUnit i - B fourUnit j).factorization p =
      (i-j).factorization p + if p = 3 ∧ 3 ∣ i-j then 1 else 0 := by
  obtain ⟨k,hk,rfl⟩ := odd_gap hi hj h
  have hd : (p : ℤ) ∣ 24 := by
    have := hp.two_le
    interval_cases p <;> decide
  rw [difference_val four_generator hp hd j hk,Nat.add_sub_cancel_left,
    Nat.factorization_mul (by decide) hk.ne',Finsupp.add_apply]
  rcases hp.eq_two_or_odd with rfl|ho
  · simp [(four_lift hk).1]
  have := hp.two_le
  have : p = 3 := by omega
  subst p
  have hh : 3 ∣ 2*k ↔ 3 ∣ k := by omega
  rw [(four_lift hk).2]
  by_cases hz : 3 ∣ k
  · simp [hz,hh,add_assoc]
  simp [hz,hh,Nat.factorization_eq_zero_of_not_dvd hz]

theorem four_local (hM : 0 < M) (hp : p.Prime) (hl : p ≤ 4)
    (hi : Odd i) (hj : Odd j) (h : j < i) :
    M.factorization p ≤ (B fourUnit i - B fourUnit j).factorization p ↔
      (reduced M).factorization p ≤ (i-j).factorization p := by
  rw [four_difference hp hl hi hj h]
  have hp3 : Nat.Prime 3 := by decide
  have hr : 9 ∣ M ↔ 2 ≤ M.factorization 3 :=
    hp3.pow_dvd_iff_le_factorization (k := 2) hM.ne'
  have ht : 3 ∣ i-j ↔ 1 ≤ (i-j).factorization 3 := by
    simpa only [pow_one] using (hp3.pow_dvd_iff_le_factorization
      (Nat.sub_pos_of_lt h).ne' (k := 1))
  unfold reduced
  split_ifs with hh hd hd
  · obtain ⟨rfl,h₁⟩ := hh
    rw [Nat.factorization_div ((by decide : 3 ∣ 9).trans hd),Finsupp.tsub_apply,
      hp3.factorization_self]
    omega
  · obtain ⟨rfl,h₁⟩ := hh
    omega
  · rw [Nat.factorization_div ((by decide : 3 ∣ 9).trans hd),Finsupp.tsub_apply]
    by_cases he : p = 3
    · subst p
      rw [hp3.factorization_self]
      simp at hh
      omega
    have hh' : ¬p ∣ 3 := mt (Nat.prime_dvd_prime_iff_eq hp hp3).mp he
    simp [Nat.factorization_eq_zero_of_not_dvd hh']
  simp

theorem four_congr (hs : SmoothAt 4 M) (hM : 0 < M) (hi : Odd i) (hj : Odd j) :
    B fourUnit i ≡ B fourUnit j [MOD M] ↔ i ≡ j [MOD reduced M] := by
  have hd := reduced_dvd M
  have hr : SmoothAt 4 (reduced M) := fun p hp hh => hs p hp (hh.trans hd)
  have h (a b : ℕ) (ha : Odd a) (hb : Odd b) (hl : a < b) :
      B fourUnit a ≡ B fourUnit b [MOD M] ↔ a ≡ b [MOD reduced M] := by
    rw [Nat.modEq_iff_dvd' (B_strict four_generator hl).le,Nat.modEq_iff_dvd' hl.le,
      smooth_dvd_iff hs hM (Nat.sub_pos_of_lt (B_strict four_generator hl)),
      smooth_dvd_iff hr (Nat.pos_of_dvd_of_pos hd hM) (Nat.sub_pos_of_lt hl)]
    exact forall_congr' fun _ => forall_congr' fun hp => forall_congr' fun hn' =>
      four_local hM hp hn' hb ha hl
  rcases lt_trichotomy i j with hl|rfl|hl
  · exact h i j hi hj hl
  · exact iff_of_true (Nat.ModEq.refl _) (Nat.ModEq.refl _)
  rw [Nat.ModEq.comm,Nat.ModEq.comm (a := i)]
  exact h j i hj hi hl

theorem smooth_three : SmoothAt 4 3 := fun _ _ h => (Nat.le_of_dvd (by decide) h).trans (by decide)
theorem smooth_nine : SmoothAt 4 9 := smooth_mul smooth_three smooth_three
theorem smooth_eighteen : SmoothAt 4 18 := smooth_mul (smooth_two (by decide)) smooth_nine

theorem four_parity (i : ℕ) (hi : Odd i) : Odd (B fourUnit i) :=
  B_parity (n := 4) (u := fourUnit) (by decide) (by decide) hi

theorem four_classes (i : ℕ) (hi : Odd i) :
    B fourUnit i % 9 = 0 ∨ B fourUnit i % 9 = 1 ∨ B fourUnit i % 9 = 8 := by
  have h (a : ℕ) (ha : Odd a) (ht : i%3 = a%3) : B fourUnit i ≡ B fourUnit a [MOD 9] :=
    (four_congr smooth_nine (by decide) hi ha).mpr (by change i ≡ a [MOD 3]; exact ht)
  rcases (show i%3=0 ∨ i%3=1 ∨ i%3=2 by omega) with h'|h'|h'
  · exact .inl (Eq.trans (h 3 (by decide) (by omega)) (by decide))
  · exact .inr (.inl (Eq.trans (h 1 (by decide) (by omega)) (by decide)))
  exact .inr (.inr (Eq.trans (h 5 (by decide) (by omega)) (by decide)))

theorem four_lift_class (hs : SmoothAt 4 M) (hM : 0 < M) (hy : Odd y)
    (hr : y%9 = 0 ∨ y%9 = 1 ∨ y%9 = 8) :
    ∃ i : ℕ, Odd i ∧ B fourUnit i ≡ y [MOD M] := by
  have hbase : ∃ b : ℕ, Odd b ∧ y ≡ B fourUnit b [MOD 18] := by
    rw [Nat.odd_iff] at hy
    rcases hr with h|h|h
    · exact ⟨3,by decide,show y%18=9 by omega⟩
    · exact ⟨1,by decide,show y%18=1 by omega⟩
    exact ⟨5,by decide,show y%18=17 by omega⟩
  obtain ⟨b,hb,hb'⟩ := hbase
  let f (k : ℕ) := B fourUnit (b+6*k)
  have ho (k : ℕ) : Odd (b+6*k) := by rw [Nat.odd_iff] at hb ⊢; omega
  have hc (i : ℕ) : f i ≡ f 0 [MOD 18] := by
    apply (four_congr smooth_eighteen (by decide) (ho i) (ho 0)).mpr
    change (b+6*i)%6 = (b+6*0)%6
    omega
  have ht : reduced (18*M) = 6*M := by
    rw [reduced,if_pos (dvd_mul_of_dvd_left (by decide : 9 ∣ 18) M)]
    omega
  have he (i j : ℕ) (h : f i ≡ f j [MOD 18*M]) : i ≡ j [MOD M] := by
    have h₀ := (four_congr (smooth_mul smooth_eighteen hs) (by positivity) (ho i) (ho j)).mp h
    rw [ht] at h₀
    exact Nat.ModEq.mul_left_cancel' (by decide : 6 ≠ 0) (Nat.ModEq.add_left_cancel
      (Nat.ModEq.refl b) h₀)
  obtain ⟨k,hk⟩ := progression_surjective hM f hc he (y := y) (by simpa [f] using hb')
  exact ⟨_,ho k,hk.of_mul_left 18⟩

def AllowedFour (M y : ℕ) :=
  (2 ∣ M → Odd y) ∧ (9 ∣ M → y%9=0 ∨ y%9=1 ∨ y%9=8)

theorem four_image (hs : SmoothAt 4 M) (hM : 0 < M) (y : ℕ) :
    (∃ i : ℕ, Odd i ∧ B fourUnit i ≡ y [MOD M]) ↔ AllowedFour M y := by
  constructor
  · rintro ⟨i,hi,h⟩
    constructor
    · intro hd
      exact Nat.odd_iff.mpr (Eq.trans (h.of_dvd hd).symm (Nat.odd_iff.mp (four_parity i hi)))
    intro hd
    rw [show y%9 = B fourUnit i%9 from (h.of_dvd hd).symm]
    exact four_classes i hi
  intro hy
  by_cases hd : 9 ∣ M
  · obtain ⟨z,hz,hzy⟩ := odd_representative hy.1
    obtain ⟨i,hi,h⟩ := four_lift_class hs hM hz (by
      rw [show z%9=y%9 from hzy.of_dvd hd]
      exact hy.2 hd)
    exact ⟨i,hi,h.trans hzy⟩
  apply odd_surjection hM four_parity _ y hy.1
  intro i j hi hj h
  have h₀ := (four_congr (smooth_mul (smooth_two (by decide)) hs)
    (by positivity) hi hj).mp h
  rwa [reduced,if_neg (show ¬9 ∣ 2*M by omega)] at h₀

theorem reduced_period (M : ℕ) :
    M.lcm 2 = (if 9 ∣ M then 3 else 1) * (reduced M).lcm 2 := by
  by_cases hd : 9 ∣ M
  · rw [if_pos hd,reduced,if_pos hd]
    have he := Nat.mul_div_cancel' ((by decide : 3 ∣ 9).trans hd)
    rw [Nat.lcm_eq_iff]
    refine ⟨?_,?_,?_⟩
    · simpa only [he] using Nat.mul_dvd_mul (dvd_refl 3) (Nat.dvd_lcm_left (M/3) 2)
    · exact dvd_mul_of_dvd_right (Nat.dvd_lcm_right _ _) _
    intro c h h₂
    obtain ⟨k,rfl⟩ := ((by decide : 3 ∣ 9).trans hd).trans h
    rw [Nat.mul_dvd_mul_iff_left (by decide : 0 < 3)]
    apply Nat.lcm_dvd _ (by omega)
    rw [← Nat.mul_dvd_mul_iff_left (by decide : 0 < 3),he]
    exact h
  simp [hd,reduced]

theorem fiber_count {D : ℤ} {v : Solution₁ D} {m D' : ℕ} (hD : 0 < D')
    (hc : ∀ i j : ℕ, Odd i → Odd j → (B v i ≡ B v j [MOD M] ↔ i ≡ j [MOD D']))
    (hd : 2 ∣ D') (ha : Odd i) (he : B v i ≡ y [MOD M]) :
    hits (fun j : ℕ => Odd j ∧ B v j ≡ y [MOD M]) (m*D') = m := by
  let P := fun j : ℕ => j ≡ i [MOD D']
  have h : hits (fun j : ℕ => Odd j ∧ B v j ≡ y [MOD M]) (m*D') = hits P (m*D') := by
    apply congrArg Finset.card
    apply Finset.filter_congr
    intro j _
    constructor
    · rintro ⟨hj,hj'⟩
      exact (hc _ _ hj ha).mp (hj'.trans he.symm)
    intro h'
    have h₂ := Nat.ModEq.of_dvd hd (show j ≡ i [MOD D'] from h')
    have hj := Nat.odd_iff.mpr (Eq.trans h₂ (Nat.odd_iff.mp ha))
    exact ⟨hj,((hc _ _ hj ha).mpr h').trans he⟩
  have hp (j : ℕ) : P (j+D') ↔ P j := by simp [P,Nat.ModEq]
  have hs : (range D').filter P = {i%D'} := by
    ext j
    rw [mem_filter,mem_range,mem_singleton]
    exact ⟨fun ⟨hj,hj'⟩ => (Nat.mod_eq_of_lt hj).symm.trans hj',
      by rintro rfl; exact ⟨Nat.mod_lt _ hD,Nat.mod_modEq _ _⟩⟩
  rw [h,← Nat.add_zero (m*D'),period_count P hp]
  simp [hits,hs]

theorem four_fibers (hs : SmoothAt 4 M) (hM : 0 < M) :
    (∀ i j : ℕ, Odd i → Odd j →
      (B fourUnit i ≡ B fourUnit j [MOD M] ↔ i ≡ j [MOD (reduced M).lcm 2])) ∧
    (∀ y : ℕ, (∃ i : ℕ, Odd i ∧ B fourUnit i ≡ y [MOD M]) ↔ AllowedFour M y) ∧
    (∀ y : ℕ, AllowedFour M y →
      hits (fun j : ℕ => Odd j ∧ B fourUnit j ≡ y [MOD M]) (M.lcm 2) =
        if 9 ∣ M then 3 else 1) := by
  have hc (i j : ℕ) (hi : Odd i) (hj : Odd j) :=
    (four_congr hs hM hi hj).trans (odd_mod_lcm _ hi hj)
  refine ⟨hc,four_image hs hM,?_⟩
  intro y hy
  obtain ⟨i,hi,he⟩ := (four_image hs hM y).mpr hy
  rw [reduced_period]
  exact fiber_count (Nat.lcm_pos (Nat.pos_of_dvd_of_pos (reduced_dvd _) hM)
    (by decide : 0 < 2)) hc (Nat.dvd_lcm_right _ _) hi he

end Brocard.Orders
