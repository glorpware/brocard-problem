# Higher intersections of factorial prime-power assignments

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Pure written mathematics, with independent AI proof
audits. No human review or formal verification is recorded.

**The Brocard--Ramanujan conjecture remains open.** This manuscript proves
necessary restrictions on several simultaneous Brown indices. It excludes
no new individual index or finite search range and does not prove finiteness.
Its principal counting consequence is a smaller leading coefficient in
windows of length comparable to N/(log N)^2. It does not improve the
existing global O((log X)^3) bound.

## 0. Reservation and scope

- New-direction key: **higher-intersection-determinants**.
- Branch: research/web-higher-intersection-determinants.
- Sole edited manuscript: docs/research/web-higher-intersection-determinants.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation: [019f405a6a31581e0581d1933410193829e61c80](https://github.com/glorpware/brocard-problem/commit/019f405a6a31581e0581d1933410193829e61c80).
- Question: can higher-order determinants bound the complete prime-power
  blocks assigned to specified sides at several Brown indices, and thereby
  sharpen restrictions on very short clusters?
- Model: n_1<...<n_k are Brown indices, F=n_1!/4,
  R_i=n_i!/n_1!, and x_i(x_i+1)=F R_i with either integer root allowed
  independently at every index.
- Method: an integral Catalan expansion, local determinant divisibility,
  sign-uniform nonvanishing at separated interpolation nodes, and an
  explicit comparison of integer divisibility with real height.

No Lean, research code, experiments, numerical enumeration or counterexample
searches were used. Shared indexes and the claims database are left to the
integrator. The labels HID.1--HID.8 are internal labels only.
All results are unconditional: neither ordinary abc nor any additional
standing project hypothesis, GRH, prime-distribution theorem, or finite
Brocard search is used.

### Coordination and prior work

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main, together
with the integration guide, proof tree, and relevant counting manuscripts.
The referenced local ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable at the inspected paths;
their contents were not inferred. The user's pure-mathematics and
single-manuscript instructions govern this work.

All eight live research/pro-* branches were inspected and are ancestors
of the stated main. Their completed investigations are distinguished from
active reservations. The divergent scopes inspected were:

| Branch | Scope |
|---|---|
| research/web-A6.109 | Continued-fraction returns and Pell periods |
| research/web-E2.12 | Odd power-free heights and polynomial constructions |
| research/web-character-template-distance | Prime residue-class templates, support and Hamming restrictions |
| research/web-factorial-order-exponent | Quadratic-order groups and conductor exponents |
| research/web-odd-kummer-rigidity | Factorial-polynomial Kummer relations and class groups |
| research/web-gap-three-cubic-collision | Two-index distance-three diagonal collisions |
| research/wilson-smooth-density-2026-12-13 | Wilson squareclasses, smooth gaps and power rank |

The present question concerns higher intersections across several factorial
assignments. It is distinct from those reservations. C5.40/C8.1 already
give two-row gcd-square bounds, and C5.41 gives the parity-sharp scalar
packing bound with freely variable coordinate weights [R1--R2].
The optimized sliding and symmetric kernels [R3--R4] are not reoptimized
here. D3.27 is a different, fixed-even-gap Padé triple obstruction [R5].

Immediately before creation, main retained the stated tip, this branch
and manuscript were absent, and there were no open PRs or issues. The
reservation was committed and pushed immediately. The post-push recheck
confirmed its tip and found no new competing reservation or open PR.

A later development and handoff check read research/web-R3.83 at
b5d89c12781f51924e7951c2d7b1f5ac97752bff (mixed factorial-prefix
fibers), and the updated distance-three manuscript at
39b804953b70efaee0a49aa666e9acd962616546. Both remain distinct
from this reservation. Main was unchanged and open PR/issue lists
were empty. Only the present manuscript was committed on this branch.

## 1. Principal results

All logarithms are natural. A Brown index is a positive integer n for
which n!+1=m^2 with m a positive integer. For n>=4,

\[
a_n=\frac{m-1}{2},\qquad a_n(a_n+1)=\frac{n!}{4}.
\tag{1.1}
\]

The two signed representatives are a_n and -a_n-1. Consecutive integers
are coprime, so each complete prime-power block of a common factorial
belongs to exactly one side.

### Theorem A: individual cells and complementary pairs of cells

Let 64<=n_1<...<n_k be Brown indices, k>=2. Put

\[
F=\frac{n_1!}{4},\qquad R_i=\frac{n_i!}{n_1!},\qquad
M=\log F.
\tag{1.2}
\]

At every index choose one signed representative x_i. For each prime
p|F let q_p=p^{v_p(F)}, and set s_i(p)=+1 if q_p|x_i,
and s_i(p)=-1 if q_p|x_i+1. For
sigma in {+1,-1}^k define the cell product

\[
Q_\sigma=\prod_{\substack{p\mid F\\
(s_1(p),\ldots,s_k(p))=\sigma}}q_p.
\tag{1.3}
\]

Empty products equal one. Then, simultaneously for all patterns,

\[
\boxed{
Q_\sigma^k
<
4\sqrt F\prod_{i=2}^k R_i^{\,i-1}.
}
\tag{1.4}
\]

A second determinant gives the bound for the union of
two complementary patterns:

\[
\boxed{
(Q_\sigma Q_{-\sigma})^{\,k-1}
<
4\sqrt F\,\sqrt{R_2}
\prod_{i=3}^k R_i^{\,i-2}.
}
\tag{1.5}
\]

In particular,

\[
\log Q_\sigma
<
\frac{M}{2k}
+\frac1k\sum_{i=2}^k(i-1)\log R_i
+\frac{\log4}{k}.
\tag{1.6}
\]

The main term M/(2k) is a higher-intersection restriction. For two
indices it recovers the scale M/4 of the existing four-cell bounds.
For larger k it controls the simultaneous intersection, with an
explicit cost for the actual index gaps. The complementary-pair
bound is stronger than simply multiplying the two individual bounds.

### Theorem B: a finite window criterion

For integers N>=64 and H>=0 define

\[
M_N=\log(N!/4),\qquad
w_N=(v_2(N!)-2)\log2,\qquad
B_{N,H}=\log\frac{(N+H)!}{N!}.
\tag{1.7}
\]

If an integer k>=2 satisfies

\[
\boxed{
2k w_N\ \ge\
M_N+k(k-1)B_{N,H}+2\log4,
}
\tag{1.8}
\]

then [N,N+H] contains at most k-1 Brown indices. N itself need
not be a Brown index. One may replace B_{N,H} on the right by
the larger explicit bound H log(N+H).

This is an exact sufficient criterion for excluding a k-tuple.
It is not a criterion for excluding a single index.

### Theorem C: a smaller coefficient in very short windows

Write

\[
K(N,H)=\#\{n\in[N,N+H]: n\text{ is a Brown index}\},
\qquad \lambda=\log2.
\tag{1.9}
\]

Let H=H(N)>=0 be integer valued. If

\[
\limsup_{N\to\infty}\frac{H(N)(\log N)^2}{N}
\le c,\qquad 0\le c<\lambda^2,
\tag{1.10}
\]

then

\[
\boxed{
\limsup_{N\to\infty}
\frac{K(N,H(N))}{\log N}
\le
\frac{1}{\lambda+\sqrt{\lambda^2-c}}.
}
\tag{1.11}
\]

Consequently,

\[
\boxed{
H=o\!\left(\frac{N}{(\log N)^2}\right)
\quad\Longrightarrow\quad
K(N,H)\le
\left(\frac{1}{2\log2}+o(1)\right)\log N.
}
\tag{1.12}
\]

The basic dyadic scalar packing bound gives coefficient 1/log2
when H=o(N/log N) [R1, C5.42]. Thus (1.12) halves that
coefficient on the narrower stated scale. This comparison is not
a claim of optimality among every possible counting method.

A fixed-prime grouping extension, with its separate mixed-sign
determinant proof, appears in Section 7.

## 2. Integral local inversion (HID.1)

Let C_0=1 and

\[
C_{j+1}=\sum_{r=0}^{j} C_r C_{j-r}.
\tag{2.1}
\]

These are integers. Define c_j=(-1)^{j-1}C_{j-1} for j>=1.
The formal power series

\[
\phi(Z)=\sum_{j\ge1}c_j Z^j
\tag{2.2}
\]

satisfies

\[
\phi(Z)+\phi(Z)^2=Z.
\tag{2.3}
\]

Indeed the coefficient of Z is one, and the recurrence makes
every subsequent coefficient zero. This is the classical Catalan
inverse, equivalently phi(Z)=Z C(-Z), where
C(t)=sum C_j t^j [S1]. Only its integral coefficients and
polynomial truncations are needed initially.

For d>=0 put P_d(Z)=sum_{j=1}^d c_j Z^j, with P_0=0.
Then

\[
Z-P_d(Z)-P_d(Z)^2\in Z^{d+1}\mathbb Z[Z].
\tag{2.4}
\]

### Lemma 2.1

Suppose x(x+1)=z, q|z, and q|x, with x,z integers and
q>=1. Then

\[
x\equiv P_d(z)\pmod{q^{d+1}}.
\tag{2.5}
\]

**Proof.** Subtract the two quadratic expressions:

\[
(x-P_d(z))(1+x+P_d(z))
=z-P_d(z)-P_d(z)^2.
\tag{2.6}
\]

The right side is divisible by q^{d+1}. The second factor
on the left is one modulo q, hence is coprime to q^{d+1}.
Cancellation proves (2.5). QED.

There is no division by two, so the proof includes q a power of two.
If p|x+1 and p^e|z, then p^e|x+1 because x is a unit
at p. Apply the lemma to -x-1 to obtain

\[
x\equiv -1-P_d(z)\pmod{p^{(d+1)e}}.
\tag{2.7}
\]

The local branch is selected by divisibility, not by the real sign of x.
In particular, a negative real root can be the branch congruent to zero
at a selected prime. No real convergence of (2.2) at factorial-sized
arguments is asserted.

## 3. A determinant for a single cell (HID.2)

Every divisor Q used below is a positive integer. For this section assume

\[
F\ge6,\quad
1=R_1<R_2<\cdots<R_k,\quad
R_{i+1}\ge64R_i,\quad k\ge2,
\tag{3.1}
\]

where F and the R_i are integers. Let integer roots x_i satisfy

\[
x_i(x_i+1)=FR_i.
\tag{3.2}
\]

Define

\[
D_1=\det
\begin{pmatrix}
R_1&R_1^2&\cdots&R_1^{k-1}&x_1\\
R_2&R_2^2&\cdots&R_2^{k-1}&x_2\\
\vdots&\vdots&&\vdots&\vdots\\
R_k&R_k^2&\cdots&R_k^{k-1}&x_k
\end{pmatrix}.
\tag{3.3}
\]

### Lemma 3.1: divisibility

If Q|F and Q|x_i for every i, then Q^k|D_1.

**Proof.** Lemma 2.1 with d=k-1 gives

\[
x_i\equiv\sum_{j=1}^{k-1}c_j F^jR_i^j\pmod{Q^k}.
\tag{3.4}
\]

Subtract this integer linear combination of the first k-1 columns
from the final column. Every remaining entry in that column is
divisible by Q^k. QED.

This alone would be insufficient: a zero determinant has arbitrarily
large divisibility. The next argument addresses that issue independently.

### Lemma 3.2: nonvanishing for all root signs

Let

\[
V=\prod_{1\le a<b\le k}(R_b-R_a)>0,\qquad
T_i=\frac{x_i}{R_i\prod_{j\ne i}(R_i-R_j)}.
\tag{3.5}
\]

Factoring R_i from row i and applying Lagrange interpolation gives

\[
D_1=\left(\prod_i R_i\right)V\sum_i T_i.
\tag{3.6}
\]

For completeness, the coefficient of X^{k-1} in the interpolating
polynomial with values y_i at R_i is
sum_i y_i/prod_{j!=i}(R_i-R_j). Use y_i=x_i/R_i and expand
the last column of the determinant. This proves (3.6);
[S2, equations (2.1) and (3.2)] records the interpolation weights.

The two roots in (3.2) have absolute values between
sqrt(FR_i)-1 and sqrt(FR_i)+1. Therefore, for any i,j,

\[
\frac{|x_i|}{|x_j|}
<
3\sqrt{\frac{R_i}{R_j}},
\tag{3.7}
\]

because sqrt(FR_i),sqrt(FR_j)>=sqrt6>2.

Put C=63/62. For every finite t>=1,

\[
\prod_{h=1}^t(1-64^{-h})
\ge1-\sum_{h=1}^t64^{-h}>
\frac{62}{63},
\tag{3.8}
\]

and the inverse empty product is also at most C.

For i>=2, cancel R_i-1 in the ratio of (3.5):

\[
\left|\frac{T_i}{T_1}\right|
<
3R_i^{-1/2}
\prod_{j=2}^{i-1}\frac{R_j-1}{R_i-R_j}
\prod_{j=i+1}^k\frac{R_j-1}{R_j-R_i}.
\tag{3.9}
\]

The first product is at most
C 64^{-(i-2)(i-1)/2}; the second is at most C.
To see the first bound, replace its numerators by R_j and
use R_j/R_i<=64^{-(i-j)} in both numerator ratios and
denominator factors. The second bound uses
R_i/R_j<=64^{-(j-i)}. Thus

\[
\left|\frac{T_i}{T_1}\right|
<
3C^2\,64^{-(i-1)^2/2}.
\tag{3.10}
\]

It follows that

\[
\sum_{i=2}^k\left|\frac{T_i}{T_1}\right|
<
3C^2\sum_{h\ge1}8^{-h^2}
\le\frac{3C^2}{7}<1.
\tag{3.11}
\]

The last inequality follows from 3*63^2<7*62^2; no
approximate constant is used. Hence the first term cannot be
cancelled by all the others, and D_1 is nonzero for every independent
choice of signs. In fact

\[
\operatorname{sgn}D_1=(-1)^{k-1}\operatorname{sgn}x_1.
\tag{3.12}
\]

### Lemma 3.3: real size

The absolute value of the first cofactor in (3.3) is

\[
A_1=\left(\prod_{i=2}^kR_i\right)
\prod_{2\le a<b\le k}(R_b-R_a).
\tag{3.13}
\]

Equation (3.11) gives |D_1|<2|x_1|A_1. Since
R_b-R_a<R_b,

\[
\boxed{
0<|D_1|
<
2(\sqrt F+1)\prod_{i=2}^kR_i^{\,i-1}
<
4\sqrt F\prod_{i=2}^kR_i^{\,i-1}.
}
\tag{3.14}
\]

Combining Lemmas 3.1--3.3 proves

\[
Q^k\le |D_1|
<
4\sqrt F\prod_{i=2}^kR_i^{\,i-1}.
\tag{3.15}
\]

All constants are independent of k. The factorial ratio condition
will supply (3.1) without restricting how many rows are selected.

## 4. A determinant for locally constant signs (HID.3)

The condition Q|x_i for all i requires all selected primes to
divide the same chosen side. A family can instead have every selected
prime on a constant side across the rows, while different primes
choose different sides. This latter condition requires a new determinant.

Define

\[
D_0=\det
\begin{pmatrix}
1&R_1&\cdots&R_1^{k-2}&x_1\\
1&R_2&\cdots&R_2^{k-2}&x_2\\
\vdots&\vdots&&\vdots&\vdots\\
1&R_k&\cdots&R_k^{k-2}&x_k
\end{pmatrix}.
\tag{4.1}
\]

For k=2 this means the two columns 1,x.

### Lemma 4.1: mixed local branches

Suppose Q|F and, for every p|Q, either p|x_i for all i,
or p|x_i+1 for all i; the choice may depend on p. Then

\[
Q^{k-1}\mid D_0.
\tag{4.2}
\]

**Proof.** Work separately at p|Q. Put e=v_p(Q).
The relation x_i(x_i+1)=FR_i implies that the selected side
is divisible by p^e, since the other side is a unit.
By (2.5) or (2.7), modulo p^{(k-1)e} all x_i are values of
one polynomial of degree at most k-2 in R_i: either
P_{k-2}(FR_i) or -1-P_{k-2}(FR_i).
Subtract its linear combination of the first k-1 columns.
Thus p^{(k-1)e}|D_0. Multiplying these coprime prime powers
proves (4.2). QED.

The constant column is essential. Reusing D_1 with the product
of mixed-side primes would not justify Q^k divisibility.

### Lemma 4.2: second-cofactor dominance

By the interpolation formula,

\[
D_0=V\sum_i U_i,\qquad
U_i=\frac{x_i}{\prod_{j\ne i}(R_i-R_j)}.
\tag{4.3}
\]

This time the second term dominates. First,

\[
\left|\frac{U_1}{U_2}\right|
=
\frac{|x_1|}{|x_2|}
\prod_{j=3}^k\frac{R_j-R_2}{R_j-1}
<
\frac{3}{\sqrt{R_2}}
\le\frac38.
\tag{4.4}
\]

For i>=3, cancelling R_i-R_2 gives

\[
\left|\frac{U_i}{U_2}\right|
=
\frac{|x_i|}{|x_2|}
\frac{R_2-1}{R_i-1}
\prod_{j=3}^{i-1}\frac{R_j-R_2}{R_i-R_j}
\prod_{j=i+1}^k\frac{R_j-R_2}{R_j-R_i}.
\tag{4.5}
\]

Here (R_2-1)/(R_i-1)<=R_2/R_i. Use (3.7),
replace the other numerators by their R_j, and apply (3.8).
The factors R_j/R_i for 3<=j<i contribute
64^{-(i-3)(i-2)/2}, while the square-root and R_2/R_i
factors together contribute 64^{-(i-2)/2}. Hence

\[
\left|\frac{U_i}{U_2}\right|
<
3C^2\,64^{-(i-2)^2/2}.
\tag{4.6}
\]

Consequently,

\[
\sum_{i\ne2}\left|\frac{U_i}{U_2}\right|
<
\frac38+\frac{3C^2}{7}<1.
\tag{4.7}
\]

Indeed C^2<7/6 makes the last expression less than 7/8.
Thus D_0 is nonzero for every root-sign choice.

The second cofactor is the Vandermonde product on all nodes except R_2.
Its absolute value is at most

\[
A_2\le\prod_{i=3}^kR_i^{\,i-2},
\tag{4.8}
\]

with equality allowed for the empty product when k=2. Therefore

\[
\boxed{
0<|D_0|
<
4\sqrt F\,\sqrt{R_2}\prod_{i=3}^kR_i^{\,i-2}.
}
\tag{4.9}
\]

Together with (4.2), this proves the mixed-branch bound.

## 5. Transfer to factorial cells and exact gaps (HID.4)

At the indices of Theorem A, F is an integer at least six,
R_1=1, and

\[
\frac{R_{i+1}}{R_i}
=\prod_{r=n_i+1}^{n_{i+1}}r
\ge n_i+1\ge65.
\tag{5.1}
\]

Thus all the determinant hypotheses hold.

For a cell sigma, replace x_i by -x_i-1 exactly when
sigma_i=-1. This preserves x_i(x_i+1)=FR_i and makes
every block of Q_sigma divide every new representative.
Equation (3.15) proves (1.4).

For the complementary cell, the same replacement makes its blocks
divide every new representative plus one. The product
Q_sigma Q_{-sigma} satisfies Lemma 4.1, proving (1.5).
Each cell or complementary pair uses its own determinant. There is no
claim that one determinant contains the powers of all cells.

### Exact weighted-gap consequence

Choose the unique even signed representative at each index.
Then Q=2^{v_2(F)} divides them all. Let

\[
g_j=\log\frac{n_{j+1}!}{n_j!}>0,\qquad
w=v_2(F)\log2.
\tag{5.2}
\]

Since log R_i=sum_{j<i}g_j, (3.15) gives

\[
\boxed{
\sum_{j=1}^{k-1}
\frac{k(k-1)-j(j-1)}{2}\,g_j
>
kw-\frac12\log F-\log4.
}
\tag{5.3}
\]

This retains the actual positions and is stronger than replacing
every log R_i by the entire window's factorial ratio. It specifies
the weighted factorial growth necessary for the shared dyadic block.
It gives no positive lower bound when its right side is negative.

### Proof of the finite criterion

Suppose k Brown indices lie in [N,N+H], and anchor at their
first index n_1. Put

\[
A=\log(n_1!/N!),\qquad B=B_{N,H}.
\tag{5.4}
\]

Then

\[
\log F=M_N+A,\qquad
0\le\log R_i\le B-A,\qquad
v_2(F)\log2\ge w_N.
\tag{5.5}
\]

Using sum_{i=2}^k(i-1)=k(k-1)/2 in (3.15),

\[
\begin{aligned}
2k w_N
&<
M_N+A+k(k-1)(B-A)+2\log4\\
&\le M_N+k(k-1)B+2\log4,
\end{aligned}
\tag{5.6}
\]

because k>=2. This contradicts (1.8) and proves Theorem B.
The left endpoint need not be a solution.

## 6. Proof of the short-window coefficient (HID.5)

Only elementary factorial estimates are required. Comparing the sum
of log j with its integral gives

\[
\log(N!)=N\log N-N+O(\log N).
\tag{6.1}
\]

Counting multiples of successive prime powers gives Legendre's formula

\[
v_p(N!)=\sum_{r\ge1}\left\lfloor\frac{N}{p^r}\right\rfloor
=\frac{N}{p-1}+O_p(\log N)
\tag{6.2}
\]

for each fixed prime p. There are O_p(log N) nonzero floor
terms, and the omitted geometric tail is bounded. Consequently,

\[
M_N=N\log N-N+O(\log N),\qquad
w_N=N\log2+O(\log N).
\tag{6.3}
\]

Under (1.10), H=o(N), and

\[
B_{N,H}\le H\log(N+H)
\le(c+o(1))\frac{N}{\log N}.
\tag{6.4}
\]

Choose a fixed alpha>0 satisfying

\[
2\lambda\alpha>1+c\alpha^2,\qquad \lambda=\log2.
\tag{6.5}
\]

Take k=ceil(alpha log N). From (6.3)--(6.4),

\[
\frac{2k w_N-M_N-k(k-1)B_{N,H}-2\log4}{N\log N}
\ge 2\lambda\alpha-1-c\alpha^2+o(1)>0
\tag{6.6}
\]

eventually. Theorem B gives K(N,H)<=k-1.

For c>0, (6.5) holds between the two roots of
c alpha^2-2 lambda alpha+1. Its smaller root is

\[
\alpha_-=
\frac{\lambda-\sqrt{\lambda^2-c}}{c}
=\frac1{\lambda+\sqrt{\lambda^2-c}}.
\tag{6.7}
\]

For c=0 every alpha>1/(2 lambda) works. Let alpha
decrease to the appropriate endpoint after taking the limsup.
This proves (1.11)--(1.12).

No preliminary bound on K was assumed. The finite criterion
forbids a selected k-tuple even if an interval contains many more
indices. This avoids a circular use of K=O(log N).
The endpoint c=lambda^2 is not included: the strict interval
in (6.5) collapses there.

## 7. Fixed-prime grouping with the mixed determinant (HID.6)

Let S be a fixed finite set of primes containing two. Put

\[
a_S=\sum_{p\in S}\frac{\log p}{p-1},\qquad
g_S=2^{|S|-1},\qquad
w_S(N)=\sum_{p\in S}v_p(N!/4)\log p.
\tag{7.1}
\]

Assume N>=max(64,max S). Choose the unique even signed
representative at each Brown index. Partition the indices by its
choices of side at S except two. There are at most g_S groups.
In each group every selected prime has a constant local choice,
which may vary with the prime. This is the hypothesis of D_0,
not necessarily that of D_1.

For k>=2 define

\[
\Gamma_k=1+(k-1)(k-2).
\tag{7.2}
\]

### Finite grouped criterion

If

\[
\boxed{
2(k-1)w_S(N)
\ \ge\
M_N+\Gamma_k B_{N,H}+2\log4,
}
\tag{7.3}
\]

then

\[
K(N,H)\le g_S(k-1).
\tag{7.4}
\]

**Proof.** If one group contained k indices, anchor at its first
index n_1. The common selected modulus is
Q_S=prod_{p in S}p^{v_p(n_1!/4)}. Equation (4.9) gives

\[
2(k-1)\log Q_S
<
\log F+\log R_2+
2\sum_{i=3}^k(i-2)\log R_i+2\log4.
\tag{7.5}
\]

Using A,B from (5.4), the right side is at most

\[
M_N+A+\Gamma_k(B-A)+2\log4
\le M_N+\Gamma_k B+2\log4,
\tag{7.6}
\]

since \(\Gamma_k\ge1\). Also log Q_S>=w_S(N). This contradicts
(7.3), so each group has at most k-1 indices. QED.

By (6.2),

\[
w_S(N)=a_S N+O_S(\log N).
\tag{7.7}
\]

### Grouped short-window theorem

If

\[
\limsup_{N\to\infty}\frac{H(N)(\log N)^2}{N}
\le c,\qquad 0\le c<a_S^2,
\tag{7.8}
\]

then

\[
\boxed{
\limsup_{N\to\infty}\frac{K(N,H(N))}{\log N}
\le
\frac{g_S}{a_S+\sqrt{a_S^2-c}}.
}
\tag{7.9}
\]

**Proof.** Set k=ceil(alpha log N). Both k-1 and k
are asymptotic to alpha log N, and
\(\Gamma_k=(\alpha^2+o(1))(\log N)^2\). The strict positivity
condition in (7.3) is 2a_S alpha>1+c alpha^2.
Proceed as in Section 6 and multiply the per-group bound by g_S. QED.

For S={2,3}, this reads

\[
a=\log2+\frac{\log3}{2},\qquad
\limsup\frac{K(N,H)}{\log N}
\le\frac{2}{a+\sqrt{a^2-c}}
\quad(0\le c<a^2).
\tag{7.10}
\]

Where both apply, take the smaller of (1.11) and (7.10).
At c=0 the dyadic coefficient is smaller: a<2 log2
follows from 3<4. The two-prime formula can be better at larger c.
No optimality over all S, nonuniform groups or other methods is asserted.

## 8. Retaining the Vandermonde valuation (HID.7)

The basic Q^k divisibility discards further exact local information.
Here Q is a product of **full** prime-power blocks of F and
Q|x_i for all i. Put

\[
\mathcal V=\left(\prod_i R_i\right)
\prod_{a<b}(R_b-R_a).
\tag{8.1}
\]

For a nonzero integer A write
A_Q=prod_{p|Q}p^{v_p(A)}, and define

\[
\mathcal C_Q=
\prod_{p\mid Q}
p^{\min\{v_p(C_{k-1}),\,v_p(F)\}}.
\tag{8.2}
\]

Then

\[
\boxed{Q^k\mathcal V_Q\mathcal C_Q\mid D_1.}
\tag{8.3}
\]

For every p|Q with v_p(C_{k-1})<v_p(F), moreover,

\[
\boxed{
v_p(D_1)=
k\,v_p(F)+v_p(\mathcal V)+v_p(C_{k-1}).
}
\tag{8.4}
\]

Under the separation hypotheses D_1 is nonzero, so these
valuations are finite.

### Proof by finite polynomial congruences

Define

\[
h_d(R_1,\ldots,R_k)=
\sum_{\substack{b_1,\ldots,b_k\ge0\\b_1+\cdots+b_k=d}}
R_1^{b_1}\cdots R_k^{b_k},\qquad h_0=1.
\tag{8.5}
\]

The elementary alternant identity is

\[
\det(R_i,R_i^2,\ldots,R_i^{k-1},R_i^\ell)_{i=1}^k
=
\begin{cases}
0,&1\le\ell<k,\\
\mathcal V h_{\ell-k}(R),&\ell\ge k.
\end{cases}
\tag{8.6}
\]

For the second line, divide by \(\mathcal V\) and compare coefficients
of t^{ell-k} in

\[
\prod_{i=1}^k(1-R_i t)^{-1}
=
\sum_{i=1}^k
\frac{R_i^{k-1}}{\prod_{j\ne i}(R_i-R_j)}
\frac1{1-R_i t}.
\tag{8.7}
\]

Multiply by the common denominator and evaluate at each t=1/R_i
to verify this partial-fraction identity. The first line of (8.6)
follows from coinciding columns. No symmetric-function theorem is needed.

Fix p|Q and put e=v_p(F), b=v_p(C_{k-1}). For any L>=k,
Lemma 2.1 applied to q=p^e gives

\[
x_i\equiv P_L(FR_i)\pmod{p^{(L+1)e}}.
\tag{8.8}
\]

Linearity in the final determinant column and (8.6) give

\[
D_1\equiv
\mathcal V F^k
\left(c_k+\sum_{\ell=k+1}^{L}
c_\ell F^{\ell-k}h_{\ell-k}(R)\right)
\pmod{p^{(L+1)e}}.
\tag{8.9}
\]

The parenthesized integer is congruent to c_k modulo p^e.
It has valuation at least min(b,e), and exactly b if b<e.
Choose L sufficiently large that (L+1)e exceeds
\(v_p(\mathcal V)\)+ke+b in the exact case, or reaches the desired
lower bound in the other case. Equation (8.9) proves
(8.3)--(8.4), prime by prime.

A degree-k truncation need not preserve enough precision after
accounting for \(v_p(\mathcal V)\). The arbitrarily deeper truncation
is part of the proof. It again includes p=2.

Combining (8.3) with the real bound gives

\[
\boxed{
k\log Q+\log\mathcal V_Q+\log\mathcal C_Q
<
\frac12\log F+
\sum_{i=2}^k(i-1)\log R_i+\log4.
}
\tag{8.10}
\]

Only the selected-prime part \(\mathcal V_Q\) can be inserted.
The proof does not show that \(\mathcal V\) itself divides D_1.
This retains the selected local valuations of the factorial ratios
and of their Vandermonde differences.


### 8.1. Exact dyadic valuations and a stronger finite criterion

Let s_2(t) denote the number of ones in the binary expansion of
a nonnegative integer t, with s_2(0)=0. The Catalan coefficient
has the exact valuation

\[
v_2(C_{k-1})=s_2(k)-1.
\tag{8.11}
\]

To prove it, solve (2.3) formally and expand its square root. The
binomial coefficients give
C_{k-1}=k^{-1} binom(2k-2,k-1); this formula also appears
in [S1, Theorem 1.4.1]. Legendre's sum in (6.2), evaluated
digit by digit at two, is v_2(t!)=t-s_2(t). It follows that

\[
v_2\binom{2k-2}{k-1}=s_2(k-1).
\]

Writing t=v_2(k), binary subtraction gives
s_2(k-1)=s_2(k)-1+t. Subtracting v_2(k) proves (8.11).

For the canonical even roots and e=v_2(F), (8.4) therefore becomes

\[
\boxed{
e>s_2(k)-1
\quad\Longrightarrow\quad
v_2(D_1)=ke+v_2(\mathcal V)+s_2(k)-1.
}
\tag{8.12}
\]

Without that strict hypothesis, (8.3) still gives the lower bound
with the final term replaced by min(s_2(k)-1,e).
This is an exact connection with binary digits, not a numerical
approximation to a determinant.

The factorial nodes contribute an additional universal divisor. Define

\[
J_k=\prod_{j=0}^{k-1}(j!)^{k-j},\qquad
T_k=v_2(J_k)=\sum_{j=0}^{k-1}(k-j)v_2(j!).
\tag{8.13}
\]

Then \(J_k\) divides \(\mathcal V\). Indeed R_i divides R_j for i<j, and

\[
\mathcal V
=
\prod_{i=1}^k R_i^{\,k-i+1}
\prod_{i<j}\left(\frac{R_j}{R_i}-1\right).
\tag{8.14}
\]

If d_i=n_i-n_1, then d_i>=i-1 and

\[
R_i=d_i!\binom{n_i}{d_i}.
\]

Thus (i-1)! divides R_i. Each factor in the second product
of (8.14) is an integer, which proves \(J_k\mid\mathcal V\).
In particular \(v_2(\mathcal V)\ge T_k\). Legendre's identity also gives

\[
T_k=
\frac{k(k-1)(k+1)}6
-\sum_{j=0}^{k-1}(k-j)s_2(j).
\tag{8.15}
\]

There is an exact formula for the dyadic Vandermonde contribution:

\[
\boxed{
v_2(\mathcal V)
=
\sum_{i=1}^k(k-i+1)v_2(R_i)
+
\sum_{\substack{1\le i<k\\
n_{i+1}=n_i+1\\n_i\ {\rm even}}}v_2(n_i).
}
\tag{8.16}
\]

For i<j, the ratio n_j!/n_i! is even unless n_j=n_i+1
is odd. In every nonexceptional case R_j/R_i-1 is odd.
In the exceptional case it equals n_i; the pair must be
adjacent in the selected tuple. Take valuations in (8.14).
This proves (8.16) without a classification of consecutive Brown
indices or a finite search.

Finally let e_N=v_2(N!/4). The following strengthens (1.8):

\[
\boxed{
\begin{aligned}
&2k w_N+
2\bigl(T_k+\min\{s_2(k)-1,e_N\}\bigr)\log2\\
&\qquad\ge M_N+k(k-1)B_{N,H}+2\log4\\
&\Longrightarrow\quad K(N,H)\le k-1.
\end{aligned}
}
\tag{8.17}
\]

If a k-tuple existed, apply (8.3), (8.11) and
\(v_2(\mathcal V)\ge T_k\) at its first index. Its dyadic factorial
valuation is at least e_N, and the clipped Catalan term is
monotone in that valuation. Thus the first line of (8.17) is
a lower bound for 2 log|D_1|. The argument in (5.6) makes
the second line's right side a strict upper bound. This is a
contradiction.

No strict condition e_N>s_2(k)-1 is needed in (8.17).
The clipped term treats all k. Since 0<=T_k=O(k^3), these
additional terms are o(N log N) when k is of order log N.
They improve the finite criterion but leave Theorem C's leading
coefficient unchanged.

## 9. Interpretation, limits and first gaps (HID.8)

### Connection between the local and real arguments

At a selected prime all chosen roots lie on one integral local branch
of X(X+1)=Z. Its first k-1 terms lie in D_1's polynomial
columns, forcing k powers of the common modulus.
Over the real numbers, successive factorial ratios are far apart.
The first cofactor dominates, regardless of the real root signs.
The mixed-branch determinant needs a constant column and is instead
dominated by its second cofactor.

Strong divisibility without nonvanishing would give no restriction.
Nonvanishing without a large forced divisor would give no useful height
comparison. The broad strategy is classical in the determinant method
[S3]; the particular factorial statements are proved here.
No literature-priority claim is made.

### Explicit limitations

1. **No single-index exclusion.** Every useful contradiction assumes
   several solutions in one interval. Nothing proves that one large
   Brown index generates a second one. An isolated fourth solution
   remains compatible with these results.

2. **No finiteness or improved global exponent.** Covering the positive
   integers with windows of size N/(log N)^2 and allowing O(log N)
   indices per window only gives an order (log X)^4 bound.
   The repository already has O((log X)^3). The new result concerns
   local coefficients and higher intersections.

3. **Each cell has its own determinant.** Summing (1.6) over all
   2^k cells gives coefficient 2^{k-1}/k in front of log F.
   It exceeds one for k>=3, so this sum cannot itself contradict
   the fact that all cell products multiply to F.

4. **Mixed signs require D_0.** One cannot use D_1 for a product
   of primes consistently assigned to different sides. Section 4
   supplies the constant column, with Q^{k-1} divisibility.

5. **The scale and endpoints are explicit.** The bound on
   H(log N)^2/N is required. The dyadic endpoint c=(log2)^2
   and grouped endpoint c=a_S^2 are not asserted. S is fixed.

6. **The Catalan series is not a real approximation here.**
   Its use is through finite integral congruences. The values FR_i
   are far outside its small real disk of convergence.

### The first unresolved implication

The argument restricts simultaneous solutions but gives no reason that
a sufficiently large solution must belong to a forbidden cluster.
That is the first logical gap between these results and classification.
No such clustering assertion is proposed.

There is also a quantitative obstruction to extending the coefficient
improvement to the scale of the cubic global count. The present height
cost is

\[
\sum_{i=2}^k(i-1)\log R_i
=O(k^2 H\log(N+H)).
\tag{9.1}
\]

For k of order log N this is compatible with the main factorial
height only when H is of order N/(log N)^2 or smaller.
At H of order N/log N it is too large for this comparison.

### A concrete next lemma, not a proved statement

For n_1=N a Brown index and N<=n_i<=N+H, seek a nonzero
integer A constructed from the exact roots, with

\[
v_2(A)\ge k\,v_2(N!/4)
\tag{9.2}
\]

and a uniform estimate

\[
\log|A|
\le\frac12\log(N!/4)+CkH\log(N+H)+O(k\log k),
\tag{9.3}
\]

for an absolute constant C in a specified range k asymptotic to log N.
The target is to replace quadratic dependence on k by linear
dependence while retaining integral divisibility and nonvanishing.
It is not claimed to follow from changing the polynomial basis in
the present determinant or dividing it by the full Vandermonde.
Even success would improve cluster restrictions; classification would
still require an additional single-index argument.

## 10. Proof audit and evidence

Independent AI reviewers checked:

- the integral Catalan congruence and unit cancellation at two;
- both cofactor-dominance estimates for arbitrary real root signs;
- the distinction between a cell and a complementary pair;
- the precision needed for the extra Vandermonde valuation;
- the Catalan binary-digit valuation, the universal factorial divisor,
  the exact dyadic Vandermonde formula, and the strengthened finite criterion;
- finite criteria with N not assumed to be a Brown index;
- the selected-k-tuple asymptotic argument, without circularity;
- overlap with existing pairwise packing, interpolation and Padé notes.

A direct fixed-prime extension from D_1 was rejected during development:
selected primes can occupy opposite sides. D_0 supplies the correction.
All grouped statements above use that separate determinant.
A final transcription review also found and corrected a notation collision:
the grouped coefficient is now Gamma_k, leaving C_j exclusively for
Catalan numbers.

The written arguments are AI-authored and remain pending human and
integrator review. No claim is marked formalized, no theorem-prover
build or computational validation is asserted, and no shared evidence
status has been changed.

## 11. Verified references

Sources were opened and checked on 13 December 2026.
They provide classical ingredients and context; every deduction needed
for the principal results and refinements is proved above.

**[S1]** Richard P. Stanley, *Catalan Numbers*, Cambridge University Press,
2015, Sections 1.2--1.4, equation (1.1), Proposition 1.3.1 and
Theorem 1.4.1, pp. 3--4.
The recurrence, integrality and formal generating-function interpretation
support Section 2.
[Official publisher excerpt](https://assets.cambridge.org/97811070/75092/excerpt/9781107075092_excerpt.pdf).

**[S2]** Jean-Paul Berrut and Lloyd N. Trefethen, “Barycentric Lagrange
Interpolation,” *SIAM Review* 46 (2004), 501--517,
DOI 10.1137/S0036144502417715. Equations (2.1), (2.3) and (3.2),
pp. 502--503, give Lagrange interpolation, divided differences and
the weights used in Sections 3--4.
[Author's PDF](https://people.maths.ox.ac.uk/trefethen/barycentric.pdf).

**[S3]** D. R. Heath-Brown, “The density of rational points on curves and
surfaces,” *Annals of Mathematics* 155 (2002), 553--598.
Section 3, Lemma 5, the column-elimination argument and equation (3.9),
pp. 569--572, explain the classical local-divisibility versus real-height
strategy. No quantitative theorem from that paper is imported.
[Author's arXiv version](https://arxiv.org/pdf/math/0405392).

Repository comparisons are pinned to the inspected main:

**[R1]** [C5.40--42: signed factorial blocks and scalar packing](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-brown-index-count-r3.md).

**[R2]** [C8.1--4: exact intersections, parity and scalar-method limits](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-brown-index-count-r2.md).

**[R3]** [Weighted sliding windows](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-brown-weighted-sliding-windows.md).

**[R4]** [Symmetric-gap packing](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/C-brown-symmetric-gap-packing.md).

**[R5]** [D3.27: the explicit even-gap triple cutoff](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/D-pade-triple-cutoff.md).
