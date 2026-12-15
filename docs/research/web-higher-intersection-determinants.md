# Higher intersections of factorial prime-power assignments

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Pure written mathematics, with independent AI proof
audits. No human review or formal verification is recorded.

**The Brocard--Ramanujan conjecture remains open.** This manuscript proves
necessary restrictions on several simultaneous Brown indices. It excludes
no new individual index or finite search range and does not prove finiteness.
The completed manuscript improves local leading coefficients on the
N/log N window scale (Sections 12--15), halves the previous elementary
small-cap root-count coefficient (Section 16), proves complementary
clipped-bias bounds including integer multiplicities (Section 19), and
establishes erasure-robust full rank of low-height sign matrices
(Section 20). It does not improve the best existing global cubic-log
coefficient or prove finiteness. The final handoff is in Section 22.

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
integrator. The labels HID.1--HID.21 are internal labels only.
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

$$
a_n=\frac{m-1}{2},\qquad a_n(a_n+1)=\frac{n!}{4}.
\tag{1.1}
$$

The two signed representatives are a_n and -a_n-1. Consecutive integers
are coprime, so each complete prime-power block of a common factorial
belongs to exactly one side.

### Theorem A: individual cells and complementary pairs of cells

Let 64<=n_1<...<n_k be Brown indices, k>=2. Put

$$
F=\frac{n_1!}{4},\qquad R_i=\frac{n_i!}{n_1!},\qquad
M=\log F.
\tag{1.2}
$$

At every index choose one signed representative x_i. For each prime
p|F let q_p=p^{v_p(F)}, and set s_i(p)=+1 if q_p|x_i,
and s_i(p)=-1 if q_p|x_i+1. For
sigma in {+1,-1}^k define the cell product

$$
Q_\sigma=\prod_{\substack{p\mid F\\
(s_1(p),\ldots,s_k(p))=\sigma}}q_p.
\tag{1.3}
$$

Empty products equal one. Then, simultaneously for all patterns,

$$
\boxed{
Q_\sigma^k
<
4\sqrt F\prod_{i=2}^k R_i^{\thinspace i-1}.
}
\tag{1.4}
$$

A second determinant gives the bound for the union of
two complementary patterns:

$$
\boxed{
(Q_\sigma Q_{-\sigma})^{\thinspace k-1}
<
4\sqrt F\thinspace\sqrt{R_2}
\prod_{i=3}^k R_i^{\thinspace i-2}.
}
\tag{1.5}
$$

In particular,

$$
\log Q_\sigma
<
\frac{M}{2k}
+\frac1k\sum_{i=2}^k(i-1)\log R_i
+\frac{\log4}{k}.
\tag{1.6}
$$

The main term M/(2k) is a higher-intersection restriction. For two
indices it recovers the scale M/4 of the existing four-cell bounds.
For larger k it controls the simultaneous intersection, with an
explicit cost for the actual index gaps. The complementary-pair
bound is stronger than simply multiplying the two individual bounds.

### Theorem B: a finite window criterion

For integers N>=64 and H>=0 define

$$
M_N=\log(N!/4),\qquad
w_N=(v_2(N!)-2)\log2,\qquad
B_{N,H}=\log\frac{(N+H)!}{N!}.
\tag{1.7}
$$

If an integer k>=2 satisfies

$$
\boxed{
2k w_N\ \ge\space
M_N+k(k-1)B_{N,H}+2\log4,
}
\tag{1.8}
$$

then [N,N+H] contains at most k-1 Brown indices. N itself need
not be a Brown index. One may replace B_{N,H} on the right by
the larger explicit bound H log(N+H).

This is an exact sufficient criterion for excluding a k-tuple.
It is not a criterion for excluding a single index.

### Theorem C: a smaller coefficient in very short windows

Write

$$
K(N,H)=\operatorname{card}\lbrace n\in[N,N+H]: n\text{ is a Brown index}\rbrace,
\qquad \lambda=\log2.
\tag{1.9}
$$

Let H=H(N)>=0 be integer valued. If

$$
\limsup_{N\to\infty}\frac{H(N)(\log N)^2}{N}
\le c,\qquad 0\le c<\lambda^2,
\tag{1.10}
$$

then

$$
\boxed{
\limsup_{N\to\infty}
\frac{K(N,H(N))}{\log N}
\le
\frac{1}{\lambda+\sqrt{\lambda^2-c}}.
}
\tag{1.11}
$$

Consequently,

$$
\boxed{
H=o\negthinspace\left(\frac{N}{(\log N)^2}\right)
\quad\Longrightarrow\quad
K(N,H)\le
\left(\frac{1}{2\log2}+o(1)\right)\log N.
}
\tag{1.12}
$$

The basic dyadic scalar packing bound gives coefficient 1/log2
when H=o(N/log N) [R1, C5.42]. Thus (1.12) halves that
coefficient on the narrower stated scale. This comparison is not
a claim of optimality among every possible counting method.

A fixed-prime grouping extension, with its separate mixed-sign
determinant proof, appears in Section 7.

## 2. Integral local inversion (HID.1)

Let C_0=1 and

$$
C_{j+1}=\sum_{r=0}^{j} C_r C_{j-r}.
\tag{2.1}
$$

These are integers. Define c_j=(-1)^{j-1}C_{j-1} for j>=1.
The formal power series

$$
\phi(Z)=\sum_{j\ge1}c_j Z^j
\tag{2.2}
$$

satisfies

$$
\phi(Z)+\phi(Z)^2=Z.
\tag{2.3}
$$

Indeed the coefficient of Z is one, and the recurrence makes
every subsequent coefficient zero. This is the classical Catalan
inverse, equivalently phi(Z)=Z C(-Z), where
C(t)=sum C_j t^j [S1]. Only its integral coefficients and
polynomial truncations are needed initially.

For d>=0 put P_d(Z)=sum_{j=1}^d c_j Z^j, with P_0=0.
Then

$$
Z-P_d(Z)-P_d(Z)^2\in Z^{d+1}\mathbb Z[Z].
\tag{2.4}
$$

### Lemma 2.1

Suppose x(x+1)=z, q|z, and q|x, with x,z integers and
q>=1. Then

$$
x\equiv P_d(z)\pmod{q^{d+1}}.
\tag{2.5}
$$

**Proof.** Subtract the two quadratic expressions:

$$
(x-P_d(z))(1+x+P_d(z))
=z-P_d(z)-P_d(z)^2.
\tag{2.6}
$$

The right side is divisible by q^{d+1}. The second factor
on the left is one modulo q, hence is coprime to q^{d+1}.
Cancellation proves (2.5). QED.

There is no division by two, so the proof includes q a power of two.
If p|x+1 and p^e|z, then p^e|x+1 because x is a unit
at p. Apply the lemma to -x-1 to obtain

$$
x\equiv -1-P_d(z)\pmod{p^{(d+1)e}}.
\tag{2.7}
$$

The local branch is selected by divisibility, not by the real sign of x.
In particular, a negative real root can be the branch congruent to zero
at a selected prime. No real convergence of (2.2) at factorial-sized
arguments is asserted.

## 3. A determinant for a single cell (HID.2)

Every divisor Q used below is a positive integer. For this section assume

$$
F\ge6,\quad
1=R_1<R_2<\cdots<R_k,\quad
R_{i+1}\ge64R_i,\quad k\ge2,
\tag{3.1}
$$

where F and the R_i are integers. Let integer roots x_i satisfy

$$
x_i(x_i+1)=FR_i.
\tag{3.2}
$$

Define

$$
D_1=\det
\begin{pmatrix}
R_1&R_1^2&\cdots&R_1^{k-1}&x_1\\
R_2&R_2^2&\cdots&R_2^{k-1}&x_2\\
\vdots&\vdots&&\vdots&\vdots\\
R_k&R_k^2&\cdots&R_k^{k-1}&x_k
\end{pmatrix}.
\tag{3.3}
$$

### Lemma 3.1: divisibility

If Q|F and Q|x_i for every i, then Q^k|D_1.

**Proof.** Lemma 2.1 with d=k-1 gives

$$
x_i\equiv\sum_{j=1}^{k-1}c_j F^jR_i^j\pmod{Q^k}.
\tag{3.4}
$$

Subtract this integer linear combination of the first k-1 columns
from the final column. Every remaining entry in that column is
divisible by Q^k. QED.

This alone would be insufficient: a zero determinant has arbitrarily
large divisibility. The next argument addresses that issue independently.

### Lemma 3.2: nonvanishing for all root signs

Let

$$
V=\prod_{1\le a<b\le k}(R_b-R_a)>0,\qquad
T_i=\frac{x_i}{R_i\prod_{j\ne i}(R_i-R_j)}.
\tag{3.5}
$$

Factoring R_i from row i and applying Lagrange interpolation gives

$$
D_1=\left(\prod_i R_i\right)V\sum_i T_i.
\tag{3.6}
$$

For completeness, the coefficient of X^{k-1} in the interpolating
polynomial with values y_i at R_i is
sum_i y_i/prod_{j!=i}(R_i-R_j). Use y_i=x_i/R_i and expand
the last column of the determinant. This proves (3.6);
[S2, equations (2.1) and (3.2)] records the interpolation weights.

The two roots in (3.2) have absolute values between
sqrt(FR_i)-1 and sqrt(FR_i)+1. Therefore, for any i,j,

$$
\frac{|x_i|}{|x_j|}
<
3\sqrt{\frac{R_i}{R_j}},
\tag{3.7}
$$

because sqrt(FR_i),sqrt(FR_j)>=sqrt6>2.

Put C=63/62. For every finite t>=1,

$$
\prod_{h=1}^t(1-64^{-h})
\ge1-\sum_{h=1}^t64^{-h}>
\frac{62}{63},
\tag{3.8}
$$

and the inverse empty product is also at most C.

For i>=2, cancel R_i-1 in the ratio of (3.5):

$$
\left|\frac{T_i}{T_1}\right|
<
3R_i^{-1/2}
\prod_{j=2}^{i-1}\frac{R_j-1}{R_i-R_j}
\prod_{j=i+1}^k\frac{R_j-1}{R_j-R_i}.
\tag{3.9}
$$

The first product is at most
C 64^{-(i-2)(i-1)/2}; the second is at most C.
To see the first bound, replace its numerators by R_j and
use R_j/R_i<=64^{-(i-j)} in both numerator ratios and
denominator factors. The second bound uses
R_i/R_j<=64^{-(j-i)}. Thus

$$
\left|\frac{T_i}{T_1}\right|
<
3C^2\thinspace64^{-(i-1)^2/2}.
\tag{3.10}
$$

It follows that

$$
\sum_{i=2}^k\left|\frac{T_i}{T_1}\right|
<
3C^2\sum_{h\ge1}8^{-h^2}
\le\frac{3C^2}{7}<1.
\tag{3.11}
$$

The last inequality follows from 3*63^2<7*62^2; no
approximate constant is used. Hence the first term cannot be
cancelled by all the others, and D_1 is nonzero for every independent
choice of signs. In fact

$$
\operatorname{sgn}D_1=(-1)^{k-1}\operatorname{sgn}x_1.
\tag{3.12}
$$

### Lemma 3.3: real size

The absolute value of the first cofactor in (3.3) is

$$
A_1=\left(\prod_{i=2}^kR_i\right)
\prod_{2\le a<b\le k}(R_b-R_a).
\tag{3.13}
$$

Equation (3.11) gives |D_1|<2|x_1|A_1. Since
R_b-R_a<R_b,

$$
\boxed{
0<|D_1|
<
2(\sqrt F+1)\prod_{i=2}^kR_i^{\thinspace i-1}
<
4\sqrt F\prod_{i=2}^kR_i^{\thinspace i-1}.
}
\tag{3.14}
$$

Combining Lemmas 3.1--3.3 proves

$$
Q^k\le |D_1|
<
4\sqrt F\prod_{i=2}^kR_i^{\thinspace i-1}.
\tag{3.15}
$$

All constants are independent of k. The factorial ratio condition
will supply (3.1) without restricting how many rows are selected.

## 4. A determinant for locally constant signs (HID.3)

The condition Q|x_i for all i requires all selected primes to
divide the same chosen side. A family can instead have every selected
prime on a constant side across the rows, while different primes
choose different sides. This latter condition requires a new determinant.

Define

$$
D_0=\det
\begin{pmatrix}
1&R_1&\cdots&R_1^{k-2}&x_1\\
1&R_2&\cdots&R_2^{k-2}&x_2\\
\vdots&\vdots&&\vdots&\vdots\\
1&R_k&\cdots&R_k^{k-2}&x_k
\end{pmatrix}.
\tag{4.1}
$$

For k=2 this means the two columns 1,x.

### Lemma 4.1: mixed local branches

Suppose Q|F and, for every p|Q, either p|x_i for all i,
or p|x_i+1 for all i; the choice may depend on p. Then

$$
Q^{k-1}\mid D_0.
\tag{4.2}
$$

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

$$
D_0=V\sum_i U_i,\qquad
U_i=\frac{x_i}{\prod_{j\ne i}(R_i-R_j)}.
\tag{4.3}
$$

This time the second term dominates. First,

$$
\left|\frac{U_1}{U_2}\right|
{}=
\frac{|x_1|}{|x_2|}
\prod_{j=3}^k\frac{R_j-R_2}{R_j-1}
<
\frac{3}{\sqrt{R_2}}
\le\frac38.
\tag{4.4}
$$

