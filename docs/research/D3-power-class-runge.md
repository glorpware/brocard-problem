# Simultaneous power classes of factorials and factorial successors

Date: 2026-12-11. Continuation of research/side-pade-triple-cutoff.
Parent reservation: 56469c269ec29c3b0564c36b2e711a4e3afa8876.

Status: unconditional written proof candidates, author self-audit; finite
exact computations separately recorded. No independent referee or Lean
build is claimed for this continuation. None of the previous review passes
is transferred to these new statements.

## 1. Uniform power-product obstruction (D3.29)

Let r>=2, F,L>=1 be integers, A_1,...,A_t distinct positive divisors
of L, and 0<=e_i<r integer exponents. Put k=sum e_i>0 and assume r|k.
If

\[
                 F>4(4r^2L)^k,                                      \tag{1}
\]

then the positive integers U=prod (F A_i)^e_i and
V=prod (1+F A_i)^e_i cannot both be perfect rth powers. The result
does not require the A_i to form a divisibility chain.

Proof. Suppose U is an rth power, and write s=k/r. Then
prod A_i^e_i=a^r for an integer a>=1, since F^k=(F^s)^r and
all prime valuations of the remaining integer are divisible by r.
In particular a<=L^s. Set

\[
 P(X)=\prod_i(1+A_iX)^{e_i},\quad
 B(z)=\prod_i(1+z/A_i)^{e_i/r}=\sum_{j\ge0} b_j z^j.
\]

For real X>1 the positive root is S(X)=P(X)^{1/r}=a X^s B(1/X).
We may regard B as a product of k binomial series with exponent 1/r
by repeating factors. Each binomial coefficient has absolute value
at most 1 (for j>=1 bound the numerator in absolute value by
(j-1)!). Also r^(2j) binom(1/r,j) is integral: write it as
r^j prod_{u=0}^{j-1}(1-ru)/j!. At a prime dividing r the factor
r^j clears the factorial denominator. At a prime not dividing r
the numerator contains at least floor(j/p^b) multiples of p^b
for each b>=1, by the unique residue class for u. This proves
integrality, including composite r. Since each A_i divides L,
convolution and the count of weak compositions give

\[
   (r^2 L)^j b_j\in\mathbb Z,\qquad
   |b_j|\le {k+j-1\choose k-1}\le 2^{k+j}.
\]

Put D=(r^2 L)^s and Q(X)=a sum_{j=0}^s b_j X^(s-j).
Then DQ has integer coefficients. For F>=4 the geometric bound
for the omitted series gives

\[
 |S(F)-Q(F)|\le a F^s 2^k\sum_{j>s}(2/F)^j
                 \le a\,2^{k+s+2}/F <1/D.
\]

The last strict inequality follows from (1), because
D a 2^(k+s+2) <= r^(2s)L^(2s)2^(k+s+2)
<= (r^2 L)^k 2^(2k+2), using 2s<=k.

We must also show the error is NONZERO; merely approximating an
integer by a rational is insufficient. Since some e_i is between
1 and r-1 and the active roots -1/A_i are distinct, P is not an
rth power polynomial. Thus some b_j with s<j<=k is nonzero:
otherwise S(X)-Q(X)=O(X^(s-k-1)) as X tends to positive infinity,
and factoring P-Q^r=(S-Q) sum_{h=0}^{r-1} S^(r-1-h) Q^h
would give P-Q^r=O(X^(-1)). The polynomial would vanish identically,
contrary to its root multiplicities. Let ell be the first such j.
Then |b_ell| >= (r^2 L)^(-ell), while at F>=4

\[
 \left|\sum_{j>\ell}b_j F^{-j}\right|
 \le 2^{k+\ell+2}F^{-\ell-1}< |b_\ell|F^{-\ell}.
\]

Here (1) is stronger than F>2^(k+ell+2)(r^2 L)^ell.
Therefore S(F)-Q(F) is nonzero. If V=P(F) were an rth power,
S(F) would be an integer and D(S(F)-Q(F)) a nonzero integer of
absolute value strictly less than 1. Contradiction.

This is a coarse explicit specialization of the classical Runge
polynomial-part method, not a new general Runge theorem. The bound
depends on the total exponent k, not just the number of active A_i.
The sum condition is essential to this proof (polynomial degree
divisible by r); we do not claim a counterexample for every possible
extension omitting it. Repeated active A_i can make P an exact
rth power. The size condition cannot simply be dropped: with
F=8, A=(1,36), r=2, e=(1,1), U=8*288=48^2 and V=9*289=51^2.

## 2. Joint rank, and a rank lower bound for shifted factorials (D3.30)

Let r be prime and let G_r be the F_r-vector space of positive
rational numbers modulo rational rth powers, written additively.
For positive integers N,H with H>=1, let L=(N+H)!/N!.
For any t distinct indices n_i in [N,N+H], suppose

