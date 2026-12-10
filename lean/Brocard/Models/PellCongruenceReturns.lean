import Mathlib

/-!
Claim R4.12. Pell powers produce arbitrarily large neighboring factors whose
product is the original product times a coprime square, preserving both
factor residues modulo any prescribed positive modulus.
-/

namespace Brocard.PellReturns

private def action {d : ℤ} (u : Pell.Solution₁ d) (q : ℕ) :
    Equiv.Perm (ZMod q × ZMod q) where
  toFun p := (u.x * p.1 + d * u.y * p.2, u.y * p.1 + u.x * p.2)
  invFun p := (u.x * p.1 - d * u.y * p.2, -u.y * p.1 + u.x * p.2)
  left_inv p := by
    have norm := congrArg (fun z : ℤ => (z : ZMod q)) u.prop
    push_cast at norm
    apply Prod.ext
    · dsimp; linear_combination p.1 * norm
    · dsimp; linear_combination p.2 * norm
  right_inv p := by
    have norm := congrArg (fun z : ℤ => (z : ZMod q)) u.prop
    push_cast at norm
    apply Prod.ext
    · dsimp; linear_combination p.1 * norm
    · dsimp; linear_combination p.2 * norm

private theorem powers_mod {d : ℤ} (u : Pell.Solution₁ d) (q k : ℕ) :
    (((u^k).x : ZMod q), ((u^k).y : ZMod q)) = (action u q ^ k) (1, 0) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ' (action u q), Equiv.Perm.mul_apply, ← ih, pow_succ' u]
    simp [action, Pell.Solution₁.x_mul, Pell.Solution₁.y_mul, mul_assoc, add_comm, mul_comm]

private theorem powers_grow {d : ℤ} (u : Pell.Solution₁ d) (hd : 0 < d)
    (hx : 1 < u.x) (hy : 0 < u.y) (k : ℕ) :
    (k : ℤ) < (u^k).x ∧ (k : ℤ) ≤ (u^k).y := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ' u, Pell.Solution₁.x_mul, Pell.Solution₁.y_mul]
    push_cast
    obtain ⟨h₁,h₂⟩ := ih
    have hyk : 0 ≤ (u^k).y := by omega
    have hxk : 1 ≤ (u^k).x := by omega
    constructor
    · nlinarith [mul_nonneg (show 0 ≤ u.x-2 by omega) (show 0 ≤ (u^k).x by omega),
        mul_nonneg (mul_nonneg hd.le hy.le) hyk]
    · nlinarith [mul_nonneg (show 0 ≤ u.y-1 by omega) (show 0 ≤ (u^k).x by omega),
        mul_nonneg (show 0 ≤ u.x-1 by omega) hyk]

/-- Every positive Pell unit returns modulo q with both coordinates above any bound. -/
theorem large_return {d : ℤ} (u : Pell.Solution₁ d) (hd : 0 < d)
    (hx : 1 < u.x) (hy : 0 < u.y) (q B : ℕ) [NeZero q] :
    ∃ v : Pell.Solution₁ d, (B : ℤ) < v.x ∧ (B : ℤ) < v.y ∧
      (v.x : ZMod q) = (u.x : ZMod q) ∧ (v.y : ZMod q) = (u.y : ZMod q) := by
  let f := action u q
  let k := orderOf f * (B+1) + 1
  have hp : f^k = f := by simp [k, pow_succ, pow_mul, pow_orderOf_eq_one]
  have hpos := orderOf_pos f
  have hk : B < k := by
    dsimp [k]; nlinarith [Nat.mul_le_mul_right (B+1) (show 1 ≤ orderOf f by omega)]
  have he := powers_mod u q k
  change _ = (f^k) _ at he
  rw [hp] at he
  have hg := powers_grow u hd hx hy k
  refine ⟨u^k, by omega, by omega, ?_, ?_⟩
  · simpa [f, action] using congrArg Prod.fst he
  · simpa [f, action] using congrArg Prod.snd he


