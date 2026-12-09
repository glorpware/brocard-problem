import Brocard.Models.AnchorSurvivorCertificate
import Brocard.Models.CompositeLiftDigit
import Brocard.Models.AbcRootHeight
import Brocard.Models.ExceptionalEightLiftDigit
import Brocard.Models.FourStepCounterexample

/-! Targeted transitive axiom audit for the R3 factorial-root transport research.

Run after building the project:
`lake env lean AuditRootTransport.lean`

The full project audit remains `AuditAll.lean`.  This shorter file identifies
the dependencies of the five statements added on this research branch.
-/

#print axioms Brocard.RootTransport.anchor_survivor_certificate
#print axioms Brocard.RootTransport.composite_lift_digit
#print axioms Brocard.RootTransport.root_height_bound_of_abc
#print axioms Brocard.RootTransport.exceptional_eight_lift_digit
#print axioms Brocard.RootTransport.four_step_counterexample_at_138
