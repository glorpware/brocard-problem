import Brocard.Problem.BoundedClassification
import Brocard.Problem.ModularInterval
import Lean.Elab.Term

/-! Claim P4. A kernel-checked classification through 100000. Each excluded
index carries a single certificate that its factorial successor is a nonzero
negative square modulo a prime congruent to three modulo four. -/

namespace Brocard

private def witnessPrimes : List ℕ :=
  [100003, 100019, 100043, 100103, 100151, 100183, 100207, 100267, 100271,
   100279, 100291, 100343, 100363, 100379, 100391, 100403, 100411]

private def commonModulus : ℕ :=
  10418576508767962443864875307613882032201256116467127577105756636418590695674250116987

private def witnessPrime (i : ℕ) : ℕ := witnessPrimes.getD i 100003

private theorem witness_primes_valid : ∀ i : Fin 32,
    witnessPrime i ∣ commonModulus ∧ (witnessPrime i).Prime ∧ witnessPrime i % 4 = 3 := by
  intro i
  rcases i with ⟨i, hi⟩
  interval_cases i <;> norm_num [witnessPrime, witnessPrimes, commonModulus, List.getD]

private abbrev knownIndex (n : ℕ) : Prop := n = 4 ∨ n = 5 ∨ n = 7

/-- The low five bits select a prime; the upper bits store its nonzero witness. -/
private def checkIndex (n f word : ℕ) : Bool :=
  let p := witnessPrime (word % 32)
  let w := word / 32
  decide (knownIndex n ∨ w % p ≠ 0 ∧ (f + 1 + w * w) % p = 0)

private theorem checkIndex_sound {n m f word : ℕ} (hf : n.factorial % commonModulus = f)
    (hc : checkIndex n f word = true) (hs : IsSolution n m) : knownIndex n := by
  unfold checkIndex at hc
  simp only [decide_eq_true_eq] at hc
  rcases hc with hk | ⟨hw, hcert⟩
  · exact hk
  · obtain ⟨hpM, hp, hp4⟩ := witness_primes_valid ⟨word % 32, Nat.mod_lt _ (by decide)⟩
    exact (modular_negative_square_excludes hf hpM hp hp4 hw hcert hs).elim

private abbrev wordBase : ℕ := 2097152
private abbrev blockSize : ℕ := 100

/-- A block also certifies the residue used to begin the following block. -/
private def checkBlock : ℕ → ℕ → ℕ → ℕ → ℕ → Bool
  | 0, _, f, _, last => f == last
  | len + 1, start, f, bits, last =>
    checkIndex start f (bits % wordBase) &&
      checkBlock len (start + 1) ((start + 1) * f % commonModulus) (bits / wordBase) last

private theorem checkBlock_sound (len start f bits last : ℕ)
    (hf : start.factorial % commonModulus = f) (hc : checkBlock len start f bits last = true) :
    (start + len).factorial % commonModulus = last ∧
      ∀ n m, start ≤ n → n < start + len → IsSolution n m → knownIndex n := by
  induction len generalizing start f bits with
  | zero =>
    have he : f = last := by simpa [checkBlock] using hc
    exact ⟨by simpa using hf.trans he, by intro n m hlo hhi _; omega⟩
  | succ len ih =>
    obtain ⟨hfirst, hrest⟩ := Bool.and_eq_true_iff.mp hc
    have hnext : (start + 1).factorial % commonModulus = (start + 1) * f % commonModulus := by
      rw [Nat.factorial_succ, ← hf, Nat.mul_mod_mod]
    obtain ⟨hend, hinside⟩ := ih (start + 1) _ (bits / wordBase) hnext hrest
    refine ⟨?_, ?_⟩
    · rwa [show start + len.succ = start + 1 + len by omega]
    · intro n m hlo hhi hs
      by_cases he : n = start
      · subst n
        exact checkIndex_sound hf hfirst hs
      · exact hinside n m (by omega) (by omega) hs

private def checkRun : List (ℕ × ℕ) → ℕ → ℕ → Bool
  | [], _, _ => true
  | (bits, last) :: rest, start, f =>
    checkBlock blockSize start f bits last && checkRun rest (start + blockSize) last

private def finalResidue : List (ℕ × ℕ) → ℕ → ℕ
  | [], f => f
  | (_, last) :: rest, _ => finalResidue rest last

