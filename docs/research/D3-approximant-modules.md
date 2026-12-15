# D3.23–D3.25 — derivative-free approximant modules and weighted lattice experiments

Date: 2026-12-10. Parent 8885c53bfb4ca8539bc2355b49d065520560f3e2.
D3.23 is a written proof candidate, not independently refereed.
D3.24 is a bounded exact two-certificate computation. D3.25 is an
explicit conditional implication and a new height target, NOT a proof
of that height target. No abc or other standing hypothesis is used.

## 1. The actual rank problem

D3.11 gives one short high-order integer Padé form. Its normalized
derivative rows yield rank at a reciprocal by the Wronskian argument.
Averaging over repeated patterns costs O(B) occurrences per pattern.
The problem is not generic polynomial independence alone: an arbitrary
full-rank matrix of short forms may have a determinant zero at 1/n.

Instead work with the entire approximant module

$$
{\cal A} _ m=\lbrace(U_0,\ldots,U_{t-1})\in\mathbb Q[w]^t:
                \operatorname{ord} _ 0\sum U_i(w)g_{J_i}(w)\ge m\rbrace,
 \qquad g_J(w)=f_J(r^2w).
$$

Since g_0=1, this is a full-rank polynomial module. Over Q[w],
the determinant of a basis is a nonzero constant times w^m.
In fact the explicit triangular basis consists of w^m e_0 and
e_i-[g_i]_{<m}e_0 for 1<=i<t: reducing the first coordinate modulo
w^m proves generation. This basis has very unbalanced degrees.

## 2. Balanced bases with a monomial determinant (D3.23)

Construct a basis incrementally. Start at m=0 with the coordinate
vectors. If the rows v_i generate A_k, form discrepancies
d_i=[w^k](v_i dot g). At least one d_i is nonzero, because
w^k e_0 belongs to A_k but not A_(k+1). For a nonzero row, let its
degree be the maximum coordinate degree and its leading position
be the largest coordinate index attaining that degree.
Choose a pivot with nonzero discrepancy minimizing the ordered
pair (degree, leading position). Replace every other row with
nonzero discrepancy by v_j-(d_j/d_p)v_p. Multiply the pivot by w.

The new rows generate A_(k+1): write a member of A_k in the old
basis with polynomial coefficients; since every old row has order
>=k, its order-k coefficient is the sum of constant coefficients
times discrepancies. After clearing the nonpivot discrepancies,
only the pivot coefficient must have zero constant term, and is
therefore divisible by w. These transformations have determinant w
times a nonzero rational constant if primitive normalization is used.
Thus induction gives det=c w^m.

One can implement the row updates with integers
d_p v_j-d_j v_p followed by division by the gcd of their coefficients.
This changes only rational units in the module; it need not preserve
an integral module basis. The leading positions remain distinct:
for an updated nonpivot row, either the pivot has smaller degree,
or equal degree and smaller leading position, so it cannot cancel
the nonpivot leading position. The pivot's position is unchanged
by multiplication by w. Such a basis is called weak Popov.
Its row degrees e_i sum exactly to m (also follows from the
leading determinant coefficient being nonsingular).

The multiplicity bound in D3.17/D3.14 gives, for any nonzero
row of degree e and s active components,
m<=s e+S_s(B-1)+s-1, where S_s=s(s-1)/2.
For s=1 use m<=e. Thus with D_B=S_t(B-1)+t-1 we obtain

$$
(m-D_B)/t\le e_i
 \le m/t+(t-1)D_B/t.                                 \tag{1}
$$

The lower bound holds for every row, and the upper bound follows
from the sum of row degrees. The sharper D3.14 reduction permits
D_B=ell, ell=sum_(i<j)(J_j-J_i), since for s>=2
the term -S_s+s-1 is nonpositive; rescaling the variable does not
change orders or degrees. We need only the crude bound.
In particular, for m=floor(qd), fixed q<t and B=o(d), every row
of this canonical weak-Popov basis has degree <=d eventually.

This proves that degree balance and full rank at every w!=0 are
available simultaneously, for all parameter lists. It does NOT
supply small coefficient heights. Integer primitive normalization
of each row can be very expensive, as the computations demonstrate.

## 3. Sufficient condition using the entire degree-bounded lattice

Let u=t(d+1), and let M be the m-by-u integer Taylor matrix
built from the jets of g_J. Write V_d=ker_Q M. If a family of
integer coefficient vectors spans V_d over Q, and the canonical
basis in §2 has all row degrees <=d, then their polynomial rows
generate A_m over Q[w]. Reason: each canonical basis row
belongs to V_d and is a constant rational linear combination
of the given rows; every given row belongs to A_m.
Thus their evaluated rows have full rank t at every w!=0.
The spanning family need not be a polynomial basis, and may have
many more than t rows. The large coefficients of the canonical
basis do not matter if the original generating rows are short.

