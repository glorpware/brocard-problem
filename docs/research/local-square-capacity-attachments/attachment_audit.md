# Audit of the July Brocard research and derived refinements

Scope: all 5,335 lines of `upload/conversation.md` and all 136 lines of `upload/branches.md` were read. The current December repository is substantially more developed than this July attachment. The findings below audit the attachments, not every claim in the current repository. Line references are to the supplied local files.

## 1. Principal correction: the first-prime-layer target is false

`conversation.md:4163–4175`, `4980–5010` and `5163–5173` propose that for every n >= 8 some prime p in (n,2n] makes n!+1 a quadratic nonresidue, possibly with a failed p-squared lift when the residue is zero. This is false, including the lifted alternative.

Take n = 23 and A = 23!+1 = 25,852,016,738,884,976,640,001. The complete list of primes in (23,46] is:

| p | A mod p | A square root mod p |
|---:|---:|---:|
| 29 | 23 | 9 |
| 31 | 20 | 12 |
| 37 | 25 | 5 |
| 41 | 23 | 8 |
| 43 | 11 | 21 |

Every residue is a nonzero square, so the zero-residue alternative never applies. Moreover, every root lifts to every power of its prime because its derivative 2x is invertible. At every odd prime p <= 23, A is 1 modulo p and has the same lifting property. At 2, A is 1 modulo 8 and is a 2-adic square. Therefore A is a square modulo EVERY positive modulus all of whose prime divisors are at most 46. This is stronger than merely failing the first-layer Legendre sieve.

Nevertheless, A is not a square: with r = 160,785,623,545 one has A-r^2 = 130,518,272,976 > 0 and (r+1)^2-A = 191,052,974,115 > 0. At p = 59, A mod 59 = 39 and 39^29 mod 59 = 58, an explicit nonresidue certificate.

The earlier attachment already reports n = 23 needing p = 59 (`conversation.md:567–572`), so the later first-layer target contradicts its own earlier computation. A second small counterexample is n = 15: for p = 17,19,23,29 the residues are 2,17,9,7, with roots 6,6,3,6.

A direct verification through 1,000 finds first-layer Legendre survivors 12,14,15,23. At 14 the zero residue at p = 23 fails the p-squared condition. At 12 the zero at p = 13 passes it. Thus the lifted first-layer test still misses 12,15,23. These finite statements are independent direct integer computations, not a new general search record.

## 2. Other corrections

### The Zsigmondy discriminant has the wrong sign

At `conversation.md:3684–3694` and `4644–4654`, the displayed congruence u(u+delta) = O has discriminant delta^2+4O = 1+4O, not 1+4 delta O. When 2^E = -1 modulo the modulus, the congruence is -u^2+delta u = O and its discriminant is 1-4O. Since n! = 4*2^E*O, both correct discriminants are exactly n!+1 modulo their respective moduli. Thus this change of variables reproduces the original square-residue test in every sign case; it does not supply an independent obstruction.

### There is a fixed character for fixed n

`conversation.md:4213–4233` says the product over primes cannot use a fixed numerator. For fixed n, the numerator is precisely the fixed integer A_n = n!+1. The Wilson-tail formula is only a faster evaluation of A_n modulo p. If A_n = D*r^2 with D squarefree and D > 1, the corresponding quadratic character is the fixed nonprincipal character associated with Q(sqrt(D)). What varies when n varies is its conductor. Thus a short-interval uniform theorem would still be difficult, but the stated reason is incorrect.

Without any upper restriction on p, the existence of a prime with (A_n/p) = -1 is equivalent to A_n being nonsquare: the nontrivial quadratic character has prime nonresidues by Dirichlet's theorem, while squares have none. An unbounded witness target is an exact reformulation, rather than a weaker independent problem.

### Smooth–rough–smooth is necessary, not sufficient

The word "exactly" at `conversation.md:2074` is too strong. For n = 8 and m = 11, m-1 = 10 and m+1 = 12 are 8-smooth, and m is 8-rough, but m^2-1 = 120 is not 8!. The factorial valuations and the product identity remain essential. The exact unitary-divisor and odd-part formulations elsewhere in the attachment retain those data and are correct.

### Lifted roots require a positive-height convention and special care at 2

The equivalence using positive x in 1 < x < sqrt(2n!) and x^2 = n!+1 modulo n!*rad(n!) is correct. An x=1 exception in the later proposed theorem is unnecessary and impossible: 1 is not a root of the lifted congruence. At odd primes the stated one-step Hensel formula is correct. At 2, roots of 1 modulo 2^e are not described solely by the signs +1,-1: there are four roots for e >= 3. The attachment's earlier root count correctly includes these four roots, but later prose about sign vectors should preserve this qualification.

### Growth and probabilistic language should be tightened

