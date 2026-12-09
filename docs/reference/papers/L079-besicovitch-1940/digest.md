L079 | pp 1-4 of 4 | done

# On the Linear Independence of Fractional Powers of Integers
[p. 1]

## Results
[p. 2]

**Theorem 1.** For any positive integer n and positive rational a which is not an integral power of another rational number, x^n-a=0 is irreducible over the rationals.

**Corollary.** For any system of distinct positive proper fractions r_1,...,r_s, the numbers a^(r_1),...,a^(r_s) are linearly independent (a as in Theorem 1).

(1.a) a_i = b_i*p_i (i=1,...,s), where p_1,...,p_s are distinct primes and b_1,...,b_s are positive integers divisible by none of these primes.

**Theorem 2.** If x_1,...,x_s are the positive real roots, respectively, of

(1) x^(n_1)-a_1=0, x^(n_2)-a_2=0, ..., x^(n_s)-a_s=0,

with a_i as in (1.a), and P(x_1,...,x_s) is a polynomial with rational coefficients and degree <= n_i-1 in x_i for each i=1,...,s, then P(x_1,...,x_s) can vanish only if all its coefficients vanish.

[p. 4]

**Corollary 1.** A polynomial P(p_1^(1/n_1),...,p_s^(1/n_s)) with rational coefficients not all zero cannot vanish (with the distinct primes and degree restrictions of Theorem 2).

## Notation
[p. 2]

- {R,x_1,...,x_k}: field of polynomials in x_1,...,x_k with rational coefficients (R denotes the rationals here).
- All polynomials in x_1,x_2,... subsequently have the same individual degree restrictions as in Theorem 2 (footnote).
- x_i denotes the positive real root in (1); superscripts in parentheses later index other roots, not powers.

## Proofs
[p. 2]

**Theorem 1.**
- Irreducibility <= Dickson [1], p. 156 (proof cited, not reproduced in the paper).

**Corollary.**
- With a common denominator n, the distinct proper fractions are r_i=m_i/n with distinct integers 0 < m_i < n.
- Any rational linear dependence gives a polynomial of degree < n vanishing at a^(1/n) <= substitution; impossible by Theorem 1 unless all coefficients vanish. [note: the paper states this corollary without a separate proof.]

**Theorem 2.**
- s=1 <= Theorem 1, since a_1 has p_1 to exponent 1.
- Assume the result for all s <= k; prove it for s=k+1. Arrange n_(k+1) >= n_i for i=1,...,k.

(2) x^(n_(k+1))-a_(k+1)=0.

- If (2) is irreducible in {R,x_1,...,x_k}, the theorem follows <= polynomial in x_(k+1) of degree < n_(k+1), then induction for its coefficients.
- Otherwise take the monic irreducible divisor of the left side of (2) which vanishes at x_(k+1):

(3) x^ν+c_1*x^(ν-1)+...+c_ν, with ν < n_(k+1).

- c_1,...,c_ν are rational-coefficient polynomials in x_1,...,x_k.

[p. 3]

- All roots of (3) are roots of (2); c_ν is real. Hence, by the product of roots and their common absolute value,

(3.a) ±c_ν = a_(k+1)^(ν/n_(k+1)) = x_(k+1)^ν.

- The polynomial

(4) x^ν ∓ c_ν

also vanishes at x_(k+1).
- (3)=(4) <= irreducibility, equal degrees, both monic. Thus (3) has the form

(5) x^ν+c_ν.

- ν | n_(k+1) <= (5) divides the left side of (2).

**Case (i): ν=1** (necessarily so if n_(k+1) is prime).

(6) x_(k+1)+c_ν=0.

(7) x_(k+1)=-c_ν=d_0+d_1*x_k+d_2*x_k^2+...+d_j*x_k^j, with j < n_k.

- d_0,...,d_j are rational-coefficient polynomials in x_1,...,x_(k-1).
- Let x_k,x_k^(1),...,x_k^(n_k-1) be all the roots of