For i>=3, cancelling R_i-R_2 gives

$$
\left|\frac{U_i}{U_2}\right|
{}=
\frac{|x_i|}{|x_2|}
\frac{R_2-1}{R_i-1}
\prod_{j=3}^{i-1}\frac{R_j-R_2}{R_i-R_j}
\prod_{j=i+1}^k\frac{R_j-R_2}{R_j-R_i}.
\tag{4.5}
$$

Here (R_2-1)/(R_i-1)<=R_2/R_i. Use (3.7),
replace the other numerators by their R_j, and apply (3.8).
The factors R_j/R_i for 3<=j<i contribute
64^{-(i-3)(i-2)/2}, while the square-root and R_2/R_i
factors together contribute 64^{-(i-2)/2}. Hence

$$
\left|\frac{U_i}{U_2}\right|
<
3C^2\thinspace64^{-(i-2)^2/2}.
\tag{4.6}
$$

Consequently,

$$
\sum_{i\ne2}\left|\frac{U_i}{U_2}\right|
<
\frac38+\frac{3C^2}{7}<1.
\tag{4.7}
$$

Indeed C^2<7/6 makes the last expression less than 7/8.
Thus D_0 is nonzero for every root-sign choice.

The second cofactor is the Vandermonde product on all nodes except R_2.
Its absolute value is at most

$$
A_2\le\prod_{i=3}^kR_i^{\thinspace i-2},
\tag{4.8}
$$

with equality allowed for the empty product when k=2. Therefore

$$
\boxed{
0<|D_0|
<
4\sqrt F\thinspace\sqrt{R_2}\prod_{i=3}^kR_i^{\thinspace i-2}.
}
\tag{4.9}
$$

Together with (4.2), this proves the mixed-branch bound.

## 5. Transfer to factorial cells and exact gaps (HID.4)

At the indices of Theorem A, F is an integer at least six,
R_1=1, and

$$
\frac{R_{i+1}}{R_i}
=\prod_{r=n_i+1}^{n_{i+1}}r
\ge n_i+1\ge65.
\tag{5.1}
$$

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

$$
g_j=\log\frac{n_{j+1}!}{n_j!}>0,\qquad
w=v_2(F)\log2.
\tag{5.2}
$$

Since log R_i=sum_{j<i}g_j, (3.15) gives

$$
\boxed{
\sum_{j=1}^{k-1}
\frac{k(k-1)-j(j-1)}{2}\thinspace g_j
\gt
kw-\frac12\log F-\log4.
}
\tag{5.3}
$$

This retains the actual positions and is stronger than replacing
every log R_i by the entire window's factorial ratio. It specifies
the weighted factorial growth necessary for the shared dyadic block.
It gives no positive lower bound when its right side is negative.

### Proof of the finite criterion

Suppose k Brown indices lie in [N,N+H], and anchor at their
first index n_1. Put

$$
A=\log(n_1!/N!),\qquad B=B_{N,H}.
\tag{5.4}
$$

Then

$$
\log F=M_N+A,\qquad
0\le\log R_i\le B-A,\qquad
v_2(F)\log2\ge w_N.
\tag{5.5}
$$

Using sum_{i=2}^k(i-1)=k(k-1)/2 in (3.15),

$$
\begin{aligned}
2k w_N
&<
M_N+A+k(k-1)(B-A)+2\log4\\
&\le M_N+k(k-1)B+2\log4,
\end{aligned}
\tag{5.6}
$$

because k>=2. This contradicts (1.8) and proves Theorem B.
The left endpoint need not be a solution.

## 6. Proof of the short-window coefficient (HID.5)

Only elementary factorial estimates are required. Comparing the sum
of log j with its integral gives

$$
\log(N!)=N\log N-N+O(\log N).
\tag{6.1}
$$

Counting multiples of successive prime powers gives Legendre's formula

$$
v_p(N!)=\sum_{r\ge1}\left\lfloor\frac{N}{p^r}\right\rfloor
=\frac{N}{p-1}+O_p(\log N)
\tag{6.2}
$$

for each fixed prime p. There are O_p(log N) nonzero floor
terms, and the omitted geometric tail is bounded. Consequently,

$$
M_N=N\log N-N+O(\log N),\qquad
w_N=N\log2+O(\log N).
\tag{6.3}
$$

Under (1.10), H=o(N), and

$$
B_{N,H}\le H\log(N+H)
\le(c+o(1))\frac{N}{\log N}.
\tag{6.4}
$$

Choose a fixed alpha>0 satisfying

$$
2\lambda\alpha>1+c\alpha^2,\qquad \lambda=\log2.
\tag{6.5}
$$

Take k=ceil(alpha log N). From (6.3)--(6.4),

$$
\frac{2k w_N-M_N-k(k-1)B_{N,H}-2\log4}{N\log N}
\ge 2\lambda\alpha-1-c\alpha^2+o(1)>0
\tag{6.6}
$$

eventually. Theorem B gives K(N,H)<=k-1.

For c>0, (6.5) holds between the two roots of
c alpha^2-2 lambda alpha+1. Its smaller root is

$$
\alpha_-=
\frac{\lambda-\sqrt{\lambda^2-c}}{c}
=\frac1{\lambda+\sqrt{\lambda^2-c}}.
\tag{6.7}
$$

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

$$
a_S=\sum_{p\in S}\frac{\log p}{p-1},\qquad
g_S=2^{|S|-1},\qquad
w_S(N)=\sum_{p\in S}v_p(N!/4)\log p.
\tag{7.1}
$$

Assume N>=max(64,max S). Choose the unique even signed
representative at each Brown index. Partition the indices by its
choices of side at S except two. There are at most g_S groups.
In each group every selected prime has a constant local choice,
which may vary with the prime. This is the hypothesis of D_0,
not necessarily that of D_1.

For k>=2 define

$$
\Gamma_k=1+(k-1)(k-2).
\tag{7.2}
$$

### Finite grouped criterion

If

$$
\boxed{
2(k-1)w_S(N)
\ \ge\space
M_N+\Gamma_k B_{N,H}+2\log4,
}
\tag{7.3}
$$

then

$$
K(N,H)\le g_S(k-1).
\tag{7.4}
$$

**Proof.** If one group contained k indices, anchor at its first
index n_1. The common selected modulus is
Q_S=prod_{p in S}p^{v_p(n_1!/4)}. Equation (4.9) gives

$$
2(k-1)\log Q_S
<
\log F+\log R_2+
2\sum_{i=3}^k(i-2)\log R_i+2\log4.
\tag{7.5}
$$

Using A,B from (5.4), the right side is at most

$$
M_N+A+\Gamma_k(B-A)+2\log4
\le M_N+\Gamma_k B+2\log4,
\tag{7.6}
$$

since $\Gamma_k\ge1$. Also log Q_S>=w_S(N). This contradicts
(7.3), so each group has at most k-1 indices. QED.

By (6.2),

$$
w_S(N)=a_S N+O_S(\log N).
\tag{7.7}
$$

### Grouped short-window theorem

If

$$
\limsup_{N\to\infty}\frac{H(N)(\log N)^2}{N}
\le c,\qquad 0\le c<a_S^2,
\tag{7.8}
$$

then

$$
\boxed{
\limsup_{N\to\infty}\frac{K(N,H(N))}{\log N}
\le
\frac{g_S}{a_S+\sqrt{a_S^2-c}}.
}
\tag{7.9}
$$

**Proof.** Set k=ceil(alpha log N). Both k-1 and k
are asymptotic to alpha log N, and
$\Gamma_k=(\alpha^2+o(1))(\log N)^2$. The strict positivity
condition in (7.3) is 2a_S alpha>1+c alpha^2.
Proceed as in Section 6 and multiply the per-group bound by g_S. QED.

For S={2,3}, this reads

$$
a=\log2+\frac{\log3}{2},\qquad
\limsup\frac{K(N,H)}{\log N}
\le\frac{2}{a+\sqrt{a^2-c}}
\quad(0\le c<a^2).
\tag{7.10}
$$

Where both apply, take the smaller of (1.11) and (7.10).
At c=0 the dyadic coefficient is smaller: a<2 log2
follows from 3<4. The two-prime formula can be better at larger c.
No optimality over all S, nonuniform groups or other methods is asserted.

## 8. Retaining the Vandermonde valuation (HID.7)

The basic Q^k divisibility discards further exact local information.
Here Q is a product of **full** prime-power blocks of F and
Q|x_i for all i. Put

$$
\mathcal V=\left(\prod_i R_i\right)
\prod_{a<b}(R_b-R_a).
\tag{8.1}
$$

For a nonzero integer A write
A_Q=prod_{p|Q}p^{v_p(A)}, and define

$$
\mathcal C_Q=
\prod_{p\mid Q}
p^{\min\lbrace v_p(C_{k-1}),\thinspace v_p(F)\rbrace}.
\tag{8.2}
$$

Then

$$
\boxed{Q^k\mathcal V_Q\mathcal C_Q\mid D_1.}
\tag{8.3}
$$

For every p|Q with v_p(C_{k-1})<v_p(F), moreover,

$$
\boxed{
v_p(D_1)=
k\thinspace v_p(F)+v_p(\mathcal V)+v_p(C_{k-1}).
}
\tag{8.4}
$$

Under the separation hypotheses D_1 is nonzero, so these
valuations are finite.

### Proof by finite polynomial congruences

Define

$$
h_d(R_1,\ldots,R_k)=
\sum_{\substack{b_1,\ldots,b_k\ge0\cr b_1+\cdots+b_k=d}}
R_1^{b_1}\cdots R_k^{b_k},\qquad h_0=1.
\tag{8.5}
$$

The elementary alternant identity is

$$
\det(R_i,R_i^2,\ldots,R_i^{k-1},R_i^\ell) _ {i=1}^k
{}=
\begin{cases}
0,&1\le\ell<k,\\
\mathcal V h_{\ell-k}(R),&\ell\ge k.
\end{cases}
\tag{8.6}
$$

For the second line, divide by $\mathcal V$ and compare coefficients
of t^{ell-k} in

$$
\prod_{i=1}^k(1-R_i t)^{-1}
{}=
\sum_{i=1}^k
\frac{R_i^{k-1}}{\prod_{j\ne i}(R_i-R_j)}
\frac1{1-R_i t}.
\tag{8.7}
$$

Multiply by the common denominator and evaluate at each t=1/R_i
to verify this partial-fraction identity. The first line of (8.6)
follows from coinciding columns. No symmetric-function theorem is needed.

Fix p|Q and put e=v_p(F), b=v_p(C_{k-1}). For any L>=k,
Lemma 2.1 applied to q=p^e gives

$$
x_i\equiv P_L(FR_i)\pmod{p^{(L+1)e}}.
\tag{8.8}
$$

Linearity in the final determinant column and (8.6) give

$$
D_1\equiv
\mathcal V F^k
\left(c_k+\sum_{\ell=k+1}^{L}
c_\ell F^{\ell-k}h_{\ell-k}(R)\right)
\pmod{p^{(L+1)e}}.
\tag{8.9}
$$

The parenthesized integer is congruent to c_k modulo p^e.
It has valuation at least min(b,e), and exactly b if b<e.
Choose L sufficiently large that (L+1)e exceeds
$v_p(\mathcal V)$+ke+b in the exact case, or reaches the desired
lower bound in the other case. Equation (8.9) proves
(8.3)--(8.4), prime by prime.

A degree-k truncation need not preserve enough precision after
accounting for $v_p(\mathcal V)$. The arbitrarily deeper truncation
is part of the proof. It again includes p=2.

Combining (8.3) with the real bound gives

$$
\boxed{
k\log Q+\log\mathcal V_Q+\log\mathcal C_Q
<
\frac12\log F+
\sum_{i=2}^k(i-1)\log R_i+\log4.
}
\tag{8.10}
$$

Only the selected-prime part $\mathcal V_Q$ can be inserted.
The proof does not show that $\mathcal V$ itself divides D_1.
This retains the selected local valuations of the factorial ratios
and of their Vandermonde differences.


### 8.1. Exact dyadic valuations and a stronger finite criterion

Let s_2(t) denote the number of ones in the binary expansion of
a nonnegative integer t, with s_2(0)=0. The Catalan coefficient
has the exact valuation

$$
v_2(C_{k-1})=s_2(k)-1.
\tag{8.11}
$$

To prove it, solve (2.3) formally and expand its square root. The
binomial coefficients give
C_{k-1}=k^{-1} binom(2k-2,k-1); this formula also appears
in [S1, Theorem 1.4.1]. Legendre's sum in (6.2), evaluated
digit by digit at two, is v_2(t!)=t-s_2(t). It follows that

$$
v_2\binom{2k-2}{k-1}=s_2(k-1).
$$

Writing t=v_2(k), binary subtraction gives
s_2(k-1)=s_2(k)-1+t. Subtracting v_2(k) proves (8.11).

For the canonical even roots and e=v_2(F), (8.4) therefore becomes

$$
\boxed{
e>s_2(k)-1
\quad\Longrightarrow\quad
v_2(D_1)=ke+v_2(\mathcal V)+s_2(k)-1.
}
\tag{8.12}
$$

