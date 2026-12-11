# Brown count by weighted sliding windows

2026-12-11. Continuation of research/chatgpt-brown-packing-20261210-review2
at 6519db78269952e8c950922b4236dbd10d629089. Unregistered written proof
candidate, author-checked; independent hostile review and Lean build pending.
No conjectural hypothesis and no finite Brocard search are used.

## 1. Statement

For the unrestricted Brown counting function B(X), put
\[
a=\log 2+\tfrac12\log 3.
\]
Then the argument below gives
\[
\boxed{B(X)\le \frac{\pi^2}{6a^2}(\log X)^3+
 O((1+\log X)^2).} \tag{1}
\]
The leading coefficient is approximately 1.065585567671005.
More generally, for a fixed finite set S of primes containing 2, put
\[
a_S=\sum_{p\in S}\frac{\log p}{p-1},\qquad g_S=2^{|S|-1}.
\]
The coefficient obtained is \(g_S\pi^2/(12a_S^2)\), with a fixed
S-dependent error constant.

The parallel r3 branch at 18e3903f689a990b9e491a6859dbae2c06d938bf,
C5.48, obtains \(8/(3a^2)\) by disjoint windows aligned at 2 and 3.
The new coefficient is a factor \(\pi^2/16\) of that coefficient.
It improves the constant, not the order of growth. No optimality across
all counting methods or literature priority is asserted.

## 2. Pair bound retaining the later index

Use C5.20--C5.22 of branches/C-brown-index-count-reviewed.md at the
selected base. For any Brown index \(i\ge4\), choose the unique even
integer \(x_i\) from the two roots of \(x(x+1)=i!/4\).
This choice is independent of any common-modulus anchor. Every full
2-power belongs to \(x_i\); for every other prime at most i, its full
block belongs to exactly one side.

Partition all Brown indices beyond \(\max(4,\max S)\) by the signs of
their assignments at the primes of \(S\setminus\{2\}\). There are at most
\(g_S\) groups. In a group the signs at all primes in S agree, regardless
of the common anchor N as long as \(N\ge\max(4,\max S)\) and \(N\le i\).

At integer anchor N, use \(T=N!/4\) and weights \(w_p=v_p(T)\log p\).
Put \(M=\log T\) and \(w=\sum_{p\in S}w_p\).
For \(N\le i<j\), the common-block product divides the nonzero
integer \(x_i-x_j\). The signed-root size estimate
\(\lvert x_i-x_j\rvert\le4\sqrt{j!/4}\) proves the sharper, pair-specific
version of the previous uniform ceiling:
\[
I_{ij}:=\sum_{p\mid T}w_p s_i(p)s_j(p)
 \le \log(j!/N!)+4\log2. \tag{2}
\]
This needs no assumption about the number of solutions or distinctness
of their codewords. Legendre's formula at the fixed primes gives
\[
w/N=a_S+O_S(\log N/N),\qquad M/N\le\log N. \tag{3}
\]

## 3. Coordinate in which the moving windows have fixed length

Write \(a=a_S>0\) temporarily, and define
\[
y(n)=\tfrac12(\log n)^2.
\]
For a real anchor \(t>0\) put \(L=\sqrt{2t}\), \(A=e^L\), and
\(N=\lceil A\rceil\). Consider any finite subset of one group with
\(y_i=y(i)\in[t,t+a]\), and set \(u_i=y_i-t\in[0,a]\).
Every i is at least N, including the case that A is an integer.
For distinct i,j, use (2) with the later index j (interchange i,j
when needed). With \(u=\max(u_i,u_j)\),
\[
\log j-L=\frac{2u}{\sqrt{2(t+u)}+L}\le u/L,
\qquad j/N\le e^{u/L}.
\]
Consequently
\[
\frac{I_{ij}}{N}\le
 (e^{u/L}-1)(L+u/L)+\frac{4\log2}{N}
 \le u+O_S(1/L) \tag{4}
\]
uniformly on the entire window for sufficiently large t. Combining (3)
and (4),
\[
(w-I_{ij})/N\ge a-\max(u_i,u_j)-C_1/L. \tag{5}
\]
Here and below constants and the starting threshold are fixed for S.

A useful preliminary bound is that the number K_t of indices in this
window in one group is \(O_S(L)\). To prove this without a vanishing
denominator, cover the y-window by two closed half-length windows;
duplicating a midpoint can only increase the upper bound. Reanchor
each at its own left endpoint, choosing its own integer N as above.
The ceiling from (4) is at most \(N(a/2+O_S(1/L))\), while the aligned
weight is \(N(a+O_S(\log N/N))\). For all sufficiently large t the
difference is at least \(aN/4\). The ordinary sign packing inequality
C5.21 therefore gives \(O_S(\log N)=O_S(L)\) in each half.
The second half's L is \(\sqrt{2t+a}=L+O_S(1/L)\). Empty halves and
singletons cause no division problem. The same bound holds for every
subset of the full window.

This preliminary bound is important: simply replacing the pair
ceiling by its limiting value without controlling the resulting
quadratic error would not justify an error of order log squared X
in (1).

## 4. Weighted energy and the sliding integral

