# Two signed cubics and a pair of class group quotients

For every integer $2\le n\le10^8$, and separately for all sufficiently
large $n$, both cubics

$$
h_s(Z)=Z^2(Z-3)-4sF,\qquad F=n!,\qquad s\in\lbrace1,-1\rbrace,
$$

are irreducible over the rationals. In the corresponding quadratic fields

$$
E_s=\mathbb Q(\sqrt{F(F+s)}),\qquad
 \xi_s=2F+s+2\sqrt{F(F+s)},
$$

neither $\xi_s$ is an odd prime power. For $n\ge9$ in these ranges
and every divisor $m>1$ of $M$ in §4, the two constructions together
give a class group quotient $(\mathbb Z/m\mathbb Z)^2$ over a field
of degree $2\varphi(m)$, where $\varphi$ is Euler's totient.
All prime ideals over rational primes through $n$ split in the
corresponding extension. No square assumption on $F+1$ enters.

The **finite evidence** combines the archived [A8.80](../../ai/A8.80.md)
screen with the two checks in §5. The **asymptotic proof** uses
[A7.9](../../ai/A7.9.md) and gives no numerical onset. The gap between
these ranges is open. This AI-written argument is informal and uses no
abc hypothesis. See the [claim index](../../INDEX.md) for review status.

## 1. What the prime powers force

Write $e_p=v_p(F)$ for primes $p$, and put

$$
W=\prod_{\substack{p\ge5\cr e_p\ {\rm odd}}}p^{e_p},\qquad
 C=2^{e_2+2}3^{e_3}W,\qquad B=2^a3^bW,
$$

where $a=e_2+2$ when $e_2$ is odd and $a=0$ otherwise.
Take $b=e_3-2$ when $e_3\ge4$ is even and $b=0$ otherwise.
Thus $W\mid B\mid C$. The factors of $C$ at 2 and 3 include
**every** occurrence of those primes in $4F$.

Two sufficient tests will be useful.

* If $B^3\ge4F$, the positive-sign cubic has no rational root.
  For both signs it suffices that $B^3>16F$.
* If $C^3\ge4F$, neither unit is an $\ell$-th power in its own field
  for any prime $\ell\ge5$.

For the first test, a rational root $z$ is integral by monicity.
As $\gcd(z,z-3)\mid3$, each odd-exponent block of $4F$ away from 3
divides $z-3$ in full. If $e_3\ge4$ is even, both $z$ and $z-3$
are divisible by 3. If $9\mid z$ then $v_3(z-3)=1$ would make
$e_3$ odd. Hence $v_3(z)=1$ and $v_3(z-3)=e_3-2$. This gives
$B\mid z-3$. For the positive sign, $z>3$ and $(z-3)^3<4F$.
For either sign at $n\ge4$, $|z|\le2$ would give
$|z^2(z-3)|\le20<4F$. Thus $|z-3|\le2|z|$ and
$|z-3|^3\le16F$. At $n=2,3$ the targets have magnitudes 8 and
24. For positive target the successive values at $3,4,5$ are
$0,16,50$. For negative target the values at $-3,-2,-1$ are
$-54,-20,-4$, and between 0 and 3 the magnitude is at most 4.

For an individual $n\ge9$ one can sharpen the cubic test. Put
$B'=3B$ when $e_3$ is odd and $B'=B$ otherwise. We still have
$B'\mid z-3$ because $3\mid z$ in either case and $3\nmid B$
in the odd case. Set $x=|z-3|$. For $s=1$ the identity is
$4F=x(x+3)^2$ and for $s=-1$ it is $4F=x(x-3)^2$, with $x>3$
in the second case. Both functions are increasing on the relevant
ranges, and $B'\ge5$ by a prime in $(n/2,n]$. Thus
$B'(B'+3)^2>4F$ rules out the positive cubic and
$B'(B'-3)^2>4F$ rules out both. Either test also gives $C^3\ge4F$,
since $C/B'\ge9$ and $B'+3\le 2B'$.

