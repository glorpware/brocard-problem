id=A status=heuristic (arithmetic reformulations) branch=branches/A-arithmetic.md
A1.1 F solution_iff_consecutive: 2<=n: IsSolution n m <-> ∃a, n!=4a(a+1) ∧ m=2a+1. helpers solution_odd, consecutive_coprime
A3.1 F prime_power_partition: p prime, gcd(a,b)=1, p^e|ab -> p^e|a ∨ p^e|b
A3.2 h: log(b/a)=Σ±e_p log p must be ~2/sqrt(n!); 2^π(n) choices
A3.3 conj: m^2-1 with prime support exactly first r primes: 28 solutions (L07 unread)
A4.1 F full_modulus_exact: ℤ, 1<=a, 2<=b, ab|b-a-1 -> b=a+1
A4.2 h (R02): discrete logs mod each p^e: linear congruences, y∈{0,1}, y≠0 <=> solution
A5, A5.1 F: unique kernel and coefficient. |log D_n − n log 2| ≤ 16 log(2) √n (independent proof, L20 unread). A5.2 h: D_n=D_m, m>n => m=n+1 square (Erdos-Selfridge)
A3.4 F factorial_valuation_one_upper_half: p prime, n/2<p<=n => v_p(n!)=1
A5.3 h: E(n)=prod of even-exponent blocks, log E=(1/2+o(1))log n! (Sander Thm3; read for A11, printed proof has a gap)
A5.4 h: large solutions: sf(a)>n^δ, sf(b)=1 or >n^δ (Thorner-Zaman)
Pell items: ai/A6.md
todo: referee A4.2,A5.3,A5.4; read L20
A5.5 F kernel_square_classes (p||a(a+1): a=cu² => -c □ mod p; a+1=cu² => c □)
A5.6 h unknown solutions: sf(a)>600, sf(b)=1 or >600 (L50 unread). A5.7 h (computed, scripts removed) inert p in (n/2,n], |d|<=600, 1001..1.6e10
sub-digests: ai/A6.md A7.md A8.md A9.md
sub-digests also: A10.md; A11: ai/A11.md; joint support, growing profiles, exact cells; .5 D same Pell field
A10.51–59: Dirichlet GRH, sharp signed local classification n≥8. Primes through n plus 39200 (signed) or 288 (upper). See ai/A10.58.md.
