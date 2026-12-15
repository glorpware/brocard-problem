import drafts.ShortBlockCertificates
import drafts.FactorialResidueTree

/-!
Claim W1.11, sharp prime cutoff. Three equal nonzero factorial
residues at distinct indices of span at most eight require a prime
at most 54767. That prime occurs already at span seven.

Uncompiled draft. This statement concerns every nonzero residue.
The separate least common multiple assertion is in the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

private theorem adjacent_start {p i : ℕ} (hp : p.Prime) (hi : i < p)
    (he : i.factorial ≡ (i + 1).factorial [MOD p]) : i = 0 := by
  have hd := dvd_block (g := 1) hp hi he
  have heq : block i 1 = i := by
    change (((i + 1) * 1 : ℕ) : ℤ) - 1 = _
    push_cast
    ring
  rw [heq, Int.natCast_dvd_natCast] at hd
  by_contra h
  exact hi.not_ge (Nat.le_of_dvd (by omega) hd)

private theorem Hit.bound {p i g h : ℕ} (e : Hit p i g h)
    (hp : p.Prime) (hp' : 2 < p) (hg : 2 ≤ g) (hh : 2 ≤ h)
    (hs : g + h ≤ 8) : p ≤ 54767 := by
  have hg' : g ≤ 6 := by omega
  interval_cases g
  · have hh' : h ≤ 6 := by omega
    interval_cases h
    · have hbound := Nat.le_of_dvd (by decide : 0 < 2) e.gaps22
      omega
    · have hbound := Nat.le_of_dvd (by decide : 0 < 11) e.gaps23
      omega
    · have hbound := Nat.le_of_dvd (by decide : 0 < 398) e.gaps24
      omega
    · have hbound := e.prime25 hp
      omega
    · have hbound := e.prime26 hp hp'
      omega
  · have hh' : h ≤ 5 := by omega
    interval_cases h
    · have hbound := Nat.le_of_dvd (by decide : 0 < 101) e.gaps32
      omega
    · have hbound := Nat.le_of_dvd (by decide : 0 < 1041) e.gaps33
      omega
    · have hbound := e.primes34 hp
      omega
    · have hbound := e.primes35 hp
      omega
  · have hh' : h ≤ 4 := by omega
    interval_cases h
    · have hbound := Nat.le_of_dvd (by decide : 0 < 398) e.gaps42
      omega
    · have hbound := e.primes43 hp
      omega
    · have hbound := e.primes44 hp hp'
      omega
  · have hh' : h ≤ 3 := by omega
    interval_cases h
    · have hbound := e.primes52 hp
      omega
    · have hbound := e.primes53 hp
      omega
  · have hh' : h ≤ 2 := by omega
    interval_cases h
    · have hbound := e.prime62 hp hp'
      omega

/-- The nonzero hypothesis refers to the last factorial and hence all three. -/
theorem prime_cutoff {p i j k : ℕ} (hp : p.Prime) (hij : i < j) (hjk : j < k)
    (hs : k ≤ i + 8) (hnz : ¬ p ∣ k.factorial)
    (he : i.factorial ≡ j.factorial [MOD p])
    (hf : j.factorial ≡ k.factorial [MOD p]) : p ≤ 54767 := by
  have hk : k < p := lt_of_not_ge (fun h => hnz (hp.dvd_factorial.mpr h))
  by_cases h : j = i + 1
  · subst j
    have hz := adjacent_start hp (by omega) he
    subst i
    have he' : 1 ≡ k.factorial [MOD p] := he.trans hf
    have hlow : 2 ≤ k.factorial := by
      exact Nat.factorial_le (show 2 ≤ k by omega)
    have hhigh : k.factorial ≤ 40320 := Nat.factorial_le (show k ≤ 8 by omega)
    have hd := (Nat.modEq_iff_dvd' (show 1 ≤ k.factorial by omega)).mp he'
    have hb := Nat.le_of_dvd (by omega : 0 < k.factorial - 1) hd
    omega
  by_cases h' : k = j + 1
  · subst k
    have hz := adjacent_start hp (by omega) hf
    omega
  obtain ⟨g, hg⟩ := Nat.exists_eq_add_of_le hij.le
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hjk.le
  subst k
  subst j
  have e : Hit p i g d := ⟨dvd_block hp (by omega) he, dvd_block hp (by omega) hf⟩
  exact e.bound hp (by omega) (by omega) (by omega) (by omega)

/-- Three explicit occurrences at the endpoint of the prime bound. -/
theorem cutoff_attained :
    Nat.Prime 54767 ∧ (25406 : ℕ).factorial % 54767 = 34844 ∧
      (25409 : ℕ).factorial % 54767 = 34844 ∧
      (25413 : ℕ).factorial % 54767 = 34844 := by
  have hi := segment_factorial (n := 25406) (depth := 15) 54767 (by decide)
  have hj := segment_factorial (n := 25409) (depth := 15) 54767 (by decide)
  have hk := segment_factorial (n := 25413) (depth := 15) 54767 (by decide)
  unfold Nat.ModEq at hi hj hk
  refine ⟨by norm_num, hi.symm.trans ?_, hj.symm.trans ?_, hk.symm.trans ?_⟩
  all_goals decide +kernel

end Brocard.Draft.ShortBlocks
