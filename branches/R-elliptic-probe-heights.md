# The elliptic curve carried by the shifted factorial probes

Fix integers $n\ge12$, $Q\ge1$ and $m\ge2$ with $m^2-1=Qn!$. Write $F=n!$.
Let $q$ be the first prime above $n/3$, $L=q-2$, $I=\lbrace2,\ldots,L\rbrace$ and
$v=L-1$. All logarithms are natural. The exact Brocard problem has $Q=1$.

The curve and the points are

$$
E_m:\ y^2=x(x^2+2mx+1),\qquad H_a=a^2+2ma+1,\qquad
 P_a=(a,\sqrt{aH_a}),\quad a\in I .
$$

Let $B_a=\operatorname{sf}(aH_a)$ and $K=\mathbb Q(\sqrt{B_a}:a\in I)$,
where $\operatorname{sf}$ is the positive squarefree part. Either choice of
the square root gives the same heights and determinant. The curve has
discriminant $64(m^2-1)$. Translation by its rational point $(0,0)$ of order
two takes $(x,y)$ to $(1/x,-y/x^2)$ for $x\ne0$, by the chord law.
The congruence $ab=1\bmod p$ for primes shared by two probes now has a
geometric meaning because the two nonzero roots of $x^2+2mx+1$ are reciprocal.
The earlier character argument bounded relations in the multiplicative
group of rational squareclasses. The group operation studied here is
addition on $E_m(K)$. [R1.35](R-grh-shift-rank.md)

### R1.36 The probe points have positive height in distinct character spaces

**Plain statement:** There are $v$ independent points on $E_m$ over the
indicated multiquadratic field. In the absolute normalization
$\widehat h(P)=\frac12\lim_{j\to\infty}4^{-j}h(x(2^jP))$,
each has height $\frac18\log m+O(\log(2a))$ with an absolute constant.
At every allowed index one has

$$
2\widehat h(P_a)\ \ge\ \tfrac14\log m-\tfrac32\log a>0. \tag{1}
$$

**Proof idea:** Doubling induces a degree-four rational map on the
$x$-line. In its first iterate the real size contributes $\frac14\log m$.
The common factors removed from the numerator and denominator at a prime
are controlled by the distance from a node on the reduced cubic. Distinct
squareclasses of the ordinates put the points in mutually orthogonal
eigenspaces of Galois, which proves independence once their heights are
positive. The proof below also calculates the average common-factor loss.

