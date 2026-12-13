import Brocard.Modular.OmissionDefect
import Mathlib.NumberTheory.LegendreSymbol.JacobiSymbol
import Mathlib.Tactic.NormNum.LegendreSymbol

/-!
Claim B8.49. The two small-prime obstructions and two applications of
quadratic reciprocity give uniform sharpenings of the defect bound.
-/

namespace Brocard.Upper

open Descent

variable {A C d u v w p b : ℕ}

/-- The condition on skipped prime powers matters only in two of
the exceptional cases. The nonzero clause cannot be dropped. -/
def Skipped (A v : ℕ) := ∀ p : ℕ, p.Prime → p ∣ v →
  ¬p ∣ A ∧ IsSquare (-(A : ZMod p))

lemma jacobi_five (hd : ¬2 ∣ d) (hm : d%5 = 2) : jacobiSym (5 : ℕ) d = -1 := by
  have ho := Nat.not_even_iff_odd.mp (mt even_iff_two_dvd.mp hd)
  rw [jacobiSym.quadratic_reciprocity_one_mod_four (by decide : 5%4 = 1) ho,
    jacobiSym.mod_left]
  have h : (d : ℤ)%5 = 2 := by omega
  norm_num [h]

lemma jacobi_three (hm : d%12 = 7) : jacobiSym (3 : ℕ) d = -1 := by
  rw [jacobiSym.quadratic_reciprocity_three_mod_four (by decide : 3%4 = 3) (by omega),
    jacobiSym.mod_left]
  have h : (d : ℤ)%3 = 1 := by omega
  norm_num [h]

theorem Candidate.residue (x : Candidate A C d u v) (hw : gap A d (u*v) = w*u^2)
    (h : (d : ℤ) ∣ (v : ℤ)^2-w-b) :
    (u : ℤ)^2*b ≡ 1 [ZMOD d] := by
  have he := x.decomposition
  rw [hw,mul_pow] at he
  have hi : (u : ℤ)^2*v^2 = (A : ℤ)*d^2 + 1 + w*(u : ℤ)^2 := by exact_mod_cast he
  obtain ⟨k,hk⟩ := h
  apply Int.modEq_iff_dvd.mpr
  refine ⟨k*(u : ℤ)^2-A*d,?_⟩
  linear_combination -hi + (u : ℤ)^2 * hk

theorem Candidate.forbidden (x : Candidate A C d u v) (hw : gap A d (u*v) = w*u^2)
    (h : (d : ℤ) ∣ (v : ℤ)^2-w-b) (hj : jacobiSym b d = -1) : False := by
  have hs := jacobiSym.mod_left' (x.residue hw h)
  rw [jacobiSym.mul_left,jacobiSym.pow_left,hj,jacobiSym.one_left] at hs
  nlinarith [sq_nonneg (jacobiSym u d)]

theorem Candidate.skip_witness (x : Candidate A C d u v)
    (hw : gap A d (u*v) = w*u^2) (hs : Skipped A v)
    (hp : p.Prime) (hd : p ∣ v) :
    ∃ a z : ZMod p, a ≠ 0 ∧ z ≠ 0 ∧ z^2 = 1+w*a^2 := by
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨hn,r,hr⟩ := hs p hp hd
  have hn' : (A : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff A p).mp hn
  have hru : (u : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff u p).mp
    (hp.coprime_iff_not_dvd.mp (x.cop.symm.coprime_dvd_left hd))
  have hrd : (d : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff d p).mp
    (hp.coprime_iff_not_dvd.mp (x.unitary.symm.coprime_dvd_left (dvd_mul_of_dvd_right hd _)))
  have hnz : r ≠ 0 := fun e => hn' (by simpa [e] using hr)
  refine ⟨u,r*d,hru,mul_ne_zero hnz hrd,?_⟩
  have he := x.decomposition
  rw [hw] at he
  have hi := congrArg (fun n : ℕ => (n : ZMod p)) he
  push_cast at hi
  rw [(ZMod.natCast_eq_zero_iff v p).mpr hd,mul_zero,zero_pow (by decide : 2 ≠ 0)] at hi
  rw [mul_pow,sq r,← hr]
  linear_combination hi

private lemma three_excludes (a z : ZMod 3) (ha : a ≠ 0) (hz : z ≠ 0) :
    z^2 ≠ 1+(16 : ℕ)*a^2 ∧ z^2 ≠ 1+(8 : ℕ)*a^2 := by
  revert a z
  decide

private lemma five_excludes (a z : ZMod 5) (ha : a ≠ 0) (hz : z ≠ 0) :
    z^2 ≠ 1+(16 : ℕ)*a^2 := by
  revert a z
  decide

theorem sq_mod_three (hn : ¬3 ∣ v) : v^2%3 = 1 := by
  rw [Nat.pow_mod]
  have : v%3 = 1 ∨ v%3 = 2 := by omega
  rcases this with h|h <;> rw [h]

