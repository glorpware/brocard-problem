# Brown counting closeout: optimal scalar windows and a packing-only barrier

**DRAFT — independent mathematical review and pinned Lean build pending.**
This is the final written research pass on research/chatgpt-brown-packing-20261210,
starting at the verified parent 8fd75043e968cec1a9997d425253ea92f82d19dd. No new derived or formalized
claim is asserted; the previously registered C6.1–C6.9 remain unchanged.
The two new theorems below are unconditional proof candidates, with complete
written derivations and a separate exact finite diagnostic. No human review
or publication priority is claimed.

Let B(X) count positive integers n <= X with n!+1 an integer square. All logs
are natural. Put c = log 2 + (log 3)/2. The principal conclusions are

$$
\boxed{B(X)\le \frac{\pi^2}{12c^2}(\log X)^3
            +O((1+\log X)^2)}
\tag{1}
$$

and an intrinsic barrier for the relaxed, pairwise layered sign model:

$$
B_{\rm model}(X)\gg\frac{(\log X)^3}{\sqrt{\log\log X}}
 \quad(X\text{ sufficiently large}).
\tag{2}
$$

The coefficient in (1) is 0.5327927838355025..., compared with the
earlier independently AI-reviewed 1.7274622558178987... (C6.4) and the
rectangular-window draft 0.5758207519392995.... The new coefficient is
smaller than the rectangular one by the factor 3*pi^2/32, about 7.47%.
The exponent is unchanged. Equation (2) is an existence theorem about
abstract sign rows, NOT a lower bound for B(X) or a counterexample to
Brocard's conjecture.

## 1. Exact variational problem

Fix a real c>0. For a nonnegative measurable f in L1 and L2 on R,
not zero and with finite first moment, define

$$
R_f(z)=\int_{\mathbb R} f(t)f(t+z)\thinspace dt,\quad
 L_f(z)=(c-|z|)R_f(z),\quad
 Q_c(f)=\int L_f(z)\thinspace dz.
$$

We prove the sharp bound

$$
\boxed{\sup_f Q_c(f)/\Vert f\Vert_2^2 = \lambda_c:=8c^2/\pi^2.}
\tag{3}
$$

Even if the additional requirement that L_f be positive definite is imposed,
the supremum remains the same. The upper bound is over all nonnegative
functions in the stated class, not just functions of a preselected width.

Write M = integral f > 0 and F(t)=integral_{-infinity}^t f.
The layer-cake identity |x-y| = integral 1_{min(x,y)<t<max(x,y)} dt
and Tonelli give

$$
Q_c(f)=cM^2-2\int_{\mathbb R}F(t)(M-F(t))\thinspace dt .
$$

For lambda>0, completing a square pointwise and integrating yields

$$
\lambda\int f^2+2\int F(M-F)
 \ge2\sqrt{2\lambda}\int f\sqrt{F(M-F)}
 =2\sqrt{2\lambda}\int_0^M\sqrt{y(M-y)}\thinspace dy
 =\frac{\pi\sqrt{2\lambda}}4 M^2 .
\tag{4}
$$

The substitution follows by applying the chain rule to the absolutely
continuous F and an antiderivative of the continuous square-root function,
then taking the endpoints to infinity. The last integral is the area
of a semicircle of radius M/2. All quantities are finite by the moment
hypothesis; if the distance integral is infinite, the objective is minus
infinity and cannot improve the supremum.

Set lambda=lambda_c. The last expression in (4) equals cM^2, so
Q_c(f)<=lambda_c ||f||_2^2. Equality holds for

$$
f_c(t)=\begin{cases}
 \cos(\pi t/(2c)),& |t|\le c,\\
 0,& |t|>c.
 \end{cases}
$$

Indeed M=4c/pi, ||f_c||_2^2=c, and on the support
$F(t)=\tfrac M2(1+\sin(\pi t/(2c)))$. It follows that
$\sqrt{\lambda_c} f_c=\sqrt{2F(M-F)}$ everywhere except irrelevant
endpoints, and both sides vanish off the support. Thus

$$
R_{f_c}(0)=c,\qquad A_c:=\int L_{f_c}=8c^3/\pi^2>0.
\tag{5}
$$

