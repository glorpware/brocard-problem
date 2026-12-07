id=P status=conjecture lean=Brocard.Conjecture file=lean/Brocard/Problem/Statement.lean
stmt: {n | ∃m, n!+1=m^2} = {4,5,7}. IsSolution n m := n!+1=m^2.
P1 formalized known_solutions. P2 heuristic: Berndt-Galway 1e9, Epstein-Glickman 1e15 (1e15 report read, neither replicated).
branch: branches/P-problem.md
P3 formalized pairs_up_to_1000. P4 h (computed, scripts removed) none other n<=1e5 (witness certificates).
