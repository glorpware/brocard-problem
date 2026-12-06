id=A status=heuristic (arithmetic reformulations) branch=branches/A-arithmetic.md
A1.1 F solution_iff_consecutive: 2<=n: IsSolution n m <-> ∃a, n!=4a(a+1) ∧ m=2a+1. helpers solution_odd, consecutive_coprime
A3.1 F prime_power_partition: p prime, gcd(a,b)=1, p^e|ab -> p^e|a ∨ p^e|b
A3.2 h: log(b/a)=Σ±e_p log p must be ~2/sqrt(n!); 2^π(n) choices
A3.3 conj: m^2-1 with prime support exactly first r primes: 28 solutions (L07 unread)
A4.1 F full_modulus_exact: ℤ, 1<=a, 2<=b, ab|b-a-1 -> b=a+1
A4.2 h (R02): discrete logs mod each p^e: linear congruences, y∈{0,1}, y≠0 <=> solution
A5.1 h: log D_n = n log2 + O(sqrt n) (Broughan L20 unread). A5.2 h: D_n=D_m, m>n => m=n+1 square (Erdos-Selfridge)
A6.1 F exists_pell_solution: IsSolution n m, n!=D y^2 -> ∃s:Pell.Solution₁ D, s.x=m, s.y=y
A6.2 h: k < log(2sqrt(n!+1))/log(2sqrt D). A6.3 h: d|k, t=x_{k/d}: n!=(t^2-1)U_{d-1}(t)^2
A6.4 conj Q01: x1(D_n)>sqrt(n!+1) eventually => finiteness
A6.5 h: n=4..1000: 977 too large, 6 y1∤Y, 11 no power, 3 sol (k=1,1,2); all n>=29 too large. scripts/arithmetic/pell_fundamental.py
todo: referee A4.2,A6.2,A6.3; 2nd method for A6.5; read L20, L22