\[
        N!>4(4r^2 L)^{(r-1)t}.                                      \tag{2}
\]

Then the t vectors

\[
        (1,[n_i!],[n_i!+1])\in \mathbb F_r\oplus G_r\oplus G_r
\]

are linearly independent. Indeed any nonzero relation has
representatives 0<=e_i<r, total exponent k>0 divisible by r,
and both products in Section 1 are rational rth powers, hence
integer rth powers because the products are positive integers.
Apply Section 1 with F=N!, A_i=n_i!/N!, each dividing L and
distinct since n_i>=N>=1. Condition (2) implies (1).

In particular, for a set of t Brocard indices (r=2), the t-1
classes [n_i!/n_1!] for i>1 must be linearly independent modulo
squares whenever (2) holds. This is equivalent to independence
of the augmented vectors (1,[n_i!]); it is not an assertion that
unaugmented factorial classes are always independent. For fixed
t and H<=c N/t, c<1, (2) follows eventually: log L<=H log(N+H)
and log N!=N log N+O(N). Thus the obstruction covers some patterns
with spans much larger than the logarithmic Padé cluster scale.

For all H+1 indices simultaneously, suppose (2) holds with
t=H+1. Define

\[
 \rho_r(N,H)=\dim\langle[N+1],\ldots,[N+H]\rangle,\qquad
 \sigma_r(N,H)=\dim\langle[N!+1],\ldots,[(N+H)!+1]\rangle
\]

in G_r. Projection of the augmented vectors to the first two
coordinates has rank 1+rho_r: subtract the first vector from each
of the others, so the resulting differences are the cumulative
products of increments. Those cumulative classes span exactly the
increment classes by taking successive differences; the first
vector is independent of the differences by its first coordinate.
The dimension of the joint span is H+1 and is at most the sum of
the ranks of its two projections (first two coordinates, last
coordinate). Consequently

\[
          \boxed{\sigma_r(N,H)\ge H-\rho_r(N,H).}                   \tag{3}
\]

This can be certified by factoring ONLY the H ordinary integers
N+1,...,N+H. Let S(N,H) count these increments with no prime
factor greater than H. Their classes span a subspace of dimension
at most pi(H); each other increment adds at most one dimension.
Hence

\[
          \sigma_r(N,H)\ge\max(0,S(N,H)-\pi(H)).                    \tag{4}
\]

These are lower bounds on rank, not statements that any designated
factorial successor is nonsquare.

## 3. A square-root window scale and mean rank (D3.31)

For fixed prime r and fixed 0<c<1/sqrt(r-1), condition (2) with
t=H+1 holds for every sufficiently large N and every positive
integer H<=c sqrt(N). Indeed the log of its right side is at most

log 4+(r-1)(H+1)(log(4r^2)+H log(N+H))
<= ((r-1)c^2+o(1)) N log N,

uniformly in H, whereas log N!=N log N+O(N). Strict slack gives
the stated uniform threshold, not an explicit numerical onset.

There is also a mean rank consequence. Fix a positive integer X
tending to infinity, H=floor(c sqrt(X)), and M=floor(X/H).
Use the M consecutive increment blocks

  (X+jH, X+(j+1)H],   0<=j<M.

The corresponding factorial windows include both endpoints and
satisfy (2) uniformly. They need not be disjoint as sets of
factorial indices; their increment blocks are disjoint.

The number of H-smooth integers in (X,2X] is
(1-log 2+o(1))X. For completeness, count incidences of primes p>H:

\[
 \sum_{H<p\le2X}\big(\lfloor2X/p\rfloor-\lfloor X/p\rfloor\big)
 = X\sum_{H<p\le2X}1/p+O(\pi(2X))
 =(\log 2+o(1))X
\]

by the classical Mertens prime-reciprocal formula and
pi(Y)=O(Y/log Y). An integer counted at least twice has two
distinct primes greater than H; each such prime is at most
2X/H=O(sqrt X). There are O(X/log^2 X) possible pairs, and
at most 2X/H^2=O(1) positive multiples of each pair product
in the range. Counting pairs bounds the surplus of incidences
even when an integer has more than two such primes. The
surplus is o(X); repeated powers of one prime do not cause
extra incidences. This proves the claimed smooth count.

The omitted final increment block has length <H. Also
M pi(H)=O(X/log X). Summing (4) gives

\[
 \sum_{j=0}^{M-1}\sigma_r(X+jH,H)
                 \ge (1-\log 2+o(1))X.
\]

Equivalently the mean of sigma_r/H over the blocks is at least
1-log 2-o(1). For each fixed a<1-log 2 with 0<=a, at least
((1-log 2-a)/(1-a)-o(1)) of the blocks have rank >=aH:
use sigma_r<=H+1, the stated lower mean, and the upper bound
aH on the remaining blocks. The last statement is a lower
bound on a fraction of blocks, not a density-one assertion.

