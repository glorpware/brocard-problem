# Brocard digest (AI; dense). eq: n!+1=m^2. a=(m-1)/2, N=n!/4=a(a+1). n!=D Y^2, D sqfree. conv resp 2/12.
P [conjecture] solutions only n=4,5,7; Lean Brocard.Conjecture (=Erdos398); finiteness open
P1 [formalized] (4,5),(5,11),(7,71)
P2 [heuristic] reported none <=1e15 (unread)
P3 [formalized] n<=1000 only (4,5),(5,11),(7,71)
P4 [computed] no other n<=1e5
A [heuristic] arithmetic; ai/A.md
A1 [heuristic] consecutive coprime; A1.1 F: iff n!=4a(a+1),m=2a+1 (n>=2)
A2 [heuristic] a unitary divisor of N
A3 [heuristic] split prime-power blocks; A3.1,A3.4 F; A3.3 conj Dabrowski 28
A4 [heuristic] CRT; A4.1 F: ab|b-a-1 => b=a+1; A4.2 exact 0/1 mixed-modulus
A5 [heuristic] D_n; logD=n log2+O(sqrt n) (lead); A5.3 even blocks half mass; A5.4 sf(a)>n^d
A6 [heuristic] Pell; A6.14 h: large solutions have index k in {1,2}; k=1 and k=2 open; ai/A6.md
B [heuristic] modular; ai/B.md
B1 [heuristic] fixed modulus; B1.1 F: n>=M => n!+1=1 mod M
B2 [heuristic] moving primes
B3 [heuristic] q=n+k prime: (k-1)!((k-1)!+(-1)^k) QR or 0; B3.3 computed witness<=n+256, n<=1e5
B4 [heuristic] reciprocity families (lead)
B5 [heuristic] F2 char matrix; B5.1 ker=0 => excluded; B5.9 projected ker=0 475..4000
B6 [heuristic] higher orders; fixed order fails on positive density
C [heuristic] analytic
C1 [heuristic] Stirling
C2 [heuristic] smooth neighbours; non-uniform
C3 [heuristic] n! mod q
C4 [heuristic] prime gaps
C5 [heuristic] counting; C5.1 N^(33/34) BPZ (lead)
D [heuristic] approximation
D1 [heuristic] cont. fractions
D2 [heuristic] two solutions: m'^2-P_h m^2=1-P_h
D3 [heuristic] Pade; D3.1 conj better exponent
D4 [heuristic] log forms; rank grows
D5 [heuristic] subspace; non-uniform
E [heuristic] geometry
E1 [heuristic] abc => finite (lead)
E2 [heuristic] S-unit
E3 [heuristic] Frey y^2=x(x-a)(x+1)
E4 [heuristic] hyperelliptic/Chebyshev
E5 [heuristic] norm forms
F [heuristic] models
F1 [heuristic] subset sum
F2 [heuristic] lattice/SAT/ILP
F3 [heuristic] binary code
F4 [heuristic] Carlitz; F4.1 solved (lead)
F5 [heuristic] Bhargava
G [heuristic] obstacles
G1 [blocked] fixed congruences
G2 [blocked] random heuristics
G3 [blocked] fixed prime support
G4 [blocked] finite search
G5 [heuristic] Q01 stronger than needed
G6 [blocked] fixed-order character sieves