`branches.md:43–45` says factorial growth outpaces squares. This is not an obstruction when the square root m is a free variable; m scales with sqrt(n!). `branches.md:116` turns valuation constraints into increasing unlikelihood without a specified probability model. Replace these with exact constraints or explicitly labelled heuristics. The attachment's Dickman and independent-character estimates do not provide rigorous probabilities for the deterministic factorial sequence.

## 3. Correct material worth retaining

The following derivations were checked and are correct in their stated n >= 4 range:

* n!+1=m^2 iff n!/4=a(a+1), a=(m-1)/2, with complete prime-power blocks allocated to one neighbour.
* The odd-part normalization O=uv, v=2^(v2(n!)-2)u +/- 1, with complementary coprime odd factors u,v.
* Wilson's tail formula n! = (-1)^k/((k-1)!) modulo p for p=n+k>n, and the listed small-k squarefree kernels.
* The p-squared expansion n! = (-1)^k F^(-1)[1+p(H-W_p)] modulo p^2, with inverses understood modulo p^2; and W_p = H+(-1)^k*(F+(-1)^k)/p modulo p in the zero case.
* The least-root equivalence using 1<x<sqrt(2n!), and the displayed least roots for n=4 through 10.
* The large-prime cofactor congruences for odd p in (n/2,n].
* The composite-modulus lemma: for n >= 8 every composite q in (n,2n] divides n!. It is a statement about the modulus q itself, not arbitrary prime powers; the stronger local result below handles the latter.
* The conditional abc argument using the consecutive triple 1+a=a+1. Its conclusion is eventual exclusion/finiteness unless a usable explicit constant is supplied.
* The Pell, triangular and unitary-divisor formulations. They are exact repackagings, so repeating them does not progressively remove the unresolved global condition.

The literature and computational search bounds quoted in the attachment require current primary-source checks by the parent research pass. They are not certified merely by being present in a prior conversation.

## 4. Rigorous extension: every old-prime completion is locally soluble

**Proposition.** For n >= 4, A_n=n!+1 is a square in Z_p for every prime p <= n. Consequently it is a square modulo every modulus Q all of whose prime divisors are at most n, with no bound on their exponents.

**Proof.** At an odd prime p <= n, A_n=1 modulo p. The roots +/-1 are simple, because 2 is invertible modulo p. If x_j^2=A_n modulo p^j, choose t modulo p solving 2*x_j*t=(A_n-x_j^2)/p^j modulo p and set x_(j+1)=x_j+t*p^j. This recursively lifts a root to every power. At 2, n! is divisible by 8, so A_n=1 modulo 8. Every odd 2-adic unit congruent to 1 modulo 8 is a square; explicitly, after a root modulo 2^j, j>=3, changing it by either 0 or 2^(j-1) selects the correct next square bit. The resulting roots converge 2-adically. Finally apply the Chinese remainder theorem to any Q with these prime divisors.

This shows that even variable moduli supported entirely on primes <=n cannot obstruct squarehood. It also shows that x^2=A_n modulo n!*rad(n!) always has solutions. In fact it has exactly 2^(pi(n)+1) residue roots: two at every odd prime power and four at its 2-power. The unresolved issue in the lifted-root formulation is the small positive representative, not local solvability.

## 5. Rigorous extension: each factorial half needs many distinct primes

This is a cardinality corollary of the same prime-mass estimate already used for the repository's prefix cutoff (R3.20); it should not be described as a novel independent resolution.

**Proposition.** Along any unbounded sequence of hypothetical solutions, for each d in {a,a+1}, where a(a+1)=n!/4,

    omega(d) >= (2*exp(gamma-1/2)+o(1))*sqrt(n)/log(n).

The leading constant is approximately 2.1605. Formally, for every epsilon>0 there is an N_epsilon such that every hypothetical solution with n>=N_epsilon satisfies omega(d)*log(n)/sqrt(n) >= 2*exp(gamma-1/2)-epsilon. Thus the statement is well-defined even if there is no unbounded sequence of solutions. The same asymptotic statement holds for m-1 and m+1, which have at most one additional distinct prime from multiplying a or a+1 by 2.

**Proof.** Let t=omega(d), and let p_j denote the j-th prime. Both neighbours have log d >= (1/2)log(n!)-O(1). Legendre's formula gives v_p(d) <= v_p(n!) <= n/(p-1). The function log(x)/(x-1) decreases for x>1. Therefore

    log(d)/n <= sum_{j<=t} log(p_j)/(p_j-1).

The classical prime sum is log(p_t)-gamma+o(1). Stirling now implies

    log(p_t) >= (1/2)log n + gamma - 1/2 + o(1).

It follows that p_t >= (exp(gamma-1/2)+o(1))*sqrt(n); the prime number theorem converts this to the displayed count.

For source verification, Rosser–Schoenfeld (1962), p.65 equation (2.8), gives E=-gamma-sum_(k>=2) sum_p log(p)/p^k; their p.68 equation (2.31) gives sum_(p<=x) log(p)/p=log(x)+E+o(1). Adding the convergent correction proves the needed identity. The literature agent independently inspected the primary scan. The repository's R3.20 supplies a related explicit form via Axler (2024).

