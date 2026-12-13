import Brocard.V.LeastDilationRatio

/-!
Claim V1.32. Finite chains with one identical embedded generator can
have exactly one square outcome. Index zero is the largest multiplier.
Moving to the next entry divides it by another coefficient ratio.
-/

namespace Brocard.Orders

open Pell

variable {n M T i j a d s t R q : ℕ} {u : Solution₁ (n.factorial : ℤ)}

theorem square_of_generator {F : ℕ} (h : GeneratorAt F a q) :
    IsSquare (F+1) ↔ q = 1 := by
  obtain ⟨v,hv,hx,hy⟩ := h
  constructor
  · rintro ⟨m,hm⟩
    have hm' : (F : ℤ)+1 = (m : ℤ)*m := by exact_mod_cast hm
    let w : Solution₁ (F : ℤ) := Solution₁.mk m 1 (by nlinarith)
    have hw : 1 < w.x := by
      have hp := hv.d_pos
      change 1 < (m : ℤ)
      nlinarith
    have he := hv.2.2 hw
    have ht : v.y ≤ 1 := by
      have hp := hv.x_pos
      have h₁ := hv.d_pos
      have h₂ : v.x^2 ≤ w.x^2 := pow_le_pow_left₀ hp.le he 2
      rw [v.prop_x,w.prop_x,show w.y = 1 from rfl] at h₂
      have hm : v.y^2 ≤ (1 : ℤ)^2 := (mul_le_mul_iff_right₀ h₁).mp (by linarith)
      nlinarith
    have := hv.2.1
    omega
  rintro rfl
  have he := v.prop_x
  rw [hx,hy,Nat.cast_one,one_pow,mul_one,add_comm,sq] at he
  exact ⟨a,by exact_mod_cast he.symm⟩

theorem rows_square (hn : 4 ≤ n) (h : FixedRows n (R^2) a q) :
    IsSquare (R^2*n.factorial+1) ↔ q = 1 := by
  have he := (h 1 le_rfl (by omega)).2.2
  simp only [Nat.factorial_one,one_pow,Nat.div_one,mul_one] at he
  exact square_of_generator he

def ladderIndex (i c s : ℕ) := i*c^s

def ladder (u : Solution₁ (n.factorial : ℤ)) (i c : ℕ) : ℕ → ℕ
  | 0 => 1
  | s+1 => B u (ladderIndex i c s)

theorem ladder_increasing (hu : IsFundamental u) {c : ℕ} (hi : 1 < i)
    (hc : 1 < c) : StrictMono (ladder u i c) := by
  apply strictMono_nat_of_lt_succ
  intro s
  cases s with
  | zero =>
    change 1 < B u (i*c^0)
    rw [pow_zero,mul_one]
    exact hi.trans_le (B_ge hu _)
  | succ s =>
    apply B_strict hu
    unfold ladderIndex
    exact Nat.mul_lt_mul_of_pos_left (pow_lt_pow_right₀ hc (Nat.lt_succ_self s)) (by omega)

theorem ladder_divides (u : Solution₁ (n.factorial : ℤ)) (i c : ℕ) (h : s ≤ t) :
    ladder u i c s ∣ ladder u i c t := by
  cases s with
  | zero => exact one_dvd _
  | succ s =>
    cases t with
    | zero => omega
    | succ t =>
      apply Int.natAbs_dvd_natAbs.mpr
      exact Brocard.Packing.divides_at_multiple u
        (Nat.mul_dvd_mul (dvd_refl i) (pow_dvd_pow c (Nat.le_of_succ_le_succ h)))