Without that strict hypothesis, (8.3) still gives the lower bound
with the final term replaced by min(s_2(k)-1,e).
This is an exact connection with binary digits, not a numerical
approximation to a determinant.

The factorial nodes contribute an additional universal divisor. Define

$$
J_k=\prod_{j=0}^{k-1}(j!)^{k-j},\qquad
T_k=v_2(J_k)=\sum_{j=0}^{k-1}(k-j)v_2(j!).
\tag{8.13}
$$

Then $J_k$ divides $\mathcal V$. Indeed R_i divides R_j for i<j, and

$$
\mathcal V
{}=
\prod_{i=1}^k R_i^{\thinspace k-i+1}
\prod_{i<j}\left(\frac{R_j}{R_i}-1\right).
\tag{8.14}
$$

If d_i=n_i-n_1, then d_i>=i-1 and

$$
R_i=d_i!\binom{n_i}{d_i}.
$$

Thus (i-1)! divides R_i. Each factor in the second product
of (8.14) is an integer, which proves $J_k\mid\mathcal V$.
In particular $v_2(\mathcal V)\ge T_k$. Legendre's identity also gives

$$
T_k=
\frac{k(k-1)(k+1)}6
-\sum_{j=0}^{k-1}(k-j)s_2(j).
\tag{8.15}
$$

There is an exact formula for the dyadic Vandermonde contribution:

$$
\boxed{
v_2(\mathcal V)
{}=
\sum_{i=1}^k(k-i+1)v_2(R_i)
{}+
\sum_{\substack{1\le i<k\\
n_{i+1}=n_i+1\cr n_i\ {\rm even}}}v_2(n_i).
}
\tag{8.16}
$$

For i<j, the ratio n_j!/n_i! is even unless n_j=n_i+1
is odd. In every nonexceptional case R_j/R_i-1 is odd.
In the exceptional case it equals n_i; the pair must be
adjacent in the selected tuple. Take valuations in (8.14).
This proves (8.16) without a classification of consecutive Brown
indices or a finite search.

Finally let e_N=v_2(N!/4). The following strengthens (1.8):

$$
\boxed{
\begin{aligned}
&2k w_N+
2\bigl(T_k+\min\lbrace s_2(k)-1,e_N\rbrace\bigr)\log2\\
&\qquad\ge M_N+k(k-1)B_{N,H}+2\log4\\
&\Longrightarrow\quad K(N,H)\le k-1.
\end{aligned}
}
\tag{8.17}
$$

If a k-tuple existed, apply (8.3), (8.11) and
$v_2(\mathcal V)\ge T_k$ at its first index. Its dyadic factorial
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

$$
\sum_{i=2}^k(i-1)\log R_i
=O(k^2 H\log(N+H)).
\tag{9.1}
$$

For k of order log N this is compatible with the main factorial
height only when H is of order N/(log N)^2 or smaller.
At H of order N/log N it is too large for this comparison.

### A concrete next lemma, not a proved statement

For n_1=N a Brown index and N<=n_i<=N+H, seek a nonzero
integer A constructed from the exact roots, with

$$
v_2(A)\ge k\thinspace v_2(N!/4)
\tag{9.2}
$$

and a uniform estimate

$$
\log|A|
\le\frac12\log(N!/4)+CkH\log(N+H)+O(k\log k),
\tag{9.3}
$$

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


---

## 12. Continuation: multicolumn determinants and factorial dispersion

**13 December 2026; GPT-6.2, commit identifier gpt-6.2-sol-web.
AI-written mathematical deductions pending independent review.** Sections
0--11 retain their original provenance. This continuation has a same-author
written proof audit only. The earlier independent reviews do not extend
automatically to these new statements.

The one-root-column height problem in (9.2)--(9.3) can be bypassed by using
several root columns and then cancelling a forced common divisor of all
determinant terms. This gives a strict improvement over the pairwise
local gap-packing coefficient on the substantially wider scale
H=O(N/log N). The local formula also controls partly aligned prime
assignments and yields an improved count of small-multiplier roots at one
factorial modulus. There is no new excluded individual Brown index,
unconditional finiteness result, or improvement to the best existing
global Brown count. No abc, GRH, prime distribution result, finite
search premise, Lean, research code, experiments, or counterexample
searches are used.

The following local labels HID.9--HID.16 are not registry entries.

### 12.1. Notation and statements (HID.9)

Let F be a positive integer, let 1<=R_1<...<R_k be distinct positive
integers, and let integers x_i satisfy x_i(x_i+1)=F R_i. Take integers
a>=b>=1 with k=a+b, and form the integer determinant

$$
D_{a,b}=\det
\left(
1,R_i,\ldots,R_i^{a-1},\space
x_i,x_iR_i,\ldots,x_iR_i^{b-1}
\right) _ {i=1}^k .
\tag{12.1}
$$

The column degree list, sorted in increasing real growth order, is

$$
d=(0,\tfrac12,1,\tfrac32,\ldots,b-1,b-\tfrac12,
                  b,b+1,\ldots,a-1).
\tag{12.2}
$$

The last segment is empty if a=b. Write s_i=floor(d_i), with indexing
starting at i=1. Thus s is the sorted list of integer powers of R in
the columns, and sum(d_i-s_i)=b/2.

For factorial nodes R_i=n_i!/n_1!, with F=n_1!/4, the R_i form a
divisibility chain and R_1=1. More generally, whenever R_i|R_{i+1},
define the integer

$$
G=\prod_{i=1}^k R_i^{s_{k+1-i}},
\qquad A=D_{a,b}/G.
\tag{12.3}
$$

Without this chain use G=1 and A=D_{a,b}. In either case A is an
integer, as proved below.

At any p|F put e_p=v_p(F), and define the two sign classes according
as p divides x_i or x_i+1. Exactly one choice holds, since p|F R_i
and consecutive integers are coprime. Let r_p be the smaller of
their sizes. Define

$$
E_p=\begin{cases}(a-r_p)(b-r_p),&r_p\le b,\\
0,&r_p>b.\end{cases}
\tag{12.4}
$$

Our basic divisibility theorem is

$$
\boxed{\prod_{p\mid F}p^{e_p E_p}\ \mid\ A.}
\tag{12.5}
$$

This divisibility statement allows A=0; the ensuing height
comparison does not. If F>=N>=64, R_{i+1}/R_i>=N and
k<=sqrt(N)/8, then for either independent real root sign,

$$
\boxed{0<|A|<4F^{b/2}
             \prod_{i=1}^k R_i^{d_i}/G.}
\tag{12.6}
$$

In particular these hypotheses hold for factorial nodes with
n_1>=N and k<=sqrt(N)/8. The integer normalization changes the
logarithmic height cost, in the chain case, to

$$
\mathcal L_{a,b}(R)=
\sum_{i=1}^k(d_i-s_{k+1-i})\log R_i .
\tag{12.7}
$$

For a product Q of full prime-power blocks of F whose signs are
constant across all rows (not necessarily the same sign at different
primes), (12.5)--(12.6) imply

$$
\boxed{ab\log Q<
  \tfrac b2\log F+\mathcal L_{a,b}(R)+\log4.}
\tag{12.8}
$$

The gain is the product ab, rather than just a single column's
approximation order. In particular taking a,b proportional to k
and dividing this inequality by b amortizes the real height cost
to O(k log R_k), while retaining a power Q^a. This is an inequality,
not a claim that an integral b-th root of A exists. It does not
prove the literal one-root-column target (9.2)--(9.3).

### 12.2. A common divisor from the nested nodes

A determinant term assigns the list of integer powers s to the
rows in some permutation pi. If R_i|R_{i+1}, write
R_i=R_1 prod_{l=2}^i (R_l/R_{l-1}). For each l, the exponent of
the integer ratio R_l/R_{l-1} in prod R_i^{s_{pi(i)}} is the sum
of the k-l+1 assigned powers in that tail. This is at least the
sum of the smallest k-l+1 powers, the exponent in G. The
R_1 exponent is the same in every term. Hence every term is
divisible by G. This proves A integral.

The same argument works whenever any entry of a column with
original integer degree j is replaced by R_i^j times an arbitrary
integer. In particular, replacing it by a higher nonnegative
power of R_i, possibly multiplied by a row-class indicator, does
not lose G. This termwise observation is essential in retaining
the local precision after cancellation. Merely dividing a
p-adic congruence by a large integer without paying its valuation
would not suffice.

### 12.3. Local rank loss from a minority sign class

Use the Catalan coefficients c_l from (2.2), and the finite local
inversion (2.5)--(2.7). Fix p|F, e=e_p. Write r=r_p. Choose as
the reference branch the one occurring on the larger sign class
(either one in a tie). To precision p^{(L+1)e}, with L arbitrarily
large, every x_i on that class equals P_L(FR_i) or
-1-P_L(FR_i), respectively.

On the other r rows the branch differs from the reference by
plus or minus (1+2P_L(FR_i)). Thus each root column j, 0<=j<b,
is congruent to a reference polynomial column plus a correction
supported on the r minority rows. Subtract the degree <a part of
the reference polynomial using the first a columns in (12.1).
The surviving reference column is

$$
\pm\sum_{\ell\ge a,\ 1\le\ell-j\le L}
          c_{\ell-j} F^{\ell-j}(R_i^\ell) _ i .
\tag{12.9}
$$

Here a>=b ensures all displayed indices are positive. The
minority correction remains an integer vector supported on r
rows, whose i-th entry is a multiple of R_i^j.

Expand the b root columns by multilinearity into reference
terms and minority corrections. If t>r correction columns
are selected, the term vanishes by their support rank. In a
nonzero term with t<=r, the remaining b-t powers ell from (12.9)
are distinct (identical powers give identical columns), each
at least a. Their total forced exponent of F is at least

$$
\begin{aligned}
\sum_{\text{reference columns}}(\ell-j)
&\ge
(b-t)a+\frac{(b-t)(b-t-1)}{2}
-\frac{(b-t)(b-1+t)}2\\
&=(b-t)(a-t).
\end{aligned}
\tag{12.10}
$$

We maximized the sum of j by selecting the b-t largest column
indices. For r<b the displayed quantity is at least
(a-r)(b-r); for r>=b the trivial lower bound zero suffices.

After pulling out these F powers, the remaining determinant
still has G as a factor by Section 12.2: all its original
integer column degrees are preserved or increased. Choose L so
that (L+1)e >= v_p(G)+E_p e. Passing from the finite polynomial
congruence to the actual determinant and then dividing by G
therefore proves v_p(A)>=E_p e in the divisibility sense.
This proves (12.5), including p=2. The reference branch at
each prime may be different.

### 12.4. Archimedean separation with many root columns

Write y_i=2x_i+1, so y_i^2=1+4FR_i. Replacing the x columns
in (12.1) by the y columns multiplies its determinant by 2^b:
subtract the corresponding R^j column and factor out two.
Order the columns by d in (12.2), paying only a sign.

The determinant term assigning the increasing growth exponents
to the increasing R_i has absolute size at least

$$
(2\sqrt F)^b\prod_i R_i^{d_i},
$$

and at most that expression times (1+1/(4F))^{b/2}.
For any permutation pi, comparison with this ordered term gives

$$
\frac{|\text{term} _ {\pi}|}{|\text{ordered term}|}
\le
(1+1/(4F))^{b/2} N^{-\operatorname{inv}(\pi)/2}.
\tag{12.11}
$$

Indeed every adjacent inverted pair of assigned exponents can
be sorted at an increase in the power-product by at least
sqrt(N): consecutive real exponents are at least 1/2 apart
and consecutive node ratios are at least N. There are exactly
inv(pi) adjacent swaps in such a sorting. The additional
root-magnitude factors lie between one and
(1+1/(4F))^{b/2} in every term.

Put q=N^{-1/2}. The inversion generating identity

$$
\sum_{\pi\in S_k}q^{\operatorname{inv}(\pi)}
=\prod_{j=1}^k(1+q+\cdots+q^{j-1})
\le(1-q)^{-k}
$$

follows by inserting the largest entry into each possible
position. Since q<=1/8 and kq<=1/8, the total contribution
of all nonordered permutations relative to the ordered term
is at most

$$
\exp(b/(8F))(\exp(2kq)-1)
\le (8/7)(1/3)<1 .
\tag{12.12}
$$

For these bounds use -log(1-q)<=2q, b<=F, and
exp(t)<=1/(1-t) for 0<=t<1. There can be no cancellation
of the leading term for any real root signs. The determinant
with y columns is less than twice the ordered term in absolute
value. Dividing by 2^b and G gives (12.6).
The size bound 4 absorbs the factor exp(b/(8F)).
This uses an explicit restriction on k, unlike the earlier
one-root-column dominance proof, which is uniform in k.

Without the separation hypothesis one always has the real
upper bound

$$
|D_{a,b}|\le
k! F^{b/2}(1+1/(4F))^{b/2}\prod_i R_i^{d_i}
\tag{12.13}
$$

by the same rearrangement of the powers and the determinant
term count. It is an upper bound even when the determinant
vanishes. Section 13 proves nonvanishing in another way that
works for arbitrary distinct integer multipliers.

## 13. Exact local valuations: split Vandermondes and Catalan Hankel
## determinants (HID.10)

The lower bound (12.5) has an exact leading local coefficient.
For a prime p|F, use its two sign classes I,J, with |J|=r=r_p
the minority size. Write

