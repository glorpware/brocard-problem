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
INSERT INTO "claims" VALUES('A6.5',5,'Pell experiment up to n = 1000','heuristic','For 29 ≤ n ≤ 1000 the fundamental solution already exceeds √(n!+1).','A-arithmetic.md',NULL,NULL,NULL,NULL,1);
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
CREATE TABLE computations (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    range_checked TEXT NOT NULL,
    method_a TEXT NOT NULL,
    method_b TEXT NOT NULL,
    results TEXT NOT NULL DEFAULT '',
    computed_on TEXT NOT NULL
);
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
COMMIT;
