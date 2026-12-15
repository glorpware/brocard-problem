# Reflected primes that rule out the squared upper neighbor

## Result

Write $F_n=n!$. A doubled solution is $F_n=4t^2(t^2-1)$ with $t$ integral. It is a Brown solution with $m=2t^2-1$. We count special exclusions for which $F_n+1$ is a square at every power of the witnessing prime. Thus the same prime supplies no ordinary nonsquare witness.

Let $p=2h+1\equiv1\bmod4$ be prime. Use fixed shifts $s\in\mathbb Z$ or the moving range specified below. In all tests take $h>|s|$, with $n=h+s\ge4$. For $m\ge1$ put

$$
d_m=(2m-1)!!,\qquad c_m=d_m/2^m,\quad c_{-m}=(-1)^m/c_m,\qquad c_0=1.
$$

Write $i$ for either square root of $-1\bmod p$. Condition $A_s$ at $p$ means that for **both** $r=i c_s,-i c_s$,

$$
1+r\ \text{is a nonzero square mod }p,\qquad 4T^2(T^2-1)=r\ \text{has no root mod }p.
$$

Condition $B_s$ requires only the second test at both signs. Primes $p\not\equiv1\bmod4$ are not counted. Wilson gives $(h!)^2=-1\bmod p$ by pairing $j$ with $p-j$. Multiplying or removing the surrounding factors gives $F_{h+s}\equiv c_s h!\pmod p$. Thus $B_s$ rules out a doubled solution. Under $A_s$ the ordinary square root lifts to every prime power because its derivative is nonzero modulo $p$.

**Fixed shifts.** The following are densities among all rational primes.

| $s$ | $A_s$ |
| --- | ---: |
| $0,1$ | $1/32$ |
| $-1,\pm2,\pm3$ | $1/16$ |
| $\lvert s\rvert\ge4$ | $1/64$ |

For $s\ge4$, $A_s$ and $A_{-s}$ hold simultaneously with density $1/256$. A single prime excludes both indices $h-s,h+s$ while ordinary squares lift at both. For $|s|\ge4$ the density for $B_s$ is $13/64$.

**Growing range.** Let $S=S(X)\to\infty$ be an integer with $S\log S=o(\log X)$. Among $X\le n<2X$, count distinct indices with $p=2(n-s)+1$ prime and $4\le |s|\le S$. For $A_s$ the number is asymptotic to

$$
\frac{SX}{16\log X}.
 \tag{1}
$$

For $B_s$ it is asymptotic to $13SX/(16\log X)$. Also there are asymptotically $SX/(128\log X)$ pairs of indices in this interval obtained from simultaneous $A_s,A_{-s}$ with $4\le s\le S$.

In (1) one can require that $F_n+1$ be a square modulo every prime power supported on a prime $q\le n+H$ or $|q-2n|\le H$, for **any** integer $H=H(X)\ge 2S+1$ with $H=o(\log X)$. In fact, for all but a negligible part of these certificates the selected prime $p$ is the only prime $q>n$ in those two tested ranges. All congruences for the doubled equation at individual primes through $n$ are soluble as well for these large indices, without specifying the prime assignment. The family separates the two tests and does not assert that a Brown solution exists.

**Comparison.** B7.1 is the half-factorial identity. B7.3 proves the ordinary test is always soluble for $s=3$. The criterion above uses both signs without knowing which root $h!$ selects. For example $s=3$ gives $1+ic_3=((5+3i)/4)^2$. The potential values of $T^2$ are $(9+3i)/8,(-1-3i)/8$. For $p\nmid 2\cdot3\cdot5\cdot17$, $A_3$ is exactly

$$
(2/p)=(3/p)=(5/p),\qquad ( (3+i)/p )=-1
$$

with Legendre symbols. Indeed the product of the two values has square class $15$ in $\mathbb F_p$, the first times its conjugate has class $10$, and its prefactor $3/8$ is a square under the first condition. The $17$ exclusion avoids a zero discriminant for one sign. The same reflection previously gave ordinary obstructions at other shifts (B7.2, B7.4–5). No assumption is made on the heuristic densities in B7.7–8.

## Finite extensions for the two tests

Work first over $F=\mathbb Q(i)$ with $i^2=-1$. Suppress $s$, write $c=c_s$, and put

