# The quartic height threshold and the arithmetic of the Fermat twists

**Informal AI mathematics, December 12, 2026.** This note continues
[PRO-08](2026-12-12-pro-08-integral-points.md), especially §§9 and 14–17.
See [E2.12–23](../../branches/E-height-and-radicals.md) for the review. No human or Lean verification
is claimed for them. Only the upper bounds explicitly
marked conditional use ordinary integer abc. The Brocard–Ramanujan
classification remains open.

The uniform quartic height inequality in PRO-08 requires a coefficient
**strictly greater than $3/2$**. Even the endpoint with a small logarithmic
correction fails. Assuming abc, every coefficient above $3/2$ works.
The examples that force this threshold miss the prescribed factorial
products. In a separate direction, the factorial products distinguish the
abstract curves in every degree at least three. For every such degree,
the Jacobians at distinct Brown indices remain **nonisogenous over every
abelian extension of the rationals**. A count of boundary points gives
an explicit positive density of primes that distinguish them. The point
fields of the ratio distinguish the indices in every degree, and their
comparison with the fields of the factorial product detects perfect
powers among the neighbors.

In degree four the exact conductor and the field discriminant both
recover the squarefree part of $N$. The least degrees over which
two of the three known quartic Jacobians become isogenous are
$8,16,16$. In these examples the curves themselves already become
isomorphic in those degrees. Throughout, Jacobian isogenies are
unpolarized. The two fourth-degree control comparisons concern the
curve $Y^4-NX^4=Z^4$ and the field $\mathbb Q(\sqrt[4]{N})$.

## 1. Two kinds of input

For positive integers $z$ and $r\ge2$ write

$$
\operatorname{fr} _ r(z)=\prod_p p^{v_p(z)\bmod r},
\qquad D_r(h)=\operatorname{fr} _ r(h(h-1))\quad(h\ge2).
$$

The residues are least nonnegative. Put $h-1=Ax^r$ and $h=By^r$ with
$x,y$ positive integers and $A,B$ positive and $r$-th-power-free. These
representations are unique. Consecutive integers are coprime, so
$AB=D_r(h)$ and $By^r-Ax^r=1$. Conversely every such positive solution
comes from $h=By^r$. We ask for which real $C>0$ there is a constant
$K=K(r,C)>0$ with

$$
\log h\le C\log(2D_r(h))+K\qquad\text{for all integers }h\ge2.
\tag{1}
$$

