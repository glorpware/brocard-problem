# Brown counting continuation: gap-weighted packing and isolated-index tests

Date: 2026-12-11. Base: 18e3903f689a990b9e491a6859dbae2c06d938bf on
research/chatgpt-brown-packing-20261210-r3, tree
65d798effd98e4d359ca89997727c73d97fb73fb, verified from the live GitHub ref.
This is a continuation of that dedicated branch; main and other research refs
are not modified. All logarithms are natural. No abc, GRH or announcement
hypothesis enters the arguments.

Evidence status: **new author-checked written proof candidates, pending
independent review**. Use provisional/heuristic status, not derived or
formalized, under the repository's rules. The already reviewed C5.40–49
retain their original scope and status. This session exposes a writable
GitHub API but no independent researcher/subagent tool, no authenticated
shell checkout, no owner workspace, and no Lean/Lake executable. The
registry, generated index, and imports are intentionally left unchanged
rather than fabricating a project-tooling or referee pass. A standalone
Lean algebra draft is included but unbuilt. Local diagnostics are described
in section 5. No priority claim or new finite Brown search is made.

## 1. Gap-sensitive layered signs and a better Brown count

**Candidate theorem.** With c = log 2 + (log 3)/2,

$$
B(X)\le \frac{\pi^2}{12c^2}(\log X)^3
       +O((1+\log X)^{5/2}).
$$

The coefficient is 0.5327927838355025..., compared with 1.727462255817899...
in C5.48. The exponent is unchanged. The improvement exploits actual index
gaps rather than using a common worst-case span for every pair.

### Layered arithmetic

At a Brown index i >= 4 put T_i=i!/4. Write x_i(x_i+1)=T_i, with the
representative x_i chosen from the two integer roots so that the full
2-part of T_i divides x_i. For each p|T_i write sigma_i(p)=+1 when its
entire prime-power block divides x_i and -1 when it divides x_i+1.
Construct a finite-support real vector with coordinates indexed by
prime-power levels (p,e), e>=1:

$$
z_i(p,e)=
\begin{cases}
\sigma_i(p)\sqrt{\log p},& e\le v_p(T_i),\\
0,& e>v_p(T_i).
\end{cases}
$$

Its squared norm is log T_i. For distinct Brown indices i<j, the inner
product is the weighted signed agreement computed with base T_i, because
T_i|T_j. In C5.42 the agreeing blocks divide the nonzero integer x_i-x_j.
The signed heights give |x_i-x_j| <= 4 sqrt(T_j). Therefore

$$
\langle z_i,z_j\rangle
\le \log(j!/i!)+C,\qquad C=4\log 2.
$$

For i,j in [Y,Y+H] this is at most L(j-i)+C, with L=log(Y+H).
Unlike the frozen-base estimate, its error depends on j-i. In each of the
two classes defined by the sign at 3, the levels at primes 2 and 3 up to
v_p(Y!/4) are aligned. Their total weight is
W(Y)=v_2(Y!/4)log 2+v_3(Y!/4)log 3 = cY+O(log Y).
For sufficiently large Y both primes occur. Put W'=W(Y)-C and
M=(Y+H)L, an upper bound for every squared norm in the shell.

### Sliding weighted blocks

In a sign class let n_1<...<n_m be the solution indices. Choose an integer
k>=2 and nonnegative weights a_1,...,a_k summing to one. Write
Q=sum a_r^2, A_r=sum_{j<=r}a_j and S=sum_{r=1}^{k-1} A_r(1-A_r).

For any k consecutive rows, the squared norm of their weighted sum is
at least W(Y). Expanding it, applying the pair-distance estimate to
the off-diagonal entries and using 2 sum_{r<s}a_r a_s=1-Q gives

$$
W'-MQ
\le 2L\sum_{r<s}a_r a_s(n_{j+s-1}-n_{j+r-1})
=2L\sum_{r=1}^{k-1} A_r(1-A_r)(n_{j+r}-n_{j+r-1}).
$$

The equality expands each distance into its intervening adjacent gaps.
Sum over j=1,...,m-k+1 when m>=k. A particular adjacent gap is counted
at most once for each r, so the sum of all weighted gap sums is at most
S(n_m-n_1) <= SH. Consequently if W'>MQ,

