# Comparing two products of zeta functions

**PRO-11.** Fix $A>1$. Suppose $n+1\le R\le n^A$ and both $1+n!$
and $1+Rn!$ are squares, with $n,R$ positive integers. Put $L=\log n$,
$B=\log R$. All assertions are for sufficiently large $n$ depending
on the fixed parameters.

At each small prime away from a specified exceptional set, **two
products of Dedekind zeta functions have matching local series**. Yet
at one the products have different pole orders. Compare their difference
with zero. On the right semicircle the coefficient agreement saves an
exponential factor. On the left semicircle the larger product bounds
the difference up to a factor of two. This charges only the larger of
the two discriminant budgets.

The argument uses [zero repulsion and local constructions](2026-12-12-zero-counts.md),
in particular the unconditional C5.92. Here is the precise extra growth
hypothesis C5.95. For the indicated family and a fixed $\theta\ge0$,
there is $0<\delta<1/2$ such that, for every $\epsilon>0$,

$$
|(s-1)\zeta_H(s)|\ll_{\delta,\theta,\epsilon}
 |\Delta_H|^{\thinspace\theta(1-\Re s) _ ++\epsilon}
 \qquad(|s-1|\le\delta),\qquad (t) _ +=\max(t,0).                \tag{1}
$$

This is **unproved** at the required exponents. Each of the following
assumptions separately rules out the pair for sufficiently large $n$.

* For cyclic fields of degree $\ell-1$ and degree $\ell$ fields whose
  normal closure has the full affine group on $\ell$ letters,
  $\ell\in\lbrace3,5,7\rbrace$, take $\theta<1/(8A)$. If neither ratio in §2
  is a cube, the families with $\ell=3$ and $\theta<1/(4A)$ suffice.
* For quartic fields containing $\sqrt2$, take $\theta<1/(16A)$.

For a fixed gap three these strict thresholds are respectively
$1/24$, $1/12$ in the no-cube case and $1/48$, by taking $A$ just
above 3. No zero hypothesis is needed. Neither implication gives a
numerical onset or rules out a single isolated Brown index.

## 1. An estimate for matching products

Consider products $P,Q$ of zeta functions of boundedly many number
fields of bounded degrees with $\log|\Delta_H|\ll_A L$. Count repeated
factors with multiplicity. Suppose $P$ has $d$ factors and $Q$ has
fewer than $d$. Delete Euler factors at primes of an integer $M$
with $\log M\ll_A L$, and denote the incomplete products by
$P^\ast,Q^\ast$. Suppose the logarithmic derivatives of these incomplete
products have equal Dirichlet coefficients through $n$.
Suppose also the fields in the two products have no zeta zeros with
$|s-1|<b/L$ for some fixed $b>0$. For our applications the latter
condition is supplied by C5.92 under the pair assumption, using degree
bound 7 and $U=16A+1$. In the general estimate the implicit constants
may also depend on $b$ and the fixed bounds for the list sizes and
degrees.

Set

$$
D(s)=(s-1)^d(P^\ast(s)-Q^\ast(s)).
$$

The deletion factors are finite products of $1-p^{-fs}$ for residue
degrees $f\ge1$. Thus $D$ is holomorphic near the closed disk
$|s-1|\le1/4$. We first establish

$$
\log |D(1)|\ge -O_A(\log L).                         \tag{2}
$$

For any listed field use (5) and the difference of logarithmic
derivatives in §1 of [the zero estimates](2026-12-12-zero-counts.md).
For $s=1+u/L$, $0\le u\le1$, the logarithmic derivative of
$(s-1)\zeta_H(s)$ divided by $L$ is $O_A(1)$. Indeed at $u=1$
use the Euler bound and then subtract there. The pole cancels, the
gamma terms are bounded and

$$
\sum_\rho\left|\frac{1}{u+w_\rho}-\frac{1}{1+w_\rho}\right|
 \ll_b\sum_\rho |1+w_\rho|^{-2}\ll_A1,\qquad
 w_\rho=L(1-\rho).
$$

Here $\Re w_\rho\ge0$ and $|w_\rho|\ge b$. Integrating from $u=1$
to 0, starting at $(s-1)\zeta_H(s)\ge1/L$, gives a residue
$\gg_A 1/L$. Deletion costs $O_A(\log L)$ in log size at 1 since
there are $O_A(L)$ excluded primes and their reciprocals sum to
$O_A(\log L)$ even by comparison with the first integers. Only
$P^\ast$ contributes at the center, proving (2).