(8) x^(n_k)-a_k=0.

- Define x_(k+1)^(1),...,x_(k+1)^(n_k-1) by substituting the other roots of (8) for x_k in (7).
- These n_k values (including x_(k+1)) satisfy a monic degree-n_k equation over {R,x_1,...,x_(k-1)} (its coefficients are symmetric polynomials in the roots of (8)):

(9) x^(n_k)-n_k*d_0*x^(n_k-1)+...=0,

because

(9.a) x_k^i+(x_k^(1))^i+...+(x_k^(n_k-1))^i=0 for i=1,...,n_k-1.

- (2) is irreducible over {R,x_1,...,x_(k-1)} <= induction for the k roots x_1,...,x_(k-1),x_(k+1).
- (2) and (9) have common root x_(k+1); if n_k < n_(k+1), or if n_k=n_(k+1) and d_0 != 0, (9) differs from (2) (lower degree or different coefficient of the next-highest power) => contradiction.
- Remaining case: n_k=n_(k+1), d_0=0. Let d_l be the first nonzero coefficient in (7). Write y=x_(k+1)*a_k/x_k^l.

[p. 4]

(10) y^(n_k)-a_k^(n_k-l)*a_(k+1)=0.

- (10) <= y's definition, (2), (8), and n_k=n_(k+1).
- (10) is irreducible over {R,x_1,...,x_(k-1)} <= induction: the new radicand a_k^(n_k-l)*a_(k+1) still has p_(k+1) to exponent 1 and none of p_1,...,p_(k-1).
- y=a_k*(d_l+d_(l+1)*x_k+...+d_j*x_k^(j-l)) <= (7). As for (9), substitution of the roots of (8) and (9.a) give

(11) y^(n_k)-n_k*d_l*a_k*y^(n_k-1)+...=0.

- (11) differs from (10) since d_l != 0, but both have root y => contradiction. Thus ν=1 is impossible.

**Case (ii): ν>1** in (5).
- n_(k+1)=ν*n'_(k+1) with integer n'_(k+1)>1 <= ν | n_(k+1) and ν < n_(k+1).
- x^(n_(k+1))-a_(k+1) is divisible by x^ν+c_ν =>

(11.a) x^(n'_(k+1))-a_(k+1) is divisible by x+c_ν (substitute x^ν in the smaller polynomial).

- The system

(12) x^(n_1)-a_1=0, ..., x^(n_k)-a_k=0, x^(n_(k+1))-a_(k+1)=0

has each equation reducible in the field of the positive roots of the others (otherwise induction and the irreducible-equation argument above, with that equation last, would give Theorem 2).
- By (11.a) arrive at the system

(13) x^(n_1)-a_1=0, ..., x^(n_k)-a_k=0, x^(n'_(k+1))-a_(k+1)=0.

- (13) is of the same kind: the new positive root is -c_ν=x_(k+1)^ν in {R,x_1,...,x_k}, so the last equation is reducible; as before, any irreducible equation would imply the full independence, so all are reducible.
- The first k equations are unchanged; the last degree is reduced to a proper divisor of n_(k+1).
- Repeat with a highest-degree equation as the last one: either ν=1, giving the contradiction of case (i), or obtain another system by the same degree reduction.
- After finitely many steps ν=1 must occur (the sum of the degrees strictly decreases; at latest when the highest degree becomes prime) => contradiction; Theorem 2 proved.

**Corollary 1.**
- Set b_i=1 in (1.a) and apply Theorem 2 to x_i=p_i^(1/n_i). [note: stated without separate proof; the degree restriction is the standing one from the footnote on p. 2, not repeated in the corollary.]

## Computations
[p. 1-4]

None reported.

## Remarks
[p. 1-4]

No open questions or suggested improvements stated.

## Cites
[p. 2]

[1] L. E. Dickson 1926, Modern Algebraic Theories, p. 156: proof of Theorem 1 (irreducibility of x^n-a over the rationals under its hypotheses).
