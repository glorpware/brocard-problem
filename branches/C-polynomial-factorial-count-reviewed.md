# Fixed-polynomial factorial counts by grouped Vandermonde divisibility

The counting conclusion has a separate Lean proof linked under C5.24. This manuscript records the original argument and makes no priority claim. All logarithms are natural. Baseline: `1b9187c444631a7887f18b80a284ffe490832830`. This note was derived in the present investigation from the owner's brief, elementary valuation arguments, and the stated primary-source inputs. It uses no abc, GRH, or announced conjecture.

The published comparison is Bui–Pratt–Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, [DOI 10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021), Theorem 1.1 and Remark 1.4. The prime-power larger sieve comparison is Gallagher, [Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1). The proof below is written out and does not import an unverified counting theorem from either source.

### C5.25 Failure of arbitrary one-prime grouping

Plain statement: After discarding bad primes, grouping at one arbitrary good prime need not leave a positive Vandermonde denominator. For P(x)=x(x-2), deleting 2 and grouping at 3 gives the negative leading contribution N(log(3)/4-log(2)/2). Repeated roots also require reduced lifting depth.

Proof idea: Compare the complete order-N mass removed at the bad primes with the order-N gain at the grouped prime; keep the root multiplicity in the local valuation.

**Lean:** [`Brocard.PolynomialCount.grouping_loss`](../lean/Brocard/Analytic/GroupingLoss.lean) checks the normalized leading term and its sign, the exact full-depth alternatives at 3 and the sharp ceiling formula for powers.

## Obstructions to an unchecked extension

Three points must be checked before asserting a polynomial extension.

1. **Repeated roots change the lifting depth.** For \(P(x)=x^2\), the solutions of \(P(x)\equiv0\pmod{p^E}\) occupy \(p^{\lfloor E/2\rfloor}\) classes modulo \(p^E\), not at most two. The useful single class is modulo \(p^{\lceil E/2\rceil}\). A root with multiplicity \(e\) supplies depth about \(E/e\), not \(E\).

2. **Bad primes have linear mass.** For any fixed finite set \(\mathcal B\),

   \[
   \sum_{p\in\mathcal B}v_p(N!)\log p
   =N\sum_{p\in\mathcal B}\frac{\log p}{p-1}
     +O_{\mathcal B}(\log N).
   \]

   Deleting them incurs an \(O(N)\) loss, not an \(O(1)\) loss. That is exactly the scale of a proposed one-prime gain.

3. **The selected root must have multiplicity smaller than the total degree.** If all roots coalesce into one root of multiplicity \(d\), grouping gives depth \(E/d\), equal to the archimedean \(d\)-th-root scale. There is no strict improvement from that grouping alone.

For a concrete one-prime failure, take \(P(x)=x(x-2)\), \(d=2\). Delete the bad prime \(2\), and group at the good prime \(3\). Before allowing any positive window length, the leading denominator increment is

\[
\frac{\log3}{4}N-\frac{\log2}{2}N<0.
\]

Thus “choose any one good prime and delete the bad primes” does not establish positivity. This is a failure of that proposed estimate, not a counterexample to the counting conclusion. One can retain bad-prime information with a stronger local lemma, or use the finite-prime repair proved next.

### C5.24 Fixed-polynomial factorial count

Plain statement: For every fixed integer polynomial P of degree at least two and fixed nonzero integer s, the number of indices n<=X with P(x)=s n! for some integer x is O_{P,s}((1+log X)^3).

Proof idea: Factor the polynomial, retain multiplicity-aware prime-power collision depths, and group at a sufficiently large fixed finite set of good primes. Their extra determinant divisibility dominates the mass of every excluded prime.

