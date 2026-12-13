import Mathlib

/-!
Claim A5. Canonical squarefree kernel and square coefficient of n!.
The lemmas for arbitrary positive integers also describe how the
kernel changes on multiplying by another factor.
-/

namespace Brocard.Kernel

open Finset

variable {m n d e u v p : ℕ}

theorem exists_decomposition (hn : n ≠ 0) : ∃ d u : ℕ, Squarefree d ∧ n = d*u^2 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hs : Squarefree n
    · exact ⟨n,1,hs,by simp⟩
    rw [Nat.squarefree_iff_prime_squarefree] at hs
    push_neg at hs
    obtain ⟨p,hp,q,hq⟩ := hs
    have hq0 : q ≠ 0 := by intro h; simp [hq,h] at hn
    have hlt : q < n := by
      rw [hq]
      exact lt_mul_of_one_lt_left (Nat.pos_of_ne_zero hq0)
        (one_lt_mul_of_lt_of_le hp.one_lt hp.one_le)
    obtain ⟨d,u,hd,hu⟩ := ih q hlt hq0
    exact ⟨d,p*u,hd,by rw [hq,hu]; ring⟩

theorem valuation_mod_two (hd : Squarefree d) (hu : u ≠ 0) (p : ℕ) :
    (d*u^2).factorization p % 2 = d.factorization p := by
  rw [Nat.factorization_mul hd.ne_zero (pow_ne_zero _ hu), Finsupp.add_apply,
    Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]
  have hv := hd.natFactorization_le_one p
  omega

theorem unique_decomposition (hd : Squarefree d) (he : Squarefree e)
    (hu : u ≠ 0) (hv : v ≠ 0) (h : d*u^2 = e*v^2) : d = e ∧ u = v := by
  have hde : d = e := by
    apply Nat.eq_of_factorization_eq hd.ne_zero he.ne_zero
    intro p
    rw [← valuation_mod_two hd hu, h, valuation_mod_two he hv]
  subst e
  exact ⟨rfl,Nat.pow_left_injective (by decide : (2 : ℕ) ≠ 0) (mul_left_cancel₀ hd.ne_zero h)⟩

/-- The decomposition at zero is set separately. All uniqueness and
factorization statements require positive input. -/
noncomputable def factors (n : ℕ) : ℕ × ℕ :=
  if h : n ≠ 0 then
    ((exists_decomposition h).choose, (exists_decomposition h).choose_spec.choose)
  else (0,0)

noncomputable def sf (n : ℕ) := (factors n).1

noncomputable def coeff (n : ℕ) := (factors n).2

theorem decomposition (hn : n ≠ 0) :
    Squarefree (sf n) ∧ n = sf n * coeff n ^ 2 ∧ coeff n ≠ 0 := by
  have h : Squarefree (sf n) ∧ n = sf n * coeff n ^ 2 := by
    unfold sf coeff factors
    rw [dif_pos hn]
    exact (exists_decomposition hn).choose_spec.choose_spec
  refine ⟨h.1,h.2,?_⟩
  intro he
  apply hn
  simpa only [he,zero_pow (by decide : 2 ≠ 0), Nat.mul_zero] using h.2

theorem sf_eq (hd : Squarefree d) (hu : u ≠ 0) : sf (d*u^2) = d := by
  obtain ⟨hs,h,hc⟩ := decomposition (mul_ne_zero hd.ne_zero (pow_ne_zero 2 hu))
  exact (unique_decomposition hs hd hc hu h.symm).1

theorem sf_val (hn : n ≠ 0) (p : ℕ) : (sf n).factorization p = n.factorization p % 2 := by
  obtain ⟨hd,h,hu⟩ := decomposition hn
  exact (valuation_mod_two hd hu p).symm.trans (congrArg (fun a : ℕ => a.factorization p % 2) h.symm)

