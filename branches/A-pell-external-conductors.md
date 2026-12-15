# External conductor ratios: outside coefficient divisors and squareclass recovery

Continuation of A6.64–69 on the same research branch. All arguments below are written deductions with author checks, **not independently refereed**. Only the finite comparison is registered as computed. The explicit prime-search bound in §3 assumes Dirichlet GRH (B3.15); the other arguments use neither abc nor GRH.

## Notation

Let n>=4, F=n!=Ds² with D>1 squarefree, N=F/4. Let epsilon=x+y√D generate the positive norm-one units of Z[√D]. Put h=t_s, where t_f is the least positive scalar-return exponent modulo f (A6.37). Then beta=epsilon^h=A+B√F is fundamental in Z[√F]. Write H(f)=h⁺(4Df²), the narrow class number, with relative conductor f measured from Z[√D]. In particular H(q) below is not the class number of an order of discriminant q. All logs are natural.

The prior branch established that, for n>=5, H(sd)/H(s)=gcd(d,B) for every n-smooth d. The missing condition is B=1; merely passing all factorial-prime tests means gcd(B,F)=1. This continuation uses unramified primes q>n, and deliberately avoids computing the large integer beta when possible.

## A6.70 External prime divisors through small base conductors (heuristic)

**Plain statement:** For every prime q>n, let chi=(D/q), and r_q=t_q. Then

$$
r_q=\frac{(q-\chi)H(1)}{H(q)},\qquad
\frac{H(sq)}{H(s)}=\frac{(q-\chi)\gcd(h,r_q)}{r_q}.
\tag{1}
$$

In particular,

$$
q\mid B\iff r_q\mid h\iff H(sq)=(q-\chi)H(s).
\tag{2}
$$

One may use the two smaller class numbers H(1), H(q) and the independently certified h, rather than H(sq). Even a certified positive divisor L of h suffices if (q-chi)H(1) divides L H(q). In the compatible case gcd(B,F)=1, B=1 holds exactly when no external prime attains this maximal ratio.

**Proof idea:** A6.39 supplies H(f)/H(1)=C_D(f)/t_f with C_D(f)=f product_{p|f}(1-chi_{4D}(p)/p). Since q>n, q divides neither D nor s, so C_D(sq)/C_D(s)=q-chi. The scalar-return subgroups give t_(sq)=lcm(h,r_q). Divisibility by q of B=y_h/s is exactly divisibility of y_h, or r_q|h. These give (1)–(2). The converse in the compatible case is ordinary prime factorization: if B>1 and gcd(B,F)=1, it has a prime divisor q>n. Without compatibility a prime divisor of B may instead be internal. No bound on the least external divisor follows from the equivalence.

The rank is an order in the norm-one group of F_q[T]/(T²-D) modulo {±1}. The group is cyclic of size q-chi: in the split case it consists of (z,z^(-1)) with z in F_q^*, and in the inert case it is the kernel of the norm from F_(q²)^* to F_q^*. Thus r_q divides (q-chi)/2. The positive-unit normalization of A6.39, including D≡1 mod4, is essential; the class formula of Kaneko–Sakata–Takeuchi Proposition 2 is the *wide* formula, converted as in the previous proof note §9.

A worked independently counted example: n=10 gives D=7, s=720, h=6 and H(1)=2. At q=11, (7/11)=-1 and H(11)=4 (both class counts by reduced forms); r_11=6. Hence 11|B, even without expanding beta or its coefficient 4301. The certificate requires the actual h or its divisor 6; the class numbers alone do not certify h.

## A6.71 One-bit external class-number fingerprint (heuristic)

**Plain statement:** Define C_f=sf(2(A_f+1)), where epsilon^(t_f)=A_f+Y_f√D, and sf is the positive squarefree part. For odd q not dividing 2Df, put chi=(D/q), J=H(fq)/H(f). If q-chi≡0 mod4, then

$$
\boxed{(C_f/q)=+1\quad\Longleftrightarrow\quad4\mid J.}
\tag{3}
$$