This reduces the analytic target to control of a weighted
successive minimum, or more weakly to a family of short vectors
generating the module. Let

$$
T=2r^2 B,\quad C=t(d+1)2^B+1,\quad
 X_\ast=(C^m T^{m(m-1)/2-td(d+1)/2})^{1/(t(d+1)-m)}.
$$

D3.11 ensures one integer vector with weighted intercept at most
floor(max(1,X_*))+1, where

$$
I(U)=\max_{i,k}|[w^k]U_i|/T^k.
$$

It does not imply the same bound for all successive minima.

## 4. Saturated integer kernel plus weighted LLL

The experiment works with the exact lattice ker_Z M, not merely
individually cleared rational nullspace vectors (the latter
may generate a sublattice of enormous index).
For the first d+1 Taylor equations, the constant-series block
determines U_0 uniquely from the other coefficients over Z.
Choose every remaining coefficient independently to obtain a
basis of that saturated lattice. Weight coordinate (i,k) by
T^(d-k), so the infinity norm of the weighted vector is
T^d I(U). Intersect with each remaining integer row equation.

If a linear equation has values c_i on current lattice basis
vectors, unimodular Bezout operations reduce (c_i) to (g,0,...,0),
where g is the nonnegative gcd. For a pair a,b with gcd g>0
choose u,v with ua+vb=g; the two-by-two row transformation
[[u,v],[-b/g,a/g]] has determinant 1. Discard the first vector:
the others generate the full integral kernel of this equation
inside the current lattice. This preserves saturation relative
to the original coordinates. LLL size reductions and adjacent
swaps are likewise unimodular. No denominator is rounded.
The implementation uses only the Python standard library,
exact Fraction Gram–Schmidt, delta=3/4 LLL and a final independent
recomputation of the Gram–Schmidt matrix and Lovasz inequalities.

The resulting vectors are sorted/filtered by the exact inequality

$$
I(U)^{t(d+1)-m}\le C^m T^{m(m-1)/2-td(d+1)/2}.
$$

This is at least as strict as the sufficient real box threshold
for a single vector. No search over all lattice vectors is claimed.

Two exact certificates of derivative-free generation:
(1) reduce the short polynomial family by leading-position
cancellation over Q[w] (primitive integer operations), retaining
all generators. If the reduced family has t rows with degrees
summing to m, verify all Taylor equations by an independent
ODE jet construction, and verify det=c w^m at m+1 distinct
integer points by rational elimination. The degree bound m
makes this a polynomial identity, not a sampled rank test.
(2) independently calculate rational ranks of the Taylor matrix
and the short coefficient rows. If their ranks are m and u-m,
and the canonical basis has degrees <=d and det=c w^m (also
verified), use §3. These two criteria agree on the grid below.
The LLL process is a discovery method; the exact certificates
are what establish full module generation for the output.

## 5. Executed finite grid (D3.24)

[Canonical basis script](../../scripts/approximation/pade_module_basis.py);
[weighted saturated lattice script](../../scripts/approximation/pade_short_lattice.py).
All t=3,4,5 and all choices of t-1 distinct odd positive branch
indices <=9, with J_0=0, are included: 10,10,5 lists respectively.
Use r=2 and m=floor(5d/2), floor(11d/4), 3d respectively.
Canonical basis: d=4,8,12,16, 100 configurations.
Weighted saturated lattice: d=4,6, 50 configurations.

| t | d | canonical cases | max coefficient bits (canonical) | within X_* |
|---:|---:|---:|---:|---:|
| 3 | 4 | 10 | 177 | 0 |
| 3 | 8 | 10 | 626 | 0 |
| 3 | 12 | 10 | 1269 | 0 |
| 3 | 16 | 10 | 2167 | 0 |
| 4 | 4 | 10 | 224 | 0 |
| 4 | 8 | 10 | 776 | 0 |
| 4 | 12 | 10 | 1607 | 0 |
| 4 | 16 | 10 | 2714 | 0 |
| 5 | 4 | 5 | 277 | 0 |
| 5 | 8 | 5 | 935 | 0 |
| 5 | 12 | 5 | 1939 | 0 |
| 5 | 16 | 5 | 3397 | 0 |

All 100 canonical bases have degrees <=d, and all determinant
polynomial identities and independent ODE Taylor constraints pass.
None has *every* row within X_*; this is a failure of this
particular basis algorithm, not a nonexistence result.