No independence between different windows is inferred. This
mean result uses classical Mertens/Chebyshev estimates, not abc,
GRH or conjectural smooth-number estimates in short intervals.
The same result is not claimed for every individual block.

## 4. A concrete four-index exclusion uniform in D (D3.32)

For every integer D>=1 and a>=32, set u=D a^2, v=D(a+1)^2.
Then

\[
  \prod_{j\in\{u-1,u,v-1,v\}}(j!+1)
\]

is NOT a square, and in particular the four indices cannot
all be Brocard indices. D may grow arbitrarily with a.

Proof. The four indices are distinct positive integers. Their
unshifted factorial product is
((u-1)! (v-1)!)^2 uv, a square since uv=(D a(a+1))^2.
Let N=u-1, H=v-u+1, L=v!/(u-1)!, F=(u-1)!.
Since a>=32, 15H<=15D(2a+2)<=D a^2=u
(the polynomial a^2-30a-30 is positive at 32 and increasing).
Also v<=2u and u>=1024, so 8v^2<=u^3.
There are floor(u/2) factors of (u-1)! from ceil(u/2)
through u-1, each >=u/2. Therefore

\[
 F\ge (u/2)^{\lfloor u/2\rfloor},\qquad
 L^4\le v^{4H}\le (u/2)^{6H}.
\]

Here floor(u/2)-6H>=u/10-1>18. Since u/2>=2, it follows
F>2^18 L^4=4(16L)^4. Apply Section 1 with r=2,k=4.
For nonsquare D neither individual adjacent factorial ratio
u or v is a square; the obstruction concerns a dependency
between two ratios, not just a repeated unshifted squareclass.

## 5. Evidence, literature and self-audit

The proof borrows the polynomial part at infinity idea of Runge's
method, e.g. Hajdu, Herendi, Tengely and Varga, *Square values of
Littlewood polynomials*, Ramanujan J. 65 (2024), 1205-1226,
doi:10.1007/s11139-024-00935-1, Section 3, Proposition 3.1 and
following discussion. We inspected the publisher HTML. Their
statement concerns Littlewood polynomials; our divisor-denominator
bound and factorial-rank application are derived here, not attributed
to that article. Factorial square-product relations themselves
have a classical literature (Erdos and Graham, *On products of
factorials*, Bull. Inst. Math. Acad. Sinica 4 (1976), 337-355).
No claim of worldwide novelty or priority is made.

Closest repository work: D3.11/D3.26 (binomial integrality and
denominator control), A5/A11 (unshifted factorial squareclasses),
W2 (shifted squareclasses, often under abc/GRH). The current
C6/C7 counting branches contain much stronger logarithmic counts
than the prior Pade candidates. This branch does not try to improve
their exponent. The D3.25 short-module height hypothesis remains
unproved: the argument here is an alternative obstruction.

The exact finite evidence is D3.33: run the standard-library script
scripts/analysis/verify_power_classes.py and compare its output with
docs/data/D3-power-class-checks.json. Its two coefficient constructions
agree in 7758 parameter cases (r=2,3,4; L=6,12,24,36; t=2,3,4
distinct divisors; all e_i in 1..r-1 with total divisible by r).
They check integrality, absolute coefficient bounds and existence of
a nonzero omitted coefficient through degree k. In 704 cases the
leading product is an rth power, and direct integer root computation
confirms nonpower at F=4(4r^2 L)^k+1. This tests that finite endpoint,
not the entire unbounded range. Repeated-root and small-F failure
controls are retained.

Four exact squareclass-rank lower-bound certificates use trial
factorization versus smallest-prime-factor sieve, and integer
bit-vector versus transposed set elimination. In particular
N=100000,H=250 has increment rank 243, giving shifted rank >=7
by (3). No factorization of the shifted values is performed and
their exact rank is not claimed. A separate 54-case (D,a) grid
tests all endpoint inequalities of Section 4 with exact factorials.
The Python execution was performed with version 3.13.5. Output and
script hashes are recorded in the handoff.

The central potential failure points were checked separately:
nonzero versus merely small rational remainder, exponent sum
divisibility, inactive exponents, composite r in Section 1 versus
prime r in the vector-space claims, direction of rational-to-integer
power conversion, affine versus unaugmented rank, repeated endpoints
in the average, and uniformity when D grows. The two coefficient
computations are not an independent proof review. No fresh
independent hostile-referee tool is available in this continuation;
therefore D3.29-D3.32 remain heuristic in the repository's evidence
taxonomy. A small Lean identity is provided as uncompiled draft;
no new Lean build, axiom audit, full project gate, or factorial
search-frontier extension is claimed.