The equality cases in (3) are precisely positive rescalings and translations
of f_c, up to almost-everywhere equality: equality in (4) forces
$F'=\sqrt{2/\lambda_c}\sqrt{F(M-F)}$ almost everywhere.
On the open interval where 0<F<M, differentiate
arcsin(2F/M-1), obtaining the positive constant pi/(2c).
The endpoint limits are -pi/2 and pi/2, so the interval has length 2c
and F is the sine just displayed, with its midpoint translated. Outside
it F is 0 or M. This chain-rule argument can first be applied on closed
subintervals bounded away from 0 and M.

### Positivity without Fourier analysis

The maximizing kernel is not pointwise nonnegative. It is positive
definite by a simpler structural identity. In fact for ANY real bounded
function f supported on [-c,c], set
$\sigma_b(t)=1$ if t>=b and -1 otherwise, and
$\phi_b(t)=f(t)\sigma_b(t)$, for b in [-c,c]. For x,y in [-c,c],

$$
\tfrac12\int_{-c}^c\sigma_b(x)\sigma_b(y)\thinspace db=c-|x-y|.
\tag{6}
$$

The cut b falls between x and y over a length |x-y| and outside over
the complementary length. Multiplying by the two copies of f makes
the identity applicable also when either point is outside the support.
For finite compactly supported real signed measures nu, define
$\mathcal E(\nu,\eta)=\iint L_f(s-t)\thinspace d\nu(s)d\eta(t)$.
Fubini and (6) give the exact representation

$$
\mathcal E(\nu,\nu)
 =\tfrac12\int_{-c}^c\int_{\mathbb R}
    \left(\int \phi_b(s-a)\thinspace d\nu(s)\right)^2 da\thinspace db\ge0.
\tag{7}
$$

All integrands are bounded, supported in a bounded shift interval for
compact nu, and measurable. This proves positivity for atomic, continuous
and signed mixed measures directly. For the actual Gram application f
must additionally be nonnegative; negative window weights do not preserve
the off-diagonal upper bounds. L_f is supported in [-2c,2c] and continuous
for the cosine (indeed R_f is continuous by L2 translation continuity).
The argument requires neither a sign condition on L_f nor Fourier inversion.
By (3) and (7), f_c attains the optimum even among windows required to
produce a positive-definite kernel.

## 2. Transfer to actual Brown indices

The preceding variable-modulus note gives the signed root construction.
For clarity we reconstruct its arithmetic:
$T_i=i!/4,\ M_i=\log T_i$, and for a Brown index i>=4 take the unique
even root x_i from the pair a_i, -a_i-1 with a_i=(m_i-1)/2.
Each full prime power $q_p=p^{v_p(T_i)}$ divides exactly one of
x_i, x_i+1. Use sign s_i(p)=+1 in the first case, -1 otherwise.
The sign at 2 is +1. Embed the row in prime-power layer coordinates
with entry $\sqrt{\log p}\thinspace s_i(p)$ at (p,k) for k<=v_p(T_i), zero
elsewhere. Then for i<j,

$$
\Vert v_i\Vert^2=M_i,\qquad
 \langle v_i,v_j\rangle=2\log A_{ij}-M_i
 \le M_j-M_i+C_0,\quad C_0=4\log 2,
\tag{8}
$$

where $A_{ij}=\gcd(T_i,x_i-x_j)$. Agreement means that both
roots are 0, or both are -1, modulo the full smaller prime-power block;
disagreement means their difference is a unit at that prime.
Distinct i give distinct signed roots, and
$|x_i|\le2\sqrt{T_i}$, hence $|x_i-x_j|\le4\sqrt{T_j}$.
Layer embedding makes (8) a genuine common Gram matrix despite the
varying moduli.

Fix a finite prime set S containing 2. Partition the rows by the signs
at S minus {2}, into at most $2^{|S|-1}$ classes. For sufficiently
large i all primes in S are present. Write

$$
W_i=\sum_{p\in S}v_p(T_i)\log p=c_S i+O_S(\log i),\quad
 c_S=\sum_{p\in S}\frac{\log p}{p-1}.
\tag{9}
$$

Legendre's digit-sum formula supplies the error (including the subtraction
of two from the 2-adic exponent). Within each class the aligned
projection has pair inner product W_min(i,j).

### 2.1 Exact finite-band cross-check

For integers U>=N sufficiently large, put w=W_N-C_0>0,
m=M_U-C_0, D=M_U-M_N, and t_i=M_i for the K rows of one class
in [N,U]. For all nonnegative real weights b_i,

