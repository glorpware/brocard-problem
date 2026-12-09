L053 | pp 1-13 of 13 | done

# The Next to Last Case of a Factorial Diophantine Equation

## Results

[p. 1] The equation

(1.1) n! + 1 = x^2

has integer solutions (n,x) = (4,5), (5,11), (7,71) (cf. [1]); the paper states the conjecture that these are the only integer solutions. [note: the three listed x are positive; for signed x, (1.1) is invariant under x -> -x.] The general equation

(1.2) n! + 1 = x^m

has no integer solutions for integer m > 1 except possibly m = 2 or 4, by [2]; for m = 4, [2] proves finiteness but gives no effective bound.

[p. 1] Main result:

(1.3) n! + 1 = x^4

has no integer solutions. Sections 2–5 exclude n > 27,182; §6 excludes n <= 27,182. Together with [2], this leaves only m = 2 in (1.2). [note: the last sentence of §1 literally says (1.2) has no solutions, although (1.1) is its m = 2 case and the same page lists solutions to (1.1).]

## Notation

[p. 2] n,x,m are the equation variables; x also denotes the real or integer summation cutoff in §§2–3,5. p denotes a prime, ν a positive integer in prime-power sums; sums over integer arguments start at 1 unless indicated otherwise. μ is the Möbius function; (a,b) is gcd; log is natural; floor(z) is the paper's [z], {z} = z - floor(z).

(2.1) χ(n) = 0 if n even; 1 if n ≡ 1 (mod 4); -1 if n ≡ -1 (mod 4) (nonprincipal real character modulo 4).

(2.2) L_0 = sum_(n>=1) χ(n)/n = π/4 (convergent; [4]).

[p. 4] Λ(n) = log p if n = p^a is a prime power, Λ(n) = 0 otherwise.

[p. 5] L_1 is the convergent sum in (3.4); Q(x) and β are given by (2.4)–(2.5).

[p. 8] α_p is the exponent of p in n! (4.2).

[p. 11] ψ(x) = sum_(m<=x) Λ(m).

## Proofs

[p. 1] §1. Main result (1.3): see Lemma 4.1 and §§5–6.

### §2. Lower bound for a special character sum

[p. 2] Target for sufficiently large x, with explicit α:

(2.3) L_0 sum_(n<=x) χ(n)μ(n)/n >= α.

[p. 2] **Lemma 2.1.** For

(2.4) Q(x) = sum_(n<=x,(n,2)=1) |μ(n)|,

for all x >= 10^4,

(2.5) Q(x)/x <= 4/π^2 + 0.0075 = β.

Proof:
- (2.a) Q(x) = sum_(n<=x,(n,2)=1) sum_(d^2|n) μ(d) = sum_(d<=sqrt(x),(d,2)=1) μ(d)(floor(x/d^2) - floor(x/(2d^2))) <= squarefree indicator and count of odd multiples of d^2 (identity).
- [p. 3] |{z} - {z/2}| <= 1/2; apply to (2.a):

(2.6) Q(x) <= (x/2) sum_(d<=sqrt(x),(d,2)=1) μ(d)/d^2 + (1/2)Q(sqrt(x)).

- (2.b) sum_(d<=sqrt(x),(d,2)=1) μ(d)/d^2 = sum_((d,2)=1) μ(d)/d^2 - sum_(d>sqrt(x),(d,2)=1) μ(d)/d^2 = 8/π^2 - sum_(d>sqrt(x),(d,2)=1) μ(d)/d^2.
- (2.c) |sum_(d>sqrt(x),(d,2)=1) μ(d)/d^2| <= int_sqrt(x)^inf dQ(u)/u^2 <= 2 int_sqrt(x)^inf Q(u)/u^3 du <= partial summation.
- Substitute (2.b)–(2.c) in (2.6):

(2.7) Q(x)/x <= 4/π^2 + Q(sqrt(x))/(2x) + int_sqrt(x)^inf Q(u)/u^3 du.