Choose a fixed radius $0<\kappa<1/4$, and write $s=1+\kappa e^{it}$.
On the right semicircle let $u=\Re s-1>0$. We have

$$
|P^\ast(s)-Q^\ast(s)|\ll_A n^{-u}(L+1/u)^C
$$

for some fixed $C$. Indeed logarithms defined by the absolutely
convergent Euler series have equal coefficients through $n$, hence
so do the products by exponentiation. In each series every coefficient
of a product is bounded in modulus by the coefficient of $\zeta(s)^C$,
for $C$ at least the sum of all the degrees. Bound the tails at $1+u$
by $n^{-u+1/L}\zeta(1+1/L)^C$ when $u\ge1/L$, and by
$\zeta(1+u)^C$ otherwise. Thus the contribution to the full circle
mean of $\log |D|$ on that half is at most
$-\kappa L/\pi+O_{A,\kappa}(\log L)$, since the logarithmic endpoint
singularities are integrable.

On the other half every deletion product has log modulus at most
$O_{A,\kappa}(L^\kappa)$, by summing $j^{-1+\kappa}$ over the first
$O_A(L)$ integers. Consequently, writing $f_H(s)=(s-1)\zeta_H(s)$ and
$\mathcal P,\mathcal Q$ for the two multisets, the mean-value
inequality for $\log|D|$ implies

$$
\frac1{2\pi}\int_{\cos t\le0}
 \max_{\mathcal U\in\lbrace\mathcal P,\mathcal Q\rbrace}
       \sum_{H\in\mathcal U}\log|f_H(1+\kappa e^{it})|\thinspace dt
 \ge \frac{\kappa L}{\pi}-O_{A,\kappa}(L^\kappa+\log L).       \tag{3}
$$

The integral is over one period. The arbitrary fixed radius below
$1/4$ in this lower bound needs no growth hypothesis.

If each multiset has sum of log discriminants $\le C_0 B+O(1)$,
hypothesis (1) with $\kappa<\delta$ makes the left side at most
$(\theta\kappa/\pi+\epsilon)(C_0 A L+O(1))+O_{\kappa,\theta,\epsilon}(1)$.
This contradicts (3) for $\theta<1/(C_0 A)$ by taking $\epsilon$ small.
Any fixed fields have bounded $f_H$ on the circle and need no hypothesis.

## 2. Two products from three radical actions

Take $x^2=1+n!$, $y^2=1+Rn!$ with positive roots, $K=\mathbb Q(\sqrt R)$,
and $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$. Choose the least
$\ell\in\lbrace3,5,7\rbrace$ such that neither ratio is an $\ell$-th power in
$K$, as in [C5.68, §1](2026-12-12-three-exponents.md).
Set $\tau=\gamma_+\gamma_-$. Use the cyclic field $F$ of degree
$\ell-1$ and the degree $\ell$ fields $J_\alpha$ from
[the zero estimates, §§3 and 6](2026-12-12-zero-counts.md),
with $\alpha=\gamma_+,\gamma_-$ and also $\tau$ if it is not an
$\ell$-th power. Take

$$
Q=\zeta_{J_{\gamma_+}}\zeta_{J_{\gamma_-}},\qquad
 P=\begin{cases}
     \zeta_F\zeta_{J_\tau}\zeta_\mathbb Q&\tau\notin K^{\times\ell},\\
     \zeta_F^2\zeta_\mathbb Q^2&\tau\in K^{\times\ell}.
   \end{cases}
$$

The coefficient identity (10) of that proof gives the matching through
$n$ for $M=2\ell R(R-1)$. In the second case the two $U_{\gamma}$
each contain $-Z_\mathbb Q$ and $U_\tau=Z_F$, explaining both squares.
The pole orders of $P,Q$ are respectively three or four, and two.

Here and below the precise cost is important. For each of the products
$P,Q$ the sum of log discriminants is at most

$$
(\ell-1)(1+1/\nu)B+O(1),\qquad
          \nu=1\ \ (\ell=3,5),\quad \nu=3\ \ (\ell=7).           \tag{4}
$$

This gives $4,8,8$ as the respective coefficients.