$$
\sum_{i,j}(w-|t_i-t_j|)b_i b_j
 \le\sum_i(M_i-C_0)b_i^2 .
\tag{10}
$$

Indeed the projection onto layers at S already present at N contributes
at least W_N (sum b_i)^2; upper-bound the full norm square by (8),
including its exact diagonal. Move C_0 times the off-diagonal sum to
the left. Use the cosine f_w with b_i=f_w(t_i-a), integrate in a, and
write L=L_{f_w}, R0=||f_w||²=w and A=lambda_w R0. It follows that
$\sum_{i,j}L(t_i-t_j)\le R0 m K$.

For period P>D+2w, periodize each phi_b in (7) by adding its translates
by integer multiples of P. The corresponding kernel is the sum of
translates of L, and agrees with L on all pair differences because
all other translates have magnitude greater than 2w. Integrating a
over one period, Cauchy-Schwarz for the squared sum of the periodic
phi_b gives a lower bound

$$
\sum_{i,j}L(t_i-t_j)\ge\frac{K^2}{2P}
   \int_{-w}^w\left(\int_{\mathbb R}\phi_b(t)\thinspace dt\right)^2db
 = A K^2/P.
$$

The last equality follows by integrating (6) against f_w twice.
All periodic sums are locally finite; one can unfold the integral term
by term. Hence K=0 trivially or, dividing by K and taking
P down to D+2w,

$$
\boxed{K\le\frac{\pi^2}{8w^2}\thinspace m(D+2w).}
\tag{11}
$$

In particular this does not require the band to be short. The earlier
rectangular formula had the different buffer 3w/2 and coefficient
4/(3w²); the present asymptotic density coefficient is smaller, but
(11) need not dominate it on every finite short band.

For fixed r>1, partition by integer endpoints N_j=floor(r^j),
U_j=N_{j+1}-1, omitting the finite prefix where starts repeat.
By Stirling and (9), $m\sim rN_j\log N_j$,
$D\sim(r-1)N_j\log N_j$, $w\sim c_SN_j$.
Equation (11) gives per class
$\frac{\pi^2 r(r-1)}{8c_S^2}(1+o(1))(\log N_j)^2$.
The full final band upper-bounds its truncation. Summing the squares
of the log endpoints gives $(\log X)^3/(3\log r)+O_r((\log X)^2)$;
the fixed-r little-oh errors sum to little-oh of the cube. Taking the
limsup and then r down to 1 proves
$\limsup B(X)/(\log X)^3\le\pi^2 2^{|S|-1}/(24c_S^2)$.
This provides a second route to the leading constant, independent of
the following global remainder argument.

### 2.2 Global proof including the quadratic-log remainder

Write c=c_S for this subsection and use f_c,L_f,R0,A from (5).
Put $u_i=\log i,\ z_i=u_i^2/2,\ V_i=v_i/\sqrt i,\ b_i=u_i^{-1/2}$.
Work within a single sign class from a fixed sufficiently large
threshold N0 to X. Let K be its count. The omitted prefix is O(1).

For pairs i<=j with d=z_j-z_i<=2c, put delta=u_j-u_i.
Then delta<=2c/u_i and, from (9),

$$
\langle V_i^S,V_j^S\rangle
 =W_i/\sqrt{ij}=c e^{-\delta/2}+O_S(u_i/i)
 \ge c-O_S(1/u_i).
\tag{12}
$$

Here V_i^S denotes the aligned-prime projection. For i<j, equation
(8) and $M_j-M_i\le(j-i)u_j$ yield

$$
\langle V_i,V_j\rangle\le d+O_S(1/u_i).
\tag{13}
$$

Indeed $(j-i)/\sqrt{ij}=2\sinh(\delta/2)$,
$d=\delta(u_i+u_j)/2$;
the two ratios $2\sinh(\delta/2)/\delta$ and
$2u_j/(u_i+u_j)$ are $1+O_S(u_i^{-2})$.
The additive $C_0/\sqrt{ij}$ is $O(1/i)$. The diagonal is bounded
by $M_i/i\le u_i$.

Apply Gram expansion with nonnegative weights
$b_i f_c(z_i-a)$. Every simultaneously active pair has d<=2c.
Subtract the projection norm square, which is no larger than the total
norm square. Equations (12)–(13) and the diagonal give

