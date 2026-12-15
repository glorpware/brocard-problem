# D3 — The determinant used by the Padé argument

Research date: 2026-12-10. This note gives written proofs for claims
D3.7–D3.9. The proofs are unconditional. They do not use abc or any announced
statement. Their evidence status is separate from the finite checks and the
auxiliary Lean lemmas recorded elsewhere on this research branch.

## 1. The question and the distinction between two determinants

For integers $1\le A<B$, put

$$
Q_J(z)=\prod_{j=1}^{J}(1-jz),\qquad
 f_J(z)=Q_J(z)^{-1/2},\qquad f_0(z)=1.
$$

The square roots here are the analytic branches equal to 1 at zero. They are
analytic and nonzero on $|z|<1/B$, and positive on $0\le z<1/B$.

A Wronskian of all the functions $z^k f_J$ in a prescribed polynomial span
tests the independence of their entire derivative table. The determinant
needed in the polynomial-factorial argument is different: it is a
three-column determinant formed **after choosing** three polynomials

$$
P_0,P_1,P_2\in\mathbf Q[z],\qquad
 R=P_0+P_1f_A+P_2f_B.
$$

Nonvanishing of the first determinant does not imply nonvanishing of the
second at a particular point. Section 6 gives a counterexample at every
rational point in the positive regular interval. The useful extra condition
is that $R$ vanishes to high order at zero.

**Primary-source audit.** Bui–Pratt–Zaharescu use

