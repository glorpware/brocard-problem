# D3.14–D3.16: multicolumn pole reduction and maximal-minor arithmetic

2026-12-10; continuation of D3.7–D3.10. Written arguments are
heuristic (self-checked, independent referee still required).
The bounded experiment D3.16 uses two exact Taylor and kernel methods
within one script, not independent researchers. No abc input.

## 1. Multicolumn reduced Wronskian (D3.14)

Let r>=2, 0<=J_0<...<J_(s-1)=B, s>=2,
Q_J(z)=product_(1<=j<=J)(1-jz), f_J=Q_J^(-1/r) with f_J(0)=1.
For nonzero integer polynomials P_i of degrees d_i put h_i=P_i f_(J_i).
Let W=det(h_i^(k))_(0<=k,i<s), and S=s(s-1)/2.
For each branch point j in 1,...,B let

$$
b_j=\operatorname{card}\lbrace i:J_i\ge j\rbrace,\quad a_j=s-b_j,\quad
 L(z)=\prod_{j=1}^B(1-jz)^{a_j b_j}.
$$

Thus

$$
\ell=\deg L=\sum_{i<k}(J_k-J_i)
 \le \lfloor s^2/4\rfloor B.
$$

The equality follows by counting each pair once for every branch index
that belongs to the larger support but not the smaller one.

Then

$$
\boxed{\mathcal N=r^S L\thinspace W/\prod_i f_{J_i}
          \ \in\mathbf Z[z]\setminus\lbrace0\rbrace,\qquad
       \deg\mathcal N\le\sum_i d_i+\ell-S.}              \tag{1}
$$

If m=ord_0(sum_i h_i)>=s-1,

$$
E=\mathcal N/z^{m-s+1}\in\mathbf Z[z]\setminus\lbrace0\rbrace,
 \qquad
 \deg E\le\sum_i d_i+\ell-S-m+s-1.                      \tag{2}
$$

At nonzero regular points the sum of Wronskian orders is bounded by
this residual degree; by the column-replacement argument in the
companion counting note, rank s is reached by derivative order
a+s-1 at a point of actual Wronskian order a.

### Pole proof

Write t=z-1/j, and choose a local branch on a punctured sector.
Every h_i is t^(rho_i) u_i(t), with u_i analytic across t=0 and
rho_i either 0 or -1/r. There are a_j and b_j columns in these two
groups. Within each group, use constant invertible column operations
on the analytic germs u_i to arrange strictly increasing orders
of vanishing; the germs are linearly independent over constants
by the largest-branch-point argument in D3.11–13. Consequently
the sum of orders of the analytic factors is at least
a_j(a_j-1)/2+b_j(b_j-1)/2. Differentiating a column k times
lowers its order by at most k (cancellations only raise it).
Hence the order of the Wronskian after division by the product of
the original f's is at least

$$
a_j(a_j-1)/2+b_j(b_j-1)/2-S=-a_j b_j.
$$

The column operations multiply W only by a nonzero constant,
and do not alter the f-product used for normalization.
The normalized Wronskian is rational, since each logarithmic
derivative is rational and the higher derivatives obey the usual
recurrence. It has no poles except possibly these branch points.
Multiplying by L removes all finite poles. This argument also
handles points where all columns have the same residue: a_j b_j=0.

For integrality, first clear the kth derivative row with r^k Q_B^k.
The recurrence in §3 of D3-weighted-five-function-count.md makes
every entry integral polynomial; its determinant is
r^S Q_B^S W/(product f_i). Since L divides Q_B^S and the quotient
has constant term 1, exact division by Q_B^S/L preserves integer
coefficients (recursion from the constant term). The same recurrence
gives O(z^(d_i-k)) for the normalized entries at infinity,
so multiplying by L gives the degree bound (1).
The Wronskian is nonzero by analytic independence.
Replacing one column by the sum shows ord_0 W>=m-s+1;
the factors L and f_i are units at zero, proving (2).
No assertion of uniform rank at zero is made.