$$
\sum_{i,j}(c-|z_i-z_j|)b_i b_j f_c(z_i-a) f_c(z_j-a)
 \le\sum_i u_i b_i^2 f_c(z_i-a)^2
 +O_S\negthinspace\left(\sum_{i,j:\thinspace|z_i-z_j|\le2c}
  \frac{b_i b_j f_c(z_i-a)f_c(z_j-a)}{\min(u_i,u_j)}\right).
$$

The error term is nonnegative inside the big-O since f_c is nonnegative.
Integrate in a and use $u_i b_i^2=1$,
$|R_f(d)|\le R0$. For $\mu=\sum_i b_i\delta_{z_i}$,

$$
\mathcal E(\mu,\mu)\le R0 K+
 O_S\negthinspace\left(\sum_{i,j:\thinspace|z_i-z_j|\le2c}
     \frac{b_i b_j}{\min(u_i,u_j)}\right)
 =R0 K+O_S((1+\log X)^2).
\tag{14}
$$

For the last equality use ONLY the already reviewed C6.3 bound.
A fixed-width z-window has integer index length O_S(i/u_i),
with endpoints i(1+O_S(1/u_i)). It is covered by O_S(1)
admissible integer windows of C6.3, so has O_S(u_i) Brown rows.
Each summand in the double error is O_S(u_i^-2), including the
diagonal. Thus the sum is O_S(sum_i u_i^-1). Partial summation of the
old B(X)=O((1+log X)^3) gives this as O((1+log X)^2) and also
sum_i u_i^-2=O(1+log X). No improved estimate is used to prove itself.

For s>0 put $u(s)=\sqrt{2s}$, and take the comparison density

$$
g(s)=\sqrt{u(s)}\thinspace\mathbf 1_{[z_{N0}-2c,z_X+2c]}(s).
$$

Choose N0 so the left endpoint is positive. Padding by 2c ensures
every atom is a full support radius from the endpoints. On its
support the derivative of sqrt(u(s)) is 1/(2u(s)^(3/2)).
By the mean-value theorem, integrability of |L_f| and (5),

$$
(L_f\ast g)(z_i)=A\sqrt{u_i}+O_S(u_i^{-3/2}),
 \quad\mathcal E(\mu,g\thinspace ds)=AK+O_S(1+\log X).
\tag{15}
$$

For the bulk energy, split the density interval into two boundary
strips of width 2c and its interior (take the union if strips overlap).
On the interior
$g(s)(L_f\ast g)(s)=Ag(s)^2+O_S(1/u(s))$.
Since ds=u du, the error integrates to O_S(1+log X).
On the strips the absolute energy and leading integral are each
O_S(1+log X), by the bounded L1 kernel and g²=O(1+log X).
Padding changes integral g² by the same order. Therefore

$$
\mathcal E(g\thinspace ds,g\thinspace ds)=\frac A3(\log X)^3+O_S(1+\log X).
\tag{16}
$$

The factor 1/3 follows from integral u(s) ds = integral u² du.
Using (7) on the real signed measure mu-beta*g ds with beta=R0/A
gives

$$
\mathcal E(\mu,\mu)\ge
 2\beta\mathcal E(\mu,g\thinspace ds)-\beta^2\mathcal E(g\thinspace ds,g\thinspace ds).
$$

Substitute (14)–(16) and rearrange, using R0>0:

$$
K\le\frac{R0}{3A}(\log X)^3+O_S((1+\log X)^2)
 =\frac{\pi^2}{24c_S^2}(\log X)^3+O_S((1+\log X)^2).
\tag{17}
$$

Empty classes satisfy the same upper bound. Summing all classes and
restoring the finite prefix gives the claimed coefficient
$\pi^2 2^{|S|-1}/(24c_S^2)$.

### 2.3 Best fixed prime set

For fixed cardinality, c_S is maximized by the smallest primes,
since log p/(p-1) decreases on p>1. Let c_k be the sum over the
first k primes. Adding the next prime changes the coefficient by
$2c_k^2/(c_k+a)^2$, where a=log p/(p-1).
Adding 3 decreases it: log(3)/(2 log(2))>1/2>sqrt(2)-1.
Adding 5 increases it because (log5)/4 < c_2/3 (equivalent to
125<144) and 1/3<sqrt(2)-1. Every subsequent ratio a/c_k is
smaller still. Thus S={2,3} is optimal for the method of fixed
prime classes and nonnegative scalar sliding weights, and (17)
becomes (1). This does NOT establish optimality for all possible
Gram arguments (e.g. joint sign-dependent weights, other projections,
or stronger arithmetic constraints).