All logarithms are natural. This is the product version of the question
about the maximum of the two power-free parts in de Weger and van de
Woestijne, [definition (1) and Theorems 1.1–1.4](https://deweger.net/papers/%5B31%5DvdWdW-PowFree-ActaArith%5B1999%5D.pdf#page=1).
Their maximum lies between $\sqrt{D_r(h)}$ and $D_r(h)$. A fixed exponent
for one formulation therefore needs care when translated to the other.

For the factorial problem put $N=n!/4$, $R_r(n)=\operatorname{fr} _ r(N)$
for $n\ge4$. If $n!+1=m^2$ with $m>0$, call $n$ a **Brown index**.
Then $m$ is odd and $a=(m-1)/2$, $b=a+1$ satisfy $ab=N$. In this case
$h=b$ and $D_r(h)=R_r(n)$. Prescribing just this last equality allows

$$
h(h-1)=R_r(n)z^r,\qquad z\in\mathbb Z_{>0}
\tag{2}
$$

with no requirement that $z^r=N/R_r(n)$. Equation (1) for $r=4$ is
the broad question (H4). Section 3 explains why the restriction (2)
matters.

## 2. Failure at the endpoint

For an even integer $s\ge4$ put

$$
\alpha_s=\frac{s-2}{s-1},\qquad
\theta_s=\frac{\log((s/2)2^{\alpha_s})}{\log s}.
$$

**Iteration.** For every divisor $r\ge2$ of $s$, there are arbitrarily
large integers $h$ with

$$
D_r(h)\ll_s h^{\alpha_s}(\log h)^{-\theta_s}.
\tag{3}
$$

In fact, choose any $h_0\ge2$ divisible by $s/2$ and set
$h_{j+1}=(2h_j-1)^s$. The estimate holds on this sequence with a constant
allowed to depend on $h_0$. For a constant depending only on $s$, take
$h_0=s/2$.

**Proof.** Write $l=s/2$, $t_j=2h_j-1$ and
$Q(t)=1+t^2+\cdots+t^{s-2}$. The exact identity

$$
h_{j+1}-1=4h_j(h_j-1)Q(t_j)
\tag{4}
$$

retains both previous neighbors. Also $h_{j+1}$ is an $r$-th power.
Since $t_0\equiv-1\pmod l$ and $t_j\equiv1\pmod l$ for $j\ge1$,
$l\mid Q(t_j)$ at every step.

Let $U_j$ be $D_r(h_j)$ with all primes dividing $2l$ removed. Those
primes cost at most $\prod_{p\mid 2l}p^{r-1}$ in total, independently of
$j$. At any remaining prime the residue of the old exponent plus an
increment is at most the old residue plus that increment. Consequently

$$
U_{j+1}\le U_j Q(t_j)/l.
$$

For example, bounding the fixed factor $4$ afresh in (4) at every step
would lose the gain in degree four. Write $\alpha=\alpha_s$.
Since $s\alpha=s-2+\alpha$, we get

$$
\frac{U_{j+1}}{h_{j+1}^\alpha}
\le \frac{U_j}{h_j^\alpha}
\frac{1}{l2^\alpha}
\frac{(1+1/t_j)^\alpha}{1-t_j^{-2}}.
\tag{5}
$$

Indeed $Q(t)\le t^{s-2}/(1-t^{-2})$ and $h_j/t_j=(1+1/t_j)/2$.
Here $t_j\ge3$ and $t_{j+1}=2t_j^s-1\ge t_j^s$.
The logarithms of the last factors in (5) are bounded above by
$1/t_j+2/t_j^2$, a summable sequence. Thus $D_r(h_j)/h_j^\alpha$
is at most a constant times $(l2^\alpha)^{-j}$. Finally

$$
s^j\log h_0\le \log h_j
\le s^j\left(\log h_0+\frac{s}{s-1}\log2\right),
$$

by $h_j^s\le h_{j+1}\le(2h_j)^s$. This proves (3).

**Consequences.** For even $r\ge4$ take $s=r$. Inequality (1) requires

$$
C>\frac{r-1}{r-2}.
\tag{6}
$$

More precisely, at $C=1/\alpha_r$, the difference between $\log h$
and $C\log(2D_r(h))$ is at least
$(\theta_r/\alpha_r)\log\log h-O_r(1)$ along the sequence. In particular

$$
D_4(h_j)\ll \frac{h_j^{2/3}}{(\log h_j)^{5/6}},\qquad
\log h_j-\tfrac32\log(2D_4(h_j))
\ge \tfrac54\log\log h_j-O(1).
\tag{7}
$$

Hence adding $\beta\log\log h$ to the right of (1) at $C=3/2$
still fails for every $\beta<5/4$. The estimate does not decide equality
at $\beta=5/4$.

For odd $r\ge3$ take $s=2r$. This gives the strict necessary condition
$C>(2r-1)/(2r-2)$. The same substitution with $s=r$ loses the factor $h_j$
in (4), since $(-1)^r-1=-2$. The odd-degree threshold remains undecided by
this construction. For $r=2$, no $C$ works. Starting at $(x,y)=(1,1)$,
the map $(x,y)\mapsto(5x+6y,4x+5y)$ preserves $3y^2-2x^2=1$ and
increases both entries, so $D_2(3y^2)=6$ along an unbounded sequence.

**What a fixed polynomial can achieve.** Suppose a nonconstant
$P\in\mathbb Q[T]$ has degree $d$ and
$P(P-1)=W^r V$ with polynomials $W,V\ne0$. At each root of $W$ of
multiplicity $k$, the derivative $P'$ vanishes to order at least
$rk-1\ge(r-1)k$. Thus $(r-1)\deg W\le d-1$ and

$$
\deg V\ \ge\ 2d-\frac{r(d-1)}{r-1}
=\alpha_r d+\frac r{r-1}
\qquad(r\ge3),
\tag{8}
$$

where $\alpha_r=(r-2)/(r-1)$ also for odd $r$. For even $r$, the
$j$-fold iterate of $(2T-1)^r$ attains this degree bound. Starting
with $P_0=T$, (4) multiplies the remaining polynomial $V_j$ by
$4Q(2P_j-1)$ and adds $2P_j-1$ to the factors of $W_j$.
Thus $\deg W_j=(r^j-1)/(r-1)$. This explains the limiting exponent
in (3). A degree bound on a polynomial gives no lower bound for the
power-free parts of all its integer values.

## 3. The factorial restriction and abc

**A disjoint quartic family.** Take $s=r=4$ and $h_0=16$. Then
$D_4(h_j)$ never equals $R_4(n)$ for any $n\ge4$. In fact

$$
h_{j+1}-1=8h_j(h_j-1)q(h_j),\qquad
q(h)=2h^2-2h+1,\qquad 2q(h)=(2h-1)^2+1.
$$

An odd prime dividing $q(h)$ admits an element of order four modulo
that prime, so it is $1\bmod4$. Initially $D_4(16)=15$. By induction the
only possible prime $3\bmod4$ in $D_4(h_j)$ is $3$. For $n\ge7$,
Erdős [§15, p. 491](https://users.renyi.hu/~p_erdos/1935-10.pdf#page=19)
gives a prime $p\equiv3\bmod4$ in $(n/2,n]$, by taking $\xi=n/2\ge3.5$.
Then $p>3$ and $v_p(N)=1$, so $p\mid R_4(n)$.
The three smaller products are $6,30,180$ for $n=4,5,6$. None is $15$.
For $j\ge1$ the prime $37$ occurs to exponent one in $D_4(h_j)$,
since $q(16)=481=13\cdot37$, and thereafter $h_j\equiv1\pmod{37}$
and $q(h_j)\equiv1\pmod{37}$. This excludes the smaller products too.

**A quantitative restriction on other seeds.** For any seed $h_0\ge2$
in the quartic iteration, every odd prime $3\bmod4$ in $D_4(h_j)$
already divides $D_4(h_0)$, with the same exponent. Thus (2) along
this sequence forces

$$
\prod_{\substack{n/2<p\le n\cr p\equiv3\bmod4}}p\ \mid\ D_4(h_0).
\tag{9}
$$

In particular $n$ is bounded for each fixed seed, by the preceding
prime theorem. More quantitatively, the logarithm of the product is
$n/4+O(n/\log n)$ as $n\to\infty$ by Bennett, Martin, O'Bryant and
Rechnitzer [Theorem 1.2, (1.12)](https://arxiv.org/abs/1802.00085),
applied at $n$ and $n/2$ with modulus $4$ and residue $3$. Even when
the seed varies this forces $\log h_0\ge n/8-O(n/\log n)$, since
$D_4(h_0)<h_0^2$.

**Matching every internal residue.** Fix any $n\ge4$, choose a prime
$P>n$, and instead take $h_0=NP$. Every odd prime dividing $h_0$
has the same valuation in $h_j(h_j-1)$ for all $j$. Indeed (4)
propagates that factor and $q(h_j)\equiv1$ at the prime since $h_j$
is zero or one there. At two, $q(h_j)$ is odd, so the valuation
increases by exactly three per step. Consequently, for $j=4,8,12,\ldots$,

$$
v_p(D_4(h_j))=v_p(R_4(n))\quad(p\le n),\qquad v_P(D_4(h_j))=1.
$$

These $h_j$ still satisfy (7), with the constant allowed to depend
on the seed. Hence even within this restricted family of matching
residues the endpoint fails. Moreover $h_j$ is a fourth power,
so $B=1$ and $P$ occurs just once in $A$. The polynomial
$T^4-A$ is Eisenstein at $P$. Irreducibility by itself does not
repair the endpoint. The factor $P$ is precisely why these examples
miss (2). They match exponents modulo four, with no assertion of
exact equality at two.

**Conditional upper bound.** Assume
[ordinary integer abc](../../lean/Brocard/Geometry/AbcFiniteness.lean).
For every $\varepsilon>0$ there is $K_\varepsilon>0$ such that
$u+v=w$ in pairwise coprime positive integers implies
$w<K_\varepsilon\operatorname{rad}(uvw)^{1+\varepsilon}$, where
$\operatorname{rad}$ multiplies the distinct prime divisors. For $r\ge3$,
put $D=D_r(h)$. We have

$$
\operatorname{rad}(h(h-1))\le Dxy
=D^{1-1/r}(h(h-1))^{1/r}<D^{1-1/r}h^{2/r}.
$$

Use abc on $(h-1)+1=h$. For $0<\varepsilon<(r-2)/2$ this gives

$$
h<K_\varepsilon^{r/(r-2-2\varepsilon)}
D^{(r-1)(1+\varepsilon)/(r-2-2\varepsilon)}.
\tag{10}
$$

Given any $C>(r-1)/(r-2)$ choose
$\varepsilon=(C(r-2)-(r-1))/(2C+r-1)$.
This lies in the required interval and gives precisely $C$ on $D$.
For $r=4$ it is $(2C-3)/(2C+3)$. Therefore, **assuming abc**, the
admissible coefficients in (1) for every even $r\ge4$ form exactly
the open interval $((r-1)/(r-2),\infty)$. The failed endpoint is
unconditional. No numerical abc constant is assumed.

Even a bound $\log h\le C'n+K'$ just on (2), for fixed $r\ge3$,
would imply Brown finiteness. Indeed $h>\sqrt{n!}/2$ at Brown points
and $n!\ge(n/2)^{\lfloor n/2\rfloor}$. Conversely (1) implies this
restricted bound since $R_r(n)\le\prod_{p\le n}p^{r-1}$ and the
logarithm of that product is $O_r(n)$ by the same prime estimate,
summing residues $1,3\bmod4$ and including $2$. Neither an unconditional
restricted bound nor a final numerical cutoff follows here.

## 4. Injectivity from the factorial quotient

**Residual products.** For every fixed $r\ge2$ the values $R_r(n)$
at distinct Brown indices are distinct. Indeed for any $n>k\ge4$ equality
is equivalent to $n!/k!$ being an $r$-th power, by subtraction of prime
exponents. By Erdős and Selfridge
[Theorem 1](https://users.renyi.hu/~p_erdos/1975-46.pdf#page=1)
this requires $n=k+1=t^r$. For even $r$ the last possibility can be
excluded directly. If $n=q^2$ and $k!+1=M^2$ then $M\ge q$ and

$$
(qM-1)^2<n!+1=q^2M^2-q^2+1<(qM)^2.
$$

For general $r$ use the reviewed project result
[C5.86](../../ai/C5.86.md), proved in
[PRO-11, §§1–6](2026-12-12-adjacent-determinants.md) with the
published prefix. The only adjacent
Brown indices are $4,5$, and their factorial quotient is $5$. This input
uses the published search of Berndt and Galway
[p. 41 at (2)](https://doi.org/10.1023/A:1009873805276) through
$10^9$ and a separate argument for larger indices. No larger search
report is needed.

For $r\ge3$ let

$$
C_{A,B}:\ BY^r-AX^r=Z^r,\qquad J_{A,B}=\operatorname{Jac}(C_{A,B}).
$$

Here $A,B$ are the canonical coefficients at $h=b$. The curve has
the rational point $[x:y:1]$. It is smooth since the three partial
derivatives cannot vanish together. Its genus is $g=(r-1)(r-2)/2$
by the [plane genus formula](https://stacks.math.columbia.edu/tag/0BYD).
The following comparisons concern rational isomorphisms of abstract
curves and rational isogenies of abelian varieties.

**Abstract curves for $r\ge4$.** Over $\overline{\mathbb Q}$ the
curves are diagonal rescalings of the Fermat curve. By Bolaños Ortiz,
Díaz and Romero Rojas
[Theorem 3.1 and the generators on p. 135](https://dialnet.unirioja.es/descarga/articulo/5752623.pdf#page=3),
every geometric automorphism of that curve is a permutation of coordinates
followed by diagonal scaling. Thus any isomorphism between the twists is
also such a projectivity. The complex classification applies in any
algebraically closed field of characteristic zero by embedding a
finitely generated field of definition of the curves and maps into
$\mathbb C$. The property that two coordinate ratios are constant
multiples of prescribed monomials descends since constancy of their
quotients is preserved and reflected by extending scalars.
If defined over $\mathbb Q$, the projectivity has a rational
matrix up to scalar. Indeed the projectivity is unique, since the fixed
locus of a nonscalar matrix is a finite union of proper projective
eigenspaces and cannot contain this irreducible nonlinear curve.
After normalizing one nonzero entry to one, all entries are fixed by
Galois conjugation.

The coefficient vectors $(-A,B,-1)$ therefore differ by a permutation,
rational $r$-th powers in the entries and a common factor. At each prime
the valuation vector modulo $r$ is either zero or has two zeros and one
nonzero residue. The common factor translates all three entries together.
It must have valuation zero modulo $r$, since the repeated entry has
to remain zero. Thus $v_p(AB)$ agrees modulo $r$ with $v_p(A'B')$,
and in fact agrees exactly since each is less than $r$.
The preceding residual argument proves injectivity for every $r\ge4$,
even when an odd exponent allows exchanging the two coefficients.

Below we strengthen this to an isogeny obstruction in every
degree $r\ge3$, including the cubics omitted by the automorphism argument.
The case $r=2$ is genuinely different. Each Brown conic has a rational
point, so projection from that point parametrizes it by a projective line.

### The point fields also distinguish all Brown indices

At a Brown index set $u=a/b$ and
$L_n=\mathbb Q(\gamma)$ with $\gamma=u^{1/r}>0$. A prime
$n/2<p\le n$ occurs once in $N$. Use the prime from §3 for $n\ge7$,
and $3,5,5$ at $n=4,5,6$. Thus $v_p(u)=\pm1$ and either $\gamma$
or its inverse satisfies a degree $r$ Eisenstein equation over
$\mathbb Q_p$. In particular $[L_n:\mathbb Q]=r$.

**Positive radicals.** Call a positive real number a radical if some
positive integral power is rational. Work modulo multiplication by
positive rationals. A radical $\eta$ whose class has order $d$ has
degree exactly $d$. In fact, if its degree is $e$, all conjugates
have absolute value $\eta$, so the absolute norm is $\eta^e$.
Thus $d\mid e$, while $T^d-\eta^d$ gives $e\le d$. In particular
every irrational radical has trace zero, also in any larger number
field, by the coefficient of $T^{d-1}$.

Radicals in distinct classes are linearly independent over $\mathbb Q$.
Divide a proposed relation by each term's radical in turn and take
the trace to isolate its coefficient. It follows that if finitely many
radicals generate a field $L$ and their classes generate a finite
group $\Gamma$, then

$$
[L:\mathbb Q]=|\Gamma|.
$$

Indeed one representative from each class, formed as a product of the
generators and their inverses, gives a basis. Their span is closed under
multiplication and is a field by finite dimensionality. No other radical
class occurs in $L$, by the same independence. In particular every
radical in $\mathbb Q(\gamma)$ is $q\gamma^i$ for some positive rational
$q$ and $0\le i<r$.

**Subfields.** For each $d\mid r$ there is exactly one subfield of
$L=\mathbb Q(\gamma)$ of degree $d$, namely $\mathbb Q(\gamma^{r/d})$.
To see this take any intermediate field $K$ and put $\zeta=e^{2\pi i/r}$.
Let $S$ consist of the $j$ modulo $r$ for which the embedding
$\sigma_j:\gamma\mapsto\zeta^j\gamma$ fixes $K$. Write

$$
\operatorname{Tr} _ {L/K}(\gamma^i)=\gamma^i z,\qquad
z=\sum_{j\in S}\zeta^{ij}.
$$

Then $z\in L\cap\mathbb Q(\zeta)$ is real, and all its conjugates
are real since cyclotomic automorphisms commute with complex conjugation.
If $z\ne0$, for each $j\in S$ we have $\sigma_j(z)=\zeta^{-ij}z$
since the trace is fixed. Hence $\zeta^{ij}=\pm1$ for every $j\in S$,
giving $z\in\mathbb Z$. Thus each trace is an integer multiple of
the corresponding power. The traces span $K$ over $\mathbb Q$, since
on $K$ itself the trace is multiplication by $[L:K]$. It follows that
$K$ is generated by powers of $\gamma$. Taking the greatest common
divisor $g$ of their exponents and $r$ gives $K=\mathbb Q(\gamma^g)$
by Bézout's identity, of degree $r/g$ by the radical argument.

For even $r$ the only quadratic subfield of $L_n$ is therefore
$\mathbb Q(\sqrt N)$, since $\gamma^{r/2}=\sqrt N/b$.
Two isomorphic real quadratic fields have equal squarefree radicands,
as is seen by squaring a linear combination of $1$ and a square root.
Injectivity of $R_2$ distinguishes these fields $L_n$ up to rational
isomorphism.

Now fix **odd** $r\ge3$. Suppose $n>k$ give isomorphic fields, using
subscripts for the corresponding data. Within the real numbers these
fields coincide because $T^r-u_k$ has only one real root. Applying
the radical argument gives $\gamma_k=q\gamma_n^i$ with $0<i<r$.
Moreover $\gcd(i,r)=1$, since otherwise the power of $\gamma_k$
with exponent $r/\gcd(i,r)<r$ would be rational.

The prime $p$ in $(n/2,n]$ used above must satisfy $p\le k$.
Otherwise $0=v_p(u_k)\equiv i v_p(u_n)=\pm i\pmod r$.
Now $p>k/2$ implies $v_p(u_k)=\pm1$ too, whence $i\equiv\pm1\bmod r$.
After absorbing a factor $\gamma_n^r$ into $q$ if needed, we have
one of

$$
q^r=u_k/u_n,\qquad q^r=u_k u_n.
$$

Since $u_j=1-1/b_j$ increases with the index, both choices satisfy
$0<q<1$ and $1-q^r<2/b_k$. The reduced denominator of $q^r$ is at
most $b_k b_n$. If $q$ has reduced denominator $v$, then

$$
(b_k b_n)^{-1/r}\le1/v\le1-q\le1-q^r<2/b_k.
$$

This forces $b_n>b_k^{r-1}/2^r\ge b_k^2/8$, as $b_k\ge3$.

If $k\ge100$, Nagura's [theorem, p. 180, case 5](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=4)
gives a prime between $5n/6$ and $n$, hence $k>5n/6$ by the same
valuation argument. Consequently $n!\le k!(2k)^{k/5}$, so

$$
\frac{(k!)^2}{n!}\ge
\frac{(k/2)^{k/2}}{(2k)^{k/5}}=(k^3/128)^{k/10}>1024.
$$

Here at least $k/2$ factors of $k!$ are at least $k/2$. This gives
$b_n<\sqrt{n!}<k!/32<b_k^2/8$, a contradiction.
For $k<100$ we already know $n<2k<200$. The [project's P3](../../ai/P3.md)
leaves only $4,5,7$ in that range. In each possible pair there is a
prime in $(n/2,n]$ above $k$, namely $n=5$ or $7$ itself. This concludes
the proof.

In particular, even if the two exponents differ, the ratio fields at
distinct Brown indices have **no isomorphic subfields of degree above
one**. Indeed by the trace argument any common degree $d>1$ would give
an isomorphism between the two degree $d$ ratio fields. The two
fields are even **linearly disjoint**. Their cyclic groups of radical
classes have trivial intersection since a common nonidentity class
would give a common irrational radical. Thus the group generated
together has order the product of the two degrees, and the compositum
has exactly that degree.

### A field test for a perfect-power neighbor

Still at a Brown index, put $M_n=\mathbb Q(N^{1/r})$ using the positive
root. The same terminal prime proves $[M_n:\mathbb Q]=r$. For $s=r/\gcd(r,2)$
we have

$$
L_n\simeq_{\mathbb Q}M_n
\quad\Longleftrightarrow\quad
a\text{ or }b\text{ is a perfect }s\text{-th power}.
$$

Indeed any rational isomorphism into the real field $L_n$ sends
$N^{1/r}$ to itself up to sign, so these two subfields of $\mathbb R$
must coincide. Applying the radical argument to $N^{1/r}$ in $L_n$ gives
$N=q^r u^i$. At the terminal prime $v_p(N)=1$ and $v_p(u)=\pm1$,
so $i\equiv\pm1\bmod r$. Thus $N/u=b^2$ or $Nu=a^2$ is a rational
$r$-th power, equivalent by prime exponents to the indicated condition.
Conversely either such power gives $N^{1/r}$ as a rational multiple
of $\gamma$ or $\gamma^{-1}$ and proves equality. For $r=4$ the test
detects exactly a square neighbor. It fails at $4,5$ and holds at $7$
because $b=36$.

In fact, for $t>1$ let $g(t)$ be the greatest common divisor of its
positive prime exponents and put $G=\max(g(a),g(b))$. Both neighbors
exceed one and the one receiving a terminal prime has $g(t)=1$.
The intersection inside the real numbers is exactly

$$
L_n\cap M_n=\mathbb Q(N^{1/d}),\qquad d=\gcd(r,2G).
$$

By the subfield argument the two fields have a common subfield of
degree $d'\mid r$ precisely when their positive $d'$-th-root fields
coincide. For $d'>1$ the preceding test in degree $d'$ says exactly
$d'\mid 2G$, and this holds trivially for $d'=1$. The degree $d$
therefore occurs and contains all common subfields. This measures the
largest perfect-power exponent visible at the chosen degree.
By counting the radical classes in the intersection and the product,
one also gets

$$
[L_n M_n:\mathbb Q]=r^2/d,\qquad
[\mathbb Q(a^{1/r},b^{1/r}):\mathbb Q]=r^2/\gcd(r,G).
$$

For the second identity, coprimality makes the two radical groups
independent, with orders $r$ and $r/\gcd(r,G)$. These formulas do not
compute $G$ from the index alone.

The same absence of common subfields holds between two product fields
$M_n,M_k$ at distinct Brown indices. Reduce again to equal degrees
$r\ge2$ by the trace argument. For $n>k$ an isomorphism would give
$N_k=q^r N_n^i$, where $N_j=j!/4$ and $0<i<r$, by the radical
argument applied to the positive real roots. A prime in $(n/2,n]$
forces $p\le k$ and then $i=1$. Hence $R_r(n)=R_r(k)$, impossible.
The same class count proves linear disjointness across distinct
indices for the product fields, also in unequal degrees.

### Isogeny classes in all degrees from three on

Fix two distinct Brown indices $n,k$ and a degree $r\ge3$. At each
index we may replace $A,B$ by $a,b$ because the rescaling by $x,y$
is rational. Denote the two curves by $C_n,C_k$. Let $E/\mathbb Q$
be any finite abelian extension, and put $K=E(\zeta_{2r})$, with
$\zeta_{2r}$ a primitive $2r$-th root of unity. There is a set of
good primes $p$ splitting completely in $K$ with

$$
\operatorname{card}C_n(\mathbb F_p)\not\equiv\operatorname{card}C_k(\mathbb F_p)\pmod{r^2}.
\tag{11}
$$

Its Dirichlet density is at least $1/([K:\mathbb Q]r^4)$.
The Jacobians therefore cannot be isogenous over $E$. In particular
this distinguishes the abstract curves even over the maximal abelian
extension. Any proposed isogeny or isomorphism there would use only
finitely many coefficients and descend to a finite abelian extension.

**Why point counts suffice.** Away from primes dividing $2rN_nN_k$
the plane models are smooth, and the Jacobians have good reduction
with fibers the Jacobians of the reductions
([Milne, §8, pp. 27–28](https://www.jmilne.org/math/xnotes/JVs.pdf#page=28)).
An isogeny over $E$ identifies the rational $\ell$-adic Tate modules
as Galois representations. A finite kernel gives zero kernel on
the inverse limit of $\ell$-power torsion, and the dimensions agree.
At a split prime in $E$ the local field is $\mathbb Q_p$.
For $\ell\ne p$ the identification therefore preserves the Frobenius
traces of the reductions by Serre and Tate
[Theorem 1 and Lemma 2](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf#page=5).
Each curve count is $p+1$ minus the corresponding trace by
[Milne, Theorem 11.1](https://www.jmilne.org/math/xnotes/JVs.pdf#page=35).

**The three boundary conditions.** At a prime splitting in $K$ and
outside the excluded set, $\mathbb F_p$ contains all $2r$-th roots of
unity, so $-1$ is an $r$-th power. At $XYZ\ne0$, independently scaling
$X,Y$ by $r$-th roots of unity gives free orbits of size $r^2$.
At $X=0$, $Y=0$, $Z=0$ the numbers of points are respectively $r$
times the indicators that $b$, $a$, $a/b$ are $r$-th powers modulo $p$.
These three boundary sets are disjoint.

Let $F$ be $K$ with the positive $r$-th roots of $a_n,b_n,a_k,b_k$
adjoined. It is Galois over $\mathbb Q$, since $K$ is Galois and
contains the $r$-th roots of unity. Each $\sigma\in H=\operatorname{Gal}(F/K)$
acts on the chosen radicals by multiplication by roots of unity.
Thus $H$ is an abelian subgroup of $\mu_r^4$, where $\mu_r$ denotes
the group of $r$-th roots of unity. For a positive rational product
$z$ of integer powers of the four neighbors put

$$
\chi_z(\sigma)=\sigma(z^{1/r})/z^{1/r},
\qquad I_z(\sigma)=\mathbf1_{\chi_z(\sigma)=1}.
$$

These are characters and their kernel indicators, and
$\chi_{z_1z_2}=\chi_{z_1}\chi_{z_2}$. Exclude also the finitely many
primes ramified in $F$. For Frobenius $\sigma\in H$ over $p$, the
indicator is exactly the $r$-th-power test at $p$. Indeed the roots
of $T^r-z$ reduce distinctly and Frobenius fixes one precisely when it
fixes all, since it fixes $\mu_r$. Thus the residue of the count divided
by $r$, modulo $r$, is

$$
S_j(\sigma)=I_{a_j}(\sigma)+I_{b_j}(\sigma)+I_{u_j}(\sigma)
\pmod r,\qquad j=n,k.
$$

The indicators are invariant under conjugation by
$\operatorname{Gal}(F/\mathbb Q)$, since $z$ is rational and fixing
all the roots is conjugation invariant. By the Chebotarev density
theorem [Sutherland, Theorem 28.9](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6),
if a single $\sigma\in H$ gives different residues then the desired set
has density at least $1/[F:\mathbb Q]\ge1/([K:\mathbb Q]r^4)$.
It remains to show that such an element exists.

**What abelian extensions can hide.** For any product $z$ as above,
$\chi_z=1$ as a character implies $z^{1/r}\in K$. Every conjugate of
this real element is real, since complex conjugation is central in the
abelian group of $K/\mathbb Q$. Hence its square is rational, and it
is itself rational for odd $r$. In particular $z$ is a rational
$s$-th power with $s=r/\gcd(r,2)$. This implication alone suffices.

**Degree three.** For each $\sigma$ write
$\chi_a(\sigma)=\zeta^i,\chi_b(\sigma)=\zeta^j$ with $i,j$ modulo
three. The sum of the three indicators is zero modulo three exactly
when $i+j=0$. Indeed either both vanish, or both are nonzero and
opposite. Otherwise precisely one of $i=0,j=0,i=j$ holds.
Thus equality of the residues for every $\sigma$ would give equal
kernels for $\chi_{N_n},\chi_{N_k}$. Both have order three by the
terminal prime and the preceding power test. So they are powers of
each other, as both factor faithfully through the same cyclic quotient.
It follows that $N_k/N_n^i$ is a rational cube for some $i=1,2$.
This would identify the degree-three product fields, impossible by
the product-field comparison above.

**All $r\ge4$.** The three-indicator sum takes values between zero and
three, so the residues determine the sums exactly. Equality everywhere
would give equality of the two multisets of cyclic character subgroups

$$
\big\lbrace\langle\chi_{a_j}\rangle,\langle\chi_{b_j}\rangle,
                  \langle\chi_{u_j}\rangle\big\rbrace,\qquad j=n,k.
$$

To see this, the indicator of the kernel of a character $\chi$ is
$|\langle\chi\rangle|^{-1}\sum_{\psi\in\langle\chi\rangle}\psi$
by the geometric sum. Distinct characters are linearly independent,
since the sum of any nontrivial character over $H$ vanishes by
translation. In a purported difference of multisets choose a cyclic
subgroup maximal under inclusion with different multiplicity.
The coefficient of a generator detects this difference divided
by its order, because all larger multiplicities have canceled.
This proves the assertion, including repetitions and trivial characters.

One can now identify the ratio subgroup without knowing which
neighbor receives which prime. To a cyclic subgroup generated by
$\chi_z$ associate the set of primes where $s\nmid v_p(z)$.
This is well defined. If two generators give the same subgroup,
each is an integer power of the other, so the corresponding rational
numbers are powers of each other modulo rational $s$-th powers by
the abelian-extension test. Their sets agree by both inclusions.
At each index the two neighbor sets are disjoint and the ratio set
is their union. The latter is nonempty because it contains a terminal
prime. If both neighbor sets are nonempty the ratio is the unique
subgroup with the full set. If one set is empty, the ratio subgroup
could match a neighbor subgroup with the full set at the other index.
That neighbor is the ratio or its inverse **modulo rational $s$-th
powers**, because the other neighbor has empty set and so is an
$s$-th power. In every case the multiset equality gives
$u_k/u_n^i\in(\mathbb Q^\times)^s$ for some integer $i$. Hence
$\mathbb Q(u_k^{1/s})\subseteq\mathbb Q(u_n^{1/s})$ using positive
roots. Both fields have degree $s\ge2$ and are distinct by the
ratio-field comparison above. The contradiction proves (11).

### Extension degrees

The same method gives a divisibility condition over an **arbitrary**
number field $T$ of definition of an isogeny between the two Jacobians.
With $s=r/\gcd(r,2)$, one must have

$$
s\mid[T:\mathbb Q].
$$

In fact, for the Galois closure $T^\ast$ the commutator subgroup of
$\operatorname{Gal}(T^\ast/\mathbb Q)$ contains an element of order
divisible by $s$.

**Proof.** First take $K=\mathbb Q(\zeta_{2r})$ and $F,H$ as above.
Let $U=\operatorname{Gal}(F/(F\cap T))\cap H$.
Each $\sigma\in U$ lifts to an automorphism of $FT^\ast$ fixing
$T$. Indeed the image of $\operatorname{Gal}(FT^\ast/T)$ in
$\operatorname{Gal}(F/\mathbb Q)$ has fixed field $F\cap T$.
Chebotarev gives unramified good primes having this lift as Frobenius
at a chosen place. Such a prime splits in $K$ and has a degree-one
place in $T$, since its decomposition group fixes $T$.
Therefore the count comparison applies and $S_n=S_k\bmod r$ on $U$.

For any intermediate subgroup $U\subseteq H$ on which this congruence
holds, let $d$ be the exponent of $H/U$, the least positive integer
killing every class. A character $\chi_z$ trivial on $U$ satisfies
$\chi_{z^d}=1$ on $H$, so $z^d$ is a rational $s$-th power. Equivalently
$z$ is a rational $t$-th power for $t=s/\gcd(s,d)$.
If $t>1$, the very same comparison on $U$ gives a contradiction.
For $r=3$ we have $t=3$ and both product characters on $U$ still
have order three. For $r\ge4$ use the multiset argument on $U$,
testing valuations modulo $t$ in place of $s$. The terminal prime
still makes the ratio set nonempty, and the degree $t$ ratio fields
would coincide. Thus $s\mid d$.

In the first application $d$ divides
$[H:U]=[K(F\cap T):K]$. To bound this index by divisibility,
write $L=F\cap T$. Since $K/\mathbb Q$ is Galois,
$[KL:K]=[L:K\cap L]$, which divides $[L:\mathbb Q]$ and hence
$[T:\mathbb Q]$. This proves the first assertion.

Now take $E$ equal to the maximal abelian subextension of
$T^\ast/\mathbb Q$, with $K=E(\zeta_{2r})$, and form $F,H$ afresh.
Apply the argument with $T^\ast$ in place of $T$, so that
$H/U\simeq\operatorname{Gal}(K(F\cap T^\ast)/K)$.
This group embeds by restriction into
$\operatorname{Gal}((F\cap T^\ast)/E)$, since both $F,T^\ast$
are Galois and contain $E$. The latter group is a quotient of
$\operatorname{Gal}(T^\ast/E)$, the commutator subgroup.
The finite abelian group $H/U$ has an element of order its exponent
by combining elements of maximal prime-power orders. Lifting its
image proves the assertion.

**Sharpness in degree three.** When $r=3$ the least field degree
is exactly three. Put $D=N_n/N_k$, and over the algebraic closure
rescale $X,Y$ by $\alpha=(a_n/a_k)^{1/3}$ and
$\beta=(b_n/b_k)^{1/3}$ to map $C_n$ to $C_k$. For a cubic the form
$dX/(bY^2)$ spans the regular differentials. At $Y=0$ it equals
$dY/(aX^2)$, and at infinity $1/X$ is a parameter and $Y/X$ a unit,
so it is regular everywhere. Pullback multiplies this basis by
$\alpha\beta=D^{1/3}$. By [Milne, Proposition 2.2](https://www.jmilne.org/math/xnotes/JVs.pdf#page=6)
the induced Jacobian isomorphism has the same pullback factor.
All its conjugates fixing $D^{1/3}$ therefore have the same differential.
They coincide because a nonzero homomorphism between elliptic curves
in characteristic zero is an isogeny with nonzero differential.
The isomorphism descends to $\mathbb Q(D^{1/3})$, a cubic field by
the residual argument. In every degree the two coordinate
rescalings give an upper bound $r^2$ for the least degree.

### Comparison with the control in every degree

Compare $C_{a,b}$ to $C_{N,1}$ at the **same** Brown index, where
$N=ab$. The latter curve serves as the control in PRO-08, §16.1.
In degree three the Jacobians are isomorphic over $\mathbb Q$ by
the differential argument above with $D=1$. Both curves have rational
points. In degree $r\ge4$ the following are equivalent, with
$s=r/\gcd(r,2)$.

1. The Jacobians become isogenous over an abelian extension of
   $\mathbb Q$.
2. The curves become isomorphic over such an extension.
3. One of $a,b$ is a perfect $s$-th power.
4. The two degree $r$ fields $L_n,M_n$ coincide.

Indeed, for the first implication toward condition 3, put the field
of definition into $K$ as above. Apply the character comparison with
one coefficient pair $(N,1)$. The corresponding multiset of cyclic
subgroups contains the trivial subgroup. For the other pair the ratio
character cannot be trivial because of the terminal prime. Thus either
$\chi_a$ or $\chi_b$ is trivial, forcing condition 3. Conversely if
$b$ is an $s$-th power, it has an $r$-th root $t$ in a field of
degree at most two. The change $(X,Y)\mapsto(X/t,tY)$ identifies
the curves. If $a$ is an $s$-th power, adjoin also $\zeta_{2r}$,
so that $-a$ has an $r$-th root $t$. Then use
$(X,Y)\mapsto(Y/t,tX)$. Both extensions are abelian since a compositum
of abelian extensions is abelian. Condition 2 implies condition 1 by
functoriality, and the point-field calculation gives the last
equivalence.

There is a corresponding degree bound for an isogeny over an arbitrary
number field $T$, still in degree $r\ge4$. Recall $G=\max(g(a),g(b))$.
Then

$$
\frac{s}{\gcd(s,G)}\mid[T:\mathbb Q].
$$

Indeed take $K=\mathbb Q(\zeta_{2r})$ and apply the extension argument
to the pair and its control. On $U$ one of the three characters of
the pair must be trivial because of the control's trivial character.
Hence one of $a,b,u$ is a rational $t$-th power where
$t=s/\gcd(s,d)$ and $d$ is the exponent of $H/U$. If $t>1$ the
terminal prime excludes $u$, so $t\mid G$. This divisibility also
holds for $t=1$. Consequently $s\mid dG$ and the bound follows
since $d\mid[T:\mathbb Q]$.

In particular for **odd** $r\ge5$ the least degree is exactly
$r/\gcd(r,G)$, already for a curve isomorphism. Use the given
coordinate changes and the neighbor with exponent gcd $G$.
The required root of $b$ or $-a$ generates that degree by the radical
count, since an odd root commutes with negation.

**A fixed-degree consequence.** For each fixed integer $s\ge3$,
neither neighbor at a sufficiently large Brown index can be an
$s$-th power. This uses the reviewed project estimate
[B8.23](../../branches/B-modular.md#b823-joint-fixed-modulus-valuation-mass-derived)
with valuation modulus $s$, residue zero, trivial prime progression
and full band. With $e_p=v_p(N)$ it gives

$$
\sum_{p\le n,\ s\mid e_p} e_p\log p
=\left(\frac1s+o(1)\right)\log N.
$$

An $s$-th-power neighbor could only receive primes from that sum by
coprimality. But both $\log a$ and $\log b$ are
$\tfrac12\log N+O(1)$ since $1<b/a\le2$. This gives the contradiction,
extending the fourth-power argument in
[E3.33](../../branches/E-frey-odd-neutrality.md#e333-asymptotically-sharp-exponent-three-for-all-large-hypothetical-brown-indices).
Only B8.23 is needed as input here. Thus at each fixed $r\ge5$
the Jacobians eventually stay nonisogenous over every abelian
extension. No effective threshold or uniformity in $r$ follows.
For odd $r\ge5$ the least degree is eventually $r$, since the
finitely many odd primes dividing $r$ can each serve as $s$ in
the mass estimate, excluding any common factor of $r$ and $G$.
For $r=4$ the corresponding mass estimate with $s=2$ does not
give a contradiction.

## 5. The full quartic conductor

Fix $r=4$. Compare the consecutive coefficients $a,b=a+1$ and the
coefficients $N,1$ of the curve $Y^4-NX^4=Z^4$. Write their Jacobians
as $J_{a,b}$ and $J_{N,1}$, with $N=ab$ for the comparison.
The first is isomorphic to $J_{A,B}$ by rescaling $X,Y$ by $x,y$.
The second also makes sense for an arbitrary positive $N$.
Write $f_p(J)=v_p(\operatorname{cond} J)$ and $e=v_2(N)$.

For **every** $a\ge1$ the exponents at two are

| Condition | $f_2(J_{a,b})$ | $f_2(J_{N,1})$ |
|---|---:|---:|
| $e=1$ | 21 | 22 |
| $e\ge3$ odd | 22 | 22 |
| $e\ge2$ even | 16 | 16 |

The last column holds for arbitrary even $N$ and also gives $16$ at
$e=0$. At an odd prime $p$, both columns have the same formula

$$
f_p=2(4-\gcd(4,v_p(N))).
\tag{12}
$$

### Three elliptic factors

For either coefficient pair $(U,V)$ use
$E_c:\ v^2=u^3+cu$ and the rational isogeny

$$
J_{U,V}\ \sim_{\mathbb Q}\space
E_{-U^2V}\times E_{UV^2}\times E_{-UV}.
\tag{13}
$$

For clarity, the following verifies the signs in
[PRO-08, (14.9)](2026-12-12-pro-08-integral-points.md).
The three rational maps on $VY^4-UX^4=1$ have coordinates

$$
(UVY^2,U^2V X^2 Y),\quad
(UVX^2,UV^2 X Y^2),\quad
(-UX^2/Y^2,-UX/Y^3).
$$

Substitution gives the equations in (13). These maps extend on the
smooth projective curve by [Stacks, Lemma 53.2.2](https://stacks.math.columbia.edu/tag/0BXX).
With $\Omega=dX/(VY^3)$, their pullbacks of $du/(2v)$ are
$X\Omega,Y\Omega,\Omega$, respectively, by $VY^3dY=UX^3dX$.
These are regular. At $Y=0$ we have $\Omega=dY/(UX^3)$, while at
infinity $1/X$ is a parameter and $Y/X$ a unit, so $\Omega$ vanishes
to order one. Independence follows from the absence of a linear
relation between $1,X,Y$ on a plane quartic. Thus they form a basis.
Both curves have a rational point, namely $[1:1:1]$ for consecutive
coefficients and $[0:1:1]$ for $(N,1)$. Translate the image of the
chosen point to zero. The universal property of the Jacobian gives
a homomorphism to the product with an isomorphism on differentials
([Milne, Propositions 6.1 and 2.2](https://www.jmilne.org/math/xnotes/JVs.pdf#page=19)).
The kernel has zero tangent space and is finite. Both sides have
dimension three, proving (13) by [Milne, Proposition 8.1](https://www.jmilne.org/math/xnotes/AVs.pdf#page=12).

### Exact degrees for quartic isogenies

The three elliptic factors also make the field question of §4
explicit. For two coefficient pairs $(a_j,b_j)$, with labels
$j=n,k$, take either consecutive positive neighbors or a pair
$(N,1)$ as above. Write $c_j=(-a_j,b_j,-1)$, $N_j=a_jb_j$.
For each permutation $\pi$ of $1,2,3$ set

$$
v_i=\frac{c_{n,i}}{c_{k,\pi(i)}},\qquad
R=\prod_i v_i=N_n/N_k,\qquad
A_\pi=v_1/v_3,\quad B_\pi=v_2/v_3.
$$

Over a field $T$ of characteristic zero the two Jacobians are isogenous **if and
only if** for at least one permutation both $A_\pi,B_\pi$ are fourth
powers in $T(\mathrm i)$, where $\mathrm i^2=-1$. Equivalently the
curves are isomorphic over $T(\mathrm i)$, by the monomial description
in §4 applied over this field. Indeed normalizing the third coordinate
multiplier to one leaves the first two multipliers with fourth powers
$A_\pi,B_\pi$.

**Elliptic test.** First, $E_c,E_{c'}$ are isogenous over $T$ exactly
when $c'/c$ is a fourth power in $T(\mathrm i)$. To see necessity we
check the geometric endomorphisms. Their rational algebra injects by
the differential into an algebraic closure of $T$, since any nonzero
endomorphism is a separable isogeny. It is therefore commutative
and contains $\mathbb Q(\mathrm i)$ via the automorphism
$(u,v)\mapsto(-u,\mathrm i v)$, whose square is negation.
There is no room for more. By
[Milne, Remark 8.4 and Theorem 12.5](https://www.jmilne.org/math/xnotes/AVs.pdf#page=21)
the algebra after extending scalars to $\mathbb Q_3$ embeds into the
endomorphisms of a two-dimensional Tate space. This space is a line over
$\mathbb Q_3(\mathrm i)$, since $-1$ is nonsquare modulo three.
The commuting algebra is thus contained in that quadratic field.
This proves equality over $\mathbb Q$. In particular all geometric
endomorphisms are fixed over $T(\mathrm i)$, since the rational
algebra is fixed and the endomorphism group is torsion-free.

For $\lambda^4=c'/c$ the isomorphism
$f_\lambda:(u,v)\mapsto(\lambda^2u,\lambda^3v)$ identifies the two
curves. If an isogeny $g:E_c\to E_{c'}$ is defined over $T$,
$f_\lambda^{-1}g$ is fixed over $T(\mathrm i)$. It is surjective, so
$f_\lambda$ is fixed too. This forces $\lambda\in T(\mathrm i)$.
Conversely suppose $\lambda$ belongs to that field. If $\mathrm i\in T$
we are done. Otherwise let $\tau$ be its nontrivial automorphism over
$T$. The sum $f_\lambda+\tau f_\lambda$ descends to $T$ and is an
isogeny if nonzero. If zero, compose $f_\lambda$ on the target with
$(u,v)\mapsto(-u,\mathrm i v)$. The two sign changes cancel and this
isomorphism descends. Here invariance gives descent directly by taking
the fixed coordinate functions in the quadratic extension of the
function field over $T$.

**Matching the factors.** Using (13) in either direction is legitimate
since an isogeny admits a reverse isogeny over the same field
([Milne, just after Proposition 8.1](https://www.jmilne.org/math/xnotes/AVs.pdf#page=12)).
An isogeny between the products has a matrix of homomorphisms of
elliptic curves. Its differential is invertible, so the determinant
expansion gives a permutation matching all three pairs by nonzero
homomorphisms, hence isogenies. Conversely such a matching suffices.
The coefficients in (13) are precisely $N_jc_{j,i}$, so for a given
matching the elliptic test asks that all $Rv_i$ be fourth powers in
$T(\mathrm i)$. Taking ratios gives the stated test. Conversely if
$A_\pi,B_\pi$ are fourth powers, so is $Rv_3=v_3^4A_\pi B_\pi$,
and hence all three $Rv_i$ are fourth powers.

**Least degree over the rationals.** Now take $T$ a number field.
Replace any negative entry of $(A_\pi,B_\pi)$ by
its product with $-4$, obtaining positive numbers $A',B'$. This keeps
the same test since $(1+\mathrm i)^4=-4$. Put

$$
F_\pi=\mathbb Q(\sqrt[4]{A'},\sqrt[4]{B'}),\qquad
m_\pi=\operatorname{card}\langle A',B'\rangle
\quad\text{in }\mathbb Q_{>0}^{\times}/(\mathbb Q_{>0}^{\times})^4 .
$$

By the radical count of §4, $[F_\pi:\mathbb Q]=m_\pi$, computable by
adding two valuation vectors modulo four. If the matching works over
$T$, the field $T(\mathrm i)$ contains $F_\pi$ since it contains
all four choices of each root. The latter field is real, so

$$
m_\pi=[F_\pi(\mathrm i):\mathbb Q(\mathrm i)]
\ \mid\ [T(\mathrm i):\mathbb Q(\mathrm i)]\ \mid\ [T:\mathbb Q].
$$

Conversely $T=F_\pi$ works for that matching. Thus $\min_\pi m_\pi$
is the least field degree for an isogeny. All the $m_\pi$ are powers
of two dividing $16$, so the minimum divides every possible degree.
At distinct Brown indices it belongs to $\lbrace4,8,16\rbrace$ by §4, since
degree one or two would be abelian.

Here is a short certificate for the three known pairs. Order the
permutations by the strings $\pi(1)\pi(2)\pi(3)$ in the header.

| $(k,n)$ | $123$ | $132$ | $213$ | $231$ | $312$ | $321$ |
|---|---:|---:|---:|---:|---:|---:|
| $(4,5)$ | $2$ | $18$ | $-3$ | $-12$ | $9$ | $4$ |
| $(4,7)$ | $12$ | $108$ | $-18$ | $-72$ | $54$ | $24$ |
| $(5,7)$ | $6$ | $216$ | $-36/5$ | $-180$ | $216/5$ | $30$ |

The entries are $B_\pi$. The prime $n$ itself has valuation one in
$A_\pi$ and zero in $B_\pi$ because it divides $a_n$ exactly once and
neither earlier neighbor. Thus $m_\pi$ is four times the order of
$B'$ modulo fourth powers. That order is four except at $9,4$ in
the first row, where it is two. The minima are $8,16,16$.
For the first pair permutation $321$ has $(A_\pi,B_\pi)=(10,4)$.
For the other two, permutation $123$ gives $(35/2,12)$ and $(7,6)$.
These positive entries realize the minima, so even the curves become
isomorphic over the displayed real radical fields. No smaller field
can suffice since a curve isomorphism induces a Jacobian isomorphism.

### Isogeny to the control curve

For the comparison of $(a,b)$ with $(N,1)$ where $N=ab$, the product
$R$ is one. Hence the test over $T$ requires that the entries of
$(-a,b,-1)$ and $(-N,1,-1)$ match modulo fourth powers in
$T(\mathrm i)$. Cancel the common last entry. The products of the
remaining entries agree, so the two Jacobians are isogenous over $T$
if and only if **$b$ or $-a$ is a fourth power in $T(\mathrm i)$**.
Likewise the curves are isomorphic over $T$ exactly when one of the
same entries is a fourth power in $T$. For the latter assertion the
common scale in the monomial description has cube a fourth power
because the products agree. Thus it too is a fourth power.

If $\mathrm i\notin T$, an element of $T^\times$ is a fourth power
in $T(\mathrm i)$ exactly when it is a fourth power or $-4$ times
a fourth power in $T$. Indeed a fourth root $\lambda$ has
$\tau(\lambda)/\lambda$ in $\lbrace1,-1,\mathrm i,-\mathrm i\rbrace$.
The corresponding solutions lie on the $T$-lines generated by
$1,\mathrm i,1-\mathrm i,1+\mathrm i$, respectively, as one sees
by writing $\lambda=x+\mathrm i y$. This proves the criterion.

**Global comparison.** Over $\mathbb Q$ the curves are isomorphic
exactly when $b$ is a fourth power. The Jacobians are isogenous
exactly when $b$ is a fourth power or $a$ is four times a fourth
power. At Brown indices the second alternative is impossible.
In fact $a$ cannot even be a square. If it were, then no prime
$3\bmod4$ could divide $b=a+1$, while any such prime in $a$
would have even valuation. A terminal prime $3\bmod4$ contradicts
this for $n\ge7$ by §3, and $a=2,5$ at $n=4,5$.
The case $n=6$ is excluded by $26^2<721<27^2$.
By the fixed-degree consequence above with $s=4$, the two Jacobians
are therefore nonisogenous over $\mathbb Q$ at all sufficiently large
Brown indices, even though their conductors agree.

More precisely, at a Brown index let $m_b$ be the order of $b$ modulo
rational fourth powers. Both the least field degree for a curve
isomorphism and that for a Jacobian isogeny to the control are $m_b$.
Indeed $\mathbb Q(\sqrt[4]b)$ has degree $m_b$ and suffices. For a
Jacobian isogeny over $T$, the field $T(\mathrm i)$ must contain a
fourth root of $b$ or of $4a$. The latter positive integer is
nonsquare, of order four modulo fourth powers. The degree argument
above shows that $m_b$ divides $[T:\mathbb Q]$ in either case.
Thus the least degrees at $4,5,7$ are $4,4,2$. Also the quartic
point-field test in §4 reduces at Brown indices to $b$ being a square.

**Local comparison.** At two, over $\mathbb Q_2$, a unit is a fourth
power exactly when it is $1\bmod16$. Necessity follows by squaring
an odd square, and sufficiency follows by two successive square-root
lifts as in §6. Also $-1$ is nonsquare modulo four. Of $b,-a$ the
odd one is $1$ minus the even one, so it is a fourth power precisely
when $e\ge4$. For $e<4$ the even entry cannot itself be a fourth
power. Thus the curves are locally isomorphic exactly when $e\ge4$.
For Jacobian isogeny there is the additional possibility that the even
entry is $-4$ times a fourth power. Below $e=4$ this is equivalent to
$e=2$ and either $a\equiv4\bmod64$ or $b\equiv-4\bmod64$.
In particular at $n=7$ neither entry works, although the full
conductors agree. This separates conductor equality from local isogeny.

### The odd part of the conductor

Local exponents add across (13). The Artin conductor is additive on
direct sums of rational Tate modules, and an isogeny induces an isomorphism
of these modules after tensoring with $\mathbb Q_\ell$, $\ell\ne p$.
Indeed a finite kernel gives zero kernel on the Tate module and both
spaces have the same dimension. See Brumer and Kramer
[§2 and (6.1)](https://www.numdam.org/article/CM_1994__92_2_227_0.pdf#page=18).

For odd $p$, adjoining a fourth root of $c$ identifies $E_c$ with $E_1$
by scaling $u,v$ by the second and third powers of this root. The
discriminant of $E_1$ is $-64$, so inertia acts trivially on its Tate
module by Serre and Tate [Theorem 1](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf#page=3).
Over the maximal unramified extension, units have fourth roots by
lifting the simple roots in the algebraic closure of the residue field.
The remaining extension has degree $4/\gcd(4,v_p(c))$, since the
denominator of $v_p(c)/4$ forces that much ramification and adjoining
the corresponding root of $p$ suffices. It is tame. If nontrivial,
the action contains the sign change of the fourth root, inducing
$(u,v)\mapsto(u,-v)$, i.e. negation. There are then no invariant
vectors. Hence $f_p(E_c)$ is zero if $4\mid v_p(c)$ and two otherwise.
The valuations of the three coefficients in (13) are a permutation
of $2v_p(N),v_p(N),v_p(N)$ by coprimality. This gives (12), also at $3$.

### The calculation at two

For a nonzero integer $c=2^v w$ with $w$ odd one has

$$
f_2(E_c)=
\begin{cases}
8 & v\text{ odd},\\
6 & v=2d,\ (-1)^d w\equiv1\pmod4,\\
5 & v=2d,\ (-1)^d w\equiv3\pmod4.
\end{cases}
\tag{14}
$$

Indeed
$(u,v')\mapsto (u+c/u,v'(1-c/u^2))$ maps $E_c$ to $E_{-4c}$ by
substitution. It extends over the poles and sends the origin to the
origin, so [Milne, Corollary 2.2](https://www.jmilne.org/math/xnotes/AVs.pdf#page=3)
makes it a homomorphism. The first coordinate satisfies a quadratic
equation for the inverse image and both roots work generically, with
the second coordinate then determined. Thus this is a degree-two
isogeny. When $4\mid c$ we can replace $c$ by $-c/4$ in computing
the conductor. Repetition reduces to valuations zero or one.

Use [Tate, §7, steps 2–4, pp. 47–48](https://wstein.org/Tables/antwerp/tate/tate.pdf#page=15)
over $\mathbb Q_2$. Here $\Delta=-64c^3$.
After making $a_3,a_4,a_6$ even in the generalized Weierstrass equation,
both cases below have even $b_2$. If $4\nmid a_6$, type II gives
$f_2=v_2(\Delta)$. If $4\mid a_6$ and $8\nmid b_8$, type III gives
$f_2=v_2(\Delta)-1$.

* If $v=1$, the equation already has $a_6=b_2=0$ and $b_8=-c^2$ of
  valuation two. Type III gives $9-1=8$.
* If $c$ is odd, substitute $u=T+1$. Then $a_1=a_3=0$,
  $a_2=3$, $a_4=3+c$, $a_6=1+c$, $b_2=12$ and
  $b_8=12(1+c)-(3+c)^2$. When $c\equiv1\bmod4$, type II gives $6$.
  When $c\equiv3\bmod4$, $4\mid a_6$ and $b_8\equiv4\bmod8$,
  so type III gives $5$.

These are reduction types of the reduced-coefficient models used in
the calculation. Only the conductor exponent is transferred by isogeny.

For $(N,1)$ the coefficients are $-N^2,N,-N$. The first contributes
$6$ for odd $e$ and $5$ for even $e$. The other two give $8+8$ for
odd $e$ and $5+6$ in some order for even $e$.

For consecutive coefficients let $t$ be the even neighbor and $d$ the
odd one, and put $t=2^e w$. Set $\sigma=1$ when $t=a$ and $\sigma=-1$
when $t=b$, so $d=t+\sigma$. The three coefficients in some order are

$$
-\sigma t^2d,\quad \sigma td^2,\quad -td.
$$

For the first, the reduced odd part of (14) is congruent to
$(-1)^{e+1}\sigma d\bmod4$. When $e=1$ this is $-1\bmod4$,
contributing $5$. When $e\ge2$ it is $(-1)^{e+1}\bmod4$,
contributing $6$ for odd $e$ and $5$ for even $e$.
The last two give $8+8$ for odd $e$. For even $e$ their reduced units
are opposite modulo four because $d\equiv\sigma\bmod4$, so they
contribute $5+6$. This proves the full table.

### Consequences and checks

The ordered triples in (13) give the following checks by (14).

| $n$ | $(a,b)$ | $N$ | $f_2$ of the three factors | $f_2(J_{N,1})$ |
|---:|---:|---:|---:|---:|
| 4 | $(2,3)$ | 6 | $(5,8,8)$ | 22 |
| 5 | $(5,6)$ | 30 | $(8,5,8)$ | 22 |
| 7 | $(35,36)$ | 1260 | $(6,5,5)$ | 16 |

For every Brown index $n\ge6$ the two full conductors agree since
$v_2(6!/4)=2$. For general consecutive neighbors equality holds
exactly when $4\mid N$. This is a conductor comparison. Local curve
isomorphism is stronger and does not follow from the table.

Put $J_4(N)=\prod_p p^{4-\gcd(4,v_p(N))}$, the integer called
$J_4(n)$ in PRO-08 when $N=n!/4$. The exact correction in
$\operatorname{cond}(J_{a,b})=2^\delta J_4(N)^2$ is

$$
\delta=
\begin{cases}
15 & e=1,\\
16 & e\ge3\text{ odd or }4\mid e,\\
12 & e\equiv2\pmod4 .
\end{cases}
$$

Thus $16\log2$ suffices for the error in PRO-08 (14.13).
The value $16$ occurs already for $(a,b)=(7,8)$ among consecutive
neighbors. For Brown indices no attainment of $16$ is asserted.

Most importantly, the conductor recovers $\operatorname{fr} _ 2(N)$.
Keep an odd prime exactly when its conductor exponent is six, and
keep $2$ exactly when its exponent is $21$ or $22$. Hence distinct
Brown indices give distinct quartic conductors and pairwise
nonisogenous Jacobians over $\mathbb Q$, by §4 with $r=2$.
This proof for quartics needs no result on general adjacent pairs.

## 6. The discriminant at two and the exact comparison

Let $r=4$, $N=ab$ for consecutive positive neighbors, and write
$w=N/2^e$. The two quartic fields

$$
L=\mathbb Q(\sqrt[4]{a/b}),\qquad M=\mathbb Q(\sqrt[4]{N})
$$

have **equal discriminants**. At a Brown point the common discriminant
can therefore be computed from the index alone. For either field $F$,
write $d_p=v_p(|\operatorname{disc} F|)$. Then

$$
d_p=4-\gcd(4,v_p(N))\quad(p\text{ odd}),
$$

and the full table at two is

| Condition on $e$ | Condition on $w\bmod8$ | $d_2$ |
|---|---|---:|
| odd | any | 11 |
| $2\bmod4$ | $7$ | 4 |
| $2\bmod4$ | $1,3,5$ | 6 |
| $0\bmod4$ | $1$ | 2 |
| $0\bmod4$ | $5$ | 4 |
| $0\bmod4$ | $3,7$ | 8 |

**Proof.** The number $ab$ is strictly between $a^2$ and $(a+1)^2$.
Both radicands are positive nonsquares, since their ratio is a square.
For such a rational radicand $z$, $\sqrt z$ has negative norm in
$\mathbb Q(\sqrt z)$ and cannot be a square there. Thus the fourth root
generates a quartic field.

Reduce the prime exponents of $z$ modulo four by dividing out a rational
fourth power. Write the resulting positive integer as $m=U V^2 W^3$
with pairwise coprime squarefree $U,V,W$. Replacing $z$ by $1/z$
if necessary interchanges $U,W$ and yields Funakura's normalization
$W$ odd and $U\ge W$ if $U$ is odd. Also $U>1$ by nonsquareness
and this normalization. Funakura
[§1, Corollary 1, p. 30](https://ousar.lib.okayama-u.ac.jp/files/public/3/33322/20160528031422606160/fulltext.pdf#page=5)
gives $\operatorname{disc} F=-2^\lambda U^3V^2W^3$ with

$$
\lambda=
\begin{cases}
2 & m\equiv1\pmod8\ \text{or}\ m\equiv28\pmod{32},\\
4 & m\equiv4\pmod{16},\ m\equiv5\pmod8\ \text{or}\ m\equiv12\pmod{32},\\
8 & m\equiv2,3\pmod4.
\end{cases}
$$

For either choice of $z$ each valuation before reduction is
$\pm v_p(N)$ by coprimality. This gives the asserted odd part.
The odd part of $m$ agrees with $w\bmod8$. Passing from $N$ to
$a/b=N/b^2$ changes the odd unit only by an odd square, removing
fourth powers preserves it modulo eight, and every odd unit is its
own inverse modulo eight. If $e$ is odd then $v_2(m)=1$ by normalization,
so $d_2=8+3$. For $e\equiv2\bmod4$ one has $v_2(m)=2$ and
$d_2=\lambda+2$. Otherwise $m$ is odd and $d_2=\lambda$.
Substituting the four possible odd units gives the table.

In particular

$$
\frac{\operatorname{cond}(J_{a,b})}{|\operatorname{disc}L|^2}
=2^{f_2(J_{a,b})-2d_2}.
\tag{15}
$$

The possible exponents on the right lie in
$\lbrace-1,0,4,8,12\rbrace$. The three known indices have $d_2=11,11,6$,
respectively, so the ratios are $1/2,1/2,16$. The valuations of
the discriminant are odd exactly at primes dividing
$\operatorname{fr} _ 2(N)$, including the prime two. Thus the discriminants
themselves distinguish the quartic fields of distinct Brown indices,
although for each single index they agree with the corresponding
control-field discriminant. At $n=4,5$ the two fields in each comparison
are nonisomorphic by §4 despite this equality.

### A comparison in other degrees

The mechanism for equal discriminants extends to arbitrary $r\ge2$
at sufficiently large Brown indices. More precisely, assume
$N=n!/4=ab$ at a Brown index and

$$
v_p(N)\ge v_p(r)+1\qquad\text{for every prime }p\mid r.
\tag{16}
$$

Then $L_n$ and $M_n$ of degree $r$ have the same discriminant.
In fact their $\mathbb Q_p$-algebras are isomorphic for all $p\mid rN$.
If $p\mid a$ then $u=N/b^2$ with $b\equiv1\bmod p^{v_p(N)}$.
If $p\mid b$ then $u=a^2/N$ with $-a\equiv1\bmod p^{v_p(N)}$.
In either case the indicated unit square is an $r$-th power in
$\mathbb Q_p$.

Here are details of this last assertion. Write $r=p^k r'$ with
$p\nmid r'$ and $m=v_p(N)\ge k+1$. For odd $p$ the square belongs
to $1+p^m\mathbb Z_p$. For $p=2$ it belongs to
$1+2^{m+1}\mathbb Z_2$. Taking a $p$-th power maps
$1+p^j\mathbb Z_p$ onto $1+p^{j+1}\mathbb Z_p$ for $j\ge1$ at odd $p$
and $j\ge2$ at two. Indeed
$(1+c p^j)^p\equiv1+c p^{j+1}\pmod{p^{j+2}}$ in these ranges.
Starting with one and multiplying successive approximations by
$1+c p^{j+t}$ for $t=0,1,\ldots$ corrects one digit at a time,
and the product converges. The same proof with $r'$ in place of $p$
preserves the level and multiplies the first digit by the unit $r'$.
Thus one may extract $k$ successive $p$-th roots, then an $r'$-th root.

It follows that $u$ and $N^{\pm1}$ differ by an $r$-th power in
$\mathbb Q_p$. Scaling the generator, or scaling its inverse, identifies
the algebras with defining polynomials $T^r-u$ and $T^r-N$. Isomorphic
local algebras have the same discriminant valuation because the
isomorphism carries the integral closure of $\mathbb Z_p$ to the integral
closure and preserves the trace pairing. Outside $rN$ both polynomials
have unit discriminant, so the local discriminants are units as well.
The signs agree since the positive radicands give identical real
signatures. For fixed $r$, (16) holds eventually by counting multiples
of each prime $p\mid r$ in the factorial. Section 6's quartic table
also covers the small exponents of two outside (16).

For the curves, use the same lifting argument on $b$ or $-a$
itself, before squaring. At $p\mid N$ the sufficient depth for the
coordinate changes of §4 is $v_p(N)\ge v_p(r)+1$ for odd $p$, or
for $p=2$ with odd $r$, and $v_2(N)\ge v_2(r)+2$ for even $r$.
For odd $r$ at two the digit correction for the prime-to-two
power works already at level one. These thresholds sharpen the
sufficient condition of PRO-08, §16 when $v_p(r)$ is large.
In degree four the dyadic threshold four is necessary as well
by the local test in §5.

## 7. What remains to test

The first height question is whether (2) forces $\log h=O(n)$ for
$r=4$ with **all** prime exponents reduced modulo four, including
the zero residues beyond $n$. An elementary first case is $B=1$,
where one needs $y^4-1=R_4(n)x^4$. At each odd prime $p\equiv3\bmod4$
in $R_4(n)$ the entire $p$-part must go to $y-1$ or $y+1$ because
$p\nmid y^2+1$. The product restriction also forces every prime
above $n$ in $y^2+1$ to occur to a multiple of four. The iteration
shows why the latter requirement deserves a separate test. An
unconditional bound on this subfamily alone would still leave
$B>1$ open.

For the geometry, at each $n\ge6$ the explicit quartic $Y^4-NX^4=Z^4$
already realizes the conductor required of a hypothetical Brown
Jacobian. It has the boundary point $[0:1:1]$. The arithmetic question
asks for a positive point on the correct twist with precisely the given
factorial product. Pairwise distinction of fields, curves or Jacobians
as $n$ varies gives no bound on the number of such points. In degree
four an unresolved test is whether the least isogeny degree of
extension in §5 can be four for any two distinct Brown indices.
Equivalently, one would have to make the two valuation vectors there
generate a subgroup of order four. None of the three known pairs
does so. Between distinct Brown indices the general boundary argument
also leaves the least field degree undetermined in degrees five and above.

**Update.** The [geometry supplement](2026-12-12-geometry-supplement.md)
excludes field degree four for all sufficiently large pairs. The
[odd-degree supplement](2026-12-12-odd-descent.md) gives the exact answer
for every odd degree.

## References

* Michael A. Bennett, Greg Martin, Kevin O'Bryant and Andrew Rechnitzer
  (2018), [Explicit bounds for primes in arithmetic progressions](https://arxiv.org/abs/1802.00085),
  *Illinois Journal of Mathematics* **62**, 427–532, Theorem 1.2.
* Bruce C. Berndt and William F. Galway (2000),
  [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$,
  *Ramanujan Journal* **4**, 41–42, p. 41 at (2).
* Marby Bolaños Ortiz, Maribel Díaz and Martha Romero Rojas (2016),
  [The group of automorphisms of the Fermat curve](https://doi.org/10.18273/revint.v34n2-2016002),
  *Revista Integración* **34**, 133–138, §3 and Theorem 3.1.
* Armand Brumer and Kenneth Kramer (1994),
  [The conductor of an abelian variety](https://www.numdam.org/item/CM_1994__92_2_227_0/),
  *Compositio Mathematica* **92**, 227–248, §§2 and 6, (6.1).
  The journal archive supplies the stable article identifier.
* B. M. M. de Weger and C. E. van de Woestijne (1999),
  [On the power-free parts of consecutive integers](https://doi.org/10.4064/aa-90-4-387-395),
  *Acta Arithmetica* **90**, 387–395, §1, definition (1)
  and Theorems 1.1–1.4.
* Paul Erdős (1935),
  [Über die Primzahlen gewisser arithmetischer Reihen](https://doi.org/10.1007/BF01201368),
  *Mathematische Zeitschrift* **39**, 473–491, §15.
* Paul Erdős and John L. Selfridge (1975),
  [The product of consecutive integers is never a power](https://doi.org/10.1215/ijm/1256050816),
  *Illinois Journal of Mathematics* **19**, 292–301, Theorem 1.
* Takeo Funakura (1984),
  [On integral bases of pure quartic fields](https://doi.org/10.18926/mjou/33322),
  *Mathematical Journal of Okayama University* **26**, 27–41,
  §1, Corollary 1 and the normalization on p. 27.
* James S. Milne (1986), [Abelian varieties](https://doi.org/10.1007/978-1-4613-8655-1_5),
  *Arithmetic Geometry*, Springer, 103–150, Corollary 2.2, Proposition
  8.1, Remark 8.4 and Theorem 12.5.
* James S. Milne (1986), [Jacobian varieties](https://doi.org/10.1007/978-1-4613-8655-1_7),
  *Arithmetic Geometry*, Springer, 167–212, Propositions 2.2 and 6.1,
  §8 and Theorem 11.1.
* Jitsuro Nagura (1952),
  [On the interval containing at least one prime number](https://doi.org/10.3792/pja/1195570997),
  *Proceedings of the Japan Academy* **28**, 177–181, theorem on p. 180.
* Jean-Pierre Serre and John Tate (1968),
  [Good reduction of abelian varieties](https://doi.org/10.2307/1970722),
  *Annals of Mathematics* **88**, 492–517, Theorem 1 and Lemma 2.
* The Stacks Project Authors, *The Stacks Project*, Algebraic Curves,
  [Lemma 53.2.2](https://stacks.math.columbia.edu/tag/0BXX)
  and [Lemma 53.9.3](https://stacks.math.columbia.edu/tag/0BYD).
* Andrew V. Sutherland (2021),
  [Global class field theory, the Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6),
  MIT 18.785, Lecture 28, §28.5, Theorem 28.9.
* John Tate (1975),
  [Algorithm for determining the type of a singular fiber in an elliptic pencil](https://doi.org/10.1007/BFb0097582),
  *Modular Functions of One Variable IV*, Lecture Notes in Mathematics
  **476**, 33–52, §1 and §7, steps 2–4.