$$
V_p=
\prod_{\substack{i<j\cr i,j\in I}}(R_j-R_i)
\prod_{\substack{i<j\cr i,j\in J}}(R_j-R_i).
\tag{13.1}
$$

Empty products equal one. In a tie either order of the classes
gives the same V_p. Define the shifted Catalan Hankel integer

$$
H_{m,s}=\det(C_{s+i+j}) _ {0\le i,j<m},
\qquad H_{0,s}=1 .
\tag{13.2}
$$

The classical shifted-Hankel evaluation [S4, eq. (1.1)] is

$$
H_{m,s}=\prod_{1\le i\le j\le s-1}
                    \frac{2m+i+j}{i+j},
\quad m,s\ge0 .
\tag{13.3}
$$

In particular it is positive, H_{m,0}=H_{m,1}=1,
and H_{m,2}=m+1. For m=0 the formula is also one.

Only the following local congruence argument is new here.
For r<=b, put E=(a-r)(b-r), m=b-r and s=a-b.
Then G divides V_p, and

$$
\boxed{
v_p(A)\ \ge\space
E e_p +v_p(V_p/G)+\min\lbrace e_p,v_p(H_{m,s})\rbrace.
}
\tag{13.4}
$$

For a nonzero A, if v_p(H_{m,s})<e_p this is an equality;
indeed the strict inequality on H proves A nonzero itself,
without any archimedean separation assumption:

$$
\boxed{
v_p(A)=E e_p+v_p(V_p/G)+v_p(H_{m,s}).
}
\tag{13.5}
$$

For a potentially zero A, (13.4) means divisibility by the
specified power. For r>b, the weaker extra lower bound
max(0,v_p(V_p)-v_p(G)) follows by the separate alternating
factor below; we do not assert (13.5) in that range.

### Proof of the leading term

Use the expansion from Section 12.3, but also expand each
minority correction column into monomials supported on J.
Its constant-in-F term is plus or minus R_i^j times the
indicator of J; all further terms have a positive power of F.

Every remaining determinant, after taking out the displayed
F factors, is an integer polynomial in the R_i, alternating
separately on the two row classes. Thus it contains the
polynomial factor V_p. To justify this, setting any two
variables of the same class equal makes their rows equal.
The monic distinct linear factors R_j-R_i are nonassociate
primes in the integer polynomial ring, so their full product
divides there. This applies also to the zero polynomial.

Suppose r<=b. Equality in the minimum exponent E in (12.10)
requires exactly r minority correction columns. If fewer are
chosen, the exponent is strictly larger. For r chosen
corrections, equality further requires that they be the r
lowest column indices j=0,...,r-1, with no positive F-power
in them; otherwise the sum of reference j is smaller or an
extra F-power appears. The reference exponents must be exactly
a,a+1,...,a+b-r-1, in some order.

Expand each such leading determinant along the r columns
supported on J. Its minority block is the ordinary Vandermonde
on J, using powers 0,...,r-1. Its majority block uses the
consecutive powers 0,...,a+b-r-1, and is the ordinary
Vandermonde on I up to the permutation of reference exponents.
The signed coefficient sum over those permutations is, up
to sign,

$$
\det(c_{a+u-j}) _ {\substack{0\le u<b-r\cr r\le j<b}}.
\tag{13.6}
$$

Reverse the column order j, then extract alternating row and
column signs using c_l=(-1)^{l-1}C_{l-1}. This changes (13.6)
to H_{b-r,a-b} up to sign. For r=b there are no reference
columns in this leading term, and the coefficient determinant
is the empty determinant one.

The leading monomial matrix just described has determinant
plus or minus V_p independently of its Catalan coefficient:
take the reference powers in their increasing order.
Its columns have integer degree at least their original
degrees. Section 12.2 proves G|V_p (or G=1).

Taking L>=k and then increasing it as needed, the finite
local expansion consequently gives an integer Z_L with

$$
D_{a,b}\equiv
 F^E V_p(\pm H_{b-r,a-b}+F Z_L)
             \pmod {p^{(L+1)e_p}}.
\tag{13.7}
$$

The sign may depend on the branch and row ordering, but
has no effect on the valuation. Choose (L+1)e_p larger
than the target valuation, including v_p(V_p), before
division. The parenthesized term has valuation at least
min(e_p,v_p(H)), exactly v_p(H) if it is less than e_p.
This proves (13.4)--(13.5). If r>b the separate
alternation alone gives v_p(D_{a,b})>=v_p(V_p) in the
divisibility sense by arbitrarily deep truncations.
Together with G|D this proves the stated weaker bound.

The proof is entirely through finite congruences. It neither
assumes that polynomial determinant values are divisible
by their entire Vandermonde across both sign classes, nor
assumes that the node ratios are p-adic units.

### Consequences and a classical explanation

Formula (13.3) implies that every prime divisor of H_{m,s}
is at most 2a-2 when m=b-r and s=a-b (empty products have
no prime divisors). Indeed every numerator is at most
2m+2s-2<=2a-2, and the positive rational product is an
integer. Therefore (13.5) holds automatically for every
p|F with p>2a-2 and r_p<=b, even when e_p=1. It also holds
whenever a=b or a=b+1, since the Hankel shift is then 0
or 1. More generally the elementary bound

$$
0\le \log H_{m,s}\le k^2\log(2k)
\tag{13.8}
$$

follows from (13.3), bounding each numerator by 2k and the
number of factors by k^2. Thus for k=O(log n) and a fixed
prime p in a factorial F=n!/4, e_p eventually exceeds
v_p(H). This includes p=2 and any of its sign patterns
with r_p<=b.

A useful interpretation is that the balanced case is already
a Vandermonde in the signed square roots. In fact if y_i=2x_i+1,
then

$$
R_i=(y_i^2-1)/(4F).
$$

The y version of (12.1), by triangular column operations
within the even and odd columns, is up to sign
(4F)^{-sum s_i} times the alternant with exponents
0,2,...,2a-2 and 1,3,...,2b-1 in the y_i.
When a=b or a=b+1 these are exactly the consecutive
exponents from 0 through k-1, so it is the ordinary
Vandermonde. The other cases are incomplete alternants.
The unequal column counts, with genuinely shifted Catalan
Hankel coefficients, rather than the ordinary Vandermonde
alone, are where the improvement arises.

For completeness, positivity of the coefficient in (13.2)
does not need the product formula. The Catalan numbers are
moments of the positive measure

$$
d\nu(t)=\frac1{2\pi}\sqrt{\frac{4-t}{t}}\thinspace dt,\quad 0<t<4.
$$

Indeed substitute t=4 sin^2(theta), yielding the moments
4^j (4/pi) integral_0^{pi/2} sin^{2j}(theta)cos^2(theta)
dtheta. Integration by parts gives initial moment one and
successive ratio 2(2j+1)/(j+2), the ratio of consecutive
Catalan numbers. The shifted moment matrix is the Gram
matrix of the independent monomials 1,t,...,t^{m-1} in
the positive measure t^s dnu, hence positive definite.
We use the verified classical product formula for the
more specific prime support and uniform size bound only.

## 14. Improved cluster bounds on the scale N/log N (HID.11)

Retain M_N,w_N,B_{N,H},K(N,H) of (1.7)--(1.9). For a fixed
finite prime set S containing two put

$$
\mu=\sum_{p\in S}\frac{\log p}{p-1},
\quad g=2^{|S|-1},\quad
w_S(N)=\sum_{p\in S}v_p(N!/4)\log p .
\tag{14.1}
$$

Use the unique even signed representative at every Brown
index and partition by its signs at S other than two.
There are at most g groups. For S={2} there is one group.

### Finite criterion

For k=a+b<=sqrt(N)/8, a>=b>=1, N>=max(64,max S), put

$$
\mathcal W_{a,b}=
\sum_{i>k/2}(s_i-s_{k+1-i})+\frac b2 .
\tag{14.2}
$$

Then

$$
\boxed{
ab\thinspace w_S(N)\ge
\frac b2 M_N+\mathcal W_{a,b} B_{N,H}+\log4
\quad\Longrightarrow\quad K(N,H)\le g(k-1).
}
\tag{14.3}
$$

To prove it, suppose one group has k indices. Anchor at
its first index n_1 and put A_0=log(n_1!/N!) (this is a
real shift, not the normalized determinant A). The selected
prime mass is at least w_S(N). Apply (12.8). Since
s_i-s_{k+1-i} is negative or zero on the first half,
nonnegative on the second half, and each
log R_i lies between zero and B_{N,H}-A_0, (12.7) gives

$$
\mathcal L_{a,b}(R)\le
\mathcal W_{a,b}(B_{N,H}-A_0).
$$

Also log F=M_N+A_0 and \mathcal W_{a,b}>=b/2.
The necessary strict inequality (12.8) now contradicts
(14.3). The anchor N need not be a solution.

### Asymptotic optimization

For a fixed t in (0,1/2], take b/k=t+O(1/k), and let k
tend to infinity. The sorted integer degrees satisfy

$$
s_i=k f_t(i/k)+O(1),
\qquad f_t(u)=\tfrac u2+\tfrac12(u-2t) _ +.
\tag{14.4}
$$

The error is uniformly bounded in i by the degree list (12.2)
and b/k=t+O(1/k). Here z_+=max(z,0).
Consequently

$$
\mathcal W_{a,b}=k^2 h(t)+O(k),\quad
h(t)=\int_{1/2}^1 f_t(u)du-\int_0^{1/2}f_t(u)du
=\begin{cases}
1/4-t^2,&0<t\le1/4,\\
3/8-t+t^2,&1/4\le t\le1/2 .
\end{cases}
\tag{14.5}
$$

The Riemann sum error is O(k) after multiplying by k,
since f_t is Lipschitz with constant at most one. The
additional b/2 term is O(k). The formula is obtained by
integrating the two linear pieces at 2t.

Let H=H(N)>=0 be integer valued and suppose

$$
\limsup_{N\to\infty}\frac{H(N)\log N}{N}\le c,
\qquad 0\le c<2\mu .
\tag{14.6}
$$

Define

$$
f_\mu(c)=
\begin{cases}
\mu-\sqrt{c(\mu-c)},&0\le c\le\mu/5,\\
\mu+c-\sqrt{\frac32 c(\mu+c)},&\mu/5\le c<2\mu .
\end{cases}
\tag{14.7}
$$

These expressions agree at the boundary and are positive
throughout the asserted domain. Then the new local theorem is

$$
\boxed{
\limsup_{N\to\infty}
\frac{K(N,H(N))}{\log N}\le \frac{g}{2 f_\mu(c)}.
}
\tag{14.8}
$$

In particular, without any assumption on the other primes,

$$
\boxed{
H=o(N/\log N)
\quad\Longrightarrow\quad
K(N,H)\le(\tfrac1{2\log2}+o(1))\log N .
}
\tag{14.9}
$$

This retains the coefficient in (1.12) on a window scale
larger by a logarithmic factor.

**Proof.** Write L=log N, take k=ceil(alpha L),
b=floor(tk) (or floor(k/2) at t=1/2), a=k-b, for
fixed alpha>0 and fixed t>0. Eventually b>=1 and
k<=sqrt(N)/8. By Legendre and the elementary factorial
growth estimates,

$$
w_S(N)=\mu N+O_S(L),\quad M_N=NL-N+O(L),\quad
B_{N,H}\le(c+o(1))N.
$$

Dividing the difference of the two sides of the
sufficient inequality in (14.3) by NL^2 shows that
a strictly positive margin follows from

$$
\alpha\left[(1-t)\mu-\frac{c h(t)}t\right]>\frac12 .
\tag{14.10}
$$

There is no circular use of a local count: the selected
k-tuple contradiction bounds an arbitrary group.

For 0<t<=1/4 the bracket is
mu-(mu-c)t-c/(4t). For 1/4<=t<=1/2 it is
mu+c-(mu+c)t-3c/(8t).
For c>0 these are strictly concave, with matching first
derivatives at t=1/4. The maximum is attained at

$$
t_\ast=\begin{cases}
\sqrt{c/(4(\mu-c))},&0<c\le\mu/5,\\
\sqrt{3c/(8(\mu+c))},&\mu/5\le c<2\mu .
\end{cases}
\tag{14.11}
$$

Both expressions lie in their indicated intervals.
Substitution gives (14.7); at c=0 the supremum mu
is approached as fixed positive t decreases to zero.
Let alpha decrease to the infimum permitted by
(14.10), after taking the limsup, and multiply by g.
This proves (14.8)--(14.9).

### Comparison with true-gap pairwise packing

In the common layered vector notation of [R4], the
pairwise weighted inner product for rows at i<j is
at most log(j!/i!)+O(1); the selected S projection
contributes at least w_S(N) to every pair within a group.
Expanding the squared norm of a sum of k rows, and
using sum_{i<j}(z_j-z_i)<=floor(k^2/4)(z_k-z_1)
for ordered real z_i, gives the necessary leading
inequality

$$
k^2 w_S(N)\le k M_{N+H}
                 +\tfrac12 k^2 B_{N,H}+O(k^2).
$$

Hence that pairwise argument alone gives coefficient
g/(mu-c/2) for c<2mu. Taking t=1/2 in (14.10) recovers
this coefficient. For every 0<c<2mu, (14.11) is
strictly below 1/2 and strictly maximizes the bracket,
so (14.8) is strictly stronger; at c=0 it halves the
coefficient. This comparison uses the actual-gap
pairwise ceiling, not just the weaker frozen-window
ceiling g/(mu-c). It does not claim global improvement
over [R4].