## 3. Exponent-level limitation of pairwise packing

We prove (2) using only the actual prime-power layers, the fixed
dyadic sign and the pairwise necessary inequality (8). This formalizes
why a cubic logarithmic exponent cannot be reduced merely by obtaining
a better packing inequality from those same premises.

An abstract row at index i is any choice of one sign for each prime
p<=i, with the sign at 2 fixed +1, embedded in layers exactly as above.
Use the actual weights $w_p(i)=v_p(i!/4)\log p$, not arbitrary
equal weights. Each row is a permissible root assignment modulo i!/4
by CRT. Impose on every distinct pair i<j the relaxed constraint

$$
\sum_{p\le i}w_p(i)s_i(p)s_j(p)\le M_j-M_i+C_0.
\tag{18}
$$

No integer-root height or exact factor difference is imposed.

### 3.1 Greedy balanced nontrivial Walsh columns

Fix a sufficiently large integer N, L=log N, and let K be the
largest power of two at most L/100. Then L/200<K<=L/100.
At an anchor t in [N,2N-K] take K consecutive indices t,...,t+K-1.
At baseline t partition all odd-prime weights into K-1 bins: order
weights in decreasing order, assign each to a bin of least current
load (tie choices arbitrary).

For large N uniformly in t, these final bin loads differ by at most
delta=t/L². To see this, a weight exceeding delta has p<=L^4:
$w_p(t)\le t\log p/(p-1)$ and the right-hand ratio decreases,
with its value at L^4 less than 1/L² for large L.
The total mass of such heavy weights is
$O(t(\log L)^2)$ by the crude sum over ALL integers
3<=m<=L^4 of log m/(m-1). This estimate needs no prime number
theorem. The maximum individual odd-prime weight is less than t.
The greedy procedure always keeps bin spread no larger than the
largest weight assigned so far, because a new weight is placed at a
least-loaded bin and other bins do not decrease. Immediately after
the heavy weights, the maximum bin load is therefore at most
the heavy average plus t, hence <=2t for sufficiently large N,
since K-1 is comparable to L. The final average

$$
b=(M_t-w_2(t))/(K-1)\ge50t
$$

for large N, by log(t!)=t log t-t+O(log t) and w_2(t)<=t log 2.
In particular a final maximal bin must have received a light weight.
At its last assignment the bin was least loaded, and the final minimum
cannot be smaller than that earlier load. The last weight is <=delta,
proving the final spread assertion. Each bin differs from b by at
most delta.

Index rows by the elements r of the binary vector space of cardinality
K, and the K-1 bins by its nonzero elements v. Give each prime in bin
v the row sign (-1)^(r dot v), multiplied by an arbitrary sign common
to that prime in the entire cluster. For p>t use any common cluster sign,
and keep 2 positive. Distinct rows r,r' have product signs summing to -1
over the nonzero columns: the complete Walsh sum is zero for their
nonzero difference and the omitted zero-column entry is +1.
Consequently their correlation at baseline t is at most

$$
w_2(t)-b+(K-1)\delta< -40t
$$

for sufficiently large N. Changing the smaller actual row modulus
from t!/4 to i!/4 (t<=i<t+K) changes the correlation by at most the
extra mass $M_i-M_t\le K\log(2N)=O(L^2)=o(t)$.
Thus every within-cluster pair satisfies (18), in fact with negative
correlation. Common prime flips preserve this argument.

### 3.2 Many clusters with simultaneous cross-pair bounds

Let
$C=\sum_{m=3}^\infty (\log m/(m-1))^2<\infty$
(the convergence is by the integral test) and take a fixed
$a=40\sqrt{C+1}$. Space cluster anchors in [N,2N-K] by

$$
\Delta=\left\lceil a N\sqrt{\log L}/L\right\rceil.
$$

For sufficiently large N this is o(N) and exceeds 2K.
There are $\gg L/\sqrt{\log L}$ such anchors; there are at most
L+1 anchors. Construct the preceding greedy Walsh array independently
at each anchor. Choose the common prime flips independently and
uniformly from {-1,+1} for every odd prime up to 2N in each cluster.

