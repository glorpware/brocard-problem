import Brocard.Modular.DyadicOmission
import Brocard.Modular.ForcedOmission

/-!
Claim B8.48. A positive defect is too small to pass the first
precision on every prime block. We retain all five dyadic modes.
Bounds with T(d) are cleared of denominators throughout.
-/

namespace Brocard.Upper

open Finset

variable {A C d t u v w p E : ℕ}

/-- The numerical requirements on a candidate, before any residue tests. -/
structure Candidate (A C d u v : ℕ) : Prop where
  ha : 0 < A
  hc : 0 < C
  hd : 0 < d
  odd_d : ¬2 ∣ d
  odd_v : ¬2 ∣ v
  cop : Nat.Coprime u v
  unitary : Nat.Coprime d (u*v)
  split : C = u*v*d
  last : endpoint A C = d

def gap (A d t : ℕ) := t^2-(A*d^2+1)

def delta4 (d : ℕ) := (d+1)^4 - d^4

theorem Candidate.positive (x : Candidate A C d u v) : 0 < u ∧ 0 < v := by
  have h := x.hc
  rw [x.split] at h
  exact ⟨Nat.pos_of_ne_zero (by intro e; simp [e] at h),
    Nat.pos_of_ne_zero (by intro e; simp [e] at h)⟩

theorem Candidate.bounds (x : Candidate A C d u v) :
    A*d^2 < (u*v)^2 ∧ (u*v)^2*d^2 ≤ A*(d+1)^4 := by
  have he := endpoint_max x.ha x.hc
  rw [x.last] at he
  have h₁ : A*d^4 < C^2 := he.1
  have h₂ : C^2 ≤ A*(d+1)^4 := le_of_not_gt fun h =>
    (Nat.not_succ_le_self d) (he.2 (show A*(d+1)^4 < C^2 from h))
  rw [x.split,mul_pow] at h₁ h₂
  rw [show A*d^4 = A*d^2*d^2 by ring] at h₁
  exact ⟨Nat.lt_of_mul_lt_mul_right h₁,h₂⟩

theorem Candidate.decomposition (x : Candidate A C d u v) :
    (u*v)^2 = A*d^2+1 + gap A d (u*v) := by
  have := x.bounds.1
  unfold gap
  omega

