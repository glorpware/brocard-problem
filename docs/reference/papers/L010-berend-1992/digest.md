L010 | pp 1-5 of 5 | done

# On the equation P(x) = n! and a question of Erdős

## Results
[p. 1]

**Theorem 1.** Let P be a polynomial of degree >= 2 over Z. The set of positive integers n for which

(1.1) P(x) = n!

has an integer solution x is of density zero.

[p. 2]

**Theorem 1′.** In the setup of Theorem 1, the same conclusion holds when (1.1) is replaced by

(1.2) P(x) = s*n!,

where s is a fixed nonzero integer.

## Notation
[p. 2]

P(x) = a_r*x^r + a_(r-1)*x^(r-1) + ... + a_0, a_r != 0, r >= 2.

S = {n : (1.2) has a positive integer solution x}, after reduction to a_(r-1) = 0.

M: fixed interval length; k: positive integer interval origin; m_i: factorial indices in S, i = 1,2,3; x_i: corresponding positive integer solutions.

[p. 3]

ρ = exp(2πi/r), with i the imaginary unit in this expression.

N = m_1, m_2 = N-c_2, m_3 = N-c_3; c_i = l_i*r, l_i positive integers, i = 2,3.

(2.a) ω_i(z) = z^l_i*(1-z)^(-1/r)*...*(1-(c_i-1)z)^(-1/r), i = 2,3.

D = d/dz.

[p. 4]

K_1, K_2: indeterminates; A,B,C: integers; ε,δ: positive real parameters.

(2.b) L = |A*ω_2(1/N)+B*ω_3(1/N)+C|.

## Proofs
[p. 1]

**Theorem 1.**
- Theorem 1 <= Theorem 1′ with s = 1.

[p. 2]

**Theorem 1′.**
- It suffices to treat a_(r-1) = 0 <= Lemma 1.
- S has density zero <= Lemma 2: for each M, eventually at most 2r indices per interval [k,k+M].
- Theorem 1′ follows. [note: the proof explicitly defines S using positive x only; the reduction from arbitrary integer x to positive x (and x = 0) is left implicit.]

**Lemma 1.** It may be assumed that a_(r-1) = 0.
- Q(x) = P(x-a_(r-1)/(r*a_r)); P(x) = Q(x+a_(r-1)/(r*a_r)) <= translation.
- Choose a positive integer t such that t*Q(x+a_(r-1)/(r*a_r)) = R(r*a_r*x+a_(r-1)) for a polynomial R with integer coefficients <= clear denominators.
- R has zero coefficient of degree r-1 <= translation and scaling.
- R(y) = st*n! with y = r*a_r*x+a_(r-1) <= (1.2).
- Theorem 1′ for the reduced polynomials implies Theorem 1′ in general <= apply it to R and fixed nonzero multiplier st.

**Lemma 2.** For any M in N there exists C(M) in N such that for all positive integers k > C(M), [k,k+M] contains at most 2r elements of S.
- Suppose some M admits infinitely many [k,k+M] with at least 2r+1 elements of S <= negation of Lemma 2.
- Choose three m_1,m_2,m_3 in S intersect [k,k+M] in the same congruence class modulo t, with, say, k = m_3 < m_2 < m_1 <= k+M <= pigeonhole principle. [note: the paper prints modulus t here; the bound 2r+1 and the subsequent c_i = l_i*r use modulus r. The t of Lemma 1 is not constrained to equal r.]
- Impose sufficiently large lower bounds on k to derive a contradiction.

[p. 3]

- Choose positive integers x_i with P(x_i) = s*m_i!, 1 <= i <= 3. For sufficiently large k, x_3 < x_2 < x_1 <= polynomial growth on the positive integers and ordering of m_i.
- (2.c) |(m_i!/m_1!)*x_1^r-x_i^r| = |P(x_i)*x_1^r-P(x_1)*x_i^r|/|P(x_1)| = |x_1^r*sum_(j=0..r-2) a_j*x_i^j-x_i^r*sum_(j=0..r-2) a_j*x_1^j|/|P(x_1)| = O(x_1^(r-2)), i = 2,3 <= (1.2), a_(r-1) = 0.
- (2.d) |(m_i!/m_1!)*x_1^r-x_i^r| = prod_(j=0..r-1) |ρ^j*(m_i!/m_1!)^(1/r)*x_1-x_i| <= factor difference of r-th powers.
- For arbitrary fixed θ > 0, each factor in (2.d) with j > 0 is > η*x_1^(1-θ), for some fixed η > 0 depending on r but not on the x_i <= bounded factorial-index gaps and distinct roots of unity.
- (2.e) |(m_i!/m_1!)^(1/r)*x_1-x_i| = O(x_1^(-1+γ)), i = 2,3, for arbitrarily small γ > 0 <= (2.c), (2.d), lower bounds on other r-1 factors.
- (2.f) |(m_i!/m_1!)^(1/r)-x_i/x_1| = O(x_1^(-2+γ)), i = 2,3 <= (2.e).
- Set m_1 = N, m_2 = N-c_2, m_3 = N-c_3; c_i = l_i*r with l_i positive integers, i = 2,3 <= congruences as used in the paper. [note: c_2,c_3 are bounded by M; the passage to fixed functions along an infinite subsequence is implicit in the paper.]
- (2.g) max_(i=2,3) |(1/(N*(N-1)*...*(N-c_i+1)))^(1/r)-x_i/x_1| = O(x_1^(-2+γ)) <= (2.f).
- (2.h) max_(i=2,3) |ω_i(1/N)-x_i/x_1| = O(x_1^(-2+γ)) <= (2.a), (2.g).
- Set y = K_1*ω_2(z)+K_2*ω_3(z). Seek linear independence of 1,ω_2,ω_3 and a common homogeneous linear differential equation of order 3 over Z[x].

