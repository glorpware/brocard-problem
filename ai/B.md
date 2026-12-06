id=B status=heuristic (modular) branch=branches/B-modular.md
B1.1 F eventual_local_square: 0<M<=n -> (n!+1)%M = 1%M
B3 h: q=n+k prime => n! ≡ (-1)^k/(k-1)!; need (k-1)!((k-1)!+(-1)^k) QR or 0 mod q. k=2,3 -> (2/q); 4,5,6 -> 42,138,30 (q=11 exc)
B3.1 conj: controlled witness prime for every large nonsolution
B5.1 h (R01): y_i=1 iff block i of n!/4 in b; Legendre rows S_i+(T_i+c_i)y_i=0 over F2; 2-block: chars mod 4, 8. ker={0} => not square
B5.2 F binary_character_linearization. B5.3 F n8_matrix_trivial (rows assumed)
B5.4 h: n=4..500 ker={0} iff n∈{8,9,13,27}; enumerated 363 (dim<=12), solutions only 4,5,7; n=500: 95 vars, nullity 17. scripts/modular/character_sieve.py
B5.5 speculation: Rédei matrices
todo: referee B3,B5.1; formalize matrix from legendreSym; 2nd method for B5.4