If q-chi≡2 mod4, then J≡2 mod4 always, so the bit alone cannot distinguish either character sign. For the base order, f=1, C_1 divides rad(2D). For the factorial target f=s, C_s divides D and is exactly sf((A+1)/2). Moreover C_s=1 if h is even and C_s=C_1 if h is odd. For q>n, the target bit in (3) is obtained from the base ratio H(q)/H(1) and the parity of h: it is positive automatically if h is even, and equals the base bit if h is odd.

**Proof idea:** The product of 2(A_f+1) and 2(A_f-1) is 4D Y_f² and their gcd divides 4. Thus both squareclasses have support on 2D and their product has squareclass D. At f=s, A is odd because 8|F; (A-1)/2 and (A+1)/2 are coprime integers whose product is D(sB/2)², so each squareclass divides D. This uses s even, which holds for n>=4.

Let G be the cyclic norm-one group of order q-chi, and write alpha for the reduction of epsilon^(t_f). Let r be the order of its image in G/{±1}, a cyclic group of order M=(q-chi)/2. By the same class formula, J=(q-chi)/r=2M/r.

If M is even, -1 is a square in G. Hence alpha is a square in G exactly when its image is a square in the quotient, equivalently r divides M/2, or 4|J. If M is odd, r divides odd M and J is exactly twice an odd integer regardless of alpha.

When alpha is not -1, its being square in G is equivalent to 2(A_f+1) being a nonzero square mod q: if gamma²=alpha and gamma has norm one, (gamma+gamma^(-1))²=2(A_f+1); conversely for a nonzero t with t²=2(A_f+1), gamma=(alpha+1)/t has norm one and squares to alpha. This argument includes alpha=1. Because q does not divide C_f, the Legendre symbol of the nonzero trace expression agrees with (C_f/q).

At alpha=-1, that trace expression vanishes and its Legendre symbol is zero; it cannot be used directly. In the informative case M even, -1 is square in G. Also 2(A_f-1)≡-4 mod q, so the squareclass of this expression has character (-1/q). Its product with C_f has squareclass D, hence (C_f/q)=chi*(-1/q)=+1, since q≡chi mod4. This proves (3), including all scalar cases. At alpha=1 the nonzero expression is 4. At primes outside 2Df, no zero of the squarefree part can occur.

For f=s, (1) gives J=(H(q)/H(1))*gcd(h,r_q). The base ratio is already even. If h is odd, the multiplier gcd(h,r_q) is odd, so the bit is unchanged. If h is even and r_q even the multiplier is even; if r_q odd the base ratio is divisible by 4 whenever q-chi is. Thus every informative target bit is positive for even h. By the separating-prime argument in A6.72 this forces C_s=1, and for odd h it forces C_s=C_1. Alternatively the parity property follows from the familiar odd/even Pell trace squareclass identity A6.22. The new content is the independent class-number route.

## A6.72 Separating characters: exact recovery and an explicit conditional window (heuristic)

**Plain statement:** For every n>=4, all positive squarefree divisors C of rad(2D) are separated by the character rows

$$
((p/q)) _ {p\mid 2D},\quad q>n,\quad(-D/q)=1.
\tag{4}
$$

There is a separating set of exactly omega(2D) such primes; if only C|D is allowed, omega(D) suffice. These are minimal numbers of binary tests for the entire indicated candidate spaces, not necessarily for the subset of squareclasses occurring in actual units. For any distinct C,C', exactly one quarter of all primes, equivalently half the informative primes, separate them, in natural prime density.

**Conditional bound:** Assuming B3.15 (Dirichlet GRH), put P=product_{p<=n} p. The separating primes can all be taken in

$$
n<q\le (28\log(4P)+25)^2=O(n^2).
\tag{5}
$$

This is a bound for primes detecting the **squareclass**, not for the least external divisor of B. It gives no polynomial-time class-number computation.