$$
\alpha_\pm=1\pm ic,\quad \beta=-ic,\quad
 a_\pm=\sqrt{\alpha_\pm},\quad u=\sqrt{\beta},\quad
 K=F(a_+,a_-,u).
$$

Take $a_-,a_+$ complex conjugate. Also put

$$
y_\pm=(1+a_\pm)/2,\quad z_\pm=\sqrt{y_\pm},\qquad E=K(z_+,z_-).
$$

Here and below squares and square classes in fields refer to nonzero elements. The other candidate for $T^2$ at each sign is $(1-a_\pm)/2$, and the product of the two candidates is $\pm\beta/4$. Thus $E$ contains all eight quartic roots, namely $\pm z_+,\pm u/(2z_+)$ for $r=ic$ and $\pm z_-,\pm iu/(2z_-)$ for $r=-ic$. The field is Galois over $\mathbb Q$, since conjugation preserves the pair of quartics and the listed radicals include all their conjugates.

Ignore finitely many primes for a fixed shift, including $2$, primes dividing the numerator or denominator of $c$ or $1+c^2$, and ramified primes. At a prime split in $F$, a Frobenius fixes $F$ and acts on each square root by reduction and $p$-th powering. The roots remain distinct for each quartic. Ordinary solvability at both signs means that both $a_\pm$ are fixed. With $a_\pm$ fixed at one sign, if Frobenius negates $u$, that candidate pair for $T^2$ has nonsquare product, so one is a square. If Frobenius fixes $u$, both candidates have the same square character, and the absence of a quartic root at that sign means it negates $z_\pm$. In particular $A_s$ is exactly the automorphism condition of fixing $K$ and negating both $z_\pm$. These conditions are invariant under conjugacy in the full group, including interchange of the signs.

We use the elementary square-root rule that adjoining independent square classes gives all sign choices independently. In a quadratic extension a base-field element becomes a square only if it or its quotient by the radicand was a square in the base field, by squaring $x+y\sqrt d$. Induction proves the rule and describes the kernel of passage to the larger squareclass group. A rational number is square in $F$ exactly when it is a square or the negative of a square in $\mathbb Q$.

### Generic shifts

Let $m=|s|\ge4$ and $N_m=d_m^2+4^m$. Its rational square class equals that of $1+c^2$. The integer $N_m$ is nonsquare by B7.5. Directly, $106^2<11281<107^2$ for $m=4$, and $4^m\le 2d_m$ by induction from $m=5$. The class of $\beta$ in $F$ is the rational class of $2c$, since $-i/2$ is square. A prime $m<q<2m$ from Bertrand occurs just once in $d_m$ and never in $N_m$, so $2c$ and $N_m$ are independent in $F$. Taking norms to $\mathbb Q$ shows that any square relation among $\alpha_+,\alpha_-,\beta$ must use the two $\alpha$ classes with equal parity. Their product has class $N_m$, proving full independence. Thus $[K:F]=8$.

The two further square classes $y_+,y_-$ are independent in $K$. For clarity, lift to $E$ the automorphisms of $K/F$ flipping only $a_+$ and only $u$. On $z_+$ the first acts by $z_+\mapsto\pm u/(2z_+)$ and the second by $z_+\mapsto\pm z_+$. Composing in the two orders differs by a minus sign. On $z_-$ they each act by a sign and commute. Their commutator therefore toggles only $z_+$ over $K$. The same argument for $a_-$ uses $iu$ and toggles only $z_-$. This proves $[E:\mathbb Q]=64$.

Under uniform group counting, the probability of fixing $F$ is $1/2$. Conditioned on this, the three signs on $a_+,a_-,u$ are independent fair signs. When they are all positive, the two extra signs are independent and fair, which gives density $1/64$ for $A_s$. For $B_s$, conditioned on fixing $F$ and negating $u$, the probability is $1/4$ since both $a$ signs must be negative. Conditioned on fixing $F,u$, each sign of $r$ fails with probability $3/4$, independently, by the two kernel toggles. Hence the density is $(1/4+9/16)/4=13/64$. The passage from finite group counts to primes is the fixed-field Chebotarev theorem [TZ].

### Both reflected indices