Fix any continuous nonnegative function f on [0,a]; extend it by zero
outside that interval. Let \(c_i=f(u_i)\) for the points in the window.
All coefficients are nonnegative. Expanding the norm of the
weighted row sum gives the exact finite inequality
\[
w(\sum_i c_i)^2\le
 M\sum_i c_i^2+\sum_{i\ne j}c_i c_j I_{ij}.
\]
Rearrange it to
\[
\sum_{i\ne j}c_i c_j(w-I_{ij})\le (M-w)\sum_i c_i^2.
\]
Use (5) and
\((\sum_i c_i)^2\le K_t\sum_i c_i^2\).
Because \(K_t=O_S(L)\), the accumulated error \(C_1 K_t/L\)
is bounded, uniformly in the chosen subset and f. Add the diagonal
terms, each of which is at most \(a c_i^2\), and use
\(M/N\le\log N\le L+1\). There is a fixed \(C_0>0\) for which
\[
\sum_{i,j}c_i c_j(a-\max(u_i,u_j))
 \le (L+C_0)\sum_i c_i^2. \tag{6}
\]
All sums are over rows with u in [0,a]. No issue arises if there are no
rows. The coefficient on the left has the exact layer representation
\[
a-\max(u,v)=\int_0^a {\bf1}_{u\le r}{\bf1}_{v\le r}\,dr
\quad(0\le u,v\le a).
\]
In particular (6) says
\[
\int_0^a \left(
 \sum_{i:0\le y_i-t\le r} f(y_i-t)
 \right)^2 dr
 \le (\sqrt{2t}+C_0)\sum_i f(y_i-t)^2. \tag{7}
\]
The right sum can run over every selected point because f is extended
by zero.

Take a finite group consisting of all its Brown indices in
\(n_0\le n\le X\), where \(n_0\) is fixed sufficiently large.
Put \(K\) for its count, \(y_0=y(n_0)\), \(Y=y(X)\), and let
\(J=[y_0-a,Y]\). For \(X\ge n_0\) the interval is nonempty and
its lower endpoint is beyond the threshold in (7).
For each \(r\in[0,a]\), define
\[
S_r(t)=\sum_{i:0\le y_i-t\le r} f(y_i-t),\quad
F(r)=\int_0^r f(u)\,du.
\]
The full support \([y_i-a,y_i]\) of each summand lies in J.
Integration over all anchors in J therefore gives
\[
\int_J S_r(t)\,dt=K F(r),\qquad
\int_J\sum_i f(y_i-t)^2dt=K\int_0^a f(u)^2du. \tag{8}
\]
Values at window endpoints have measure zero. All sums are finite,
and every integrand used here is bounded and measurable on the finite
domain. Hence the exchanges of integrals are legitimate.

Set \(q(t)=\sqrt{2t}+C_0>0\) and \(Q_J=\int_J q(t)dt\).
Divide (7) by q(t), integrate in t, and use weighted Cauchy--Schwarz
for each r:
\[
\int_J S_r(t)^2/q(t)\,dt
 \ge (K F(r))^2/Q_J.
\]
With (8) this proves
\[
\frac{K^2}{Q_J}\int_0^a F(r)^2dr
 \le K\int_0^a f(u)^2du. \tag{9}
\]
The K=0 case is immediate; for K>0 choose a nonzero f and cancel K.

Now choose \(f(u)=\cos(\pi u/(2a))\), nonnegative on [0,a].
Its primitive is \(F(r)=(2a/\pi)\sin(\pi r/(2a))\), so
\[
\frac{\int_0^a f^2}{\int_0^a F^2}
 =\frac{\pi^2}{4a^2}.
\]
Finally
\[
Q_J=\frac{(\log X)^3}{3}+O_S((1+\log X)^2).
\]
This follows by integrating \(\sqrt{2t}\) exactly and observing that
the constant term contributes \(C_0Y=O_S((\log X)^2)\).
Equation (9) gives, for one group,
\[
K\le\frac{\pi^2}{12a^2}(\log X)^3
 +O_S((1+\log X)^2).
\]
Sum over at most \(g_S\) groups and absorb the fixed finite prefix.
Choosing S={2,3} proves (1).

## 5. Optimization within this method and boundaries

The cosine ratio is the usual optimal Volterra ratio on [0,a]:
reflect F about a to a function on [0,2a] vanishing at both ends;
the Dirichlet Poincare inequality yields
\(\int_0^a F^2\le (2a/\pi)^2\int_0^a (F')^2\).
Equality occurs for the chosen sine primitive. This observation is
not required for the proof, and does not establish optimality of the
arithmetic method.

Among the fixed-prime grouping coefficients \(g_S/a_S^2\),
the best set is {2,3}. The function \(\log x/(x-1)\) decreases for
x>1, so at each fixed cardinality the first primes maximize a_S.
Write their cumulative weights as \(a_k\).
The ratio \(a_2/a_1>3/2>\sqrt2\); thus adding 3 improves the
coefficient. For k=2, \(\log5<(7/3)\log2\) and
\(\log3>(3/2)\log2\) imply \(a_3/a_2<4/3<\sqrt2\).
For k>=3, monotonicity of the weights gives
\(a_{k+1}/a_k\le1+1/k\le4/3\).
Every subsequent prime doubles the group count but increases the
squared weight by less than two. This comparison assumes fixed
finite groups as above; it says nothing about alternative group
weights or joint intergroup constraints.

The core checks are: the canonical even root is anchor-independent;
the common modulus is always at the left endpoint; the pair ceiling
is for the later index rather than the whole window; the approximation
error is paid using the two-half-window count; the cosine is
nonnegative; the layer kernel is exact; Cauchy--Schwarz is integrated
over full anchor support, not just anchors in the target range.
Allowing arbitrary signed f would not preserve the direction of
the pairwise estimate. Omitting the preliminary count would not
control the error. The argument still imposes only a counting bound
and does not exclude an isolated solution or prove finiteness.

The companion standard-library replay checks the layer/pair identity
by two exact finite integrations for rational step weights, not by
assuming the analytic formula is numerically true. No new asymptotic
result is promoted to derived or formalized in this continuation.