### Consequence at the dimension-count maximal order

Take a prescribed list of t distinct indices and t polynomial
blocks of degree at most d. A nonzero rational, and hence integral,
vector with form order at least t(d+1)-1 exists by dimension counting.
If d>=floor((t-1)^2/4) B and t>=2, every such vector has all t
components nonzero. Indeed, with s<t active components the argument
above gives m<=s d+floor(s^2/4)B-S+s-1 when s>=2, and
m<=d when s=1. Both are strictly below t(d+1)-1 under the
displayed sufficient condition. Thus the residual degree is at most

$$
\boxed{\ell-t(t-1)/2,\qquad
 \ell=\sum_{i<k}(J_k-J_i)\le\lfloor t^2/4\rfloor B.}
$$

In particular for five functions it is at most 6B-10, independent
of d, rather than a bound with a d term. This is a generalization
of the previous three-column pole and origin reduction, not a
controlled-height maximal-order construction. The weighted count
proof uses a relaxed order and does not rely on this refinement.

## 2. Leading coefficient and arithmetic of reciprocal roots (D3.14)

If all d_i=d exactly, put c_i=lc(P_i) and e_i=d-J_i/r.
The leading normalized derivative column at infinity has
coefficients c_i (e_i)_k, where (e_i)_k denotes the falling factorial.
The determinant of these coefficients is the ordinary Vandermonde
in the distinct e_i, times product c_i. Thus

$$
\deg\mathcal N=sd+\ell-S,\qquad
 \operatorname{lc}\mathcal N
   =(-1)^S\left(\prod_{j=1}^B(-j)^{a_jb_j}\right)
      \left(\prod_{i<k}(J_k-J_i)\right)\prod_i c_i.       \tag{3}
$$

The factor r^S in (1) exactly cancels the denominators of the
Vandermonde factors. The same leading coefficient remains after
removing a power of z at zero. If n>B, let u_n=ord_(1/n) mathcal N.
By primitive integer linear factors and Gauss's lemma,

$$
\prod_{n>B}n^{u_n}\mid|\operatorname{lc}\mathcal N|.
$$

For p>B, in particular,

$$
\sum_{n>B}u_n v_p(n)\le\sum_i v_p(c_i).
$$

The factors from branch indices and their differences are B-smooth;
the leading coefficients need not be. At unequal polynomial degrees
the exponents d_i-J_i/r may coincide; the exact leading coefficient
formula cannot then be used without treating cancellation.
For t=3 and r=2 with indices 0,A,B, this reduces to D3.10.

## 3. Scaled Taylor minors (D3.15)

Work first with r=2 and g_J(w)=f_J(4w).
For a maximal-order triple with target m=3d+2, define the
m-by-(m+1) integer Taylor matrix M with entries

$$
M_{v,(i,k)}=[w^{v-k}]g_{J_i}(w),\quad
 0\le v<m,\quad 0\le i\le2,\ 0\le k\le d,
$$

with negative indices interpreted as zero.
If its rational rank is m, the signed maximal minors

$$
u_j=(-1)^j\det M_{\widehat j},\qquad G=\gcd_j u_j>0
$$

give the primitive kernel vector u/G up to sign. Indeed Laplace
expansion of a determinant with a repeated row shows M u=0;
at least one minor is nonzero, and rank m means the rational
kernel is a line. By primitivity every integral vector on that
line is an integer multiple of u/G. The exact-degree leading
coordinate for block i is at j=(i+1)(d+1)-1 using zero indexing.

For every prime p,

$$
p\mid G\ \Longleftrightarrow\space
 \operatorname{rank} _ {\mathbf F_p} M<m.
$$

