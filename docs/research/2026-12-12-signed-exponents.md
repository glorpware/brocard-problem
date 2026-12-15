# The two signed unit exponents at every factorial

Let $n\ge2$ be an integer, $F=n!$, $L=\log n$ and $e_p=v_p(F)$.
All logarithms are natural. For $s=+1,-1$ write

$$
E_s=\mathbb Q(\sqrt{F(F+s)}),\qquad
 \xi_s=2F+s+2\sqrt{F(F+s)}=\varepsilon_s^{k_s},
 \qquad h_s(Z)=Z^2(Z-3)-4sF .
$$

Take the positive square root. In the **full ring of integers**,
$\varepsilon_s$ is the least unit greater than one at this embedding
and positive at both embeddings. Existence, cyclicity and the trace
identities used below are in [the signed construction, §§1–3](2026-12-12-mirror-capacity.md).

**The all-index restriction is**

$$
k_-\mid3,\qquad k_+\mid12,\qquad 3\nmid\gcd(k_+,k_-).
 \tag{1}
$$

For each sign, $3\mid k_s$ exactly when $h_s$ has an integer root.
Thus at least one of the two cubics is irreducible at every index.
The [paired class group quotient](#4-what-survives-at-every-level)
loses at most a single factor of three in **total**, even where
individual irreducibility is unknown.

| Range | Additional conclusion | Basis |
|---|---|---|
| $2\le n\le10^8$ | Both cubics are irreducible | [Finite evidence, §5](2026-12-12-mirror-capacity.md), including [A8.80](../../ai/A8.80.md) |
| $n>10^8$ | A polynomial of degree 15 gives at most one candidate per sign by modular reduction | §5 |
| $L\ge550$ | A single remainder per sign suffices. At a Brown index $F+1=m_0^2$, $m_0>0$, the unit $m_0+\sqrt F$ cannot have exponent $h=6$ | §§3, 5–6 |
| $L\ge6000$ | Both cubics are irreducible. The full paired quotient exists | §§4–6 |

The open interval for individual cubic irreducibility is now
$10^8<n<\exp(6000)$. A bound on the number of modular lifts does
not bound the size of the integers used in them. The results leave
the Brocard–Ramanujan classification open.

These are informal AI-written deductions. No abc or other conjectural
input enters. The numerical estimates below are inequalities on whole
intervals. The proof of (1) does not use a replay of a factorial screen.
It uses the published search [P2.1](../../ai/P2.1.md) for the small
part of the eighth-power question. The [claim index](../../INDEX.md)
records review status.

## 1. Odd divisors other than a single three

Here we adapt the progression argument of [A6.24](../../ai/A6.24.md)
to both signs and the maximal orders. We give the estimates independently
of that candidate and its finite certificates. For numerical inequalities
one may use $0.69<\log2<0.7$ and $1.09<\log3<1.10$. All short decimal
log brackets here and below follow, for example, by reducing to
$1\le x\le2$, putting $z=(x-1)/(x+1)$ and using

$$
0\le \log x-2\sum_{j=0}^7\frac{z^{2j+1}}{2j+1}
 \le\frac{2z^{17}}{17(1-z^2)}.
$$

### Prime support

Suppose $\xi_s=\beta^\ell$ for a prime $\ell\ge5$. As in the signed
construction, $t=\beta+\beta^{-1}$ is an integer greater than two.
With $A=t-2s$ and $u=s\beta$,

$$
4F=A U^2,\qquad
 U=\sum_{j=-(\ell-1)/2}^{(\ell-1)/2}u^j\in\mathbb Z,\qquad
 (t-2)^\ell<4F.
 \tag{2}
$$

At a prime over $p\mid U$, either $u$ reduces to 1 and $p=\ell$,
or its reduction has order $\ell$. Frobenius permutes the two roots
of $X^2-stX+1$, so in the latter case $p\equiv\pm1\bmod\ell$.
In particular neither 2 nor 3 divides $U$, and
$2^{e_2+2}3^{e_3}\mid A$. For $n\ge4$ this gives
$t-2\ge A-4\ge7A/8$ and

$$
U^2>\tfrac78(4F)^{1-1/\ell}>F^{4/5}.
 \tag{3}
$$

For a ninth power $\xi_s=\beta^9$ put
$T=\beta^3+\beta^{-3}$, $V=1+sT$. The cubic identity gives
$4F=(T-2s)V^2$ and $T-2<(4F)^{1/3}$. Thus for $n\ge4$,
$T-2s<2(4F)^{1/3}$ and $V^2>F^{2/3}$.
If $p\mid V$ and $p\ne3$, the reduction of $(s\beta)^3$ has
order three, so $s\beta$ has order nine and $p\equiv\pm1\bmod9$.
Moreover $v_3(V)\le1$. Indeed $V=r^3-3r+1$ for
$r=s(\beta+\beta^{-1})$. When divisible by three it has
$r\equiv-1\bmod3$ and $V\equiv3\bmod9$.

### Progression estimates

For $q=\ell$ or $9$ the two classes $\pm1\bmod q$ contain all the
possible prime factors just found apart from the prime dividing $q$.
A prime $p$ contributes at most $\log p/(p-1)$ to the logarithm of
the square divided by $n$, since it is odd and $e_p\le n/(p-1)$.
The necessary lower bounds by (3) and its ninth-power counterpart
are $\tfrac45(L-1)$ and $\tfrac23(L-1)$ respectively, using
$\log F\ge n(L-1)$.

Write $\theta(x;q,a)=\sum_{p\le x,\ p\equiv a\bmod q}\log p$.
If the sum $\theta_\pm$ for the two classes is at most
$a x+b\sqrt x$ with $b\ge0$ for $x\ge m>1$, their portion above $m$ for
$n\ge m$ is bounded by

$$
\sum_{\substack{m<p\le n\cr p\equiv\pm1\bmod q}}\frac{\log p}{p-1}
 \le \frac m{m-1}\left[a(1+L-\log m)+\frac{2b}{\sqrt m}\right].
 \tag{4}
$$

Use $1/(p-1)\le m/((m-1)p)$, then partial summation, dropping
$-\theta_\pm(m)/m$. The endpoint $b/\sqrt n$ is absorbed by the
negative term $-2b/\sqrt n$ from the integral.

For $q\le13$, [Ramaré and Rumely, Theorems 1–2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2)
give error at most $2.072\sqrt x$ per reduced class on
$1\le x\le10^{10}$ and $0.004560 x/\varphi(q)$ for $x\ge10^{10}$,
relative to the main term $x/\varphi(q)$ in the sense of an absolute
difference. Take $a=2.01/\varphi(q)$ and $b=4.144$. The complete
small lists are

| $q$ | Primes through 64 in the two classes or dividing $q$ |
|---|---|
| 5 | 5, 11, 19, 29, 31, 41, 59, 61 |
| 7 | 7, 13, 29, 41, 43 |
| 9 | 3, 17, 19, 37, 53 |
| 11 | 11, 23, 43 |
| 13 | 13, 53 |

For prime $q$ the first row dominates term by term since
$\log x/(x-1)$ decreases. Replacing $\log p$ in that row by
$0.7\lceil\log_2 p\rceil$ gives $77701/52200<1.5$.
For $q=9$ the same substitution away from 3 gives
$11431/18720<0.611$.

For prime $q\le13$ and $n\ge512$, (4) at $m=64$ and $\log64>4.14$
give

$$
n^{-1}\log U^2
 < 1.5+0.511(L-3.14)+1.053 < 0.511 L+0.95
 < \tfrac45(L-1),
$$

where $L\ge\log512>6.21$. For $q=9$ and $n\ge64$, use
$2\log3/n<0.035$ in place of the full 3-block. The bound becomes

$$
n^{-1}\log V^2
 <0.611+0.035+\tfrac{64}{63}[0.335(L-3.14)+1.036]
 <0.341L+0.65<\tfrac23(L-1)
$$

since $L>4.14$. For $17\le n<64$ the upper bound
$0.611+2.2/17$ already suffices since $\log17>2.8$. For
$2\le n<17$ the only possible prime divisor of $V$ is 3 with
exponent at most one, impossible since $T=t^3-3t\ge18$.

For primes $q\ge17$ let $h=\log q$. Up to $q^2$ the nonexceptional
primes are $2qj\pm1$ with $1\le j\le q$. Their denominators
$p-1$ are at least $2(q-1)j$. Including $q$, the prefix is at most
$(2h^2+3h)/(q-1)<2.77$ by the harmonic sum bound,
$h\le\sqrt q$ and $h\le q/5$ for $q\ge17$.
[Montgomery and Vaughan, Theorem 2 (1.10), p. 121](https://doi.org/10.1112/S0025579300004708)
give $\pi(x;q,\pm1)\le2x/((q-1)\log(x/q))$ per class for $x>q$
(take the left endpoint tending to zero). Thus
$\theta_\pm(x)\le8x/(q-1)$ for $x\ge q^2$. At $m=q^2$ the
right side of (4) is at most $0.51(L-4)$ since $h>2.5$.
For $n\ge512$ this last bound also covers the empty tail if
$n<q^2$. The total $0.51L+0.73$ again contradicts (3).

### The small range for primes at least five

For $2\le n\le5$, $A\ge8$ gives $(t-2)^5\ge4^5>4F$.
For $6\le n<32$, the first Legendre terms give
$A\ge(2/3)(\sqrt2\sqrt[3]3)^n>(2/3)2^n$. Thus
$(t-2)^5>(7/12)^5 2^{5n}>4\cdot16^n\ge4F$, by the
arithmetic mean bound $F\le((n+1)/2)^n$.
For $32\le n<512$, the first three terms for each prime give

$$
e_2+2\ge7n/8-1,\qquad e_3\ge13n/27-3,\qquad
 t-2>\gamma^n/64,\qquad \gamma=2^{7/8}3^{13/27}.
$$

Here $\gamma^5>288$ since $3^{88}>2^{135}$.
For $n<256$ use $F\le128^n$ and $(288/128)^n>2^{32}$.
For $256\le n<512$ use $F\le256^n$ and $(9/8)^8>2$.
Both give $(t-2)^5>4F$, contrary to (2).
This finishes the odd divisors apart from three.

## 2. A uniform bound for complete blocks at primes splitting in $\mathbb Q(\sqrt2)$

**Split-block lemma.** For every integer $n>10^8$, let $\chi$ be
the quadratic character modulo 8, equal to 1 at $1,7$, to $-1$ at
$3,5$ and to zero at even integers. Then

$$
\boxed{\quad
 \log\negthinspace\prod_{\substack{p\le n,\ p\ \mathrm{odd}\cr(2/p)=1}}p^{e_p}
 <\tfrac12\log F-\tfrac n2 .
 \quad} \tag{5}
$$

There is **no parity restriction** on $e_p$ in this product.
For odd primes $(2/p)=\chi(p)$, as follows also by considering
a primitive eighth root $w$ in a finite field. The element
$w+w^{-1}$ squares to 2 and is fixed by Frobenius exactly when
$p\equiv\pm1\bmod8$.

Let $\Lambda$ denote the von Mangoldt function and put

$$
S=\sum_{p\le n}\chi(p)e_p\log p,\qquad
 T=\sum_{d\le n}\chi(d)\Lambda(d)\lfloor n/d\rfloor .
$$

At every prime of character $-1$ the even powers increase $T$
relative to $S$. Keeping just $3^2$ and $5^2$ gives

$$
T-S\ge2\lfloor n/9\rfloor\log3+2\lfloor n/25\rfloor\log5>0.37n.
 \tag{6}
$$

Indeed $2(1.09/9+1.6/25)-0.37=1/4500$ covers the floor losses.

Write $H(x)=\sum_{j\le x}\chi(j)/j$, $c=H(\infty)$ and
$D_n=\sum_{j\le n}\chi(j)\log j/j$. Partial sums of $\chi$ lie in
$[-1,1]$. Thus $|H(x)|\le1$, $|c-H(x)|\le2/x$ and
$c\ge H(13)>1/2$ since the partial sum at 13 is $-1$.
The partial sum at 17 is $1$, so $D_n\le D_{17}$ by partial
summation with the decreasing weights beyond 17. In fact

$$
D_{17}=-\frac{\log3}{9}-\frac{\log5}{5}+\frac{\log7}{7}
 -\frac{\log11}{11}-\frac{\log13}{13}
 +\frac{\log15}{15}+\frac{\log17}{17}<-0.21 .
$$

Use the lower bounds $1.09,1.60,2.39,2.56$ in the negative
terms and the upper bounds $1.95,2.71,2.84$ in the positive ones.

Expand $\log j=\sum_{d\mid j}\Lambda(d)$ and use complete
multiplicativity. Then

$$
cT-nD_n=\sum_{d\le n}\chi(d)\Lambda(d)
 \left[c\lfloor n/d\rfloor-(n/d)H(n/d)\right].
 \tag{7}
$$

The bracket has magnitude at most 3. For $x\ge n/48$ we have

$$
\psi(x)=\sum_{d\le x}\Lambda(d)\le1.005x,\qquad
 \left|\sum_{d\le x}\chi(d)\Lambda(d)\right|\le0.005x.
$$

For $x\le10^{10}$ apply [Ramaré and Rumely, Theorem 2](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2)
at moduli 1 and 8. The four character terms cost at most
$4\cdot1.745\sqrt x<0.005x$ since $x>10^8/48$.
Above $10^{10}$ Theorem 1 gives error $0.004560 x/\varphi(q)$
per class and the main terms of the character cancel.

The portion of (7) through $n/48$ costs at most
$3\cdot1.005n/48<0.063n$. On $(n/(j+1),n/j]$ for $1\le j\le47$
use the smooth weight $cj-nH(j)/x$ with its **right-hand limit at
the excluded left endpoint**. Both endpoint magnitudes are at most
3, and the derivative is bounded by $n/x^2$. Partial summation over
these intervals costs at most

$$
0.005n\left[3\sum_{j=1}^{47}\left(\frac1j+\frac1{j+1}\right)
 +\log48\right]<0.14n
$$

by $\sum_{j\le48}1/j<4.5$ and $\log48<4$.
Thus $cT<(-0.21+0.063+0.14)n<0$. By (6), $S<-0.37n$.
Finally $e_2\log2\ge(15n/16-4)\log2>0.64n$. The logarithm on
the left of (5) is $(\log F-e_2\log2+S)/2$, proving the lemma.

### No eighth power on the positive side

If $\xi_+=\beta^8$ with $\beta$ totally positive of trace $v>2$,
the identity from [the signed construction, §3](2026-12-12-mirror-capacity.md)
reads

$$
4F=(V^2-4)V^2,\qquad V=v^2-2.
$$

Hence $V^2>2\sqrt F$. Also $V$ must be even, so $v$ is even and
$v_2(V)=1$. Every odd prime of $V$ has $(2/p)=1$. Consequently
$V^2/4$ divides the product in (5), which is too small.
For $2\le n\le10^8$ an eighth power would first require $F+1$
square. [P2.1](../../ai/P2.1.md) leaves only $4,5,7$. At 4 and 5,
$(\sqrt{F+1}+1)/2$ is 3 or 6, precluding even a fourth power.
At 7, $\sqrt{F+1}+\sqrt F=(6+\sqrt{35})^2$, and a totally positive
square root of $6+\sqrt{35}$ would have trace squared 14.
Alternatively [the placement comparison, §§1–2](2026-12-12-placement-comparison.md)
gives a direct small-range proof without P2.1, since its bound
on the split-prime product through $10^8$ is independent of (5).

## 3. The possible exponents and the Brown specialization

The positive square root of $\xi_s$ is $\sqrt{F+s}+\sqrt F$.
As explained in [the signed construction, §3](2026-12-12-mirror-capacity.md),
it lies in $E_s$ just when $F+s$ is a square, and then has norm
$s$. Thus $k_-$ is odd and $k_+$ is even exactly at a Brown index.
For cubes, the trace $t_s$ of a totally positive cube root would
satisfy $t_s^3-3t_s=4F+2s$, with $t_s\ge3$ an integer.
The two right sides differ by 4, while adjacent values of
$t^3-3t$ from $t=3$ on differ by at least 34. This proves (1).

At a Brown index $F+1=m_0^2$, $m_0>0$, write

$$
m_0+\sqrt F=\varepsilon_+^h\quad\text{in }\mathbb Q(\sqrt F).
$$

Here $k_+=2h$, so $h\in\lbrace1,2,3,6\rbrace$. In fact

$$
h=2^{\mathbf1_{\lbrace(m_0+1)/2\ {\rm square}\rbrace}}
    3^{\mathbf1_{\lbrace h_+\ {\rm reducible}\rbrace}}.
 \tag{8}
$$

A totally positive square root of $m_0+\sqrt F$ has trace
squared $2(m_0+1)$. Conversely $m_0=2a^2-1$ gives the root
$a+\sqrt{a^2-1}$ in $\mathbb Q(\sqrt F)$. The cubic equivalence
is the trace calculation in [§1 of the signed construction](2026-12-12-mirror-capacity.md).

If $3\mid h$, let $x>2$ be the trace of $\varepsilon_+^{h/3}$.
Then

$$
2m_0=x(x^2-3),\qquad 4F=(x^2-4)(x^2-1)^2 .
$$

Here $3\nmid x$ since $3\mid F$. After removing the sole factor
2, the two factors of $m_0$ are coprime and both exceed one.
Every prime dividing either exceeds $n$ since $m_0^2=F+1$.
In particular a prime-power Brown root would force $h\in\lbrace1,2\rbrace$.

If $h=6$, use instead the trace $v$ of $\varepsilon_+$. Then

$$
4F=(v^2-4)v^2(v^2-1)^2(v^2-3)^2.
$$

This is the square of $\varepsilon_+^6-\varepsilon_+^{-6}$.
Write

$$
W=\prod_{\substack{p\ge5\cr e_p\ {\rm odd}}}p^{e_p}.
$$

Every such prime divides $v^2-4$ and none of the other factors.
Hence $W\mid v^2-4$ and $W^6<4F$. The first bound in §6 excludes
this for $L\ge550$. The second excludes both cubics for $L\ge6000$.
Thus large Brown units have $h\in\lbrace1,2,3\rbrace$ and then $h\in\lbrace1,2\rbrace$
at these **explicit** thresholds. By P2.1 any remaining Brown
case with $3\mid h$ has $10^9<n<\exp(6000)$, and one with $h=6$
has $10^9<n<\exp(550)$.

These conclusions include generators with half-integral coordinates.
For such a generator $(x+y\sqrt D)/2$ with $D$ squarefree and
$x,y$ odd, its square still has odd trace $x^2-2$ while its cube
has integer coordinates $x(x^2-3)/2,\ y(x^2-1)/2$. The exponents
returning to $\mathbb Z[\sqrt D]$ form a subgroup of $\mathbb Z$,
so they are precisely the multiples of three. A Brown representation
in this case must have $h=3$ or 6. This distinguishes (8) from
the integer-coordinate index of [A6.24](../../ai/A6.24.md).

## 4. What survives at every level

Take any $n\ge9$ and any $m>1$ dividing

$$
M=3^{\lfloor(e_3-2)/2\rfloor}
    \prod_{5\le p\le n}p^{\lfloor(e_p-1)/2\rfloor}.
$$

Use $K_s=E_s(\zeta_m)^{\langle\tau_s\rangle}$ with
$\tau_s$ acting by quadratic conjugation and inversion of $\zeta_m$,
and set $K=K_+K_-$. Write $\mathrm{Cl} _ {\le n}$ for the ordinary
class group modulo all prime classes above primes through $n$.
Put $d_s=\gcd(k_s,m)$. Then

$$
[K:\mathbb Q]=2\varphi(m),\qquad
 \mathrm{Cl} _ {\le n}(K)\twoheadrightarrow
 d_+(\mathbb Z/m\mathbb Z)\times d_-(\mathbb Z/m\mathbb Z),
 \qquad d_+d_-\le3 .
 \tag{9}
$$

In particular the quotient has order at least $m^2/\gcd(3,m)$.
It is the full pair if $3\nmid m$. At $m=3$ at least one cubic
character always survives. At $m=M$ the logarithm of the order
remains $\log F+O(n)$.

Here are the changes to [the one-field proof, §§3–5](2026-12-12-mirror-quotients.md)
and [its paired descent, §4](2026-12-12-mirror-capacity.md).
Over $E_s(\zeta_m)$ write the positive radical as

$$
w_s=\xi_s^{1/m}=(\varepsilon_s^{k_s/d_s})^{1/(m/d_s)}.
$$

The exponent $k_s/d_s$ is coprime to $m/d_s$. The radical degree
is exactly $m/d_s$. Indeed the translation group injects into the
roots of unity of that order. A smaller group would put the
positive $\ell$-th root of $\varepsilon_s^{k_s/d_s}$ in the
abelian field $E_s(\zeta_m)$ for some prime $\ell\mid m/d_s$.
Such a real element has only real conjugates there. Over $E_s$
the odd root is unique among real roots, so it belongs to $E_s$,
contradicting the generator exponent. The case $m/d_s=1$ is trivial.
In coordinates defined using $\zeta_m$ the translations therefore
form $d_s(\mathbb Z/m\mathbb Z)$.

The local arguments still use the original polynomial $X^m-\xi_s$.
At $p\mid m$ the normalized valuation of $s\xi_s-1$ is $e_p/2$
and exceeds $v_p(m)+1/(p-1)$. At other primes over $F(F+s)$
lift the residue $1$ or $-1$ by Hensel. This gives splitting
over $F(F+s)$, while the other finite primes have separable
reduction and trivial inertia. The lifts $w_s\mapsto w_s^{\epsilon_s}$
for a quadratic sign $\epsilon_s$ still exist by the displayed
minimal polynomial of degree $m/d_s$. The central involution descends
as before, and unramifiedness and splitting survive because the
translation degrees are odd. The descended bases have no real places.

The disjointness and degree arguments for $K$ depend only on the
quadratic fields and $m$. In particular $[K:K_s]=2$.
After extending the bases to $K$ both coordinate projections are
still onto. Reversing the first square root alone acts by
$(a,b)\mapsto(-a,b)$. Taking differences and using the odd group
orders gives the whole first coordinate, hence the product.
Class field theory gives (9), with the upstairs signs
$\epsilon_s$ and cyclotomic exponent $b$ acting by $\epsilon_s b$
in each coordinate. Compatible choices of roots give ordinary
reduction on the displayed **subgroups** under ideal norms, even
when $d_s$ changes with the level. This uses the same Frobenius
restriction as in the paired descent.

At a Brown index $K_+$ uses $\sqrt F$ in place of
$\sqrt{F(F+1)}$. Already over $K_+$ the one-coordinate quotient
then has order $m/\gcd(h,m)$, since $m$ is odd. For example, at
every such $n\ge15$, $5\mid M$ and $9\mid M$. At level 5 one
gets a cyclic quotient of order five over a quartic field. At
level 9 one gets a quotient of order at least three over a field
of degree six even if the positive cubic fails. These are necessary
conditions and do not rule out an individual index on their own.

## 5. A bounded number of lifts for the remaining cubes

The forced-divisor idea also gives an exact single-candidate test.
Compare [A8.57](../../ai/A8.57.md) for a different equation.
Take $n\ge9$ and put

$$
N=4F/27,\qquad a_p=v_p(N),\qquad N_p=N/p^{a_p}.
$$

Since $e_3\ge4$, this is integral. An integer root of $h_s$ is
equivalent to

$$
N=u(u+s)^2,\qquad u,\ u+s\in\mathbb Z_{>0}. \tag{10}
$$

Indeed $4F=A(A+3s)^2$ for $A=t-2s$ from the cubic identity,
and $3\mid A$. Take $u=A/3$. Conversely $z=3su+3$ is a root.

Form $G=G_s$ as the product of the full blocks $p^{a_p}$ for
$p\mid N$ subject to **at least one** of the following tests.

* $a_p$ is odd.
* $p$ is odd and $-sN_p$ is a quadratic nonresidue modulo $p$.
* $p=2$ and $-sN_p\not\equiv1\bmod8$.

If $p\mid u+s$, then $a_p$ is even and $u\equiv-s\bmod p^{a_p/2}$.
Thus $-sN_p$ must be a nonzero square modulo $p$ for odd $p$,
or 1 modulo 8 at 2 since $e_2+2\ge9$. Coprimality in (10) gives
$G\mid u$ and $W\mid G$. By a prime in $(n/2,n]$, $W\ge5$.
Define $B=\sqrt{N/G}$, an integer coprime to $G$. Then $u=Gv^2$
for a positive integer $v$ and

$$
B=Gv^3+sv,\qquad
 v^6<4N/G^3 . \tag{11}
$$

Indeed all primes omitted from $G$ have even exponent, and
$Gv^3+sv>Gv^3/2$. Conversely a positive solution of this cubic
gives (10). In particular $G(G+s)^2>N$ suffices for exclusion.

For any $k\ge1$ put

$$
P_k(X)=\sum_{j=0}^{k-1} c_j X^j,\qquad
 c_0=1,\qquad c_j=\sum_{a+b+c=j-1}c_a c_b c_c \quad(j\ge1),
$$

with nonnegative indices. Modulo $G^k$ the unique root of the
cubic in (11) is

$$
v\equiv sB P_k(-sN)\pmod {G^k}. \tag{12}
$$

Indeed $P_k=1+XP_k^3$ modulo $X^k$, and $GB^2=N$. The difference
of two cubic values is the difference of the arguments times an
integer congruent to $s$ modulo $G$, proving uniqueness.
If $G^{6k+3}\ge4N$, (11) forces $0<v<G^k$. Take the least
nonnegative residue in (12), require it to be positive and check
the exact equality in (11). These conditions are necessary and
sufficient.

**Uniform choice of $k$.** For $n>10^8$ one may always take
$k=16$. For $L\ge550$ one may even take $k=1$ and require
$v<\sqrt G$ by $W^6>4N$ from §6. To cover the prefix, write
$H_m=\sum_{i=1}^m1/i$. For $n>10^8$, $n>(2m)^2$ and $j=1,3,\ldots,2m-1$
the primes in $(n/(j+1),n/j]$ exceed $\sqrt n$ and have $e_p=j$.
If $|\theta(y)-y|\le\delta y$ for $y\ge n/(2m)$, with $\theta$
the ordinary prime log sum, then

$$
\frac{\log G}{n}\ge\frac{\log W}{n}\ge
 \frac12 H_m-2m\delta .
$$

Each interval contributes at least $1/(j+1)-2\delta$ by applying
the bounds at both ends.

* When $L<100$, take $m=50$. Then $y\ge10^6$ and
  $\delta=0.0021$ suffices by Ramaré and Rumely, Theorems 1–2,
  at modulus one. Use $2.072\sqrt y$ through $10^{10}$ and
  $0.000213y$ thereafter. Thus $\log G>2n$ since $H_{50}>4.48$
  by direct summation.
* When $100\le L<550$, take $m=10^5$. Then $y>10^{30}$ and
  $\delta=10^{-6}$ by their Theorem 1. The trapezoid bound gives
  $H_m\ge\log m+1/2>12$, so $\log G>5.8n$.

Here $2.30<\log10<2.31$ also verifies the interval hypotheses.
In both cases $G^{99}>n^n\ge F>4N$. This proves the claimed
degree-15 test without a search through possible divisors of $B$.
No run of this test over the open interval is claimed.

## 6. Explicit onset for the two odd-block estimates

We prove the following two bounds on the **same** product $W$.

$$
\frac{\log W}{nL}>
 \begin{cases}
  0.17 & (L\ge550),\\
  0.334 & (L\ge6000).
 \end{cases} \tag{13}
$$

Consequently $W^6>4F$ in the first range and $W^3>16F$ in the
second, since $F\le n^n$. This makes the eventual exclusion from
[the signed construction](2026-12-12-mirror-capacity.md) effective.
The second bound improves the onset suggested by the heuristic
[A6.34](../../ai/A6.34.md). Related exponential sum estimates for
a different cube equation occur in [A8.76](../../ai/A8.76.md).
We use a smoothed parity function with no constant term, count
integers close to its jumps separately, and shorten the shifts
in the bilinear sums. The proof does not use either earlier bound.

### Prime bands and derivative estimates

Use the rows for one threshold $L_0$ at a time, with $x=L/L_0\ge1$.
On the half-open band $n^a<p\le n^b$,
$e_p=\sum_{j=1}^r\lfloor n/p^j\rfloor$ exactly. The last column
specifies the derivative order for the prime sum.

| $L_0$ | $a$ | $b$ | $r$ | $d$ |
|---|---|---|---|---|
| 6000 | 0.32 | $1/3$ | 3 | 5 |
| 6000 | $1/3$ | 0.4 | 2 | 4 |
| 6000 | 0.4 | 0.5 | 2 | 3 |
| 6000 | 0.5 | 0.55 | 1 | 3 |
| 6000 | 0.55 | 0.72 | 1 | 2 |
| 6000 | 0.72 | 0.99 | 1 | 1 |
| 550 | 0.55 | 0.72 | 1 | 2 |
| 550 | 0.72 | 0.90 | 1 | 1 |

Let $a_\ast,b_\ast$ be the outer endpoints for the selected threshold.
Use

$$
R=\lceil128L^2\rceil,\quad H=2^{15}R,\quad
 \mathrm e(y)=\exp(2\pi i y),\qquad
 \phi(t)=\frac n2\sum_{j=1}^r h_j t^{-j}
$$

for integers $1\le |h_j|\le H$. In particular $h_1\ne0$.
Here $R\le129L^2$, so $R\le 2^{33}x^2$ and
$H\le2^{49}x^2$ at $L_0=6000$, or $H\le2^{42}x^2$ at $L_0=550$.
The target for each row is an upper bound on

$$
Q=\frac1L\left|\sum_{n^a<p\le n^b}
               \frac{\log p}p\thinspace\mathrm e(\phi(p))\right|.
$$

Here is the analytic input. With $D=2^d$ and
$0<\lambda\le|g^{(d)}|\le\Lambda$ on an interval of length $Y$,
for $d=3,4,5$ and $\lfloor Y\rfloor>d$ we use

$$
\frac1Y\left|\sum_{X<j\le X+Y}\mathrm e(g(j))\right|
 \le11\max\left\lbrace
 \left(\frac{\Lambda}{\lambda Y}\right)^{2/D},
 \left(\frac{\Lambda^2}{\lambda}\right)^{1/(D-2)},
 (\lambda Y^d)^{-2/D}\right\rbrace. \tag{14}
$$

For $d=2$, $Y\ge1$, keep just the last two terms. For monotone
first derivative with $\theta\le |g'|\le1/2$, $\theta>0$, use
the unnormalized bound $1/\theta$. These are weaker forms of
[Arias de Reyna, Lemma 1, Lemma 10 (14), Theorem 11 (15)–(16) and Remark 14 (19)](https://arxiv.org/html/2407.02094v1).
All phases below are smooth with constant derivative sign at
the order used. One can conjugate the sum to reverse that sign.

### Removing the discontinuities

Put $\sigma(y)=(-1)^{\lfloor y\rfloor}$. Interpolate linearly
across the intervals of radius $1/(2R)$ at each integer to get
a continuous function $g$ of period two agreeing with $\sigma$
elsewhere. Then $|g|\le1$, $g(y+1)=-g(y)$, and its Fourier series
in $\mathrm e(hy/2)$ has only odd frequencies. The variations
of $g,g'$ over a period are $4,8R$, so integration by parts gives

$$
|a_h|\le\min\left(\frac2{\pi|h|},\frac{4R}{\pi^2h^2}\right)
$$

for its coefficients. The series converges absolutely and uniformly.
The truncation $g_H$ at $|h|\le H$ has error at most
$8R/(9H)<2^{-15}$. Splitting at $R$ and using
$\sum_{1\le h\le R,\ h\ {\rm odd}}1/h\le1+\tfrac12\log R$
gives

$$
\sum |a_h|\le\tfrac43(1+\tfrac12\log R)+1\le18x .
$$

In fact $\log R\le33\log2+2\log x$. For the parity product the
absolute error of replacing $\prod_j\sigma(n/p^j)$ by
$\prod_j g_H(n/p^j)$ is at most

$$
10^{-4}+\sum_{j=1}^r
 \mathbf1_{\lbrace\Vert n/p^j\Vert\le1/(2R)\rbrace},
$$

where $\Vert y\Vert$ denotes distance to the nearest integer. Interpolation
costs at most one per affected factor, and
$(1+2^{-15})^3-1<10^{-4}$ handles truncation.

To bound the exceptional sets, take a dyadic block $P<m\le2P$
meeting the union of the bands, $P$ a power of two. Count all
integers $m$ with $n/m^j\ge1$ and $\Vert n/m^j\Vert\le1/(2R)$ for fixed
$1\le j\le3$. We may take $X=n/P^j\ge1$.
If $X\le P/R$ there are at most $2X$ possible positive integer
targets. Each inverse interval has length at most $6P/(RX)$
since the derivative magnitude is at least $3X/(16P)$. This
counts at most $14P/R$ integers.

Otherwise use the nonnegative kernel

$$
\frac1R\left|\sum_{h=0}^{R-1}\mathrm e(hy)\right|^2
$$

whose value is at least $4R/\pi^2>R/3$ for $\Vert y\Vert\le1/(2R)$ by
the sine formula. The constant coefficient is 1 and the other
coefficients sum to $R-1$. For $1\le h<R$ put $T=hX$.
The third derivative magnitude of $hn/m^j$ is between
$T/(4P^3)$ and $60T/P^3$. By (14) the exponential sum over
the whole block divided by $P$ has magnitude at most

$$
11\max\lbrace(240/P)^{1/4},(14400 R n/P^4)^{1/6},(4R/P)^{1/4}\rbrace<1/R .
$$

Here $P/R<T\le Rn/P$. For a direct check, $P\ge n^{a_\ast}/2$ and

$$
2\cdot11^4 R^4(240+4R)<e^{a_\ast L},\qquad
 16\cdot11^6\cdot14400 R^7<e^{(4a_\ast-1)L}.
$$

At $x=1$ even $R\le2^{34}$ or $2^{27}$ respectively suffices.
With these bounds multiplied by $x^2$ the polynomial growth on
the left is at most $x^{14}$, dominated by either exponential.
Thus the kernel counts at most $6P/R$ integers.

Use $16P/R$ in both cases. There are at most
$2+1.5L<1.51L$ dyadic blocks and $\log(2P)\le L$. Summed with
weight $(\log p)/p$ the indicators therefore cost at most
$3\cdot16\cdot1.51L^2/R<0.6$ over the whole union.

### Prime sums on dyadic blocks

Fix a row and a block $(P,2P]$ meeting its band, so
$n^a/2\le P\le n^b$ and $z=\log(2P)\le L$. All estimates include
arbitrary half-open subintervals of this block. In particular
partial summation to insert $1/p$ costs at most $1/P$ since the
bounds hold for every prefix.

Use the following form of Vaughan's identity, with $\mu$ the
Möbius function, $\Lambda$ now the von Mangoldt function, $\ast$
Dirichlet convolution, $1$ the constant function and
$U=\lfloor P^{1/6}\rfloor$.

$$
\Lambda=\Lambda_{\le U}+\mu_{\le U}\ast\log
 -\mu_{\le U}\ast\Lambda_{\le U}\ast1
 +\mu_{>U}\ast(1\ast\Lambda_{>U}).
$$

Subscripts truncate by the argument. This follows by expanding
$\mu\ast1$ as the convolution identity and $1\ast\Lambda=\log$.
The first term vanishes here. Call the next two terms Type I
and the last Type II. Put $T=n|h_1|/P$.

* In Type I the outer variable $a_0\le P^{1/3}$ leaves an
  interval in $(M,2M]$ with $M=P/a_0\ge P^{2/3}$, phase
  $g(y)=\phi(a_0 y)$ and parameter $A=T$.
* In Type II split both variables into dyadic blocks, interchanging
  them if necessary to have scales $M\ge B$. Both variables exceed
  $U$, and their coefficients have product of suprema at most
  $z$, since $1\ast\Lambda_{>U}\le\log$. Absorb the lower cutoffs by
  setting coefficients to zero. The product constraint requires
  $P/4<MB<2P$, so $MB=P/2$ or $P$. Thus
  $B\ge P^{1/6}/2$, $B\le\sqrt P$, $M\ge M_0=\sqrt{P/2}$.
  For distinct $l_1,l_2\in(B,2B]$ put $\Delta=|l_1-l_2|$.
  After Cauchy–Schwarz the inner phase is
  $g(y)=\phi(yl_1)-\phi(yl_2)$ with $A=T\Delta/B$.
  Restrict $y\in(M,2M]$ to the intersection where both products
  are in the chosen subinterval.

For either phase one has

$$
\frac{A}{32M^d}\le |g^{(d)}(y)|\le\frac{120A}{M^d}. \tag{15}
$$

Indeed the first frequency gives between $d!A/(2^{d+3}M^d)$
and $d!A/(2M^d)$ in magnitude, using the factor $\Delta/l_2$
in the difference of reciprocals. The remaining terms relative
to the first cost at most

$$
H\sum_{j=2}^3 j\binom{j+d-1}d P^{1-j}\le75H/P<1/2 .
$$

For this relative bound factor the difference of $j$-th powers
of the reciprocals at the two products. When $d=1$, $r=1$ and
the derivative is monotone, of magnitude at most
$T/M\le4Hn^{1-3a/2}=4H\exp(-0.08L)<1/2$.

For $d\ge2$ the inner exponential sum divided by $M$ is bounded
in absolute value by

$$
A_d M^{-2/D}+B_d(AM^{-d})^{1/(D-2)}+C_d A^{-2/D}. \tag{16}
$$

Use the following constants, including two for the next step.

| $d$ | $A_d$ | $B_d$ | $C_d$ | $a' _ d$ | $b' _ d$ |
|---|---|---|---|---|---|
| 2 | 1 | 8000 | 63 | 2 | 130 |
| 3 | 88 | 100 | 27 | 14 | 17 |
| 4 | 32 | 30 | 18 | 8 | 10 |
| 5 | 20 | 18 | 14 | 7 | 8 |

Multiply (14) by $Y$ before replacing $Y$ by $M$.
Every resulting power of $Y$ is nonnegative, including $1-2d/D$.
The upper and lower bounds in (15) have ratio below $2^{12}$,
and the upper squared divided by the lower is at most
$2^{19}AM^{-d}$. These give the first three columns of constants.
For $d\ge3$ intervals with $\lfloor Y\rfloor\le d$ contain at
most $d+1$ integers, covered by the first term. For $d=2$ it
covers $Y<1$. For $d=1$ use $32/A$ throughout.

### Type I and prime powers

The Type I contribution divided by $P$ is at most $6L^2 I$ with

$$
I=A_d P^{-4/(3D)}
   +B_d(Hn/P^{1+2d/3})^{1/(D-2)}+C_d(P/n)^{2/D}
$$

for $d\ge2$, and $I=32P/n$ at $d=1$. Indeed the first Type I
term costs at most $2z$ for partial summation of its inner log
weight. The second has coefficient bounded by $\log a_0\le z$.
The outer harmonic sum is at most $2z$. To return to primes,
proper prime powers cost at most $4\sqrt P z^2/P$ after division
by $P$, by counting at most $\sqrt{2P}$ bases and $z/\log2$
exponents with weight at most $z$.

Write $I_\ast$ for $I$ with negative powers of $P$ evaluated at
$n^a/2$ and positive powers at $n^b$. Summing over at most $2L$
blocks and including $1/L$, the total of these bounds for $Q$ is

$$
12L^2(I_\ast+2 n^{-a/2}). \tag{17}
$$

### Type II with shorter shifts

For $d\ge2$ set

$$
K=\left(\frac{P^2M^{d-1}}{2Hn}\right)^{1/(D-1)},\qquad
 J=\min(B,\lfloor K\rfloor).
$$

In each row
$K^{D-1}\ge n^{a(d+3)/2-1}/(2^{d+2}H)>2^{D-1}$
using $M\ge M_0$ and the threshold. Partition the $B$ consecutive
integers of the shorter variable into at most $2B/J$ intervals of
at most $J$ integers. Apply Cauchy–Schwarz over the interval
index and the longer variable, leaving the short sums inside
absolute squares. Expand and use (16). The squared sum after
normalization by $MBz$ is bounded by

$$
\frac2J+2A_d M^{-2/D}
 +2B_d\left(\frac{2HnJ}{P^2M^{d-1}}\right)^{1/(D-2)}
 +\frac{4C_d}{1-2/D}\left(\frac B{TJ}\right)^{2/D}. \tag{18}
$$

In detail the Cauchy factor is at most $2MB/J$ times the squared
supremum of the longer coefficients. There are $B$ diagonal and
at most $BJ$ off-diagonal ordered pairs. For pairs in one interval,
$A/M^d\le 2HnJ/(P^2 M^{d-1})$. At each distance $\Delta$ at most
$2B$ pairs occur, and $\sum_{\Delta\le J}\Delta^{-2/D}\le J^{1-2/D}/(1-2/D)$, giving the last term.

Taking square roots termwise gives

$$
2P^{-1/12}+a' _ d M^{-1/D}+b' _ d K^{-1/2}+E . \tag{19}
$$

Indeed $\sqrt{2/J}\le2P^{-1/12}+2K^{-1/2}$ and
$J/K^{D-1}\le K^{2-D}$, so the last two columns in the table
cover $\sqrt{2A_d}$ and $\sqrt{2B_d}+2$. For the final term use

$$
E=\begin{cases}
 24(P^{3/2}/n)^{1/D} & d\ge3,\\
 48 H^{1/12}(P/n)^{1/6} & d=2 .
 \end{cases}
$$

For $d\ge3$ use $B\le\sqrt P$ and $J\ge1$. For $d=2$ use
$B/J\le\max(1,2B/K)\le2\sqrt2(Hn/P)^{1/3}$.
For $d=1$ keep the whole shorter interval in a single square.
The diagonal costs at most $2P^{-1/12}$ after taking the root.
Summing $32B/(T\Delta)$ over pairs gives an additional
$E=8\sqrt{(1+L)P/n}$ by the harmonic sum bound.

### Summing the scales

For $y>0$ put $\mathcal G(y)=1+1.5/y\ge1/(1-2^{-y})$.
At fixed $P$ there are at most $2(\log_2 P+1)\le3L$ ordered
blocks, at most four at each longer scale $M$ by the two possible
products and two orders. Since $MB\le P$ and $z\le L$, the
partial summation and division by $L$ leave no further factor
in the bounds for $Q$.

After summation over $P$ the diagonal contributes at most

$$
228 L\exp(-aL/12), \tag{20}
$$

using $6L\mathcal G(1/12)2^{1/12}\le228L$. For $d\ge2$ sum
the middle two terms of (19) first over $M\ge M_0$ and then
over $P\ge n^a/2$ as geometric sums. The bounds are

$$
4a' _ d\mathcal G(1/D)\mathcal G(1/(2D))\thinspace
 2^{1/D}\exp(-aL/(2D)), \tag{21}
$$

$$
4b' _ d\mathcal G\left(\frac{d-1}{2(D-1)}\right)
 \mathcal G\left(\frac{d+3}{4(D-1)}\right)
 (2^{d+2}H)^{1/(2(D-1))}
 \exp\left(-\frac{a(d+3)-2}{4(D-1)}L\right). \tag{22}
$$

Finally sum $E$ using $3L$ blocks per $P$ and a geometric sum
backwards from $n^b$. This gives

$$
\begin{cases}
 72L\mathcal G(3/(2D))\exp(-(1-3b/2)L/D) & d\ge3,\\
 144L H^{1/12}\mathcal G(1/6)\exp(-(1-b)L/6) & d=2,\\
 96L\sqrt{1+L}\exp(-(1-b)L/2) & d=1 .
 \end{cases} \tag{23}
$$

### Scalar bounds and conclusion

Here are upper bounds for the contributions to $x^3Q$, in units
of $10^{-10}$. Columns refer to the displayed expressions.

| $L_0$ | $a$ | $d$ | (17) | (20) | (21) | (22) | (23) | Total |
|---|---|---|---|---|---|---|---|---|
| 6000 | 0.32 | 5 | 1 | 1 | 610 | 1400 | 1 | 2100 |
| 6000 | $1/3$ | 4 | 1 | 1 | 1 | 3 | 1 | 10 |
| 6000 | 0.4 | 3 | 1 | 1 | 1 | 1 | 1 | 10 |
| 6000 | 0.5 | 3 | 1 | 1 | 1 | 1 | 1 | 10 |
| 6000 | 0.55 | 2 | 1 | 1 | 1 | 1 | 1 | 10 |
| 6000 | 0.72 | 1 | 1 | 1 | — | — | 103000 | 110000 |
| 550 | 0.55 | 2 | 1 | 19000 | 1 | 110 | 1400000 | 1500000 |
| 550 | 0.72 | 1 | 1 | 10 | — | — | 24000 | 25000 |

The following rounding rules suffice to check the table by rational
arithmetic. Substitute $L=L_0 x$ and $H\le 2^h x^2$, with $h=49$
or 42 respectively. Bound $\sqrt{1+L}$ by $78\sqrt x$ or $24\sqrt x$.
Including $x^3$, the growth before each exponential is at most
$x^7$, and every saving $\exp(-y x)$ has $y>24$. Thus evaluate
at $x=1$. Bound $\exp(-y)\le2^{-\lfloor10y/7\rfloor}$ and each
remaining positive power $2^u\le2^{\lceil u\rceil}$, combining
exponents of 2 before rounding. For $2^{h/12}$ use 18 or 12
respectively. For example (22) in the first row is bounded by
$4\cdot8\cdot(97/4)^2\cdot2\cdot2^{-38}$, and (23) in the
penultimate row by $144\cdot550\cdot12\cdot10\cdot2^{-36}$.

By Ramaré and Rumely, Theorem 1 at modulus one, the relative
error for $\theta$ throughout both unions is at most $10^{-6}$
since $n^{a_\ast}>10^{30}$. Partial summation gives

$$
(1-10^{-6})(b_\ast-a_\ast)L-2\cdot10^{-6}
 \le\sum_{n^{a_\ast}<p\le n^{b_\ast}}\frac{\log p}p\le L .
$$

Replacing $n/p$ by the lower bound $n/p-1$ for $e_p$ costs at
most $2n^{b_\ast-1}/L<10^{-6}$ after division by $nL$.
The odd indicator is $(1-\prod_j\sigma(n/p^j))/2$. Expanding
the truncated product, its phase contribution in absolute value
is at most the sum of $18^r/2$ times the total column times
$10^{-10}$ since $r\le3$ and $x\ge1$. This costs less than
$0.00072$ at threshold 6000 or $0.0014$ at threshold 550.
With the earlier discontinuity and truncation bounds, the two
lower bounds for $\log W/(nL)$ are therefore

$$
\begin{aligned}
 0.335-0.00072-0.6/6000-0.00005-0.000002 &>0.334,\\
 0.175-0.0014-0.6/550-0.00005-0.000002 &>0.17 .
 \end{aligned}
$$

This proves (13). The argument uses no information about
factorials in the still open range of individual cubic tests.

## Sources

* Olivier Ramaré and Robert Rumely (1996),
  [*Primes in arithmetic progressions*](https://doi.org/10.1090/S0025-5718-96-00669-2),
  Mathematics of Computation **65**, 397–425,
  [Theorems 1–2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2).
* Hugh L. Montgomery and Robert C. Vaughan (1973),
  [*The large sieve*](https://doi.org/10.1112/S0025579300004708),
  Mathematika **20**, 119–134, Theorem 2 (1.10), p. 121.
* Juan Arias de Reyna (2024),
  Explicit van der Corput's $d$-th derivative estimate ([paper](https://arxiv.org/html/2407.02094v1)),
  arXiv 2407.02094v1, Lemma 1, Lemma 10 (14), Theorem 11
  (15)–(16) and Remark 14 (19).
* Bruce C. Berndt and William F. Galway (2000),
  [On the Brocard–Ramanujan Diophantine Equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$,
  The Ramanujan Journal **4**, 41–42, p. 41, paragraph 2 and (2).
* Jonathan Sondow (2009), [*Ramanujan Primes and Bertrand's
  Postulate*](https://arxiv.org/pdf/0907.5232#page=1), American
  Mathematical Monthly **116**, 630–635, §2, Theorem 1.
* Andrew V. Sutherland (2021), *Number Theory I*, MIT 18.785,
  [Lecture 9, Lemma 9.16](https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf#page=6),
  [Lecture 10, Corollary 10.16](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf#page=6)
  and [Lecture 22, §§22.5–6](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=10).
