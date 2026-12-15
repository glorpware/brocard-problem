# Wilson runs, their starting positions and their lengths

## 1. Statement

Choose a prime $p$ uniformly in $[X,2X)$. Write $\log$ for the natural
logarithm, $\log_2$ for the base-two logarithm and take integers

$$
J=J(X)\longrightarrow\infty,\qquad
 J=o\negthinspace\left(\frac{\log X}{\log\log X}\right),\qquad
 h=\lfloor\log_2 J\rfloor+b
$$

for any fixed integer $b$. At positions $i=1,\ldots,J$ record the signs

$$
\xi_i(p)=\left(\frac{(p-1-i)!+1}{p}\right).
$$

A minus sign certifies a nonsolution of Brocard's equation at $n=p-1-i$.
A run means a maximal string of consecutive minus signs within this list.
Count both boundary runs. Let $L_p$ be the longest length, with value zero
for an empty set of runs.

**Poisson law.** Put a point at $(i,r)$ for every run starting at $i$ of
length exactly $h+r$ with $r\ge0$. The total variation distance from this
entire configuration to independent Poisson counts at the sites

$$
(i,r)\in\lbrace1,\ldots,J\rbrace\times\mathbb Z_{\ge0},
 \qquad \text{mean at each site } 2^{-h-r-2},
 \tag{1}
$$

tends to zero. Total variation here is the supremum of probability
differences over all events in the configuration space. The approximating
law can place points too close together or just beyond the last feasible
start. Their aggregate effect vanishes.

In particular, the number of beginnings of runs of length at least $h$
is within $o(1)$ in total variation of a Poisson variable of mean
$\lambda_X=J2^{-h-1}$. Its actual mean is $\lambda_X+o(1)$.
Each such beginning counts once regardless of the number of overlapping
length $h$ words in that run. Consequently

$$
\Pr(L_p<\lfloor\log_2 J\rfloor+b)
   =\exp(-2^{-b-1}u_X)+o(1),\qquad
 u_X=J/2^{\lfloor\log_2 J\rfloor}.
 \tag{2}
$$

Along any subsequence with $u_X\to u\in[1,2]$, the limiting mass at $b$
of the centered length is
$\exp(-u2^{-b-2})-\exp(-u2^{-b-1})$. All phases occur for
$J=\lfloor\log X/(\log\log X)^2\rfloor$, the scale of
[B3.24](2026-12-11-wilson.md). Its unfloored expression is eventually
continuous, increasing and unbounded, so it attains each sufficiently
large integer. Take $J=\lfloor u2^m\rfloor$ for $1\le u<2$ or
$J=2^{m+1}-1$ for $u=2$. In particular there is no single limiting law
for the centered length on this scale.

The argument is unconditional. The randomness is just the uniform choice
of prime. It yields no witness at a prespecified index. We prove factorial
moment estimates on a set of retained starts, then bound the probability
of any discarded run. This last step transfers the law and does not
assert convergence of every untrimmed high moment.

### Proof outline

* A product of $O(\log J)$ Wilson rows may be too large for a uniform
  prime number theorem in arithmetic progressions. But its individual
  prime factors are small. Section 2 uses this to control prime averages
  of all but $O(J^\epsilon)$ distinct characters, for every $\epsilon>0$.
  A separate upper bound applies to each prescribed sign word.
* Section 3 discards starts of small total occurrence probability.
  Section 4 controls dependencies across any fixed number of remaining
  blocks. If all the large odd-valuation primes of one increment already
  occur in earlier blocks, very few starts are possible. Even then the
  first such block adds many independent rows, except when two previous
  starts are unusually related.
* Section 5 sums the character errors in absolute value over tuples.
  Counting pairs of tuples bounds the weight of any one exceptional
  character. Inclusion-exclusion recovers the full law.

## 2. Prime averages for smooth quadratic characters

Put $f_i=i!-(-1)^i$ and $W_i=i!f_i$. Wilson's theorem gives
$(p-1-i)!\thinspace i!\equiv(-1)^{i+1}\pmod p$, by multiplying the last $i$
factors of $(p-1)!$. Thus $(i!)^2((p-1-i)!+1)\equiv W_i\bmod p$
as in [B3](../../branches/B-modular.md). Each $W_i$ here is positive and
$\log W_i=O(J\log J)=o(\log X)$. For large $X$ all symbols are signs.

A squareclass of a positive integer is represented by its squarefree part
$d$, the product of primes of odd valuation. Multiplication modulo squares
is addition of the valuation vectors over $\mathbb F_2$. Write $\chi_d$
for the primitive quadratic character agreeing with $(d/p)$ at odd primes,
with $\chi_1=1$. Indeed for $d=2^e v$ with $v$ odd, quadratic reciprocity
gives the Jacobi character modulo $v$ times the factors $(2/p)^e$
and $(-1/p)^{(v-1)/2}$. The odd local factors are nontrivial at each
prime dividing $v$. The factor at two has conductor $8$ if $e=1$,
otherwise $4$ or $1$ according as $v\equiv3$ or $1\bmod4$. This proves
primitivity and distinctness by the Chinese remainder theorem.

Write

$$
L=\log X,\quad U=\log L,\quad D=\log J,\quad M=LD/U .
$$