[p. 4]

(2.1) r*Dy-(r*l_2/z+sum_(j=1..c_2-1) j/(1-jz))*y = K_2*(r*(l_3-l_2)/z+sum_(j=c_2..c_3-1) j/(1-jz))*ω_3 != 0.

- (2.1) <= logarithmic differentiation of (2.a), with K_1,K_2 indeterminates.

(2.2) (r*D-(r*l_3/z+sum_(j=1..c_3-1) j/(1-jz)))*(r*(l_3-l_2)/z+sum_(j=c_2..c_3-1) j/(1-jz))^(-1)*(r*D-(r*l_2/z+sum_(j=1..c_2-1) j/(1-jz)))*y = 0.

- (2.2) <= (2.1), logarithmic derivative of ω_3. The products involving D act as successive differential operators.
- ω_2(z),ω_3(z) are linearly independent <= (2.1).
- (2.i) f(z) = (r*D-(r*l_3/z+sum_(j=1..c_3-1) j/(1-jz)))*(r*(l_3-l_2)/z+sum_(j=c_2..c_3-1) j/(1-jz))^(-1)*(r*l_2/z+sum_(j=1..c_2-1) j/(1-jz)).
- f(z) != 0 <= f has a pole at z = 0 (asserted).
- 1 is not a solution of (2.2); 1,ω_2,ω_3 are linearly independent <= (2.i) != 0 and independence of ω_2,ω_3.
- Obtain a homogeneous linear differential equation of order 3 with coefficients in Z[x], satisfied by 1,ω_2,ω_3 <= multiply (2) by D(f(z))^(-1) and clear denominators. [note: the paper prints reference (2), apparently referring to (2.2); D(f(z))^(-1) denotes the operator acting after multiplication by the reciprocal of f(z).]
- 1,ω_2,ω_3 are Siegel G-functions <= algebraicity and Eisenstein's theorem: for any algebraic function there exists a positive integer K such that K^(n+1) is a denominator of the first n Taylor-series coefficients, n = 0,1,...
- [p. 5] Lemma 3 contradicts Theorem 2 of [5] (also announced in [1]) for these G-functions.
- Lemma 2 follows <= contradiction.

[p. 4]

**Lemma 3.** Under the assumptions made in the proof of Lemma 2, for any ε > 0 there exist infinitely many positive integers N and corresponding integers A,B,C, not all zero, such that

(2.j) |A*ω_2(1/N)+B*ω_3(1/N)+C| < (max{|A|,|B|,|C|})^(-3+ε).

- Fix δ > 0 to be chosen later.
- Choose integers A,B,C (not all zero, as required by the statement) minimizing L in (2.b).

[p. 5]

- (2.k) max{|A|,|B|,|C|} <= x_1^(1/2+δ) <= constraint on the minimization.
- (2.l) L <= x_1^(-1-δ) for sufficiently large k <= pigeonhole principle.
- (2.m) |A*x_1*ω_2(1/N)+B*x_1*ω_3(1/N)+C*x_1| = x_1*L <= x_1^(-δ) <= (2.l).
- (2.n) |A*(x_1*ω_2(1/N)-x_3)+B*(x_1*ω_3(1/N)-x_3)+A*x_2+B*x_3+C*x_1| < 1/2 for sufficiently large k <= (2.m), as printed. [note: the first parenthesis contains -x_3 in the paper, inconsistent with the +A*x_2 outside it and with (2.m).]
- (2.o) |A*(x_1*ω_2(1/N)-x_2)+B*(x_1*ω_3(1/N)-x_3)| <= 2*x_1^(1/2+δ)*O(x_1^(-1+γ)) < 1/2 for sufficiently large k, assuming δ < 1/2-γ <= (2.h), (2.k).
- |A*x_2+B*x_3+C*x_1| < 1 for sufficiently large k <= (2.n), (2.o), as argued in the paper.
- (2.p) A*x_2+B*x_3+C*x_1 = 0 <= integer with absolute value < 1.
- (2.q) x_1*L = |A*(x_1*ω_2(1/N)-x_2)+B*(x_1*ω_3(1/N)-x_3)| = O(x_1^(1/2+δ+γ)) <= (2.p), as printed. [note: the printed exponent 1/2+δ+γ differs from the exponent obtained from (2.o).]
- (2.r) L = O(x_1^(3/2+δ+γ)) < (max{|A|,|B|,|C|})^(-3+ε), for any ε > 0, with γ,δ sufficiently small and k sufficiently large <= (2.q), (2.k), as asserted. [note: 3/2+δ+γ is positive as printed; it is inconsistent with dividing (2.q) by x_1 and does not justify the final strict inequality. Both displayed exponents in (2.q), (2.r) have been retained.]
- Lemma 3 follows in the paper <= (2.r).

## Computations
[p. 5]

None reported.

## Remarks
[p. 1]

The finiteness of solutions of x^2-1 = n! was left open by Erdős and Obláth (historical context as stated in the paper). Erdős asked whether the set of n admitting an integer solution of x(x+1) = n! has density zero; Theorem 1 answers this affirmatively. Density zero is not a finiteness assertion.

## Cites
[p. 5]

- [1] G. V. Chudnovsky 1983: announcement of the Thue-Siegel-Roth theorem for values of algebraic functions; the authors state that these earlier results would also suffice for the G-function contradiction.
- [5] C. F. Osgood 1986: Theorem 2, product-type approximation bounds for values of E- and G-functions, invoked to contradict Lemma 3.
- Eisenstein's theorem (unnumbered reference, p. 4): exponential common-denominator bound for Taylor coefficients of algebraic functions, used to identify the Siegel G-functions.
