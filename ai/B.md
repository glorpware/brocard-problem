id=B status=heuristic (modular) branch=branches/B-modular.md
B1.1 F eventual_local_square: 0<M<=n -> (n!+1)%M = 1%M
B3 F: q=n+k prime => n! ≡ (-1)^k/(k-1)!; need (k-1)!((k-1)!+(-1)^k) QR or 0 mod q. k=2,3 -> (2/q); 4,5,6 -> 42,138,30 (q=11 exc)
B3.1 conj: controlled witness prime for every large nonsolution
B5.1 h (R01): y_i=1 iff block i of n!/4 in b; Legendre rows S_i+(T_i+c_i)y_i=0 over F2; 2-block: chars mod 4, 8. ker={0} => not square
B5.2 F binary_character_linearization. B5.3 F n8_matrix_trivial (rows assumed)
B5.4 h: n=4..500 ker={0} iff n∈{8,9,13,27}; enumerated 363 (dim<=12), solutions only 4,5,7; n=500: 95 vars, nullity 17. scripts/modular/character_sieve.py
B5.5 speculation: Rédei matrices
B3.2 F arbitrarily late n, all n+j (1≤j≤H) composite divisors of n!. B3.5 F every composite 2≤m≤2n divides n! when n≥8.
B3.3 computed least uniform prime window on 0..100000 outside {4,5,7}: 215, unique at 99888. B3.4 h q=n+1 Wilson condition.
B3.6 D: in [X,2X) ≥ X−H(π(2X+H)−π(X))−O(X^(33/34)) actual nonsolutions with n!+1≡1 for all positive moduli m≤n+H. H=o(log X): density 1. H=floor(c log X), 0<c<1: liminf ≥1−c.
B3.7 computed: first width-256 failure n=462915, first witness 463181 (+266); two first-witness tables agree. B3.8 F: individual nonsolution passes all moduli up to n+265; offset 266 excludes.
B5.6 F Characters.assignment_row. B5.7 h projection d=sf(b), d=1<=>even index; B5.8 h 4-rank 0 => even; B5.9 h ker0 for 475..4000 (last exc 474); B5.10 h unramified rows alone leave >=(2log2-1)π(n)
B6.1 h fixed even H: false splits (b<a) lower density>=1/(2H); B6.2 h order|60 exact to 350, false b=2^780 at 787; B6.3 h conditional density 1 (preprint)
todo: referee B5.1,B5.7,B6.1; formalize matrix from legendreSym
B5.11 h #classes of sf(b) <= |C/(2C+C[2]+S_n)|; only n=58 survives to 100
B8.28 derived: a prefix of odd-exponent blocks recovers the possible omitted cofactor. Prime cutoff n^o(1); .30/.31 leave n=7 through 10000. ai/B8.md
sub-digests: ai/B7.md B8.md
B3.9–11: (D−1)/2 fixed-width coefficient; GRH logarithmic first moment c/2; individual prime ≤3(log(n!+1))². See B-witness-scales.md.
B3.12–14: polynomial Jacobi probes, simultaneous blind spots (.13 h, Harman unread) and finite union; B-quadratic-probes.md.
B3.15 conjecture: Dirichlet GRH, hypothesis of B3.10–11, E3.5–6, T1.12 and A10.51–52, .56, .58.
B1.2 D all n-smooth moduli locally soluble. B3.16 refuted universal (n,2n] witness: .18 D n=12,15,23 pass every 2n-smooth modulus yet nonsquare. .17 D odd-prime test v even + square unit, otherwise first failure p^(v+1). .19 C 72576 profiles to1000; .20 h Lean-checked cubic core, p47 at23 and p563 at562. B-local-power-audit.md.
B3.1 nonsolution premise controls certificate cost, not classification.