theorem ladder_precision (hu : IsFundamental u) (hn : 4 ≤ n) (hd : n.factorial ∣ M)
    (hs : SmoothAt n M) (hM : 0 < M) (h : B u i ≡ 1 [MOD M]) (s : ℕ) :
    ladder u i (1+stepMod n M) s ≡ 1 [MOD M] := by
  cases s with
  | zero => exact Nat.ModEq.rfl
  | succ s =>
    apply (ratio_iff hu hn hd hs hM h _).mpr
    have hv : 1+stepMod n M ≡ 1 [MOD stepMod n M] :=
      ((Nat.modEq_iff_dvd' (Nat.le_add_right _ _)).mpr (by simp)).symm
    simpa only [one_pow] using hv.pow s

/-- R(0) is the largest. A single exponent j specifies the embedded
unit at every level. In row k its scalar part is X u j and the
second coefficient is Q(s) k!, representing B u j in the original
bottom order. -/
def Nested (u : Solution₁ (n.factorial : ℤ)) (M T d j : ℕ) (Q R : ℕ → ℕ) : Prop :=
  (∀ s t : ℕ, s < t → t ≤ d → R t ∣ R s ∧ R t < R s) ∧
  ∀ s : ℕ, s ≤ d →
    T < R s ∧ R s ≡ 1 [MOD M] ∧ Q s ≡ 1 [MOD M] ∧
    B u j = R s * Q s ∧ FixedRows n (R s ^ 2) (X u j) (Q s) ∧
    (∀ k : ℕ, Q s * k.factorial ≡ k.factorial [MOD M]) ∧
    (IsSquare (R s ^ 2*n.factorial+1) ↔ s = 0)

theorem nested_ladder (hu : IsFundamental u) (hn : 4 ≤ n)
    (hd : n.factorial ∣ M) (hM : 0 < M) (hs : SmoothAt n M)
    (hc : u.y.natAbs.Coprime n.factorial) (d T : ℕ) :
    ∃ i j : ℕ, 1 < i ∧ 0 < j ∧ B u i ≡ 1 [MOD M] ∧
      ∃ R : ℕ → ℕ, Nested u M T d j (ladder u i (1+stepMod n M)) R := by
  obtain ⟨i,hi,_,he⟩ := seed_approximation hu hc hn hM hs 1
  let c := 1+stepMod n M
  have hc' : 1 < c := by
    have := Nat.pos_of_dvd_of_pos (stepMod_dvd n M) hM
    unfold c
    omega
  let Q := ladder u i c
  have hq : StrictMono Q := ladder_increasing hu hi hc'
  have hdiv : ∀ s t : ℕ, s ≤ t → Q s ∣ Q t := fun _ _ => ladder_divides u i c
  have hprec (s : ℕ) : Q s ≡ 1 [MOD M] := ladder_precision hu hn hd hs hM he s
  have hq₀ : Q 0 = 1 := rfl
  have hqpos (s : ℕ) : 0 < Q s := by
    have := hq.monotone (Nat.zero_le s)
    omega
  let v := d + Q d * (T+Q d * (n/2).factorial)
  let j := ladderIndex i c v
  let R := fun s => B u j / Q s
  have hj : 0 < j := mul_pos (by omega : 0 < i) (pow_pos (by omega : 0 < c) v)
  have hbig : Q d * (T + Q d * (n/2).factorial) < B u j := by
    change _ < Q (v+1)
    exact lt_of_lt_of_le (by change _ < v+1; unfold v; omega) (hq.id_le (v+1))
  have hv (s : ℕ) (hl : s ≤ d) : Q s ∣ B u j :=
    hdiv s (v+1) (by unfold v; omega)
  have hmul (s : ℕ) (hl : s ≤ d) : R s * Q s = B u j := Nat.div_mul_cancel (hv s hl)
  have hlarge (s : ℕ) (hl : s ≤ d) : T + Q s * (n/2).factorial < R s := by
    have h₁ := hq.monotone hl
    have h₂ := Nat.mul_le_mul h₁ (Nat.add_le_add_left
      (Nat.mul_le_mul_right (n/2).factorial h₁) T)
    apply Nat.lt_of_mul_lt_mul_left (a := Q s)
    rw [mul_comm (Q s) (R s),hmul _ hl]
    exact h₂.trans_lt hbig
  refine ⟨i,j,hi,hj,he,R,?_,?_⟩
  · intro s t hst ht
    have hs' := hst.le.trans ht
    have hr : 0 < R t := Nat.zero_le _ |>.trans_lt (hlarge t ht)
    refine ⟨Nat.div_dvd_div_left (hv t ht) (hdiv s t hst.le),?_⟩
    apply lt_of_mul_lt_mul_right _ (Nat.zero_le (Q s))
    rw [hmul s hs',← hmul t ht]
    exact Nat.mul_lt_mul_of_pos_left (hq hst) hr
  intro s hl
  have hr := hlarge s hl
  have hR : R s ≡ 1 [MOD M] := by
    have hh : R s * Q s ≡ 1 [MOD M] := by rw [hmul _ hl]; exact hprec (v+1)
    simpa only [mul_one] using (((hprec s).mul_left (R s)).symm.trans hh)
  have hcop : (R s).Coprime n.factorial :=
    Nat.coprime_iff_gcd_eq_one.mpr ((hR.of_dvd hd).gcd_eq.trans (Nat.gcd_one_left _))
  have hf := fixed_rows hu hj (by omega : 0 < R s) (hqpos s) (hmul s hl).symm hcop (by omega)
  refine ⟨by omega,hR,hprec s,(hmul _ hl).symm,hf,?_,?_⟩
  · intro k
    simpa only [one_mul] using (hprec s).mul_right k.factorial
  rw [rows_square hn hf,← hq₀]
  exact hq.injective.eq_iff

theorem nested_dilations (hu : IsFundamental u) (hn : 4 ≤ n)
    (hM : 0 < M) (hs : SmoothAt n M) (hc : u.y.natAbs.Coprime n.factorial)
    (d T : ℕ) : ∃ j : ℕ, 0 < j ∧ ∃ Q R : ℕ → ℕ, Nested u M T d j Q R := by
  obtain ⟨i,j,_,hj,_,R,hp,hq⟩ := nested_ladder hu hn (dvd_mul_left _ M)
    (mul_pos hM (Nat.factorial_pos _)) (smooth_mul hs (smooth_factorial _)) hc d T
  refine ⟨j,hj,ladder u i (1+stepMod n (M*n.factorial)),R,hp,?_⟩
  intro s hl
  obtain ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇⟩ := hq s hl
  have hd : M ∣ M*n.factorial := dvd_mul_right _ _
  exact ⟨h₁,h₂.of_dvd hd,h₃.of_dvd hd,h₄,h₅,fun k => (h₆ k).of_dvd hd,h₇⟩

end Brocard.Orders
