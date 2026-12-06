BEGIN TRANSACTION;
CREATE TABLE claims (
    id TEXT PRIMARY KEY,
    position INTEGER NOT NULL,
    title TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('formalized', 'published', 'derived', 'computed', 'heuristic', 'conjecture', 'refuted', 'blocked')),
    statement TEXT NOT NULL DEFAULT '',
    branch TEXT,
    lean_file TEXT,
    lean_decl TEXT,
    lean_state TEXT CHECK (lean_state IN ('draft', 'built')),
    reason TEXT,
    response INTEGER NOT NULL
);
INSERT INTO "claims" VALUES('P',1,'The Brocard–Ramanujan conjecture','conjecture','n! + 1 is a square only for n = 4, 5, 7.','P-problem.md','Brocard/Problem/Statement.lean','Brocard.Conjecture','built',NULL,1);
INSERT INTO "claims" VALUES('P1',1,'The three known solutions','formalized','(4,5), (5,11), (7,71) solve n! + 1 = m².','P-problem.md','Brocard/Problem/KnownSolutions.lean','Brocard.known_solutions','built',NULL,1);
INSERT INTO "claims" VALUES('P2',2,'Reported search: no other solution up to n = 10^15','heuristic','External computations report no further solution up to 10^15; not replicated.','P-problem.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A',2,'Arithmetic reformulations','heuristic','Rewrite the equation through factorizations of n!.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A1',1,'Consecutive coprime factors','heuristic','n!/4 = a(a+1) with gcd(a, a+1) = 1.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A1.1',1,'Equivalence with two consecutive factors','formalized','For n ≥ 2: n! + 1 = m² iff n! = 4a(a+1) and m = 2a+1 for some a.','A-arithmetic.md','Brocard/Arithmetic/ConsecutiveFactors.lean','Brocard.solution_iff_consecutive','built',NULL,1);
INSERT INTO "claims" VALUES('A2',2,'Unitary divisors','heuristic','The factor a is a unitary divisor of n!/4.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A3',3,'Prime-power partitions','heuristic','Split the prime-power blocks of n!/4 into two products differing by 1.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A3.1',1,'Each prime-power block goes to one side','formalized','For coprime a, b, a prime power dividing ab divides a or b.','A-arithmetic.md','Brocard/Arithmetic/PrimePowerPartition.lean','Brocard.prime_power_partition','built',NULL,1);
INSERT INTO "claims" VALUES('A3.2',2,'Logarithmic partition model','heuristic','A solution needs log(b/a) ≈ 2/√(n!) from only 2^π(n) splits; suggests rarity.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A3.3',3,'Dąbrowski''s prime-complete support conjecture','conjecture','m² − 1 supported on exactly the first r primes has exactly 28 solutions.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A4',4,'Chinese remainder lift','heuristic','Congruences modulo each block together decide the split.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A4.1',1,'The full-modulus congruence forces adjacency','formalized','For a ≥ 1, b ≥ 2: ab | b−a−1 implies b = a+1.','A-arithmetic.md','Brocard/Arithmetic/FullModulus.lean','Brocard.full_modulus_exact','built',NULL,1);
INSERT INTO "claims" VALUES('A4.2',2,'R02: exact mixed-modulus system with binary unknowns','heuristic','Discrete logarithms turn the problem into linear congruences in 0/1 unknowns.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A5',5,'Squarefree kernel of n!','heuristic','Write n! = D_n Y_n² with D_n squarefree.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A5.1',1,'Size of the squarefree kernel','heuristic','log D_n = n log 2 + O(√n) (Broughan).','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A5.2',2,'R04: the kernels D_n almost never repeat','heuristic','D_n = D_m with m > n forces m = n+1 with m a square.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A6',6,'Pell equation reduction','heuristic','A solution is a Pell solution with prescribed y = Y_n.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A6.1',1,'A solution gives a Pell solution','formalized','If n! + 1 = m² and n! = D y², then m² − D y² = 1.','A-arithmetic.md','Brocard/Arithmetic/PellForm.lean','Brocard.exists_pell_solution','built',NULL,1);
INSERT INTO "claims" VALUES('A6.2',2,'Logarithmic bound on the Pell index','heuristic','The index k of a solution satisfies k ≤ (log n − 1)/log 2 + o(1).','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A6.3',3,'R05: nonfundamental solutions give Chebyshev equations','heuristic','If d ≥ 2 divides the index, n! = (t²−1)·U_{d−1}(t)².','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A6.4',4,'Q01: the fundamental solution is eventually too large','conjecture','For all large n, x₁(D_n) > √(n!+1). Would imply finiteness.','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('A6.5',5,'Pell experiment up to n = 1000','computed','For 29 ≤ n ≤ 1000 the fundamental solution already exceeds √(n!+1).','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B',3,'Modular methods','heuristic','Exclude n by showing n!+1 is not a square modulo something.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B1',1,'Fixed moduli','heuristic','What a fixed modulus can and cannot exclude.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B1.1',1,'A fixed modulus stops excluding','formalized','For n ≥ M > 0, n! + 1 ≡ 1 (mod M).','B-modular.md','Brocard/Modular/FixedModulus.lean','Brocard.eventual_local_square','built',NULL,1);
INSERT INTO "claims" VALUES('B2',2,'Moving prime moduli','heuristic','Use primes just above n as moduli (quadratic-residue sieve).','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B3',3,'Wilson offset test','heuristic','For q = n+k prime, (k−1)!((k−1)!+(−1)^k) must be a square or 0 mod q.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B3.1',1,'Q05: a witness prime within a controlled offset','conjecture','Every large non-solution has a nearby prime q showing n!+1 is not a square.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B4',4,'Quadratic reciprocity exclusions','heuristic','Infinite families of n excluded by reciprocity.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B5',5,'Character matrices','heuristic','Quadratic characters give linear conditions on the split.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B5.1',1,'R01: a trivial kernel excludes n','heuristic','If the F₂ character matrix M_n has zero kernel, n!+1 is not a square.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B5.2',2,'Row linearization identity','formalized','x=0 with s=0, or x=1 with t−s=c, gives s = (t−c)x.','B-modular.md','Brocard/Modular/CharacterLinearization.lean','Brocard.binary_character_linearization','built',NULL,1);
INSERT INTO "claims" VALUES('B5.3',3,'Certificate for n = 8','formalized','The stated n=8 equations over F₂ force all four variables to 0.','B-modular.md','Brocard/Modular/EightCertificate.lean','Brocard.n8_matrix_trivial','built',NULL,1);
INSERT INTO "claims" VALUES('B5.4',4,'Sieve experiment up to n = 500','heuristic','Among 4 ≤ n ≤ 500 the matrix has full rank exactly at n = 8, 9, 13, 27.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('B5.5',5,'Link with Rédei matrices','heuristic','M_n may relate to Rédei matrices and genus theory.','B-modular.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C',4,'Analytic number theory','heuristic','Size, smoothness and distribution arguments.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C1',1,'Stirling asymptotics','heuristic','Size of n! against nearby squares.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C2',2,'Smooth consecutive integers','heuristic','a and a+1 are n-smooth; uniformity in n is the obstacle.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C3',3,'Distribution of factorial residues','heuristic','How n! mod q behaves for primes q near n.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C4',4,'Prime gaps','heuristic','Whether nearby primes give deterministic obstructions.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C5',5,'Counting solutions','heuristic','Upper bounds on how many n ≤ N can solve.','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('C5.1',1,'Power-saving counting bound','heuristic','#{n ≤ N : n! = P(x) solvable} ≪ N^(33/34) (Bui–Pratt–Zaharescu Thm 1.1).','C-analytic.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D',5,'Diophantine approximation','heuristic','Solutions give very good rational approximations.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D1',1,'Continued fractions','heuristic','The fundamental Pell solution is a convergent of √D_n.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D2',2,'Simultaneous approximation','heuristic','Several solutions approximate several square roots at once.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D2.1',1,'Identity linking two solutions','heuristic','If n and n+h solve, m_{n+h}² − P_h(n) m_n² = 1 − P_h(n), P_h = (n+1)…(n+h).','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D3',3,'Padé approximants','heuristic','The method behind the power-saving bound.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D3.1',1,'Q02: a better counting exponent for x² − 1','conjecture','Specializing to x²−1 improves the exponent 33/34.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D4',4,'Linear forms in logarithms','heuristic','Blocked by the growing number of primes.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('D5',5,'Subspace theorem','heuristic','Uniformity in the growing prime set is the obstacle.','D-approximation.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E',6,'Algebraic and arithmetic geometry','heuristic','abc, S-units, curves and norm forms.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E1',1,'abc and Szpiro','heuristic','Conditional finiteness from radical bounds.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E1.1',1,'abc implies finitely many solutions','heuristic','rad(n!/4) is only e^{O(n)} while the factor a+1 is about √(n!).','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E2',2,'S-unit equations','heuristic','Bounds depend on a prime set that grows with n.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E3',3,'Frey elliptic curves','heuristic','y² = x(x−a)(x+1) has conductor supported on primes ≤ n.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E4',4,'Hyperelliptic curves','heuristic','Chebyshev-factorial equations from higher Pell indices.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('E5',5,'Norm forms','heuristic','Norm-form generalizations of the equation.','E-geometry.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F',7,'Alternative models','heuristic','Other settings that mirror the problem.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F1',1,'Subset sum and number partition','heuristic','Choose prime-power blocks to balance two products.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F2',2,'Lattice reduction and constraint solving','heuristic','Attack the lifted system with lattices or SAT/ILP.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F3',3,'Binary linear codes','heuristic','Study dimension and weights of the kernel of M_n.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F4',4,'Carlitz factorials','heuristic','The analogue over polynomials on finite fields.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F4.1',1,'Takeda''s polynomial analogue','heuristic','The Carlitz-factorial analogue is reported completely solved.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('F5',5,'Bhargava factorials','heuristic','Generalized factorials attached to sets of integers.','F-models.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('G',8,'Obstacles and negative results','heuristic','Why several natural approaches stop.','G-obstacles.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('G1',1,'Fixed congruences cannot settle it','blocked','Any finite list of moduli fails for large n.','G-obstacles.md',NULL,NULL,NULL,'B1.1: for n ≥ M every modulus M sees the square 1',1);
INSERT INTO "claims" VALUES('G2',2,'Random-square heuristics','blocked','Probability estimates are not proofs.','G-obstacles.md',NULL,NULL,NULL,'arithmetic sequences need not behave like random integers',1);
INSERT INTO "claims" VALUES('G3',3,'Fixed prime support','blocked','Størmer-type finiteness for fixed primes is not uniform.','G-obstacles.md',NULL,NULL,NULL,'the prime set grows with n',1);
INSERT INTO "claims" VALUES('G4',4,'Finite computation','blocked','No search can prove there is no further solution.','G-obstacles.md',NULL,NULL,NULL,'the claim is universal',1);
INSERT INTO "claims" VALUES('G5',5,'Q01 may be stronger than needed','heuristic','Q01 can fail while the conjecture holds.','G-obstacles.md',NULL,NULL,NULL,NULL,1);
INSERT INTO "claims" VALUES('P3',3,'No other solution up to n = 1000 (Lean)','formalized','For n ≤ 1000 the solutions are exactly (4,5), (5,11), (7,71).','P-problem.md','Brocard/Problem/BoundedClassification.lean','Brocard.pairs_up_to_1000','built',NULL,2);
INSERT INTO "claims" VALUES('P4',4,'No other solution up to n = 100000','computed','4, 5, 7 are the only n ≤ 100000 with n!+1 a square.','P-problem.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A3.4',4,'A prime in the upper half occurs once','formalized','A prime p with n/2 < p ≤ n divides n! exactly once.','A-arithmetic.md','Brocard/Arithmetic/UpperHalfPrime.lean','Brocard.factorial_valuation_one_upper_half','built',NULL,2);
INSERT INTO "claims" VALUES('A5.3',3,'Even-exponent blocks carry half the mass','heuristic','The complete prime-power blocks of even exponent in n! have log-size (1/2+o(1)) log n!.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A5.4',4,'Lower bounds for the squarefree parts of the two factors','heuristic','For large solutions sf(a) > n^δ, and sf(b) is 1 or > n^δ, for some δ > 0.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.6',6,'A shared prime divides the Pell index','formalized','If p | t²−1 and p divides the y of (t+√(t²−1))^k, then p | k.','A-arithmetic.md','Brocard/Arithmetic/SharedDivisor.lean','Brocard.shared_divisor_divides_index','built',NULL,2);
INSERT INTO "claims" VALUES('A6.7',7,'Growth of Pell powers','formalized','For x, y > 0: x^k ≤ y of the (k+1)-th power.','A-arithmetic.md','Brocard/Arithmetic/PellGrowth.lean','Brocard.pell_y_growth','built',NULL,2);
INSERT INTO "claims" VALUES('A6.8',8,'A doubled Pell point has a square upper factor','formalized','x of u² plus 1 equals 2x²; n = 7 is the double of (6,1).','A-arithmetic.md','Brocard/Arithmetic/PellDouble.lean','Brocard.pell_double_upper','built',NULL,2);
INSERT INTO "claims" VALUES('A6.9',9,'Quartic form of the doubled case','formalized','n! = 4t²(t²−1) iff n!+1 = (2t²−1)².','A-arithmetic.md','Brocard/Arithmetic/QuarticForm.lean','Brocard.quartic_iff','built',NULL,2);
INSERT INTO "claims" VALUES('A6.10',10,'Last inequality of the index argument','formalized','F ≥ 0, L < 3F and kF ≤ L give k ≤ 2.','A-arithmetic.md','Brocard/Arithmetic/IndexInequality.lean','Brocard.index_le_two','built',NULL,2);
INSERT INTO "claims" VALUES('A6.11',11,'Quotient and remainder test','formalized','E = r + r²O with r < O gives E mod O = r and E / O = r².','A-arithmetic.md','Brocard/Arithmetic/ResidualDigits.lean','Brocard.residual_digits','built',NULL,2);
INSERT INTO "claims" VALUES('A6.12',12,'A negative Pell obstruction','formalized','If a prime p ≡ 3 mod 4 divides D, then x² − Dy² ≠ −1.','A-arithmetic.md','Brocard/Arithmetic/NegativePell.lean','Brocard.negative_pell_of_prime_dvd','built',NULL,2);
INSERT INTO "claims" VALUES('A6.13',13,'Companion quartic n! = 4t²(t²+1), given a prime theorem','formalized','If every n ≥ 7 has a prime ≡ 3 mod 4 in (n/2, n], then n! ≠ 4t²(t²+1).','A-arithmetic.md','Brocard/Arithmetic/PlusQuartic.lean','Brocard.factorial_plus_quartic_of_breusch','built',NULL,2);
INSERT INTO "claims" VALUES('A6.14',14,'Large solutions have Pell index 1 or 2','heuristic','For all large solutions n!+1 = m², the Pell index k is 1 or 2. No cutoff known.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.15',15,'Negative Pell for factorial kernels','heuristic','x² − D_n y² = −1 has positive solutions exactly for n = 2, 6.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.16',16,'Even index means a square upper factor','heuristic','A solution has even Pell index iff (m+1)/2 is a square.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.17',17,'Second route: no large prime in the index','heuristic','For large solutions no prime ℓ ≥ 5 divides the Pell index.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.18',18,'The index bound in the maximal order','heuristic','The index is ≤ 2 also among totally positive units of the full ring of integers.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.19',19,'Capacity test for the even index','heuristic','Even index forces t ≤ T_n; this excludes 11,715 of the n in 4..20000.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.20',20,'Doubled case up to n = 10000','computed','n! = 4t²(t²−1) only at n = 7 for 4 ≤ n ≤ 10000.','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('A6.21',21,'Fixed-coefficient neighbor models','heuristic','n!/4 = cu²(cu²±1) has finitely many solutions for fixed c (c nonsquare for −).','A-arithmetic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B3.2',2,'No fixed window of nearby moduli suffices','heuristic','For any H there are large n whose offsets 1..H composite moduli all see a square.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B3.3',3,'A prime witness within 256 up to n = 100000','computed','Every n ≤ 100000 except 4, 5, 7 has a prime q ≤ n+256 with n!+1 a nonresidue.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B3.4',4,'The first offset is a Wilson-prime condition','heuristic','If q = n+1 is prime, a solution needs (q−1)! + 1 ≡ 0 mod q².','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B5.6',6,'Character rows from the two local conditions','formalized','For any character, both cases of a block combine into one linear row.','B-modular.md','Brocard/Modular/CharacterRows.lean','Brocard.Characters.assignment_row','built',NULL,2);
INSERT INTO "claims" VALUES('B5.7',7,'Projection onto the upper square class','heuristic','Even-exponent blocks can be eliminated; d = squarefree part of b, d = 1 iff even index.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B5.8',8,'Class-group 4-rank zero forces even index','heuristic','If D ≡ 3 mod 4, 4 | n!/4 and the 4-rank of Q(√−D) is 0, a solution has even index.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B5.9',9,'The projected kernel vanishes from 475 to 4000','heuristic','For 475 ≤ n ≤ 4000 the projected kernel is zero, so a solution would have even index.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B5.10',10,'No universal unramified witness','heuristic','Split-prime rows alone leave ≥ (2 log 2 − 1 + o(1))·π(n) dimensions.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B6',6,'Higher-order characters','heuristic','Characters of order dividing H at each prime-power block.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B6.1',1,'A fixed order leaves false survivors on a positive density','heuristic','For fixed even H, false assignments pass on a set of lower density ≥ 1/(2H); all have b < a.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B6.2',2,'Order dividing 60 up to n = 350','heuristic','For 4 ≤ n ≤ 350 only the true solutions pass; n = 787 has the false survivor b = 2^780.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('B6.3',3,'Conditional density-one extension','heuristic','If a 2026 joint-distribution preprint holds, false survivors occur for almost all n.','B-modular.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('C5.2',2,'Neighbor equation n! = x^r(x+1)','heuristic','For each fixed r ≥ 2 there are finitely many solutions.','C-analytic.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('D2.2',2,'Divisibility between two solutions','heuristic','For solutions at n and n+h with roots u, v: gcd(u,v)² divides (n+1)…(n+h) − 1.','D-approximation.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('D3.2',2,'A low-order Wronskian is positive','heuristic','W(1, f_A, f_B) > 0 for f_J = ∏_{j≤J}(1−jz)^(−1/2) on 0 ≤ z < 1/B.','D-approximation.md',NULL,NULL,NULL,NULL,2);
INSERT INTO "claims" VALUES('D3.3',3,'A fixed-sign Wronskian for polynomial coefficients','refuted','The determinant for 1, z, f_3, z f_3 keeps one sign on its domain.','D-approximation.md',NULL,NULL,NULL,'it is 12·f² at z = 0 and negative at z = 1/4',2);
INSERT INTO "claims" VALUES('G6',6,'Fixed-order character sieves','blocked','Adding characters of bounded order alone.','G-obstacles.md',NULL,NULL,NULL,'B6.1 (unrefereed): false assignments persist; size must be used',2);
CREATE TABLE computations (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    range_checked TEXT NOT NULL,
    method_a TEXT NOT NULL,
    method_b TEXT NOT NULL,
    results TEXT NOT NULL DEFAULT '',
    computed_on TEXT NOT NULL
);
INSERT INTO "computations" VALUES(1,'P4','4 <= n <= 100000','scripts/modular/ed02/moving_primes.py (search for a nonresidue prime)','scripts/modular/ed02/verify_witnesses.py (re-derives n! mod q for every certificate)','results/2026-12-06-wilson-witnesses','2026-12-06');
INSERT INTO "computations" VALUES(2,'A6.20','4 <= n <= 10000','scripts/arithmetic/ed02/index_two.py (integer square root)','results of P4: a prime witness that n!+1 is not a square','results/2026-12-06-even-index; results/2026-12-06-wilson-witnesses','2026-12-06');
INSERT INTO "computations" VALUES(3,'A6.5','29 <= n <= 1000','scripts/arithmetic/pell_fundamental.py (direct norms, numerator cap)','scripts/arithmetic/pell_quotient.py (complete-quotient norm, denominator cap)','results/2026-12-06-pell-fundamental; results/2026-12-06-pell-quotient','2026-12-06');
INSERT INTO "computations" VALUES(4,'B3.3','4 <= n <= 100000','scripts/modular/ed02/moving_primes.py','scripts/modular/ed02/verify_witnesses.py','results/2026-12-06-wilson-witnesses','2026-12-06');
CREATE TABLE dependencies (
    claim_id TEXT NOT NULL REFERENCES claims (id),
    depends_on TEXT NOT NULL REFERENCES claims (id),
    PRIMARY KEY (claim_id, depends_on)
);
INSERT INTO "dependencies" VALUES('P1','P');
INSERT INTO "dependencies" VALUES('A1.1','P');
INSERT INTO "dependencies" VALUES('A4.2','A4.1');
INSERT INTO "dependencies" VALUES('A4.2','A3.1');
INSERT INTO "dependencies" VALUES('A6.1','P');
INSERT INTO "dependencies" VALUES('A6.2','A6.1');
INSERT INTO "dependencies" VALUES('A6.2','A5.1');
INSERT INTO "dependencies" VALUES('A6.3','A6.1');
INSERT INTO "dependencies" VALUES('A6.4','A6.1');
INSERT INTO "dependencies" VALUES('A6.5','A6.1');
INSERT INTO "dependencies" VALUES('B5.1','A1.1');
INSERT INTO "dependencies" VALUES('B5.1','A3.1');
INSERT INTO "dependencies" VALUES('B5.1','B5.2');
INSERT INTO "dependencies" VALUES('B5.3','B5.1');
INSERT INTO "dependencies" VALUES('B5.4','B5.1');
INSERT INTO "dependencies" VALUES('E1.1','A1.1');
INSERT INTO "dependencies" VALUES('G1','B1.1');
INSERT INTO "dependencies" VALUES('P3','P1');
INSERT INTO "dependencies" VALUES('A6.13','A3.4');
INSERT INTO "dependencies" VALUES('A6.14','A5.3');
INSERT INTO "dependencies" VALUES('A6.14','A6.6');
INSERT INTO "dependencies" VALUES('A6.14','A6.7');
INSERT INTO "dependencies" VALUES('A6.14','A6.10');
INSERT INTO "dependencies" VALUES('A6.15','A6.12');
INSERT INTO "dependencies" VALUES('A6.15','A3.4');
INSERT INTO "dependencies" VALUES('A6.16','A6.8');
INSERT INTO "dependencies" VALUES('A6.18','A6.14');
INSERT INTO "dependencies" VALUES('A6.20','A6.9');
INSERT INTO "dependencies" VALUES('B3.3','B3');
INSERT INTO "dependencies" VALUES('B5.6','B5.2');
INSERT INTO "dependencies" VALUES('B5.7','B5.1');
INSERT INTO "dependencies" VALUES('B5.7','A6.16');
INSERT INTO "dependencies" VALUES('B5.8','B5.7');
INSERT INTO "dependencies" VALUES('B5.9','B5.7');
INSERT INTO "dependencies" VALUES('B6.2','B5.6');
INSERT INTO "dependencies" VALUES('B6.3','B6.1');
INSERT INTO "dependencies" VALUES('C5.2','A5.3');
INSERT INTO "dependencies" VALUES('D2.2','D2.1');
CREATE TABLE meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
INSERT INTO "meta" VALUES('format_version','1');
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ('hostile-referee')),
    outcome TEXT NOT NULL CHECK (outcome IN ('passed', 'failed')),
    reviewer TEXT NOT NULL,
    reviewed_on TEXT NOT NULL,
    note TEXT NOT NULL DEFAULT ''
);
CREATE TABLE sources (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ('paper', 'conversation', 'script', 'dataset', 'web')),
    citation TEXT NOT NULL,
    locator TEXT NOT NULL DEFAULT '',
    opened INTEGER NOT NULL DEFAULT 0 CHECK (opened IN (0, 1))
);
INSERT INTO "sources" VALUES(1,'P','conversation','response 1','opening',0);
INSERT INTO "sources" VALUES(2,'P1','conversation','response 1','opening',0);
INSERT INTO "sources" VALUES(3,'P2','conversation','response 1','opening, §1.3',0);
INSERT INTO "sources" VALUES(4,'A','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(5,'A1','conversation','response 1','§3',0);
INSERT INTO "sources" VALUES(6,'A1.1','conversation','response 1','§3 A1–A3',0);
INSERT INTO "sources" VALUES(7,'A2','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(8,'A3','conversation','response 1','§3',0);
INSERT INTO "sources" VALUES(9,'A3.1','conversation','response 1','§3',0);
INSERT INTO "sources" VALUES(10,'A3.2','conversation','response 1','§3 A3.1',0);
INSERT INTO "sources" VALUES(11,'A3.3','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(12,'A3.3','paper','L07 Dąbrowski 2012','',0);
INSERT INTO "sources" VALUES(13,'A4','conversation','response 1','§4.5',0);
INSERT INTO "sources" VALUES(14,'A4.1','conversation','response 1','§4.5 R02',0);
INSERT INTO "sources" VALUES(15,'A4.2','conversation','response 1','§4.5 R02',0);
INSERT INTO "sources" VALUES(16,'A5','conversation','response 1','§5.1',0);
INSERT INTO "sources" VALUES(17,'A5.1','conversation','response 1','§5.2',0);
INSERT INTO "sources" VALUES(18,'A5.1','paper','L20 Broughan 2002, Integers 2, A10','',0);
INSERT INTO "sources" VALUES(19,'A5.2','conversation','response 1','§6 R04',0);
INSERT INTO "sources" VALUES(20,'A5.2','paper','L22 Erdős–Selfridge 1975','',0);
INSERT INTO "sources" VALUES(21,'A6','conversation','response 1','§5',0);
INSERT INTO "sources" VALUES(22,'A6.1','conversation','response 1','§5.1',0);
INSERT INTO "sources" VALUES(23,'A6.2','conversation','response 1','§5.3',0);
INSERT INTO "sources" VALUES(24,'A6.2','paper','L20 Broughan 2002','',0);
INSERT INTO "sources" VALUES(25,'A6.3','conversation','response 1','§6 R05',0);
INSERT INTO "sources" VALUES(26,'A6.4','conversation','response 1','§5.5',0);
INSERT INTO "sources" VALUES(27,'A6.5','conversation','response 1','§5.4',0);
INSERT INTO "sources" VALUES(28,'B','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(29,'B1','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(30,'B1.1','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(31,'B2','conversation','response 1','§7',0);
INSERT INTO "sources" VALUES(32,'B2','paper','L05 Berndt–Galway 2000','',0);
INSERT INTO "sources" VALUES(33,'B3','conversation','response 1','§7 R06',0);
INSERT INTO "sources" VALUES(34,'B3.1','conversation','response 1','§7 B3',0);
INSERT INTO "sources" VALUES(35,'B4','conversation','response 1','§1.1',0);
INSERT INTO "sources" VALUES(36,'B4','paper','L06 Helou–Haddad 2008','',0);
INSERT INTO "sources" VALUES(37,'B5','conversation','response 1','§4',0);
INSERT INTO "sources" VALUES(38,'B5.1','conversation','response 1','§4.2',0);
INSERT INTO "sources" VALUES(39,'B5.2','conversation','response 1','§10',0);
INSERT INTO "sources" VALUES(40,'B5.3','conversation','response 1','§4.2',0);
INSERT INTO "sources" VALUES(41,'B5.4','conversation','response 1','§4.3',0);
INSERT INTO "sources" VALUES(42,'B5.5','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(43,'B5.5','paper','L23 Stevenhagen 1995','',0);
INSERT INTO "sources" VALUES(44,'C','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(45,'C1','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(46,'C2','conversation','response 1','§9',0);
INSERT INTO "sources" VALUES(47,'C2','paper','L21 Lehmer 1964','',0);
INSERT INTO "sources" VALUES(48,'C3','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(49,'C4','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(50,'C5','conversation','response 1','§1.3',0);
INSERT INTO "sources" VALUES(51,'C5.1','conversation','response 1','§1.3',0);
INSERT INTO "sources" VALUES(52,'C5.1','paper','L16 Bui–Pratt–Zaharescu 2023','Theorem 1.1',0);
INSERT INTO "sources" VALUES(53,'D','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(54,'D1','conversation','response 1','§5.4',0);
INSERT INTO "sources" VALUES(55,'D2','conversation','response 1','§7 D2',0);
INSERT INTO "sources" VALUES(56,'D2.1','conversation','response 1','§7 D2',0);
INSERT INTO "sources" VALUES(57,'D3','conversation','response 1','§1.3',0);
INSERT INTO "sources" VALUES(58,'D3.1','conversation','response 1','§9',0);
INSERT INTO "sources" VALUES(59,'D4','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(60,'D5','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(61,'E','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(62,'E1','conversation','response 1','§7 E1',0);
INSERT INTO "sources" VALUES(63,'E1.1','conversation','response 1','§7 E1',0);
INSERT INTO "sources" VALUES(64,'E1.1','paper','L03 Overholt 1993','',0);
INSERT INTO "sources" VALUES(65,'E2','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(66,'E3','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(67,'E4','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(68,'E5','conversation','response 1','§1.2',0);
INSERT INTO "sources" VALUES(69,'E5','paper','L15 Takeda 2021','',0);
INSERT INTO "sources" VALUES(70,'F','conversation','response 1','§2',0);
INSERT INTO "sources" VALUES(71,'F1','conversation','response 1','§3',0);
INSERT INTO "sources" VALUES(72,'F2','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(73,'F3','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(74,'F4','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(75,'F4.1','conversation','response 1','§8',0);
INSERT INTO "sources" VALUES(76,'F4.1','paper','L19 Takeda 2026','',0);
INSERT INTO "sources" VALUES(77,'F5','conversation','response 1','§1.2',0);
INSERT INTO "sources" VALUES(78,'G','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(79,'G1','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(80,'G2','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(81,'G3','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(82,'G4','conversation','response 1','§11',0);
INSERT INTO "sources" VALUES(83,'G5','conversation','response 1','§5.5',0);
INSERT INTO "sources" VALUES(84,'P','web','google-deepmind/formal-conjectures, FormalConjectures/ErdosProblems/398.lean','Erdos398.erdos_398 at 7db2ea3b',1);
INSERT INTO "sources" VALUES(85,'P2','web','github.com/jhg023/brocard (Epstein–Glickman 2020)','README',0);
INSERT INTO "sources" VALUES(86,'P2','paper','L05 Berndt–Galway 2000','',0);
INSERT INTO "sources" VALUES(87,'A6.5','script','scripts/arithmetic/pell_fundamental.py','results/2026-12-06-pell-fundamental',0);
INSERT INTO "sources" VALUES(88,'B5.4','script','scripts/modular/character_sieve.py','results/2026-12-06-character-sieve',0);
INSERT INTO "sources" VALUES(89,'P3','conversation','response 2','response',0);
INSERT INTO "sources" VALUES(90,'P4','conversation','response 2','WILSON.md',0);
INSERT INTO "sources" VALUES(91,'A3.4','conversation','response 2','lean/Negative',0);
INSERT INTO "sources" VALUES(92,'A5.3','conversation','response 2','ANALYTIC A.1',0);
INSERT INTO "sources" VALUES(93,'A5.3','paper','L26 Sander 1992, J. Reine Angew. Math. 430','Theorem 3, p. 14',0);
INSERT INTO "sources" VALUES(94,'A5.3','paper','L13 Berend–Harmse 2006','§5',0);
INSERT INTO "sources" VALUES(95,'A5.4','conversation','response 2','PELL P3',0);
INSERT INTO "sources" VALUES(96,'A5.4','paper','L31 Thorner–Zaman 2019','Theorem 1.4',0);
INSERT INTO "sources" VALUES(97,'A6.6','conversation','response 2','lean/IndexTwo',0);
INSERT INTO "sources" VALUES(98,'A6.7','conversation','response 2','lean/IndexTwo',0);
INSERT INTO "sources" VALUES(99,'A6.8','conversation','response 2','lean/IndexTwo',0);
INSERT INTO "sources" VALUES(100,'A6.9','conversation','response 2','lean/IndexTwo',0);
INSERT INTO "sources" VALUES(101,'A6.10','conversation','response 2','lean/IndexTwo',0);
INSERT INTO "sources" VALUES(102,'A6.11','conversation','response 2','RESIDUAL',0);
INSERT INTO "sources" VALUES(103,'A6.12','conversation','response 2','lean/Negative',0);
INSERT INTO "sources" VALUES(104,'A6.13','conversation','response 2','PELL P1',0);
INSERT INTO "sources" VALUES(105,'A6.13','paper','L28 Breusch 1932 (the assumed prime theorem)','',0);
INSERT INTO "sources" VALUES(106,'A6.14','conversation','response 2','notes/weighted-pell-index',0);
INSERT INTO "sources" VALUES(107,'A6.14','paper','L26 Sander 1992','Theorem 3, p. 14',0);
INSERT INTO "sources" VALUES(108,'A6.14','paper','L27 Ma Yicen 2026 preprint','Theorem 1.1',0);
INSERT INTO "sources" VALUES(109,'A6.15','conversation','response 2','PELL P1',0);
INSERT INTO "sources" VALUES(110,'A6.16','conversation','response 2','PELL P5',0);
INSERT INTO "sources" VALUES(111,'A6.17','conversation','response 2','PELL P4',0);
INSERT INTO "sources" VALUES(112,'A6.17','paper','Montgomery–Vaughan, Multiplicative Number Theory I','Corollary 11.19',0);
INSERT INTO "sources" VALUES(113,'A6.18','conversation','response 2','ANALYTIC A.6',0);
INSERT INTO "sources" VALUES(114,'A6.19','conversation','response 2','ANALYTIC A.3',0);
INSERT INTO "sources" VALUES(115,'A6.19','script','scripts/arithmetic/ed02/index_two_capacity.py','results/2026-12-06-even-index',0);
INSERT INTO "sources" VALUES(116,'A6.20','conversation','response 2','RESIDUAL',0);
INSERT INTO "sources" VALUES(117,'A6.21','conversation','response 2','PELL P7',0);
INSERT INTO "sources" VALUES(118,'B3.2','conversation','response 2','WILSON',0);
INSERT INTO "sources" VALUES(119,'B3.3','conversation','response 2','WILSON',0);
INSERT INTO "sources" VALUES(120,'B3.4','conversation','response 2','WILSON',0);
INSERT INTO "sources" VALUES(121,'B3.4','paper','L42 Crandall–Dilcher–Pomerance 1997','',0);
INSERT INTO "sources" VALUES(122,'B5.6','conversation','response 2','lean/Characters',0);
INSERT INTO "sources" VALUES(123,'B5.7','conversation','response 2','CHARACTERS C1',0);
INSERT INTO "sources" VALUES(124,'B5.8','conversation','response 2','CHARACTERS C2.1',0);
INSERT INTO "sources" VALUES(125,'B5.8','paper','L33 Stevenhagen 2022','Theorem 3.1, Lemma 4.2',0);
INSERT INTO "sources" VALUES(126,'B5.9','conversation','response 2','CHARACTERS C2',0);
INSERT INTO "sources" VALUES(127,'B5.9','script','scripts/modular/ed02/projection.py','results/2026-12-06-character-lifts',0);
INSERT INTO "sources" VALUES(128,'B5.10','conversation','response 2','CHARACTERS C2',0);
INSERT INTO "sources" VALUES(129,'B6','conversation','response 2','CHARACTERS C3',0);
INSERT INTO "sources" VALUES(130,'B6.1','conversation','response 2','CHARACTERS C4',0);
INSERT INTO "sources" VALUES(131,'B6.1','paper','L32 Sobolewski 2019, Acta Arith. 191','Proposition 3 (preprint)',0);
INSERT INTO "sources" VALUES(132,'B6.2','conversation','response 2','CHARACTERS C3',0);
INSERT INTO "sources" VALUES(133,'B6.2','script','scripts/modular/ed02/character_lifts.py','results/2026-12-06-character-lifts',0);
INSERT INTO "sources" VALUES(134,'B6.3','conversation','response 2','CHARACTERS C6',0);
INSERT INTO "sources" VALUES(135,'B6.3','paper','L45 Howe–Huffman–Kohlmeyer–Kruer 2026 preprint','Theorem 1.1',0);
INSERT INTO "sources" VALUES(136,'C5.2','conversation','response 2','notes §4',0);
INSERT INTO "sources" VALUES(137,'D2.2','conversation','response 2','ANALYTIC A.4',0);
INSERT INTO "sources" VALUES(138,'D3.2','conversation','response 2','ANALYTIC A.4',0);
INSERT INTO "sources" VALUES(139,'D3.3','conversation','response 2','ANALYTIC A.4',0);
INSERT INTO "sources" VALUES(140,'G6','conversation','response 2','CHARACTERS C4',0);
COMMIT;