## 15. A clipped sign-bias inequality, without grouping (HID.12)

For a tuple of k Brown indices starting at n_1, define

$$
\beta_p=\frac{|\operatorname{card} I_p-\operatorname{card} J_p|}{k}
        =1-\frac{2r_p}{k},\qquad
\delta_k=\frac{a-b}{k},\qquad w_p=v_p(F)\log p .
$$

From (12.4),

$$
4E_p=k^2(\beta_p^2-\delta_k^2) _ +.
$$

Thus the single determinant, for k in the range of
(12.6), controls all primes simultaneously:

$$
\boxed{
\sum_{p\mid F}w_p(\beta_p^2-\delta_k^2) _ +
<
\frac{2b}{k^2}\log F+
\frac{4}{k^2}(\mathcal L_{a,b}(R)+\log4).
}
\tag{15.1}
$$

At equal column counts this uses the squared sign sums;
unequal column counts discard the small biases while
retaining a sharper constraint on highly aligned primes.
No individual prime is counted more than once. In
contrast to the individual-cell bounds of Section 5,
one common determinant supplies all these valuations.

Suppose a sequence of hypothetical clusters lies in
[N,N+H(N)] with H log N/N of upper limit at most c<infinity,
and k/log N tends to alpha>0. For any fixed 0<delta<1
choose b=ceil((1-delta)k/2), a=k-b. For all large N
these satisfy a>=b>=1 and delta_k<=delta. In particular
the left side with the fixed delta is at most the left
side of (15.1). This one-sided rounding is needed:
replacing delta_k by delta using an O(1/k) error per
unit mass could leave a nonvanishing error after summing
all primes.

With t=(1-delta)/2, (14.5) now yields

$$
\boxed{
\frac1N\sum_{p\mid F}w_p(\beta_p^2-\delta^2) _ +
\le \frac{1-\delta}{\alpha}+4c h(t)+o(1).
}
\tag{15.2}
$$

Here n_1/N tends to one; log F/(N log N) tends to one,
and log R_k<=B_{N,H}. The estimate applies to all primes
at once for each fixed delta.

**Near-unanimous fixed primes.** If a fixed finite S
containing two has beta_p tending to one for every p in S,
then the left side of (15.2) is at least
(1-delta^2)mu-o(1), with mu as in (14.1).
When c<2mu, letting delta range over its fixed values
(equivalently optimizing t as in Section 14) gives

$$
\alpha\le \frac1{2 f_\mu(c)} .
\tag{15.3}
$$

In particular at c=0, let delta increase to one after
taking the limit, to obtain alpha<=1/(2mu). Unlike a
grouping argument, this conclusion permits o(k) minority
assignments at each prime; their exact positions can
differ between primes. If a very short cluster attains
the dyadic limiting coefficient alpha=1/(2log2),
no other fixed prime can be asymptotically unanimous.
Indeed adding that prime to S gives a strictly smaller
upper bound. This is a restriction on sign patterns
across a hypothetical cluster, not a statement that
any actual cluster attaining the bound exists.

## 16. Single-modulus application: fewer low-height congruence roots
## (HID.13)

For an integer n>=4 set F=n!/4 and let L_n(U) count
positive integer m>1 with

$$
m^2-1=R n!,\qquad 1\le R\le U,\quad R\in\mathbb Z .
\tag{16.1}
$$

This is the same L_n(Q) as [R6, W4.13], with U the
multiplier cap; no coprimality of the multiplier with
n! is imposed. The existing elementary scalar packing
theorem gives leading coefficient 1/log 2 at polynomial
caps. The following is a stricter bound at subexponential
caps, and more generally for a range of exponential caps.

Let U=U(n)>=1 with limsup log U(n)/n<=c, and set
lambda=log2. If 0<=c<lambda, then

$$
\boxed{
\limsup_{n\to\infty}\frac{L_n(U(n))}{\log n}
\le
\frac{1}{2(\lambda+c-\sqrt{2c(\lambda+c)})}.
}
\tag{16.2}
$$

In particular for every fixed C>0,

$$
\boxed{
L_n(n^C)\le(\tfrac1{2\log2}+o(1))\log n.
}
\tag{16.3}
$$

The same conclusion holds whenever log U=o(n).
The constant is strictly better than the scalar dyadic
coefficient 1/(lambda-c) throughout 0<=c<lambda.

**Proof.** Every m in (16.1) is odd, since n! is even.
Choose the even root x of x(x+1)=F R obtained from
(m-1)/2 and -(m+1)/2. This orientation is unique and
makes every root divisible by 2^{v_2(F)}. Distinct
positive m give distinct multipliers R; order them
increasingly. There need not be a divisibility chain
or separation of these arbitrary nodes.

Take k=ceil(alpha log n), b=floor(tk) with fixed
t in (0,1/2], a=k-b. If k roots existed, select any
k. For p=2 the minority size is zero. By (13.5) and
(13.8), v_2(H_{b,a-b})<v_2(F) eventually, uniformly
over all such selections, since the former is
O(k^2 log k) and the latter n+O(log n).
Thus D_{a,b} is nonzero and

$$
v_2(D_{a,b})\ge ab\thinspace v_2(F).
$$

This proof uses the exact local leading coefficient to
replace the separation argument. No assumption is made
that arbitrary multipliers grow geometrically. Use
(12.13) with G=1. Since each R_i<=U,

$$
ab\thinspace v_2(F)\log2
\le \tfrac b2\log F+
  \left(\tfrac{a(a-1)}2+\tfrac{b^2}2\right)\log U+
  \log(k!)+\tfrac b2\log(1+1/(4F)).
\tag{16.4}
$$

The last two terms are O(k log k). As before, divide
by n(log n)^2. A contradiction follows if

$$
\alpha\left[(1-t)\lambda-
       \frac{c((1-t)^2+t^2)}{2t}\right]>\tfrac12.
$$

The bracket is lambda+c-(lambda+c)t-c/(2t).
For 0<c<lambda its strictly concave maximum is at
t=sqrt(c/(2(lambda+c))) in (0,1/2).
Its value is the positive denominator expression in
(16.2) before multiplication by two. At c=0 let fixed
positive t decrease to zero. Choosing alpha just above
the resulting threshold proves (16.2)--(16.3).
At t=1/2 the bracket is (lambda-c)/2, which recovers
the previous scalar dyadic coefficient; the strict
improvement follows from the interior maximum.

The same argument works in any sign group at a fixed
finite S containing two, replacing lambda by mu and
multiplying by g. Exact nonvanishing still uses the
dyadic prime, and the divisibility at the other primes
uses (12.5) for G=1. We do not assert a useful bound at
c=lambda (or at the respective grouped endpoint).

This application narrows the set of small possible
multipliers at each factorial modulus without examining
any of them. It does not force L_n(1)=0. The multiplier
one remains precisely the Brown equation. The method
does not create other distinct low-height roots from
one root, so it provides no contradiction to an
isolated solution.

## 17. Retaining every gap: global rank summation and its barrier
## (HID.14--15)

The larger window bound permits a global count of order
(log X)^3. We can do better than a crude disjoint-window
cover by summing the full dispersion cost over consecutive
tuples of actual solution indices. The resulting constant
is close to, but weaker than, the existing symmetric-gap
bound [R4]. An explicit limiting model explains this
failure of the scalar use of the new determinants.

### 17.1. A finite rank-sum inequality

Let N<=U be integers with N>=max(64,max S), and take
a,b as before, k<=sqrt(N)/8. Define

$$
B=\log(U!/N!),\quad
\mathcal D_j=\sum_{i=j+1}^k(d_i-s_{k+1-i}),
\quad 1\le j<k.
\tag{17.1}
$$

All \mathcal D_j>=0: the sum of the largest k-j integer
degrees minus the sum of the smallest k-j is nonnegative,
and d_i-s_i>=0. If a sign group has m Brown indices in
the interval, then, for

$$
P=ab w_S(N)-\tfrac b2\log(U!/4)-\log4>0,
$$

we have

$$
\boxed{m\le k-1+B\sum_{j=1}^{k-1}\mathcal D_j/P.}
\tag{17.2}
$$

For m<k this is immediate. Otherwise apply (12.8) to
each of the m-k+1 consecutive k-tuples of the group.
Writing z_i=log(n_i!) for the ordered indices, the
exact dispersion term in each tuple is a sum of its
consecutive gaps with weights \mathcal D_j. Thus each
tuple requires P to be less than that weighted sum.
For each fixed j, each gap of the whole group occurs
at most once in position j of a sliding tuple. Their
total unweighted length is at most B. Summing proves
(17.2). This is a rank summation, not an assumption
that the solution indices have uniform spacing.

Using (14.4) and the same Riemann sum argument,

$$
\sum_{j=1}^{k-1}\mathcal D_j
=\sum_{i=1}^k(i-1)(d_i-s_{k+1-i})
=k^3 J(t)+O(k^2),
$$

where

$$
J(t)=\int_0^1(2u-1)f_t(u)\thinspace du
=\frac16-t^2+\frac43t^3.
\tag{17.3}
$$

The integral follows from f_t(u)=u/2+(u-2t)_+/2.

### 17.2. A global coefficient from this method

Let B_Brown(X) count all positive Brown indices through X.
For every fixed 0<t<=1/2 we obtain

$$
\boxed{
\limsup_{X\to\infty}\frac{B_{\rm Brown}(X)}{(\log X)^3}
\le
\frac{2gJ(t)}{3t(1-t)^2\mu^2}.
}
\tag{17.4}
$$

To prove this, use consecutive integer multiplicative
shells [N,U] with N=floor((1+epsilon)^j),
U=floor((1+epsilon)^{j+1})-1, for fixed epsilon>0
and j sufficiently large to give distinct starts.
Writing L=log N, we have B=(epsilon+o(1))NL,
log(U!/4)=(1+epsilon+o(1))NL. Choose
k=ceil(alpha L), b=floor(tk), a=k-b, with

$$
\alpha=(1+\epsilon)/((1-t)\mu).
$$

Then the leading margin P/(NL^2) is
t alpha [(1-t)alpha mu-(1+epsilon)/2]>0.
Substitute (17.3) in (17.2) and sum over the g groups.
The shell count is at most

$$
\left(\frac{2\epsilon(1+\epsilon)gJ(t)}
                  {t(1-t)^2\mu^2}+o(1)\right)L^2 .
$$

The additive O(k) is lower order for fixed epsilon.
Since L grows by log(1+epsilon)+o(1) per shell,
the sum of L^2 is asymptotic to
(log X)^3/(3 log(1+epsilon)); the final possibly
truncated shell has only O((log X)^2) cost and
the finite prefix O(1). Let epsilon decrease to
zero after the limsup, proving (17.4).

For the explicit rational choice t=7/16,
J(t)=89/1024 and t(1-t)^2=567/4096. Hence

$$
\limsup_{X\to\infty}\frac{B_{\rm Brown}(X)}{(\log X)^3}
\le\frac{712g}{1701\mu^2}.
\tag{17.5}
$$

For S={2,3} this is 1424/(1701 mu^2), close to but
larger than the existing symmetric-gap coefficient
pi^2/(12 mu^2) of [R4]. It is not an improvement
on that result. No improved order of growth follows.

### 17.3. Why optimizing the unweighted determinants is not enough

In fact no t in (17.4) beats the old symmetric-gap
coefficient for the same fixed S. The elementary
polynomial inequality

$$
8 J(t)-5t(1-t)^2
=\frac{4-15t+6t^2+17t^3}{3}>0,\quad0\le t\le1/2,
\tag{17.6}
$$

proves that the coefficient in (17.4) exceeds
5g/(12 mu^2), which exceeds g pi^2/(24 mu^2)
since pi^2<10. To certify the strict polynomial
inequality, let P_0(t)=4-15t+6t^2+17t^3.
At t_0=7/16, P_0=39/4096 and P_0'=3/256.
As P_0''>=12 throughout this interval,

$$
P_0(t)\ge39/4096+(3/256)(t-t_0)+6(t-t_0)^2
\ge39/4096-(3/256)^2/24>0 .
$$

No numerical optimization is used.

There is a structural explanation in the limiting
scalar model. On a bounded local interval in the
coordinate y=log(n)^2/2 near a large anchor N,
log(n_j!/n_i!)/N is y_j-y_i+o(1) uniformly,
by the mean value theorem and factorial growth.
For a hypothetical uniformly spaced array with density
rho log N in y, a selected consecutive k-tuple with
k~alpha log N has minimal possible weighted dispersion
among its k-subsets, because all \mathcal D_j>=0.
Its leading normalized inequality (12.8), retaining
only the selected fixed-prime weight, is

$$
t(1-t)\mu\le \frac{t}{2\alpha}+\frac{\alpha J(t)}{\rho}.
\tag{17.7}
$$

For arbitrary subsets of the array the right side
is no smaller. For every fixed alpha>0, the
inequality holds whenever

$$
\rho\le\frac{2J(t)}{t(1-t)^2\mu^2},
$$