- Apply the printed estimate Q(u) <= u/2 for u >= 4 to (2.7):

(2.8) Q(x)/x <= 4/π^2 + 3/(4sqrt(x)).

- (2.5) <= (2.8) for x >= 10^4.
- [note: the stated bound Q(u) <= u/2 for u >= 4 is false at u = 5, where (2.4) gives Q(5) = 3. The paper's derivation is preserved; (2.8) is not independently justified here.]

[p. 3] **Lemma 2.2.** For any real x >= 1,

(2.9) |sum_(n<=x) χ(n)/n - L_0| <= 1/x.

Proof:
- L_0 = sum_(n<=x) χ(n)/n + sum_(n>floor(x)) χ(n)/n <= (2.2) (identity).
- [p. 4] |sum_(n>floor(x)) χ(n)/n| <= 1/(floor(x)+1) < 1/x <= alternating tail of (2.1); hence (2.9).

[p. 4] **Lemma 2.3.** For all x >= 10^4,

(2.10) L_0 sum_(n<=x) χ(n)μ(n)/n >= 1 - β,

where β is given by (2.5).

Proof:
- Möbius convolution and multiplicativity of χ:

(2.11) sum_(n<=x) (χ(n)μ(n)/n) sum_(m<=x/n) χ(m)/m = 1.

- 1 <= L_0 sum_(n<=x) χ(n)μ(n)/n + (1/x)sum_(n<=x,(n,2)=1) |μ(n)| <= (2.9) at x/n, (2.11).
- By (2.4),

(2.12) 1 <= L_0 sum_(n<=x) χ(n)μ(n)/n + Q(x)/x.

- (2.10) <= (2.12), (2.5) for x >= 10^4.

### §3. The difference between the progressions

[p. 5] **Lemma 3.1.** For all integers x >= 10^4,

(3.1) (1/x)sum_(n<=x,(n,2)=1) |μ(n)| log(x/n) <= β + 0.0075,

where β is given by (2.5).

Proof:
- Summation by parts for all positive integers x:

(3.2) Q(x) log(1+1/x) + sum_(n<=x,(n,2)=1) |μ(n)| log(x/n) = sum_(d=1..x) Q(d) log(1+1/d).

- Nonnegativity and log(1+1/d) <= 1/d:

(3.3) sum_(n<=x,(n,2)=1) |μ(n)| log(x/n) <= sum_(d=1..x) Q(d)/d.

- (3.a) sum_(d=1..x) Q(d)/d <= sum_(d=1..x) (4/π^2 + 3/(4sqrt(d))) <= (4/π^2)x + (3/2)sqrt(x) <= x(β + 0.0075) for x >= 10^4 <= (2.8), (2.5).
- (2.8) was derived for x >= 16; the paper states it is directly verifiable for 1 <= x < 16.
- (3.1) <= (3.3), (3.a).

[p. 5] **Lemma 3.2.** The sum

(3.4) L_1 = sum_(n=1..inf) χ(n) log(n)/n

converges, and

(3.5) |L_1 - sum_(n<=x) χ(n) log(n)/n| < log(x)/x

for all real x >= e.

Proof:
- [p. 6] log(x)/x decreases for x >= e and tends to zero.
- |sum_(n>x) χ(n) log(n)/n| < log(floor(x)+1)/(floor(x)+1) < log(x)/x <= alternating series; yields convergence and (3.5).

[p. 6] **Lemma 3.3.** For all integers x >= e*10^4,

(3.6) sum_(n<=x) Λ(n)χ(n)/n <= 0.277.

Proof:
- (3.b) Λ(n) = sum_(d|n) μ(d) log(n/d).
- Apply (3.b) and multiplicativity of χ:

(3.7) sum_(n<=x) Λ(n)χ(n)/n = sum_(d<=x) (μ(d)χ(d)/d) sum_(m<=x/d) χ(m)log(m)/m.

- sum_(m<=z) χ(m)log(m)/m = 0 for z <= e; restrict outer sum in (3.7) to d <= x/e.
- x/d >= e on this range, so (3.5) implies

(3.8) sum_(n<=x) Λ(n)χ(n)/n <= L_1 sum_(d<=x/e) μ(d)χ(d)/d + (1/x)sum_(d<=x/e,(d,2)=1) |μ(d)| log(x/d).

- Bound the second term by extending its sum to d <= x and using (3.1); use L_1 < 0 (3.11) and (2.10) at x/e >= 10^4 for the first:

(3.9) sum_(n<=x) Λ(n)χ(n)/n <= (L_1/L_0)(1 - β) + β + 0.0075, for x >= e*10^4.

- 3.1415924 <= π <= 3.1415928 and L_0 = π/4 imply

(3.10) 0.7853981 <= L_0 <= 0.7853982.

- [p. 7] By (3.5), error of the first 50,000 terms of (3.4) is < 0.0002164; CDC 6600 sum = -0.1928437532. Allowing conservatively for roundoff:

(3.11) L_1 < -0.192.

- Numerical bounds:

(3.12) 0.40528470 <= 4/π^2 <= 0.40528476.

- 0.41278470 <= β <= 0.41278476, hence 1 - β >= 0.58721524 <= (2.5), (3.12).
- (L_1/L_0)(1 - β) + β + 0.0075 <= 0.277 <= (3.10)–(3.12); gives (3.6) by (3.9).

[p. 7] **Lemma 3.4.** For all integers x >= e*10^4,

(3.13) 2 sum_(n<=x,n≡1 (mod 4)) Λ(n)/n <= sum_(n<=x) Λ(n)/n - 0.41609.

Proof:
- (3.c) 2 sum_(n<=x,n≡1 (mod 4)) Λ(n)/n = sum_(n<=x,(n,2)=1) Λ(n)/n + sum_(n<=x) χ(n)Λ(n)/n <= (2.1) (identity).
- RHS of (3.c) <= sum_(n<=x) Λ(n)/n - log 2 + 0.000052 + 0.277 <= even prime powers (geometric sum) and (3.6), for integral x >= e*10^4.
- (3.13) <= preceding bound.

[p. 8] **Lemma 3.5.** For all integers x >= e*10^4,

(3.14) 2 sum_(n<=x,n≡1 (mod 4)) Λ(n)/n <= (1/x)sum_(n<=x) {x/n}Λ(n) + log(x!)/x - 0.41609.

Proof:
- For positive integers x, factorial identity (cf. [5]):

(3.15) log(x!) = sum_(n<=x) Λ(n) floor(x/n).

- Substitute z = floor(z)+{z}:

(3.16) log(x!)/x = sum_(n<=x) Λ(n)/n - (1/x)sum_(n<=x) {x/n}Λ(n).

- (3.14) <= (3.16), (3.13).

### §4. The imbalance in the distribution of primes

[p. 8] **Lemma 4.1.** If n! + 1 = x^4 and n >= e*10^4, then

(4.1) (1/n)sum_(m<=n) {n/m}Λ(m) >= 0.854.

Proof:
- Unique factorization:

(4.2) n! = prod_(p<=n) p^α_p.

- (4.a) (x^2 - 1)(x^2 + 1) = n! <= (1.3) (identity).
- [p. 9] x odd; v_2(x^2+1)=1, and all odd primes dividing x^2+1 are ≡ 1 (mod 4); odd prime factors of x^2-1 and x^2+1 are disjoint <= (4.a).
- Thus

(4.3) x^2 - 1 >= 2^(α_2-1) prod_(p<=n,p≡-1 (mod 4)) p^α_p,

(4.4) x^2 + 1 <= 2 prod_(p<=n,p≡1 (mod 4)) p^α_p.

- Compare x^2-1 and x^2+1, take logs:

(4.5) (α_2 - 1) log 2 + sum_(p<=n,p≡-1 (mod 4)) α_p log p <= log 2 + sum_(p<=n,p≡1 (mod 4)) α_p log p.

- Add sum_(p<=n,p≡1 (mod 4)) α_p log p to both sides, use (4.2):

(4.6) log(n!) <= log 4 + 2 sum_(p<=n,p≡1 (mod 4)) α_p log p.

- (4.b) α_p = sum_(p^ν<=n) floor(n/p^ν) <= n sum_(p^ν<=n) 1/p^ν.
- (4.6), (4.b), removing even powers of primes ≡ -1 (mod 4) from m ≡ 1 (mod 4):

(4.7) log(n!)/n <= (log 4)/n + 2 sum_(m<=n,m≡1 (mod 4)) Λ(m)/m - 2 sum_(p^(2ν)<=n,p≡-1 (mod 4)) (log p)/p^(2ν).

- For n >= e*10^4, restrict p <= 59 and sum the geometric series:
- (4.c) 2 sum_(p^(2ν)<=n,p≡-1 (mod 4)) (log p)/p^(2ν) >= 2 sum_(p<=59,p≡-1 (mod 4)) (log p)/(p^2-1) - 2 sum_(p<=59,p≡-1 (mod 4),p^(2ν)>n) (log p)/p^(2ν).
- [p. 10] (4.d) sum_(p<=59,p≡-1 (mod 4),p^(2ν)>n) (log p)/p^(2ν) <= sum_(p<=59,p≡-1 (mod 4),p^(2ν)>e*10^4) (log p)/p^(2ν) <= e^(-1)*10^(-4) sum_(p<=59,p≡-1 (mod 4)) (p^2/(p^2-1)) log p <= 0.00107.
- (4.e) 2 sum_(p<=59,p≡-1 (mod 4)) (log p)/(p^2-1) >= 0.44088.
- (4.c)–(4.e) give

(4.8) 2 sum_(p^(2ν)<=n,p≡-1 (mod 4)) (log p)/p^(2ν) >= 0.438.

- log(n!)/n <= (1/n)sum_(m<=n) {n/m}Λ(m) + log(n!)/n - 0.41609 - 0.438 + 0.00006 <= (4.7), (4.8), (3.14), (log 4)/n <= 0.00006 for n >= e*10^4.
- Cancel log(n!)/n and weaken the lower bound to 0.854 => (4.1).

### §5. Nonexistence of solutions for large n

[p. 10] To contradict (4.1), let r >= 1 be integer and consider integers m satisfying

(5.1) n/(1+1/r) < m <= n/(1+1/(r+1)).

- [p. 11] On (5.1),

(5.2) {n/m} <= 1/r.

- Use (5.2) for the partition of n/2 < m < n, {n/m} <= 1 for m <= n/2, {n/n}=0, and ψ(x) = sum_(m<=x) Λ(m):

(5.3) sum_(m<=n) {n/m}Λ(m) <= sum_(r=1..inf) (1/r)(ψ(((r+1)/(r+2))*n) - ψ((r/(r+1))*n)) + ψ(n/2).

- Summation by parts gives

(5.4) sum_(m<=n) {n/m}Λ(m) <= sum_(r=1..inf) ψ(((r+1)/(r+2))*n)/(r(r+1)).

- All arguments of ψ in (5.4) are >= (2/3)n. Suppose for all x >= x_0,

(5.5) ψ(x) <= Ax.

- For (2/3)n >= x_0, substitute (5.5) in (5.4), sum 1/(r(r+2)) to obtain

(5.6) sum_(m<=n) {n/m}Λ(m) <= (3/4)An.

- If (1.3) holds and n >= max(e*10^4,(3/2)x_0), then 0.854 <= (3/4)A <= (4.1), (5.6). Therefore

(5.7) A >= 1.1386.

- PNT gives x_0 with A < 1.1386; for an explicit x_0 use Chebyshev's method [5]: for x >= 1,

(5.8) ψ(x) <= (6/5)ax + (3 log x + 5)(log x + 1),

[p. 12] where

(5.9) a <= 0.9213.

- ψ(x) <= (1.1056)x + (3 log x + 5)(log x + 1) <= (1.1056 + (3 log x + 5)(log x + 1)/x)x <= (5.8), (5.9).
- (3 log x + 5)(log x + 1)/x < 0.033 for all x >= (2/3)e*10^4 (direct verification of bound).
- A < 1.1386 with x_0 = (2/3)e*10^4 <= preceding two bounds; contradicts (5.7).
- (1.3) has no solutions for n >= e*10^4 = 27182.8 (printed rounded value), hence for integer n > 27,182.

### §6. Computer treatment of residual cases

[p. 12] For n <= 27,182:

- From (4.6), (4.b) and the geometric sum:

(6.1) log(n!)/(2n) <= (log 2)/n + sum_(p<=n,p≡1 (mod 4)) (log p)/(p-1).

- Stirling's formula [6]:

(6.2) log(n!)/n > (1+1/(2n))log(n+1) - 1 + ((1/2)log(2π)-1)/n.

- Necessary condition for (1.3) <= (6.1), (6.2):

(6.3) (1/2)(1+1/(2n))log(n+1) - 0.5 - 0.734/n < sum_(p<=n,p≡1 (mod 4)) (log p)/(p-1).

- [p. 13] (1/4)log(n+1) >= 0.734 for n >= 18, so (6.3) implies, for n >= 18,

(6.4) (1/2)log(n+1) - 0.5 < sum_(p<=n,p≡1 (mod 4)) (log p)/(p-1).

- For 18 <= n <= 27,182, compute both sides of (6.4): LHS > RHS always (see Computations). Together with §5, no solutions for n >= 18.
- For 6 <= n <= 17, hand calculation shows (6.3) fails.
- For n <= 5, no solutions to (1.3) by inspection. Thus no integer solutions at all.

## Computations

[p. 7] Lemma 3.3: CDC 6600, first 50,000 terms of (3.4), sum -0.1928437532, tail < 0.0002164 by (3.5); conservative L_1 < -0.192 allowing for roundoff. No runtime or precision/error algorithm stated.

[p. 9] Lemma 4.1: evaluate the finite sums over p <= 59, p ≡ -1 (mod 4) in (4.d) and (4.e). [p. 10] Tail bound 0.00107, doubled full sum >= 0.44088, hence (4.8) with 0.438. No machine, algorithm, or runtime specified for these sums.

[p. 12] Residual cases: [p. 13] compare (6.4) for every integer 18 <= n <= 27,182. Both sides evaluated, LHS always > RHS; CDC 6600, under 2 minutes. No program, prime-generation algorithm, precision, or comparison margins stated. Compare (6.3) by hand for 6 <= n <= 17 (always fails); inspect n <= 5 (no solutions). The paper checks necessary inequalities, not direct fourth-power tests for the entire computer range.

## Remarks

[p. 1] The conjecture that the three listed solutions of (1.1) exhaust the integer solutions (with the sign convention noted in Results) remains open in the paper. Applying explicit prime-number estimates such as [3] to the method of [2] would give an effective bound for m = 4, but a bound too large for the intended computer check. The different approach of §§2–5 gives the explicit cutoff 27,182.

## Cites

[p. 1] [1] Dickson 1921: known solutions to (1.1).
[p. 1] [2] Erdős and Oblath 1937: no solutions of (1.2) for integer m > 1 except possibly 2 or 4; finiteness for m = 4.
[p. 2] [4] Rogozinski 1950: L_0 = π/4.
[p. 8] [5] Landau 1909: (3.15); [p. 11–12] Chebyshev estimate (5.8)–(5.9).
[p. 12] [6] Whittaker and Watson 1944, p. 251: Stirling bound (6.2).
