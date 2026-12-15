-- --- Imports --- --

import drafts.ConditionalHeight.TraceBounds

/-!
Claim E8.13. For a trace root, the derivative of its difference from a sign
has valuation at least m minus half the discriminant exponent, minus one
if p does not divide m. In the latter case a normalized jet attains equality.

Uncompiled draft of (12)–(14) in docs/research/height-traces.md.
Here the integer inputs are positive naturals, including both neighbors of the trace.
The proof of (12) multiplies through by p, so it also works at m = 0.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

variable {p : ℕ} [hp : Fact p.Prime]

-- --- Comparing leading terms --- --

----------------------------------------------------------------
/-- One jet with a unit value at the prime in every residue characteristic. -/
def NormalizedJets : Prop :=
  ∀ (q : ℕ) [Fact q.Prime], ∃ j : Jet q, ‖j.D q‖ = 1

----------------------------------------------------------------
/-- If the error is strictly smaller than the leading term, the norms agree. -/
theorem close_norm {x y : ℂ_[p]} (h : ‖x - y‖ < ‖y‖) : ‖x‖ = ‖y‖ := by
  have h₁ := add_le h.le (le_refl ‖y‖)
  rw [sub_add_cancel] at h₁
  refine le_antisymm h₁ (le_of_not_gt ?_)
  intro hlt
  have h₂ := sub_le (le_max_left ‖x‖ ‖x - y‖) (le_max_right ‖x‖ ‖x - y‖)
  rw [sub_sub_cancel] at h₂
  exact (not_lt_of_ge h₂) (max_lt hlt h)

----------------------------------------------------------------
/-- Cancel a scalar in a norm estimate, retaining sharpness for a smaller error. -/
private theorem transfer {x t y : ℂ_[p]} {a b r : ℝ}
    (hx : ‖x‖ = scale p a) (hy : ‖y‖ ≤ scale p b)
    (herr : ‖x * t - y‖ ≤ scale p r) (hr : b ≤ r) :
    ‖t‖ ≤ scale p (b - a) ∧
      (b < r → ‖y‖ = scale p b → ‖t‖ = scale p (b - a)) := by
  have hscale : scale p a * scale p (b - a) = scale p b := by
    rw [← scale_add, show a + (b - a) = b by ring]
  constructor
  · have h := add_le (herr.trans ((scale_strict p).antitone hr)) hy
    rw [sub_add_cancel, norm_mul, hx, ← hscale] at h
    exact (mul_le_mul_iff_right₀ (scale_pos p a)).mp h
  · intro hlt heq
    have h := close_norm (herr.trans_lt ((scale_strict p hlt).trans_eq heq.symm))
    rw [norm_mul, hx, heq, ← hscale] at h
    exact mul_left_cancel₀ (scale_pos p a).ne' h

-- --- Integer jets --- --

----------------------------------------------------------------
/-- Product induction for p Dn minus m n Dp, with error at the scale of p n. -/
theorem integer_error (j : Jet p) (m : ℕ) {n : ℕ} (hn : n ≠ 0) (he : n.factorization p = m) :
    ‖(p : ℂ_[p]) * j.D n - (m : ℂ_[p]) * n * j.D p‖ ≤
      ‖(p : PadicAlgCl p)‖ * ‖(n : PadicAlgCl p)‖ := by
  have hcast (u : ℕ) : ‖(u : ℂ_[p])‖ = ‖(u : PadicAlgCl p)‖ := by
    rw [← PadicComplex.coe_natCast p u, PadicComplex.norm_extends]
  induction m generalizing n with
  | zero =>
    rw [Nat.cast_zero, zero_mul, zero_mul, sub_zero, norm_mul, hcast,
      norm_nat hn, he, Nat.cast_zero, scale_zero]
    exact mul_le_mul_of_nonneg_left (j.nat_bound n) (norm_nonneg _)
  | succ m ih =>
    obtain ⟨u, rfl⟩ := Nat.dvd_of_factorization_pos (show n.factorization p ≠ 0 by omega)
    have hu := right_ne_zero_of_mul hn
    rw [Nat.factorization_mul hp.out.ne_zero hu, Finsupp.add_apply,
      hp.out.factorization_self] at he
    have hprev := ih hu (by omega)
    have hstep := j.mul (p : PadicAlgCl p) u (norm_nat_le p) (norm_nat_le u)
    have h := add_le (scalar_le (le_refl ‖(p : PadicAlgCl p)‖) hstep)
      (scalar_le (le_refl ‖(p : PadicAlgCl p)‖) hprev)
    rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_succ, norm_mul]
    simp only [PadicComplex.coe_natCast] at h
    convert h using 2
    ring

