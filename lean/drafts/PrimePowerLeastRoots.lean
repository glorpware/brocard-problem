import Brocard.Arithmetic.PrimePowerPartition
import Brocard.Arithmetic.ConsecutiveFactors
import drafts.LeastRootCompletion

/-!
Claim R3.105. For $q=p^e$ with $p$ prime and $e>0$, $r(q)=h(q)=q-1$ and $C(q)=q(q-1)$.
Among all prime powers including $1$, only $2$ is a positive consecutive product. A
factorial quarter that is a prime power rules out a solution at $n\ge4$.

# Exact least roots at prime-power moduli

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the user's no-compilation instruction remains in force.

For a prime p and a positive exponent e, the first positive root of
p^e dividing x(x+1) is p^e-1. Its height is also p^e-1. The zero
exponent is separate: at modulus one, the first root is one and its
height is two. The formulas give explicit completion and size bounds.

The existing prime-power partition theorem and consecutive coprimality
supply the argument. No conjectural hypothesis or search is used.
-/

set_option autoImplicit false

namespace Brocard.RootTransport.PrimePowerDraft

open Brocard.RootTransport.CompletionDraft

/-- The exceptional unit modulus has first positive root one. -/
theorem first_one : firstRoot 1 (by decide) = 1 := by
  have hp := (first_spec (by decide : 0 < (1 : ℕ))).1
  have hle := first_le (by decide : 0 < (1 : ℕ))
    (by decide : 0 < (1 : ℕ)) (by decide : 1 ∣ 1 * (1 + 1))
  omega

/-- The least-root height at modulus one is two, not zero. -/
theorem height_one : height 1 (by decide) = 2 := by
  have h := height_eq (by decide : 0 < (1 : ℕ))
  rw [first_one] at h
  simpa using h

private theorem two_le_prime_power {p e : ℕ} (hp : p.Prime) (he : 0 < e) :
    2 ≤ p ^ e := by
  have hpos : 0 < p ^ e := pow_pos hp.pos e
  have hd : p ∣ p ^ e := by
    simpa only [pow_one] using (pow_dvd_pow p (show 1 ≤ e by omega))
  exact hp.two_le.trans (Nat.le_of_dvd hpos hd)

/-- A prime-power block forces either x or x+1 to contain the entire block. -/
theorem first_prime_power {p e : ℕ} (hp : p.Prime) (he : 0 < e) :
    firstRoot (p ^ e) (pow_pos hp.pos e) = p ^ e - 1 := by
  have htwo := two_le_prime_power hp he
  have hpos : 0 < p ^ e := pow_pos hp.pos e
  have hle : firstRoot (p ^ e) hpos ≤ p ^ e - 1 := by
    apply first_le hpos (by omega : 0 < p ^ e - 1)
    rw [Nat.sub_add_cancel (by omega : 1 ≤ p ^ e)]
    exact dvd_mul_left _ _
  obtain ⟨hrpos, hrdiv⟩ := first_spec hpos
  rcases prime_power_partition hp (consecutive_coprime (firstRoot (p ^ e) hpos))
      hrdiv with hleft | hright
  · have := Nat.le_of_dvd hrpos hleft
    omega
  · have := Nat.le_of_dvd (Nat.succ_pos _) hright
    omega

/-- The height formula includes both odd and dyadic prime powers. -/
theorem height_prime_power {p e : ℕ} (hp : p.Prime) (he : 0 < e) :
    height (p ^ e) (pow_pos hp.pos e) = p ^ e - 1 := by
  have hpos : 0 < p ^ e := pow_pos hp.pos e
  have h := height_eq hpos
  rw [first_prime_power hp he,
    Nat.sub_add_cancel (by omega : 1 ≤ p ^ e),
    Nat.mul_comm (p ^ e - 1) (p ^ e)] at h
  exact Nat.mul_left_cancel hpos h

/-- The least consecutive-product multiple of a prime power is explicit. -/
theorem completion_prime_power {p e : ℕ} (hp : p.Prime) (he : 0 < e) :
    completion (p ^ e) (pow_pos hp.pos e) = p ^ e * (p ^ e - 1) := by
  rw [completion, height_prime_power hp he]