theorem sq_mod_five (hn : ¬5 ∣ v) : v^2%5 = 1 ∨ v^2%5 = 4 := by
  rw [Nat.pow_mod]
  have : v%5 = 1 ∨ v%5 = 2 ∨ v%5 = 3 ∨ v%5 = 4 := by omega
  rcases this with h|h|h|h <;> rw [h] <;> decide

theorem Candidate.impossible (x : Candidate A C d u v) (hw : gap A d (u*v) = w*u^2)
    (hd : p ∣ d) (he : v^2%p = w%p) (hp : p.Prime) : False := by
  have h := x.decomposition
  rw [hw,mul_pow] at h
  have h₁ : u^2*v^2 ≡ u^2*w [MOD p] := Nat.ModEq.mul_left _ he
  have h₂ : A*d^2 ≡ 0 [MOD p] := Nat.modEq_zero_iff_dvd.mpr
    (dvd_mul_of_dvd_right (dvd_pow hd (by decide)) _)
  rw [h, mul_comm (u^2) w] at h₁
  have h₃ := Nat.ModEq.add_right_cancel' (w*u^2) (show A*d^2+1+w*u^2 ≡ 0+w*u^2 [MOD p] by
    rwa [zero_add])
  have h₄ := (h₂.add_right 1).symm.trans h₃
  rw [zero_add] at h₄
  exact hp.not_dvd_one (Nat.modEq_zero_iff_dvd.mp h₄)

theorem Candidate.exclude_seven (x : Candidate A C d u v)
    (hw : gap A d (u*v) = 8*u^2) (he : v^2 = 2*d+7) (hv : v^2%3 = 1) : False := by
  have hd : 3 ∣ d := by omega
  have h := x.decomposition
  rw [hw,mul_pow] at h
  have hi := congrArg (fun n : ℕ => (n : ZMod 3)) h
  have hr : ((v^2 : ℕ) : ZMod 3) = 1 := by
    rw [← ZMod.natCast_mod (v^2) 3,hv,Nat.cast_one]
  dsimp only at hi
  rw [Nat.cast_mul,hr] at hi
  push_cast at hi
  rw [(ZMod.natCast_eq_zero_iff d 3).mpr hd,zero_pow (by decide : 2 ≠ 0),mul_zero,zero_add] at hi
  exact (show ∀ z : ZMod 3, z^2*1 ≠ 1+8*z^2 by decide) u hi

theorem Candidate.sharp_sixteen (x : Candidate A C d u v) (hs : Skipped A v)
    (hw : gap A d (u*v) = 16*u^2) : 4*d+29 ≤ v^2 := by
  have h₃ : ¬3 ∣ v := by
    intro h
    obtain ⟨a,z,ha,hz,he⟩ := x.skip_witness hw hs (by decide) h
    exact (three_excludes a z ha hz).1 he
  have h₅ : ¬5 ∣ v := by
    intro h
    obtain ⟨a,z,ha,hz,he⟩ := x.skip_witness hw hs (by decide) h
    exact five_excludes a z ha hz he
  have ho := x.odd_d
  have hr := odd_sq_eight x.odd_v
  have hl := (x.error_size hw).2.1
  by_contra hn
  have hh : v^2 = 4*d+13 ∨ v^2 = 4*d+21 := by omega
  rcases hh with h|h
  · have hf := sq_mod_three h₃
    exact x.impossible (p := 3) hw (by omega) (by omega) (by decide)
  rcases sq_mod_five h₅ with hf|hf
  · exact x.impossible (p := 5) hw (by omega) (by omega) (by decide)
  apply x.forbidden (b := 5) hw _ (jacobi_five ho (by omega))
  have he : (v : ℤ)^2 = 4*d+21 := by exact_mod_cast h
  exact ⟨4,by omega⟩

theorem Candidate.sharp_eight (x : Candidate A C d u v) (hs : Skipped A v)
    (hw : gap A d (u*v) = 8*u^2) : 2*d+15 ≤ v^2 := by
  have h₃ : ¬3 ∣ v := by
    intro h
    obtain ⟨a,z,ha,hz,he⟩ := x.skip_witness hw hs (by decide) h
    exact (three_excludes a z ha hz).2 he
  have ho := x.odd_d
  have hr := odd_sq_eight x.odd_v
  have hl := (x.error_size hw).2.1
  have hf := sq_mod_three h₃
  by_contra hn
  have hh : v^2 = 2*d+7 ∨ v^2 = 2*d+11 := by omega
  rcases hh with h|h
  · exact x.exclude_seven hw h hf
  apply x.forbidden (b := 3) hw _ (jacobi_three (by omega))
  have he : (v : ℤ)^2 = 2*d+11 := by exact_mod_cast h
  exact ⟨2,by omega⟩

