import Brocard.V.FourFibers

/-!
Claim V1.22. The same real quadratic field and the same factorial
valuations can be maintained in arbitrarily precise model chains
exactly when the bottom generator has coprime second coefficient.
-/

namespace Brocard.Orders

open Pell Finset Brocard.Carries

variable {n M F S R i j q : ℕ}

noncomputable def rootField (F : ℕ) := IntermediateField.adjoin ℚ ({Real.sqrt F} : Set ℝ)

theorem rootField_coord {z : ℝ} (hz : z ∈ rootField F) :
    ∃ a b : ℚ, z = (a : ℝ) + b * Real.sqrt F := by
  have hs := Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) F)
  have hi : IsIntegral ℚ (Real.sqrt F) := by
    apply IsIntegral.of_pow (by decide : 0 < 2)
    rw [hs]
    simpa using (show IsIntegral ℚ (algebraMap ℚ ℝ (F : ℚ)) from isIntegral_algebraMap)
  change z ∈ (rootField F).toSubalgebra at hz
  rw [rootField,IntermediateField.adjoin_simple_toSubalgebra_of_integral hi] at hz
  induction hz using Algebra.adjoin_induction with
  | mem x hx =>
    obtain rfl := Set.mem_singleton_iff.mp hx
    exact ⟨0,1,by simp⟩
  | algebraMap r => exact ⟨r,0,by simp⟩
  | add x y _ _ h₁ h₂ =>
    obtain ⟨a,b,rfl⟩ := h₁
    obtain ⟨c,d,rfl⟩ := h₂
    exact ⟨a+c,b+d,by push_cast; ring⟩
  | mul x y _ _ h₁ h₂ =>
    obtain ⟨a,b,rfl⟩ := h₁
    obtain ⟨c,d,rfl⟩ := h₂
    refine ⟨a*c + b*d*F,a*d+b*c,?_⟩
    push_cast
    linear_combination (b : ℝ)*d*hs

theorem field_forces_square (hF : 0 < F) (h₁ : ¬IsSquare F) (h₂ : ¬IsSquare (S*F))
    (he : rootField (S*F) = rootField F) : IsSquare S := by
  have hm : Real.sqrt (↑(S*F) : ℝ) ∈ rootField F := by
    rw [← he]
    exact IntermediateField.mem_adjoin_simple_self _ _
  obtain ⟨a,b,h⟩ := rootField_coord hm
  have hb : b ≠ 0 := by
    rintro rfl
    exact (irrational_sqrt_natCast_iff.mpr h₂).ne_rat a (by simpa using h)
  have hr := Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) (S*F))
  have hs := Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) F)
  rw [h,Nat.cast_mul] at hr
  have ha : a = 0 := by
    by_contra hn
    apply (irrational_sqrt_natCast_iff.mpr h₁).ne_rat (((S : ℚ)*F - a^2 - b^2*F)/(2*a*b))
    push_cast
    apply (eq_div_iff (by positivity)).mpr
    linear_combination hr - (b : ℝ)^2 * hs
  have hv : (S : ℝ) = (b : ℝ) * b := by
    apply mul_right_cancel₀ (by positivity : (F : ℝ) ≠ 0)
    rw [ha,Rat.cast_zero] at hr
    linear_combination -hr + (b : ℝ)^2 * hs
  exact Rat.isSquare_natCast_iff.mp ⟨b,by exact_mod_cast hv⟩

theorem rootField_scale (F : ℕ) (hR : 0 < R) :
    rootField (R^2*F) = rootField F := by
  have he : Real.sqrt ((↑(R^2*F) : ℝ)) = R * Real.sqrt F := by
    rw [Nat.cast_mul,Nat.cast_pow,Real.sqrt_mul (by positivity),Real.sqrt_sq (by positivity)]
  apply le_antisymm
  · apply IntermediateField.adjoin_simple_le_iff.mpr
    rw [he]
    exact mul_mem (natCast_mem _ _) (IntermediateField.mem_adjoin_simple_self _ _)
  apply IntermediateField.adjoin_simple_le_iff.mpr
  have hx : Real.sqrt (↑(R^2*F) : ℝ) ∈ rootField (R^2*F) :=
    IntermediateField.mem_adjoin_simple_self _ _
  rw [he] at hx
  have hv := div_mem hx (natCast_mem (rootField (R^2*F)) R)
  rwa [mul_div_cancel_left₀ _ (show (R : ℝ) ≠ 0 by positivity)] at hv

