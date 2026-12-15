# Distinct zeros forced by a short pair, and a growth test near one

**PRO-11. Independently reviewed by an AI referee.** Let $n,R$ be integers, set
$L=\log n$, $B=\log R$ and fix $A>1$. Suppose

$$
n+1\le R\le n^A,\qquad
 x^2=1+n!,\quad y^2=1+R n!,\qquad x,y\in\mathbb Z_{>0}. \tag{1}
$$

All assertions below concern sufficiently large $n$ in terms of $A$ and the other fixed parameters in each statement.
They use neither abc nor the announcement hypotheses.

## Results

A pair (1) forces many distinct zeros near one. Here are two initial versions. Sections 5 and 6 also obtain an unconditional quartic list and a list of degree at most seven.

- **Unconditional.** For some $\ell\in\lbrace7,11\rbrace$ one can use a list
  $\mathcal H$ of at most four fields. They consist of a cyclic field of
  degree $\ell-1$ and at most three fields of degree $\ell$ with one real
  embedding and affine Galois group of order $\ell(\ell-1)$ for their
  normal closures. The sum of $\log|\Delta_H|$ over the list is at most
  $52B+O(1)$.
- **Under Dirichlet GRH, B3.15.** One can also use a list $\mathcal H$
  consisting of at most four mixed-signature quartic fields containing
  $\sqrt2$, with dihedral normal closure of order eight. The sum of
  $\log|\Delta_H|$ is at most $8B+O(1)$. Here GRH denotes the generalized
  Riemann hypothesis. No zero hypothesis on these nonabelian fields is used.

For each applicable list, let $\mathcal Z$ be the union of the nontrivial
zero sets of the Dedekind zeta functions $\zeta_H$, $H\in\mathcal H$,
counting each position **once**, even for shared or multiple zeros.
With $w_\rho=L(1-\rho)$, uniformly for $1\le r\le L/4$,

$$
\boxed{\quad
 \sum_{\rho\in\mathcal Z,\ |w_\rho|<r}
            \log\frac{r}{|w_\rho|}
 \ \ge\ \frac{r}{\pi}-O_A(\log(2r)).
 \quad} \tag{2}
$$

In particular for any $\eta>0$ there is $c=c(A,\eta)>0$ such that
for **every** $r_0(A,\eta)\le r\le L/4$ at least $cr$ distinct zeros satisfy

$$
cr\le |w_\rho|<r,\qquad
 0<\Re w_\rho\le\eta\thinspace|\Im w_\rho|. \tag{3}
$$

For example the disk of radius $1/8$ around one in the original $s$-plane
must contain $\gg_A \log n$ distinct nonreal zeros. The lower bound (2)
controls shrinking disks as well.

This gives a test using only upper bounds on values. Write $a_+=\max(a,0)$.
Suppose that, for some fixed $0<\delta<1/2$ and $\theta\ge0$, uniformly
in the indicated family of fields and for every $\epsilon>0$,

$$
|(s-1)\zeta_H(s)|
 \ll_{\delta,\theta,\epsilon}
 |\Delta_H|^{\thinspace\theta (1-\Re s) _ ++\epsilon}
 \qquad (|s-1|\le\delta). \tag{4}
$$

The value at 1 is defined by continuity. This is an extra, unproved
hypothesis at the exponents used below.

1. For the degree $6,7,10,11$ families above, (4) with $\theta<1/(52A)$
   excludes (1) for all sufficiently large $n$. This conclusion needs no
   separate zero hypothesis.
2. With B3.15 it suffices to assume (4) for the stated quartic fields
   with $\theta<1/(8A)$. In particular $\theta<1/24$ suffices for the
   cubic gap by choosing $A>3$ sufficiently close to 3.
3. In either version $\theta=0$ suffices for every fixed positive gap.
   Indeed $\log((n+j)!/n!)=jL+O_j(1/n)$ for fixed $j$. Under this local
   Lindelöf-type hypothesis the gaps between large Brown indices tend
   to infinity in the sense that every bounded range is eventually empty.

Neither a numerical onset nor a classification follows. The unconditional
zero conclusion concerns a putative pair. The growth hypotheses in (4)
are still open for the applications here.

## 1. A local Jensen estimate

