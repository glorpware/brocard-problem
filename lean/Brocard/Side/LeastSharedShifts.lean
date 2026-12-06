import Mathlib
import Brocard.Side.FactorialPairCutoff
import Brocard.Side.NoSeventhCubeDifference

/-!
Claim N2.9: among consecutive factorials (j+1)!, (j+2)! with j ≥ 1, j + 2 = a^k, a ≥ 2 and
k ≥ 2, the only nonzero p with |p| ≤ 11664 making both shifted values k-th powers are
−10044 and 11664, at 8! and 9!.
-/

namespace Brocard.RatioGap

private theorem no_eighteen {x y : ℤ} (h : y^2-x^2=18) : False := by
  have table : ∀ i j : ZMod 4, j^2-i^2 ≠ 18 := by decide
  have he := congrArg (fun z : ℤ => (z : ZMod 4)) h
  exact table x y (by simpa using he)

private theorem eighth_square_shifts {x y p : ℤ} (hp : |p| ≤ 11664)
    (hx : x^2=40320+p) (hy : y^2=362880+p) : p = -10044 ∨ p = 11664 := by
  have hpos := abs_le.mp hp
  have hx2 : |x|^2 = 40320+p := by rw [sq_abs, hx]
  have hy2 : |y|^2 = 362880+p := by rw [sq_abs, hy]
  have lo : 160 ≤ |x| := by
    by_contra! h
    have bound := pow_le_pow_left₀ (abs_nonneg x) (show |x| ≤ 159 by omega) 2
    norm_num at bound; omega
  have hi : |x| ≤ 230 := by
    by_contra! h
    have bound := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 231) (show 231 ≤ |x| by omega) 2
    norm_num at bound; omega
  have lo' : 580 ≤ |y| := by
    by_contra! h
    have bound := pow_le_pow_left₀ (abs_nonneg y) (show |y| ≤ 579 by omega) 2
    norm_num at bound; omega
  have hi' : |y| ≤ 620 := by
    by_contra! h
    have bound := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 621) (show 621 ≤ |y| by omega) 2
    norm_num at bound; omega
  let i : Fin 71 := ⟨(|x|-160).toNat, by omega⟩
  let j : Fin 41 := ⟨(|y|-580).toNat, by omega⟩
  have he : (i.val:ℤ)+160=|x| := by dsimp [i]; omega
  have he' : (j.val:ℤ)+580=|y| := by dsimp [j]; omega
  have table : ∀ (a : Fin 71) (b : Fin 41),
      ((b.val:ℤ)+580)^2-((a.val:ℤ)+160)^2=322560 →
      ((a.val:ℤ)+160)^2-40320 = -10044 ∨ ((a.val:ℤ)+160)^2-40320 = 11664 := by
    decide +kernel
  have hr := table i j
  rw [he,he',hx2,hy2] at hr
  exact (by simpa using hr (by ring) : p = -10044 ∨ p = 11664)

/-- Complete classification at the two smallest absolute successful shifts
    on adjacent factorials whose ratio is itself a power of the given degree. -/
theorem least_shared_shifts {j a d : ℕ} {x y p : ℤ} (hj : 1 ≤ j) (ha : 2 ≤ a)
    (hp : p ≠ 0) (hH : |p| ≤ 11664) (hr : a^(d+2)=j+2)
    (hf : x^(d+2)=(Nat.factorial (j+1) : ℤ)+p)
    (hg : y^(d+2)=(Nat.factorial (j+2) : ℤ)+p) :
    j=7 ∧ a=3 ∧ d=0 ∧ (p = -10044 ∨ p = 11664) := by
  have cut := factorial_pair_cutoff hj hp hr hf hg
  have hsq := pow_le_pow_left₀ (abs_nonneg p) hH 2
  have hj' : j < 12 := by
    by_contra! h
    have fac : (Nat.factorial 12 : ℤ) ≤ (Nat.factorial j : ℤ) := by
      exact_mod_cast Nat.factorial_le h
    norm_num [Nat.factorial] at fac hsq
    rw [sq_abs] at cut
    omega
  have ha' : a ≤ 3 := by
    by_contra! h
    have h1 := Nat.pow_le_pow_left (show 4 ≤ a by omega) 2
    have h2 := Nat.pow_le_pow_right (show 0 < a by omega) (show 2 ≤ d+2 by omega)
    norm_num at h1; omega
  have hd : d ≤ 1 := by
    by_contra! h
    have h1 := Nat.pow_le_pow_left ha 4
    have h2 := Nat.pow_le_pow_right (show 0 < a by omega) (show 4 ≤ d+2 by omega)
    norm_num at h1; omega
  interval_cases a <;> interval_cases d <;> norm_num at hr
  · have hj2 : j=2 := by omega
    subst j; norm_num [Nat.factorial] at hf hg
    exact (no_eighteen (x:=x) (y:=y) (by omega)).elim
  · have hj6 : j=6 := by omega
    subst j; norm_num [Nat.factorial] at hf hg
    exact (no_seventh_cube_difference x y (by omega)).elim
  · have hj7 : j=7 := by omega
    subst j; norm_num [Nat.factorial] at hf hg
    exact ⟨rfl,rfl,rfl,eighth_square_shifts hH hf hg⟩
  · omega

end Brocard.RatioGap