For any fixed pair i<j in different clusters, their correlation is

$$
w_2(i)+\sum_{p\text{ odd},\thinspace p\le i}w_p(i)\epsilon_p,
$$

where the epsilons are independent fair signs; the deterministic Walsh
products do not change this distribution. Also
$\sum_{p\text{ odd}}w_p(i)^2\le Ci^2$.
By the exponential moment bound
$\mathbb E e^{v\epsilon}=\cosh v\le e^{v^2/2}$ (e.g. compare the
power series), Markov's inequality and optimizing the positive moment
parameter, the probability of exceeding w_2(i)+s i is at most
$\exp(-s^2/(2C))$ for s>0.

Here j-i>=Delta-K+1>=Delta/2, so
$M_j-M_i\ge(j-i)\log(i+1)\ge(a/2)N\sqrt{\log L}$.
For large N this minus w_2(i) is at least
$(a/4)N\sqrt{\log L}\ge(a/8)i\sqrt{\log L}$, since i<=2N.
Thus the probability that this pair violates even the stronger
bound without C_0 in (18) is at most

$$
L^{-a^2/(128C)}\le L^{-12.5}.
$$

The total number of rows is O(L²), so there are O(L^4) pairs.
The union bound is less than 1 for sufficiently large N. At least
one choice of flips satisfies ALL cross-pair inequalities; the
within-cluster inequalities hold for every choice. This is a finite
existence argument for abstract signs, not a random model of Brown
solutions. It gives at least $\gg L^2/\sqrt{\log L}$ distinct
indices in each such shell. A deterministic choice may be made as
the first passing flip array in a fixed finite ordering.

### 3.3 Combine separated shells

Use the shells [4^j,2*4^j-1] for all sufficiently large j, making
the above finite choice separately in each. For two indices i<k
in different shells, k>=2i, so
$M_k-M_i=\log(k!/i!)\ge i\log(i+1)>\log(i!)\ge M_i$.
Any correlation at the smaller modulus is at most M_i, independently
of the signs. Hence (18) also holds across shells. The union is an
infinite abstract system with the required actual factorial weights.

If J is the largest integer with 2*4^J-1<=X, then J is comparable
to log X. Summing over the completed shells with j in [J/2,J] gives

$$
B_{\rm model}(X)\gg J^3/\sqrt{\log J}
 \gg(\log X)^3/\sqrt{\log\log X}.
$$

All claims hold for sufficiently large X, not just along a subsequence.
The old upper bound proof C6.2–C6.3 applies verbatim to (18) and the
fixed sign at 2, so the abstract model has cubic logarithmic exponent
in the sense that no O(log^(3-epsilon) X) bound, epsilon>0, is possible.
This does not show the stronger exact order Theta(log^3 X), or that
the cosine leading constant is globally optimal for the model.

Crucial scope: every abstract row admits a CRT residue representative,
but we have not required the representative to have the Brown height,
the unitary factor products to differ by one, the individual signed
mass to be nearly exactly balanced, or pair differences to equal actual
integer multiples with the specified roots. Those are extra arithmetic
constraints. The construction cannot refute any proof that uses them.
It refutes only an improvement in the exponent deduced SOLELY from
the pairwise layer inequality, fixed dyadic orientation and definitions
of the weights. Probability is used only as a tool to exhibit an
admissible relaxed array.

## 4. Isolated-index obstruction and final disposition

For K=1 in (10), the inequality is simply W_N<=M_i.
The dyadic normalization, aligned projections and positive kernels give
no further exclusion in the absence of another nearby solution. This
is a precise black-box obstruction, reinforced by the abstract model.
It does not exclude future use of the exact one-row factor balance,
integer height, higher-order congruences, or coefficient size in a Pell
order. Those must be treated as genuinely additional hypotheses or
arithmetic deductions, not consequences of the packing estimates.

The sibling Pell-exact-dilation exploration already shows why internal
prime conductor-flatness does not force the fundamental coefficient to
be one (n=10 gives 4301). This closeout does not duplicate that claim.
No unconditional finiteness, effective last index, enlarged search range,
or classification is obtained. Under ordinary abc the existing
repository E1.1 remains a conditional finiteness theorem; it is not
a premise of any argument here.

The original C6.5–C6.8 fixed-polynomial determinant bound remains
unchanged. The new optimized coefficient is specific to the Brown
binary-layer argument, not asserted for general polynomials.