by the arithmetic-geometric mean inequality applied
to the two terms on the right. Equation (17.6)
shows that the density rho=pi^2/(8 mu^2) already
satisfies every such fixed-parameter constraint,
with strict margin. This is the density corresponding
to the previous symmetric-gap leading coefficient,
whose integration in y contributes a factor 1/3.

This is only a uniform real-position model for the
leading scalar inequalities (12.8). It asserts
neither realization by integer roots nor satisfaction
of the all-prime bias and exact valuation formulas
(13.5), (15.1). In particular it does not establish
an impossibility theorem for every future use of
the determinant. It explains why improving the
global coefficient requires information beyond
unweighted fixed-prime tuple bounds and their
straightforward scalar optimization. A potential
direction is to combine the full sign-bias tail
(15.1), rather than its selected-prime truncation,
with the weighted symmetric energy method.

## 18. Continuation audit, sources and next lemma (HID.16)

### What was accomplished and what was not

The principal new results of this continuation are:

- multicolumn rank loss (12.5) with exact integer normalization
  from the nested nodes, and sign-uniform nonvanishing;
- exact local valuation (13.5) with the split Vandermonde and
  the shifted Catalan Hankel coefficient; unconditional
  nonvanishing via an aligned prime at suitable k;
- the strict local coefficient improvement (14.8) on the
  N/log N scale and the stronger near-unanimity version (15.3);
- the single-factorial small-multiplier bound (16.2), halving
  the previous elementary coefficient at subexponential caps;
- the global rank-sum comparison (17.4)--(17.7), which identifies
  a precise limitation of the scalar truncation.

The determinants in (12.1) are a standard kind of alternant;
Catalan Hankel products are classical. No priority claim over
the determinant or interpolation literature is made.
All Brocard-specific deductions here are written out.
The main inequalities do not depend on any imported conjecture.

The first remaining obstacle toward a genuinely improved global
bound is a forced contribution from **other** primes to the
clipped statistic (15.1), or an effective use of the exact
valuations (13.5) beyond the selected-prime bound.
For example, an additional uniform leading surplus of order N
on the left of (15.2) in clusters close to saturating (14.8),
or an inequality coupling the sign-bias profile to their real
positions, would be a substantive next step. Neither is proved.
It would have to retain correlations on the same tuple; the
uniform-position model of Section 17 shows why the selected
prime mass alone does not suffice for a better global leading
coefficient.

The deeper gap toward classification is unchanged: neither
a cluster obstruction nor an upper bound on small-multiplier
root counts excludes one isolated solution with multiplier one.
We do not infer an all-index exclusion from rarity, and we have
not shown that any Brown solution generates many distinct
small-multiplier roots. No effective finite classification
or improvement of the existing global cubic-logarithmic
count is claimed.

### Same-author proof audit

- The common factor G was extracted term by term using integer
  divisibility chains. The full Vandermonde cannot simply be
  cancelled globally. For r<=b the leading sparse determinant
  proves G divides the split Vandermonde, not conversely.
- The local exponent bound retains distinct reference degrees
  and their column indices. A rank loss of r without the
  distinct-degree cost would not justify (12.10).
- The exact leading term requires the r smallest sparse
  column indices, the consecutive smallest surviving reference
  degrees, and the F-constant part of all sparse corrections.
  Higher terms are divisible by the split Vandermonde even if
  they vanish, because they alternate within both classes.
- The finite truncation precision in (13.7) is increased before
  dividing; it pays for the whole split Vandermonde valuation.
  Formula (13.5) uses a strict inequality on v_p(H), with
  the clipped bound otherwise. The exponent is zero at r=b,
  where the empty Hankel determinant equals one.
- The sign-uniform real dominance uses strictly increasing
  half-integer growth exponents and a bounded inversion sum.
  For arbitrary multipliers there is no chain or separation,
  so Section 16 instead proves nonvanishing using p=2.
- The finite local criteria can anchor at a nonsolution;
  the shift to the first selected index is paid explicitly.
  The real degree sum is not the sum of integer column degrees.
- In (15.2) rounding b upward ensures delta_k<=delta, before
  summing the all-prime left side. All other limiting parameters
  and prime sets are fixed. No convergence of the entire
  infinite sign profile is assumed.
- Rank-summing consecutive tuples counts each actual gap at
  most once per gap position. It does not assume a uniform
  density of solutions. The model in Section 17.3 is separate
  from the theorem and makes no arithmetic-realization claim.
- All new deductions are AI-authored and pending independent
  mathematical review. No human or formal review has occurred
  in this continuation.

### Verified source and project comparisons

**[S4]** Johann Cigler, *Shifted Hankel determinants of Catalan
numbers and related results*, author-hosted preprint, Section 1,
equation (1.1), printed p. 1:
https://homepage.univie.ac.at/johann.cigler/preprints/cat-hank-pol.pdf .
Read the theorem formula in the extracted text and inspected the
rendered first page on 13 December 2026. Used solely for the
classical product (13.3), attributed there to Krattenthaler
Theorem 33. The local determinant coefficient and all factorial
consequences are proved here. The positivity proof is independent
of the product identity. [S1--S3] remain the previous verified
context, not new dependencies.

**[R6]** [W4.13, same-index low-height factorial-root packing](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/W-low-height-factorial-packing.md).
The preceding conversation read the proof and scope. Section 16
improves its small-cap leading coefficient by a different
determinant argument. We do not claim improvement of its
growing-cap or cross-index multiplicity results.

[R1--R4] supply the earlier signed-block and layered vector
comparisons; the new rank sum is rederived in full. The
previous symmetric coefficient is explicitly retained as
stronger globally.

### Coordination

The existing branch and complete manuscript at
fa871c2e6eab6880e4db5facc3454e9db6effc25 were checked at entry.
Live main remained 5cd33a380926705e083a3addbebe7515b05ac389.
The other branch tips initially matched the previous handoff;
open PR and issue lists were empty. Before the continuation
write, a new reservation, research/web-even-reflection-norm-descent
at c867aaaf14a3b532758b6e8e632fcaffb00a6784, and the advanced
research/web-R3.83 and research/web-gap-three-cubic-collision
tips (7f7da5540f064b128ca3bccbe30a36c39a59c541 and
414cb950b49fc63682ab9b36e44beef1b3ab296e) were inspected.
Their reflection-norm descent, mixed prefix fiber reconstruction
and two-index cubic collision topics remain distinct from this
multicolumn determinant continuation. The character-template
branch concerns individual assignments relative to fixed
prime functions and restricted-family counts, rather than
the local rank-loss and split-Vandermonde identity above.
No new branch has been created. Only this manuscript is
edited. No merge, deletion, force push, registry edit,
or mathematical experiment. The parent workspace instruction
files remain unavailable as recorded in Section 0. Final
remote tip, changed-path and trailer checks accompany delivery.


---

## 19. Final continuation: complementary bias bounds from alternant
## quotients, including integer multiplicities (HID.17--18)

**13 December 2026; GPT-6.2, commit identifier gpt-6.2-sol-web.
AI-written mathematical deductions pending independent review.**
The earlier author and review provenance is retained. This is the
final research continuation and integrator handoff for the reserved
higher-intersection direction, not a resolution of Brocard.

Sections 12--15 control the upper tail of prime-assignment bias.
The complementary question is whether nearly balanced primes must
also obey a constraint. The answer is yes: an integral quotient
of alternants produces a *lower* bound on a clipped bias statistic.
Its polynomial nature permits repeated roots, unlike the original
determinants. This gives a weighted integer-multiplicity theorem.
Section 20 further proves a robust linear-independence theorem using
the inverse square-root series and the first nonzero moment. Neither
deduction uses a conjectural input or an external computational search.

### 19.1. A polynomial quotient, with repeated rows permitted

Let F>=2 be an integer with 2|F. Take a multiset of k>=2 pairs
(R_i,x_i), 0<=i<k, satisfying

$$
1\le R_0\le\cdots\le R_{k-1}\le U,\qquad
x_i(x_i+1)=F R_i,\qquad x_i\in2\mathbb Z.
\tag{19.1}
$$

All R_i are positive integers. In particular, repeating one actual
root a positive integer number of times is permitted. The even
orientation is used to give nonvanishing at two. Write y_i=2x_i+1,
M=log F, B=log U, w_p=v_p(F)log p. For each p|F let

$$
s_{p,i}=\begin{cases}
1,&p\mid x_i,\cr-1,&p\mid x_i+1,
\end{cases}
\qquad z_p=\sum_{i=0}^{k-1}s_{p,i},
\quad r_p=(k-|z_p|)/2.
\tag{19.2}
$$

The sums include multiplicities. Let h=floor(k/2),
epsilon=k-2h in {0,1}, and choose 1<=j<=h. Define

$$
a=h+\epsilon+j,\quad b=h-j,\quad
s=a-b=2j+\epsilon,\quad J=j(j+\epsilon),\quad
D=2J-j=s(s-1)/2.
\tag{19.3}
$$

We allow b=0 here. Let a_0=h+epsilon,b_0=h be the balanced
column counts. Let e_0<...<e_{k-1} be the increasing list of

$$
0,2,\ldots,2a-2,\qquad 1,3,\ldots,2b-1
$$

with the odd list empty if b=0. Then e_i-i=(i-2b)_+ and
sum(e_i-i)=D.

Define the following symmetric polynomial in k indeterminates:

$$
\mathscr S_j(Y)=
\frac{\det(Y_i^{e_\ell}) _ {0\le i,\ell<k}}
     {\prod_{i<\ell}(Y_\ell-Y_i)} .
\tag{19.4}
$$

This is a polynomial quotient, not a ratio defined only for
distinct numerical Y_i. Indeed the numerator is alternating,
so each of the distinct monic linear prime factors
Y_l-Y_i divides it in the integer polynomial ring. Their
product divides it there. The resulting integer polynomial
is symmetric and homogeneous of degree D. It is the
staircase Schur polynomial with shape (s-1,s-2,...,1);
we do not need a tableau formula or assume new properties
of Schur polynomials.

Put

$$
T_j=2^{-D}\mathscr S_j(y_0,\ldots,y_{k-1}).
\tag{19.5}
$$

The theorem below proves this is an integer, including when
some or all of the y_i coincide.

### 19.2. Formal factorization and prime valuations

For p|F let E_{0,p}=(h-r_p)(h+epsilon-r_p).
The following claims hold:

$$
\begin{aligned}
&T_j\in\mathbb Z,\\
&v_p(T_j)\ge (J-E_{0,p}) _ +v_p(F)\quad(p\mid F).
\end{aligned}
\tag{19.6}
$$

The valuation inequality for T_j=0 means divisibility by the
specified power. Moreover, whenever r_p<=b and
v_p(H_{b-r_p,s})<v_p(F),

$$
v_p(T_j)=v_p(H_{b-r_p,s}).
\tag{19.7}
$$

In particular, if

$$
v_2(F)>v_2(H_{b,s}),
\tag{19.8}
$$

then T_j is nonzero. The H notation and classical product
identity are those of (13.2)--(13.3); H_{0,s}=1.

**Proof.** First work in the ring
Z[R_0,...,R_{k-1}][[Z]], with the R_i independent
indeterminates and Z a formal parameter. Fix any two sign
classes of sizes k-r and r, and set x_i(Z) equal to
phi(Z R_i) or -1-phi(Z R_i) according to its class. Let
y_i(Z)=2x_i(Z)+1, so y_i(Z)^2=1+4ZR_i. These are integral
formal series with the indicated constant terms.

Denote the formal determinants of (12.1) by D_{a,b}(Z)
and D_{a_0,b_0}(Z), and let V_split be the product of the
two within-class Vandermondes in the indeterminates R_i.
The column operations of Section 13 give an identity
over this ring:

$$
\mathscr S_j(y(Z))D_{a_0,b_0}(Z)
       =\pm 2^D Z^J D_{a,b}(Z).
\tag{19.9}
$$

For clarity, replacing x columns by y columns multiplies
D_{a,b} by 2^b. Multiplying each column R_i^l by (4Z)^l
and changing from (y_i^2-1)^l to y_i^{2l} by triangular
operations produces the indicated alternant. The sum of
the integer column degrees differs from that of the
balanced case by J, and the number of root columns is
smaller by j. Thus the factor in (19.9) is
(4Z)^J/2^j=2^D Z^J. The balanced alternant is the
ordinary Vandermonde in y; (19.4) supplies its exact
polynomial quotient. One may first establish the identity
after inverting Z and 2; after multiplication it is an
identity in the original integral domain.

The proof of (13.7) by column expansion establishes
coefficientwise formal identities, not merely evaluated
congruences. To restate the needed part, every coefficient
of D_{a,b}(Z) is alternating separately within the two
classes and hence divisible by V_split. If r<=b, the
minimum exponent of Z is E=(a-r)(b-r)=E_0-J, and the
coefficient there after division by V_split is
plus or minus H_{b-r,s}. For r>b it suffices that the
power series D_{a,b}(Z)/V_split is integral. For b=0
the polynomial determinant is the ordinary Vandermonde
in all R_i: the same statements hold with r=0 or r>0
respectively. In the balanced determinant r<=b_0 always,
the exponent is E_0=(a_0-r)(b_0-r), and the leading
coefficient after division by V_split is plus or minus
H_{b_0-r,epsilon}=1. Thus

$$
D_{a_0,b_0}(Z)=V_{\rm split} Z^{E_0} U_0(Z),
\qquad U_0(0)=\pm1.
$$