variable {u : Solution₁ (n.factorial : ℤ)}

def X {D : ℤ} (u : Solution₁ D) (i : ℕ) := (u^i).x.natAbs

theorem X_cast (hu : IsFundamental u) (i : ℕ) : (X u i : ℤ) = (u^i).x :=
  Int.natAbs_of_nonneg (Solution₁.x_pow_pos hu.x_pos _).le

theorem X_large (hu : IsFundamental u) (hi : 0 < i) : 1 < X u i := by
  have := x_positive_power hu.1 hu.2.1 hi
  unfold X
  omega

theorem X_odd (hu : IsFundamental u) (hi : Odd i) :
    X u i ≡ u.x.natAbs [MOD n.factorial] := by
  let f := Int.castRingHom (ZMod n.factorial)
  have hd : f n.factorial = 0 := by simp [f]
  have h := (ramified_power f u hd i).1
  have hx : f u.x ^ 2 = 1 := by
    rw [← map_pow,u.prop_x,map_add,map_one,map_mul,hd,zero_mul,add_zero]
  obtain ⟨k,rfl⟩ := hi
  rw [pow_succ (f u.x),pow_mul (f u.x),hx,one_pow,one_mul] at h
  rw [← ZMod.natCast_eq_natCast_iff,← Int.cast_natCast,← Int.cast_natCast u.x.natAbs,
    X_cast hu, Int.natAbs_of_nonneg hu.x_pos.le]
  exact h

theorem X_norm (hu : IsFundamental u) (i : ℕ) :
    X u i ^ 2 = 1+n.factorial*B u i ^ 2 := by
  rw [← Int.ofNat_inj,Nat.cast_pow,X_cast hu,Nat.cast_add,Nat.cast_mul,Nat.cast_pow,B_cast hu,
    Nat.cast_one,Solution₁.prop_x]

def stepMod (n M : ℕ) := if n = 4 then reduced M else M

theorem stepMod_dvd (n M : ℕ) : stepMod n M ∣ M := by
  unfold stepMod
  split_ifs
  · exact reduced_dvd M
  exact dvd_refl _

theorem all_odd_congr (hu : IsFundamental u) (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 4 ≤ n) (hM : 0 < M) (hs : SmoothAt n M) (hi : Odd i) (hj : Odd j) :
    B u i ≡ B u j [MOD M] ↔ i ≡ j [MOD stepMod n M] := by
  rcases hn.eq_or_lt with rfl|h
  · obtain rfl := hu.subsingleton (show IsFundamental (show Solution₁ (Nat.factorial 4 : ℤ) from fourUnit) from four_generator)
    exact four_congr hs hM hi hj
  rw [stepMod,if_neg (by omega)]
  exact smooth_odd_iff hu hc h hs hM hi hj