Here is the analytic principle. Take a bounded list of number fields $H$
of bounded degrees with $\log|\Delta_H|\ll_A L$ and bounded real
coefficients $c_H$ summing to one. All bounds may depend on the fixed
list size and degree bounds. Suppose the coefficients of

$$
\sum_H c_H(-\zeta' _ H/\zeta_H)(s)
$$

at $p^k\le n$ vanish for $p\nmid M$, where $M\ge1$ is an integer
with $\log M\ll_A L$. Delete the complete Euler contributions for
$p\mid M$ and call the resulting sum $G(s)$. Deletion adds a function
holomorphic on $\Re s>0$ with modulus $O_A(L)$ for $\Re s\ge3/4$,
since the coefficients at $p^k$ are $O(\log p)$. Define

$$
Q(z)=\frac{z}{L}\thinspace G(1+z/L).
$$

This meromorphic function has $Q(0)=1$. All its poles in $|z|\le L/4$
are simple and occur among $-w_\rho$ for zeros of the listed fields.
A multiple zero merely changes a residue.

We use the unconditional formulas of L. Grenié and G. Molteni (2016),
[Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039),
*Mathematics of Computation* 85, 1875–1899,
[§3, (3.1)–(3.7)](https://arxiv.org/pdf/1312.4465#page=7).
Their Euler coefficient bound gives $O(\Lambda(m))$ at $m$, with
$\Lambda$ the von Mangoldt function. For $0<u\le L/4$ their (3.7) and
the negative real logarithmic derivative at $1+u/L$ give, for each field,

$$
\sum_\rho\Re\frac1{u+w_\rho}\le\frac1u+C_A. \tag{5}
$$

This sum counts multiplicity. Indeed the discriminant term divided by
$2L$ is bounded, and the gamma derivatives have arguments in a fixed
positive compact interval. Every summand is positive. Two consequences
are useful.

- For $1\le r\le L/4$ the number of zeros with $|w_\rho|\le 2r$ is
  $O_A(r)$ by taking $u=r$, since each contributes at least $1/(9r)$.
  At $u=1$ we also have $\sum_\rho |1+w_\rho|^{-2}\ll_A1$.
- There is $b=b(A)>0$ such that each field has at most one zero,
  counted with multiplicity, at $|w_\rho|<b$. Take $u>0$ small enough
  that $C_Au<1/4$ and put $b=u/10$. Each such zero contributes at
  least $1/(1.1^2u)$. The same $b$ works for any fixed finite collection
  of auxiliary fields satisfying the same degree and logarithmic
  discriminant bounds, after enlarging $C_A$.

On $|z|=r$, $u=\Re z>0$, summation by parts gives

$$
|Q(z)|\ll \frac rL \sum_{m>n}\frac{\Lambda(m)}{m^{1+u/L}}
     \ll \frac{r}{u}e^{-u}. \tag{6}
$$

The bound $\sum_{m\le t}\Lambda(m)\ll t$ used here follows by bounding
the product of primes in $(m,2m]$ by $\binom{2m}m\le4^m$, summing over
dyadic intervals and then over prime powers. Thus the right semicircle
contributes at most $-r/\pi+O(1)$ to the mean of $\log |Q|$ over the
full circle, since $\log(1/\cos t)$ is integrable there.

For the other semicircle subtract (3.6) of Grenié and Molteni at
$1+1/L$ from its value at $1+z/L$, dividing by $L$. The starting
logarithmic derivative divided by $L$ is $O(1)$ by their (3.1) and the
simple pole of the Riemann zeta function. The pole and gamma differences
are bounded. Each zero contributes

$$
\frac1{z+w_\rho}-\frac1{1+w_\rho}.
$$

For $|w_\rho|>2r$ the difference is $O(r/|1+w_\rho|^2)$, with total
$O_A(r)$ by (5). For the remaining $O_A(r)$ terms retain the first
fraction and bound the second by 1. Thus on the circle

$$
|Q(z)|\ll_A r\left(r+\sum_{j=1}^{O_A(r)}|z+w_j|^{-1}\right).
$$

Each $\log^+(1/|re^{it}+w|)$ has integral $O(1/r)$ on a full circle.
Indeed for $0<h\le1$ the angular measure where
$|re^{it}+w|<h$ is $O(h/r)$ by the chord bound, and one integrates
with $h=e^{-v}$, $0<v<\infty$. Bound the sum of reciprocals by its
length times the largest of 1 and its individual terms. Taking logs
and bounding the maximum of the positive logs by their sum gives
a mean of $\log^+|Q|$ of size $O_A(\log(2r))$.

The meromorphic Jensen identity now gives

$$
\sum_{\substack{z\text{ pole of }Q\cr |z|<r}}\log(r/|z|)
 \ge r/\pi-O_A(\log(2r)).
$$

Indeed the mean of $\log|Q|$ equals $\log|Q(0)|$ plus the analogous
zero sum minus the pole sum. This follows by factoring off all zeros
and poles in the disk and using the harmonic mean-value property and
the circle mean $\log\max(r,|a|)$ for $\log|z-a|$. Boundary points
follow by continuity. This proves (2) for any list containing the
zeros at the poles. In particular one may discard any auxiliary
fields known to have no zeros in $|s-1|\le1/4$.

## 2. Selecting nonreal zeros and testing growth

For (3) and (4) we additionally arrange that every field retained
has **no** zero at $|w_\rho|<b$. Sections 3 and 4 justify this
separately. We may then use

$$
N(t)=\operatorname{card}\lbrace\rho\in\mathcal Z:|w_\rho|<t\rbrace\le K_A t
 \quad(0<t\le L/4),\qquad
 \sum_{\substack{\rho\in\mathcal Z\cr \Re w_\rho>\eta|\Im w_\rho|}}
             \frac1{|w_\rho|}\ll_{A,\eta}1. \tag{7}
$$

The first bound follows from (5) and the cutoff $b$. For the second,
$\Re(1/(1+w_\rho))\gg_{b,\eta}1/|w_\rho|$ in that sector, so use (5)
at $u=1$.

Write $J_{\rm bad}(t)$ for the sum in (2) restricted to the second
set in (7). Its integral against $dt/t^2$ from zero to $L/4$ is
bounded by a constant $C_{A,\eta}$ since
$\int_a^\infty \log(t/a)\thinspace dt/t^2=1/a$.
Choose $0<\lambda<1$ with $\log(1/\lambda)>4\pi C_{A,\eta}$.
For some $t\in[\lambda r,r]$ we have $J_{\rm bad}(t)\le t/(4\pi)$.
For sufficiently large $r$, (2) at this $t$ leaves at least $t/(2\pi)$
in the complementary sector. If $N_{\rm good}$ counts distinct zeros
there, that sum equals $\int_0^t N_{\rm good}(u)\thinspace du/u$, at most

$$
K_A h t + N_{\rm good}(t)\log(1/h)\qquad(0<h<1).
$$

Taking $h$ small enough in terms of $K_A$ gives
$N_{\rm good}(r)\gg_{A,\eta}r$. The first bound in (7) removes a
sufficiently small inner disk at a cost of at most half this lower
bound, yielding (3).

For growth take $r=\kappa L$ with $0<\kappa<\min(1/4,\delta)$ fixed.
Apply Jensen to each entire function $f_H(s)=(s-1)\zeta_H(s)$ at
$s_0=1+1/L$ with radius $(r+1)/L$. Here $f_H(s_0)\ge1/L$ by the Euler
series. For each zero in (2), its Jensen weight is at least

$$
\log\frac{r+1}{1+|w_\rho|}
 \ge\log\frac{r}{|w_\rho|}-\log(1+1/|w_\rho|).
$$

The summed loss is $O_A(\log(2r))$ by (7), summing dyadically from $b$.
Consequently

$$
\sum_{H\in\mathcal H}\frac{1}{2\pi}
 \int_0^{2\pi}\log|f_H(s_0+(r+1)e^{it}/L)|\thinspace dt
 \ge \frac{\kappa L}{\pi}-O_A(\log L). \tag{8}
$$

The whole circle lies in the disk of (4) for large $n$. The mean
of $(1-\Re s) _ +$ there is at most $(r+1)/(\pi L)$. If
$\sum_{\mathcal H}\log|\Delta_H|\le CB+O(1)$, (4) bounds the left
side of (8) by

$$
\left(\frac{\theta(\kappa+1/L)}{\pi}+\epsilon\right)
 (CA L+O(1))+O_{\delta,\theta,\epsilon}(1).
$$

This is impossible for $\theta<1/(CA)$ by choosing $\epsilon$ small
enough. It remains to produce the two lists.

## 3. A list without any zero hypothesis

Use the [odd-power exclusion C5.66](2026-12-12-odd-exponents.md)
and [the fields in the three-exponent proof, §2](2026-12-12-three-exponents.md).
Their size conditions hold since $B\le A L$. Here $R$ is nonsquare,
$K=\mathbb Q(\sqrt R)$ and

$$
\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)
$$

are positive norm-one elements larger than one. Neither is an
$\ell$-th power in $K$ for $\ell=7,11$.

### Avoiding a possible single very close zero

For either prime $\ell$ take $M_\ell=K(\zeta_\ell)$ and let
$F_\ell$ be the fixed field of the involution conjugating $K$ and
inverting the roots of unity. Both primes are $3\bmod4$, so the
unique quadratic subfield of the prime cyclotomic field is imaginary.
In particular $[M_\ell:K]=\ell-1$. The group of $F_\ell$ over
$\mathbb Q$ is cyclic of order $\ell-1$ with quotient map
$(a,e)\mapsto ae\in\mathbb F_\ell^\times$ from the group of $M_\ell$,
where $a$ acts on $\zeta_\ell$ by the power $a$ and $e=\pm1$ acts
on $\sqrt R$ by multiplication.

The unique quadratic subfield of $F_\ell$ is
$\mathbb Q(\sqrt{-\ell R})$. Indeed the quadratic character of $ae$
is the product of the Legendre symbol of $a$ and $e$. The quadratic
Gauss sum for $\ell$ has square $-\ell$ as in
[the cyclotomic argument](2026-12-12-dirichlet-gap.md).
Thus $F_7$ and $F_{11}$ have trivial intersection since their degrees
have greatest common divisor two and their quadratic fields differ.
They and $F_7F_{11}$ have bounded degree and logarithmic discriminant
$O_A(L)$, by containment in $K(\zeta_{77})$ and the polynomial
discriminant of $X^2-R$ over that fixed cyclotomic field.

At least one of $F_7,F_{11}$ has no zero at $|w_\rho|<b$.
To see this, all three abelian zeta functions factor into Dirichlet
functions up to finitely many Euler factors by the cyclotomic argument.
The character groups of $F_7,F_{11}$ inside the dual of the compositum
intersect only in the principal character. At nontrivial zeros near 1
the principal function has no zero, since $(s-1)\zeta(s)$ is nonzero
in a fixed neighborhood of 1. The nonprincipal functions are holomorphic
there by partial summation, and omitted Euler factors have no zero or
pole at positive real part. Thus a zero in each smaller field would
supply at least two zeros with multiplicity in the compositum, contrary
to (5). Choose $\ell$ accordingly and put $F=F_\ell$.

### Passing to degree $\ell$

Write $\tau$ for one of $\gamma_+,\gamma_-,\gamma_+\gamma_-$.
If $\tau$ is not an $\ell$-th power in $K$, let

$$
w=\tau^{1/\ell}>0,\qquad J_\tau=\mathbb Q(w+w^{-1}).
$$

The field $M_\ell(w)$ is Galois of degree $2\ell(\ell-1)$ over
$\mathbb Q$ by the norm and splitting argument in §2 of the
three-exponent proof. Explicitly, taking norms to $K$ and applying
Bézout keeps $\tau$ outside the $\ell$-th powers of $M_\ell$. Over
$M_\ell$ the splitting group of the radical is then a nontrivial
subgroup of the $\ell$-th roots of unity, hence the whole group.
The conjugates of $\tau$ are $\tau,\tau^{-1}$, so normality over
$\mathbb Q$ follows as well.

The $\ell$ conjugates of the generator of $J_\tau$ are

$$
t_i=\zeta_\ell^i w+\zeta_\ell^{-i}w^{-1}\qquad(i\in\mathbb F_\ell).
$$

They are distinct because $w>1$ and only $t_0$ is real. An
automorphism acting by $(a,e)$ on $M_\ell$ and sending
$w\mapsto\zeta_\ell^d w^e$ acts on indices by
$i\mapsto ae\thinspace i+ed$. All translations occur, and so do all nonzero
slopes. Thus $J_\tau$ has degree $\ell$, one real embedding and
normal closure $E_\tau$ with group the full group of affine maps of
$\mathbb F_\ell$. The quotient by translations gives $F$.

At any prime unramified in the closure, the coefficient of
$-\zeta' _ {J_\tau}/\zeta_{J_\tau}$ at $p^k$, divided by $\log p$,
equals the number of fixed indices of the $k$-th power of Frobenius.
Indeed its cycle lengths on the embeddings are the residue degrees,
and a cycle of length $f$ contributes $f$ if $f\mid k$ and zero otherwise.
Write $Z_H=-\zeta' _ H/\zeta_H$ and $U_\tau=Z_{J_\tau}-Z_\mathbb Q$.
The corresponding normalized coefficient of $U_\tau$ is

$$
\begin{cases}
 0&\text{if the slope is not }1,\\
 \ell\thinspace\mathbf1_{v=0}-1&\text{if the slope is }1
                    \text{ and the translation is }v.
 \end{cases} \tag{9}
$$

In the degree $\ell(\ell-1)$ regular action the fixed count is that
degree at the identity and zero elsewhere. Comparing the actions in
(9) proves the zeta identity

$$
\zeta_{E_\tau}=\zeta_F(\zeta_{J_\tau}/\zeta_\mathbb Q)^{\ell-1}
$$

up to finitely many Euler factors, by equality of logarithmic
derivatives at all unramified prime powers. Hence a zero of
$\zeta_{J_\tau}$ with $|w_\rho|<b$ would have multiplicity at least
$\ell-1$ in $\zeta_{E_\tau}$, impossible by (5) with the discriminant
bounds below.

If the product $\tau=\gamma_+\gamma_-$ is an $\ell$-th power in $K$,
define $U_\tau=Z_F$ instead. For its positive root $w\in K$, the
norm is one since $\ell$ is odd, so the same index action has
translation zero for every automorphism. Its coefficient in (9) is
indeed that of $Z_F$.

### An exact cancellation at every small prime power

Take the combination

$$
Z_F-U_{\gamma_+}-U_{\gamma_-}+U_{\gamma_+\gamma_-}. \tag{10}
$$

Its coefficients as a linear combination of $Z_H$ sum to 1 if
the product is not an $\ell$-th power, and to 2 otherwise. Divide
by that sum. All three radical actions can be taken in a common
splitting field. Their slopes agree and the third translation is the
sum of the first two since the chosen roots multiply. This also covers
the case where the third root belongs to $K$.

Let $p^k\le n$, $p\nmid 2\ell R(R-1)$. If the slope of the $k$-th
power of Frobenius is different from one, all four terms vanish.
Otherwise $p$ has residue degree dividing $k$ in $F$. As in
[the local splitting proof](2026-12-12-three-exponents.md#2-passing-to-the-smaller-field),
at least one of $E_{\gamma_\pm}/F$ splits over a prime of $F$
above $p$. Indeed $x,y$ reduce to signs, so one of the $\gamma_\pm$
reduces to a sign. All its $\ell$-th roots are then in the residue
field over $M_\ell$ and simple there. The intervening degree from
$F$ to $M_\ell$ is two, coprime to $\ell$, so splitting descends to
$E_{\gamma_\pm}/F$. All the extensions are unramified here because
the radicals are units and $p\nmid 2\ell R$. Thus one of the first
two translations is zero. Its normalized coefficient in (9) equals
$\ell-1$, that of $Z_F$, and the other equals the third. This proves
exact vanishing in (10).

### Discriminants

Each relevant $\gamma_\pm$ has finite valuations supported above
$R-1$, since numerator and denominator have norm $1-R$. This also
holds for the product. By [the local lattice calculation, §3](2026-12-12-two-radicals.md#3-the-ramification-cost-of-both-extensions),
adjoining any of these $\ell$-th roots to $M_\ell$ costs at most
$\log\ell+(1-1/\ell)\log(R-1)$ in the logarithm of the root
discriminant. Indeed the indicator of a valuation not divisible
by $\ell$ is at most the valuation of $R-1$. As the base costs at
most $B/2+\log2+\log\ell$, all auxiliary fields have the bounds
needed in (5). A subfield cannot have larger root discriminant.
For $F$ and at most three degree $\ell$ fields we therefore have

$$
\sum_{H\in\mathcal H}\log|\Delta_H|
 \le\left(\frac{\ell-1}2+3\left(\frac{3\ell}2-1\right)\right)B+O(1)
 \le52B+O(1).
$$

The extra $\mathbb Q$ in (10) can be discarded. For example
$\zeta(s)=s/(s-1)-s\int_1^\infty\lbrace t\rbrace t^{-s-1}\thinspace dt$ for $\Re s>0$,
so there is no zero in $|s-1|\le1/4$. This proves all requirements
for the unconditional list.

## 4. The quartic list under Dirichlet GRH

Use $T=\mathbb Q(\sqrt2)$ and the character group data in
[the quartic proof, §§1–4](2026-12-12-cubic-exception.md).
Equation (2) there gives exactly the vanishing required in §1 for

$$
2Z_T+\sum_{1\ne v\in V}\lambda(v) Z_{H_v},\qquad H_v=T(\sqrt v),
 \qquad M=2R(R-1).
$$

The coefficients sum to 1. In detail the vanishing at every prime
ideal power of $T$ of norm at most $n$ gives vanishing at every
rational prime power in that range after summation. The coefficient
and discriminant bounds follow from $|V|\le16$ and (4) there.
All abelian fields can be discarded by B3.15. Representatives of
the remaining isomorphism classes number at most four, since $v$ and
$(-R)v$ give conjugate fields.

For such a field $H_v$, let $N_v$ be its normal closure. Over $T$ this
is biquadratic with three quadratic fields $H_v,H_{(-R)v}$ and
$D=T(\sqrt{-R})$. The splitting characters give

$$
\zeta_{N_v}\zeta_T^2=\zeta_{H_v}^2\zeta_D
$$

away from finitely many Euler factors. This follows by summing the
three nontrivial characters and the trivial one to get the regular
character at every prime-ideal power. The logarithmic discriminant
of $N_v$ is $O_A(L)$, since $N_v=H_v(\sqrt{-R})$ and the adjoining
polynomial has discriminant $-4R$. As $T$ is zero-free in the disk
under consideration, any zero of $H_v$ with $|w_\rho|<b$ would
contribute at least twice to $N_v$, contrary to (5).

For the sharper total discriminant use
[the exceptional fourth power C5.71, §1](2026-12-12-dirichlet-gap.md).
Its size hypothesis holds eventually. For the maximal extractions
in the quartic proof, exactly one generator $d$ is of negative norm
class $-2R$ in $T$, and the other is a rational class $d_0=R(R-1)$
modulo squares. Indeed the exceptional fourth root lies in
$\sqrt2 K$ and the other ratio is unextracted, with $d$-class the
product of the two original classes. Thus one may take representatives
from

$$
d,\quad \omega d,\quad d_0d,\quad \omega d_0d,\qquad
 \omega=2+\sqrt2.
$$

This uses the pairing by $-R$. One can overcount duplicates in this
list when bounding discriminants.

At odd primes the relative discriminant cost for $H_v/T$ is at
most the indicator of odd valuation by §3 of the quartic proof.
For an odd rational prime $p\mid R$ with $e=v_p(R)$ odd, the norm
class $-R$ or $-2R$ implies that $p$ splits in $T$, with exactly
one of its two valuations odd for each $v$. Thus the discriminant
cost over $p$ for each field is at most $\log p$. For $e$ even
the cost is at most $2\log p\le e\log p$. For an odd $p\mid R-1$
with odd exponent, multiplication by $d_0$ switches valuation parity
at every prime over $p$, so only two of the four entries pay at
each of these primes. Their total cost is at most $4\log p$.
For even positive exponent $e$ the cost across all four is at most
$8\log p\le4e\log p$. All other odd primes have zero cost and the
dyadic and base-field costs are bounded absolutely, as in §3 there.
This yields

$$
\sum_{H\in\mathcal H}\log|\Delta_H|\le4\log R+4\log(R-1)+O(1)
 \le8B+O(1).
$$

This completes the proof for the quartic list.

## 5. Removing a possible extremely close zero

**Unconditional.** Under (1), fix a positive integer $d$ and $U>0$.
There is a constant $b'=b'(A,d,U)>0$ such that for every sufficiently
large $n$ in (1), **every** number field $P$ with

$$
[P:\mathbb Q]\le d,\qquad \log|\Delta_P|\le U L
$$

has no zero of $\zeta_P$ in

$$
|1-\rho|< b'/L. \tag{11}
$$

This restriction is simultaneous over the fields. It is conditional
on the existence of the short pair (1), with no zero hypothesis.
In particular it allows the Jensen argument of §§1–2 for the entire
quartic list **without Dirichlet GRH**.

### Repulsion at bounded scale

Consider any sequence $L\to\infty$ of scales and fields $W$ of bounded
degree with $\log|\Delta_W|=O(L)$. We show that if one zero has
$w_1=L(1-\rho_1)\to0$, every other zero eventually leaves each fixed
disk in the $w$-plane. Count multiplicity throughout this argument.

For fixed integer $k\ge3$ differentiate the logarithmic derivative
formula (3.6) of Grenié and Molteni $k-1$ times at $1+1/L$.
The sum of Euler coefficients weighted by
$(\log m)^{k-1}m^{-1-1/L}$ is nonnegative. Dividing by $(k-1)!\thinspace L^k$
and keeping the pole at one gives

$$
\sum_\rho\Re(1+w_\rho)^{-k}\le 1+O_k(L^{-k}). \tag{12}
$$

In detail the pole contributes 1, each zero enters the normalized
Euler sum with a minus sign, and the pole at zero and the gamma
derivatives contribute $O_k(L^{-k})$. The constant terms disappear.
The differentiated series converges locally uniformly off the zeros
by the order-one product (3.5) there.

Remove the designated $w_1$. If another zero remained bounded along
a subsequence, pass to a further subsequence on which the remaining
points converge on compact sets to a nonempty multiset in $\Re w\ge0$.
For clarity, (5) at $u=1$ gives the uniform bound
$\sum_\rho |1+w_\rho|^{-2}=O(1)$. In each list order the complex
numbers $a=(1+w)^{-1}$ by decreasing modulus, padding by zeros
if needed. Each $j$-th modulus is $O(j^{-1/2})$. Diagonal compactness
gives limits $a_j$ for every coordinate and at least one is nonzero.
Dominated convergence for $k\ge3$ gives from (12)

$$
\sum_j\Re a_j^k\le0,\qquad k=3,4,\ldots.
$$

This is impossible. The largest modulus $m>0$ occurs finitely often.
There are arbitrarily large integers $k$ for which the arguments of
all the maximal terms multiplied by $k$ approach zero modulo $2\pi$.
For example choose a convergent subsequence of their simultaneous
unit powers with successive index gaps tending to infinity, and take
those gaps. Divide the power sum by $m^k$ along these integers. The
smaller terms tend to zero in total by domination by
$\sum_j |a_j/m|^3$, leaving the positive number of maximal terms.
This proves the required repulsion.

### Putting two zeros in one field

If (11) fails, there is a sequence of putative pairs with $n\to\infty$
and fields $P$ as specified having a zero with $w_1\to0$. On that
same sequence (3) for the unconditional list of §3 with $\eta=1$
and fixed sufficiently large $r$ supplies a second zero of a field
$H$ at $c r\le |w_2|<r$. Form the compositum $W$ of the normal
closures of $P$ and $H$ over $\mathbb Q$. Its degree is bounded
and $\log|\Delta_W|=O_{A,d,U}(L)$. Indeed adjoining all conjugate
fields takes a bounded number of steps. For one step, for fields
$D,E$, the order $\mathcal O_D\otimes_\mathbb Z\mathcal O_E$ in the
finite étale $E$-algebra $D\otimes_\mathbb Q E$ has relative
discriminant $\Delta_D\mathcal O_E$ by base change of the trace
pairing. The maximal order in the product of fields has discriminant
dividing this ideal. The compositum $DE$ is one factor, giving

$$
\log|\Delta_{DE}|
 \le [DE:E]\log|\Delta_E|+[E:\mathbb Q]\log|\Delta_D|.
$$

Both $W/P$ and $W/H$ are Galois. The Aramata–Brauer divisibility
theorem implies that both zeros persist in $\zeta_W$. For the exact
statement see M. Ishida (1957), [On the divisibility of Dedekind's
zeta-functions](https://doi.org/10.3792/pja/1195525020),
*Proceedings of the Japan Academy* 33, 293–297,
[Main Theorem, pp. 294–295, first case](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-33/issue-6/On-the-divisibility-of-Dedekinds-zeta-functions/10.3792/pja/1195525020.pdf#page=2).
For a Galois extension the subgroup denoted $H$ in that theorem is
trivial, so its hypothesis (I) holds and the quotient of zeta
functions is entire. The two zeros then contradict the repulsion
just proved. This gives (11).

## 6. Many zeros in quartic fields without a zero hypothesis

Retain every $H_v$ with $v\ne1$ in the quartic argument of §4,
one representative per isomorphism class. This gives at most fifteen
quartic fields containing $\sqrt2$. The extra field $T$ in the sum
can be omitted because its nontrivial zeros persist in $H_\omega$
by [the quartic proof, §3](2026-12-12-cubic-exception.md).
The prime cancellation there is unconditional, as is its bound

$$
\sum_{H\in\mathcal H}\log|\Delta_H|\le 32B+O(1).
$$

All these fields satisfy (11), with for example $d=4$ and
$U=32A+1$. Thus (2), (3) and (8) hold **unconditionally** for this
quartic list. In particular (4) just for quartic fields containing
$\sqrt2$, with $\theta<1/(32A)$, eventually excludes (1) with no
separate hypothesis about zeros. For the cubic gap it suffices to
take $\theta<1/96$. At $\theta=0$ it forces eventual exclusion of
every fixed gap.

### Smaller degrees in the odd-exponent test

A second unconditional list uses at most four fields of degrees at
most seven and has

$$
\sum_{H\in\mathcal H}\log|\Delta_H|\le (35/2)B+O(1). \tag{13}
$$

Use the exponent choice $\ell=3,5,7$ of
[the three-exponent proof, §1](2026-12-12-three-exponents.md).
Neither ratio is an $\ell$-th power and $[M_\ell:K]=\ell-1$ for the
chosen prime, including the exclusion $K\ne\mathbb Q(\sqrt5)$ there.
Form $F_\ell$ and the at most three fields $J_\tau$ in §3 above.
The only use of $7,11$ in that section which needs replacing is the
avoidance of an exceptionally close zero. This now follows from (11)
for all the chosen fields. Equations (9)–(10) and the cancellation
are unchanged.

For (13), at each integer-normalized prime valuation $v$ on $M_\ell$,
write $a=v(\gamma_+)$, $b=v(\gamma_-)$, $s=v(R-1)$. As in
[the ramification calculation](2026-12-12-three-exponents.md#3-bounding-the-total-discriminant)
we have $|a|+|b|\le s$. Let $\nu=3$ if $\ell=7$, and $\nu=1$
otherwise. In the case $\ell=7$ one ratio is a cube and the other
is a fifth power by the choice rule. Thus any nonzero $a$ or $b$
has absolute value at least $\nu$. Consequently

$$
\mathbf1_{\ell\nmid a}+\mathbf1_{\ell\nmid b}
 +\mathbf1_{\ell\nmid(a+b)}
 \le 2(\mathbf1_{a\ne0}+\mathbf1_{b\ne0})\le 2s/\nu.
$$

The three degree $\ell$ fields cost at most three times $\ell$ times
the base logarithmic root discriminant, plus the total cost of
adjoining the roots weighted by $\ell$. Using the local lattice as
in §3 and including $F_\ell$ gives the coefficient of $B$ at most

$$
\frac{\ell-1}2+\frac{3\ell}2+\frac{2(\ell-1)}{\nu}
 \le\frac{35}2.
$$

The respective values are $19/2,35/2,35/2$. This proves (13).
The resulting list satisfies (2), (3) and (8) unconditionally.
For the cyclic fields of degrees $2,4,6$ and the corresponding
degree $3,5,7$ fields with affine normal closures in this construction,
(4) with $\theta<2/(35A)$ therefore suffices. For the cubic gap
one may take $\theta<2/105$.

The original unconditional list in §3 still supplies the starting
point for the proof of (11). The smaller lists are consequences of
that proof. None of these growth tests proves the necessary upper
bounds on the zeta functions.

## Evidence and limits

The analytic input is the unconditional part of Grenié and Molteni,
§3, cited in §1. The proof of the local Jensen estimate is given
above, including the zero count and the treatment of primes deleted
from the Euler products. The algebraic inputs are the linked C5.66,
the field and local splitting arguments used for C5.68, and the
quartic and Dirichlet arguments used for C5.63 and C5.71. The proof
does not require a zero-free region for arbitrary varying fields.
In particular the choice between 7 and 11 handles a possible
exceptionally close zero of a cyclic field.

The test (4) supplies an alternative to exact zero locations. This
argument gives no bound of the required strength on the values in
(4), and no contradiction from Dirichlet GRH alone.