Here U_0 is a unit over the same integer formal-series
ring. Divide (19.9) by the nonzero *formal* polynomial
V_split and by the indicated powers of Z. When r<=b,
the Z exponents cancel and the leading coefficient of
2^{-D} S_j(y(Z)) is plus or minus H_{b-r,s}.
When r>b, a nonnegative power Z^{J-E_0} remains.
Equivalently there is an integer formal series U_1 with

$$
\mathscr S_j(y(Z))
=2^D Z^{(J-E_0) _ +}U_1(Z),
\quad
U_1(0)=\pm H_{b-r,s}\quad\text{if }r\le b.
\tag{19.10}
$$

Now specialize the R_i to the actual integer multipliers,
possibly equal, and for each prime p|F choose the classes
as in (19.2). Substitute Z=F in the p-adic sense.
This is justified by truncating to arbitrary finite
precision before substitution, since p|F and all
coefficients are integers. The local Catalan inversion
of Section 2 identifies the specialized formal root
series with the actual signed x_i at every precision.
In particular all polynomial identities in (19.10)
remain valid under specialization. This order of
operations matters: evaluating V_split first and
dividing a zero determinant would be invalid.

At p=2 all x_i are even, so r_2=0<=b and the expression
S_j(y) is divisible by 2^D. Hence T_j is an ordinary
integer, not merely a p-adic quotient. At all p|F,
(19.10) then gives (19.6). If r<=b and the leading
Hankel integer has p-valuation less than v_p(F), the
positive-degree terms cannot cancel its first nonzero
p-adic digit; this proves (19.7) and (19.8). QED.

From the product formula (13.3), every numerator
contributing to H_{b,s} is at most 2k (the empty product
causes no issue). The number of factors is at most s^2.
Consequently

$$
v_2(H_{b,s})\log2\le s^2\log(2k).
\tag{19.11}
$$

This bound depends quadratically on the *imbalance* s,
not on the number of repeated rows k. It is useful
even when there are many more copies than distinct roots.

### 19.3. A height bound that also works with repeated roots

Put

$$
C_{k,j}(F)=D\log k+\log((s-1)!)+
                     \tfrac D2\log(1+1/(4F)).
\tag{19.12}
$$

We claim that, whenever T_j is nonzero,

$$
\log|T_j|\le
\tfrac D2 M+
\tfrac12\sum_{i=0}^{k-1}(i-2b) _ +\log R_i+C_{k,j}(F).
\tag{19.13}
$$

Here no separation of the multipliers and no bound of
the form k<=sqrt(N)/8 are required.

To prove this without importing a Schur coefficient bound,
use divided differences on the numerator of (19.4) with
distinct indeterminates. Replacing row i by the divided
difference on Y_0,...,Y_i divides the determinant by the
Vandermonde: the transformation is lower triangular, with
diagonal entry 1/prod_{l<i}(Y_i-Y_l). The divided difference
of X^e at i+1 nodes is the complete homogeneous symmetric
polynomial h_{e-i}(Y_0,...,Y_i), interpreted as zero for
e-i<0 and one for e-i=0. This follows, for example, by the
usual divided-difference recursion and
h_d(A,u)-h_d(A,v)=(u-v)h_{d-1}(A,u,v), an identity obtained
by grouping the monomials in u and v. Thus the quotient
(19.4) is the determinant of these polynomial entries
with e=e_l. It is a polynomial identity and remains
valid at repeated numerical nodes.

