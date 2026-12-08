L111 | pp 1-3 of 3 | done

# A larger sieve

## Results
[p. 1] Large sieve comparison (Linnik, refined in [1], [2], [4]): remove f(p) distinct classes mod p for every prime p. The number of integers left in an interval of length N is at most

(1) (N+C Q^2)/S(Q), where S(Q) = sum_(q<=Q) μ^2(q) prod_(p|q) f(p)/(p-f(p)),

with C > 0. In applications Q is chosen slightly below N^(1/2).

Theorem 1. If all but g(q) residue classes mod q are removed for every prime power q in a finite set 𝒮, the number of integers remaining in any interval of length N is at most

(2) (sum_(q∈𝒮) Λ(q)-log N)/(sum_(q∈𝒮) Λ(q)/g(q)-log N),

provided the denominator is positive; Λ(q) = log p for q = p^α.

[p. 2] Corollary. If all but at most G residue classes mod q are removed for each q∈𝒮, the number of integers remaining in any interval of length N is

(3) <= G if sum_(q∈𝒮) Λ(q) > G^2 log N,

(4) <= 2G-1 if sum_(q∈𝒮) Λ(q) >= 2G log N.

Theorem 2. The number of integers n <= N with exp_p(n) <= N^θ for all primes p <= N^(θ+ε) is << N^θ, uniformly for 0 <= θ <= 1. (The preceding context specifies each ε > 0.)

Earlier bound [3]: for exp_p(n) <= N^θ at every prime p <= N^(1/2), the count is << N^θ log N uniformly for θ <= 1/2-ε, for each ε > 0.

[p. 3] Theorem 3. Let a,b be positive integers and P a finite set of primes. Assume b ≡ a^(ν(q)) (mod q) for every prime power q = p^α with p∉P. Then b = a^ν.

We may suppose a > 1 and P contains the prime divisors of a.

Lemma. Let 𝒮 = 𝒮(k,G) consist of prime powers q = p^α with p∉P such that k | exp_q(a) and exp_q(a) <= G. Then (for fixed a,k,P),

(8) sum_(q∈𝒮) Λ(q) >> G^2 (G >= G_0).

In particular, there is a q = p^α with p∉P for which k | exp_q(a).

Comparison [5]: for positive integers a,b, the condition b ≡ a^(ν(p)) (mod p) for every prime p implies b = a^ν.

## Notation
[p. 1] N = interval length; p prime; q = p^α in the larger sieve (q ranges over integers in (1)); Λ = von Mangoldt function; μ = Möbius function; f(p) = number of removed classes mod p, g(p) = p-f(p); g(q) = number of classes left mod q for a prime power q. Z = number of surviving integers n in the interval; Z(h,q) = number of these n ≡ h (mod q). In pair sums, m,n range over survivors.

[p. 2] L = sum_(q∈𝒮) Λ(q), l = log N; G = uniform bound on g(q). φ = Euler totient; π(y,f,1) = number of primes p <= y with p ≡ 1 (mod f).

Footnote (1). exp_q(n) = least positive integer g with n^g ≡ 1 (mod q) if (n,q) = 1; exp_q(n) = 0 otherwise.

[p. 3] e(q) = exp_q(a); P and 𝒮(k,G) as above. Exponents ν(q), ν(q,n) in the congruence conditions may depend on the indicated arguments. In the lemma, g denotes a possible positive value of e(q), rather than the function g(q) of the sieve.

## Proofs
[p. 1] ### Theorem 1
- (2.a) Z^2 = (sum_(h=1..q) Z(h,q))^2 <= g(q) sum_(h=1..q) Z(h,q)^2 for q∈𝒮 <= Schwarz, since at most g(q) of the Z(h,q) are nonzero.
- [p. 2] Z^2 sum_(q∈𝒮) Λ(q)/g(q) <= sum_(q∈𝒮) Λ(q) sum_(m≡n mod q) 1 = sum_(|d|<=N) (sum_(m-n=d) 1)(sum_(q|d,q∈𝒮) Λ(q)) <= (2.a), pair counting and grouping by d = m-n (first inequality).
- (2.b) The last sum is <= Z sum_(q∈𝒮) Λ(q)+(Z^2-Z) log N <= d=0 contributes Z L; for d!=0, sum_(q|d) Λ(q) = log|d| <= log N.
- (2) <= (2.b), rearrange (Z=0 trivial) and divide by the positive denominator.

[p. 1] ### Quadratic nonresidue example (1), (2)
- Perfect squares survive removal of the quadratic nonresidues for each prime p; f(p) = (p-1)/2 for odd p.
- S(Q) >> Q; (1) << N^(1/2) for Q = N^(1/2).
- [p. 2] g(p) = (p+1)/2 for odd p; sum_(p<=Q) log p/g(p) = 2 log Q+O(1), sum_(p<=Q) log p << Q <= well-known estimates.
- With Q = C N^(1/2) and C sufficiently large, (2) << N^(1/2) <= the preceding estimates (positive denominator).

[p. 2] ### Corollary
- (3.a) Z <= (L-l)/(L/G-l) = G+(G^2 l-G l)/(L-G l) for L > G l <= (2) and g(q) <= G.
- L > G^2 l => Z < G+1 => Z <= G <= (3.a); G may be assumed integral.
- L >= 2G l => Z <= 2G-1 <= (3.a).