/-- The multipliers preserving a prime power's least root are exactly
the divisors of the predecessor of that prime power. -/
theorem first_scaled_prime_power_iff {p e a : ℕ} (hp : p.Prime)
    (he : 0 < e) (ha : 0 < a) :
    firstRoot (p ^ e * a) (Nat.mul_pos (pow_pos hp.pos e) ha) = p ^ e - 1 ↔
      a ∣ p ^ e - 1 := by
  simpa only [first_prime_power hp he, height_prime_power hp he] using
    plateau_iff (pow_pos hp.pos e) ha

/-- Every prime-power divisor gives an explicit lower bound for the least root. -/
theorem prime_power_sub_one_le_first {M p e : ℕ} (hM : 0 < M)
    (hp : p.Prime) (he : 0 < e) (hd : p ^ e ∣ M) :
    p ^ e - 1 ≤ firstRoot M hM := by
  have h := first_mono_of_dvd (pow_pos hp.pos e) hM hd
  simpa only [first_prime_power hp he] using h

/-- The same divisor gives a lower bound for every consecutive-product completion. -/
theorem prime_power_completion_le {M p e : ℕ} (hM : 0 < M)
    (hp : p.Prime) (he : 0 < e) (hd : p ^ e ∣ M) :
    p ^ e * (p ^ e - 1) ≤ completion M hM := by
  have h := completion_le_of_dvd (pow_pos hp.pos e) hM hd
  simpa only [completion_prime_power hp he] using h

/-- The only prime power that is a positive consecutive product is 2. -/
theorem prime_power_consecutive_iff {p e : ℕ} (hp : p.Prime) :
    (∃ x : ℕ, x * (x + 1) = p ^ e) ↔ p = 2 ∧ e = 1 := by
  constructor
  · intro hhit
    have he : 0 < e := by
      by_contra! hz
      have hezero : e = 0 := by omega
      subst e
      have hone : ∃ x : ℕ, x * (x + 1) = 1 := by
        simpa only [pow_zero] using hhit
      have hh := (hit_iff_height_one (by decide : 0 < (1 : ℕ))).mp hone
      have hb := height_one
      omega
    have hh := (hit_iff_height_one (pow_pos hp.pos e)).mp hhit
    rw [height_prime_power hp he] at hh
    have htwo : p ^ e = 2 := by
      have hpos : 0 < p ^ e := pow_pos hp.pos e
      omega
    have heone : e = 1 := by
      by_contra hne
      have hlt : p ^ 1 < p ^ e :=
        (Nat.pow_lt_pow_iff_right hp.one_lt).mpr (by omega : 1 < e)
      simp only [pow_one] at hlt
      have hpmin := hp.two_le
      omega
    refine ⟨?_, heone⟩
    simpa only [heone, pow_one] using htwo
  · rintro ⟨rfl, rfl⟩
    exact ⟨1, by norm_num⟩

/-- A prime-power block that is too large excludes an exact consecutive product. -/
theorem exclude_from_prime_power_block {M p e : ℕ} (hM : 0 < M)
    (hp : p.Prime) (he : 0 < e) (hd : p ^ e ∣ M)
    (hsize : M < p ^ e * (p ^ e - 1)) :
    ¬ ∃ x : ℕ, x * (x + 1) = M := by
  intro hhit
  have hle := prime_power_completion_le hM hp he hd
  rw [(completion_eq_self_iff hM).mpr hhit] at hle
  omega

/-- A factorial quarter supported on a single prime cannot be a Brown solution. -/
theorem no_solution_with_prime_power_quarter {n m p e : ℕ} (hn : 4 ≤ n)
    (hp : p.Prime) (hfactorial : n.factorial = 4 * p ^ e) :
    ¬ IsSolution n m := by
  intro hsol
  obtain ⟨a, ha, _⟩ := (solution_iff_consecutive (by omega : 2 ≤ n)).mp hsol
  have hquarter : a * (a + 1) = p ^ e := by omega
  obtain ⟨hp2, he1⟩ := (prime_power_consecutive_iff hp).mp ⟨a, hquarter⟩
  rw [hp2, he1] at hfactorial
  norm_num at hfactorial
  have h24 : 24 ≤ n.factorial := by
    simpa [Nat.factorial] using (Nat.factorial_le hn)
  omega

end Brocard.RootTransport.PrimePowerDraft
