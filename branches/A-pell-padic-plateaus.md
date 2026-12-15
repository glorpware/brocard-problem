# Pell plateau continuation: p-adic L-values and CRT moment certificates

Continuation of 28fba1fcf3b4c1f52604a40dde41644f0eef2dfd, original main base fbbc55d9492c906d889f8704c818c675826cd9e4. No abc or GRH. New deductions are written proofs pending independent hostile review, hence heuristic under repository rules; executed finite comparisons are computed, and external theorem inputs published. No novelty or expanded Brocard search range claimed.

## A6.57 Published quadratic p-adic class number formula

For squarefree D>1, let Delta be the fundamental discriminant of Q(sqrt(D)), chi its primitive real quadratic character, xi>1 a generator of maximal-order units modulo sign, and h the ordinary maximal-order class number. Normalize v_p(p)=1 and use the Iwasawa logarithm. The classical formula, for any prime p, is

$$
L_p(1,\chi)=(1-\chi(p)/p)\frac{2h\log_p\xi}{\sqrt{\Delta}}.
$$

Washington, Introduction to Cyclotomic Fields, Theorem 5.24, as quoted in Fellini, arXiv:2410.20934v3, Theorems 2.3 and 2.6 (https://arxiv.org/abs/2410.20934). For p=2 see Kazalicki, 2-adic and 3-adic part of class numbers and properties of central values of L-functions, Acta Arithmetica 147 (2011), 51–72, pp.70–71 (https://doi.org/10.4064/aa147-1-3, author PDF https://web.math.pmf.unizg.hr/~mkazal/reprints/values.pdf). Kazalicki gives the displayed dyadic formula for squarefree $D\equiv1\pmod4$. The general dyadic formula appears on p. 1244 of [Shanks, Sime and Washington (1999), §1](https://doi.org/10.1090/S0025-5718-99-01046-7). This input is used symbolically, not to evaluate a regulator.

## A6.58 Published regularized measure and interpolation

Knospe and Washington, Dirichlet series expansions of p-adic L-functions, Abh. Math. Semin. Univ. Hambg. 91 (2021), 325–334, equation (2), Theorem 3.1, https://doi.org/10.1007/s12188-021-00244-0, give the regularized Bernoulli measure. Choose c>=2 prime to p Delta with chi(c)=-1 (exists by CRT). Write $d=\Delta/p^{v_p(\Delta)}$. Take $F=dp^j$ divisible by $\Delta$ and by $p$ (by four for $p=2$). For $0\le a<F$, the cylinder weight is

$$
E_{1,c}(a+F X)=(c-1)/2-\lbrace-aF^{-1}\rbrace_c,
$$

where braces take the least nonnegative residue modulo c. At s=1 their integral expression specializes to

$$
-2L_p(1,\chi)=\int\frac{\chi(a)}a\thinspace dE_{1,c}(a)
$$

over p-adic units with the tame conductor component; nonunits at tame conductor primes contribute zero. For integer m>=1 the Kubota–Leopoldt interpolation (Fellini, Theorem 2.3) is

$$
L_p(1-m,\chi)=-(1-\psi(p)p^{m-1})B_{m,\psi}/m,
$$

where psi is the primitive character underlying chi omega^{-m}. These give distinct computation routes.

## A6.59 Exact valuation and class-number plateau bridge (written proof)

Write n!=D s^2, u=v_2(s), w_p=v_p(s). Let H=h^+(Delta) be the maximal narrow class number, H0=h^+(4D), eta=xi^a the maximal-order positive norm-one generator (a=1 or 2), and epsilon=eta^e the integer-order positive norm-one generator. H=2h/a. If D not congruent to 1 mod4, e=1; otherwise the conductor-two class formula gives e=(2-chi(2))H/H0. As in A6.46, e=1 except possibly for D=5 mod8, when e is 1 or 3. Set ell_p=v_p(L_p(1,chi)).

Suppose beta=x+y sqrt(D)=epsilon^k is a positive integral norm-one unit with v_p(y)=w>0. The exact identity beta^2-1=2y sqrt(D) beta gives valuation v_p(2)+w+v_p(D)/2, strictly greater than 1/(p-1) for every prime, including 2. On this ball the logarithm has the same valuation as its argument minus one (first term dominates); division by 2 then gives

$$
v_p(\log_p\beta/\sqrt D)=w.
$$

Since log_p(beta)=a e k log_p(xi), the published formula yields

$$
L_p(1,\chi)=(1-\chi(p)/p)\frac{H\log_p\beta}{ek\sqrt\Delta}.
$$

For odd p, sqrt(Delta)/sqrt(D) is a unit. The Euler factor has valuation 0 when p divides D and -1 otherwise. For p=2 the combined valuation of the Euler factor divided by sqrt(Delta)/sqrt(D) is always -1 (even Delta: ratio 2; odd Delta: Euler loss); e is odd. Hence the exact locks are

$$
v_p(k)=w+v_p(H)-v_p(e)-[p\nmid D]-\ell_p\quad(p\text{ odd}),
$$

$$
v_2(k)=w+v_2(H)-1-\ell_2.
$$

These apply for w>0, in particular to a Brown unit with y=s. They also apply to the first scalar power epsilon^{r_p}, with w=b_p. In the 3-tower the first plateau at positive level is b_3 by A6.39; rank r_3 is prime to 3 when unramified and divides 3 when ramified. Consequently

$$
b_3=\ell_3-v_3(H)+v_3(e)+[3\nmid D]+v_3(r_3)
       \le\ell_3+1+[D\equiv5\bmod8].
$$

This includes D=6 mod9, with no assumption that a shallow local unit has a primitive logarithm. The positive coefficient valuation is crucial. The bound is not an assertion that the exceptional residue always has depth at most two. The orders O0=Z[sqrt(D)] and O_{3,j}=Z[3^j sqrt(D)] have discriminant 4D 3^{2j}; their absolute conductors are f0 3^j, f0=2 for D=1 mod4 and 1 otherwise. For odd ramified p>=5 one likewise gets b_p<=ell_p+1.

The dyadic genus divisor is 2^{omega(Delta)-1} | H (omega counts distinct primes). Thus independently certified L-valuations yield necessary divisors of the Brown exponent:

$$
B_2=2^{\max(0,u+\omega(\Delta)-2-\ell_2)},
$$

$$
B_p=p^{\max(0,w_p-\ell_p-[p\nmid D]-[p=3,\ D\equiv5\bmod8])}\quad(p\text{ odd}).
$$

A prime with w_p=0 is omitted. For a finite selection use lcm(B_p). A6.37's exact integer Chebyshev cap K (c=ceil(sqrt(D+1)); T_K(c)^2<=n!+1<T_{K+1}(c)^2) excludes the index when lcm(B_p)>K, including Pell index one. An upper bound for ell_p suffices; exact ell_p with independently counted H,e can instead give an impossible negative lock. A zero residue at chosen precision is inconclusive.

## A6.60 Independent finite character-sum family (written proof)

With F=lcm(Delta,p^t), t>=1 for odd p, the measure formula gives

$$
L_p(1,\chi)\equiv-\frac12\sum_{0\le a<F,\ p\nmid a}\chi(a)a^{-1}
  \left((c-1)/2-\lbrace-aF^{-1}\rbrace_c\right)\pmod{p^t}.
$$

The character and reciprocal are constant modulo p^t on each cylinder; the measure is integral. At 2 take F=lcm(Delta,2^{t+1}); c odd makes the weights integers, and compute the numerator modulo 2^{t+1} before dividing by 2. Integrality of L_2 follows from the lock applied to r_2: if r_2=1 then b_2>=1; if r_2=2 the seed y is odd, D=3 mod4 and x even by the norm equation mod4, giving b_2=v_2(2xy)>=2. Since v_2(H)>=0, ell_2>=0. These sums do not evaluate a real unit.

At odd p take m divisible by p^{t-1}. In the integral at s=1-m the integrand acquires a factor <a>^m congruent to 1 modulo p^t and the regularization factor is congruent to -2. This proves L_p(1-m,chi)=L_p(1,chi) mod p^t. Choose m=(p-1)p^{t-1}/2 or twice that integer; the first twist is quadratic by p*=(-1)^((p-1)/2)p and the second leaves chi unchanged. For the first, the primitive squarefree radicand is D p* if p does not divide D and D p*/p^2 otherwise. If f is its absolute fundamental discriminant (or Delta for the second), evaluate

$$
B_{m,\psi}/m=\frac1{mf}\sum_{a=0}^{f-1}\psi(a)
       \sum_{j=0}^m {m\choose j}B_j f^j a^{m-j}.
$$

Clear rational denominators; if their p-part is p^d compute the numerator mod p^{t+d}, divide that part and invert the prime-to-p denominator. Incorporate the Euler factor in the numerator BEFORE division. A split mirror Euler factor at m=1 may be zero: a prime-to-p mirror class number alone is not sufficient. At 3 use degrees 1,3,9,27 and companions 2,6,18,54; at 5 the first pair is 2,4.

Uniform family: if L_3(1,chi) mod 3^t is nonzero, ell_3<=t-1, so b_3<=t+1 and B_3>=3^{max(0,v_3(s)-t-1)}. For t=1,2,3,4 the respective thresholds N=24,30,36,42 suffice for every n>=N satisfying the nonzero-residue condition. For six initial indices N through N+5, Legendre's formula gives 3^{v_3(s)-t-1}>n; advancing by six increases v_3(s) by at least 1, and n+6<3n. Combine with K<n (A6.40). Individual exclusions use actual divisor and exact K. No requirement of prime-to-three mirror class number or omission of D=6 mod9, but no infinitude of membership proved.

## A6.61 CRT compression of the sums (written proof and implementation)

For a fundamental quadratic character of modulus f=AB split signed prime discriminants into coprime blocks. Each residue is uniquely a=(Bi+Aj) mod f, 0<=i<A, 0<=j<B. Its character is chi_A(B) chi_B(A) chi_A(i) chi_B(j). The sole wrap is at J(i)=ceil((f-Bi)/A): use P(Bi+Aj) below, P(Bi+Aj-f) above, for cleared polynomial P. Precompute coefficients of P(z+Aj) in j for each z mod working modulus M. Sweep i in descending order; J(i) is monotone, so maintain prefix moments sum_{j<J(i)} chi_B(j) j^r mod M, and total moments. Each row is exact from the two sets of moments. Excluding character tables and factorization this uses O(M m^2+(A+B)m) modular operations for polynomial degree m. The character table build multiplies residue tables for prime-discriminant factors; split uses exhaustive subset search in the number of factors. Greedily assigning factors to the smaller block ensures the larger/smaller ratio <= maxfactor, so A+B<=2 sqrt(f maxfactor); the exhaustive best split is no worse. Not a polynomial-in-log(f) algorithm.

The measure code uses a distinct compression. Put all p-power of F in A so B is a unit mod reciprocal modulus M. The inverse of a mod M depends only on i, while weight depends on j mod c and whether the same wrap occurs. Maintain prefix sums of chi_B(j) by residue mod c. Precompute the weight(z,r). This uses O(cA+B) summation operations after character, weight and inverse preparation (O(c^2) weight entries; inverses via modular powering) and splitting. No uniform bound on the search for c is claimed. The literal direct replay uses (a-c*(c^{-1}a mod F))/F+(c-1)/2 and extended Euclidean inversion instead. Bernoulli code uses quadratic residue tables; measure code uses Kronecker reciprocity. Neither evaluates a regulator or Pell coefficient.

The code uses signed 64-bit C++ with wider modular products; its intended domain is the stated finite inputs and small precision. Larger cases require explicit overflow bounds or multiprecision, as well as a better factorization/split routine. No unrestricted complexity or overflow-safety theorem.

## A6.62 Executed finite evidence

All 4<=n<=55 tested at 3 with successive precision until first nonzero residue, up to 81. Odd and even Bernoulli degrees agreed; literal direct sums checked for specified small mirror discriminants. A separate regularized-measure computation agreed on all 92 row/precision residues. Verification recomputes factorial kernels by exact division of n! and the Chebyshev bracket using the binomial identity, not generating recurrence. At 2, 14 indices 4..17 checked with CRT measure and a different regularization parameter in the literal measure calculation. At 5, n=15,16 checked by both Bernoulli degrees and measure. See docs/data/A6-padic-census.csv. Columns t,residue describe the first nonzero residue modulo 3^t; earlier precisions zero. B3 uses only v_p(H)>=0 and conductor loss. Combined uses lcm of available conservative divisors. Negative overshoot values indicate separate exact locks below.

Triadic alone: 40 indices, namely 9,13 and every 18..55. n=23, D=4056234=6 mod9 has L3=6 mod9, B3=27>K=3; n=27, D=312018=6 mod9 has L3=9 mod27, B3=81>K=4; n=34 has L3=54 mod81, B3=81>K=4. Largest tested n=55, D=136583760727865, has L3=2 mod3 and B3=531441>K=5. This covers additional cases beyond A6.47, both exceptional ramified cases and positive ell.

Dyadic data (n,u,omega(Delta)-2,t,residue,ell2,B2,K):
4,1,0,2,2,1,1,1
5,1,1,3,4,2,1,1
6,2,-1,2,2,1,1,2
7,2,1,3,4,2,2,2
8,3,1,3,4,2,4,2
9,3,1,3,4,2,4,2
10,4,0,4,8,3,2,4
11,4,0,4,8,3,2,3
12,5,2,5,16,4,8,3
13,5,3,5,16,4,16,2
14,5,2,6,32,5,4,3
15,5,2,8,128,7,1,3
16,7,2,8,128,7,4,3
17,7,3,6,32,5,32,3

Quintic data: n=15 and 16 both D=1430, w5=1, L5=3 mod5, B5=5, K=3.

## A6.63 Exact overshoot and joint certificate (written deductions)

At n=10, B2=2 and B3=3 each fail the strict individual cap K=4. Together they require 6|k, excluding all 1<=k<=4. For n=6 and 11 exact triadic locks require independent narrow class numbers. Two enumerations (coefficient sweep vs divisor pairs) and ordinary cycle parity vs direct two-step orbits give:

Delta=5: H=1, cycle [(1,1)].
Delta=20: H0=1, cycle [(1,4)].
Delta=77: H=2, cycle [(1,7),(7,7)].
Delta=308: H0=2, cycle [(1,16),(13,16),(4,10),(7,14),(4,14),(13,10)].

Pairs represent reduced states (a,b), c=(b^2-Delta)/(4a). For both D=5 and D=77, chi(2)=-1, hence e=3. At n=6, w3=1, ell3=0, v3(H)=0; the exact lock gives v3(k)=1-1-1-0=-1. At n=11, w3=2, ell3=1, v3(H)=0, again v3(k)=2-1-1-1=-1. These are exact overshoots, not failures of the bound alone. Combined finite arithmetic flags 49 of 52 indices, leaving only 4,5,7 admissible. That conclusion is a deduction from A6.59 pending independent review, not a formalized theorem.

## Reproduction and limitations

Run from checkout root. Five source blobs identical to locally tested copies. The initial padic_scan.py docstring predates the final subdirectory layout; use the commands here instead.

    P=scripts/arithmetic/pell_padic
    g++ -O3 -std=c++17 "$P/padic_moments.cpp" -o /tmp/padic_moments
    g++ -O3 -std=c++17 "$P/padic_measure.cpp" -o /tmp/padic_measure
    python3 -B "$P/padic_scan.py" /tmp/padic_moments 55 > /tmp/scan55.json
    python3 -B -O "$P/final_scan.py" /tmp/padic_moments /tmp/padic_measure /tmp/scan55.json > /tmp/final55.json
    sha256sum /tmp/scan55.json /tmp/final55.json

Expected hashes from executed runs:

    283fbec907e82eef4a97bfd654a33530c0f04692087072e9d32da5e7d454bb9c  scan55.json
    bc782e81b586c4bc41d83a0d31d81ff8b3c359b4637659789d4c4991849ec171  final55.json

The compact census and the complete [producer output](../docs/data/A6-padic-scan55.json) and [combined verifier output](../docs/data/A6-padic-final55.json) are committed. Both outputs matched fresh replays byte for byte at closeout; use cmp against the corresponding tracked file. See the [final handoff](../docs/research/A6-plateau-final-handoff.md) for the scope of the audit. The integration replay checked the complete precision and valuation chains before evaluating exclusions. The pinned Lean toolchain verified the two elementary divisibility and sign lemmas in the standalone file. The written deductions A6.59–61 and A6.63 retain heuristic status. [Integration review](../docs/research/evening-integration-2026-12-10.md)

Main unresolved target: a uniform bound on ell_3 (or at least one normalized ell_p) along factorial discriminants. Nonzero residues at fixed precision certify subfamilies without real-unit calculation; general distribution results for quadratic characters are not enough to prove the needed distribution on this dependent factorial sequence. Subtracting independently certified odd-primary class-number divisors from ell_p is a further target. Worst-case complexity remains exponential in n despite CRT compression.