The first 2b+1 columns, whose exponents are 0 through 2b,
form a unit upper triangular block and are zero below
it. Expand the remaining (s-1)-square determinant.
Write Y_i'=|y_i|, which is nondecreasing and at least one.
Every nonzero term is a product of complete homogeneous
polynomials of total degree D. A degree-q such polynomial
in at most k variables has at most k^q monomials (one may
map each weakly ordered tuple of q variables into the set
of all ordered tuples). Its absolute value on the first
i+1 nodes is at most k^q(Y_i')^q. By rearrangement of the
increasing exponents and the increasing log Y_i', each
product is bounded by

$$
k^D\prod_i (Y_i')^{e_i-i}.
$$

There are at most (s-1)! terms. Finally
Y_i'=sqrt(1+4FR_i)<=2 sqrt(FR_i) sqrt(1+1/(4F)).
Division by 2^D proves (19.13). The inequality is also
a valid size bound when T_j=0, before taking logarithms.

### 19.4. Complementary clipped-bias theorem

Assume (19.8). Summing (19.6) over p|F and using
sum w_p=M gives

$$
J M-\sum_{p\mid F}w_p\min(J,E_{0,p})
\le\log|T_j|.
$$

Since 4E_{0,p}=z_p^2-epsilon^2,
4J=s^2-epsilon^2 and epsilon^2=epsilon, (19.13) yields
the following exact finite inequality:

$$
\boxed{
\sum_{p\mid F}w_p\min(s^2,z_p^2)
\ge s M
 -2\sum_{i=0}^{k-1}(i-2b) _ +\log R_i
 -4 C_{k,j}(F).
}
\tag{19.14}
$$

The terms on the left are a *lower* clipped tail, in
contrast to the upper clipped tail (15.1). The parity
correction cancels exactly, for both odd and even k.
No independence, probability law or prime distribution
assumption is made.

For any selected prime set S, let W_S=sum_{p|F,p in S} w_p.
We may bound its contribution to the clipped sum by s^2 W_S.
Since the remaining sum without clipping is at least
its clipped value and sum (i-2b)_+=D, we obtain

$$
\boxed{
\sum_{\substack{p\mid F\cr p\notin S}}w_p z_p^2
\ge s M-s^2 W_S-s(s-1) B-4 C_{k,j}(F).
}
\tag{19.15}
$$

Alignment on S is not required for this inequality.
For multiplicities m_i on distinct actual roots, its
left side is exactly the squared norm of the weighted
sum of the unselected prime-sign rows at the common
modulus F. Thus the bound controls genuine integer row
weights, including repeated roots. It is not valid to
apply it to a real-weight vector merely by replacing
the integer k by its total real weight.

### 19.5. Asymptotic weighted surplus

Consider factorial anchors F=N!/4, multipliers bounded
by U_N with limsup log U_N/N<=c<infinity, and a fixed
finite selected prime set S with

$$
\mu=\sum_{p\in S}\frac{\log p}{p-1}.
$$

Take even signed roots with integer multiplicities and
total k=k(N). Suppose liminf k/log N>=alpha>0 and
log k=o(N). For any fixed 0<sigma<alpha choose the
integer s of the same parity as k with s~sigma log N,
2+epsilon<=s<=k, so that j=(s-epsilon)/2.
For large N the Hankel condition (19.8) follows if
s^2 log(2k)=o(N). We state this latter condition
explicitly; log k=o(N) alone is not sufficient for
(19.8). For example k=O(log N), or even
log k=o(N/(log N)^2), suffices.

Under this condition, M=N log N+O(N),
W_S=mu N+O_S(log N), and C_{k,j}=o(N(log N)^2).
It follows from (19.15) that

$$
\boxed{
\liminf_{N\to\infty}
\frac{\sum_{p\mid F,\ p\notin S}w_p z_p^2}
     {N(\log N)^2}
\ge \sigma-(\mu+c)\sigma^2.
}
\tag{19.16}
$$

For every alpha>0 this is strictly positive for
sufficiently small positive sigma. If mu+c>0 and
alpha>=1/(2(mu+c)), taking the supremum over sigma
gives 1/(4(mu+c)). If alpha is smaller, the supremum
is alpha-(mu+c)alpha^2, by increasing sigma to alpha.
For mu+c=0 the supremum is alpha.

For an unweighted cluster with k/log N->alpha,
(19.16) forces an order-N contribution from primes
outside S to the normalized quadratic bias mass
sum w_p (z_p/k)^2. For weighted copies the bound is
on the unnormalized integer-weight sum; it is not
scale invariant. This precisely addresses one of
the missing surplus mechanisms identified in
Section 18, but it does not yet give that surplus
for arbitrary real tapers in the global proof.

For comparison with prior results, at b=0 the Schur
quotient is, up to sign, prod_{i<l}(y_i+y_l):
the even-exponent alternant factors as the ordinary
Vandermonde times this product. Hence the endpoint
s=k has a simple pair-product interpretation. The
intermediate staircases are the useful clipped
interpolation between balanced and fully even
alternants. Do not count (19.14) and (15.1) as
independent height budgets: their quotient identity
(19.9) relates the two determinant heights.

## 20. First nonzero moments and erasure-robust rank (HID.19--20)

This separate consequence of the Catalan model gives a
strong nonconcentration result for the entire sign matrix.
It does not require the sign-uniform real dominance of
Section 12 or the Hankel nonvanishing criterion of
Section 19.

### 20.1. A support bound for every integer relation

Let F>=2, and take distinct positive integer multipliers
R_1,...,R_k<=U with integers x_i satisfying
x_i(x_i+1)=FR_i. Either signed orientation is allowed
independently. Define y_i=2x_i+1 and s_{p,i} as before.
For any nonzero integer coefficient vector c=(c_i), let
l=number of nonzero coefficients, L_c=sum |c_i|, and

$$
Q_c=\prod_{\substack{p\mid F\cr\sum_i c_i s_{p,i}=0}}
                           p^{v_p(F)}.
$$

The following finite support bound holds:

$$
\boxed{
\log Q_c\le
\tfrac12\log F+(l-\tfrac12)\log U+
(l-1)\log4+\log(3L_c).
}
\tag{20.1}
$$

In other words the signs of the roots cannot satisfy
a small-coefficient integer relation on arbitrarily
large factorial prime-power mass.

**Proof.** Define the signed power moments

$$
M_d(c)=\sum_i c_i y_i R_i^d.
$$

Since the R_i of the l nonzero coefficients are
distinct and all y_i are nonzero, the ordinary
l-square Vandermonde in these R_i is invertible
over Q. Thus at least one M_d(c) is nonzero for
0<=d<=l-1. Let d be the *first* such exponent.

The inverse square-root series has integral
coefficients:

$$
B_d(T)=\sum_{u=0}^d (-1)^u\binom{2u}{u}T^u,
\qquad
(1+4T)^{-1/2}=\sum_{u\ge0}(-1)^u\binom{2u}{u}T^u.
$$

The latter formal identity follows by the binomial
series; it can also be checked by differentiating
the series and comparing constant terms. Since
1+2 phi(T)=(1+4T)^{1/2}, their formal product is one.
The local inversion of Section 2 consequently gives,
for every p|F with e=v_p(F),

$$
y_i B_d(FR_i)\equiv s_{p,i}
                   \pmod {p^{(d+1)e}}.
\tag{20.2}
$$

This includes p=2: the signed expansion of x_i
itself fixes the branch, so there is no division
by two or ambiguous square-root lifting step.

For any prime in Q_c the weighted sum of (20.2)
is zero. By the choice of d all lower real moments
vanish *exactly*, not just modulo p. Hence

$$
Q_c^{d+1}\mid
 (-1)^d\binom{2d}{d} F^d M_d(c).
\tag{20.3}
$$

The crucial cancellation is that Q_c is a product
of full prime-power blocks. At each of its primes
the valuation of F^d is precisely d times the
valuation of Q_c. Therefore

$$
Q_c\mid \binom{2d}{d}M_d(c).
\tag{20.4}
$$

It would be weaker to compare (20.3) directly with
real height, paying a spurious factor d+1 on the
omitted prime mass. No cancellation of a nonintegral
factor is made in (20.4).

The integer on the right is nonzero. Its absolute
value is at most
4^d L_c sqrt(1+4FU) U^d
<=3 L_c 4^d sqrt F U^{d+1/2}.
Comparing with Q_c and using d<=l-1 proves (20.1).
More precisely one may keep the actual first
nonzero moment d in the bound. QED.

### 20.2. Sign patterns cannot concentrate in a proper subspace

For p|F consider the column pattern

$$
v_p=(s_{p,1},\ldots,s_{p,k})\in\lbrace1,-1\rbrace^k,
\qquad w_p=v_p(F)\log p .
$$

In this displayed definition the same letter v is
traditionally used for the p-adic valuation; the
vector v_p is a column, whereas v_p(F) in w_p
denotes the integer valuation. To avoid any ambiguity
in the remainder of this section write the column
as u_p instead.

For every proper real linear subspace L of R^k,

$$
\boxed{
\sum_{\substack{p\mid F\cr u_p\in L}}w_p
\le
\tfrac12\log F+(k-\tfrac12)\log U+
(k-1)\log4+\log(3k^{(k+1)/2}).
}
\tag{20.5}
$$

**Proof.** Let P be the primes whose columns lie in L.
Their sign-column matrix has rank r<k over R, hence
the same rank over Q, since its entries are integers.
If r=0, there are no such nonzero columns, so the
claim is immediate. Otherwise select r linearly
independent columns and r row coordinates with
a nonsingular r-square minor. Add one further row
coordinate. The resulting (r+1)-square-row,
r-column matrix has a nonzero integral left-kernel
vector given by its signed r-minors. Extend it by
zeros to all k rows. It is orthogonal to the r
basis columns, hence to every column of P.
Hadamard's inequality for sign entries gives
each coefficient absolute value at most r^{r/2}.
Thus its support has size at most r+1<=k and
its l1 norm is at most (r+1)r^{r/2}<=k^{(k+1)/2}.
Apply (20.1) to this nonzero vector. The primes
of P are included in Q_c, which proves (20.5).

In fact the stronger r-dependent bound with k
replaced by r+1 holds for any collection of sign
columns of rank r<k. This observation uses only
the rank of the collection, not rationality of
the ambient real subspace L.

**Equivalent erasure statement.** For any set
P of retained prime columns, let

$$
W=\log F-\sum_{p\in P}w_p .
$$

If

$$
\boxed{
W+(k-\tfrac12)\log U+(k-1)\log4+
                  \log(3k^{(k+1)/2})<\tfrac12\log F,
}
\tag{20.6}
$$

then the sign matrix restricted to P has full row
rank k. Its k row vectors are linearly independent
over R (and over Q). The condition on W is a
logarithmic mass condition, not a fraction of the
number of primes. It permits removal of any
specified columns, including the most heavily
weighted ones. In particular the weighted Euclidean
Gram matrix on the retained primes is positive
definite. No uniform lower bound on its smallest
eigenvalue at the global counting scale follows
from rank alone.

### 20.3. Factorial applications

Let F=n!/4 and U=U(n) with log U=o(n). Take all
positive integer roots m>1 of m^2-1=R n! with
R<=U, and orient x=(m-1)/2 or -(m+1)/2 as desired.
Distinct positive m give distinct multipliers R.
By Section 16 their number k is O(log n), with
limsup k/log n<=1/(2 log2). If k=0 the rank
claim is vacuous; if k=1 every nonempty column
set gives full rank. For all k>=2 the right side
of (20.5) is

$$
(\tfrac12+o(1))\log F
$$

uniformly in the choice of subspace and the
retained prime columns. Indeed k log U=o(n log n)
and log(3k^{(k+1)/2})=O(log n log log n).
This proves the following unconditional theorem:

**Any proper linear subspace of the sign-column
space of all these low-height roots contains at most
(1/2+o(1)) of the factorial's total logarithmic
prime-power mass. In particular, for any fixed
eta>0, retaining any set of primes of mass at
least (1/2+eta) log F preserves full row rank for
all sufficiently large n.**

Equivalently, every rank-deficient set of prime
columns must omit at least (1/2-o(1)) of the
factorial mass. This is far stronger than merely
requiring that the roots have different sign
patterns. It applies without restricting the
number of erased primes or specifying their
identities. In particular all fixed finite prime
sets may be erased.

For Brown clusters at n_i in [N,N+H], use the
common anchor F=N!/4 (not necessarily a Brown
index) and R_i=n_i!/N!. For H=O(N/log N), the
previous local theorem gives k=O(log N) by
covering the interval with a bounded number of
shorter windows in the useful range of (14.8).
If H=o(N/log N), log U=o(N) and the entire
erasure theorem holds for all the cluster's
rows. More generally for limsup H log N/N<=c,
limsup k/log N<=alpha, and every fixed eta>0,
the same full-rank conclusion holds if the
retained mass is at least
(1/2+alpha c+eta)log F (when this requirement
is at most the available total mass).
This follows directly from (20.6) and
log U<=H log(N+H). The bound can alternatively
be applied to selected smaller tuples.

A consequence for arbitrary nonnegative real
weights on a sufficiently short cluster is
that a nonzero weighted sum of the sign rows
cannot vanish identically on the retained
primes. In particular deleting any fixed set
of selected primes still leaves no exact
balancing relation, even with signed real
coefficients. This strengthens the exact
positive-balancing obstruction suggested
by (19.15). It is a rank result, not a
quantitative lower bound on the norm of
such a real-weight combination.

## 21. Global counting: what the final continuation does and does not
## establish (HID.21)

The new lower-tail theorem is an actual arithmetic
constraint beyond the fixed-prime scalar use of Section 17.
It forces positive unselected-prime quadratic mass for
integer multiplicities, and the moment theorem excludes
exact cancellation on a majority of factorial mass.
However, a proof of a strictly better *leading global
coefficient* is still missing.

Here is a precise description of the remaining gap.
Use the normalized, layered vectors and the log-squared
coordinate y(n)=(log n)^2/2 of [R4], Section 3. Let S
be the fixed selected prime set for an aligned class,
mu=sum_{p in S}log p/(p-1), and let V_i and P_i
denote respectively the full normalized row and its
S-projection. At a large real anchor t write
L_t=sqrt(2t) and use the nonnegative cosine taper

$$
f_i(t)=
\begin{cases}
\cos(\pi(y(n_i)-t)/(2\mu)),&|y(n_i)-t|\le\mu,\\
0,&\text{otherwise}.
\end{cases}
$$

The earlier symmetric proof uses orthogonal projection
and the pair ceiling to bound the kernel
mu-|y(n_i)-y(n_j)| with a diagonal of size L_t+O_S(1).
If one could prove, for some fixed eta>0, the additional
uniform estimate

$$
\left\Vert\sum_i f_i(t)(V_i-P_i)\right\Vert^2
     \ge \eta L_t \sum_i f_i(t)^2
\tag{21.1}
$$

on sufficiently large anchors, then the same proof
for these particular taper weights would replace the
diagonal L_t+O(1) by (1-eta)L_t+O(1). The integration
in [R4, Section 2] needs the inequality only for
these chosen weights, so it would give the improved
coefficient (1-eta)g pi^2/(24 mu^2). A suitably
integrated version of (21.1) would also suffice.

This is a sufficient target, not an established
lemma or an assertion that the pointwise form
must be true. Integer multiplicities in (19.15)
cannot be substituted for arbitrary f_i(t) without
controlling their rounding error in the sign-vector
norm. The surplus (19.16) is of order N(log N)^2
for *unnormalized integer weights*. It does not
increase quadratically if all those weights are
multiplied by a large integer and s is optimized
at order log N. Dividing a rounded multiple of
a cosine taper by its rounding scale therefore
weakens this surplus; a rounding error of
comparable or larger order may remain. Exact
rank from (20.6) does not supply a uniform spectral
gap either. These two routes cannot be combined
by simply asserting that a positive norm is a
fixed positive fraction of the diagonal.

There is also a useful accounting check: for
distinct roots the quotient identity (19.9) links
the upper clipped statistic (15.1) to the
complementary lower one (19.14). Using the same
height budget twice, or optimizing two exponents
as though their alternants were unrelated, could
produce a spurious improvement. The previous
scalar obstruction in Section 17.3 remains valid
for its stated truncated model.

The best global unrestricted result recorded on
main, pi^2/(12(log2+log3/2)^2) times (log X)^3
plus its stated remainder, is therefore **not
superseded by this manuscript**. The local and
single-modulus leading coefficient improvements
in Sections 14 and 16 stand separately.

## 22. Final review and integrator handoff

### Results suitable for independent mathematical review

The completed manuscript concerns unconditional
higher intersections, multicolumn determinant
divisibility, exact local Catalan coefficients,
and quantitative restrictions on clusters of
Brown indices and low-height factorial roots.
The following table provides an integration map.
All labels are local; no shared claim identifier
has been allocated or promoted by this branch.

| Manuscript sections | Result | Significance and limitations |
|---|---|---|
| 1--8 (HID.1--7) | Individual and complementary prime-block intersection inequalities, explicit cluster criteria | First higher-order determinant stage; no isolated-index obstruction |
| 8.1 and 9--11 (HID.7--8) | Exact dyadic valuation of one-column determinants, factorial divisor refinement and limits | Extra finite precision; no improved asymptotic global count |
| 12 (HID.9) | Multicolumn rank loss, integer nested-node normalization, sign-uniform nonvanishing | Divisibility exponent (a-r)(b-r); dispersion-dependent real height |
| 13 (HID.10) | Split Vandermonde and shifted Catalan Hankel valuation | Exact under the explicit p-valuation hypothesis; general lower bound otherwise |
| 14--15 (HID.11--12) | Optimized cluster bound on N/log N scale and upper clipped sign-bias inequality | Strict local improvement over actual-gap pairwise scalar packing |
| 16 (HID.13) | Small-multiplier root count at one factorial modulus | Halves the previous elementary leading coefficient for log U=o(n) |
| 17--18 (HID.14--16) | Global rank-sum calculation and its scalar barrier | Does not beat the existing symmetric-gap coefficient |
| 19 (HID.17--18) | Integral staircase alternant quotient; complementary clipped bias; repeated-root and integer-multiplicity surplus | New lower-tail information, nonvanishing via the aligned dyadic prime; no automatic real-weight transfer |
| 20 (HID.19--20) | First-nonzero-moment support bound and erasure-robust full rank | For subexponential caps, any retained mass strictly above one half preserves full row rank |
| 21 (HID.21) | Explicit sufficient spectral surplus target for better global counting | Unproved (21.1), not a theorem of global improvement |

The most direct quantitative advances are (14.8),
(16.2), (19.14)--(19.16), and (20.1)--(20.6).
For the integrator, the structural novelty of the
final continuation is the **formal quotient before
specialization** in Section 19 and the **cancellation
of the common factorial powers after identifying the
first nonzero real moment** in Section 20. The
underlying alternants, Vandermondes, Catalan series,
and shifted Hankel determinant product are classical.
No literature-priority claim is made.

### Same-author audit of the final continuation

1. Section 19 permits repeated numerical roots only
   after factoring formal Vandermondes in independent
   variables. The divided-difference polynomial
   identity likewise extends before specialization.
   No 0/0 ratio at repeated roots is used.
2. The balanced exponent E_0 and difference J
   obey E=(E_0-J) exactly when r<=b; otherwise
   the formal quotient has a nonnegative remaining
   exponent J-E_0. The proof includes b=0 and both
   parities of k. In the lower-tail formula the
   epsilon correction cancels since epsilon^2=epsilon.
3. T_j=2^{-D} S_j(y) is an integer because the
   dyadic formal identity is established before
   applying the height estimate. Dyadic alignment
   supplies nonvanishing only under (19.8), and
   the asymptotic form explicitly imposes
   s^2 log(2k)=o(N). No assumption of real
   separation for repeated multipliers is made.
4. The bound (19.13) uses the degree of the
   Schur quotient, not the degree of the original
   alternant. The triangular divided-difference
   block has size 2b+1, leaving s-1 columns.
5. The moment argument requires distinct multipliers,
   unlike the weighted quotient argument. Its
   Vandermonde ensures a first nonzero moment
   among the l supported rows. Formula (20.4)
   cancels exactly d copies of the selected full
   prime-power blocks, not the entire F at every
   prime or an uncontrolled partial power.
6. The rank argument takes a kernel vector of a
   finite integer matrix of signs, using r independent
   columns and r+1 rows. It does not assume that
   an arbitrary real hyperplane has a small
   integer normal. The integer normal is constructed
   for the columns actually lying in it. The
   cofactor bound holds uniformly over all choices
   of retained primes.
7. Erasure robustness is measured in logarithmic
   prime-power mass, not the count of primes.
   Full rank excludes exact dependencies but
   does not prove the quantitative real-weight
   estimate (21.1).
8. The single-root obstruction remains: none of
   these statements forces a root with R=1 to
   generate a second distinct low-height root,
   much less a sufficiently large forbidden
   collection. The b=0 quotient at repeated
   copies of a single root does not supply such
   a contradiction. The results do not exclude
   any new individual Brown index.

The final continuation received a same-author
symbolic audit, not a new independent referee
report. All its mathematical deductions remain
**AI results pending independent review**. Earlier
independent AI reviews apply only to their
recorded portions. No new source or computation
was needed: the classical Hankel product is the
previously verified [S4, (1.1)], and [R4] provides
the symmetric-taper comparison. All other final
deductions are proved here.

### First remaining gap and next research lemma

For the determinant/counting direction, (21.1)
or an integrated substitute is the next specific
lemma. A proof would require a scale-uniform
weighted surplus, not just an integer-multiplicity
surplus, full rank, or a qualitative separating
direction. The strongest obstruction to
classification is still the isolated-index
problem: one must show that a single Brown
solution forces additional arithmetic relations
that contradict the factorial height at that
index. No such lemma is proved here, and no
finite classification or unconditional finiteness
claim is made.

This final handoff terminates the reserved
research direction in the present conversation.
An integrator may review and register the
proved statements independently; this branch
does not request merging or promotion of
the open targets. No edits have been made to
main, shared registries, other reservations,
or proof code.

### Final coordination

At entry and before the final write, live
main remained 5cd33a380926705e083a3addbebe7515b05ac389.
The reserved branch was at ebf1bb0669277ba059c82edd238d4582256cf71a.
All listed remote branch tips at the final
pre-write check agreed with the previous
verified handoff, including the completed
mixed-prefix and distance-three manuscripts
and the separate even-reflection reservation.
Open PR and issue lists remained empty.
No competing scope was found. Section 20
uses the sign matrix of simultaneous factorial
roots, not the Wilson squareclass/power-rank
model or the per-index character-template
distance question of the other reservations.

Only docs/research/web-higher-intersection-determinants.md
is changed on this branch. No new branch, merge,
force push, deletion, research code, Lean, numerical
experiment, enumeration, or counterexample search.
The two external workspace instruction files remain
unavailable as already recorded in Section 0.
A final remote verification of the tip, changed
paths, trailers, and reservation list accompanies
delivery.