$$
m\le k-1+\frac{2LSH}{W'-MQ}.
\tag{1}
$$

When m<k the same conclusion is trivial; empty classes require no
definition of n_1 or n_m. This argument is purely finite, and does not
assume uniform spacing of the solutions.

### Sine weights and optimization

Take a_r=(cos((r-1)pi/k)-cos(r pi/k))/2. These weights are positive
and telescope to one. Their prefix is A_r=(1-cos(r pi/k))/2.
The elementary finite sine-square sums, valid for k>=2, give

$$
S=k/8,\qquad
Q=(k/2)\sin^2(\pi/(2k))\le \pi^2/(8k).
$$

Choose k=max(2,ceil(pi^2 M/(4W'))) when W'>0. This ensures MQ<=W'/2.
Equation (1) becomes m<=k-1+LkH/(2W'). Summing over the two classes,

$$
K\le 2(k-1)+LkH/W'
\le \frac{\pi^2 LHM}{4(W')^2}+O(k+LH/W').
\tag{2}
$$

In the last inequality, rounding contributes at most one for sufficiently
large Y, when M/W' tends to infinity. The denominator is positive.

One check on the choice of weights: for a continuum rank density f>=0
with integral one, put F(t)=integral_0^t f, b=integral F(1-F),
q=integral f^2, on [0,1]. Cauchy--Schwarz gives
bq >= (integral_0^1 sqrt(u(1-u)) du)^2 = pi^2/64.
Equality is achieved by f(t)=(pi/2)sin(pi t), with
F(t)=(1-cos(pi t))/2. This optimizes this particular continuum
rank-profile product, not all possible arithmetic arguments.

### Actual integer shells

Choose a fixed large integer Y_0, and let
Y_{j+1}=Y_j+floor(Y_j/sqrt(log Y_j)). Cover the integers by
[Y_j,Y_{j+1}-1], truncating the last block at floor X. Write
u=log Y_j and h=(Y_{j+1}-Y_j)/Y_j. Then h=u^{-1/2}+O(1/Y_j).
In (2) we may use the full span H=Y_{j+1}-Y_j as an upper bound,
L=log Y_{j+1}, M=Y_{j+1}L, W'=cY_j+O(u), and k=O(u).
This gives, uniformly in sufficiently large shells,

$$
K_j\le \frac{\pi^2}{4c^2}h u^2+O(u).
$$

Indeed (1+h)L^2=u^2+O(hu^2), and h^2u^2=O(u). Also
(log Y_{j+1})^3-u^3=3hu^2+O(u).
The increment of (log Y_j)^{3/2} is bounded below by a positive constant
eventually, so there are O((log X)^{3/2}) full shells and the total
O(u) error is O((log X)^{5/2}). Sum the cubic increments up to the
last shell's start <=X, and use (2) to charge the last (possibly full)
shell separately, O((log X)^{3/2}). The finitely many initial indices
are absorbed in the error. This proves the claimed coefficient and
error order.

The decisive checks are distinct integer representatives, orientation
before pairing, zero padding of the prime-power levels, retention of the
diagonal, nonnegative rank weights, and exact summation over overlapping
groups. A window with only one solution remains compatible.

## 2. A logarithmic counting theorem for non-split fixed polynomials

**Candidate theorem.** For fixed integral P of degree d>=2 and fixed
nonzero integral s, if P does not split into linear factors over Q, the
number of indices n<=X with P(x)=s n!, x integral, is O_{P,s}(1+log X).

Let G be the Galois group of the splitting field of the squarefree radical
of P. For g in G let d_g be the sum of the multiplicities in P of the
complex roots fixed by g (count each distinct root once with its
multiplicity). If any g fixes no simple root of P, then in fact only
finitely many indices occur: Chebotarev gives a positive natural density
of good primes with that Frobenius class, hence a prime in (n/2,n] for
every sufficiently large n. At such a prime v_p(s n!)=1 while any root
of P mod p belongs to a factor of multiplicity >=2 (or there is no root).
Thus valuation one is impossible. This is stronger than only checking
whether every root is multiple.

Otherwise every g fixes at least one simple root. Put

$$
\mathcal A=|G|^{-1}\sum_{g\in G}1/d_g.
$$

We have d_g<=d, and if G is nontrivial some d_g<d because its action
on the radical roots is faithful. Thus A>1/d. At all good primes p
(those outside a fixed finite set excluding primes dividing s, leading
coefficients, radical discriminant and ramification), d_p=d_g for the
Frobenius class of p. Chebotarev supplies the natural densities of these
classes. Fact 2.1 and Theorem 3.1 of Lenstra's lecture note give the
fixed-root correspondence and natural-density statement:
https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf (p. 3).

### Factorial mass

For a fixed set of primes of natural density rho, partial summation and
the prime number theorem give sum_{p<=N in S} log p/p = (rho+o(1))log N.
Replacing N/p by floor(N/p) costs O(N) total; contributions from all higher
prime powers are bounded by N sum_p log p/[p(p-1)] = O(N).
Therefore its logarithmic factorial mass is (rho+o(1))N log N.
This is also Berend--Harmse, Proposition 4.1 (2006); their Theorem 4.1
uses prime-root densities for pointwise factor-capacity exclusions.
Primary page 1750 checked:
https://doi.org/10.1090/S0002-9947-05-03780-3
(PDF mirror https://scispace.com/pdf/on-polynomial-factorial-diophantine-equations-3tdp9mkzz2.pdf).
No claim is made that their established exclusions are new.

Write M=log(|s|N!). Discarding finitely many bad primes costs O_P,s(N),
which is harmless here because the gain is of order N log N (unlike
C5.46, which only gains order N). For e_p=v_p(N!) at good primes p<=N,

$$
\sum e_p\log p=(1+o(1))M,\qquad
\sum e_p\log p/d_p=(\mathcal A+o(1))M.
$$

### Vandermonde gain at positive density of primes

In [N,N+H], choose one witness x_i for each of k distinct indices, so
V=product_{i<j}(x_j-x_i) is a nonzero integer. At a good prime, the
squarefree radical has simple reduction. Hensel lifting gives one
p-adic root alpha per root residue. If its multiplicity in P is m_alpha,
then all witnesses in that class have v_p(x-alpha)>=e_p/m_alpha.
For occupancy k_alpha the same-root differences supply

$$
2v_p(V)\ge e_p\sum_\alpha (k_\alpha^2-k_\alpha)/m_\alpha
\ge e_p(k^2/d_p-k).
$$

The last inequality is weighted Cauchy--Schwarz using the sum of local
multiplicities d_p, and sum k_alpha/m_alpha<=k. Summing directly gives
2 log|V| >= (A+o(1))M k^2 - (1+o(1))M k, with errors uniform in k.
The signed leading-term bound |x_i| <<_{P,s} (i!)^{1/d} implies, for
fixed eta>0 and H<=eta N, that
2 log|V| <= k(k-1)((1+eta+o(1))M/d).
For k>=1 division by kM gives

$$
k\lbrace\mathcal A-(1+\eta)/d+o(1)\rbrace
\le 1-(1+\eta)/d+o(1).
$$

Choose any fixed 0<eta<d A-1; the denominator is bounded positively
eventually. Thus k=O_{P,s,eta}(1) in a relative-length window.
Geometric integer blocks (start N, advance floor(eta N)+1) cover the
indices up to X in O(log X) such windows; truncate the last block.
This proves the claimed logarithmic count. The no-simple-fixed-root
case was finite already. Repeated roots and nonmonic coefficients are
included; the data P,s must be fixed.

Example P=X(X-1)(X-2)(X^2+1), d=5. The two Frobenius types have
d_g=5 and 3, each density 1/2, so A=4/15 and eta<1/3 works.
The particular factor-density test in Berend--Harmse Theorem 4.1
does not exclude this example: its sole non-linear irreducible factor
has root density 1/2, degree share 2/5, and factors containing rational
roots have density one. This does not claim that no other finiteness
theorem applies to the example.

For Brown P=X^2-1 the group is trivial and A=1/2=1/d; the positive
density gain disappears. This method does not reduce the Brown exponent.

## 3. A pointwise, unconditional growing exclusion for neighbor square classes

**Candidate theorem.** There are effective absolute delta>0 and n_0
such that for every Brown n>=n_0, writing a=(m-1)/2, b=a+1,

- the squarefree part d_a of a satisfies d_a>n^delta/4;
- the squarefree part d_b of b is either 1 or exceeds n^delta/4.

This is a growing unconditional exclusion for an isolated solution, not
a bound for a subset of a counting family. It extends the fixed
squarefree part route A5.5/A6.21; the earlier A5.6 fixed-600 claim has
different evidence/cutoffs and is not promoted here.

For a=d_a u^2, b=d_b v^2 and every odd prime n/2<p<=n, v_p(ab)=1.
For p not dividing the selected squarefree part, the corresponding
square-containing neighbor cannot be divisible by p; the other is.
Reducing their difference modulo p shows
(-d_a/p)=+1 if p does not divide d_a, and (d_b/p)=+1 if p does not
divide d_b. In particular no terminal prime can have character value -1
for either signed radicand. The signed radicand -d_a is never a square
over Q; +d_b is nontrivial unless d_b=1.

### Uniform terminal nonresidue lemma

Let chi be a nonprincipal real quadratic Dirichlet character of
conductor q>=2. For all sufficiently large real x, uniformly for
q<=x^delta with a sufficiently small effective absolute delta>0, there
is a prime p in (x/2,x] with chi(p)=-1.

Use Thorner and Zaman, *Refinements to the prime number theorem for
arithmetic progressions*, Math. Z. 306 (2024), article 54,
https://doi.org/10.1007/s00209-023-03414-3.
Theorem 1.1 in the primary preprint v2 (21 September 2021), p. 1,
https://arxiv.org/pdf/2108.10878, was read and its displayed statement
visually checked. It gives the weighted prime count in a reduced class
in (x-h,x], with main term lambda h/phi(q) and relative error
O_epsilon(exp(-c_1 log x/(log q + (log(x/h))^(2/3)
(log^+ log(x/h))^(1/3) + (log x)^(2/5)(log log x)^(1/5)))).
The hypothesis is lambda h/phi(q)>=x^(theta+epsilon);
theta=32/37 in the exceptional-real-zero case and 7/12 otherwise.
The constants are effective. If an exceptional zero beta_1 exists,
lambda is the interval average of 1-chi_1(a)t^(beta_1-1) for
its associated nontrivial real character chi_1 modulo q;
otherwise lambda=1.

Take h=x/2. Select a reduced class a with chi(a)=-1 and, if chi_1
exists, chi_1(a)=-1. This is always possible: if the two real characters
are equal, choose any nontrivial value; if distinct, their combined map
to {+1,-1}^2 has image the full four-element group, since each character
and their product are nontrivial. Thus lambda>=1 in all cases. Choose
epsilon=1/100 and delta<=1/100 sufficiently small. Then
lambda h/phi(q)>=x^(1-delta)/2 >= x^(32/37+epsilon) eventually.
For q<=x^delta the denominator in the exponential is <=2 delta log x
eventually. If C_epsilon is the effective implied error constant in
Theorem 1.1, further shrink delta so
C_epsilon exp(-c_1/(2 delta))<1/2. The weighted prime sum is then
positive uniformly in the conductor. This explicitly handles, rather
than assumes away, exceptional real zeros. No numerical delta or onset
is extracted here.

Apply the lemma to the primitive quadratic character of the signed
squarefree radicand. Its conductor is the absolute fundamental
discriminant, at most four times the squarefree part. The terminal prime
contradiction proves the two stated inequalities. For the upper square
case +1 the character is principal and the argument genuinely fails.
This is much weaker than a GRH-scale exponential-in-sqrt(n) discriminant
bound, but uses no unproved hypotheses and applies to growing conductors.
The missing upper square case and both unrestricted large squarefree
parts remain open.

## 4. Exact Pell coefficient: detection gap and a local-profile obstruction

Compare the existing E3.4/E-factorial-orders.md (unit generation) and
the other research branch
research/side-pell-exact-dilation-spectrum at
efdefa4ed31b2f65324732505956802675615c9e, A6.64–69. The latter
already shows why internal conductor plateau tests can pass at a
nonsolution (n=10, B=4301); we do not re-register that result.

Let F=n!, n>=4; its nonsquareness follows from a prime in (n/2,n].
Let beta=A+B sqrt(F) be the least totally positive unit >1 of
Z[sqrt(F)], with positive integers A,B and norm one.
Write R=log beta=arsinh(B sqrt F), R0=arsinh(sqrt F).
The Brown condition is exactly B=1. For a prime ell let r_ell be
the least positive exponent for which the coefficient of sqrt(F)
in beta^r is divisible by ell. It exists by reduction of the unit
in the finite ring modulo ell. The quadratic-order narrow class number
formula (as in A6.39), applied to the inclusion
Z[ell sqrt(F)] inside Z[sqrt(F)], gives

$$
\frac{h^+(4F\ell^2)}{h^+(4F)}
=\frac{\ell-\chi_{4F}(\ell)}{r_\ell}.
$$

The relative unit index is exactly r_ell; if ell divides the conductor
or the field discriminant, the imprimitive character is zero and
the numerator is ell. Thus equality to the maximal ratio
ell-chi_{4F}(ell) is equivalent to r_ell=1, or ell|B.
This statement also applies to the primes external to F.
At ell|F the binomial expansion gives r_ell=1 or ell according as
ell divides B or not.

If all tests through Y>=n show that r_ell>1, let q_Y be the least
prime >Y. Then either B=1 or B>=q_Y. Hence the regulator has the
forbidden interval

$$
R=R_0\quad\text{or}\quad R\ge \operatorname{arsinh}(q_Y\sqrt F),
\qquad R-R_0\ge \log q_Y-1/(4F)\quad(B>1).
$$

The last inequality follows from
0<=arsinh(t)-log(2t)<=1/(4t^2) for t>0.
Equivalently the normalized E3.4 class-number statistic
Z=R0/R equals 1 or is at most R0/arsinh(q_Y sqrt F).
For Y=n, PNT and Stirling give the gap in Z as (2+o(1))/n,
rather than the unconditional untargeted coefficient-2 gap of order
1/(n log n). For any fixed a>=1, Y=n^a gives (2a+o(1))/n.
An independent enclosure lying wholly on one side of the midpoint
of this gap decides the coefficient after those tests. A numerical
regulator approximation obtained by computing the same fundamental
unit is not an independent exclusion. This does not yet supply a
uniform independent class-number or regulator estimate.

### A broader-family counterexample to a purely local overshoot bound

For any n>=4, T=n!, t=T/2, and any prime q>n, set
F_q=(tq)^2+2t=T(1+Tq^2/4). It has exactly the factorial valuations
at every prime p<=n, because T/4 is divisible by each such p and
the extra cofactor is coprime to T. Also q does not divide F_q.
The unit (tq^2+1)+q sqrt(F_q) has norm one. For every integer
1<=y<q,

$$
(tqy)^2<F_q y^2+1<(tqy+1)^2
$$

since the difference from the lower square is 2ty^2+1, strictly
less than 2tqy+1. So the fundamental positive norm-one unit has
coefficient exactly q. In particular F_q is nonsquare, as it is
strictly between consecutive squares at y=1.
It passes every coefficient-coprimality or nonmaximal conductor
ratio test at primes dividing F_q and at any prescribed finite
set of other primes, if q is chosen outside that set.
The least exterior prime divisor of its coefficient is arbitrarily
large for fixed n, despite the identical internal factorial profile.

**Scope:** F_q is not n!: it has extra prime factors >n and a larger
archimedean height. This is not a counterexample to a theorem using
the exact factorial size and support. It demonstrates that valuation
profile and internal plateau information alone, in this wider model,
cannot force an exterior prime bound or coefficient one. To address
the exact Brown problem one must exploit the simultaneous size/support
condition F=T; it cannot be dropped. No uniform exterior prime bound
for actual factorials is asserted.

## 5. Author diagnostics and next review

The script scripts/analytic/check_gap_weighted_packing.py was executed
under CPython 3.13.5 using only the standard library, exit 0.
Reproduce with
    python3 scripts/analytic/check_gap_weighted_packing.py

Exact tests: 6075 exhaustive rational rank-gap cases (k=2..4, positive
weights from 1..3 before normalization, gap alphabet {1,3}, m<=k+2);
1000 seeded randomized rational rank cases, 966 positive-denominator
synthetic layered families; 90 engineered radicands (n=4..12, ten
specified primes 13..251), checking each smaller coefficient by
integer square comparison and checking the fundamental coefficient by
continued fractions; the nine actual factorials 4..12 using target
order continued fractions and independent base-order first return
(the continued-fraction algorithm itself is shared); 48 exact
local Vandermonde cases at p=7..31, depths 1..3, including a repeated
root. Sine identities were separately evaluated numerically for
k=2..512; these floating checks are diagnostics, not the proof.
No independent class-number counts were performed. The exact results
include B_10=4301=11*17*23, and internal compatibility at n=12 with
external witnesses 13,17,19. These are checks in an already classified
small range, not a search extension.

Script SHA256: fef802519690189c9a6d966f18ac1ef993be1cf55629673482e1e768a9100b2d
Output SHA256: da072bcf37a629ca519cd1d2adc1ce9b761458bb8e37d17b8eaad40519ebf8de
Output is retained as docs/data/brown-packing-continuation-results.json.

The analytic proofs were self-checked sequentially, including the
m<k case, the variable-height summation, repeated roots, the positivity
of the polynomial denominator, and simultaneous nontrivial characters
in the exceptional-zero branch. Independent hostile review, project
checker, Python project suite, pinned Lean build and axiom audit were
not available in this session and remain pending for this continuation.
The previous commit's successful checks apply to that commit, not
these new files. Do not mark the new claims derived/computed/formalized
without their respective project gates.

The new pointwise result removes all sufficiently large nonsquare
neighbors of polynomially bounded squarefree part (and lower squares).
It does not settle the upper-square family, nor isolated solutions
with both signed squarefree parts large. The optimized packing bound
still permits infinitely many sufficiently sparse indices. The next
substantive target is to obtain a global bound or a short independent
certificate for the first-return coefficient B of the actual factorial
order, not merely its internal valuations. A second target is a stronger
uniform terminal nonresidue theorem exploiting the fact that the
discriminant is itself supported on factorial primes.
