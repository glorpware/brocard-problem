-- --- Imports --- --

import drafts.ConditionalHeight.Height

/-!
Claim E8.4. For any positive integer a, every local root of the quadratic of trace
4a + 2 passes the tests of H with the exponents of a(a + 1).

Uncompiled draft of the local lemma in §2. All scale identities use real exponents.
The bounds include the prime 2 and exponents equal to 1.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

variable {p : ℕ} [hp : Fact p.Prime]

-- --- Valuation scales --- --

----------------------------------------------------------------
/-- Valuation zero corresponds to norm one. -/
@[simp] theorem scale_zero (p : ℕ) : scale p 0 = 1 := by simp [scale]

----------------------------------------------------------------
/-- Addition of valuation thresholds multiplies their norm bounds. -/
theorem scale_add (q : ℕ) [hq : Fact q.Prime] (a b : ℝ) :
    scale q (a + b) = scale q a * scale q b := by
  have hq' : 0 < (q : ℝ) := by exact_mod_cast hq.out.pos
  unfold scale
  rw [neg_add, Real.rpow_add hq']

----------------------------------------------------------------
/-- Every finite valuation threshold has positive radius. -/
theorem scale_pos (q : ℕ) [hq : Fact q.Prime] (a : ℝ) : 0 < scale q a :=
  Real.rpow_pos_of_pos (by exact_mod_cast hq.out.pos) _

----------------------------------------------------------------
/-- A strictly larger valuation gives a strictly smaller norm. -/
theorem scale_strict (q : ℕ) [hq : Fact q.Prime] : StrictAnti (scale q) :=
  fun _ _ h => Real.rpow_lt_rpow_of_exponent_lt (by exact_mod_cast hq.out.one_lt)
    (neg_lt_neg h)

----------------------------------------------------------------
/-- Any nonnegative valuation threshold implies integrality. -/
theorem scale_le_one (q : ℕ) [Fact q.Prime] {s : ℝ} (hs : 0 ≤ s) : scale q s ≤ 1 :=
  ((scale_strict q).antitone hs).trans_eq (scale_zero q)

----------------------------------------------------------------
/-- Use the norm on the algebraic closure, with the prime normalized to `1/p`. -/
private theorem norm_nat {n : ℕ} (hn : n ≠ 0) :
    ‖(n : PadicAlgCl p)‖ = scale p (n.factorization p) := by
  have hcoe : ((n : ℚ_[p]) : PadicAlgCl p) = (n : PadicAlgCl p) :=
    map_natCast (algebraMap ℚ_[p] (PadicAlgCl p)) n
  rw [← hcoe, PadicAlgCl.norm_extends, Padic.norm_eq_zpow_neg_valuation (by exact_mod_cast hn),
    Padic.valuation_natCast, Nat.multiplicity_eq_factorization hp.out,
    zpow_neg, zpow_natCast, scale, Real.rpow_neg (by positivity), Real.rpow_natCast]

----------------------------------------------------------------
/-- Natural numbers, including zero, are integral. -/
private theorem norm_nat_le (n : ℕ) : ‖(n : PadicAlgCl p)‖ ≤ 1 := by
  by_cases hn : n = 0
  · simp [hn]
  rw [norm_nat hn]
  exact scale_le_one p (by positivity)

-- --- Bounds in the completion --- --

----------------------------------------------------------------
/-- Use the ultrametric inequality to combine errors without enlarging the bound. -/
private theorem add_le {x y : ℂ_[p]} {a : ℝ} (hx : ‖x‖ ≤ a) (hy : ‖y‖ ≤ a) :
    ‖x + y‖ ≤ a :=
  (PadicComplex.isNonarchimedean p x y).trans (max_le hx hy)

----------------------------------------------------------------
/-- The same radius controls the difference of two errors. -/
private theorem sub_le {x y : ℂ_[p]} {a : ℝ} (hx : ‖x‖ ≤ a) (hy : ‖y‖ ≤ a) :
    ‖x - y‖ ≤ a := by
  rw [sub_eq_add_neg]
  exact add_le hx (by rwa [norm_neg])

----------------------------------------------------------------
/-- Transport the scalar to the completion before multiplying. -/
private theorem scalar_le {x : PadicAlgCl p} {y : ℂ_[p]} {a b : ℝ}
    (hx : ‖x‖ ≤ a) (hy : ‖y‖ ≤ b) : ‖(x : ℂ_[p]) * y‖ ≤ a * b := by
  rw [norm_mul, PadicComplex.norm_extends]
  exact mul_le_mul hx hy (norm_nonneg _) ((norm_nonneg _).trans hx)

namespace Jet

variable (j : Jet p)

-- --- Jet calculus --- --

----------------------------------------------------------------
/-- Absorb the additive error when the radius is at least one. -/
private theorem add_bound {x y : PadicAlgCl p} {a : ℝ} (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1)
    (ha : 1 ≤ a) (hdx : ‖j.D x‖ ≤ a) (hdy : ‖j.D y‖ ≤ a) :
    ‖j.D (x + y)‖ ≤ a := by
  have h := add_le (add_le ((j.add x y hx hy).trans ha) hdy) hdx
  simpa only [sub_add_cancel] using h

----------------------------------------------------------------
/-- Keep the product error and both derivative terms inside a common radius. -/
theorem mul_bound {x y : PadicAlgCl p} {a : ℝ} (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1)
    (he : ‖x‖ * ‖y‖ ≤ a) (hdx : ‖y‖ * ‖j.D x‖ ≤ a) (hdy : ‖x‖ * ‖j.D y‖ ≤ a) :
    ‖j.D (x * y)‖ ≤ a := by
  have h₁ : ‖(y : ℂ_[p]) * j.D x‖ ≤ a := by
    rwa [norm_mul, PadicComplex.norm_extends]
  have h₂ : ‖(x : ℂ_[p]) * j.D y‖ ≤ a := by
    rwa [norm_mul, PadicComplex.norm_extends]
  have h := add_le (add_le ((j.mul x y hx hy).trans he) h₁) h₂
  simpa only [sub_add_cancel] using h

----------------------------------------------------------------
/-- The product error vanishes at zero times zero. -/
private theorem zero_bound : ‖j.D 0‖ ≤ 1 := by
  have h := j.mul 0 0 (by simp) (by simp)
  have h' : j.D 0 = 0 := by simpa using h
  simp [h']

----------------------------------------------------------------
/-- Use the product rule at one times one. -/
private theorem one_bound : ‖j.D 1‖ ≤ 1 := by
  simpa [PadicComplex.coe_eq] using j.mul 1 1 (by simp) (by simp)

----------------------------------------------------------------
/-- Both signs have integral jet values. -/
theorem sign_bound {ε : PadicAlgCl p} (hε : ε = 1 ∨ ε = -1) :
    ‖j.D ε‖ ≤ 1 := by
  rcases hε with rfl | rfl
  · exact j.one_bound
  have h := j.add 1 (-1) (by simp) (by simp)
  rw [add_neg_cancel] at h
  have hh := sub_le (sub_le j.zero_bound j.one_bound) h
  simpa only [sub_sub_cancel] using hh

----------------------------------------------------------------
/-- Repeated addition suffices at valuation threshold zero. -/
private theorem nat_bound (n : ℕ) : ‖j.D n‖ ≤ 1 := by
  induction n with
  | zero => simpa using j.zero_bound
  | succ n ih =>
    rw [Nat.cast_succ]
    exact j.add_bound (norm_nat_le n) (by simp) le_rfl ih j.one_bound

----------------------------------------------------------------
/-- Each additional factor of p buys one unit of derivative valuation. -/
private theorem nat_order (e : ℕ) {n : ℕ} (hn : n ≠ 0) (he : n.factorization p = e) :
    ‖j.D n‖ ≤ scale p ((e : ℝ) - 1) := by
  induction e generalizing n with
  | zero =>
    exact (j.nat_bound n).trans (by
      simpa using (scale_strict p).antitone (show (0 : ℝ) - 1 ≤ 0 by norm_num))
  | succ e ih =>
    obtain ⟨u, rfl⟩ := Nat.dvd_of_factorization_pos (show n.factorization p ≠ 0 by omega)
    have hu : u ≠ 0 := right_ne_zero_of_mul hn
    rw [Nat.factorization_mul hp.out.ne_zero hu, Finsupp.add_apply,
      hp.out.factorization_self] at he
    have hue : u.factorization p = e := by omega
    have hnp : ‖(p : PadicAlgCl p)‖ = scale p 1 := by
      rw [norm_nat hp.out.ne_zero, hp.out.factorization_self, Nat.cast_one]
    have hnu : ‖(u : PadicAlgCl p)‖ = scale p (e : ℝ) := by rw [norm_nat hu, hue]
    rw [Nat.cast_mul, Nat.cast_succ, add_sub_cancel_right]
    apply j.mul_bound (norm_nat_le p) (norm_nat_le u)
    · rw [hnp, hnu, ← scale_add]
      exact (scale_strict p).antitone (by linarith)
    · rw [hnu]
      exact mul_le_of_le_one_right (scale_pos p _).le (j.nat_bound p)
    · rw [hnp]
      refine (mul_le_mul_of_nonneg_left (ih hu hue) (scale_pos p 1).le).trans_eq ?_
      rw [← scale_add, show 1 + ((e : ℝ) - 1) = e by ring]

end Jet

-- --- Quadratic roots --- --

----------------------------------------------------------------
/-- The quadratic bounds the norm above. Its constant term bounds the norm below. -/
theorem root_unit {k : ℕ} {z : PadicAlgCl p} (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) :
    ‖z‖ = 1 := by
  have hn := norm_nat_le (p := p) k
  have hz₁ : ‖z‖ ≤ 1 := by
    have e : z ^ 2 = (k : PadicAlgCl p) * z + -1 := by linear_combination hz
    have h := PadicAlgCl.isNonarchimedean p ((k : PadicAlgCl p) * z) (-1)
    rw [← e, norm_pow, norm_mul, norm_neg, norm_one] at h
    by_contra! hl
    have h' := h.trans (max_le (mul_le_of_le_one_left (norm_nonneg _) hn) hl.le)
    nlinarith
  have h' := PadicAlgCl.isNonarchimedean p (k : PadicAlgCl p) (-z)
  rw [norm_neg, ← sub_eq_add_neg] at h'
  have e : ((k : PadicAlgCl p) - z) * z = 1 := by linear_combination -hz
  have hh := congrArg norm e
  rw [norm_mul, norm_one] at hh
  exact le_antisymm hz₁ (hh.symm.le.trans <|
    mul_le_of_le_one_left (norm_nonneg _) (h'.trans (max_le hn hz₁)))

----------------------------------------------------------------
/-- The derivative of the polynomial is a unit off the support. -/
private theorem inactive {k : ℕ} {z : PadicAlgCl p}
    (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) (hu : ‖2 * z - (k : PadicAlgCl p)‖ = 1) :
    J z 0 0 := by
  have hz' := root_unit hz
  have hk := norm_nat_le (p := p) k
  rw [J, scale_zero]
  refine ⟨hz'.le, hz'.le, fun j => ?_⟩
  rw [sq] at hz
  have a := j.add (z * z) 1 (by rw [norm_mul, hz', one_mul]) (by simp)
  have b := j.mul z z hz'.le hz'.le
  have c := j.mul (k : PadicAlgCl p) z hk hz'.le
  rw [hz', one_mul] at b
  rw [hz', mul_one] at c
  have d := scalar_le hz'.le (j.nat_bound k)
  rw [one_mul] at d
  have h := sub_le (add_le (c.trans hk) d) (add_le (add_le a j.one_bound) b)
  rw [hz] at h
  have he : ‖((2 * z - (k : PadicAlgCl p) : PadicAlgCl p) : ℂ_[p]) * j.D z‖ ≤ 1 := by
    simp only [PadicComplex.coe_eq, map_sub, map_mul, map_ofNat] at h ⊢
    convert h using 2
    ring
  rwa [norm_mul, PadicComplex.norm_extends, hu, one_mul] at he

-- --- The selected sign --- --

----------------------------------------------------------------
/-- Differentiate L² = cz. The two product errors are bounded at the scale of c. -/
private theorem active_derivative {z ε L : PadicAlgCl p} {c : ℕ} {r s h : ℝ}
    (hz : ‖z‖ = 1) (hε : ε = 1 ∨ ε = -1) (hze : L + ε = z)
    (hc : c ≠ 0) (he : ((c.factorization p : ℕ) : ℝ) = 2 * s)
    (hL : ‖L‖ = scale p s) (hLc : L * L = (c : PadicAlgCl p) * z)
    (h₂ : ‖(2 : PadicAlgCl p)‖ = scale p h) (hr : 0 < r) (hs : s = r + h)
    (hs₀ : 0 ≤ s) (j : Jet p) : ‖j.D L‖ ≤ scale p (r - 1) := by
  have hc' : ‖(c : PadicAlgCl p)‖ = scale p (2 * s) := by rw [norm_nat hc, he]
  have hi := hL.le.trans (scale_le_one p hs₀)
  have hε' : ‖ε‖ ≤ 1 := by rcases hε with rfl | rfl <;> simp
  have hDz : ‖j.D z‖ ≤ max 1 ‖j.D L‖ := by
    rw [← hze]
    exact j.add_bound hi hε' (le_max_left _ _) (le_max_right _ _)
      ((j.sign_bound hε).trans (le_max_left _ _))
  have hDc := j.nat_order (c.factorization p) hc rfl
  rw [he] at hDc
  let R := max (scale p (2 * s - 1)) (scale p (2 * s) * ‖j.D L‖)
  have hR : scale p (2 * s) ≤ R :=
    ((scale_strict p).antitone (by linarith : 2 * s - 1 ≤ 2 * s)).trans (le_max_left _ _)
  have hprod : ‖j.D (L * L)‖ ≤ R := by
    rw [hLc]
    apply j.mul_bound (norm_nat_le c) hz.le
    · rwa [hc', hz, mul_one]
    · rw [hz, one_mul]
      exact hDc.trans (le_max_left _ _)
    · rw [hc']
      rcases le_max_iff.mp hDz with h | h
      · exact (mul_le_of_le_one_right (scale_pos p _).le h).trans hR
      · exact (mul_le_mul_of_nonneg_left h (scale_pos p _).le).trans (le_max_right _ _)
  have herr := j.mul L L hi hi
  rw [hL, ← scale_add, ← two_mul] at herr
  have hder : ‖((2 * L : PadicAlgCl p) : ℂ_[p]) * j.D L‖ ≤ R := by
    have h := sub_le hprod (herr.trans hR)
    simp only [PadicComplex.coe_eq, map_mul, map_ofNat] at h ⊢
    convert h using 2
    ring
  rw [norm_mul, PadicComplex.norm_extends, norm_mul, h₂, hL, ← scale_add] at hder
  by_contra! hbig
  have hd : 0 < ‖j.D L‖ := (scale_pos p _).trans hbig
  apply (not_lt_of_ge hder)
  refine max_lt ?_ ?_
  · have hs' : 2 * s - 1 = h + s + (r - 1) := by linarith
    rw [hs', scale_add]
    exact mul_lt_mul_of_pos_left hbig (scale_pos p _)
  · exact mul_lt_mul_of_pos_right (scale_strict p (by linarith : h + s < 2 * s)) hd

----------------------------------------------------------------
/-- Compute the exact norm of z minus the chosen sign, then estimate its derivative. -/
private theorem active {k c e : ℕ} {z ε : PadicAlgCl p}
    (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) (hε : ε = 1 ∨ ε = -1)
    (he : 0 < e) (hc : c ≠ 0) (hck : (c : PadicAlgCl p) = (k : PadicAlgCl p) - 2 * ε)
    (hce : c.factorization p = 2 * (2 : ℕ).factorization p + e) :
    J (z - ε) ((e : ℝ) / 2) ((e : ℝ) / 2 - 1) := by
  let h : ℝ := (2 : ℕ).factorization p
  let r := (e : ℝ) / 2
  let s := r + h
  have hr : 0 < r := by unfold r; positivity
  have hh : 0 ≤ h := by unfold h; positivity
  have hs : 0 ≤ s := add_nonneg hr.le hh
  have h₂ : ‖(2 : PadicAlgCl p)‖ = scale p h := by
    simpa only [Nat.cast_ofNat] using norm_nat (p := p) (n := 2) (by decide)
  have hc' : ((c.factorization p : ℕ) : ℝ) = 2 * s := by
    rw [hce]
    push_cast
    unfold s r h
    ring
  have hsq : ε ^ 2 = 1 := by rcases hε with rfl | rfl <;> norm_num
  have hLc : (z - ε) * (z - ε) = (c : PadicAlgCl p) * z := by
    rw [hck]
    linear_combination hz + hsq
  have hz' := root_unit hz
  have hL : ‖z - ε‖ = scale p s := by
    have ht := congrArg norm hLc
    rw [norm_mul, norm_mul, norm_nat hc, hc', hz', mul_one, two_mul, scale_add] at ht
    nlinarith [norm_nonneg (z - ε), scale_pos p s]
  exact ⟨hL.le.trans (scale_le_one p hs),
    hL.le.trans ((scale_strict p).antitone (show r ≤ s from le_add_of_nonneg_right hh)),
    active_derivative hz' hε (sub_add_cancel z ε) hc hc' hL hLc h₂ hr rfl hs⟩

-- --- Application to consecutive products --- --

----------------------------------------------------------------
/-- The factor four contributes twice the exponent of two at the selected prime. -/
private theorem ord_four (a : ℕ) (ha : a ≠ 0) (q : ℕ) :
    (4 * a).factorization q = 2 * (2 : ℕ).factorization q + a.factorization q := by
  rw [Nat.factorization_mul (by decide) ha, Finsupp.add_apply,
    show (4 : ℕ) = 2 * 2 by decide, Nat.factorization_mul (by decide) (by decide),
    Finsupp.add_apply, two_mul]

----------------------------------------------------------------
/-- Use the unit polynomial derivative off the support and the selected sign on it. -/
theorem local_test {a : ℕ} (ha : 0 < a) (q : ℕ) [hq : Fact q.Prime] :
    LocalTest q (4 * a + 2) ((a * (a + 1)).factorization q) := by
  have ha' : a + 1 ≠ 0 := by omega
  have hN : a * (a + 1) ≠ 0 := mul_ne_zero ha.ne' ha'
  intro z hz
  split
  next he =>
    have hn : ¬q ∣ a * (a + 1) := fun hd =>
      (hq.out.factorization_pos_of_dvd hN hd).ne' he
    have h₂ : ¬q ∣ 2 := by
      intro hd
      apply hn
      apply hd.trans
      rcases (show 2 ∣ a ∨ 2 ∣ a + 1 by omega) with h | h
      · exact dvd_mul_of_dvd_left h _
      · exact dvd_mul_of_dvd_right h _
    have hnd : ¬q ∣ 16 * (a * (a + 1)) := by
      rw [show (16 : ℕ) = 2 ^ 4 by decide]
      exact fun hd => (hq.out.dvd_mul.mp hd).elim (fun h => h₂ (hq.out.dvd_of_dvd_pow h)) hn
    apply inactive hz
    have hdisc :
        (2 * z - ((4 * a + 2 : ℕ) : PadicAlgCl q)) ^ 2 =
          ((16 * (a * (a + 1)) : ℕ) : PadicAlgCl q) := by
      push_cast at hz ⊢
      linear_combination 4 * hz
    have hn' := congrArg norm hdisc
    rw [norm_pow, norm_nat (by positivity), Nat.factorization_eq_zero_of_not_dvd hnd,
      Nat.cast_zero, scale_zero] at hn'
    nlinarith [norm_nonneg (2 * z - ((4 * a + 2 : ℕ) : PadicAlgCl q))]
  next he =>
    have hpos := Nat.pos_of_ne_zero he
    by_cases hd : q ∣ a
    · have hd' : ¬q ∣ a + 1 := fun h => hq.out.not_dvd_one ((Nat.dvd_add_right hd).mp h)
      refine ⟨1, Or.inl rfl, active (c := 4 * a) hz (Or.inl rfl) hpos (by positivity) ?_ ?_⟩
      · push_cast
        ring
      · rw [ord_four _ ha.ne', Nat.factorization_mul ha.ne' ha', Finsupp.add_apply,
          Nat.factorization_eq_zero_of_not_dvd hd', add_zero]
    · refine ⟨-1, Or.inr rfl,
        active (c := 4 * (a + 1)) hz (Or.inr rfl) hpos (by positivity) ?_ ?_⟩
      · push_cast
        ring
      · rw [ord_four _ ha', Nat.factorization_mul ha.ne' ha', Finsupp.add_apply,
          Nat.factorization_eq_zero_of_not_dvd hd, zero_add]

end Brocard.Draft.ConditionalHeight