----------------------------------------------------------------
/-- A prime dividing the exponent removes the usual one-unit loss. -/
def loss (p m : ℕ) : ℝ := if p ∣ m then 0 else 1

----------------------------------------------------------------
/-- The leading coefficient m has norm at most 1/p when p divides m. -/
private theorem coefficient (m : ℕ) :
    ‖(m : ℂ_[p])‖ ≤ scale p (1 - loss p m) := by
  rw [← PadicComplex.coe_natCast p m, PadicComplex.norm_extends]
  by_cases hd : p ∣ m
  · rw [loss, ite_eq_left hd, sub_zero]
    by_cases hz : m = 0
    · rw [hz, Nat.cast_zero, norm_zero]
      exact (scale_pos p _).le
    rw [norm_nat hz]
    exact (scale_strict p).antitone (by
      exact_mod_cast (hp.out.dvd_iff_one_le_factorization hz).mp hd)
  · rw [loss, ite_eq_right hd, sub_self, scale_zero]
    exact norm_nat_le m

----------------------------------------------------------------
/-- The integer estimate and equality when the leading term has unit factors. -/
theorem integer_order (j : Jet p) {n m : ℕ} (hn : n ≠ 0) (he : n.factorization p = m) :
    ‖j.D n‖ ≤ scale p ((m : ℝ) - loss p m) ∧
      (¬p ∣ m → ‖j.D p‖ = 1 → ‖j.D n‖ = scale p ((m : ℝ) - 1)) := by
  have hp' : ‖(p : PadicAlgCl p)‖ = scale p 1 := by
    rw [norm_nat hp.out.ne_zero, hp.out.factorization_self, Nat.cast_one]
  have hpc : ‖(p : ℂ_[p])‖ = scale p 1 := by
    rw [← PadicComplex.coe_natCast p p, PadicComplex.norm_extends, hp']
  have hnc : ‖(n : ℂ_[p])‖ = scale p m := by
    rw [← PadicComplex.coe_natCast p n, PadicComplex.norm_extends, norm_nat hn, he]
  have herr := integer_error j m hn he
  rw [hp', norm_nat hn, he, ← scale_add] at herr
  have hlead : ‖(m : ℂ_[p]) * n * j.D p‖ ≤ scale p (1 - loss p m + m) := by
    rw [norm_mul, norm_mul, hnc, scale_add]
    exact (mul_le_of_le_one_right (mul_nonneg (norm_nonneg (m : ℂ_[p])) (scale_pos p m).le)
      (j.nat_bound p)).trans
      (mul_le_mul_of_nonneg_right (coefficient m) (scale_pos p _).le)
  have hloss : 0 ≤ loss p m := by unfold loss; split <;> norm_num
  have h := transfer hpc hlead herr (by linarith)
  rw [show 1 - loss p m + (m : ℝ) - 1 = m - loss p m by ring] at h
  refine ⟨h.1, ?_⟩
  intro hnd hunit
  have hm : m ≠ 0 := fun h => hnd (h.symm ▸ dvd_zero p)
  have hm' : ‖(m : ℂ_[p])‖ = 1 := by
    rw [← PadicComplex.coe_natCast p m, PadicComplex.norm_extends, norm_nat hm,
      Nat.factorization_eq_zero_of_not_dvd hnd, Nat.cast_zero, scale_zero]
  rw [loss, ite_eq_right hnd] at h
  apply h.2 (by linarith)
  rw [norm_mul, norm_mul, hm', hnc, hunit, one_mul, mul_one, sub_self, zero_add]

-- --- Root jets --- --

variable {k c : ℕ} {z ε : PadicAlgCl p}

----------------------------------------------------------------
/-- The valuation of the polynomial derivative at either root. -/
def radius (k p : ℕ) : ℝ := ((disc k).factorization p : ℝ) / 2

----------------------------------------------------------------
/-- The derivative squared is the discriminant. -/
theorem derivative_norm (hk : 2 < k) (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z) :
    ‖2 * z - (k : PadicAlgCl p)‖ = scale p (radius k p) := by
  have he : (2 * z - (k : PadicAlgCl p)) ^ 2 = (disc k : PadicAlgCl p) := by
    rw [disc, Nat.cast_mul, Nat.cast_sub hk.le, Nat.cast_add, Nat.cast_ofNat]
    linear_combination 4 * hz
  have h := congrArg norm he
  rw [norm_pow, norm_nat (disc_pos hk).ne'] at h
  have hsq : scale p (radius k p) ^ 2 = scale p ((disc k).factorization p) := by
    rw [sq, ← scale_add, radius, add_halves]
  nlinarith only [h, hsq, norm_nonneg (2 * z - (k : PadicAlgCl p)), scale_pos p (radius k p)]

----------------------------------------------------------------
/-- Translating a root by either sign changes its derivative by an integral element. -/
theorem shift_error (j : Jet p) (hz : ‖z‖ = 1) (hε : ε = 1 ∨ ε = -1) :
    ‖j.D z - j.D (z - ε)‖ ≤ 1 := by
  have he : ‖ε‖ ≤ 1 := by rcases hε with rfl | rfl <;> simp
  have hi : ‖z - ε‖ ≤ 1 := by
    rw [sub_eq_add_neg]
    exact (PadicAlgCl.isNonarchimedean p _ _).trans (max_le hz.le (by rwa [norm_neg]))
  have h := add_le (j.add (z - ε) ε hi he) (j.sign_bound hε)
  rwa [sub_add_cancel, sub_add_cancel] at h

----------------------------------------------------------------
/-- Expanding both products in L² = cz keeps the error at the scale of c. -/
theorem root_error (j : Jet p) (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z)
    (hε : ε = 1 ∨ ε = -1) (hc : (c : PadicAlgCl p) = (k : PadicAlgCl p) - 2 * ε) :
    ‖((2 * z - (k : PadicAlgCl p) : PadicAlgCl p) : ℂ_[p]) * j.D (z - ε) -
      (z : ℂ_[p]) * j.D c‖ ≤ ‖(c : PadicAlgCl p)‖ := by
  have hu := root_unit hz
  have hc' := norm_nat_le (p := p) c
  have he : ‖ε‖ ≤ 1 := by rcases hε with rfl | rfl <;> simp
  have hi : ‖z - ε‖ ≤ 1 := by
    rw [sub_eq_add_neg]
    exact (PadicAlgCl.isNonarchimedean p _ _).trans (max_le hu.le (by rwa [norm_neg]))
  have ha := j.mul (z - ε) (z - ε) hi hi
  have hb := j.mul (c : PadicAlgCl p) z hc' hu.le
  rw [← norm_mul, contact_sq hz hε hc, norm_mul, hu, mul_one] at ha
  rw [hu, mul_one] at hb
  have hd := scalar_le (le_refl ‖(c : PadicAlgCl p)‖) (shift_error j hu hε)
  rw [mul_one] at hd
  have h := add_le (sub_le hb ha) hd
  have heq : 2 * z - (k : PadicAlgCl p) = 2 * (z - ε) - (c : PadicAlgCl p) := by
    rw [hc]
    ring
  rw [heq]
  simp only [PadicComplex.coe_eq, map_sub, map_mul, map_ofNat] at h ⊢
  convert h using 2
  ring

----------------------------------------------------------------
/-- The sharp form of (14) for any root and any sign. -/
theorem root_order (j : Jet p) (hk : 2 < k) (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z)
    (hε : ε = 1 ∨ ε = -1) (hc : (c : PadicAlgCl p) = (k : PadicAlgCl p) - 2 * ε)
    (hc₀ : c ≠ 0) {m : ℕ} (he : c.factorization p = m) :
    ‖j.D (z - ε)‖ ≤ scale p ((m : ℝ) - loss p m - radius k p) ∧
      (¬p ∣ m → ‖j.D p‖ = 1 → ‖j.D (z - ε)‖ = scale p ((m : ℝ) - 1 - radius k p)) := by
  have ha : ‖((2 * z - (k : PadicAlgCl p) : PadicAlgCl p) : ℂ_[p])‖ =
      scale p (radius k p) := by
    rw [PadicComplex.norm_extends, derivative_norm hk hz]
  have herr := root_error j hz hε hc
  rw [norm_nat hc₀, he] at herr
  have hnorm : ‖(z : ℂ_[p]) * j.D c‖ = ‖j.D c‖ := by
    rw [norm_mul, PadicComplex.norm_extends, root_unit hz, one_mul]
  obtain ⟨h₁, h₂⟩ := integer_order j hc₀ he
  have hloss : 0 ≤ loss p m := by unfold loss; split <;> norm_num
  have h := transfer ha (hnorm.le.trans h₁) herr (by linarith)
  refine ⟨h.1, ?_⟩
  intro hnd hunit
  rw [loss, ite_eq_right hnd] at h
  exact h.2 (by linarith) (hnorm.trans (h₂ hnd hunit))

end Brocard.Draft.ConditionalHeight.Traces