private theorem checkRun_sound (blocks : List (ℕ × ℕ)) (start f : ℕ)
    (hf : start.factorial % commonModulus = f) (hc : checkRun blocks start f = true) :
    (start + blockSize * blocks.length).factorial % commonModulus = finalResidue blocks f ∧
      ∀ n m, start ≤ n → n < start + blockSize * blocks.length → IsSolution n m → knownIndex n := by
  induction blocks generalizing start f with
  | nil => exact ⟨by simpa [finalResidue] using hf, by simp [List.length_nil]; omega⟩
  | cons block rest ih =>
    rcases block with ⟨bits, last⟩
    obtain ⟨hblock, hrest⟩ := Bool.and_eq_true_iff.mp hc
    obtain ⟨hend, hinside⟩ := checkBlock_sound blockSize start f bits last hf hblock
    obtain ⟨hfinish, hremaining⟩ := ih (start + blockSize) last hend hrest
    have hlength : start + blockSize * ((bits,last) :: rest).length =
        start + blockSize + blockSize * rest.length := by
      simp only [List.length_cons, Nat.mul_succ]
      omega
    refine ⟨?_, ?_⟩
    · rw [hlength]
      exact hfinish
    · intro n m hlo hhi hs
      rw [hlength] at hhi
      by_cases hnear : n < start + blockSize
      · exact hinside n m hlo hnear hs
      · exact hremaining n m (by omega) hhi hs

private abbrev Batch := List (ℕ × ℕ)

private def checkBatches : List Batch → ℕ → ℕ → Bool
  | [], _, _ => true
  | batch :: rest, start, f =>
    checkRun batch start f &&
      checkBatches rest (start + blockSize * batch.length) (finalResidue batch f)

private theorem checkBatches_sound (batches : List Batch) (start f : ℕ)
    (hf : start.factorial % commonModulus = f) (hc : checkBatches batches start f = true)
    {n m : ℕ} (hlo : start ≤ n) (hhi : n < start + blockSize * (batches.map List.length).sum)
    (hs : IsSolution n m) : knownIndex n := by
  induction batches generalizing start f with
  | nil => simp at hhi; omega
  | cons batch rest ih =>
    obtain ⟨hbatch, hrest⟩ := Bool.and_eq_true_iff.mp hc
    obtain ⟨hend, hinside⟩ := checkRun_sound batch start f hf hbatch
    by_cases hnear : n < start + blockSize * batch.length
    · exact hinside n m hlo hnear hs
    · apply ih _ _ hend hrest (by omega)
      simp only [List.map_cons, List.sum_cons, Nat.mul_add] at hhi
      omega

/-- Compute proposed witnesses outside the trusted proof. The table is indexed
by factorial residue, and zero denotes the absence of a nonzero witness. -/
private def proposeRoots (p : Nat) : Array Nat := Id.run do
  let mut table := Array.replicate p 0
  for w in [1:p / 2 + 1] do
    table := table.set! (p - 1 - (w * w % p)) w
  return table

open Lean Elab Term in
elab "brocard_modular_blocks%" count:num : term => do
  let primes := witnessPrimes.toArray
  let tables := primes.map proposeRoots
  let mut f := 1
  let mut blocks : Array (Nat × Nat) := #[]
  let mut batches : Array Batch := #[]
  for i in [:count.getNat] do
    let mut packed := 0
    let mut place := 1
    for j in [:blockSize] do
      let n := 1 + i * blockSize + j
      let mut word := 0
      if n != 4 && n != 5 && n != 7 then
        for idx in [:primes.size] do
          let p := primes.getD idx 100003
          let w := (tables.getD idx #[]).getD (f % p) 0
          if w != 0 then do
            word := 32 * w + idx
            break
        if word == 0 then throwError "no witness for index {n}"
      packed := packed + place * word
      place := place * wordBase
      f := (n + 1) * f % commonModulus
    blocks := blocks.push (packed, f)
    if (i + 1) % 10 == 0 then
      batches := batches.push blocks.toList
      blocks := #[]
  if !blocks.isEmpty then batches := batches.push blocks.toList
  return toExpr batches.toList

set_option maxRecDepth 100000 in
private def certifiedBatches : List Batch := brocard_modular_blocks% 1000

private theorem checkBatch_cons {batch : Batch} {rest : List Batch} {start f : ℕ}
    (h : checkRun batch start f = true)
    (hs : checkBatches rest (start + blockSize * batch.length) (finalResidue batch f) = true) :
    checkBatches (batch :: rest) start f = true :=
  Bool.and_eq_true_iff.mpr ⟨h, hs⟩

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem checked_run : checkBatches certifiedBatches 1 1 = true := by
  iterate 100
    refine checkBatch_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem checked_count : (certifiedBatches.map List.length).sum = 1000 := by decide +kernel

/-- All natural solutions through index 100000, including the root values. -/
theorem pairs_up_to_100000 {n m : ℕ} (hn : n ≤ 100000) :
    IsSolution n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) := by
  by_cases hsmall : n ≤ 1000
  · exact pairs_up_to_1000 hsmall
  constructor
  · intro hs
    have hi : n < 1 + blockSize * (certifiedBatches.map List.length).sum := by
      rw [checked_count]
      unfold blockSize
      omega
    rcases checkBatches_sound certifiedBatches 1 1 (by decide) checked_run (by omega) hi hs with h | h | h
    all_goals omega
  · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩) <;> omega

end Brocard
