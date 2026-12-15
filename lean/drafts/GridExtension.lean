import drafts.ExtendToeplitz

/-!
Claim C10.57. A positive matrix of the prescribed size satisfying
the lag constraints gives a positive sequence with the same constraints
at every nonzero lag.

Uncompiled draft. Takes positive semidefiniteness from the row test and
extends test 1 to all positive lags at step 1/128.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Matrix

/-- The last tested lag is 13283. The next lag satisfies the bound by size alone. -/
theorem extend_grid_certificate (m : ℕ) (hm : m + 1 = 13284)
    (P : ℝ) (hP : 0 < P) (z : ℕ → ℝ)
    (h0 : z 0 = (3243 / 4000 * 128 - 1) * P)
    (hz : ∀ k : ℕ, 0 < k → k ≤ m → 128 * |P + z k| ≤ k * P)
    (hD : (Matrix.of fun i j : Fin (m + 1) => z (Nat.dist i.val j.val) / P).PosSemidef) :
    ∃ r : ℕ → ℝ, r 0 = 3243 / 4000 / (1 / 128) - 1 ∧
      (∀ k : ℕ, 0 < k → |1 + r k| ≤ k * (1 / 128)) ∧
      ∀ n (p : Fin n → ℕ),
        (Matrix.of fun i j => r (Nat.dist (p i) (p j))).PosSemidef := by
  obtain ⟨r, hmatch, hbound, hp⟩ :=
    extend_toeplitz (m := m) (fun k => z k / P) (fun _ _ => rfl) hD
  have hdiag : z 0 / P = 3243 / 4000 / (1 / 128) - 1 := by
    rw [h0, mul_div_cancel_right₀ _ hP.ne']
    norm_num
  refine ⟨r, (hmatch _ (Nat.zero_le _)).trans hdiag, ?_, hp⟩
  intro k hk
  by_cases hkm : k ≤ m
  · rw [hmatch k hkm]
    have he : 1 + z k / P = (P + z k) / P := by rw [add_div, div_self hP.ne']
    rw [he, abs_div, abs_of_pos hP, div_le_iff₀ hP]
    nlinarith only [hz k hk hkm]
  · have ht : (13284 : ℝ) ≤ k := by exact_mod_cast (show 13284 ≤ k by omega)
    have h := hbound k
    rw [hdiag] at h
    refine (abs_add_le _ _).trans ?_
    rw [abs_one]
    linarith only [h, ht]

end Brocard.Draft.Kernel