$$
T=2Q_M,\quad
 P_i^{[k]}=\left(T\left(\frac{d}{dz}+\frac{f_i'}{f_i}\right)\right)^kP_i,
 \quad \Delta_M=\det(P_i^{[k]}) _ {0\le k,i\le2},
$$

where $M\ge B$, $f_1=f_A,f_2=f_B$ in this three-column notation.
A regular point here means $Q_M(\alpha)\ne0$; one uses local analytic
branches there. Their Lemma 5.4 proves
$\Delta_M\not\equiv0$ if every $P_i\not\equiv0$; Lemma 5.6 recovers
rank through derivative order $a+2$, with
$a=\operatorname{ord} _ {\alpha}\Delta_M$. Section 7 bounds some such
order by distributing the polynomial's degree over many evaluation points.
Section 8(1) explicitly proposes improving the exponent using explicit
Padé polynomials, better coefficient information, or stronger Siegel lemmas.
The source does not establish a special improved exponent for $x^2-1$.

Source: [Bui, Pratt and Zaharescu, *Power savings for counting solutions to
polynomial-factorial equations*, §§5–8](https://arxiv.org/html/2204.08423v1#S5),
*Advances in Mathematics* 422 (2023), 109021,
[DOI](https://doi.org/10.1016/j.aim.2023.109021). The arXiv text was opened and
the stated sections inspected for this research run. The new deductions
below are proved directly, rather than attributed to that source.

## 2. A reduced polynomial with only double poles to clear — D3.7

Assume all three $P_i$ are nonzero. Let $d_i=\deg P_i$, and let $d$
be a common upper bound for their degrees. Define

$$
h_0=P_0,\qquad h_1=P_1f_A,\qquad h_2=P_2f_B,
$$

and use the Wronskian convention

$$
W(h_0,h_1,h_2)
 =\det\bigl(h_i^{(k)}\bigr) _ {0\le k,i\le2}.
$$

Set $Q=Q_B$. Then

$$
\boxed{\quad N(z)=\frac{Q(z)^2}{f_A(z)f_B(z)}
 W(h_0,h_1,h_2)(z)\quad}
$$

is a nonzero polynomial in $\mathbf Q[z]$, with

$$
\deg N\le d_0+d_1+d_2+2B-3\le3d+2B-3. \tag{1}
$$

If the $P_i$ have integer coefficients, then
$\mathcal N=8N\in\mathbf Z[z]$. For the minimal choice $T=2Q_B$,

$$
\Delta_B=Q_B\mathcal N. \tag{2}
$$

For $T=2Q_M$ with any integer $M\ge B$, the precise extra factors are

$$
\Delta_M=Q_B\left(\frac{Q_M}{Q_B}\right)^3\mathcal N. \tag{3}
$$

Thus all the displayed factors outside $\mathcal N$ are supported at
the already known singularities.

### Proof that the rational expression is a polynomial

Write $L_i=f_i'/f_i$, so that

$$
L_0=0,\quad
 L_1=\frac12\sum_{j=1}^{A}\frac{j}{1-jz},\quad
 L_2=\frac12\sum_{j=1}^{B}\frac{j}{1-jz}.
$$

Factoring $f_i$ from column $i$ gives the rational determinant

$$
\frac{W}{f_Af_B}=
 \det\begin{pmatrix}
 P_0&P_1&P_2\\
 P_0'+L_0P_0&P_1'+L_1P_1&P_2'+L_2P_2\\
 P_0''+2L_0P_0'+(L_0'+L_0^2)P_0&
 P_1''+2L_1P_1'+(L_1'+L_1^2)P_1&
 P_2''+2L_2P_2'+(L_2'+L_2^2)P_2
 \end{pmatrix}. \tag{4}
$$

Its only possible finite poles are $c_j=1/j$, $1\le j\le B$.
At such a point put $t=z-c_j$. The residues
$\rho_i=\operatorname{res} _ {c_j}L_i$ belong to
$\lbrace0,-1/2\rbrace$: specifically, $\rho_0=0$, $\rho_2=-1/2$, and
$\rho_1=-1/2$ if $j\le A$, otherwise zero.

Row one of (4), with derivative order one, has at most a simple pole, and
the derivative-order-two row has at most a double pole. Hence the
determinant has at most a triple pole. Its coefficient of $t^{-3}$ is

$$
P_0(c_j)P_1(c_j)P_2(c_j)
 \det\begin{pmatrix}
 1&1&1\\
 \rho_0&\rho_1&\rho_2\\
 \rho_0(\rho_0-1)&\rho_1(\rho_1-1)&\rho_2(\rho_2-1)
 \end{pmatrix}.
$$

At least two of the three residues coincide, so this coefficient is zero.
The pole order is therefore at most two at every $c_j$. Multiplication
by $Q^2$ removes all finite poles, proving that $N$ is a polynomial.
Zeros of a $P_i$ at $c_j$ only lower these pole orders.

### Degree and nonvanishing

At infinity, $L_i=O(z^{-1})$ and $L_i'=O(z^{-2})$. The entry in
derivative row $k$ and column $i$ of (4) is
$O(z^{d_i-k})$. Consequently its determinant is
$O(z^{d_0+d_1+d_2-3})$. Since $Q^2$ has degree $2B$, this proves
(1). This argument is a bound; cancellations may lower the degree.

The functions $1,f_A,f_B$ are linearly independent over
$\mathbf C(z)$. Here is an elementary verification. Neither $f_A$
nor $f_B$ is rational: the square of a rational function has even
valuation at every linear factor, while $1/Q_A$ and $1/Q_B$ do not.
If $f_B=u+vf_A$ with rational $u,v$, squaring shows that $uv\ne0$
would make $f_A$ rational. If either $u$ or $v$ is zero, one would
instead make $f_B$, or $f_B/f_A$, rational. The latter is impossible
because its square is the reciprocal of the squarefree, nonconstant
polynomial $Q_B/Q_A$. This excludes every nontrivial dependence.

It follows that $h_0,h_1,h_2$ are linearly independent over the constants.
For completeness, their Wronskian cannot vanish identically: on a disk
where $h_0\ne0$, divide by $h_0$ to obtain the functions $1,u,v$.
Their Wronskian is $u'v''-u''v'$. If $u'\equiv0$, the first two
functions are dependent. Otherwise its vanishing gives
$(v'/u')'=0$ on a smaller disk, and hence $v=cu+c'$, again a
constant dependence. Analytic continuation gives the contradiction.
Therefore $W\not\equiv0$, and $N\ne0$.

### Relation to the integer determinant

For $T=2Q$, the derivative-order-two row of the matrix defining
$\Delta_B$ is the corresponding row of (4) multiplied by $T^2$,
plus $T'$ times its derivative-order-one row after that row has been
multiplied by $T$. Subtracting $T'$ times row one from row two gives

$$
\Delta_B=T^3\frac{W}{f_Af_B}=8QN.
$$

The same row operation with $T=2Q_M$ proves (3). If the $P_i$ are
integral, all entries of the original differential matrix are integral
polynomials because $TL_i\in\mathbf Z[z]$. Thus $\Delta_B$ is
integral. Since $Q(0)=1$, division of $\Delta_B$ by $Q$, known
already to be polynomial division with zero remainder, has integral
coefficients by coefficient recursion. This proves $8N\in\mathbf Z[z]$.

## 3. Use the zero at the origin before counting other zeros

Let

$$
m=\operatorname{ord} _ {z=0}R\ge2.
$$

Replacing the first Wronskian column by the sum of all three columns leaves
the determinant unchanged. Its new first column is
$R,R',R''$. These entries have orders at least $m,m-1,m-2$,
respectively, while all other entries are analytic at zero. Since
$Q(0)=f_A(0)=f_B(0)=1$,

$$
\operatorname{ord} _ 0 N\ge m-2. \tag{5}
$$

For integral $P_i$, define

$$
E(z)=\frac{\mathcal N(z)}{z^{m-2}}\in\mathbf Z[z]\setminus\lbrace0\rbrace.
$$

Then

$$
\boxed{\quad \deg E\le3d+2B-1-m.\quad} \tag{6}
$$

One need not know the exact order $m$: if only $m\ge m_0\ge2$ is
known, divide by $z^{m_0-2}$ and use the same bound with $m_0$.

For distinct nonzero points $\alpha_1,\ldots,\alpha_t$ satisfying
$Q_M(\alpha_j)\ne0$, equation (3) gives

$$
\sum_{j=1}^{t}\operatorname{ord} _ {\alpha_j}\Delta_M
 =\sum_{j=1}^{t}\operatorname{ord} _ {\alpha_j}E
 \le\deg E. \tag{7}
$$

In particular, at one of these points the order is at most
$\lfloor(3d+2B-1-m)/t\rfloor$. The nonzero assumption on each
$P_i$ remains essential. Section 4 supplies an explicit condition that
guarantees it.

The rank conclusion can also be proved directly. At a regular point
$\alpha$, let $a=\operatorname{ord} _ \alpha W$, which equals
$\operatorname{ord} _ \alpha\Delta_M$. If the derivative matrix of the
$h_i$ through order $a+2$ had rank less than three, a nonzero constant
combination of its columns would have order at least $a+3$. Replacing
a column having a nonzero coefficient in that combination would force
the Wronskian to have order at least $a+1$, a contradiction. Iterates
of $T\thinspace d/dz$ and ordinary derivatives differ by an invertible triangular
row transformation at $\alpha$, since $T(\alpha)\ne0$. Multiplying
columns by the nonzero $f_i(\alpha)$ also preserves rank. Therefore
the matrix $(P_i^{[k]}(\alpha)) _ {0\le k\le a+2,\thinspace0\le i\le2}$
has rank three.

## 4. Maximal-order Padé forms — D3.8

For every integer $d\ge0$, the $3d+3$ rational coefficients of the
three polynomials of degree at most $d$ can be chosen, not all zero,
so that

$$
\operatorname{ord} _ 0(P_0+P_1f_A+P_2f_B)\ge3d+2. \tag{8}
$$

Indeed, setting the Taylor coefficients of degrees $0,\ldots,3d+1$
to zero gives $3d+2$ homogeneous rational linear equations in $3d+3$
unknowns. A nonzero rational solution exists, and clearing denominators
makes it integral. Rational-function independence ensures the resulting
form is not identically zero. Here “maximal-order” means the dimension
count target (8); it does not assert uniqueness, normality, or that its
actual order is exactly $3d+2$.

### A two-term bound ensures every component is nonzero

Let

$$
g(z)=\prod_{j\in S}(1-jz)^{-1/2},
$$

where $S$ is a nonempty finite set of positive integers, and write
$V(z)=\prod_{j\in S}(1-jz)$. If $U,V_1$ are nonzero polynomials
of degrees at most $d$, then

$$
\operatorname{ord} _ 0(U+V_1g)\le2d+|S|. \tag{9}
$$

To prove this, the polynomial

$$
H=V\left(UV_1'-U'V_1+\frac{g'}g UV_1\right)
$$

has degree at most $2d+|S|-1$. It is nonzero: otherwise the
Wronskian of $U,V_1g$ vanishes identically, making $g$ rational,
contrary to its nonempty squarefree branch support. If $U+V_1g$
has order $m$, replacing its first Wronskian column shows that
$H$ has order at least $m-1$, which proves (9). A form with a
single nonzero component has order at most $d$.

For $P_0+P_1f_A$, use $S=\lbrace1,\ldots,A\rbrace$; for
$P_0+P_2f_B$, use $S=\lbrace1,\ldots,B\rbrace$; and for
$P_1f_A+P_2f_B=f_A(P_1+P_2f_B/f_A)$, use
$S=\lbrace A+1,\ldots,B\rbrace$. The last prefactor is a unit at zero.
Thus every form with at most two nonzero components has order at most
$2d+B$.

If $d\ge B-1$, then $3d+2>2d+B$. Hence every nonzero solution of
the maximal-order Taylor equations (8) has **all three** components
nonzero, and Sections 2–3 apply.

### The degree is independent of the polynomial degree

For $d\ge B-1$, choose any nonzero solution of (8) and let $m$ be its
actual order. Its reduced determinant satisfies

$$
\boxed{\quad \deg E\le2B-3.\quad} \tag{10}
$$

This gives the following unconditional conclusions for this chosen form:

* At most $2B-3$ distinct nonzero regular points are zeros of
  $\Delta_M$, counted with multiplicity.
* In particular, at most $2B-3$ integers $n>M$ can satisfy
  $\Delta_M(1/n)=0$.
* At every nonzero regular point the derivative matrix has rank three by
  derivative order $2B-1$. At every nonexceptional point, the first
  three rows already have rank three.
* These bounds depend on the branch support $B$, and no longer on $d$.
  They do not give a bound for the sizes of the chosen polynomials.

## 5. What this does and does not change in the counting argument

For a relaxed Padé order $m\ge\lfloor(3-\varepsilon)d\rfloor$ with
$0<\varepsilon<1$, $m\ge2$ and all three components nonzero, equation (6) gives
the safe upper bound

$$
\deg E\le\varepsilon d+2B,
$$

instead of counting the whole unreduced determinant. With fixed
$\varepsilon>0$, $d\asymp N$, and $B\le M=N^\theta$, the
leading degree still has size $O(N)$. Dividing it by a proposed number
of evaluation points changes the numerical budget but not its power of
$N$. No improved Brocard solution-count exponent follows from this
degree refinement alone.

At maximal order, the exception budget (10) is substantially smaller, but
dimension counting alone supplies no competitive height bound. A generic
linear-algebra construction illustrates the issue. Put $L=3d+2$, and
form the Taylor-constraint matrix with $L$ rows and $L+1$ columns.
Suppose denominators are cleared so all entries have absolute value at
most $H$, and let its rank be $r\le L$. Choose $r$ independent
rows and $r+1$ columns with rank $r$. Signed $r$ by $r$ minors
give a nonzero integer kernel vector, extended by zeros to the other
columns. Independent rows span the row space, so this vector solves all
the constraints. Hadamard's inequality bounds each chosen coefficient by

$$
r^{r/2}H^r.
$$

The coefficient of $z^\ell$ in $f_J$ has denominator dividing
$4^\ell$: expand each factor using
$(1-t)^{-1/2}=\sum_{k\ge0}\binom{2k}{k}t^k/4^k$.
Its absolute value is at most
$J^\ell\binom{\ell+J-1}{J-1}\le2^J(2J)^\ell$.
After the uniform denominator clearing $4^{L-1}$, one may therefore
take

$$
H=2^B(8B)^{L-1}.
$$

For $d\ge1$, this elementary construction provides only

$$
\log\max|\text{coefficient}|
 =O\bigl(dB+d^2\log(B+1)+d\log(d+1)\bigr). \tag{11}
$$

Equation (11) is an **upper bound from a generic construction**, not a
lower bound and not a proof that every maximal-order form is large.
When $d\asymp N$, it is too weak to replace the controlled-height
forms in the existing factorial argument. A useful next theorem would
construct maximal-order, or nearly maximal-order, forms with a much
stronger coefficient bound. A small determinant exception set and small
Padé height are separate requirements.

## 6. Arbitrarily placed zeros without the origin condition — D3.9

Fix a rational $\alpha$ with $0<\alpha<1/B$, and an integer
$d\ge2$. Define

$$
g(z)=\frac{f_B(\alpha)}{f_B(z)}
 =\sqrt{\frac{Q_B(z)}{Q_B(\alpha)}}
$$

using the branch with $g(\alpha)=1$, and take $P_2$ to be its
Taylor polynomial of degree $d$ at $\alpha$. Its coefficients are
rational: expand the square root of the rational polynomial
$Q_B(\alpha+t)/Q_B(\alpha)$, whose constant term is 1. Set
$P_0=P_1=1$. Then

$$
P_2(z)f_B(z)=f_B(\alpha)+O((z-\alpha)^{d+1}).
$$

Consequently

$$
W(1,f_A,P_2f_B)
 =f_A'(P_2f_B)''-f_A''(P_2f_B)'
 =O((z-\alpha)^{d-1}).
$$

The Wronskian is not identically zero by Section 2. For every $M\ge B$
with $Q_M(\alpha)\ne0$, equation (3) therefore implies

$$
\operatorname{ord} _ \alpha\Delta_M\ge d-1. \tag{12}
$$

Clearing denominators makes all three polynomials integral. Their
polynomial gcd is constant because $P_0=P_1=1$ before scaling. Hence
(12) is not caused by an artificial common polynomial factor.

This construction rules out a degree-independent, polynomial-uniform
multiplicity bound at an arbitrary regular point, and rules out an
interval on which every chosen-polynomial determinant is nonzero. It
does not impose a high zero at the origin, does not claim the coefficient
bounds of the existing Padé construction, and does not contradict (6)
or the maximal-order result (10).

## 7. Verification boundaries

The analytic proofs passed an [independent AI referee review](D3-determinant-referee.md)
after corrections to the evaluation-point and height qualifications. Exact
finite calculations of Taylor constraints, determinant factors, and
orders are separate evidence and cannot establish the unrestricted
statements by themselves. Lean lemmas about the residue cancellation,
row operations, or degree arithmetic cover only the statements actually
formalized; they do not automatically formalize the analytic Wronskian
argument or the resulting Padé theorem.

The results here do not classify Brocard solutions, improve the published
counting exponent, or remove the controlled-height requirement. They
identify a smaller polynomial that governs the actual derivative-rank
exceptions and give a precise reason the stronger origin condition is
useful.