theorem Candidate.sixteen (x : Candidate A C d u v) (hs : Skipped A v)
    (hw : gap A d (u*v) = w*u^2) (hp : 0 < w) (hm : 16 ∣ w) :
    4*d+29 ≤ v^2 := by
  by_cases he : w = 16
  · exact x.sharp_sixteen hs (he ▸ hw)
  obtain ⟨hl,hr⟩ := (x.error_size hw).2
  have hh := (Nat.mul_le_mul_right (d+2) (show 32 ≤ w by omega)).trans_lt hl
  have h₇ : 7 ≤ v := by
    have ho := x.odd_v
    by_contra h
    have h₅ : v^2 ≤ 5^2 := Nat.pow_le_pow_left (by omega) _
    omega
  have := Nat.pow_le_pow_left h₇ 2
  omega

theorem Candidate.eight (x : Candidate A C d u v) (hs : Skipped A v)
    (hw : gap A d (u*v) = w*u^2) (hp : 0 < w) (hm : 8 ∣ w) :
    2*d+15 ≤ v^2 := by
  by_cases he : w = 8
  · exact x.sharp_eight hs (he ▸ hw)
  obtain ⟨hl,hr⟩ := (x.error_size hw).2
  have hh := (Nat.mul_le_mul_right (d+2) (show 16 ≤ w by omega)).trans_lt hl
  have h₅ : 5 ≤ v := by
    by_contra h
    have h₄ : v^2 ≤ 4^2 := Nat.pow_le_pow_left (by omega) _
    omega
  have := Nat.pow_le_pow_left h₅ 2
  omega

def Sharp (E d v : ℕ) : Test → Prop
  | .evenWeak => d+3 ≤ 4*v^2
  | .evenStrong => 4*d+29 ≤ v^2
  | .oddBasic => 2*d+15 ≤ v^2
  | .labelled => 2^(E-1)*(d+2) < 4*v^2 ∧ (E = 5 → 4*d+29 ≤ v^2)
  | .oddStrong => 2^(E+2)*(d+2) < 4*v^2

theorem sharp_omission (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) (ht : First A d (u*v) u) (hs : Skipped A v)
    (hf : 4*C^2*A ≠ phi (u*v)) : Sharp (twos A C) d v row := by
  obtain ⟨w,hw,hm,hp,_,hl,_⟩ := (omission_defect x h ht).1 hf
  have he := (Nat.mul_le_mul_right (d+2) (Nat.le_of_dvd hp hm)).trans_lt hl
  cases row with
  | evenWeak => simpa [Test.extra,Sharp,Nat.lt_iff_add_one_le] using he
  | evenStrong => exact x.sixteen hs hw hp hm
  | oddBasic => exact x.eight hs hw hp hm
  | labelled =>
    refine ⟨he,fun ht => x.sixteen hs hw hp ?_⟩
    rw [ht] at hm
    exact hm
  | oddStrong => exact he

/-- When C is a full capacity the skipped condition is automatic.
This also identifies the index in the precision tests with v_p(F). -/
theorem full_odd_block {h : ℕ} (ha : 0 < A) (hc : 0 < C)
    (he : C = capacity (4*C^2*A) h) (hp : p.Prime) (ho : p ≠ 2) (hd : p ∣ C) :
    (4*C^2*A).factorization p = 2*C.factorization p ∧
      ¬p ∣ A ∧ IsSquare (-(A : ZMod p)) := by
  let F := 4*C^2*A
  have hf : F ≠ 0 := by unfold F; positivity
  have hv := cap_val hp F h
  rw [← he,if_neg ho] at hv
  have hp' := hp.factorization_pos_of_dvd hc.ne' hd
  have hl : p ∈ eligible F := by
    by_contra hn
    rw [if_neg hn] at hv
    omega
  rw [if_pos hl] at hv
  obtain ⟨e,he'⟩ := ((eligible_spec hf).mp hl).2.2.2.1
  have hh : F.factorization p = 2*C.factorization p := by omega
  have hn : ¬p ∣ A := by
    have h₂ := mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho
    have h₄ : ¬p ∣ 4 := fun hd' => h₂ (hp.dvd_of_dvd_pow (show p ∣ 2^2 from hd'))
    unfold F at hh
    rw [Nat.factorization_mul (by positivity) ha.ne',Finsupp.add_apply,
      Nat.factorization_mul (by decide) (by positivity),Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd h₄,Nat.factorization_pow,
      Finsupp.smul_apply,smul_eq_mul] at hh
    rw [hp.dvd_iff_one_le_factorization ha.ne']
    omega
  have hn' := ((mem_eligible hf).mp hl).2.2.2
  rw [firstRow_iff_of_not_dvd hp hf (show F = A*(2*C)^2 by unfold F; ring) hn] at hn'
  exact ⟨hh,hn,not_not.mp hn'⟩

theorem Candidate.full_skipped (x : Candidate A C d u v) {h : ℕ}
    (he : C = capacity (4*C^2*A) h) : Skipped A v := by
  intro p hp hd
  have hc : p ∣ C := by rw [x.split]; exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hd _) _
  exact (full_odd_block x.ha x.hc he hp (by rintro rfl; exact x.odd_v hd) hc).2

end Brocard.Upper
