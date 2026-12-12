id=P status=conjecture lean=Brocard.Conjecture file=lean/Brocard/Problem/Statement.lean
stmt: {n | ∃m, n!+1=m^2} = {4,5,7}. IsSolution n m := n!+1=m^2.
P1 formalized known_solutions. P2 heuristic for 1e15: Epstein–Glickman L78 README reports no further solutions in the first 1e15 inputs. Full search not replicated.
P2.1 published: Berndt–Galway L05 p. 41 report only n=4,5,7 up to 1e9 pass all square tests at the first 40 primes greater than 1e9. Finite input for C5.6.
Assume ordinary abc in project deductions: E1.1 gives finiteness; classification open.
branch: branches/P-problem.md
P3 formalized pairs_up_to_1000. P4 formalized pairs_up_to_100000: exact ordered pairs for n≤100000. Kernel checks 1000 blocks of 100 indices, ten blocks per check, with factorial residues and nonzero negative-square witnesses from 17 fixed primes p≡3 mod 4.
P4.1 formalized modular_negative_square_excludes: f=n! mod M, p|M prime, p≡3 mod 4, p∤w and f+1+w²≡0 mod p imply ¬IsSolution n m.
Proof obligations and research priorities: docs/brocard-proof-tree.md. R3.23 independently computed the adjacent 10000-index interval.
P2.2 computed: an actual factorial input gives a false negative at the first prime of an archived P2 revision. A second prime excludes that particular index. See ai/P2.2.md.
P2.3 computed: every n=10^15+1..10^15+10^8 excluded by two modular methods, same first prime for each n, docs/data/wilson-frontier-1212.json. Separate window. See complementary report 2026-12-12 for C5.86 D only 4,5 adjacent via C5.85 from 1e9 and P2.1. C5.87–109 small multipliers and zeros, R4.29–31, H3.37, H3.44–57, B3.35–54.