theorem sf_dvd_of_square (hn : n ≠ 0) (hm : m ≠ 0) (h : IsSquare (m*n)) :
    sf n ∣ m := by
  obtain ⟨y,hy⟩ := h
  have hy0 : y ≠ 0 := by
    intro h
    exact mul_ne_zero hm hn (by simpa [h] using hy)
  rw [← sq] at hy
  apply (Nat.factorization_le_iff_dvd (decomposition hn).1.ne_zero hm).mp
  intro p
  have he := congrArg (fun a : ℕ => a.factorization p) hy
  simp only [Nat.factorization_mul hm hn, Finsupp.add_apply, Nat.factorization_pow,
    Finsupp.smul_apply,smul_eq_mul] at he
  rw [sf_val hn]
  omega

theorem sf_dvd (hn : n ≠ 0) : sf n ∣ n :=
  ⟨_,(decomposition hn).2.1⟩

theorem sf_square_mul (hn : n ≠ 0) (hu : u ≠ 0) :
    sf (n * u^2) = sf n := by
  obtain ⟨hd,h,hc⟩ := decomposition hn
  calc
    _ = sf (sf n * (coeff n * u)^2) := by
      rw [mul_pow, ← mul_assoc, ← h]
    _ = _ := sf_eq hd (mul_ne_zero hc hu)

theorem sf_mul (hn : n ≠ 0) (hm : m ≠ 0) :
    sf (n*m) = sf (sf n*m) := by
  calc
    _ = sf (sf n*m*coeff n^2) := by
      rw [mul_right_comm, ← (decomposition hn).2.1]
    _ = _ := sf_square_mul (mul_ne_zero (decomposition hn).1.ne_zero hm)
      (decomposition hn).2.2

theorem sf_factorial_succ (n : ℕ) :
    sf (n+1).factorial = sf (sf n.factorial * (n+1)) := by
  rw [Nat.factorial_succ,mul_comm]
  exact sf_mul (Nat.factorial_ne_zero _) (Nat.succ_ne_zero _)

theorem sf_product (hn : n ≠ 0) :
    sf n = ∏ p ∈ n.primeFactors with Odd (n.factorization p), p := by
  have he : (sf n).primeFactors = n.primeFactors.filter fun p => Odd (n.factorization p) := by
    ext p
    rw [mem_filter,Nat.mem_primeFactors,Nat.mem_primeFactors,Nat.odd_iff]
    constructor
    · rintro ⟨hp,hd,_⟩
      have ho := Nat.factorization_eq_one_of_squarefree (decomposition hn).1 hp hd
      rw [sf_val hn] at ho
      exact ⟨⟨hp,hd.trans (sf_dvd hn),hn⟩,ho⟩
    · rintro ⟨⟨hp,_,_⟩,ho⟩
      rw [← sf_val hn] at ho
      exact ⟨hp,Nat.dvd_of_factorization_pos (by omega),(decomposition hn).1.ne_zero⟩
  rw [← he,Nat.prod_primeFactors_of_squarefree (decomposition hn).1]

/-- The unique squarefree part, including at 0! and 1!. -/
theorem factorial_kernel (n : ℕ) :
    (Squarefree (sf n.factorial) ∧ n.factorial = sf n.factorial * coeff n.factorial^2 ∧
      coeff n.factorial ≠ 0) ∧
    (sf n.factorial = ∏ p ∈ n.factorial.primeFactors with Odd (n.factorial.factorization p), p) ∧
    ∀ d u : ℕ, Squarefree d → n.factorial = d*u^2 →
      d = sf n.factorial ∧ u = coeff n.factorial := by
  have hn := Nat.factorial_ne_zero n
  have h := decomposition hn
  refine ⟨h,sf_product hn,?_⟩
  intro d u hd he
  have hu : u ≠ 0 := by intro hh; simp [he,hh] at hn
  exact unique_decomposition hd h.1 hu h.2.2 (he.symm.trans h.2.1)

end Brocard.Kernel