**Exact finite version.** Let M=n!/4 and let q_1>=q_2>=... be the full prime-power atoms p^v_p(M), ordered by their integer size. Put s=floor(sqrt(M)). If q_1...q_k < s, neither factor of a hypothetical adjacent pair can contain at most k distinct primes. Indeed, such a factor is a product of at most k atoms, bounded above by that product, while a=s and a+1=s+1 in any solution. For the larger neighbour use s+1 instead of s. This check does not require a logarithmic approximation or an assumed ordering by the prime itself.

Direct integer capacity checks give these necessary minimum supports for each neighbour:

| n | pi(n) | Minimum distinct prime factors per neighbour |
|---:|---:|---:|
| 100 | 25 | 4 |
| 1,000 | 168 | 10 |
| 10,000 | 1,229 | 26 |
| 100,000 | 9,592 | 66 |

These are necessary capacity bounds, not existence tests or evidence of a solution. In particular they are much weaker than the total number pi(n) of available primes, so they do not contradict the factor partition.

### Stronger constants from the allocation of small primes

Put c_star=exp(gamma-1/2). If a fixed finite set S of primes is excluded from one normalized neighbour d, let

    W(S) = sum_(p in S) log(p)/(p-1).

Then for every epsilon>0 there is N(S,epsilon) such that every solution with n>=N(S,epsilon) and gcd(d,product(S))=1 satisfies

    omega(d)*log(n)/sqrt(n) >= 2*c_star*exp(W(S)) - epsilon.

To prove this, order the allowed primes r_1<r_2<... outside S. The same capacity argument bounds log(d)/n by the first t=omega(d) terms log(r_j)/(r_j-1). Their sum is log(r_t)-gamma-W(S)+o(1), and removing a fixed finite set does not change the prime-number asymptotic. The earlier proof then applies with the additional constant W(S).

In particular, the odd normalized neighbour excludes 2, so its constant doubles from 2*c_star to 4*c_star. When one records the allocation of 3 as well, the following necessary constants multiply sqrt(n)/log(n):

| Allocation | Neighbour divisible by 2 | Odd neighbour |
|---|---:|---:|
| No information on 3 | 2*c_star | 4*c_star |
| 2 and 3 on the same side | 2*c_star | 4*sqrt(3)*c_star |
| 2 and 3 on opposite sides | 2*sqrt(3)*c_star | 4*c_star |

Here W({2})=log 2 and W({3})=(log 3)/2. Requiring a fixed prime to be present does not change this leading asymptotic; excluding it does. These constants distinguish the allocations used by the repository's two-prime-depth strategy, but they do not exclude either allocation.

The finite counterpart can be checked by forcing and excluding blocks before sorting the remaining atoms. For the same-side allocation, initialize the even factor with the product of the 2- and 3-blocks and allow only primes >=5 on its opposite side. For the split allocation, initialize the even side with the 2-block and forbid 3, and initialize the odd side with the 3-block and forbid 2. In each case the maximum product from k remaining blocks gives a rigorous minimum-support bound. The parent's `deliverables/reproducibility/factor_capacity.py` was inspected: its integer sorting, forced 2-block, omitted 2-block, square-root target and support-count exclusion are mathematically sound. This inspection did not modify that file.

## 6. Rigorous extension: both halves need a deep prime power

**Proposition.** Suppose a hypothetical solution has n >= 10^9. Then each of a,a+1 and each of m-1,m+1 has a prime factor occurring to exponent at least 10.

**Proof.** Use the supplied explicit Chebyshev upper bound theta(n)<1.01624n (a valid looser version of the classical universal bound, to be sourced by the parent report). If every exponent in a positive n-smooth integer d were at most 9, then log d <=9 theta(n)<9.14616n. On the other hand, for either normalized neighbour, log d >=(1/2)log(n!)-(3/2)log2: since a+1<=2a, a^2>=n!/8. The elementary factorial estimate log(n!)>=n log n-n+1 implies

    log d/n >= (1/2)(log n-1) + (1/2-(3/2)log2)/n.

At n=10^9 this exceeds 9.8616, and the right side increases thereafter. This contradicts 9.14616. Multiplying by 2 transfers the conclusion to m-1,m+1. In particular the odd normalized neighbour requires an odd prime with exponent at least 10. No assumption about abc is needed.

This proposition identifies a feature that a surviving partition must retain. It does not force the same prime to occur on both sides, and hence supplies no contradiction by itself.

## Recommended report framing

The attachment contributes useful exact normalizations, but its final theorem target is false. The December repository has already moved far beyond those normalizations, with explicitly conditional abc bounds, precise finite certificates and prescribed-depth smooth-neighbour work. The defensible expansion is to repair the false target, distinguish local solvability from small global representatives, and add quantified restrictions on each factor. Remote claims should retain their status labels; no hypothesis in the repository becomes unconditional through Lean or through a prior agent's review.