[p. 2] ### Sharpness and comparison with (1)
- The upper bound in (3) is best possible: any G different integers represent <= G classes mod q for every q.
- The condition L > G^2 l in (3) is best possible for G=1: take N a positive square-free integer and 𝒮 the prime divisors of N. L=l, but 0 and N both represent the zero class mod every p∈𝒮.
- Set f(p)=p-G for p>G and f(p)=0 for p<=G. Then S(Q) <= sum_(q<=Q) μ^2(q) prod_(p|q) (p/G) << Q^2/(G log Q)+Q^2/G^2.
- Consequently (1) >> (N/Q^2+1) min(G log Q,G^2).
- Hence (1) >> min(G log N,G^2) <= split Q^2 <= N^(1/2) and Q^2 >= N^(1/2) (printed p. 79, same PDF page).

[p. 2] ### Theorem 2
- For every prime p<=y, keep the zero class and all classes of exponent <=x. For each f | p-1 there are φ(f) classes of exponent f.

(5) g(p) = 1+sum_(f<=x,f|p-1) φ(f).

- Schwarz and the prime number theorem give

(6) (sum_(p<=y) log p/g(p))(sum_(p<=y) g(p) log p) >= (sum_(p<=y) log p)^2 >> y^2.

- From (5), using log p <= log y,

(7) sum_(p<=y) g(p) log p << y+log y sum_(f<=x) φ(f) π(y,f,1).

- (7.a) π(y,f,1) << y/(φ(f) log y) for y >= f^(1+ε) <= Brun-Titchmarsh theorem [1].
- For y >= x^(1+ε), the right side of (7) is << xy <= (7.a).
- sum_(p<=y) log p/g(p) >> y/x <= (6) and (7).
- Put x=N^θ, y=N^(θ+ε); the bound in Theorem 1 is << N^(θ+ε)/(C N^ε-log N) << N^θ provided N>=N_ε <= the last estimate and sum_(p<=y) log p << y.
- For bounded N the result is trivial.

[p. 3] ### Lemma
- Put e(q)=exp_q(a). First show

(9) sum_(e(q)=g) Λ(q) ~ φ(g) log a (g -> inf).

- sum_(e(q)=g) Λ(q) = sum_(d|g) μ(d) sum_(e(q)|g/d) Λ(q) <= Möbius inversion.
- e(q) | f iff a^f ≡ 1 (mod q) (for positive f); hence the inner sum equals log(a^(g/d)-1).
- sum_(d|g) μ(d) log(a^(g/d)-1) = g log a sum_(d|g) μ(d)/d + O(sum_(d|g) a^(-g/d)).
- (9) <= preceding identity.
- Apart from p∉P, (8) <= (9) and sum_(g<=G,k|g) φ(g) >> G^2 (G >= G_0, fixed k).
- a^e(q) ≡ 1 (mod q) => a^e(q)>q. Hence if e(q^α)<=G then α << G (fixed a,p). [note: the scan prints e(q^α); the argument concerns powers of each fixed prime. The order here is positive; the footnote assigns order 0 to nonunits.]
- The contribution of powers of the primes in P to sum_(e(q)<=G) Λ(q) is << G [note: positive orders are implicit in this sum], so (8) follows with a different G_0.
- Existence of a prime power with the asserted divisibility <= (8) for sufficiently large G.

[p. 3] ### Theorem 3
- Sieve the integers n<=N, keeping only those with n ≡ a^(ν(q,n)) (mod q) for each q=p^α, p∉P, exp_q(a)<=G. Here g(q)=exp_q(a).
- The number left is << G provided G^2 >= C G log N <= Corollary and Lemma with k=1.
- Choose G=C log N; then << log N integers remain.
- If b satisfies the hypothesis, every integer a^ν b^k also satisfies it. There are formally >> log^2 N such integers <=N. [note: the count is for the nontrivial case a,b>1; the paper explicitly assumes a>1.]
- To avoid contradicting the preceding bound, these integers cannot all be distinct => b^k=a^ν for some integers k,ν with k!=0.
- We may assume (k,ν)=1; then a=c^k, b=c^ν for some integer c>1.
- The hypothesis becomes ν ≡ kν(q) (mod exp_q(c)) for every q=p^α, p∉P.
- k | ν <= second assertion of Lemma applied to c,k,P (a prime power with k | exp_q(c)).
- k=1 <= (k,ν)=1; hence b=a^ν.

## Computations
[p. 1-3] No numerical computations.

## Remarks
[p. 1-3] The square example gives comparable large and larger sieve estimates. The constant-class comparison and sharpness examples are in the proofs above. Theorem 2 improves the earlier bound [3]; Theorem 3 uses the larger sieve to derive the stated prime-power version of [5]. No open questions or proposed improvements are stated.

## Cites
[p. 1-3]
- [1] Bombieri and Davenport 1968: refined large sieve (1); Brun-Titchmarsh bound in Theorem 2.
- [2] Bombieri and Davenport 1969: refined large sieve (1).
- [3] Gallagher 1967: earlier small-order count compared with Theorem 2.
- [4] Montgomery 1968: refined large sieve (1).
- [5] Schinzel 1960: prime-modulus result compared with Theorem 3.