For the opposite shift the two possible residues are the same pair as those obtained on replacing $c$ by $-1/c$, since both signs are tested. With $a=a_+$ one has $a^2+u^2=1$. At this reciprocal sign take $a'=ia/u$ and $y'=(1+a')/2$. Then

$$
a'^2=1-i/c,\qquad y_+ y'=\frac{(u+i(1+a))^2}{8iu}.
$$

As $2i$ is square, this product has square class $u$. At the conjugate sign one may use $iu$ instead of $u$, giving product class $iu$. For $A_s$, all these expressions reduce in $\mathbb F_p$ away from the finite exceptions. Thus $A_{-s}$ further requires exactly that $u$ and $i$ be squares modulo $p$.

Let $F'=F(\sqrt i)=F(\sqrt2)$. The three classes $\alpha_\pm,\beta$ remain independent over $F'$, since no nontrivial product has class $2$ in $F$. Indeed norms force equal parity on the two $\alpha$ classes, a prime $m<q<2m$ eliminates $\beta$, and $N_m$ is odd and nonsquare. In $E'=EF'(\sqrt u)$ the two preceding commutators still toggle the two $z$ signs separately and fix $\sqrt u$, because on $\sqrt u$ all maps over $F'$ act by multiplication by fourth roots of unity. Squaring a lift that flips only $u$ among $a_\pm,u$ flips $\sqrt u$ and fixes the $z$ signs. The extension is Galois over $\mathbb Q$ since the conjugate of $u$ is one of $\pm iu$ and $\sqrt i\in F'$. We obtain $[E':F']=8\cdot 8=64$. The simultaneous event is splitting in $F'$ followed by fixing $a_\pm,u,\sqrt u$ and negating $z_\pm$. Its density is $1/256$.

### The seven exceptional shifts for the single-index test

For $s=0,1,-1,2,-2,3,-3$, the following table gives the degrees for $A_s$. The last column is the squareclass of $y_+y_-$ in $K$ for the roots chosen below.

| $s$ | $c$ | $[K:F]$ | $[E:K]$ | product class |
| --- | ---: | ---: | ---: | --- |
| 0 | 1 | 4 | 4 | $2+\sqrt2$ |
| 1 | $1/2$ | 4 | 4 | $10$ |
| $-1$ | $-2$ | 4 | 2 | $1$ |
| 2 | $3/4$ | 4 | 2 | $1$ |
| $-2$ | $4/3$ | 4 | 2 | $1$ |
| 3 | $15/8$ | 2 | 4 | $10$ |
| $-3$ | $-8/15$ | 2 | 4 | $3$ |

In each case the two $y$ classes are conjugate and nontrivial, so simultaneous negation exists and is unique over $K$, giving density $1/[E:\mathbb Q]$. A nonsquare product suffices for independence by conjugacy. The verifications follow.

* At $s=0$, $\alpha_-=\beta\alpha_+$ and $\alpha_+,\beta$ are independent by norm and the rational class $2$. Put $B=F(\sqrt2)$. Then $K=B(\sqrt{2+2\sqrt2})$ by adding and subtracting the conjugate square roots. The product is $(U+V)/4$ where $U=1+\sqrt2$, $V=\sqrt{2+2\sqrt2}$ and $U^2-V^2=1$. The identity $(U+V+1)^2=2(U+1)(U+V)$ gives its indicated class. In $B$, the norms to $F$ of $2+\sqrt2$ and of its quotient by $2+2\sqrt2$ are $2$ and $-1/2$, both nonsquares in $F$. This proves the product is nonsquare in $K$.
* For $s=\pm1$ the class of $\beta$ is trivial and $\alpha_\pm$ are independent. Their norms have class $5$, as does their product. Since $(1+u+a_+)^2=2(1+u)(1+a_+)$, the class of $y_+$ is $1+u$. For $s=1$ take $u=(1-i)/2$, giving product class $10$, which is outside the span of $\alpha_\pm$ by norms and the rational class $5$. For $s=-1$ take $u=1+i$. Then $1+u=i\alpha_+$, leaving the nontrivial class of $i$, equivalently $2$, in $K$. Its conjugate class agrees.
* At $s=2,-2$, take $a_+=(3+i)/\sqrt8,(2+i)/\sqrt3$, respectively. The $\alpha_+$ classes are $2,3$, and the $\beta$ class is $6$ in each case. Thus $K=F(\sqrt2,\sqrt3)$. The products are $(9+6\sqrt2)/16$ and $(2+\sqrt3)/3$, both squares there. A lift flipping $a_+$ and a lift flipping $u$ as in the commutator argument show that $y_+$ is nonsquare, even though the $a$ signs are now coupled.
* At $s=3,-3$, take $a_+=(5+3i)/4,(4-i)/\sqrt{15}$, respectively. Then $K=F(\sqrt{15})$. The products are $45/32$ and $(8+2\sqrt{15})/15$. The latter has class $3$ since $8+2\sqrt{15}=3(1+\sqrt{15}/3)^2$. Neither class is square in $K$.

## Uniform control over the moving family

We show that for every fixed positive integer $k$, all but $o(S^k)$ ordered $k$-tuples of shifts yield independent lists of the three base classes over $F$ or $F'$. For single shifts use either the positive list $4,\ldots,S$ or the negative list $-4,\ldots,-S$. For paired tests use the positive list over $F'$. This also explains why no uniform bound excluding exceptional real zeros is necessary.

### Repetition of the norm class

For any positive squarefree integer $T$,

$$
\operatorname{card}\lbrace4\le m\le S:N_m=T z_m^2\text{ for some integer }z_m\rbrace
 \ll (\log(2S))^3
 \tag{2}
$$

uniformly in $T$. Choose $z_m>0$. For any odd prime $q$ occurring in the $d_m$ at these indices, $T$ is coprime to $q$. The residues $z_m/2^m$ at indices with $q\mid d_m$ solve $T x^2\equiv1\bmod q$. Choose a reference root at each such prime and use signs according to the two roots. Form vectors $v_m$ with coordinates $(q,r)$, positive integer $r\le2v_q(d_m)$, carrying that sign times $\sqrt{\log q}$, and zeros elsewhere.

For $j<m$ in the set, the agreeing and disagreeing coordinate products in $d_j^2$ divide respectively $z_m-2^{m-j}z_j$ and $z_m+2^{m-j}z_j$. Indeed the difference of the squares vanishes modulo $q^{2v_q(d_j)}$, and $q$ divides only one factor because the residues are units. Both integers are nonzero since all $z_m$ are odd. Their absolute values are bounded by $4d_m$ since $z_i\le2d_i$ for $i\ge4$ and $d_m\ge2^{m-j}d_j$. The two products multiply to $d_j^2$, so

$$
\Vert v_m\Vert^2=2\log d_m,\qquad
 |\langle v_j,v_m\rangle|\le2\log(d_m/d_j)+2\log4 .
$$

On $Y\le m<2Y$ the diagonal is $O(Y\log Y)$. Partition this range into $O(\log Y)$ intervals of length at most $\delta Y/\log Y$ for a sufficiently small fixed $\delta>0$. Split each interval by the sign at three. Within a class all vectors agree on coordinates of combined squared norm at least $2v_3(d_Y)\log3\ge cY$ for some absolute $c>0$ and all large integral $Y$, by counting odd multiples of three. Meanwhile off-diagonal entries are bounded by $2\delta Y\log(4Y)/\log Y+2\log4<cY/2$. For $M$ vectors in one class, the squared norm of their sum is at least $M^2cY$ and at most $O(MY\log Y)+M^2cY/2$, giving $M=O(\log Y)$. Summing the dyadic bounds proves (2).

### Products of the base classes

For any fixed square class in $F$, each of the seven nonempty products of $\alpha_+,\alpha_-,\beta$ at a shift can equal it at only $o(S)$ shifts, uniformly in the target class. If exactly one $\alpha$ occurs, take norms to $\mathbb Q$ and apply (2). For just the product of both $\alpha$ classes the rational class is $N_m$ and (2) again suffices. For $\beta$ or $\beta N_m$ compare $Y\le j<m<2Y$ with $m-j>5Y^{21/40}$. A prime $q$ in the interval of [BHP, Theorem 1] with endpoint $(2m-1)/3$ satisfies, for large $Y$,

$$
(2j-1)/3<q\le2j-1,\quad 3q\le2m-1<5q,\quad q^2>2m.
$$

Its multiplicities in $d_j,d_m$ are one and two, and it divides neither $N_j$ nor $N_m$. Thus the rational classes in question differ. Summing dyadically gives $O(S^{21/40})$ repetitions. Passing to $F'$ costs at most a factor two by the quadratic-extension rule. At each step of selecting $k$ shifts, the earlier span has at most $2^{3k}$ elements. This proves the asserted tuple independence.

For an independent tuple the compositum over the appropriate base field has Galois group the product of the individual groups. In fact all base signs can be flipped individually by squareclass independence. Lift these flips to the Galois compositum. The same commutators as above independently toggle each $z$ sign, fixing every radical at the other shifts. In the paired case the squared $u$ flips supply the signs on every $\sqrt u$. This proves the product assertion by counting degrees.

### Using only an upper bound in Chebotarev

Write $K_0=F$ or $F'$ according to the case. In the compositum $L$ for fixed $k$ the degree is bounded in terms of $k$, and $\log|\operatorname{disc}L|=O_k(S\log(2S))$. Indeed, for $c=A/B$ in lowest terms with $B>0$, multiplying each displayed generator by $2B$ makes it integral by successive squaring. All conjugates of these multiples have size at most $\exp(O(S\log(2S)))$. Monomials of exponents zero and one in the successive quadratic generators span $L$ over $\mathbb Q$. Select from the scaled monomials a $\mathbb Q$-basis consisting of algebraic integers. Its discriminant is a nonzero multiple of the field discriminant and the embedding determinant gives the stated bound. Thus primes in $[2X,4X)$ exceed all possible discarded prime divisors for large $X$.

For an independent tuple and primes in this interval splitting in $K_0$, the probability of any event on $H=\operatorname{Gal}(L/K_0)$ invariant under conjugation by the full $\operatorname{Gal}(L/\mathbb Q)$ is at most $(4+o_k(1))$ times its probability under uniform product measure. Indeed apply [TZ, Theorem 1.1] to $L/\mathbb Q$ through $4X$ at each participating conjugacy class. The degree bound and $\log|\operatorname{disc}L|=o_k(\log X)$ ensure that the theorem applies uniformly and its relative error is $o_k(1)$. The possible exceptional term increases the main term by at most a factor two. For the denominator the fixed-field prime count on $[2X,4X)$ splitting in $K_0$ is asymptotic to $2X/([K_0:\mathbb Q]\log X)$. The factor four includes the use of an initial-interval upper bound for a dyadic count. The comparison applies by summation to every nonnegative function on $H$ with that same full-group invariance. The tested events use both signs and are unchanged by every such conjugation, as are products of their indicators and squared discrepancies. The qualification matters. At $s=4,p=17,i=4$ the two discriminants $1\pm ic_4$ are 6 and 13 modulo 17, interchanged by changing the sign of $i$.

For any one of the tested events let $\mu$ be the uniform probability over the individual group above $K_0$. Thus $\mu=1/32,13/32,1/64$ for $A_s,B_s,A_s\cap A_{-s}$, respectively. Denote by $Y(p)$ the fraction of the $S-3$ shifts passing that event at a prime splitting in $K_0$. Sample $k$ shifts independently with replacement. Conditional on $p$, the sample proportion $\overline Y$ has mean $Y(p)$. By Jensen and the preceding comparison for the nonnegative squared discrepancy,

$$
\mathbb E_p(Y(p)-\mu)^2
 \le\mathbb E_{p,\text{sample}}(\overline Y-\mu)^2
 \le(4+o_k(1))\thinspace\frac{\mu(1-\mu)}k+o_k(1).
$$

The exceptional tuples cost $o_k(1)$ by their count alone. First take the upper limit in $X$, then let $k$ grow. This proves convergence in mean square and hence the asserted main constants for incidences, using both signs of the shift separately in the single-shift case. Moving the two prime endpoints to enforce the exact index interval costs $O(S^2)$ terms in each case. For pairs the midpoint determines $p$ and the half-gap determines $s$, so distinct incidences already give distinct pairs.

### Overlaps

For completeness the elementary prime-pair sieve needed here is included. For $1\le |v|\le 4H+4$, the number of $m\asymp X$ with $m,am+v$ both prime is

$$
\ll \frac{|v|}{\varphi(|v|)}\frac X{(\log X)^2},\qquad a\in\lbrace1,2\rbrace.
$$

If the second expression is forced even, this is trivial for large $X$. Otherwise for $z=X^{1/10}$ and primes $q\le z$, exclude the $\nu(q)$ roots of $m(am+v)$ modulo $q$. Then $1\le\nu(q)\le2$, $\nu(q)<q$, and $\nu(q)=2$ for $q\nmid2v$. On squarefree integers extend $g(q)=\nu(q)/q$, $t(q)=g(q)/(1-g(q))$ multiplicatively. Set $G=\sum_{r\le z}^{\rm sf} t(r)$ and use weights

$$
\lambda_d=\frac{\mu(d)}{g(d)G}\sum_{\substack{r\le z\cr d\mid r}}^{\rm sf}t(r)
 \quad(d\le z\text{ squarefree}).
$$

They have $\lambda_1=1$, $|\lambda_d|\le1/g(d)$ and $\sum_{d:\thinspace r\mid d}g(d)\lambda_d=\mu(r)t(r)/G$ by inversion. Majorize the sifted count by summing $(\sum_{d\mid m(am+v)}\lambda_d)^2$. Chinese remaindering yields $O(X/G+z^4)$ since the main quadratic form has $g([d,e])=g(d)g(e)\sum_{r\mid(d,e)}1/t(r)$ and the total rounding error is $O((\sum_{d\le z}d)^2)$. For small absolute $\delta>0$, at least half the mass of $\prod_{q\le z^\delta}(1+t(q))$ is on products at most $z$ by the mean logarithm $\sum_{q\le z^\delta}\nu(q)\log q/q\ll\delta\log z$ and Markov. This Euler product is at least $(\sum_{m\le z^\delta}1/m)^2\prod_{q\mid 2v}(1-1/q)$ by comparison prime by prime, proving the bound.

For fixed $s$, a second exterior prime near $2n$ gives a pair $p,p+v$. A prime $q$ just above $n$ gives a pair $q,2q+v$ with $v$ odd. Here $v\ne0$, $|v|\le4H+4$, and for each type $s,v$ determine the second offset. Summing the bound costs $O(SHX/(\log X)^2)=o(SX/\log X)$ since $\sum_{v\le V} v/\varphi(v)\ll V$ by expanding $\sum_{d\mid v}\mu^2(d)/\varphi(d)$. This proves the distinct counts and the stated absence of competing exterior primes.

At every odd prime $q\le n$, $F_n+1$ is $1\bmod q$ and its simple root lifts. At two it is $1\bmod8$. For the quartic and $n\ge8$, solve $y^2-y=F_n/4$ near $1$ by simple-root lifting at each prime through $n$. The lifted $y$ is $1\bmod q$ at odd $q$ and $1\bmod8$ at two, so admits a square root at every depth. For the binary square-root fact, an odd root modulo $2^k$, $k\ge3$, can be corrected by adding either zero or $2^{k-1}$, toggling its square modulo $2^{k+1}$. These simultaneous local tests impose no bound on the integer representative.

## Inputs opened

* [TZ] Jesse Thorner and Asif Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory 13 (2019), 1039–1068, [DOI](https://doi.org/10.2140/ant.2019.13.1039), [arXiv:1803.02823v3, §1.1 and Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/1803.02823v3#page=2). Only the fixed-field theorem and the uniform upper estimate are required.
* [BHP] R. C. Baker, G. Harman and J. Pintz, *The difference between consecutive primes, II*, Proc. London Math. Soc. (3) 83 (2001), 532–562, [DOI](https://doi.org/10.1112/plms/83.3.532), Theorem 1, p. 532. Read from data/papers/to-convert/L063-baker-2001.pdf. For every sufficiently large $x$ it gives a prime in $[x-x^{21/40},x]$.
* Bertrand's postulate, Mathlib v4.24.0, [Nat.exists_prime_lt_and_le_two_mul](https://github.com/leanprover-community/mathlib4/blob/f897ebcf72cd16f89ab4577d0c826cd14afaafc7/Mathlib/NumberTheory/Bertrand.lean#L220), statement opened in the project's pinned local source. The upper endpoint $2m$ is composite for $m\ge4$. The prime number theorem is [NIST DLMF §27.2(i), Eq. (27.2.3)](https://dlmf.nist.gov/27.2.E3).
* Project comparison in branches/B-modular.md, especially B7.1, B7.3 and B7.5. The last statement was also read in lean/Brocard/Modular/SquareNormShifts.lean. The inner product argument in (2) was motivated by C5. No generalization of that claim is assumed.