**Lean:** [`Brocard.PolynomialCount.integral_polynomial_all_endpoints`](../lean/Brocard/Analytic/IntegralPolynomialEndpoint.lean) proves the count with a single constant for all real \(X\ge1\), using [the alternative argument for C5.46](C-polynomial-factorial-count-r3.md#c546-polylogarithmic-count-for-every-fixed-integral-polynomial). The finite set argument below remains a written proof.

## A finite-prime Vandermonde proof

### Unconditional theorem submitted for review

For each fixed \(P\in\mathbb Z[x]\) of degree \(d\ge2\) and fixed nonzero \(s\in\mathbb Z\), the following independently derived argument proves the candidate bound

\[
\#\{n\le X:\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
\ll_{P,s}(1+\log X)^3.
\]

This statement is a written mathematical deduction in this review. It is not attributed to a published paper, not formally verified, and not a priority claim. It should receive independent proof review before promotion in the claims register.

#### 4.1 Factorization and the finite exceptional set

By factorization over \(\mathbb Q\) and Gauss's lemma, write

\[
P(x)=c\prod_{j=1}^t f_j(x)^{e_j},
\qquad
d=\sum_{j=1}^t e_jd_j,\quad d_j=\deg f_j,
\]

where \(c\in\mathbb Z\setminus\{0\}\), the \(f_j\in\mathbb Z[x]\) are distinct primitive irreducible polynomials, and \(e_j\ge1\).

Let \(\mathcal B\) contain every prime dividing \(cs\), every leading coefficient, every nonzero discriminant of \(f_j\), and every nonzero pairwise resultant \({\rm Res}(f_i,f_j)\). For degree-one factors one may use \({\rm Res}(f_j,f_j')\) instead of a discriminant convention. This is a finite set depending only on \(P,s\).

At \(p\notin\mathcal B\), the reductions of the \(f_j\) are squarefree, have their expected degrees, and share no root. Every root of \(P\) modulo \(p\) belongs to exactly one \(f_j\), has multiplicity \(e_j\), and lifts uniquely as a root of \(f_j\) to every power of \(p\).

The elementary lifting assertion follows inductively from

\[
f(a+p^k t)\equiv f(a)+p^k t f'(a)\pmod{p^{k+1}}.
\]

If \(f'(a)\) is a unit modulo \(p\), exactly one \(t\bmod p\) produces the next lift.

#### 4.2 Local labels and the weighted collision estimate

Choose \(K\) distinct solution indices in \([N,N+H]\), and one corresponding integer \(x_i\) for each index. For \(N\ge2\) these \(x_i\) are distinct, since \(P(x_i)=s n_i!\) and factorial is strictly increasing there. Let

\[
\Delta=\prod_{i<j}(x_i-x_j)\ne0,\qquad E_p=v_p(N!).
\]

For each good prime \(p\le N\), label \(x_i\) by the unique simple root of some \(f_j\bmod p\) to which it reduces. Let \(e_a\) denote the multiplicity attached to label \(a\), and \(k_a\) its occupancy. The sum of the label multiplicities is at most \(d\).

For a solution with label \(a\), all other factors are \(p\)-adic units, so

\[
e_a v_p(f_j(x_i))=v_p(P(x_i))\ge E_p.
\]

Unique lifting then puts every member of that label in the same class modulo \(p^{\lceil E_p/e_a\rceil}\). Therefore

\[
v_p(\Delta)
\ge\sum_a\binom{k_a}{2}\frac{E_p}{e_a}.
\]

Weighted Cauchy–Schwarz gives

\[
\sum_a\frac{k_a^2}{e_a}\ge
\frac{K^2}{\sum_a e_a}\ge \frac{K^2}{d},
\qquad
\sum_a\frac{k_a}{e_a}\le K,
\]

and hence

\[
2v_p(\Delta)\ge E_p\left(\frac{K^2}{d}-K\right).
\tag{4.1}
\]

This preserves the correct \(1/d\) leading coefficient even when root multiplicities differ. Replacing every \(e_a\) by the largest multiplicity before applying Cauchy–Schwarz can lose that coefficient and is not an adequate substitute.

#### 4.3 Grouping at finitely many good primes

Assume first that \(P\) has at least two distinct complex roots. Then

\[
e_*=\max_j e_j<d,\qquad
\delta=\frac1{e_*}-\frac1d>0.
\]

Fix a finite set \(S\) of good primes. Partition the solution set by its root label at every \(p\in S\). There are at most \(d^{|S|}\) groups, independently of \(N\).

From this point take \(N\ge\max(\{2\}\cup S)\), so every selected prime
has positive factorial valuation and every solution has the required label.
The final fixed threshold will include this condition.

Within one group all \(K\) points share a label at \(p\in S\), so

\[
2v_p(\Delta)\ge \frac{E_p}{e_a}K(K-1)
\ge E_p\left[\left(\frac1d+\delta\right)K^2-K\right].
\tag{4.2}
\]

Put

\[
L=\log(N!),\qquad
F_N=\sum_{\substack{p\le N\\p\notin\mathcal B}}E_p\log p,
\qquad
L_S=\sum_{p\in S}E_p\log p.
\]

Combining (4.1) and (4.2), and discarding the nonnegative bad-prime valuations of the integer \(\Delta\), yields

\[
2\log|\Delta|
\ge K^2\left(\frac{F_N}{d}+\delta L_S\right)-K F_N.
\tag{4.3}
\]

#### 4.4 Archimedean size and the exact denominator

Polynomial growth supplies a constant \(C=C(P,s)\ge1\) such that every solution satisfies

\[
|x|\le C(n!)^{1/d}.
\]

Increasing \(C\) absorbs the finitely many bounded values of \(x\). Thus all the chosen \(x_i\) lie in an interval of length

\[
B_N=2C((N+H)!)^{1/d},\qquad
b_N=\log B_N=\frac1d\log((N+H)!)+\log(2C).
\]

The elementary Vandermonde upper bound is

\[
2\log|\Delta|\le K(K-1)b_N.
\tag{4.4}
\]

From (4.3)–(4.4), if

\[
D_N=\frac{F_N}{d}+\delta L_S-b_N>0,
\]

then, for a nonempty group \(K\ge1\), division by \(K\) gives

\[
K D_N\le F_N-b_N,\qquad
K\le\frac{F_N-b_N}{D_N}.
\tag{4.5}
\]

An empty group \(K=0\) contributes nothing and is handled separately;
no division by zero is made. The case \(K=1\) uses the empty Vandermonde
product \(\Delta=1\) and obeys the same displayed inequalities.

This is the exact comparison that must be made before claiming a one-prime or finite-prime gain.

#### 4.5 Choosing the finite set once and for all

Define

\[
C_{\mathcal B}=\sum_{p\in\mathcal B}\frac{\log p}{p-1},
\qquad
C_S=\sum_{p\in S}\frac{\log p}{p-1}.
\]

Legendre's formula gives

\[
L-F_N\le NC_{\mathcal B},\qquad
L_S=NC_S+O_S(\log N).
\]

The sum \(\sum_p\log p/(p-1)\) diverges. No prime number theorem is needed: for integers \(T\ge2\),

\[
\log(T!)=\sum_{p\le T}v_p(T!)\log p
\le T\sum_{p\le T}\frac{\log p}{p-1},
\]

while \(\log(T!)/T\to\infty\). Removing the fixed finite set \(\mathcal B\) preserves divergence.

Choose \(S\), depending only on \(P,s\), large enough that

\[
\delta C_S>\frac{C_{\mathcal B}+1}{d}+2.
\tag{4.6}
\]

If a selected prime has no root label, there are no solution indices beyond that prime, and the conclusion already holds. Otherwise the partition above is available.

Take any integer

\[
0\le H\le\left\lfloor\frac N{\log(2N)}\right\rfloor.
\]

For sufficiently large \(N\), \(H\le N\) and

\[
\log((N+H)!)-\log(N!)\le H\log(2N)\le N.
\]

Consequently

\[
\begin{aligned}
D_N
&=\delta L_S-\frac{L-F_N}{d}
  -\frac{\log((N+H)!)-L}{d}-\log(2C)\\
&\ge N\left(\delta C_S-\frac{C_{\mathcal B}+1}{d}\right)
  -O_{P,s,S}(\log N)
\ge N
\end{aligned}
\]

once \(N\) exceeds a fixed threshold. Equation (4.5) now gives

\[
K\le \frac{F_N}{N}\le\frac{\log(N!)}N\le\log N.
\]

Multiplying by the fixed number \(d^{|S|}\) of groups proves

\[
\#\{N\le n\le N+H:\ P(x)=s n!\text{ for some }x\in\mathbb Z\}
\ll_{P,s}\log N.
\tag{4.7}
\]

The constants can be very large; they are fixed because \(P,s\) are fixed.

#### 4.6 Covering and the one-distinct-root exception

Choose a fixed threshold \(N_0\ge64\), depending only on \(P,s\),
large enough for every preceding estimate and with \(N_0\ge\max S\).
For a dyadic integer \(A\ge N_0\), put
\[
h=\left\lfloor\frac A{\log(2A)}\right\rfloor,
\qquad J=\left\lceil\frac A{h+1}\right\rceil.
\]
Use the disjoint closed integer blocks
\[
N_j=A+j(h+1),\qquad
[N_j,N_j+\min(h,2A-1-N_j)],\quad 0\le j<J.
\]
They cover exactly the integers in \([A,2A)\), with a shortened last
block. Since \(t/\log(2t)\) is increasing here, every block diameter is
at most \(N_j/\log(2N_j)\), so (4.7) applies to that block. Also
\(J<\log(2A)+1\), and \(\log N_j\le\log(2A)\).
Thus the shell contains \(O_{P,s}((\log A)^2)\) eligible indices.
The finitely many integers below the first such dyadic shell contribute
\(O_{P,s}(1)\). Sum over shells up to \(\lfloor\log_2 X\rfloor\),
enlarging the final partial shell if necessary, to obtain
\(O_{P,s}((1+\log X)^3)\).

If \(P\) has only one distinct complex root, that root is rational: it equals \(-a_{d-1}/(d a_d)\). Clearing its fixed denominator writes the equation in the form

\[
A(vx-u)^d=B s n!
\]

with fixed nonzero integers \(A,B,v\) and fixed integer \(u\). For sufficiently large \(n\), Bertrand's postulate supplies a prime \(p\in(n/2,n]\) avoiding \(ABs\). The left-hand valuation is a multiple of \(d\), while the right-hand valuation is \(1\), a contradiction. Hence this exceptional case has only finitely many indices.

More generally, \(P=cQ^k\) with \(k\ge2\) is already eventually impossible by the same prime valuation argument after clearing fixed denominators. Also, if every root multiplicity \(e_j\) is at least two, a sufficiently large prime in \((n/2,n]\), outside \(\mathcal B\), gives an immediate contradiction. These special cases do not obstruct the general counting statement.

## 5. Scope, limitations, and the first unsupported step

| Issue | Correct treatment | First failure in an unchecked shortcut |
| --- | --- | --- |
| Squarefree \(P\), all primes good | One selected prime produces a strict \(E_p(1-1/d)\)-type gain; a sufficiently short window works. | No failure identified once the root-lifting and positive-denominator calculations are supplied. |
| Squarefree \(P\), bad primes simply discarded | Compare the selected-prime coefficient against the entire excluded mass. Use sufficiently many fixed good primes, or prove a stronger bad-prime clustering lemma. | Declaring that any one good prime supplies enough gain. |
| Repeated roots | Use root labels with multiplicities and weighted Cauchy–Schwarz, as in (4.1). | Claiming at most \(d\) classes modulo \(p^{E_p}\), or depth \(E_p\) at a root of multiplicity \(e>1\). |
| One distinct root | Separate it and use the large prime of factorial valuation one. | Claiming the grouped depth is strictly better than \(E_p/d\). |
| Nonmonic leading coefficient | Put its prime divisors in \(\mathcal B\); use the polynomial growth constant in the archimedean bound. | Treating every prime as a good simple-root prime without excluding leading-coefficient divisors. |
| Rational coefficients / denominator-clearing substitutions | Multiply by a fixed common denominator and absorb it into \(s\) and \(\mathcal B\). | Allowing denominators depending on \(N\) while still claiming a fixed exceptional set or fixed implied constant. |
| Primes dividing resultants | Exclude them or supply a separate local estimate. At good primes, exactly one factor vanishes. | Adding factor valuations as if the factors were pairwise \(p\)-adically coprime at those primes. |
| \(P\) or \(s\) varying with \(X\) | The proof above asserts no uniformity in such variation. | Treating \(d^{|S|}\), the exceptional set, or the threshold as absolute. |

The resulting scope is all fixed \(P\in\mathbb Z[x]\) of degree at least two and fixed \(s\ne0\), with integer \(x\). Fixed rational coefficients can also be included by clearing denominators. The proof is unconditional and uses elementary factorization, unique lifting of simple roots, weighted Cauchy–Schwarz, valuations of factorials, and a Vandermonde product. It neither proves finiteness for the remaining Brocard case nor provides a bound on the largest possible solution.

The finite-prime grouping is a repair to the unsupported arbitrary-one-good-prime step; it is not an external theorem being cited. A one-good-prime proof of the full scope may be possible by retaining bad-prime clusters with bounded precision losses, but that stronger local lemma was not needed or assumed here.