theorem Candidate.correct (x : Candidate A C d u v) :
    gap A d (u*v) = 0 ↔ 4*C^2*A = phi (u*v) := by
  have ht := mul_pos x.positive.1 x.positive.2
  have he := x.decomposition
  have hh : 4*C^2*A = 4*(u*v)^2*(A*d^2) := by rw [x.split]; ring
  rw [hh,phi,mul_right_inj' (by positivity : 4*(u*v)^2 ≠ 0)]
  omega

/-- Strict comparison T(d) < 4/(d+2), after clearing denominators. -/
theorem delta_bound (d : ℕ) : delta4 d * (d+2) < 4*(d+1)^4 := by
  have he : delta4 d * (d+2) + (2*d^3+8*d^2+7*d+2) = 4*(d+1)^4 := by
    have hl := Nat.pow_le_pow_left (Nat.le_succ d) 4
    unfold delta4
    rw [← Int.ofNat_inj]
    push_cast [Nat.cast_sub hl]
    ring
  omega

theorem Candidate.gap_upper (x : Candidate A C d u v) :
    gap A d (u*v)*(d+1)^4 < (u*v)^2*delta4 d := by
  let G := gap A d (u*v)
  have hd : d^4 + delta4 d = (d+1)^4 := Nat.add_sub_of_le (Nat.pow_le_pow_left (Nat.le_succ d) 4)
  apply (add_lt_add_iff_left ((u*v)^2*d^4)).mp
  calc
    _ = (u*v)^2*d^2*d^2+G*(d+1)^4 := by unfold G; ring
    _ ≤ A*(d+1)^4*d^2 + G*(d+1)^4 :=
      Nat.add_le_add_right (Nat.mul_le_mul_right _ x.bounds.2) _
    _ = (A*d^2+G)*(d+1)^4 := by ring
    _ < (u*v)^2*(d+1)^4 := by
      have he : (u*v)^2 = A*d^2+1+G := x.decomposition
      exact Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
    _ = _ := by rw [← mul_add,hd]

theorem Candidate.error_size (x : Candidate A C d u v) (hw : gap A d (u*v) = w*u^2) :
    w*(d+1)^4 < v^2*delta4 d ∧ w*(d+2) < 4*v^2 ∧ w < v^2 := by
  have he := x.gap_upper
  rw [hw,mul_pow,mul_comm w, mul_assoc, mul_assoc] at he
  have hl := Nat.lt_of_mul_lt_mul_left he
  have hv := x.positive.2
  refine ⟨hl,?_,?_⟩
  · apply Nat.lt_of_mul_lt_mul_right (a := (d+1)^4)
    calc
      _ = w*(d+1)^4*(d+2) := by ring
      _ < v^2*delta4 d*(d+2) := Nat.mul_lt_mul_of_pos_right hl (by omega)
      _ < v^2*(4*(d+1)^4) := by rw [mul_assoc]; exact Nat.mul_lt_mul_of_pos_left (delta_bound d) (by positivity)
      _ = _ := by ring
  exact Nat.lt_of_mul_lt_mul_right (hl.trans_le
    (Nat.mul_le_mul_left _ (Nat.sub_le ((d+1)^4) (d^4))))

theorem label_square {H : ℕ} (hd : ¬2 ∣ d) (hH : 4 ∣ H)
    (hl : d ≡ H+C [MOD 2*H] ∨ d+C ≡ H [MOD 2*H]) :
    C^2 ≡ d^2+2*H [MOD 4*H] := by
  obtain ⟨k,hk⟩ := hH
  obtain ⟨a,ha⟩ := Nat.not_even_iff_odd.mp (mt even_iff_two_dvd.mp hd)
  have h : ∃ y z : ℤ, y^2 = (C : ℤ)^2 ∧ y = d-H+2*(H : ℤ)*z := by
    rcases hl with h|h
    · obtain ⟨z,hz⟩ := Nat.modEq_iff_dvd.mp h
      push_cast at hz
      exact ⟨C,z,rfl,by linarith⟩
    obtain ⟨z,hz⟩ := Nat.modEq_iff_dvd.mp h
    push_cast at hz
    exact ⟨-(C : ℤ),z,neg_sq _,by linarith⟩
  obtain ⟨y,z,hy,hz⟩ := h
  apply Nat.modEq_iff_dvd.mpr
  refine ⟨-((k : ℤ)*(2*z-1)^2 + (d : ℤ)*z - (a+1)),?_⟩
  push_cast
  rw [← hy,hz,ha,hk]
  push_cast
  ring

inductive Test
  | evenWeak | evenStrong | oddBasic | labelled | oddStrong

def Test.extra (E : ℕ) : Test → ℕ
  | .evenWeak => 0
  | .evenStrong => 4
  | .oddBasic => 3
  | .labelled => E-1
  | .oddStrong => E+2

def twos (A C : ℕ) := (4*C^2*A).factorization 2

/-- In the strong even test clear the unit denominator before
working modulo 16M. The two labels avoid signed subtraction. -/
def Test.passes (A C d t : ℕ) : Test → Prop
  | .evenWeak => 2 ∣ t ∧ 2^(2*t.factorization 2) ∣ gap A d t
  | .evenStrong =>
    let M := 2^(2*t.factorization 2)
    let U := ordCompl[2] (4*C^2*A)
    let V := ordCompl[2] C
    2 ∣ t ∧ ¬2 ∣ A ∧ U*d^2 + V^2 ≡ M*d^2 [MOD 16*M]
  | .oddBasic => ¬2 ∣ t ∧ 5 ≤ twos A C
  | .labelled =>
    let H := 2^(twos A C - 3)
    ¬2 ∣ t ∧ 5 ≤ twos A C ∧ (d ≡ H+C [MOD 2*H] ∨ d+C ≡ H [MOD 2*H])
  | .oddStrong =>
    ¬2 ∣ t ∧ 5 ≤ twos A C ∧ d^2 + A ≡ C^2 [MOD 2^(twos A C+2)]

def First (A d t u : ℕ) := ∀ p : ℕ, p.Prime → p ≠ 2 → p ∣ u →
  p^(2*t.factorization p) ∣ A*d^2+1

theorem Candidate.dyadic_odd (x : Candidate A C d u v) (ht : ¬2 ∣ u*v) :
    twos A C = 2+A.factorization 2 := by
  have hc : ¬2 ∣ C := by
    rw [x.split]
    exact fun hd => (Nat.prime_two.dvd_mul.mp hd).elim ht x.odd_d
  have h₀ := x.hc
  rw [twos,Nat.factorization_mul (by positivity) x.ha.ne',Finsupp.add_apply,
    Nat.factorization_mul (by decide) (by positivity),Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd (mt Nat.prime_two.dvd_of_dvd_pow hc),add_zero]
  change (2^2 : ℕ).factorization 2 + _ = _
  rw [Nat.factorization_pow_self Nat.prime_two]

lemma strip_square (a : ℕ) : ordCompl[2] (a^2) = (ordCompl[2] a)^2 := by
  rw [sq,Nat.ordCompl_mul,sq]

theorem Candidate.even_extra (x : Candidate A C d u v)
    (ha : ¬2 ∣ A)
    (hp : (ordCompl[2] (4*C^2*A))*d^2 + (ordCompl[2] C)^2 ≡
      2^(2*(u*v).factorization 2)*d^2 [MOD 16*2^(2*(u*v).factorization 2)]) :
    2^(4 + 2*(u*v).factorization 2) ∣ gap A d (u*v) := by
  let z := ordCompl[2] (u*v)
  let M := 2^(2*(u*v).factorization 2)
  let V := ordCompl[2] C
  have ht := mul_pos x.positive.1 x.positive.2
  have hz : ¬2 ∣ z := Nat.not_dvd_ordCompl Nat.prime_two ht.ne'
  have hv : ¬2 ∣ V := Nat.not_dvd_ordCompl Nat.prime_two x.hc.ne'
  have hs : V = z*d := by
    unfold V
    rw [x.split,Nat.ordCompl_mul,strip_of_not_dvd x.odd_d]
  have hy : (u*v)^2 = M*z^2 := by
    dsimp only [M,z]
    rw [mul_comm 2 ((u*v).factorization 2),pow_mul,← mul_pow,Nat.ordProj_mul_ordCompl_eq_self]
  have hu : ordCompl[2] (4*C^2*A) = V^2*A := by
    rw [Nat.ordCompl_mul,strip_of_not_dvd ha,Nat.ordCompl_mul,strip_square,
      show ordCompl[2] 4 = 1 by
        change ordCompl[2] (2*2) = 1
        rw [Nat.ordCompl_mul,strip_prime Nat.prime_two,one_mul],one_mul]
  rw [hu] at hp
  change V^2*A*d^2 + V^2 ≡ M*d^2 [MOD 16*M] at hp
  have h₁ : (V^2*A*d^2 + V^2) + V^2*gap A d (u*v) = M*d^2*z^4 := by
    calc
      _ = V^2*(A*d^2+1+gap A d (u*v)) := by ring
      _ = _ := by rw [← x.decomposition,hy,hs]; ring
  have h₂ : M*d^2*z^4 ≡ M*d^2 [MOD 16*M] := by
    have hh := ((odd_fourth hz).mul_left' M).mul_right (d^2)
    rwa [mul_one,mul_comm M 16,mul_right_comm M (z^4)] at hh
  rw [← h₁] at h₂
  have h₃ : V^2 * gap A d (u*v) ≡ 0 [MOD 16*M] :=
    Nat.ModEq.add_left_cancel hp (by simpa only [add_zero] using h₂)
  have hc : Nat.Coprime (16*M) (V^2) := by
    rw [show 16*M = 2^(4 + 2*(u*v).factorization 2) by rw [pow_add]; rfl]
    exact ((Nat.prime_two.coprime_iff_not_dvd.mpr hv).pow_left _).pow_right _
  rw [pow_add]
  exact hc.dvd_of_dvd_mul_left (Nat.modEq_zero_iff_dvd.mp h₃)

theorem Candidate.odd_extra (x : Candidate A C d u v) (ht : ¬2 ∣ u*v)
    (hE : E ≤ twos A C + 2) (hh : d^2 + A ≡ C^2 [MOD 2^E]) :
    2^E ∣ gap A d (u*v) := by
  have hd : 2^E ∣ A*16 := by
    have h : 2^E ∣ 2^(twos A C+2) := pow_dvd_pow _ hE
    apply h.trans
    rw [x.dyadic_odd ht,show 2+A.factorization 2+2 = A.factorization 2+4 by omega,pow_add]
    exact mul_dvd_mul (Nat.ordProj_dvd _ _) (by decide)
  have h₁ : d^2+A*d^4 ≡ d^2+A [MOD 2^E] := by
    have h := ((odd_fourth x.odd_d).mul_left' A).of_dvd hd
    rw [mul_one] at h
    exact h.add_left _
  have he : C^2 = (d^2+A*d^4) + d^2*gap A d (u*v) := by
    rw [x.split,mul_pow,x.decomposition]
    ring
  have h₂ : d^2*gap A d (u*v) ≡ 0 [MOD 2^E] := by
    apply Nat.ModEq.add_left_cancel (h₁.trans hh)
    rw [← he,add_zero]
  exact (((Nat.prime_two.coprime_iff_not_dvd.mpr x.odd_d).pow_left E).pow_right 2).dvd_of_dvd_mul_left
    (Nat.modEq_zero_iff_dvd.mp h₂)

theorem Candidate.labelled_extra (x : Candidate A C d u v) (ht : ¬2 ∣ u*v)
    (h₅ : 5 ≤ twos A C)
    (hl : d ≡ 2^(twos A C-3)+C [MOD 2*2^(twos A C-3)] ∨
      d+C ≡ 2^(twos A C-3) [MOD 2*2^(twos A C-3)]) :
    2^(twos A C-1) ∣ gap A d (u*v) := by
  have hh := x.dyadic_odd ht
  have hs := label_square x.odd_d (pow_dvd_pow 2 (by omega : 2 ≤ twos A C-3)) hl
  have hA := exact_half x.ha (show A.factorization 2 = twos A C-2 by omega)
  rw [show 2^(twos A C-2) = 2 * 2^(twos A C-3) by
    rw [← pow_succ',show twos A C-3+1 = twos A C-2 by omega],
    ← mul_assoc,show (2 : ℕ)*2 = 4 by rfl] at hA
  apply x.odd_extra ht (by omega)
  rw [show 2^(twos A C-1) = 4*2^(twos A C-3) by
    rw [show (4 : ℕ) = 2^2 by rfl,← pow_add,show 2+(twos A C-3) = twos A C-1 by omega]]
  exact (hA.add_left _).trans hs.symm

theorem Candidate.basic_extra (x : Candidate A C d u v) (ht : ¬2 ∣ u*v)
    (h₅ : 5 ≤ twos A C) : 8 ∣ gap A d (u*v) := by
  have hv := x.dyadic_odd ht
  have hh := (Nat.prime_two.pow_dvd_iff_le_factorization (k := 3) x.ha.ne').mpr
    (show 3 ≤ A.factorization 2 by omega)
  have hd : 8 ∣ A*d^2 := dvd_mul_of_dvd_left hh _
  have he := x.decomposition
  have hs := odd_sq_eight ht
  omega

theorem Candidate.two_depth (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) :
    2^(row.extra (twos A C)+2*u.factorization 2) ∣ gap A d (u*v) := by
  have hv : (u*v).factorization 2 = u.factorization 2 := by
    rw [Nat.factorization_mul x.positive.1.ne' x.positive.2.ne',Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd x.odd_v,add_zero]
  rw [← hv]
  cases row with
  | evenWeak =>
    rw [Test.extra,zero_add]
    exact h.2
  | evenStrong => exact x.even_extra h.2.1 h.2.2
  | oddBasic =>
    rw [Nat.factorization_eq_zero_of_not_dvd h.1,mul_zero,add_zero]
    exact x.basic_extra h.1 h.2
  | labelled =>
    rw [Nat.factorization_eq_zero_of_not_dvd h.1,mul_zero,add_zero]
    exact x.labelled_extra h.1 h.2.1 h.2.2
  | oddStrong =>
    rw [Nat.factorization_eq_zero_of_not_dvd h.1,mul_zero,add_zero]
    exact x.odd_extra h.1 (le_refl _) h.2.2

theorem Candidate.first_depth (x : Candidate A C d u v)
    (ht : First A d (u*v) u) (hp : p.Prime) (ho : p ≠ 2) :
    p^(2*u.factorization p) ∣ gap A d (u*v) := by
  by_cases hu : p ∣ u
  · have hm : u.factorization p ≤ (u*v).factorization p := by
      rw [Nat.factorization_mul x.positive.1.ne' x.positive.2.ne',Finsupp.add_apply]
      omega
    apply (pow_dvd_pow p (Nat.mul_le_mul_left 2 hm)).trans
    have hd : p^(2*(u*v).factorization p) ∣ (u*v)^2 := by
      rw [mul_comm 2 _,pow_mul]
      exact pow_dvd_pow_of_dvd (Nat.ordProj_dvd _ _) _
    rw [x.decomposition,Nat.dvd_add_right (ht p hp ho hu)] at hd
    exact hd
  rw [Nat.factorization_eq_zero_of_not_dvd hu,mul_zero,pow_zero]
  exact one_dvd _

theorem Candidate.combined (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) (ht : First A d (u*v) u) :
    2^(row.extra (twos A C)) * u^2 ∣ gap A d (u*v) := by
  have hu := x.positive.1
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hd
  rw [hp.pow_dvd_iff_le_factorization (by positivity),
    Nat.factorization_mul (by positivity) (by positivity),Finsupp.add_apply,Nat.factorization_pow,
    Nat.factorization_pow,Finsupp.smul_apply,Finsupp.smul_apply,smul_eq_mul,smul_eq_mul] at hd
  by_cases h₂ : p = 2
  · subst p
    rw [Nat.prime_two.factorization_self,mul_one] at hd
    exact (pow_dvd_pow 2 hd).trans (x.two_depth h)
  have hn := mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h₂
  rw [Nat.factorization_eq_zero_of_not_dvd hn,mul_zero,zero_add] at hd
  exact (pow_dvd_pow p hd).trans (x.first_depth ht hp h₂)

/-- The first bound reads w < v² T(d), the second reads
w < 4 v²/(d+2). The case v=1 has no false positives. -/
theorem omission_defect (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) (ht : First A d (u*v) u) :
    (4*C^2*A ≠ phi (u*v) →
      ∃ w : ℕ, gap A d (u*v) = w*u^2 ∧ 2^(row.extra (twos A C)) ∣ w ∧
        0 < w ∧ w*(d+1)^4 < v^2*delta4 d ∧ w*(d+2) < 4*v^2 ∧ w < v^2) ∧
    (v = 1 → 4*C^2*A = phi (u*v)) := by
  obtain ⟨b,hb⟩ := x.combined h ht
  let w := 2^(row.extra (twos A C))*b
  have hw : gap A d (u*v) = w*u^2 := hb.trans (mul_right_comm _ _ _)
  have he := x.error_size hw
  refine ⟨fun hf => ⟨w,hw,dvd_mul_right _ _,?_,he⟩,?_⟩
  · exact Nat.pos_of_ne_zero (fun hz => hf (x.correct.mp (by rw [hw,hz,zero_mul])))
  intro hv
  have hl := he.2.2
  rw [hv,one_pow] at hl
  exact x.correct.mp (by rw [hw,show w = 0 by omega,zero_mul])

end Brocard.Upper