This is the maximal-minor rank criterion. The valuation of any
nonzero primitive coordinate is
v_p(det M_hatj)-min_k v_p(det M_hatk), with zero minors ignored
in the minimum. At odd p, rescaling the vector back to the
original z variable and taking its primitive part does not change
this valuation: multiply coordinate (i,k) by 4^(d-k), then
divide by the new gcd, which is a power of two since the input
was primitive. For an exact-degree block and p not dividing G,
the leading coefficient is divisible by p if and only if its
deleted-column minor is zero modulo p.
When p divides G, rank modulo p alone does not determine the
primitive leading coordinate; higher p-adic precision or exact
cofactor content is essential. This is a limitation of a naive
modular rank sieve.

For odd p, the scaled series has the exact mod-p Frobenius relation

$$
g_J(w)=Q_J(4w)^{(p-1)/2}g_J(w^p)\quad\text{in }\mathbf F_p\lbrack\lbrack w\rbrack\rbrack.
$$

Indeed g_J^2 Q_J(4w)=1, and g_J(w)^p=g_J(w^p) in characteristic p.
Hence g_J(w^p)Q_J(4w)^((p-1)/2)=g_J(w).
For p>=m, the first m Taylor coefficients are simply the first m
coefficients of the indicated finite polynomial. This makes modular
minor evaluation possible without computing huge exact rational
coefficients. It does NOT prove that those minors are nonzero.
For fixed higher p-adic precision one must also account for
v_p(G), not just compute the rank over F_p.

## 4. Exact finite experiment and smoothness obstruction (D3.16)

[Script](../../scripts/approximation/pade_minor_arithmetic.py);
[summary dataset](../data/D3-minor-arithmetic.json).
Run from the root with:
    python3 scripts/approximation/pade_minor_arithmetic.py

Grid: all odd 1<=A<B<=11 and 0<=d<=8, 135 configurations.
Compute Taylor coefficients by binomial convolution AND the
integer ODE recurrence 2 Q(4w) g'+(Q(4w))'g=0. Compute the
primitive scaled kernel by signed Bareiss maximal minors AND
rational row reduction. Check the kernel equation, rescale back
to z, and test the three leading coordinates. All arithmetic
is exact. At the 11 primes <=31 compute ranks independently
over F_p and compare rank deficiency to divisibility of the
minor gcd. For prime-support tests, strip all powers of primes
<=the stated cutoff; a residual >1 is a rigorous existence
test for a prime above the cutoff, not a full factorization.

Observed:
- 135/135 matrices have full rational row rank;
  135/135 primitive triples have all three exact degree-d blocks.
- 1485 modular rank checks, 296 rank drops, all agree with the
  cofactor-content criterion.
- 130/135 configurations have at least one leading coefficient
  divisible by a prime >B.
- 126/135 have at least one leading coefficient divisible by a
  prime >m+B, where m=3d+2.
- Maximum scaled maximal-minor gcd bit length: 422.
- Maximum primitive original coefficient bit length: 555.

These counts do not estimate asymptotic distributions. In particular
the Frobenius relation was proved algebraically above, not used
as a separate full finite computational verification of p-adic lifting.

An exact small counterexample to uniform B-smoothness, with d>=B-1,
is A=1,B=3,d=2. The unique primitive original kernel triple up to sign is

$$
\begin{split}
 P_0&=1355640-885653z+58761z^2,\\
 P_1&=-1476736+1881472z-334256z^2,\\
 P_2&=121096-620739z+781984z^2.
 \end{split}
$$

The scaled matrix has rank eight and minor gcd 16384; the two
kernel algorithms agree. The leading coefficient of P_0 is
58761=9*6529, and trial division up to sqrt(6529) proves 6529
prime. Thus even a maximal-order vector of the exact degrees in
D3.10 can have a leading prime far beyond B and m+B. In this example
the earlier D3.6 certificate shows no exceptional reciprocal;
a large leading prime is a necessary possibility, not evidence
that the determinant has a corresponding root.

The present environment has no pinned Lean toolchain or independent
referee. The finite computations ran in Python using two different
algorithmic methods within one script. A full branch build, lint,
type-check, and project-wide test replay were not available. The
analytic arguments retain heuristic status.