Use the absolute logarithmic height $h([U:V])=\log\max(|U|,|V|)$ for a
coprime integer pair. The identity has $x$-coordinate $[1:0]$. The
height pairing in this note is the polarization **with** the factor
$1/2$, so $\langle P,P\rangle=\widehat h(P)$. Absolute heights are
invariant under Galois. Quadraticity gives a bilinear pairing under this
normalization. See Silverman, *The Arithmetic of Elliptic Curves*,
2nd ed. (2009), VIII §9, and the explicit definition and proposition in
[Horawa, *Mini Course: Elliptic Curves*, §4.4, Def. 4.7 and Prop. 4.8](https://people.maths.ox.ac.uk/horawa/ec_mini_course_new.pdf#page=19).
The points can lie over number fields. All their doubling coordinates on
the $x$-line are rational.

#### Duplication and local common factors

The tangent formula gives the homogeneous lift

$$
A=(U^2-V^2)^2,\qquad B=4UV(U^2+2mUV+V^2). \tag{2}
$$

Indeed subtracting $2m+2x$ from the square of the tangent slope
$(3x^2+4mx+1)/(2y)$ gives $(x^2-1)^2/(4y^2)$.
Start at $(U,V)=(a,1)$. At each step divide $(A,B)$ by its positive
gcd to get the next primitive pair. The formulas include zero and
infinity and preserve nonnegative coordinates. For $t=\pm1$ the useful
identity is

$$
A-tB=(U-tV)^4-8(1+tm)U^2V^2. \tag{3}
$$

Write $g_{pj}=v_p(\gcd(A,B))$ at step $j$, the first step being $j=0$,
and put $\mu_p=\sum_{j\ge0}4^{-j-1}g_{pj}$. Set $v_p(0)=+\infty$ when
using a capped valuation. An odd common prime must divide $m^2-1$:
it divides $U-tV$ for some sign $t$, both coordinates are units, and
$U^2+2mUV+V^2\equiv2(1+mt)V^2\bmod p$. Thus for each fixed $m$
only primes dividing $2(m^2-1)$ can cause a loss.

At an odd $p\mid m^2-1$, choose $t$ with $p\mid m+t$, set
$e=v_p(m+t)$ and $s=\min(v_p(U-tV),e/2)$. Half-integers are allowed.
The step costs $g=2s$. If $s>0$ this follows by writing the last
quadratic factor in (2) as $(U-tV)^2+2(m+t)UV$ and taking the minimum
with $v_p(A)=2v_p(U-tV)$. If $s=0$, a numerator zero modulo $p$ at
the other sign cannot cancel. For the next primitive pair one has

$$
s'=\min(2s,e-2s). \tag{4}
$$

For $0<2s<e$, the two valuations on the right of (3) are $4s$ and
$e$. Subtract $2s$ for the gcd. At the tie $4s=e$ the cap $e/2$
gives precisely (4), however much further cancellation occurs in (3).
At $2s=e$, the valuation in (3) equals $e$ and the new depth is zero.
At $s=0$, (3) is a unit. Now $b_e(s)=s-s^2/e$ satisfies
$4b_e(s)-b_e(s')=2s$, since $b_e(e-x)=b_e(x)$. Telescoping and
boundedness give the exact local formula

$$
\mu_p=b_e\negthinspace\left(\min(v_p(a-t),e/2)\right). \tag{5}
$$

This is the quadratic correction for multiplicative reduction, obtained here directly from integer gcds. The general local Kummer series and the component correction are given in [J. S. Müller and M. Stoll, *Computing canonical heights on elliptic curves in quasi-linear time*, LMS J. Comput. Math. 19 (2016), §§3–4, (4.1) and Table 1](https://doi.org/10.1112/S1461157016000139).

For $p=2$, $m$ is odd. Choose $t$ with $e=v_2(m+t)\ge2$.
If one coordinate is even, the next numerator is odd, the denominator
even and all subsequent losses vanish. Otherwise put $d=v_2(U-tV)$
and $s=\min(d,(e+1)/2)$. For opposite parities put $s=0$.
With both coordinates odd the loss is $g=2+2s$. For $d\ge2$,
$v_2(U+tV)=1$, so take the minimum of $2+2d$ and the denominator
valuation from (2). For $d=1$ the denominator has valuation four and
the numerator at least six. At all steps $s'\le2s$: if $4d<e+3$,
(3) has valuation $4d$, and division removes $2+2d$. If $4d\ge e+3$
the cap gives $s'\le(e+1)/2\le2s$. Hence $\mu_2\le 2/3+s_0$ by
summing $g_{2j}\le2+2^{j+1}s_0$. Combining this with (5) gives

$$
0\le \sum_p\mu_p\log p\le\log(a^2-1)+\tfrac23\log2 . \tag{6}
$$

Each contributing initial depth at $p$ is bounded by $v_p(a^2-1)$.

#### The real height

Let $M=\max(U,V)$, $u=\min(U,V)/M$ and $W=\max(1,mu)$.
The real increment in the logarithmic height before dividing by the gcd is

$$
\epsilon=\log\frac{\max(A,B)}{M^4}
 =\log\max\lbrace(1-u^2)^2,\ 4u(1+2mu+u^2)\rbrace. \tag{7}
$$

It is at least $-\log2$: for $u\le1/2$ the first entry is at least $9/16$,
and for $u>1/2$ the second exceeds two. At the first step
$\max(A_0,B_0)\ge8ma^2$. The full telescoping identity is

$$
2\widehat h(P_a)=\tfrac14\log\max(A_0,B_0)
       +\sum_{j\ge1}4^{-j-1}\epsilon_j-\sum_p\mu_p\log p . \tag{8}
$$

Using (6), the tail lower bound $-(\log2)/12$, and $a^2-1<a^2$
proves (1). For $12\le n\le17$ one has $a\le5$ and $12!>5^{12}$.
For $n\ge18$, $n!>n^{12}$ follows by induction from $18!>18^{12}$
and $(19/18)^{12}<2$. Thus $m>a^6$ in both ranges.

We also need a uniform estimate on the positive part of the tail.
The first new ratio $A_0/B_0\le a^2/(8m)$ gives $W_1\le a^2$.
For $u\le1/2$ one has
$m B/A\le32W^2$ from (7), and for $u>1/2$ one has $m\le2W$.
Consequently $W'\le32W^2$, also when one coordinate vanishes.
Write $C=\log(32a^2)$. At step $j\ge1$ we have $\log W_j\le2^{j-1}C$.
The second term in the maximum in (7) is at most $16 W_j^2/m$ and the
first at most one. For $T=\log(m/16)>0$, summing only from the first
$j$ with $2^j C>T$ gives

$$
\sum_{j\ge1}4^{-j-1}\max(0,\epsilon_j)
 \le\sum_{j\ge1}4^{-j-1}(2^j C-T) _ +\le \frac{C^2}{2T}. \tag{9}
$$

Here and below the implied constants are absolute. Since $m>\sqrt{n!}$
and $a<n$, the last bound is $O(1)$ uniformly, tending to zero with $n$.
Also $8ma^2\le\max(A_0,B_0)\le16ma^2$ since $m>a^6$. In particular

$$
2\widehat h(P_a)=\tfrac14\log m+\tfrac12\log a-\sum_p\mu_p\log p+O(1).
 \tag{10}
$$

#### Why different offsets give orthogonal points

Write $a=A_a u_a^2$ and $H_a=D_a z_a^2$ with $A_a,D_a$ squarefree.
Here are the parts of R1.23–24 needed for these points. For $1\le w<q$ and an odd $p\le n$, one has $v_p(F)\ge 2v_p(w)+1$. If this failed for $j=v_p(w)>0$, then $n<(2j+1)p$. For $j=1$ this would give $w\ge p\ge q$. For $j\ge2$ one has $p^{j-1}\ge2j+1$ except at $(p,j)=(3,2)$, where $v_3(12!)=5$ suffices. Thus $w\ge p^j>n$ in the other cases, impossible since Bertrand gives $q\le n$. At 2, $2^{\lceil(v_2(F)-3)/2\rceil}>n$ gives $v_2(F)\ge 2v_2(w)+4$. Check $12\le n\le15$ directly and increase $n$ by four, gaining at least three powers of two in the factorial.

For each such $p$ take the sign $\sigma=\pm1$ with $v_p(m-\sigma)\ge v_p(F)$ at odd $p$, or $\ge v_2(F)-1$ at 2. In $H_a=(a+\sigma)^2+2a(m-\sigma)$, the perturbation divided by $(a+\sigma)^2$ is a multiple of $p$ at odd $p$ and of 8 at 2. The standard local square criteria show that $H_a$ is a square in every $\mathbb Q_p$ for $p\le n$. Thus $D_a$ is coprime to $n!$ and $B_a=A_aD_a$.

If $B_a=B_b$ with $a<b$, their small prime parts give $A_a=A_b=A$.
A shared prime of $D_a,D_b$ would divide $ab-1$ since
$bH_a-aH_b=(a-b)(ab-1)$. But $ab-1=(Au_a u_b-1)(Au_a u_b+1)$,
both factors positive and at most $L+1<n$. Hence both $D$'s would
be one. Write $a=A u^2$, $b=A w^2$ and $H_a=x^2,H_b=y^2$ with $u<w$.
Then $(uy)^2-(wx)^2=(w^2-u^2)(ab-1)>0$. The right side is less than
$w^2ab\le uw b^2<2uw\sqrt{2m}\le2wx$, since $m>b^6$. The next
integer square after $(wx)^2$ is $(wx)^2+2wx+1$, a contradiction.
[Earlier local and square-gap arguments](R-global-shift-squareclasses.md#r124-global-prime-production-and-squareclass-rank)

The characters $g\mapsto g(\sqrt{B_a})/\sqrt{B_a}$ of
$\operatorname{Gal}(K/\mathbb Q)$ are therefore pairwise distinct.
They may have multiplicative relations. For $a\ne b$ choose an element
where their signs differ. It sends the height pairing to its negative
while preserving its value. This proves $\langle P_a,P_b\rangle=0$,
also if one character is trivial. Positivity (1) now proves independence.

### R1.37 The determinant detects the logarithmic scale of the cofactor

**Plain statement:** Let $G=(\langle P_a,P_b\rangle) _ {a,b\in I}$ and
$H=(\log m)/8$. Uniformly for the integer configurations above, as
$n\to\infty$,

$$
\log\frac{\det G}{H^v}=-\frac{2v\log L}{\log m}
                  +O\negthinspace\left(\frac{1}{\log n}\right). \tag{11}
$$

If $\log m/\log(n!)\to\beta\in[1/2,\infty]$, the normalized
determinant tends to $\exp(-2/(3\beta))$, with value $1$ at infinity.
In particular the cofactor-one scale gives $e^{-4/3}$. The congruence
roots $m=n!+1$ give $e^{-2/3}$ on an actual infinite sequence.

**Proof idea:** The real contribution of each offset includes
$\frac12\log a$ in (10). Summing the local losses over the same offsets
produces $\log(v!)+O(v)$. The surviving logarithmic term is visible
in the determinant because there are order $n$ independent points.
This is the Gram determinant of the subgroup they generate with the
stated pairing. An index in its saturation, or additional points in
$E_m(K)$, would affect a regulator of the full Mordell–Weil group.

For odd $p\le L+1$ let $k_a=v_p(a-t_p)$ where $p\mid m+t_p$.
The local margin $e=v_p(m+t_p)\ge v_p(n!)>2k_a$ follows from
$1\le a-t_p\le q-1$ as in R1.23. Larger primes have $k_a=0$
when they divide $m^2-1$. Formula (5) costs $k_a-k_a^2/e$.
For $X=L+1$, the count of $a\in I$ in the single class
$t_p\bmod p^j$ differs from $\lfloor v/p^j\rfloor$ by at most one,
and $k_a\le\lfloor\log X/\log p\rfloor=J$. Hence

$$
\sum_{p\ \mathrm{odd},\thinspace p\le X}\log p\sum_a k_a=\log(v!)+O(v).
$$

The sum of the floor errors is bounded by
$\psi(X)=\sum_{p^j\le X}\log p=O(X)$ and the omitted powers of two
contribute $O(v)$. The elementary Chebyshev bound suffices here.

For the quadratic loss use $k^2=\sum_{j=1}^k(2j-1)$, giving
$\sum_a k_a^2\ll v/p+J^2$. Also $1/e\le 2p/n$.
The contribution from the first term after summing with $\log p/e$
is $O(vX/n)$. For $p>\sqrt X$ take $J=1$, giving $O(X^2/n)$ from
the second term. For $p\le\sqrt X$, use $p\le\sqrt X$,
$J=O(\log X)$ and $\sum_{p\le\sqrt X}\log p=O(\sqrt X)$ to get
$O(X\log^2 X/n)$. The three errors together are $O(v)$ since
$v\asymp n$. Finally, the dyadic bound in (6)'s proof costs $O(v)$
when summed: $\sum_{a\in I}v_2(a-t)\le\sum_{2^j\le X}(v/2^j+1)$.
Thus the total finite loss is $\log(v!)+O(v)$.

Summing (10), using $\sum_a\log a=\log(L!)$ and
$\log(v!)=v\log L+O(v)$, now gives

$$
\sum_a(\widehat h(P_a)-H)=-\tfrac14v\log L+O(v).
$$

By (6) and (10) the individual deviations are $O(\log n)$.
Taylor's bound for $\log(1+x)$, applied to each diagonal entry,
has total remainder $O(v(\log n)^2/H^2)$. Together with $O(v/H)$
this gives (11), since $\log m\ge\frac12\log(n!)$.
The prime number theorem gives $q\sim n/3$ and hence $v\sim n/3$.
Stirling's leading term then gives the stated limits. [Prime number theorem, DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3)

At $Q=1$ this is a uniform implication at any sufficiently large
solution, without assuming that any such solutions exist. The limiting
constant also applies whenever $\log Q=o(\log F)$ along such a sequence,
since $2\log m=\log F+\log Q+o(1)$. This calculation alone cannot
separate one from another bounded positive cofactor.

### R1.38 The quadratic twists selected by the probes have vanishing central values

**Plain statement:** Every twist $E_m^{(B_a)}$ has positive rational
rank, hence $L(E_m^{(B_a)},1)=0$. Write $C_a=E_m^{(A_a)}$. For each
fixed squarefree part $A_a$, the twist by $D_a$ preserves the root
number of $C_a$ and has conductor $N(C_a)D_a^2$. Where that root number
is $+1$, the analytic order of vanishing is at least two.

**Proof idea:** Under the twist isomorphism $P_a$ descends to $\mathbb Q$, including when its character is trivial. On the model
$Y^2=X(X^2+2mB_a X+B_a^2)$ it is the rational point
$(B_a a,B_a^2\sqrt{aH_a/B_a})$ of infinite order.
The rank-zero direction of Gross–Zagier–Kolyvagin for elliptic curves
over $\mathbb Q$ forces the central zero. [Henri Darmon, *Rational Points on Modular Elliptic Curves*, AMS CBMS 101 (2004), §3.9, Thm. 3.22](https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf#page=50)

When $D_a>1$ it is an odd positive fundamental discriminant congruent
to $1\bmod8$. This follows from R1.23 at 2 and from squarefreeness.
The quadratic character of $D_a$ is $+1$ at every $p\le n$. At any
$p>n$ dividing $m^2-1$, $m\equiv\pm1\bmod p$ and
$H_a\equiv(a\pm1)^2\ne0\bmod p$, so the character is $+1$ there too.
All primes of bad reduction of $C_a$ divide $2A_a(m^2-1)$ by its
integral discriminant. Thus $D_a$ is coprime to its conductor and
$\chi_{D_a}(-N(C_a))=1$, including the infinite sign. Apply the
coprime twist conductor and sign formulas. The case $D_a=1$ is the
identity twist. Functional-equation parity gives the even-order
assertion without an algebraic rank parity conjecture. [C. Delaunay and X.-F. Roblot, *Regulators of rank one quadratic twists*, J. Théor. Nombres Bordeaux 20 (2008), §1, pp. 603–604](https://www.numdam.org/item/10.5802/jtnb.643.pdf#page=4) · [M. Radziwiłł and K. Soundararajan, *Moments and distribution of central L-values of quadratic twists of elliptic curves*, Invent. Math. 202 (2015), §1, functional equation](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2)

The base curve and $C_a$ have bad reduction at exactly the primes dividing $m^2-1$. Indeed their common $j=64(4m^2-3)^3/(m^2-1)$ has negative valuation at every odd divisor, and at 2 its valuation is $6-v_2(m^2-1)<0$. Their integral discriminants exclude every other prime, since $A_a$ divides $F$. Thus at $Q=1$ their bad primes are precisely those through $n$. On the final twist every prime dividing $D_a$ is an additional bad prime.
The proof also explains exactly what happens at extra bad primes when
$Q>1$. The shifts on this list were selected by the existence of a
point, so a nonvanishing theorem for freely chosen elliptic twists cannot
be applied to one of them by prescribing its local signs. This obstruction
holds with no GRH, abc, BSD or assumption about the analytic ranks of
arbitrary twists.

[Signed heights over the actual factorial-root field](R-conjugate-height-test.md) · [Source guide, review and reproducibility](../docs/research/GRH-covolumes-and-factorial-heights.md#verification-and-reproduction)