**Proof idea:** For two distinct positive squarefree candidates let W=sf(CC')>1. The classes W and -D are independent in Q*/Q*²: W is positive nontrivial, whereas -D and -DW are negative. Consequently the biquadratic field Q(√(-D),√W) has degree four. By the prime distribution theorem in arithmetic progressions (or Chebotarev in this abelian field), the joint conditions (-D/q)=+1 and (W/q)=-1 have prime density 1/4. Finitely many small or ramified primes do not affect that density. The conditions are exactly informativeness and unequal bits. Equivalently, on the F_2-vector space of exponent vectors, the rows (4) have no nonzero vector in their common kernel, so span the entire dual space. Choose a basis. Binary rank and the cardinality 2^omega(2D) give the lower bound on the number of binary tests. Restricting to the subspace supported on D gives the sharper omega(D) version.

For (5), take E=Q(√(-D),√W,√P), multiquadratic of degree at most eight. Restriction of its Galois group onto the degree-four subfield is surjective, so choose an element acting with signs (+,-) there. Every prime p<=n ramifies in Q(√P) (P is even and squarefree) and hence in E. The nontrivial characters of Gal(E/Q) correspond to at most seven quadratic subfields, each with a signed squarefree radicand supported on primes <=n, so each conductor is at most 4P. The conductor-discriminant formula gives |Delta_E|<= (4P)^7. Apply Bach–Sorenson Theorem 5.1 to E/Q and the chosen Frobenius element. Here Dirichlet GRH suffices for the abelian specialization because all Hecke L-functions in the character decomposition over Q are Dirichlet L-functions. The unramified rational prime furnished by the theorem is greater than n and at most (4 log |Delta_E|+2.5[E:Q]+5)^2, giving (5). By applying this for every nonzero W, the bounded row set still has full rank. The O(n²) statement uses the elementary Chebyshev bound log P=O(n).

The primary source was opened and its Theorem 5.1 (printed page 1729) and equations (2.2)–(2.3) inspected. The exact numerical bound is conditional; the unconditional density and finite basis existence do not use it.

## A6.73 Odd-block reconstruction and height exclusion (heuristic)

**Plain statement:** Suppose n>=4 has a hypothetical Brown solution. Since its coefficient in the target order is one, its unit equals beta (A6.64). Put C=C_s, recovered by A6.71–72. For each p|D, the entire block p^v_p(N) must occur in the upper neighbor V=(m+1)/2 exactly when p|C. Thus define U_o=product_{p|D,p∤C}p^v_p(N) and V_o=product_{p|C}p^v_p(N). Then

$$
U_o(U_o+1)\le N,\qquad V_o(V_o-1)\le N.
\tag{6}
$$

Either strict reverse inequality is an exclusion. The parity fingerprint only fixes the odd-exponent blocks, not even-exponent blocks, so passing (6) does not imply a solution. In particular n=10 passes this capacity test with C=1 while q=11 excludes by (2).

**Proof idea:** If a Brown solution exists its positive coefficient one is minimal, so its unit must be the target fundamental generator. The factors U=(m-1)/2, V=(m+1)/2 are coprime, UV=N, V=U+1. The primes of D are exactly those with odd exponent in N (subtracting two from the exponent at 2 preserves parity). For any such prime, its complete exponent belongs to one side and contributes to the squarefree part of that side. Thus U_o|U and V_o|V, proving (6) by monotonicity. All even-exponent blocks still require assignment. This is R4.11 capacity applied to a different source of certified signs; the capacity inequality itself is not new.

Important limitation: all tested factorial indices n>=6 in this small range have even h. Thus their target squareclass is one without using an external parity test. The base-order recovery is genuinely nontrivial (e.g. C_1=14 at n=7,8,9), but this finite census does not demonstrate a new odd-h exclusion at a large factorial. The open case h=1 remains especially important: (2) detects any outside divisor of the base coefficient, and (3) recovers its squareclass, but neither establishes that a suitably small outside divisor or an overlarge odd block always exists.

## A6.74 Exact comparison through 55 (computed)

The retained program scripts/arithmetic/pell_external_conductors.py uses (A) full integer continued-fraction convergents and direct rank scans, and (B) modular continued fractions over a modulus containing all test primes, plus verified order stripping with minimality checks. They agree on the fundamental residues and target exponents for every 4<=n<=55 and on all scalar ranks for 8,224 pairs (n,q) with n<q<=1000, q prime. They share the classical Pell/CF correspondence and the same quadratic multiplication routine; independence is at the method level, not independent mathematical foundations. In addition the code independently enumerates all reduced forms and Gauss cycles in 48 distinct small orders (24,311 reduced states), comparing the class ratios to the rank formula at the selected basis primes and first external witnesses for 4<=n<=16. Thus only these class counts are independent of units; the other ratios are inferred from the ranks.

- 4,173 informative and 4,051 noninformative rows. All parity and maximal-ratio comparisons passed.
- The informative scalar boundary cases include base +1 at 7 rows, base -1 at 6, target +1 at 1,290 and target -1 at 26.
- 344 selected basis rows, largest selected q=191; character filtering recovers the directly extracted base squareclass for every n. The direct extraction removes the primes in 2D and checks the remaining integer is a square. Target squareclass is independently computed by its scalar residues at ramified primes (modulo four at two).
- All 31 compatible nonsolution indices have an external prime witness <=61. Known solutions 4,5,7 have none in the tested window; their coefficients are one by prior evidence. Of those 31, 20 also fail (6). The finite results are within previously verified Brocard ranges and do not extend the search frontier.
- For n>=6 through 55, h is even. No extrapolation to all n is justified.
- The larger number 251 is the first external witness at incompatible n=8; the <=61 statement is specifically for the compatible nonsolutions.

Reproduce with:
```sh
python3 scripts/arithmetic/pell_external_conductors.py --output /tmp/pell-external.json
cmp /tmp/pell-external.json docs/data/pell-external-conductors.json
```

The output was replayed twice and compared byte for byte. Local SHA-256 of source is 42b143c7a33a783fb230b1880cab014b28c02eb44855b4d382ccaed355a07add and data is 7343cbb4878d353c83407696c6b69b8371f739abffecc5badf9142a6b7df8cda. Git blob hashes of the published files match the local Git blob hashes. This is finite evidence, not independent hostile review of the proofs.

## Source and verification scope

- [A6.39 and earlier class formula](A-pell-order-witnesses.md); [A6.64–69](A-pell-exact-dilation-spectrum.md); [R4.11](R-pell-block-signs.md).
- Kaneko–Sakata–Takeuchi, *On the parity of calibers of real quadratic orders*, Proposition 2, printed p.3, https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf . The wide-to-narrow conversion is in the earlier A6 proof §9.
- Eric Bach and Jonathan Sorenson, *Explicit bounds for primes in residue classes*, Math. Comp. 65 (1996), 1717–1735, doi:10.1090/S0025-5718-96-00763-6; Theorem 5.1, p.1729, and (2.2)–(2.3), p.1720. The abelian specialization is conditional on Dirichlet GRH.
- The reduced-form enumeration follows the repository's existing independently checked reduction scheme in scripts/arithmetic/pell_plateau_certificate.py. No class-number computation uses the tested regulator.

No independent subagent/referee facility or Lean/Lake runtime was available in this continuation. New mathematical claim records are heuristic pending independent review; a standalone algebraic Lean draft is supplied, not imported into the generated project. The toolchain was not run. The available repository guidance was followed; the external workspace rules and a full authenticated checkout remain unavailable. This continuation uses the same branch and does not change main.

**Next mathematical question:** find uniform arithmetic control of (2) for the residual small-index case, ideally h=1, or prove that C recovered by (3) must cause an odd-block overflow or a contradiction with the even-block assignments. A bound for the separating primes in (5) does not imply a bound for primes dividing B. The all-even observed h values are not a proof of an eventual parity theorem.