theorem seed_approximation (hu : IsFundamental u) (hc : u.y.natAbs.Coprime n.factorial)
    (hn : 4 ≤ n) (hM : 0 < M) (hs : SmoothAt n M) (L : ℕ) :
    ∃ i : ℕ, L < i ∧ Odd i ∧ B u i ≡ 1 [MOD M] := by
  have hex : ∃ i : ℕ, Odd i ∧ B u i ≡ 1 [MOD M] := by
    rcases hn.eq_or_lt with rfl|h
    · obtain rfl := hu.subsingleton (show IsFundamental (show Solution₁ (Nat.factorial 4 : ℤ) from fourUnit) from four_generator)
      exact ⟨1,by decide,by rw [B,pow_one]; exact Nat.ModEq.rfl⟩
    exact ((odd_quotient hu hc h hs hM).2 1).mpr (fun _ => by decide)
  obtain ⟨a,ha,h⟩ := hex
  let i := a+2*M*(L+1)
  have hl : L < i := by
    have := Nat.le_mul_of_pos_left (L+1) (show 0 < 2*M by omega)
    unfold i
    omega
  have hi : Odd i := ha.add_even (even_two.mul_right M |>.mul_right _)
  have hv : a ≡ i [MOD M] := by
    rw [Nat.modEq_iff_dvd' (Nat.le_add_right _ _),Nat.add_sub_cancel_left]
    exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  exact ⟨i,hl,hi,((all_odd_congr hu hc hn hM hs hi ha).mpr
    (hv.symm.of_dvd (stepMod_dvd n M))).trans h⟩

theorem row_factorization (hj : j ≤ n/2) :
    n.factorial / j.factorial^2 * j.factorial^2 = n.factorial := by
  rw [← row_radicand hj,mul_assoc,← mul_pow,ratio_mul hj,top_factorization]

theorem row_pos (hj : j ≤ n/2) : 0 < n.factorial / j.factorial^2 := by
  apply Nat.pos_of_dvd_of_pos _ (Nat.factorial_pos n)
  exact ⟨_,(row_factorization hj).symm⟩

/-- The second coordinate in row j is q times j!. The square
outcome in the bottom order corresponds to q = 1. -/
def FixedRows (n S a q : ℕ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ n/2 →
    let C := n.factorial / j.factorial^2
    rootField (S*C) = rootField C ∧
    (∀ p : ℕ, p.Prime → p ≤ n → (S*C).factorization p = C.factorization p) ∧
    GeneratorAt (S*C) a (q*j.factorial)

theorem fixed_rows (hu : IsFundamental u) (hi : 0 < i) (hR : 0 < R)
    (hq : 0 < q) (hB : B u i = R*q) (hc : R.Coprime n.factorial)
    (hL : q*(n/2).factorial ≤ R) : FixedRows n (R^2) (X u i) q := by
  intro j _ hj C
  have hC : 0 < C := row_pos hj
  refine ⟨rootField_scale C hR,?_,?_⟩
  · intro p hp hl
    have h : ¬ p ∣ R := fun hd => hp.not_dvd_one
      (hc.gcd_eq_one ▸ Nat.dvd_gcd hd (Nat.dvd_factorial hp.pos hl))
    rw [Nat.factorization_mul (by positivity) hC.ne', Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd (fun he => h (hp.dvd_of_dvd_pow he)),zero_add]
  have hn : (X u i)^2 = 1 + R^2*C*(q*j.factorial)^2 := by
    have he : C*j.factorial^2 = n.factorial := row_factorization hj
    calc
      _ = 1+C*j.factorial^2*(R*q)^2 := by rw [he,X_norm hu,hB]
      _ = _ := by ring
  let w : Solution₁ ((R^2*C : ℕ) : ℤ) :=
    Solution₁.mk (X u i) (q*j.factorial : ℕ) (by
      have h : (X u i : ℤ)^2 = 1 + ((R^2*C : ℕ) : ℤ)*((q*j.factorial : ℕ) : ℤ)^2 :=
        by exact_mod_cast hn
      linarith)
  refine ⟨w,?_,rfl,rfl⟩
  apply fundamental_height
  · change 1 < (X u i : ℤ)
    exact_mod_cast X_large hu hi
  · change 0 < ((q*j.factorial : ℕ) : ℤ)
    exact_mod_cast mul_pos hq (Nat.factorial_pos _)
  have hle := (Nat.mul_le_mul_left q (Nat.factorial_le hj)).trans hL
  have hb := (Nat.pow_le_pow_left hle 2).trans (Nat.le_mul_of_pos_right (R^2) hC)
  have hb' : ((q*j.factorial : ℕ) : ℤ)^2 ≤ ((R^2*C : ℕ) : ℤ) := by exact_mod_cast hb
  change ((q*j.factorial : ℕ) : ℤ)^2 - 4 < 4*((R^2*C : ℕ) : ℤ)
  omega

theorem nonsquare_nat {m : ℕ} {v : Solution₁ (m : ℤ)} (hv : IsFundamental v) :
    ¬ IsSquare m := by
  rintro ⟨k,hk⟩
  exact Solution₁.d_nonsquare_of_one_lt_x hv.1
    ⟨(k : ℤ),by exact_mod_cast hk⟩

theorem fixed_necessary (hu : IsFundamental u) (hn : 4 ≤ n)
    {a : ℕ} (hS : 1 < S) (hs : FixedRows n S a 1) : u.y.natAbs.Coprime n.factorial := by
  have h₁ := hs 1 le_rfl (by omega)
  simp only [Nat.factorial_one,one_pow,Nat.div_one,mul_one] at h₁
  obtain ⟨he,hv,v,hv',_,hy⟩ := h₁
  obtain ⟨R,hR⟩ := field_forces_square (Nat.factorial_pos _) (nonsquare_nat hu)
    (nonsquare_nat hv') he
  have hc : R.Coprime n.factorial := by
    apply Nat.coprime_of_dvd
    intro p hp hd hF
    have h := hv p hp (hp.dvd_factorial.mp hF)
    rw [Nat.factorization_mul (by omega : S ≠ 0) (Nat.factorial_ne_zero _),Finsupp.add_apply] at h
    have := hp.factorization_pos_of_dvd (by omega : S ≠ 0)
      (show p ∣ S by rw [hR]; exact dvd_mul_of_dvd_left hd _)
    omega
  have hz : (S : ℤ) = (R : ℤ)^2 := by rw [hR,Nat.cast_mul,sq]
  have h := v.prop
  rw [hy,Nat.cast_one] at h
  conv at h => lhs; rhs; lhs; rw [Nat.cast_mul,hz]
  let w : Solution₁ (n.factorial : ℤ) := Solution₁.mk v.x R (by linarith)
  obtain ⟨k,hk⟩ := hu.eq_pow_of_nonneg (a := w) hv'.x_pos (by change 0 ≤ (R : ℤ); omega)
  exact ((coprime_coefficient u (Nat.factorial_pos _) k).mp
    (by rw [← hk]; simpa [w] using hc)).2

theorem B_ge (hu : IsFundamental u) (i : ℕ) : i ≤ B u i := by
  induction i with
  | zero => exact Nat.zero_le _
  | succ i ih => exact ih.trans_lt (B_strict hu (Nat.lt_succ_self i))

theorem fixed_infinite (hu : IsFundamental u) (hn : 4 ≤ n)
    (hc : u.y.natAbs.Coprime n.factorial) (hM : 0 < M) (hm : SmoothAt n M) :
    {S : ℕ | 1 < S ∧ IsSquare S ∧ S.Coprime n.factorial ∧ S ≡ 1 [MOD M] ∧
      ∃ a, a ≡ u.x.natAbs [MOD n.factorial] ∧ FixedRows n S a 1}.Infinite := by
  apply Set.infinite_of_forall_exists_gt
  intro L
  obtain ⟨i,hi,ho,he⟩ := seed_approximation hu hc hn (mul_pos hM (Nat.factorial_pos n))
    (smooth_mul hm (smooth_factorial _)) (L+(n/2).factorial+1)
  let R := B u i
  have h₁ : i ≤ R := B_ge hu i
  have h₂ := he.of_dvd (dvd_mul_left n.factorial M)
  have h₃ : R.Coprime n.factorial := Nat.coprime_iff_gcd_eq_one.mpr
    (h₂.gcd_eq.trans (Nat.gcd_one_left _))
  have h₄ : R ≤ R^2 := by nlinarith
  refine ⟨R^2,⟨by omega,⟨R,sq _⟩,h₃.pow_left _,?_,X u i,X_odd hu ho,?_⟩,by omega⟩
  · simpa only [one_pow] using (he.of_dvd (dvd_mul_right M n.factorial)).pow 2
  exact fixed_rows hu (by omega) (by omega) (by decide) (mul_one _).symm h₃ (by omega)

theorem fixed_field (hu : IsFundamental u) (hn : 4 ≤ n) :
    (u.y.natAbs.Coprime n.factorial ↔
      ∃ S a : ℕ, 1 < S ∧ FixedRows n S a 1) ∧
    (u.y.natAbs.Coprime n.factorial ↔
      ∀ M : ℕ, 0 < M → SmoothAt n M →
        {S : ℕ | 1 < S ∧ IsSquare S ∧ S.Coprime n.factorial ∧ S ≡ 1 [MOD M] ∧
          ∃ a, a ≡ u.x.natAbs [MOD n.factorial] ∧ FixedRows n S a 1}.Infinite) := by
  have h (h₀ : u.y.natAbs.Coprime n.factorial) :=
    fixed_infinite hu hn h₀ (Nat.factorial_pos n) (smooth_factorial n)
  constructor
  · constructor
    · intro hc
      obtain ⟨S,hS,_,_,_,a,_,ha⟩ := (h hc).nonempty
      exact ⟨S,a,hS,ha⟩
    rintro ⟨S,a,hS,ha⟩
    exact fixed_necessary hu hn hS ha
  refine ⟨fun hc _ => fixed_infinite hu hn hc,?_⟩
  intro hf
  obtain ⟨S,hS,_,_,_,a,_,ha⟩ := (hf n.factorial (Nat.factorial_pos n) (smooth_factorial n)).nonempty
  exact fixed_necessary hu hn hS ha

end Brocard.Orders