| t | d | weighted cases | max coefficient bits | full module with short forms (both certificates) |
|---:|---:|---:|---:|---:|
| 3 | 4 | 10 | 33 | 10 |
| 3 | 6 | 10 | 54 | 10 |
| 4 | 4 | 10 | 27 | 10 |
| 4 | 6 | 10 | 40 | 10 |
| 5 | 4 | 5 | 24 | 5 |
| 5 | 6 | 5 | 38 | 5 |

All 50 weighted cases have full module generation within X_*.
In fact the short vectors span the full degree-bounded rational
kernel in every case. The results are finite and bounded.
They do not justify extrapolation to d comparable with n,
or even prove that the construction always works for fixed B.
The canonical-basis and weighted-lattice scans use different
degree grids; only d=4 cases are directly overlapping.
The script executes the entire stated finite grid and outputs
all records. Summary and reproducibility hashes are in
[the dataset](../data/D3-module-experiment-summary.json).
The ordinary integer arithmetic and all checks were run under
Python 3.13.5. An exploratory SymPy LLL path failed on some larger
integers due to floating conversion; it is not part of the evidence.
The committed algorithm uses exact Fraction arithmetic instead.
A larger tentative grid (including d=8,10) exceeded the execution
budget; no claims about those unfinished runs are recorded.

## 6. Strong conditional consequence and the precise height target (D3.25)

For fixed t,r and q<t, suppose that whenever B<=N^theta, d
is comparable to N and m=floor(qd), the polynomial module A_m
is generated by integer vectors of degrees <=d with

$$
\log I(U)\le (a_t(q)\theta+o(1))d\log N,\quad
 a_t(q)=\max(0,(q^2-t)/(2(t-q))),
$$

uniformly over the nested branch lists and the allowed degrees.
This is a **new hypothesis**, not established by D3.24.
It is enough that a subfamily of short rows has full evaluation
rank at every reciprocal 1/(r^2 n), n in the intended range;
module generation is a clean sufficient condition.

Then in the master counting proof of D3.21–22, one can take K=0
at every actual solution pattern. Rescaling U to P as in D3.11
does not change evaluation rank (common nonzero row scaling).
Choose d using the actual largest index n instead of a window
center; all row coefficient bounds and remainders obey the
height budget. Some row has nonzero integer dot product with
the positive approximation vector, but both terms in (5) with
K=0 are <1 in total by the strict height condition

$$
\theta<(q-b)/(q+b a_t(q)),\qquad b=1+1/\mu .
$$

This excludes *every* t-index same-residue-class pattern in
span N^theta for all sufficiently large N. There is no need to
count repeated patterns or to pay the factor N^theta for
derivatives. Partitioning into intervals of length N^theta gives
O(N^(1-theta)) indices. In particular with mu=1,t=5 and q=3,
theta<1/5 gives the conditional O(N^(4/5+epsilon)) result.
If the height hypothesis were available for all fixed t and
all theta below their optimized height ceilings (which tend
to 1), it would give O_epsilon(N^epsilon) for every fixed
epsilon>0. This is a more powerful target than merely an O(1)
occurrence cap per pattern. It is still not finiteness.

No such asymptotic height estimate is proved here. The exact
50-case experiment supports exploring the saturated weighted
lattice rather than naive primitive discrepancy rows, but
does not resolve the last-successive-minimum problem.
An elementary dimension argument explains the limitation of
the original pigeonhole proof: it guarantees one nonzero
difference in a collision fiber, not enough short differences
to span the full rational kernel. Even polynomial rank t does
not by itself eliminate exceptional reciprocal zeros, unless
the module determinant is controlled.

Next research target: an upper bound for the last relevant
weighted successive minimum, or a smaller spanning family
of controlled height, exploiting the structure of the Taylor
matrix. Compare the determinant and dual lattice (type-II
approximation) with actual saturation indices. Do not treat
an LLL bound for the first vector as a bound for the full basis.
Use the exact module-generation tests as regression certificates
for any proposed improvement.

## 7. Verification boundaries

Neither analytic proof has an independent referee pass in this
session. The exact finite claims have two certificate checks;
there is no new pinned Lean build or project-wide Python run.
The previous statuses are preserved. No Brown pair is excluded
at an individually checked new index by this module experiment.

## 8. Closeout artifacts

The complete retained JSON stdout for the canonical, weighted-lattice and
scalar-budget runs is now committed (not only the summary hashes):
[D3-module-basis.json](../data/D3-module-basis.json),
[D3-short-lattice.json](../data/D3-short-lattice.json), and
[D3-budget-checks.json](../data/D3-budget-checks.json). The final verification
scope and replay limitations are in [D3-final-handoff.md](D3-final-handoff.md).