To see why the two tests suffice, take the embedding with positive
square root and write $\xi_s=\beta^\ell$ for an odd prime $\ell$,
with $\beta$ in $E_s$. These fields are quadratic since a prime
in $(n/2,n]$ divides $F$ once and misses $F+s$. Existence follows
from [Sondow, Theorem 1](https://arxiv.org/pdf/0907.5232#page=1).
The unit $\xi_s$ is totally positive of norm one, so $\beta>1$ is
also a totally positive algebraic integer of norm one. Set
$t=\beta+\beta^{-1}\in\mathbb Z$, $r=st$ and $A=t-2s$.
In particular $t>2$. Define integer polynomials

$$
c_0=2,\quad c_1=X,\quad c_{j+1}=Xc_j-c_{j-1},\qquad
 U_\ell=1+\sum_{j=1}^{(\ell-1)/2}c_j.
$$

Since $c_j(r)=(s\beta)^j+(s\beta)^{-j}$, a geometric sum gives

$$
4F=A U_\ell(r)^2,\qquad 4F>(t-2)^\ell. \tag{1}
$$

Indeed $(r-2)U_\ell(r)^2=(s\beta)^\ell+(s\beta)^{-\ell}-2=4sF$.
For the strict bound use
$\beta^\ell+\beta^{-\ell}-2s\ge\beta^\ell(1-\beta^{-\ell})^2$
and $1-\beta^{-\ell}>(1-\beta^{-1})^\ell$.

At $\ell=3$ we have $U_3(r)=r+1$, so $z=r+1$ is a root of $h_s$.
Conversely an integral root gives $t=s(z-1)>2$. For the minus
sign, $z<-1$ follows from $(z+1)(z-2)^2=4-4F<0$.
The larger root of $X^2-tX+1$ has cube $\xi_s$ by equality of
traces, norm one and the chosen embedding. Its quadratic field
therefore equals $E_s$.

## 2. At most two powers of the exceptional prime are lost

Suppose now that $\ell\ge5$. At either 2 or 3 the reduction $u$ of
$s\beta$ at any prime of $E_s$ is a nonzero element of a field of
size $2,4,3$ or $9$. If $u=1$, the reduction of $U_\ell(r)$ is
$\ell$. Otherwise its vanishing would require $u^\ell=1$ by the
geometric sum. The possible multiplicative group orders are
$1,3,2,8$, so in all cases $U_\ell(r)$ is a unit at 2 and 3.
Thus $2^{e_2+2}3^{e_3}\mid A$.

For each $p\mid W$, (1) gives $p\mid A$, hence $r\equiv2\bmod p$.
Since $U_\ell(2)=\ell$, the full block $p^{e_p}$ divides $A$ when
$p\ne\ell$. If $\ell\mid W$, the recurrence gives $c_j(2)=2$
and $c' _ j(2)=j^2$ by induction. Consequently

$$
U' _ \ell(2)=\ell(\ell^2-1)/24\equiv0\pmod\ell,\qquad
 U_\ell(r)\equiv\ell\pmod{\ell^2}.
$$

The second congruence uses $r\equiv2\bmod\ell$ and the integral
Taylor expansion. In this case $e_\ell=v_\ell(A)+2\ge3$, which
requires $n\ge3\ell$ since $\ell^2>3\ell$. Put $q=\ell$ in this
case and $q=1$ otherwise. We have the divisibility and bound

$$
C/q^2\mid A,\qquad C<q^2\big((4F)^{1/\ell}+2-2s\big). \tag{2}
$$

To prove the second test, assume $C^3\ge4F$. For $n=2,3$ we have
$A\ge8$, so $(t-2)^\ell\ge4^5>4F$. For $n\ge4$ we have $A\ge32$
and $t-2\ge A-4\ge7A/8$. Also $F>q^{15}$. This is immediate at
$q=1$. At $q=\ell$, use $(3\ell)!>\ell^{3\ell}\ge\ell^{15}$.
Here $k!>(k/3)^k$ follows by induction from
$(1+1/k)^k<3$, by the binomial theorem and $\sum_{j\ge0}1/j!<3$.
As $4^{2/15}>8/7$, it follows that

$$
t-2\ge\frac{7C}{8q^2}\ge\frac{7(4F)^{1/3}}{8q^2}>(4F)^{1/5}.
$$

This contradicts (1) for every $\ell\ge5$.

**A short proof for the original test.** On the positive side alone,
$W^3\ge4F$ already suffices for every odd prime, improving (5) of
[the mirror construction](2026-12-12-mirror-quotients.md).
For $\ell=3$ use §1. For $\ell\ge5$, retain the whole block at 2 as
above and discard at most the largest block $P$ of $W$, taking
$P=1$ if necessary. Legendre's formula gives

$$
P\le5^{n/4}<2^{3n/4}\le2^{e_2+2}
$$

because $\log p/(p-1)$ decreases and
$e_2\ge\lfloor n/2\rfloor+\lfloor n/4\rfloor$.
Thus $t-2\ge2^{e_2+2}W/P\ge W$, already impossible in (1).

Finally A7.9 at modulus two gives $\log W=(1/2+o(1))\log F$,
since removing 2 and 3 costs $O(n)$. This proves $W^3>16F$
eventually, uniformly for both signs and every odd prime.

## 3. The least totally positive units

Use the full ring of integers and the chosen real embedding.
Let $\varepsilon_s$ be the least totally positive unit greater than 1.
Minimizing the integral trace proves existence, and division by powers
of this minimum shows that every totally positive unit is a power of it.

The positive real square root of $\xi_s$ is
$\sqrt{F+s}+\sqrt F$. If it is in $E_s$, its trace is
$2\sqrt{F+s}$ or $2\sqrt F$, depending on its norm and the sign.
Since $F$ is nonsquare, this is possible exactly when $F+s$ is
square, and then the root has norm $s$. For $s=-1$ this happens
only at $n=2$, since $F-1\equiv2\bmod3$ for $n\ge3$.
In particular $\xi_-$ is never a square of a totally positive unit.
At every index covered by the odd-power exclusions we obtain
$\varepsilon_-=\xi_-$, and $\varepsilon_+=\xi_+$ whenever $F+1$
is nonsquare.

There is also an exact trichotomy for the positive sign whenever
$W^3\ge4F$. If $F+1=m_0^2$, put $\alpha=m_0+\sqrt F$ with $m_0>0$.
Then $\xi_+=\alpha^2$, with $\alpha$ totally positive. If $\alpha$
were the fourth power of a totally positive unit of trace $v>2$,
subtracting its conjugate would give

$$
4F=(v^2-4)v^2(v^2-2)^2.
$$

Every prime of $W$ must divide $v^2-4$, and all its powers in $F$
go there since the other factors are coprime to it at odd primes.
Thus $4F>(v^2-4)^4\ge W^4$, impossible. Together with the odd-power
test this leaves the exponent of $\varepsilon_+$ in $\xi_+$ equal
to 1, 2 or 4. It is 1 exactly off the Brown indices. At a Brown
index it is 4 exactly when $(m_0+1)/2$ is a square. Indeed a
totally positive square root of $\alpha$ has integral trace with
square $2(m_0+1)$, and conversely $m_0=2a^2-1$ gives the root
$a+\sqrt{a^2-1}$ in $E_+$. This restriction holds eventually.

**Finite specialization.** Combining §5 with the published search
[P2.1](../../ai/P2.1.md), the exponent on the positive side through
$10^8$ starting at 2 is 1 except at $4,5,7$, where it is $2,2,4$.
At 4 and 5 the test above gives 3 and 6 for $(m_0+1)/2$.
At 7, $\alpha=(6+\sqrt{35})^2$ and $6+\sqrt{35}$ has no totally
positive square root because $2(6+1)=14$ is nonsquare. These
checks use the odd-power exclusions and do not require $W^3\ge4F$
at the three small solutions. Only the finite classification of the
positive-side exponents uses P2.1.

**Norm signs.** For every $n\ge2$ the field $E_+$ has no unit of norm
$-1$. For $n\ge7$ take a prime $p\equiv3\bmod4$ in $(n/2,n]$
by [Erdős, §15](https://www.renyi.hu/~p_erdos/1935-10.pdf#page=19).
It occurs once in $F(F+1)$. For $n=3,4,5$ use 3 in $F$, and for
$n=2,6$ use respectively 3 and 7 in $F+1$. With $D'$ the positive
squarefree part of $F(F+1)$, a norm $-1$ unit would give
$X^2-D'Y^2=-4$ for integers $X,Y$, impossible modulo $p$.
This also clarifies why the exceptions at 2 and 6 in the field of
$\sqrt F$ do not transfer to the positive twist.

## 4. Two independent quotients after killing the small primes

Take $n\ge9$ for which neither unit is an odd prime power. Put

$$
M=3^{\lfloor(e_3-2)/2\rfloor}\prod_{5\le p\le n}p^{\lfloor(e_p-1)/2\rfloor},
 \qquad 1<m\mid M.
$$

The product runs over primes and $e_3\ge4$. For each sign let
$K_s$ be the fixed field in $E_s(\zeta_m)$ of simultaneous quadratic
conjugation and inversion of the primitive root $\zeta_m$. Write
$K=K_+K_-$ and use the ordinary class group modulo the prime ideals
above all rational primes through $n$. Then

$$
[K:\mathbb Q]=2\varphi(m),\qquad
 \mathrm{Cl} _ {\le n}(K)\twoheadrightarrow(\mathbb Z/m\mathbb Z)^2.
 \tag{3}
$$

An automorphism acting upstairs on the two square roots by
$\epsilon_+,\epsilon_-$ and on $\zeta_m$ by the exponent $b$ acts on
the quotient by $(\epsilon_+ b,\epsilon_- b)$ coordinatewise.
For $m=M$ its log order is $\log F+O(n)$ by the estimate in
[mirror quotients, §4](2026-12-12-mirror-quotients.md).
The base field varies with both $n$ and $m$.

For each sign the cyclic extension $H_s/K_s$ of degree $m$ is
constructed exactly as in §§3–4 of that note. At every prime over
$p\mid F(F+s)$ the residue of $\xi_s$ is $s$ or $-s$. For $p\mid m$
one has $v_p(s\xi_s-1)=e_p/2$ with $v_p(p)=1$, so apply the local
extraction argument to $s\xi_s$ and restore the sign using oddness
of $m$. Elsewhere the same unramifiedness argument applies. The
prime of valuation one in $F$ is absent from $m$ and ramifies in
$E_s$. The real radical has full degree by the odd-power exclusion
and the abelian-field argument there. Thus $H_s$ is Galois over
$\mathbb Q$, unramified over $K_s$ and split over $F(F+s)$, with
the specified one-coordinate action. At $m=3$ its base is
$\mathbb Q(\sqrt{-3F(F+s)})$. The splitting field of $h_s$ is
$H_s$ by substituting $1+s(\zeta_3^i w+\zeta_3^{-i}w^{-1})$
for the three roots, where $w=\xi_s^{1/3}>0$.
The three values are distinct since $w>1$, and the involution
fixes them by interchanging the summands inside the parentheses.
The irreducible cubic has negative discriminant $-432F(F+s)$,
so its splitting field has degree six, the degree of $H_s$.

The two quadratic fields are distinct since the product of their
squareclasses is $F^2-1$, strictly between consecutive squares.
The third quadratic subfield of $E_+E_-$ ramifies at some odd prime
of odd valuation in $F^2-1$, which must exceed $n$. Neither that
field nor $E_+$ nor $E_-$ can lie in the cyclotomic field, by
ramification at primes outside $m$. This proves disjointness of
the biquadratic and cyclotomic fields, since any nontrivial
intersection would contain a quadratic subfield. The simultaneous
map $(\epsilon_+,\epsilon_-,b)\mapsto(\epsilon_+ b,\epsilon_- b)$
has kernel of order two. Its kernel is the intersection of the
subgroups fixing $K_+$ and $K_-$, so its fixed field is $K$. Thus
$[K:K_s]=2$ for both signs.

The degree of $H_sK/K$ is still $m$ by oddness. It is unramified,
and split above $F(F+s)$, since the corresponding ramification
indices and local degrees divide both $m$ and 2 by the two towers
through $K$ and $H_s$. Now $\mathrm{Gal}(H_+H_-/K)$ is a subgroup
of $(\mathbb Z/m\mathbb Z)^2$ projecting onto both coordinates.
Conjugation by a lift of the automorphism reversing only the first
square root carries $(x,y)$ to $(-x,y)$. Taking differences gives
$(2x,0)$ for every $x$. Since 2 is invertible, this gives the full
first coordinate, and surjectivity on the second gives the product.
Inertia vanishes in both projections, and decomposition groups
vanish in both above $F$. The ordinary class field theorem gives
(3), with the same equivariance as in the one-field construction.
Choose compatible roots of unity and the positive radicals as in
§5 of that construction. Raising both radicals and the root of
unity to $m'/m$ for $m\mid m'\mid M$ restricts the two translation
coordinates modulo $m$. Frobenius at a prime above a lower prime
restricts to the lower Frobenius raised to the relative residue
degree. Thus the quotients are compatible under ideal norms.

In particular $3\mid M$ throughout this range. At that level the
biquadratic field
$\mathbb Q(\sqrt{-3F(F+1)},\sqrt{-3F(F-1)})$ has two independent
cubic class group characters trivial at all primes through $n$.
A prime above $F+1$ is killed in the positive coordinate, and one
above $F-1$ in the negative coordinate. Only primes above $F$ have
been required to split in **both**. A Brown index would replace
$E_+$ by $\mathbb Q(\sqrt F)$. The paired quotient itself exists
without such a replacement and does not exclude that index.

## 5. The finite computation and its limits

For $4\le n\le10^8$ the [A8.80 program](../../scripts/arithmetic/trace_capacity.cpp)
computed a lower bound $L$ for $4\log_2 B$ by weighting each retained
prime with $\lfloor\log_2(p^4)\rfloor$, and an upper bound $U$ for
$4\log_2 F$ with the corresponding ceilings. Two methods gave the
same [203 survivors](../data/A8-trace-survivors-100m.txt) of
$3L\le16+U$, the largest 174241. Every omitted index therefore
satisfies $B^3>16F$ and $C^3\ge4F$. Both signs and all odd primes
are covered there by §§1–2. The archive is a finite computational
input. The large C++ runs were not repeated for this extension.
Their original commands are in [A8.80](../../branches/A8-cubic-rank-and-trace.md).

The sign matters for the residual checks. With $z=1-w$ the old
equation $(w-1)^2(w+2)=4(-1)^n F$ becomes
$z^2(z-3)=4(-1)^{n+1}F$. Thus the [old witnesses](../data/A8-trace-residual.csv)
test the minus sign at even indices. For example $n=10$ has old
witness 11, yet $z=-1$ solves the positive equation modulo 11.
The first positive witness is 17. We rechecked **both** signs on
the union of the 203 survivors and $2,\ldots,9$, a total of 209
indices. Of the original survivors, 201 have $n\ge9$, including
93 even indices.

[The Python script](../../scripts/arithmetic/mirror_capacity.py)
uses only integer arithmetic. Run from the repository root with the
pinned Python 3.14.6 environment.

```sh
python3 -I scripts/arithmetic/mirror_capacity.py
uv run --offline --no-sync pytest -q tests/test_mirror_capacity.py
```

* Method A uses trial division, Legendre sums and lower and upper
  weights from $p^4$ to bound $4\log_2(C^3/(4F))$ from below.
  At each prime $n<p\le n+256$ it computes $F$ modulo $p$ by
  Wilson's complementary product and tests every possible residue
  until finding a root or exhausting the field.
* Method B sieves largest prime factors and updates each exponent
  along the factorials. It weights blocks of $C$ from $p^{32}$
  and bounds $4F$ from the factors $j^{32}$ for $2\le j\le n$,
  giving a lower bound for $32\log_2(C^3/(4F))$. It computes
  factorials modulo sieve primes by forward multiplication.
  In the cubic algebra over the prime field it checks
  $X^{p^3}=X$ and $X^p\ne X$. The first equality forces distinct
  irreducible factors of degrees 1 or 3, since the roots are in
  the field with $p^3$ elements. The inequality excludes three
  linear factors. Thus these tests detect precisely irreducible
  cubics, equivalently cubics without a root in the prime field.

The smallest lower bounds were 24 and 192 respectively, both at
$n=2$. The methods agreed on all 418 first rejecting primes,
including all 205 archived choices with $n\ge2$. The maximum gaps
$p-n$ were 125 at $(4128,4253)$ for the plus sign and 145 at
$(52384,52529)$ for the minus sign. A modular obstruction excludes
an integer root, and monicity excludes all other rational roots.

Each witness digest hashes ASCII `n,p` rows in increasing $n$,
including a line feed after the last row. Input hashes apply to the
entire files.

| Input or output | SHA-256 |
| --- | --- |
| A8.80 producer source | `05509862f563b8a5c6781d360701cc98870f5ebaf7402d277252213be2b249cf` |
| A8.80 survivor list | `d4552024b1c1ec7cbb7979fa5294c7e9ff2080c358e9dfa8f54131a182cb8a37` |
| A8.80 residual rows | `0ccf03469e3a3194dd43d313f181906687a7ba8727b69d1c1b5bc0582c44423e` |
| Plus, all 209 | `47cccf1a95e09d3dd1bcfb8c2a4b83726e6c79d65ff218b57f562fbba165954c` |
| Minus, all 209 | `446d8b70a787d8ac2174d39ecf1388557470be03b2090ca7543fa2e761bf081e` |
| Plus, 201 archived survivors with $n\ge9$ | `bd672314ef5bc905aeb323bb87d190cb3f208a503dc288c799e9011e620f8b35` |

[Tests](../../tests/test_mirror_capacity.py) include exact small
products, every cubic target at primes through 31, the sign
control at 10 and the genuine minus root at $n=1$. Corrupted
input, missing witnesses, insufficient bounds and disagreement
between methods must all fail. This check covers the stated two
cubic equations and unit exponents, with no extension to the
numerical search for Brown indices.

## Sources

* Jonathan Sondow (2009), [*Ramanujan Primes and Bertrand's
  Postulate*](https://arxiv.org/pdf/0907.5232#page=1), American
  Mathematical Monthly **116**, 630–635, §2, Theorem 1.
* Paul Erdős (1935), [*Über die Primzahlen gewisser arithmetischer
  Reihen*](https://doi.org/10.1007/BF01201368), Mathematische
  Zeitschrift **39**, 473–491, §15, p. 491.
* Bruce C. Berndt and William F. Galway (2000),
  [On the Brocard–Ramanujan Diophantine Equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$,
  The Ramanujan Journal **4**, 41–42, p. 41, paragraph 2 and (2).
* Andrew V. Sutherland (2021), *Number Theory I*, MIT 18.785,
  [Lecture 9, Lemma 9.16](https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf#page=6),
  [Lecture 10, Corollaries 10.16 and 10.18](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf#page=7)
  and [Lecture 22, §§22.5–6](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=10).
