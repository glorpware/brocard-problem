id=P status=conjecture lean=Brocard.Conjecture file=lean/Brocard/Problem/Statement.lean
stmt: {n | ∃m, n!+1=m^2} = {4,5,7}. IsSolution n m := n!+1=m^2.
P1 formalized known_solutions. P2 heuristic for 1e15: L78 README reports the first 1e15 inputs tested. L05 p. 41 reports only 4,5,7 through 1e9. Both sources read, full searches not replicated.
branch: branches/P-problem.md
P3 formalized pairs_up_to_1000. P4 formalized pairs_up_to_100000: exact ordered pairs for n≤100000. Kernel checks 1000 blocks of 100 indices, ten blocks per check, with factorial residues and nonzero negative-square witnesses from 17 fixed primes p≡3 mod 4.
P4.1 formalized modular_negative_square_excludes: f=n! mod M, p|M prime, p≡3 mod 4, p∤w and f+1+w²≡0 mod p imply ¬IsSolution n m.