/-- From any neighboring pair of product N times a coprime square, arbitrarily
large pairs return to the same residues modulo M and N with coprime square
cofactor. Taking the initial square multiplier to be one gives R4.12. -/
theorem neighbor_returns {a N t₀ M : ℕ} (ha : 0 < a) (hN : 0 < N)
    (ht : 0 < t₀) (hM : 0 < M) (he : a * (a+1) = N * t₀^2)
    (hc : t₀.Coprime N) (B : ℕ) :
    ∃ r t : ℕ, B < r ∧ a < r ∧ 1 < t ∧ r ≡ a [MOD M] ∧ r ≡ a [MOD N] ∧
      t ≡ t₀ [MOD N] ∧ t.Coprime N ∧ r*(r+1) = N*t^2 := by
  let d : ℤ := 4 * (N : ℤ)
  have he' : (a : ℤ) * (a+1) = N * (t₀ : ℤ)^2 := by exact_mod_cast he
  let u : Pell.Solution₁ d := Pell.Solution₁.mk (2*a+1) t₀ (by dsimp [d]; linear_combination 4 * he')
  let q := 2 * (N*M)
  haveI : NeZero q := ⟨by dsimp [q]; positivity⟩
  obtain ⟨v, hX, hY, hx, hy⟩ := large_return u (by dsimp [d]; positivity)
    (by change 1 < 2*(a : ℤ)+1; omega) (by change 0 < (t₀ : ℤ); exact_mod_cast ht) q (2*(B+a+1)+1)
  let X := v.x.toNat
  let t := v.y.toNat
  have hX' : (X : ℤ) = v.x := Int.toNat_of_nonneg (by omega)
  have ht' : (t : ℤ) = v.y := Int.toNat_of_nonneg (by omega)
  have hxmod : 2*a+1 ≡ X [MOD q] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    change (v.x : ZMod q) = ((2*(a : ℤ)+1 : ℤ) : ZMod q) at hx
    rw [← hX'] at hx
    push_cast at hx ⊢
    exact hx.symm
  have hymod : t ≡ t₀ [MOD q] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    change (v.y : ZMod q) = ((t₀ : ℤ) : ZMod q) at hy
    simpa [← ht'] using hy
  obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd' (by omega : 2*a+1 ≤ X)).mp hxmod
  let r := a + (N*M)*k
  have hrX : X = 2*r+1 := by
    dsimp [q] at hk
    dsimp [r]; rw [Nat.mul_assoc] at hk
    omega
  have hrmod : r ≡ a [MOD N*M] := by simp [r, Nat.ModEq, Nat.add_mod]
  have tmod := hymod.of_dvd (show N ∣ q by dsimp [q]; exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _)
  refine ⟨r,t, by omega, by omega, by omega,
    hrmod.of_dvd (dvd_mul_left _ _), hrmod.of_dvd (dvd_mul_right _ _), tmod,
    tmod.gcd_eq.trans hc, ?_⟩
  have hnorm := v.prop_x
  rw [← hX', ← ht', hrX] at hnorm
  push_cast at hnorm
  dsimp [d] at hnorm
  exact_mod_cast (show (r : ℤ)*(r+1) = N*(t : ℤ)^2 by nlinarith only [hnorm])

private theorem internal_gcd {u v N t p : ℕ} (hu : 0 < u) (hv : 0 < v)
    (hN : 0 < N) (ht : 0 < t) (he : u*v = N*t^2) (hc : t.Coprime N)
    (hp : p.Prime) (hd : p ∣ N) :
    (u.gcd N).factorization p = u.factorization p := by
  have hpt : ¬ p ∣ t := fun h => hp.not_dvd_one (hc.gcd_eq_one ▸ Nat.dvd_gcd h hd)
  have he' := congrArg (fun m : ℕ => m.factorization p) he
  simp only [Nat.factorization_mul hu.ne' hv.ne', Nat.factorization_mul hN.ne' (pow_ne_zero 2 ht.ne'),
    Finsupp.add_apply, Nat.factorization_pow, Finsupp.smul_apply, Nat.factorization_eq_zero_of_not_dvd hpt,
    smul_zero, add_zero] at he'
  rw [Nat.factorization_gcd hu.ne' hN.ne']
  change min _ _ = _
  exact min_eq_left (by omega)

/-- For any starting neighboring factors of N times a coprime square and any
positive modulus, there are arbitrarily large returns with the same residues
and the exact same prime valuations on each side at every prime of N. -/
theorem valuation_returns {a N t₀ M : ℕ} (ha : 0 < a) (hN : 0 < N)
    (ht : 0 < t₀) (hM : 0 < M) (he : a * (a+1) = N * t₀^2)
    (hc : t₀.Coprime N) (B : ℕ) :
    ∃ r t : ℕ, B < r ∧ a < r ∧ 1 < t ∧ r ≡ a [MOD M] ∧ r ≡ a [MOD N] ∧
      t.Coprime N ∧ r*(r+1) = N*t^2 ∧ ∀ p : ℕ, p.Prime → p ∣ N →
        r.factorization p = a.factorization p ∧
        (r+1).factorization p = (a+1).factorization p := by
  obtain ⟨r,t,hB,har,ht',h₁,h₂,_,hcop,hr⟩ := neighbor_returns ha hN ht hM he hc B
  refine ⟨r,t,hB,har,ht',h₁,h₂,hcop,hr,?_⟩
  intro p hp hd
  have upper := (h₂.add_right 1).gcd_eq
  constructor
  · rw [← internal_gcd (ha.trans har) (Nat.succ_pos r) hN (by omega) hr hcop hp hd,
      h₂.gcd_eq, internal_gcd ha (Nat.succ_pos a) hN ht he hc hp hd]
  · have hr' : (r+1)*r=N*t^2 := by rw [Nat.mul_comm, hr]
    have ha' : (a+1)*a=N*t₀^2 := by rw [Nat.mul_comm, he]
    rw [← internal_gcd (Nat.succ_pos r) (ha.trans har) hN (by omega) hr' hcop hp hd,
      upper, internal_gcd (Nat.succ_pos a) ha hN ht ha' hc hp hd]

/-- At ten the factorial successor is nonsquare, although a dilated pair
has the return property at every fixed modulus. -/
theorem ten_counterexample (M B : ℕ) (hM : 0 < M) :
    ¬IsSquare (Nat.factorial 10 + 1) ∧
    ∃ r t : ℕ, B < r ∧ 4096575 < r ∧ 1 < t ∧ r ≡ 4096575 [MOD M] ∧
      r ≡ 4096575 [MOD Nat.factorial 10 / 4] ∧ t.Coprime (Nat.factorial 10 / 4) ∧
      r*(r+1) = (Nat.factorial 10 / 4)*t^2 ∧ ∀ p : ℕ, p.Prime → p ∣ Nat.factorial 10 / 4 →
        r.factorization p = Nat.factorization 4096575 p ∧
        (r+1).factorization p = Nat.factorization 4096576 p := by
  constructor
  · intro ⟨x, hx⟩
    change 3628801 = x*x at hx
    by_cases h : x ≤ 1904
    · have := Nat.mul_self_le_mul_self h
      omega
    · have := Nat.mul_self_le_mul_self (show 1905 ≤ x by omega)
      omega
  · exact valuation_returns (a := 4096575) (N := Nat.factorial 10 / 4) (t₀ := 4301)
      (by decide) (by decide) (by decide) hM (by decide) (by decide) B

end Brocard.PellReturns