We consider lists of at most $J^K$ distinct classes, each represented by
a product of at most $K D$ rows, for any fixed $K$. Their characters
and pairwise products have moduli $q$ satisfying

$$
\log q\ll_K JD^2,\qquad \log P^+(q)\ll_K JD,
 \tag{3}
$$

where $P^+$ is the largest prime factor, set to one at one.
Products may be imprimitive. At our sampled primes all the representative
integers are units. In particular the character for a product class agrees
there with the product of the characters.

### 2.1. Cancellation on integers

For any fixed $a>0$, any nonprincipal character with modulus as in (3)
and any interval of length $N\ge e^{aM}$ we have, for some $c_a>0$,

$$
\left|\sum_{n\in I}\chi(n)\right|\ll_{a,K}
 N\exp(-c_a\sqrt M).
 \tag{4}
$$

We use Mei-Chu Chang (2014 revision), *Short character sums for composite
moduli*, [Journal d'Analyse Mathématique 123, 1–33](https://doi.org/10.1007/s11854-014-0012-y),
[arXiv:1201.0299v2, Theorem 5, (0.3)–(0.5), pp. 2–3](https://arxiv.org/pdf/1201.0299v2#page=2).
For primitive characters and lengths below the modulus, the sufficient
condition (0.5) is $\log N>C(\log P^+(q)+\log q/\log\log q)$ with
a sufficiently large absolute $C$. The saving is $\exp(-\sqrt{\log N})$.
Here $JD=o(M)$ because $JU/L\to0$, and $\log q/\log\log q\ll_K JD$
for large $q$ by (3) and monotonicity. For the primitive case remove
complete periods first. Any remainder shorter than $e^{aM/2}$ can be
bounded by its length. Otherwise apply the theorem with that remainder.

In the imprimitive case remove the additional coprimality conditions by
inclusion-exclusion, dividing the argument by a squarefree divisor $d$
of $q$. The number of terms is $e^{o(M)}$, since $w=\omega(q)$ satisfies
$w!\le q$ and hence $w\ll_K JD$. Divisors $d>e^{aM/2}$ cost in total
$e^{o(M)}(Ne^{-aM/2}+1)$. For the others apply the primitive estimate at
length $N/d$ and use $\sum_{d\mid q}1/d\le1+\log q$. This proves (4)
after decreasing the constant. In particular its saving dominates any
fixed power of $L^{-1}$ since $M\ge L/U$ eventually.

There is a simpler proof of (4) when $J=o(L/U^2)$, including
$J=\lfloor\sqrt{\log\log X}\rfloor$. Then $JD^2/M=JDU/L=o(1)$,
so (3) gives $q=e^{o(M)}$. Complete periods sum to zero, and bounding
the remainder by $q$ suffices throughout. The rest of the proof in
this smaller range therefore uses no short character sum theorem.

### 2.2. A uniform upper bound for a word

For a list as above and complex coefficients $b_d$ we have

$$
\mathbb E_p\left|\sum_d b_d\chi_d(p)\right|^2
       \ll \sum_d |b_d|^2.
 \tag{5}
$$

Here is the sieve argument, adapting [B3.21](2026-12-11-wilson.md)
to smooth moduli that can be larger. Put $z=X^{1/10}$, restrict $d,r$ in
the following weights to squarefree integers at most $z$, and set

$$
G=\sum_r\frac1{\varphi(r)},\qquad
 \lambda_d=\frac dG \sum_{d\mid r}\frac{\mu(r/d)\mu(r)}{\varphi(r)},
 \qquad w(n)=\left(\sum_{d\mid n}\lambda_d\right)^2 .
$$

Here $\varphi$ is Euler's totient and $\mu$ the Möbius function.
Grouping $1/n$ by the product of the distinct primes dividing $n$
gives $G\ge\sum_{n\le z}1/n$. Also $\lambda_1=1$ and
$|\lambda_d|\le d/\varphi(d)\le G$, with
$G\le\prod_{q\le z,\ q\ {\rm prime}}(1-1/q)^{-1}\ll(\log z)^{O(1)}$
by partial summation of the [prime number theorem](https://dlmf.nist.gov/27.2.E3).
Inversion gives $\sum_{d:\thinspace r\mid d}\lambda_d/d=\mu(r)/(G\varphi(r))$,
so expanding $(d,e)=\sum_{r\mid(d,e)}\varphi(r)$ gives
$\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/G$, with $[d,e]$ the least
common multiple. Hence $\sum_{X\le n<2X} w(n)=X/G+O(z^2 G^2)$.

Majorize the sum of squares at primes by the weighted sum on integers,
since $w(p)=1$. Distinct classes give nonprincipal cross terms.
Apply (4) on multiples of $[d,e]$, factoring out the character value
there. The length is at least $X^{4/5}$, and

$$
\sum_{d,e\le z}\frac1{[d,e]}
 \le\sum_{r\le z}\frac1r\left(\sum_{m\le z/r}\frac1m\right)^2
 \ll(1+\log z)^3
 \tag{6}
$$

by grouping according to the greatest common divisor. Thus each
off-diagonal term costs $\ll_B X L^{-B}$ for arbitrary fixed $B$.
The number of characters is at most $L^K$ eventually. Cauchy–Schwarz
and $\operatorname{card}\lbrace X\le p<2X\rbrace\sim X/L$ prove (5).

For any prescribed word on $O(D)$ positions of rank $\rho$ modulo squares,
expand its indicator as the product of $(1\pm\xi_i)/2$. Each resulting
class occurs $2^{l-\rho}$ times for $l$ positions, so the collected
coefficients have absolute values at most $2^{-\rho}$ and total absolute
sum at most one. Since the indicator is its own square, (5) gives

$$
\Pr_p(\text{word})\ll 2^{-\rho}.
 \tag{7}
$$

### 2.3. Cancellation at primes with few exceptions

For any fixed $B,\epsilon>0$, all but $O_{K,B,\epsilon}(J^\epsilon)$
nonprincipal characters in a list as above satisfy

$$
\left|\mathbb E_p\chi_d(p)\right| \ll_{K,B,\epsilon} L^{-B}.
 \tag{8}
$$

The distinction between (5) and (8) matters. The former bounds rare
word probabilities even at exceptional starts. The latter makes the
errors small enough to sum over all tuples of starts.

**Two divisor sums.** Fix a real smooth function $g$ of compact support
in $[-2,2]$, equal to one on $[0,1]$. For $Z\ge2$ write

$$
\theta_Z(n)=\sum_{d\mid n}\mu(d)g(\log d/\log Z).
$$

It is one at $n=1$ and zero at $2\le n\le Z$. For fixed $C>0$,

$$
\sum_{n\le Z^C}\frac{\theta_Z(n)^2}{n}\ll_{C,g}1 .
 \tag{9}
$$

To see this, set $u=1/\log Z$ and $s=1+u$. We can use $n^{-s}$
in place of $1/n$ at cost $e^C$ and then sum to infinity. Insert Fourier
inversion for the two copies of $g$, with factors $d^{-itu}$ and
$e^{-ivu}$ for divisors $d,e$. The transforms decay faster than every
power by integration by parts. All series for fixed $s>1$ converge
absolutely, as is also seen by replacing the coefficients at each prime
by their absolute values. The sum inside the double integral is

$$
\zeta(s)\prod_{p}
 \left(1-p^{-s-itu}-p^{-s-ivu}+p^{-s-i(t+v)u}\right).
$$

After extracting
$\zeta(s+i(t+v)u)/(\zeta(s+itu)\zeta(s+ivu))$
from the product, the remaining local factors are $1+O(p^{-2s})$
uniformly. The two zeta factors in the numerator cost $O(u^{-2})$.
For the inverses use

$$
|1/\zeta(s+itu)|\ll u(1+|t|)^2 .
$$

Indeed near one use the simple pole, which follows by comparing the
Dirichlet series with its integral. Outside a fixed neighborhood use
$|1/\zeta|\le\zeta(s)\ll1/u$ and $|t|\gg1/u$ for small $u$.
The resulting polynomial majorant is integrable against the transforms.
This proves (9).

**Detecting a zero.** Let $A=B+12$, $\alpha=AU/L$ and $T=L^A$.
Call a nonprincipal character exceptional if its Dirichlet $L$-function
has a zero

$$
\rho_\chi=\beta_\chi+i\gamma_\chi,\qquad
 1-2\alpha\le\beta_\chi\le1,\quad |\gamma_\chi|\le 2T .
$$

Select one such zero per exceptional character. Write $Y=\exp(\tau M)$
with fixed $0<\tau<1/10$ to be chosen, and $Z=Y^{1/8}$. For this paragraph
write $\rho=\rho_\chi$. Uniformly for $Y\le N\le Y^4$,

$$
\sum_{m>N}\chi(m)m^{-\rho}\ll_{F} L^{-F}
 \tag{10}
$$

for any fixed $F$ with constants also depending on $K,A,\tau$. Indeed
up to $H=X^2q^2$ use (4) and partial summation, costing at most

$$
O((1+T)(1+\log H)H^{2\alpha}e^{-c_\tau\sqrt M}).
$$

Here $\log H\ll_K LU$ by (3), so $H^{2\alpha}\le\exp(O_{K,A}(U^2))$.
Beyond $H$ a period bound costs $O((1+T)qH^{-\beta_\chi})$.
The series agrees with $L(\rho,\chi)$ by partial summation in the
half-plane of positive real part for nonprincipal characters.

Expand the following sum in divisors of $n$ and set $n=[d,e]m$.
We have $d\le Y^2$, $e\le Z^2=Y^{1/4}$, so $Y\le Y^4/[d,e]\le Y^4$.
Since $L(\rho,\chi)=0$, (10) replaces each truncated inner sum by
$O_F(L^{-F})$. By (6) the sum of the absolute outer weights is at most
$O_g((1+\log Y)^3 Y^{(9/2)\alpha})$, a fixed power of $L$. Therefore

$$
\sum_{n\le Y^4}\frac{\theta_Y(n)\theta_Z(n)\chi(n)}{n^{\rho}}
    =o(1),\qquad
 \left|\sum_{Y<n\le Y^4}
 \frac{\theta_Y(n)\theta_Z(n)\chi(n)}{n^\rho}\right|\ge\tfrac12
 \tag{11}
$$

for large $X$, using the vanishing of the longer divisor sum near one.

**Counting the exceptions.** On $Y<n\le Y^4$ take
$a(n)=\theta_Y(n)/\sqrt n$ and vectors
$v_\chi(n)=\theta_Z(n)\overline{\chi(n)}n^{1/2-\overline{\rho_\chi}}$.
By (9) their squared norms are respectively $O(1)$ and
$O(Y^{16\alpha})$. Distinct vectors have inner product $\ll_F L^{-F}$
for every fixed $F$. Indeed expand $\theta_Z^2$ and factor out
$[d,e]\le Z^4=Y^{1/2}$. The cross character is nonprincipal and all
partial sums from one to endpoints in $[Y/[d,e],Y^4/[d,e]]$ satisfy
(4) with $a=\tau/2$. Partial summation with the complex power of
real part at most $-1+4\alpha$ costs at most

$$
\ll (1+T)(1+\log Y)Y^{16\alpha} e^{-c_{\tau/2}\sqrt M}/[d,e]
$$

per pair, including the factor from $[d,e]$. Sum by (6).
Thus the short divisor sum supplies a bounded diagonal up to the factor
$Y^{16\alpha}$ without compromising the off-diagonal saving.

If there are $E$ exceptional characters, align the phases of their
inner products with $a$ and use Cauchy–Schwarz on the sum of the
vectors. By (11),

$$
E^2/4\ll E Y^{16\alpha}+E^2 O_F(L^{-F}).
$$

It follows that $E\ll Y^{16\alpha}=J^{16A\tau}$. Choose
$\tau<\epsilon/(16A)$. This counts characters even if there is a real
zero unusually close to one.

**From the remaining zero-free rectangles to primes.** We include the
details to specify the uniformity in (8). For a nonprincipal character
outside the exceptional set
and $|t|\le T$, the disk of radius $5\alpha/2$ centered at
$s_0=1+\alpha+it$ is zero-free, using the Euler product to the right of
one. Throughout the disk $|L(s,\chi)|\le |s|q/\Re s$ by the periodic
partial sum bound. At the center take the Euler product branch of the logarithm,
of absolute value at most $\log\zeta(1+\alpha)$. For the analytic
logarithm minus its value at the center, denoted by $F$, we have
$\Re F\le H_0$ with $H_0\ll\log(2qT)+\log(1/\alpha)$ positive.
Schwarz's lemma applied to $F/(2H_0-F)$ bounds $|F|$ by $O(H_0)$
on radius $9\alpha/4$. Cauchy's derivative estimate on radius $2\alpha$
now gives

$$
\left|\frac{L'}{L}(s,\chi)\right|\ll L^3
 \quad (1-\alpha\le\Re s\le 1+1/L,\ |\Im s|\le T).
$$

For half-integer $x\in[X-1,2X+1]$ integrate
$-(L'/L)(s,\chi)x^s/s$ on $\Re s=c=1+1/L$ between heights $\pm T$,
with factor $1/(2\pi i)$. This gives
$\sum_{n\le x}\Lambda(n)\chi(n)+O(XL^2/T)$, where $\Lambda$ is
the von Mangoldt function. Indeed the vertical kernel for $v^s/s$
equals $\mathbf1_{v>1}$ on the infinite line by residues for $v\ne1$,
and truncation costs $O(v^c/(T|\log v|))$ by integration by parts.
For $x/2<n<2x$ sum the errors with $v=x/n$ using
$|\log(x/n)|\gg |x-n|/X$ and $\Lambda(n)\le\log n$. Outside that
interval use $\sum_{n\ge2}(\log n)n^{-c}\ll L^2$.

Move to $\Re s=1-\alpha$. The vertical integral costs
$O(X L^{3-A}(1+\log T))$ and the two horizontal ones $O(XL^3/T)$.
This gives a uniform partial sum estimate. Remove prime powers with
exponent at least two at cost $O(\sqrt X L^2)$, take endpoint differences
and sum by parts to remove $\log p$. The prime number theorem gives
(8), with room in the choice of $A$.

## 3. Retaining starts

Fix $0<\delta<1/2$ and an integer $R\ge1$. We first keep only marks
$0\le r<R$. For a run starting at $i=j+1$ away from the boundary, mark
$r$ requires the word $+,-,\ldots,-,+$ with $h+r$ minuses on rows
$j,\ldots,j+h+r+1$. Put $H=h+R+1$. We restrict to
$\delta J\le j\le J-H$, and make two further tests. Write
$V=\log D$, $y=\exp(V^2)$ and $\eta=1/V$ for sufficiently large $J$.

1. For $1\le t\le H$ let $Q_{j,t}$ be the product of primes $q>y$
   dividing $j+t$ to odd order. Require $Q_{j,t}\ge J^{1-\eta}$
   for each $t$.
2. Require that no prime in $(j,j+H]$ divide
   $\prod_{d=0}^{H}(1+d!)$.

Denote the remaining starts (indexed by $j$) by $\mathcal G$.
Both tests together exclude $o(J)$ starts in the specified range.
For the first write $m=j+t=S u^2 Q_{j,t}$ with $S$ the full part of
$m$ supported on primes at most $y$. Failure forces $S>J^{\eta/3}$
or $u>J^{\eta/6}$ since $m\ge\delta J$. The square case costs
$O(J^{1-\eta/6})$ integers by summing $J/u^2$. For $a=1/(2V)$ the
sum of $S^a$ over $m\le J$ is at most

$$
J\prod_{q\le y,\ q\ {\rm prime}} (1-q^{a-1})^{-1}
 \le J\exp(O(V\sqrt D))
$$

by summing over divisors and bounding the log of the product by
$O(\sum_{2\le n\le y}n^{a-1})=O(y^a/a)$. The saving
$J^{-a\eta/3}=\exp(-D/(6V^2))$ more than pays for that exponential
and all $H$ shifts. The second test costs $O(H^3\log(2H))$ starts by
taking the logarithm of the product.

All $Q_{j,t}$ within one block have disjoint prime supports since $y>H$.
Their primes divide none of $f_{j+s}$ for $0\le s\le H$. For $q\le j+s$
this is automatic. Otherwise $q\mid j+t$ forces $q=j+t$ for large $J$.
With $d=q-1-j-s\ge0$, Wilson gives
$d!f_{j+s}\equiv(-1)^{j+s+1}(1+d!)\bmod q$, so the second test
applies. Consequently on any prime coordinate of $Q_{j,t}$, the
transition vectors

$$
T_{j,u}=[W_{j+u-1}W_{j+u}],\qquad 1\le u\le H,
 \tag{12}
$$

have values $\mathbf1_{u=t}$. Here brackets denote a squareclass.
Indeed the two factorial factors multiply to a square times $j+u$.
The initial row together with the transitions spans the entire block.

### 3.1. The probability cost of omissions

For fixed $b,R,\delta$ the expected number of runs of length at least
$h$ starting outside the retained positions $j+1$ is at most

$$
O_b(\delta)+o(1).
 \tag{13}
$$

For clarity, we give the rank estimates behind this step, as in the
[upper-tail argument for B3.24](2026-12-11-wilson.md). In a dyadic
segment $Y\le i<2Y$, for a length $l\asymp\log Y$ block starting
at $i$, all but $\exp(O(\log Y/\log\log Y))$ starts have rank
at least $l-1$. Indeed first discard the second-test exceptions with
$H=l$. Each increment $i+t$, $1\le t<l$, whose squarefree part has a
prime $>l$ supplies its own transition coordinate as in (12). A prime
in $((i+l)/2,i]$ from the prime number theorem detects the initial row
and kills every transition. For two remaining increments with small
squarefree parts $s,t$ supported on primes $\le l$, write their values
as $s u^2,t v^2$ in $[Y,3Y]$. Their nonzero difference has absolute
value at most $l$. Thus $u/v$ lies within $O(l\sqrt{t/s}/Y)$ of
$\sqrt{t/s}$ and reduced denominators are at most $\sqrt{3Y/t}$.
Spacing gives $O(1+l/\sqrt{st})$ fractions, each with
$\gcd(u,v)\le\sqrt l$. Each pair lies in at most $l$ windows and there
are $2^{\pi(l)}$ possible squarefree parts. This proves the claimed
exception count.

For **every** start in the segment the rank is at least

$$
c\frac{\log Y\thinspace\log\log\log Y}{\log\log Y}
 \tag{14}
$$

for large $Y$, with $c>0$ depending only on the comparison constants.
Retain the increments for which $i+t$ is even. All their prime factors are at most $i$ and
on these coordinates their transitions equal the increment parity
vectors. Set $m=\lfloor\log Y/(20\log\log Y)\rfloor$. No $2a$
distinct increments for $1\le a\le m$ have square product. To verify
this, let $Q(z)=\prod_{\nu=1}^{2a}(1+t_\nu z)$ for their shifts
and $P(z)$ be the truncation of $\sqrt{Q(z)}$ through degree $a$
with constant term one. Its series coefficients $g_j$ satisfy
$4^jg_j\in\mathbb Z$ and $|g_j|\le 2^{2a+j}l^j$. The first follows by
multiplying the binomial series, since for $j\ge1$,
$4^j\binom{1/2}{j}=2(-1)^{j-1}\binom{2j-2}{j-1}/j$ is integral
by the Catalan identity. The second follows by counting compositions
allowing zeros. Hence $i^aP(1/i)\in4^{-a}\mathbb Z$ and

$$
\left|\sqrt{\prod_\nu(i+t_\nu)}-i^aP(1/i)\right|
 \le 2\cdot4^a(2l)^{a+1}/i <4^{-a}.
$$

The difference cannot vanish. The integer polynomial $16^a(Q-P^2)$
is nonzero since $Q$ has simple roots. Its coefficients are bounded
in absolute value by $(a+2)256^a(2l)^{2a}<Y$ by the same estimates.
A root at $1/i$ would force $i$ to divide its leading coefficient.
Both strict inequalities hold uniformly by the choice of $m$.
A square product is therefore impossible. The $m$-subsets of at least
$\lfloor(l-1)/2\rfloor$ even increments give distinct parity sums by
taking symmetric differences. Taking the base-two logarithm of their
number and using $\binom{u}{m}\ge(u/m)^m$ proves (14).

For starts $i\ge\sqrt J$ use $l=h$. The exceptions across these
segments cost $o(1)$ by (7), (14) and the exception count. The other
omissions cost $O((\delta J+o(J))2^{-h})$ by (7), including the
$O(H)$ right endpoint starts. Only words fitting the list are tested.
For $i<\sqrt J$ a run of length $h$ contains a subword beginning at
$i'=i+\lfloor h/8\rfloor$. In its dyadic segment $Y\le i'<2Y$ take
$l=\lfloor(3/2)\log_2Y\rfloor$. This fits since
$Y\le\sqrt J+h$, while $Y\gg h$. The cost over these segments is
bounded by a constant times

$$
\sum_{Y\ {\rm dyadic},\ Y\gg h}
 \left(Y^{-1/2}+
  \exp\left(-c'\frac{\log Y\thinspace\log\log\log Y}{\log\log Y}\right)\right)
 =o(1)
$$

by the same two rank estimates, for some $c'>0$. The shift $i\mapsto i'$
is injective, so these first moment bounds include every omitted
beginning, including the left boundary. This proves (13).

## 4. Dependencies between disjoint blocks

Fix $k\ge1$. Consider ordered tuples of $k$ disjoint row intervals
$[j,j+l_j-1]$ with $j\in\mathcal G$ and
$h+1\le l_j\le H+1$. There are only boundedly many length choices
per start. Write $S$ for the span of their rows and $\rho=\dim S$.
All constants below can depend on $k,b,R,\delta$. We show that for
some $\kappa>0$,

$$
\sum_{\rho<\sum l_j} 2^{-\rho}\ll J^{-\kappa},
 \qquad
 \sup_{d>1}\ \sum_{[d]\in S}2^{-\rho}\ll J^{-\kappa},
 \tag{15}
$$

where the supremum is over squarefree integers and the sums run over
these tuples. In particular every nontrivial squareclass carries little
weight, even one selected after seeing the entire family.

### 4.1. Counting starts with a covered transition

Process blocks in decreasing order of start. A block at $j$ is
**constrained** if some $Q_{j,t}$ for $1\le t<l_j$ has all its prime
factors in the union of the supports of the increments $j'+u$ of
previously processed blocks, $1\le u<l_{j'}$. Call it **free**
otherwise. These names refer only to this counting test.

Once previous starts are fixed, a constrained start has at most
$J^{o(1)}$ possibilities. The prior union has $O_k(D^2)$ primes, and
$Q_{j,t}$ has at most $D/V^2$ primes. Even listing them in order costs
$\exp(O_k(D/V))$ possibilities. For each product and each $t$, there
are at most $1+J^\eta$ choices since $Q_{j,t}\mid j+t$. All bounds
are uniform over the previous starts.

For a free block, every transition has a detecting prime in $Q_{j,t}$
absent from all previous increments. It is at most $j+t$, below every
previous start by disjointness. Hence it also divides no previous
shifted factor $f_i$. On the transition vectors it detects precisely
the desired one among the current and previous blocks. Thus a free
block increases the dimension of the **transition** span by $l_j-1$.
If there are $s$ free blocks, the tuple count is at most
$J^{s+o(1)}$ and the rank is at least $sh$.

### 4.2. Two exceptional sets of free blocks

Put $\epsilon_0=1/(1000k)$ and take a sufficiently large integer
$B_0=B_0(k,\delta)$, for instance
$\lceil 10^6 k^2/\delta^3\rceil$. Discard tuples having either property
below among their free blocks.

1. For different free starts $j,j'$ there are integers
   $1\le a,b'\le B_0$ with $|a j-b'j'|\le J^{3/4}$.
2. Some free transition has a product of primes from $Q_{j,t}$ also
   dividing increments in other free blocks that exceeds $J^{\epsilon_0}$.
   Here the product includes each such prime once.

The number discarded for a given $s$ is at most
$J^{s-\epsilon_0+o(1)}$. In the first case, one free start has
$O(J^{3/4})$ choices given another. In the second, fix the other
free starts first. As in §4.1 their primes give only $J^{o(1)}$
possible shared products, and divisibility gives
$O(J^{1-\epsilon_0})$ choices for the remaining free start.
After choosing **all** free starts, fill in constrained ones in
decreasing order, using §4.1. Summing with weight $2^{-\rho}$ thus
saves a fixed power of $J$.

### 4.3. The first constrained block contributes many dimensions

Suppose there is a constrained block and the two exceptions just listed
are absent. Consider the first constrained block, at $j$, together with
its predecessors, all free. We show that it increases the transition
rank by at least $h/10$. There is no need to estimate the rank increase
at any later constrained block.

Project to the prime coordinates $y<q\le\delta J$. All shifted
factors in these blocks are units there. Temporarily omit any
transition whose increment has a prime factor exceeding $\delta J$.
There are $o(h)$ omissions uniformly per block. Indeed each such
increment equals $a q$ with $a\le1/\delta$. For fixed $a$, the
primes lie in an interval of length $O(h)$ with lower endpoint tending
to infinity. Any such interval has $o(h)$ primes uniformly. Sieve
by primes through a fixed $z$ first, counting residue classes modulo
their product. The upper proportion is at most a constant times
$\prod_{p\le z}(1-1/p)+o_z(1)$, which tends to zero as $z$ grows
by the harmonic series.

Each retained transition now projects to the indicator of the prime
support of its $Q$. For a retained previous transition $v$, let $P_v$
be the set of its primes which occur in no increment of any other
previous block. The $P_v$ are disjoint, and the product of the primes
in each is at least $J^{1-\eta-\epsilon_0}$. Indeed primes of
different $Q$'s within a block are disjoint, and the second exception
was excluded. The sum of $\log q$ over all primes on retained previous
transitions outside their private sets $P_v$, even with multiplicity,
is at most $kH\epsilon_0\log J$.

There are $d=h+o(h)$ retained current transitions, indexed by $t$.
Let $K_0\subseteq\mathbb F_2^d$ consist of the vectors $x$ for which
the sum of the current projected transitions with coefficients $x_t$
is in the span of the retained previous projected transitions.
If the original rank increase were less than $h/10$, then

$$
d-\dim K_0\le h/10+o(h).
$$

Indeed projection and omitting current vectors cannot increase the
dimension gained modulo the previous span. Omitting previous vectors
increases it by at most their number. The quotient map from
$\mathbb F_2^d$ taking coefficients to their projected sum modulo
the retained previous span has kernel $K_0$, giving the inequality.

At most $2(d-\dim K_0)$ coordinate functionals on $K_0$ vanish or
coincide with another coordinate functional. To see this, group equal
nonzero functionals together. The number of groups is at least
$\dim K_0$ since they span the dual, and each group of size $m\ge2$
has $m\le2(m-1)$. Consider a remaining, unique nonzero coordinate $t$.
If its support meets $P_v$, it contains **all** of $P_v$. Every sum
of previous retained vectors is constant on $P_v$. On the current
side each prime there reads either zero or one coordinate functional,
because current supports are disjoint. Thus all of $P_v$ must read
$x_t$.

If the support of such a $t$ meets no $P_v$, it lies among the
previous nonprivate primes. Indeed some $x\in K_0$ has $x_t=1$.
By the bound on their total logarithmic weight and disjointness, this
accounts for at most $kH\epsilon_0/(1-\eta)$ positions. Consequently
more than $0.7h$ current positions contain some $P_v$ for large $J$.

Assign each of these positions one such $v$, with previous start $j'$
and shift $u$. The fraction

$$
(j'+u)/(j+t)
$$

has reduced denominator at most $J^{\eta+\epsilon_0}$ by cancellation
of the product over $P_v$. It is within $O_\delta(h/J)$ of $j'/j$.
For a fixed $j'$ all such fractions coincide, since distinct ones
differ by at least $J^{-2(\eta+\epsilon_0)}$. Write the reduced
fraction as $a/b'$ with $a>b'\ge1$ by disjointness and order.
The different $t$ give different $u$ with $j'+u$ divisible by $a$.
This block can therefore cover at most $1+H/a\le1+H/2$ positions.

To reach $0.7h$, at least two previous blocks must each cover
$\ge h/(10k)$ positions. Otherwise one supplies at most $1+H/2$
and all others together less than $h/10$. For these two blocks both
numerators and denominators are at most $20k$ for large $J$.
The relations $b' _ i j' _ i=a_i j+O_k(h)$ for $i=1,2$ give
$|a_2 b' _ 1 j' _ 1-a_1 b' _ 2 j' _ 2|=O_k(h)$, violating the first
exclusion of §4.2. This contradiction proves the rank increase.
Hence all tuples with a constrained block contribute
$O(J^{-\epsilon_0+o(1)}+J^{-1/10+o(1)})$ in total.

### 4.4. Detecting the initial rows and bounding single classes

If every block is free, all transitions are jointly independent. When
the first exclusion of §4.2 is absent we can also detect the initial
rows. Fix a start $j$, put $m=\lceil 2/\delta\rceil$ and $x=j/m$.
Choose primes on both sides of $x$ within distance $2J^{2/3}$,
at distance at least $J^{2/3}/2$. For this use R. C. Baker, G. Harman
and J. Pintz (2001), *The difference between consecutive primes, II*,
Proc. London Math. Soc. (3) 83, 532–562,
[Theorem 1, p. 532](https://doi.org/10.1112/plms/83.3.532),
read in the project's copy. It gives a prime in $[z-z^{0.525},z]$
for all sufficiently large $z$. Take endpoints $x\pm J^{2/3}$.

Both primes lie below $\delta J$, are $\gg_\delta J$, and have
squares above $J$. Their valuations on a row $W_i$ are
$\lfloor i/q\rfloor$. On the chosen block these floors are respectively
$m$ and $m-1$. They agree on every row of each other block.
Indeed a differing value requires an integer $r\le 4m/\delta$
with $|j'-rj/m|\le O_\delta(J^{2/3}+H)$ at that start $j'$.
This contradicts the separation imposed in §4.2. Thus the sum of
the two parity coordinates detects the initial row of the chosen block
and annihilates all transitions and all other blocks. This proves full
rank. Together with §§4.1–4.3 it proves the first bound of (15).

For the second, deficient tuples already satisfy the claimed estimate.
If $N_d$ full-rank tuples have $[d]\ne[1]$ in their span, consider
all $N_d^2$ pairs. Those with overlapping intervals between tuples
number $O(J^{2k-1}H)$. Every disjoint pair gives a deficient tuple of
$2k$ blocks, since two spans share a nonzero vector. There are at most
$J^{2k-1+o(1)}+O(J^{2k-1/4})$ such tuples by §4.1 and this section
at order $2k$. Indeed a constrained block costs one free choice and
the separation exception costs a factor $J^{-1/4}$. It follows that
$N_d\ll J^{k-1/8}$ uniformly in $d$. Full-rank tuples have weight
$O_{k,b}(J^{-k})$, completing (15).

## 5. From joint words to the marked law

For the disjoint tuples of §4, prescribe any sign word on each interval.
Writing $E_{\mathbf j}$ for simultaneous occurrence, we have

$$
\sum_{\mathbf j}
  \left|\Pr_p(E_{\mathbf j})-2^{-\sum l_j}\right|=o(1).
 \tag{16}
$$

To see this, expand the product indicator as in §2.2. The principal
coefficient is $2^{-\sum l_j}$ for full rank and has magnitude at most
$2^{-\rho}$ in general. By (15) the summed error from this coefficient
is $O(J^{-\kappa})$. The combined list of distinct classes across **all**
tuples has size $O_{k,b,R}(J^{2k})$, with $O_k(D)$ rows per product.
Apply (8) once to this whole list with $B>k+2$ and
$0<\epsilon<\kappa$. Nonexceptional terms cost $O(J^k L^{-B})$ by
the absolute coefficient sum bound for each tuple. For each exceptional
class bound the prime average by one and the summed absolute coefficient
by the second bound of (15). Their combined cost is
$O(J^{\epsilon-\kappa})$. This proves (16).

Let $\mathcal A=\lbrace(j+1,r): j\in\mathcal G,\ 0\le r<R\rbrace$.
Write $U_p\subseteq\mathcal A$ for the actual set of occupied sites,
and $w_{i,r}=2^{-h-r-2}$. For every fixed $k$,

$$
\sum_{\substack{S\subseteq\mathcal A\cr |S|=k}}
 \left|\Pr_p(S\subseteq U_p)-\prod_{a\in S}w_a\right|
       =o(1).
 \tag{17}
$$

For sites separated in position by more than $H$, use (16) with
the complete words of §3. Tuples with any closer pair have product
weights summing to $O(J^{k-1}H J^{-k})$. Duplicate positions with
distinct marks are incompatible, as are distinct starts separated
by at most $h$, because the required preceding plus would fall among
the minuses. For the other close tuples retain only the prefix
consisting of a plus and $h$ minuses at every start. These words are
disjoint, even if an ending plus in a full word would be reused.
Bound the summed probabilities by (16) for the prefixes, allowing at
most $R^k$ label choices. Their main terms also sum to $O(H/J)$.
This establishes (17), a factorial moment estimate with absolute
errors summed before any grouping into regions or marks.

For completeness let $U'$ occupy the sites independently with
probabilities $w_a$. Equation (17) implies that $U_p$ and $U'$ are close
in total variation. Both have bounded expected size since
$\sum w_a\le \lambda_X\le 2^{-b}$. For a specified $j$-element set
$S$, truncate inclusion-exclusion for $\Pr(U_p=S)$ after $m$ extra
sites. The error is at most the sum of the containment probabilities
for the extensions by $m+1$ extra sites, by the alternating binomial
identity. Sum over all $S$ of size $j$. For fixed $j,m$ this costs at
most

$$
\binom{j+m+1}{j}
 \left(\frac{(2^{-b})^{j+m+1}}{(j+m+1)!}+o(1)\right)
$$

by (17). The same bound holds for $U'$. The summed absolute differences
of the truncated sums tend to zero by (17), since an extension by
$t\le m$ is counted $\binom{j+t}{j}$ times. Let $m\to\infty$ after
$X\to\infty$. This gives the conclusion at each size $j$ and the
bounded first moments control the remaining tail uniformly.
Independent Bernoulli counts can in turn be replaced by independent
Poisson counts of the same means at cost $O(\sum w_a^2)=O_b(J^{-1})$
by comparing probabilities of zero, one and two or more at each site.

It remains to remove the restrictions. For the actual law, (13)
bounds the loss from omitted starts. A retained run with mark at least
$R$ requires a plus followed by $h+R$ minuses, which fits by the
definition of $\mathcal G$. By (16) at order one the expected number
of such runs is at most $J2^{-h-R-1}+o(1)$. For the Poisson law the
corresponding omissions cost at most their total intensity, at most
$O_b(\delta+2^{-R})+o(1)$. Thus the upper limit of the distance in
(1) is $O_b(\delta+2^{-R})$. The same bound holds for the absolute
error in the total mean by (17) at order one and these first moment
estimates. First $X$ tends to infinity for each fixed
$\delta,R$, then $\delta$ decreases to zero and $R$ increases without
bound. This proves (1) and (2).
