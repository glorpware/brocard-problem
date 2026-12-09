import Brocard.Variants.EvenProductCertificate

/-!
Claim H3.11.

Length ten: the product of ten consecutive positive integers, plus one,
is never square.  A polynomial approximation at scale 256 excludes every
start at least 20277.  The 20276 smaller positive starts have exact square
brackets, all checked by the Lean kernel.
-/

namespace Brocard.Windows

/-- One below the numerator of the polynomial square-root approximation. -/
def tenApprox (a : ℕ) :=
  256*a^5 + 5760*a^4 + 46560*a^3 + 162000*a^2 + 219894*a + 62234

/-- The shift by 20277 makes every coefficient of the lower gap positive. -/
theorem ten_bracket (a : ℕ) (ha : 20277 ≤ a) :
    (tenApprox a)^2 < 65536*(a.ascFactorial 10+1) ∧
    65536*(a.ascFactorial 10+1) < (tenApprox a+1)^2 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp [tenApprox, Nat.ascFactorial]
  constructor <;> ring_nf <;> omega

private def tenSmallRoots0 : List (List ℕ) :=
  even_product_root_batches% 10 1 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked0 : checkProductRootBatches 10 tenSmallRoots0 1 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count0 : (tenSmallRoots0.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group0 (a y : ℕ) (lo : 1 ≤ a) (hi : a < 1001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots0 1 a y ten_checked0 lo
  rw [ten_count0]
  exact hi

private def tenSmallRoots1 : List (List ℕ) :=
  even_product_root_batches% 10 1001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked1 : checkProductRootBatches 10 tenSmallRoots1 1001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count1 : (tenSmallRoots1.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group1 (a y : ℕ) (lo : 1001 ≤ a) (hi : a < 2001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots1 1001 a y ten_checked1 lo
  rw [ten_count1]
  exact hi

private def tenSmallRoots2 : List (List ℕ) :=
  even_product_root_batches% 10 2001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked2 : checkProductRootBatches 10 tenSmallRoots2 2001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count2 : (tenSmallRoots2.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group2 (a y : ℕ) (lo : 2001 ≤ a) (hi : a < 3001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots2 2001 a y ten_checked2 lo
  rw [ten_count2]
  exact hi

private def tenSmallRoots3 : List (List ℕ) :=
  even_product_root_batches% 10 3001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked3 : checkProductRootBatches 10 tenSmallRoots3 3001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count3 : (tenSmallRoots3.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group3 (a y : ℕ) (lo : 3001 ≤ a) (hi : a < 4001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots3 3001 a y ten_checked3 lo
  rw [ten_count3]
  exact hi

private def tenSmallRoots4 : List (List ℕ) :=
  even_product_root_batches% 10 4001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked4 : checkProductRootBatches 10 tenSmallRoots4 4001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count4 : (tenSmallRoots4.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group4 (a y : ℕ) (lo : 4001 ≤ a) (hi : a < 5001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots4 4001 a y ten_checked4 lo
  rw [ten_count4]
  exact hi

private def tenSmallRoots5 : List (List ℕ) :=
  even_product_root_batches% 10 5001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked5 : checkProductRootBatches 10 tenSmallRoots5 5001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count5 : (tenSmallRoots5.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group5 (a y : ℕ) (lo : 5001 ≤ a) (hi : a < 6001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots5 5001 a y ten_checked5 lo
  rw [ten_count5]
  exact hi

private def tenSmallRoots6 : List (List ℕ) :=
  even_product_root_batches% 10 6001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked6 : checkProductRootBatches 10 tenSmallRoots6 6001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count6 : (tenSmallRoots6.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group6 (a y : ℕ) (lo : 6001 ≤ a) (hi : a < 7001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots6 6001 a y ten_checked6 lo
  rw [ten_count6]
  exact hi

private def tenSmallRoots7 : List (List ℕ) :=
  even_product_root_batches% 10 7001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked7 : checkProductRootBatches 10 tenSmallRoots7 7001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count7 : (tenSmallRoots7.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group7 (a y : ℕ) (lo : 7001 ≤ a) (hi : a < 8001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots7 7001 a y ten_checked7 lo
  rw [ten_count7]
  exact hi

private def tenSmallRoots8 : List (List ℕ) :=
  even_product_root_batches% 10 8001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked8 : checkProductRootBatches 10 tenSmallRoots8 8001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count8 : (tenSmallRoots8.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group8 (a y : ℕ) (lo : 8001 ≤ a) (hi : a < 9001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots8 8001 a y ten_checked8 lo
  rw [ten_count8]
  exact hi

private def tenSmallRoots9 : List (List ℕ) :=
  even_product_root_batches% 10 9001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked9 : checkProductRootBatches 10 tenSmallRoots9 9001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count9 : (tenSmallRoots9.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group9 (a y : ℕ) (lo : 9001 ≤ a) (hi : a < 10001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots9 9001 a y ten_checked9 lo
  rw [ten_count9]
  exact hi

private def tenSmallRoots10 : List (List ℕ) :=
  even_product_root_batches% 10 10001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked10 : checkProductRootBatches 10 tenSmallRoots10 10001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count10 : (tenSmallRoots10.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group10 (a y : ℕ) (lo : 10001 ≤ a) (hi : a < 11001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots10 10001 a y ten_checked10 lo
  rw [ten_count10]
  exact hi

private def tenSmallRoots11 : List (List ℕ) :=
  even_product_root_batches% 10 11001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked11 : checkProductRootBatches 10 tenSmallRoots11 11001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count11 : (tenSmallRoots11.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group11 (a y : ℕ) (lo : 11001 ≤ a) (hi : a < 12001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots11 11001 a y ten_checked11 lo
  rw [ten_count11]
  exact hi

private def tenSmallRoots12 : List (List ℕ) :=
  even_product_root_batches% 10 12001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked12 : checkProductRootBatches 10 tenSmallRoots12 12001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count12 : (tenSmallRoots12.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group12 (a y : ℕ) (lo : 12001 ≤ a) (hi : a < 13001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots12 12001 a y ten_checked12 lo
  rw [ten_count12]
  exact hi

private def tenSmallRoots13 : List (List ℕ) :=
  even_product_root_batches% 10 13001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked13 : checkProductRootBatches 10 tenSmallRoots13 13001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count13 : (tenSmallRoots13.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group13 (a y : ℕ) (lo : 13001 ≤ a) (hi : a < 14001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots13 13001 a y ten_checked13 lo
  rw [ten_count13]
  exact hi

private def tenSmallRoots14 : List (List ℕ) :=
  even_product_root_batches% 10 14001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked14 : checkProductRootBatches 10 tenSmallRoots14 14001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count14 : (tenSmallRoots14.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group14 (a y : ℕ) (lo : 14001 ≤ a) (hi : a < 15001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots14 14001 a y ten_checked14 lo
  rw [ten_count14]
  exact hi

private def tenSmallRoots15 : List (List ℕ) :=
  even_product_root_batches% 10 15001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked15 : checkProductRootBatches 10 tenSmallRoots15 15001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count15 : (tenSmallRoots15.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group15 (a y : ℕ) (lo : 15001 ≤ a) (hi : a < 16001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots15 15001 a y ten_checked15 lo
  rw [ten_count15]
  exact hi

private def tenSmallRoots16 : List (List ℕ) :=
  even_product_root_batches% 10 16001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked16 : checkProductRootBatches 10 tenSmallRoots16 16001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count16 : (tenSmallRoots16.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group16 (a y : ℕ) (lo : 16001 ≤ a) (hi : a < 17001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots16 16001 a y ten_checked16 lo
  rw [ten_count16]
  exact hi

private def tenSmallRoots17 : List (List ℕ) :=
  even_product_root_batches% 10 17001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked17 : checkProductRootBatches 10 tenSmallRoots17 17001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count17 : (tenSmallRoots17.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group17 (a y : ℕ) (lo : 17001 ≤ a) (hi : a < 18001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots17 17001 a y ten_checked17 lo
  rw [ten_count17]
  exact hi

private def tenSmallRoots18 : List (List ℕ) :=
  even_product_root_batches% 10 18001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked18 : checkProductRootBatches 10 tenSmallRoots18 18001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count18 : (tenSmallRoots18.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group18 (a y : ℕ) (lo : 18001 ≤ a) (hi : a < 19001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots18 18001 a y ten_checked18 lo
  rw [ten_count18]
  exact hi

private def tenSmallRoots19 : List (List ℕ) :=
  even_product_root_batches% 10 19001 1000 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked19 : checkProductRootBatches 10 tenSmallRoots19 19001 = true := by
  iterate 10
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count19 : (tenSmallRoots19.map List.length).sum = 1000 := by
  decide +kernel

private theorem ten_small_group19 (a y : ℕ) (lo : 19001 ≤ a) (hi : a < 20001) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots19 19001 a y ten_checked19 lo
  rw [ten_count19]
  exact hi

private def tenSmallRoots20 : List (List ℕ) :=
  even_product_root_batches% 10 20001 276 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem ten_checked20 : checkProductRootBatches 10 tenSmallRoots20 20001 = true := by
  iterate 3
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem ten_count20 : (tenSmallRoots20.map List.length).sum = 276 := by
  decide +kernel

private theorem ten_small_group20 (a y : ℕ) (lo : 20001 ≤ a) (hi : a < 20277) :
    a.ascFactorial 10+1 ≠ y^2 := by
  apply checkProductRootBatches_sound 10 tenSmallRoots20 20001 a y ten_checked20 lo
  rw [ten_count20]
  exact hi
/-- The complete classification at length ten: no positive start. -/
theorem ten_no_solution (a y : ℕ) (ha : 0 < a) :
    a.ascFactorial 10 + 1 ≠ y^2 := by
  by_cases hbig : 20277 ≤ a
  · obtain ⟨hl,hu⟩ := ten_bracket a hbig
    exact not_square_of_scaled_bracket (a.ascFactorial 10+1) 256 (tenApprox a) y hl hu

  · by_cases h0 : a < 1001
    · exact ten_small_group0 a y (by omega) h0
    by_cases h1 : a < 2001
    · exact ten_small_group1 a y (by omega) h1
    by_cases h2 : a < 3001
    · exact ten_small_group2 a y (by omega) h2
    by_cases h3 : a < 4001
    · exact ten_small_group3 a y (by omega) h3
    by_cases h4 : a < 5001
    · exact ten_small_group4 a y (by omega) h4
    by_cases h5 : a < 6001
    · exact ten_small_group5 a y (by omega) h5
    by_cases h6 : a < 7001
    · exact ten_small_group6 a y (by omega) h6
    by_cases h7 : a < 8001
    · exact ten_small_group7 a y (by omega) h7
    by_cases h8 : a < 9001
    · exact ten_small_group8 a y (by omega) h8
    by_cases h9 : a < 10001
    · exact ten_small_group9 a y (by omega) h9
    by_cases h10 : a < 11001
    · exact ten_small_group10 a y (by omega) h10
    by_cases h11 : a < 12001
    · exact ten_small_group11 a y (by omega) h11
    by_cases h12 : a < 13001
    · exact ten_small_group12 a y (by omega) h12
    by_cases h13 : a < 14001
    · exact ten_small_group13 a y (by omega) h13
    by_cases h14 : a < 15001
    · exact ten_small_group14 a y (by omega) h14
    by_cases h15 : a < 16001
    · exact ten_small_group15 a y (by omega) h15
    by_cases h16 : a < 17001
    · exact ten_small_group16 a y (by omega) h16
    by_cases h17 : a < 18001
    · exact ten_small_group17 a y (by omega) h17
    by_cases h18 : a < 19001
    · exact ten_small_group18 a y (by omega) h18
    by_cases h19 : a < 20001
    · exact ten_small_group19 a y (by omega) h19
    exact ten_small_group20 a y (by omega) (by omega)

end Brocard.Windows