For the local discriminant formula see A. V. Sutherland, MIT 18.785
(2019), [Lecture 12, Theorems 12.17 and 12.26, pp. 6 and 9](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf#page=6).
At a tame prime the exponent is $\sum_i f_i(e_i-1)$ over the primes
in the field with residue degrees $f_i$ and ramification indices $e_i$.
In general it is at most $\sum_i f_i(e_i-1+e_i v_p(e_i))$, so the
contribution at 2 and $\ell$ is bounded absolutely for these fields.

* Outside $2\ell R(R-1)$ the extensions are unramified. At an odd
  $p\mid R$ other than $\ell$, ramification indices divide two in
  every listed field. Indeed the cyclotomic step is unramified, the
  quadratic step has index at most two and the radicals adjoined over
  $K(\zeta_\ell)$ are roots of local units and
  their root exponent $\ell$ is prime to $p$. Their defining
  polynomials have unit discriminant locally. In degree $\ell$ at
  most $\lfloor\ell/2\rfloor$ can contribute to the discriminant
  exponent, since every ramified place uses $2f_i$ degrees and
  contributes $f_i$. In degree $\ell-1$ the same upper bound holds.
  Thus each side costs at most $(\ell-1)\log R$ here.
* At an odd $p\mid R-1$, $p\ne\ell$, the base $K(\zeta_\ell)$ is
  unramified over $p$. Each degree $\ell$ field costs at most
  $(\ell-1)\log p$, since the index divides $\ell$ and ramification
  is tame. The cost is zero unless $\ell\nmid v(\alpha)$ at a place
  above $p$, by dividing off a local $\ell$-th power and using a unit.
  This test is independent of the place since conjugation only changes
  the sign of the valuation. For $v(p)=1$ write $a=v(\gamma_+)$,
  $b=v(\gamma_-)$. Then $|a|+|b|\le v_p(R-1)$ by the two denominator
  norms as proved in [C5.68, §3](2026-12-12-three-exponents.md#3-bounding-the-total-discriminant).
  If $\ell=7$ one ratio is a cube and the other a fifth power.
  Thus a nonzero $a$ or $b$ has absolute value at least $\nu$.
  Both the number of contributing fields on the right and the
  indicator for $\tau$ on the left are at most
  $(|a|+|b|)/\nu$. This costs at most $(\ell-1)\log(R-1)/\nu$
  on each side.

This gives (4) and the first test by (3).

## 3. Two products from the quartic fields

Use $T=\mathbb Q(\sqrt2)$, the group $V$ of order at most 16,
its character $\lambda$ and the quartic fields $H_v=T(\sqrt v)$
of [C5.63, §§1–3](2026-12-12-cubic-exception.md). Put

$$
P=\zeta_T^2\prod_{\substack{1\ne v\in V\cr\lambda(v)=1}}\zeta_{H_v},
 \qquad
 Q=\prod_{\lambda(v)=-1}\zeta_{H_v}.
$$

Their pole orders differ by one, with $P$ larger. Equation (2) of
that proof gives the coefficient agreement with $M=2R(R-1)$.
Here each log discriminant budget is at most $16 B+O(1)$.

Indeed fix an odd prime ideal $\mathfrak p$ of $T$ over a rational
prime $p\mid R(R-1)$ and write $e=v_p(R(R-1))$. Its relative
discriminant cost is at most $\log N\mathfrak p$ per $v$ with odd
valuation, zero otherwise. The valuation parity sign $\psi$ on $V$
is a character. We claim at most $4e$ classes of odd valuation occur
on either side.

If $e\ge2$ the claim follows from $|V|/2\le8$. When $e=1$ it suffices
to show $\psi\ne\lambda$, since if $\psi$ is nontrivial the two
distinct nontrivial characters are independent. If $p\mid R$, use
$\psi(-R)=-1\ne\lambda(-R)$. If $p\mid R-1$, extend the valuation
to $K(\zeta_{16})$, unramified here. As above, the two ratios have
absolute valuations summing to at most one. At least one ratio is
a unit, so its extracted root $z$ is a unit. The identity
$d(z)=(1+z)^2/z$ shows $\psi(d(z))=1$, while $\lambda(d(z))=-1$.
This proves the claim.

The dyadic cost is bounded in C5.63 and no other primes contribute.
Since the sum of $\log N\mathfrak p$ above $p$ in $T$ is $2\log p$
for odd $p$, the cost on either side is at most
$8\log(R(R-1))+O(1)$. Now apply (3).

## 4. What this does and does not change

The lower bounds (3) for the indicated products are unconditional
consequences of a pair. The two tests improve the respective sufficient
exponents $2/(35A)$ and $1/(32A)$ of C5.96. In particular with
$\theta=0$ either test excludes each fixed positive gap eventually.
A bound for typical fields would need a separate argument for the
fields of a putative pair. Ordinary abc and the December announcement
are not used.
