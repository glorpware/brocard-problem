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
PRO-01…10, local integration 12 Dec 2026. Read docs/research/2026-12-12-pro-integration.md then 2026-12-12-pro-sources.md for versions, PRs, corrections, replays. D = reviewed AI derivation, C = cross-checked finite, h = pending. No new Lean check.
B6.31–32 D any Brown n≥8 needs distinguished nonempty totally positive ramified relation δ_D in augmented kernel. No W assumption. B5.56–57 C last odd/augmented survivors through 32768 are 736/727. B6.36 C no ordered lift with local fourth powers in 8..736. B8.55–56 D/C + P2.1 ≥3630 primes each side.
A6.116–119 D maximal-order totally positive exponent h divides 6. Even iff upper neighbor square. h=6 needs log n<550, 3|h needs log n<6000. Exact coefficient h=1,2 open. V1.19 flat at 11 with ratio 39. B8.42–44 omission endpoint.
B3.58–60 D common false positives through growing prime cutoffs. E2.12–14 D quartic height C>3/2 necessary, ordinary abc sufficient in broad family. E3.48 level 210. V5.59 single sign open. V5.80 C 126 powers of two. R3.80–81 C false runs. R3.79, .82–89 h.
Web review 14 Dec 2026, docs/research/2026-12-14-web-integration.md. Wilson B3.73–80 D (.79 C) for c²<10000/4247. Later results provisional. Test A6.138 + .165–167 exact coefficients and signs, A6.158 Bernoulli, E2.44 and B8.71 split support. C5.130 only noncoprime gap 3. C5.150 rank ≠ spectral gap. No new Lean.
