import Mathlib
import Brocard.Variants.NormalizedPrimeSupport

/-!
Claim I4.1: a coprime split of n!/4 whose difference is at most n has difference 1.
-/

namespace Brocard.PrimePartition

/-- The difference of coprime factors is coprime to their product. -/
theorem gap_coprime {u v : ℕ} (huv : u ≤ v) (hc : u.Coprime v) :
    (u*v).Coprime (v-u) := by
  apply Nat.coprime_mul_iff_left.mpr
  exact ⟨(Nat.coprime_sub_self_right huv).mpr hc, (Nat.coprime_self_sub_right huv).mpr hc.symm⟩

/-- Every small positive coprime-split gap must be one. -/
theorem rough_plateau {n u v : ℕ} (hn : 4 ≤ n) (hs : n.factorial = 4*(u*v))
    (huv : u < v) (hc : u.Coprime v) (hg : v-u ≤ n) : v-u = 1 := by
  by_contra hn1
  let p := (v-u).minFac
  have hp : p.Prime := Nat.minFac_prime hn1
  have hp' : p ∣ v-u := Nat.minFac_dvd _
  have hpn : p ≤ n := (Nat.minFac_le (by omega : 0 < v-u)).trans hg
  have hpf : p ∣ n.factorial := Nat.dvd_factorial hp.pos hpn
  have mem : p ∈ n.factorial.primeFactors :=
    (Nat.mem_primeFactors_of_ne_zero (Nat.factorial_ne_zero n)).mpr ⟨hp,hpf⟩
  rw [← Brocard.KnownBounds.normalized_prime_support hn hs] at mem
  have hpuv := Nat.dvd_of_mem_primeFactors mem
  have hcop := gap_coprime huv.le hc
  have hdiv : p ∣ 1 := hcop ▸ Nat.dvd_gcd hpuv hp'
  exact hp.not_dvd_one hdiv

end Brocard.PrimePartition