The published comparison recorded in C6.1–C6.4 remains H. M. Bui,
K. Pratt and A. Zaharescu, Advances in Mathematics 422 (2023), 109021,
DOI https://doi.org/10.1016/j.aim.2023.109021. Its journal and university
records were checked again in this continuation. No exhaustive
bibliographic-priority search is claimed. The 2025 Novakovic note
(Glasnik Matematicki 60, 21–38, DOI 10.3336/gm.60.1.02) also describes
the unrestricted factorial-square question as open. Neither paper is
a mathematical premise of the new self-contained arguments.

## 5. Sequential audit and reproduction

The main potential failure modes were checked separately:
* The AM-GM constant is pi*sqrt(2*lambda)/4; the semicircle integral
  is pi*M²/8. Using the full-line mass twice would give a wrong constant.
* The cosine support has diameter 2c, not c. The kernel can be negative
  for c<|z|<2c. The cut-sign representation (7), rather than pointwise
  positivity, justifies signed energies. The period margin and density
  padding must both use 2c.
* Nonnegative sliding weights are essential in the Gram step. The
  variational optimum is over nonnegative L1/L2 windows, not signed ones.
* The global error is summed with the old C6.3 count; neither the
  improved coefficient nor any distribution hypothesis is used.
* Greedy bin weights are the actual logs of prime powers. The heavy
  average is o(t); this alone is insufficient without the argument
  that the final maximal bin received a light weight. Within-cluster
  excess layers have total O(log² N) mass. Across clusters the flips
  are independent per prime, not per bin, which is essential for the
  variance bound. Across shells no probabilistic assumption is needed.
* No independent research worker or authenticated shell checkout is
  available in this continuation. No owner workspace, Lean or Lake
  executable is available. These are sequential author checks, NOT
  an independent AI referee verdict or a pinned build/axiom audit.

The new replay (scripts/analysis/check_optimal_packing.py) uses integers
and fractions. It compares two exact integrations of the area, verifies
a stricter rational upper bound on the specified step profiles using
22/7>pi, compares direct signed energies with an independent cut-sign
square integral, and checks the periodization zero-mode inequality.
It also constructs four modest factorial-weight shells with two
four-row clusters apiece and compares agreement products without logs.
The small models do not claim the asymptotic construction works at those
sizes with its specified K and spacing. An initial finite diagnostic
with four closer clusters failed to find a passing model in its retry
budget; the final test uses two clusters at distance 3N/4. The proof
only claims a sufficiently large onset, and does not infer a theorem
from small examples or from an unsuccessful search.

Final actual outputs: 160 area checks, 800 signed-energy checks,
800 periodization checks, 216 negative-lobe configurations within
the energy cases, and 496 exact model pair checks (48 within cluster,
64 across clusters in one shell, 384 across shells).
Both isolated and optimized isolated Python executions reproduce
the identical result, and py_compile passes (Python 3.13.5).
See docs/data/brown-optimal-packing-validation.json for source hashes,
commands, ranges and limitations. The standalone
lean/OptimalPackingCutDraft.lean attempts only the elementary scalar
cut-length and square inequalities. It is explicitly UNBUILT.

This closeout leaves the claims SQL, generated indexes, and existing
Lean imports untouched; no new registered derived/computed/formalized
claims are assigned without the independent review and repository gates.
The README distinguishes this written draft from C6.1–C6.9.
The complete project checker and historical tests were not rerun here.
The first-pass handoff records the previously verified scope, which
must not be treated as validation of the new files.

## Handoff

* Reviewed foundation: branches/C-brown-index-count-fourier.md,
  branches/C-polynomial-factorial-count-fourier.md, docs/research/brown-packing-handoff.md.
* Previous written refinement: docs/research/brown-variable-modulus-packing.md.
* This note replaces that draft's scalar optimization question with an
  exact optimizer and identifies the additional-arithmetic frontier.
* Review targets: (4), (7), the finite-band unfolding, the global
  summation error in (14)–(17), and the actual-weight abstract barrier
  in sections 3.1–3.3. On successful independent review and full
  tooling gates, allocate noncolliding claim IDs and regenerate the
  authoritative register and indexes; no IDs are reserved by this note.
* The research branch is finalized as a **draft handoff**, not as a
  solved conjecture, merged branch, or externally verified paper.
