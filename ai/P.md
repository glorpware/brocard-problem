id=P status=conjecture lean=Brocard.Conjecture file=lean/Brocard/Problem/Statement.lean
stmt: {n | ∃m, n!+1=m^2} = {4,5,7}. IsSolution n m := n!+1=m^2.
P1 formalized known_solutions. P2 heuristic for 1e15: Epstein–Glickman L78 README reports no further solutions in the first 1e15 inputs. Full search not replicated.
P2.1 published: Berndt–Galway L05 p. 41 report only n=4,5,7 up to 1e9 pass all square tests at the first 40 primes greater than 1e9. Finite input for C5.6.
branch: branches/P-problem.md
P3 formalized pairs_up_to_1000. P4 h (computed, scripts removed) none other n<=1e5 (witness certificates).
