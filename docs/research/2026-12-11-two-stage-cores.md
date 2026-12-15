# Expanding the dilation weights between two sets of differences

## 1. Statement

Write $L=\log n$, $M=\log L$, with natural logarithms. Fix

$$
0<c<1/(4\log 2),\qquad \theta=c\log 2<1/4 .
$$

For all sufficiently large integers $n$ and every nonprincipal primitive quadratic Dirichlet character $\chi$ with conductor $q$ satisfying

$$
q\le n^{cM},\qquad p\mid q\Longrightarrow p\le n,
$$

one has

$$
\sum_{\substack{p\le n,\ p\ {\rm odd}\cr v_p(n!)\ {\rm odd}\cr \chi(p)=-1}}
       \frac{\log p}{p}
 \gg_c \frac{L^{1-2\theta}}{M^4}.                                 \tag{21}
$$

In particular for a coprime positive split $ab=n!/4$ assume that at each odd prime $p$ of odd valuation in $n!$ we have $(b/p)=1$ if $p\mid a$ and $(-a/p)=1$ if $p\mid b$. Then

$$
\operatorname{sf}(a)>n^{c\log\log n},\qquad
 \operatorname{sf}(b)=1\quad\text{or}\quad
 \operatorname{sf}(b)>n^{c\log\log n}.                              \tag{22}
$$

The same constant range applies to both sides of the multiplicative distance bound in [the distance proof](2026-12-11-row-distance.md). In particular for distinct compatible upper cores $k,l$ and $D_n=\operatorname{sf}(n!/4)$,

$$
n^{c\log\log n}<\operatorname{sf}(kl)<D_n n^{-c\log\log n}.
$$

No numerical onset or conclusion about the case $\operatorname{sf}(b)=1$ follows here.

The gain comes from using the dilation only until the very large prime factors have been removed. On expanding the weights at that point, each resulting progression is long enough to difference away all remaining factors. Its step enters the collision equations as a unit. The number of factors before expansion controls the loss in progression length. The total number of factors controls the larger degree in the final character sum.

## 2. Scales and factorization

Set

$$
\begin{split}
 K&=\lceil cM+4\rceil,\quad D=2^K\asymp L^\theta,\quad
 \eta=1/M,\quad \beta=1/(200 M D),\\
 \rho&=\beta/20,\quad \gamma=\beta/10,\quad\delta=\beta/10^5,\quad
 B=\lfloor n^\beta\rfloor,\quad H=\lfloor n^{\beta/2}\rfloor .
 \end{split}
$$

These choices give

$$
D^3=o(\rho L),\qquad DM=o(\rho L/D^2),\qquad
 \rho L/D^2\asymp L^{1-3\theta}/M .
$$

The middle one uses $D^4 M^2/L=o(1)$.

We prove the twisted sum estimate, uniformly for $n^{1-\gamma}\le X\le4n$, intervals $I\subseteq[1,X]$, and real continuously differentiable $f$ on $I$ with $\int_I |f'|\le n^{3\delta}$,

$$
\left|\sum_{x\in I}\chi(x)\mathrm e(f(x))\right|
 \ll_{c,J} X L^{-J}\quad\text{for each fixed }J>0,\qquad
 \mathrm e(u)=\exp(2\pi i u).                                       \tag{23}
$$

All interval sums over variables other than primes are over integers. When $q\le n^{3\rho}$ this follows from zero mean on complete periods and partial summation, giving $O(q(1+n^{3\delta}))$. Assume $q>n^{3\rho}$.

The odd part of $q$ is squarefree, its dyadic part divides 8, and each odd prime component of $\chi$ is the Legendre symbol. Choose an odd $q_0\mid q$ just as in [the growing estimate](2026-12-11-rough-cores.md). If some odd $p\mid q$ satisfies $p\ge n^\rho$, take $q_0=p$ and call this the prime case. Otherwise disregard primes below $(2D)^3$ when selecting $q_0$. Their prime powers have log product $O(D^3)=o(\rho L)$ by the prime number theorem. Multiply remaining primes until their product $q_0$ first reaches $n^\rho$. In this product case $n^\rho\le q_0\le n^{2\rho}\le H$.

Factor $q/q_0$ into pairwise coprime factors $q_1,\ldots,q_{k+\ell}$, keeping prime powers whole. First take the $k$ prime powers exceeding $n^{1-\eta}$ as single factors. The last $\ell$ factors all have size at most $n^{1-\eta}$. They can be chosen so that

$$
k\le K,\qquad k+\ell\le 2K,\qquad
 k+\ell\le K\quad\text{in the product case}.                      \tag{24}
$$

Indeed $k\le cM/(1-\eta)$. In the prime case merge pairs of remaining factors whose product is at most $n^{1-\eta}$ until no such pair remains. Among all $k+\ell$ factors at most one is at most $n^{(1-\eta)/2}$. Hence $k+\ell\le 1+2cM/(1-\eta)$. In the product case $k=0$ and all prime powers are at most $n^\rho$ for large $n$. Add prime powers successively to a factor until the next one would make it exceed $n^{1-\eta}$, then start the next factor. Every factor except possibly the last is larger than $n^{1-\eta-\rho}$, so $\ell\le 1+cM/(1-\eta-\rho)$. These inequalities imply (24) for large $n$ since $\eta=1/M$, $\rho=o(1/M)$ and $c<1$. Empty lists are allowed.

Let $\chi_j$ be the corresponding factors of $\chi$, including $\chi_0$. Write $d_1=2^k$, $d_2=2^\ell$, $d=d_1d_2$. Thus $d_1\le D$, $d\le D^2$, and $d\le D$ in the product case.

## 3. First differences and expansion

Take $\mathcal B$ to be the primes $B<b\le2B$ with $b\nmid q$. Then $|\mathcal B|\gg B/\log B$ by the prime number theorem and $\omega(q)\ll LM$. Put $Y=2BX$. With

$$
W(y)=\sum_{\substack{b\in\mathcal B\cr b\mid y,\ y/b\in I}}
             \chi(b)\mathrm e(f(y/b)),
$$

complete multiplicativity gives

$$
\sum_{1\le y\le Y}\chi(y)W(y)
 =|\mathcal B|\sum_{x\in I}\chi(x)\mathrm e(f(x)).
$$

This weight has absolute value at most $\log Y/\log B\ll MD$ on $1\le y\le Y$.

Here is the form of differencing used twice below. For an interval of length at most $T$ up to integer rounding, write the summand as $a(u)b(u)$, with $a$ periodic modulo $Q$, $|a|\le1$, $|b|\le R$ and $HQ\le T$. Translating the sum by $jQ$, $1\le j\le H$, and averaging, the periodic factor comes outside the inner average. Cauchy–Schwarz on the union of the translated intervals, of size $O(T)$, and expansion bound the square of the absolute sum divided by $T^2$ by

$$
C\left(\frac{R^2}H+
 \frac1H\sum_{h=1}^H\frac1T
 \left|\sum_u b(u+hQ)\overline{b(u)}\right|\right).               \tag{25}
$$

Here $b$ is extended by zero off the interval, and $C$ is absolute. Equal shift differences occur at most $H$ times. At each successive step we use all translates of the character component being removed as $a$.

Apply (25) first with $T=Y$ and $Q=q_1,\ldots,q_k$, for which $Hq_j\le n^{1+\beta/2}\le Y$. Let $U_j$ denote the average over the first $j$ shifts of the absolute resulting sum divided by $Y$. Each intermediate product of weights is bounded by $(C' MD)^D=\exp(O(DM))$ since translated arguments on its intersection interval remain in $[1,Y]$. By Cauchy–Schwarz on the shift averages,

$$
U_{j-1}^2\le C\big(\exp(O(DM))/H+U_j\big),\qquad 1\le j\le k.   \tag{26}
$$

For the first $k$ shifts $\mathbf h\in\lbrace1,\ldots,H\rbrace^k$ put

$$
s_\varepsilon=\sum_{i=1}^k\varepsilon_i h_i q_i,\qquad
 \varepsilon\in\lbrace0,1\rbrace^k .
$$

The remaining character factors at this stage are
$\prod_{j\in\lbrace0,k+1,\ldots,k+\ell\rbrace}\prod_\varepsilon \chi_j(y+s_\varepsilon)$
because they are real. There are $d_1$ weights $W(y+s_\varepsilon)$ or their conjugates.

Expand these weights now. A tuple $\mathbf b=(b_\varepsilon) _ \varepsilon\in\mathcal B^{d_1}$ specifies at most one class $y=a+rz$ modulo
$r=r(\mathbf b)=\operatorname{lcm} _ \varepsilon b_\varepsilon$ by the Chinese remainder theorem. Repeated primes may yield inconsistent congruences, which give zero. In every case $(r,q)=1$ and

$$
r\le (2B)^{d_1}\le(2B)^D\le n^{1/(100 M)} .
$$

Indeed $D\log(2B)\le L/(200M)+D\log 2$. The constraints $(y+s_\varepsilon)/b_\varepsilon\in I$ and the earlier interval intersections give an interval in $z$ of length at most $T_{\mathbf b}=Y/r$, up to rounding. The resulting phase is

$$
\Phi(z)=\sum_\varepsilon \sigma_\varepsilon
 f\big((a+rz+s_\varepsilon)/b_\varepsilon\big),\qquad
 \sigma_\varepsilon\in\lbrace-1,1\rbrace,
$$

of total variation at most $d_1 n^{3\delta}$ on that interval. The constants from the $\chi(b_\varepsilon)$ have modulus one.

Crucially $r$ depends only on the tuple, not on the shifts. Let

$$
W_\ast=\max\left(1,\sum_{\mathbf b\in\mathcal B^{d_1}}1/r(\mathbf b)\right)
 \le \exp(O(DM)).
$$

To see the bound, each admissible $r$ has at most $d_1$ distinct prime divisors, so there are at most $D^D$ tuples for it. Sum $D^D/r$ over all $r\le(2B)^D$.

## 4. Second differences and the final character sum

On the progression for a fixed $\mathbf h,\mathbf b$, apply (25) to the $z$ variable with $T=T_{\mathbf b}$ and $Q=q_{k+1},\ldots,q_{k+\ell}$. The shifted products of $\chi_j(a+rz+s_\varepsilon)$ are periodic in $z$ modulo $q_j$, and now

$$
Hq_j\le n^{1-\eta+\beta/2}\le n^{1-1/(100 M)}\le T_{\mathbf b}.
$$

The remaining weight is a phase of modulus one throughout, so $R=1$ suffices.

For $0\le j\le\ell$, let $V_j$ be the average of the resulting absolute sum divided by $T_{\mathbf b}$ after $j$ of these additional differences. Average uniformly over the first $k$ shifts and the $j$ new shifts, and independently give each tuple $\mathbf b$ mass $1/(r(\mathbf b)W_\ast)$. Assign any missing mass to zero. Incompatible tuples and empty intersections always have value zero. Thus

$$
U_k\le W_\ast V_0,\qquad
 V_{j-1}^2\le C(1/H+V_j)\quad(1\le j\le\ell).                    \tag{27}
$$

The first bound uses the triangle inequality and $T_{\mathbf b}/Y=1/r$. The second follows from (25) by Cauchy–Schwarz for this fixed probability measure. In particular there is no conditional distribution on compatible tuples.

For the additional shifts $\mathbf h'\in\lbrace1,\ldots,H\rbrace^\ell$ put
$t_\nu=\sum_{i=1}^{\ell}\nu_i h' _ i q_{k+i}$ for $\nu\in\lbrace0,1\rbrace^\ell$. The final summand on the surviving interval has character factor $\chi_0(G(z))$, where

$$
G(z)=F(a+rz),\qquad
 F(u)=\prod_{\varepsilon,\nu}
       (u+s_\varepsilon+r t_\nu).
$$

Its phase is a signed sum of $d_2$ translates of $\Phi$ and has total variation at most $d n^{3\delta}$. By partial summation, a bound for unweighted sums over every subinterval of the surviving interval can be multiplied by $O(1+d n^{3\delta})\le n^{4\delta}$. This uses the scale $T_{\mathbf b}$ of the original progression even for a shorter subinterval.

The normalized absolute complete sum is independent of the representative $a$ because $(r,q_0)=1$. It equals

$$
A=q_0^{-1}\left|\sum_{u\bmod q_0}\chi_0(F(u))\right|
   =\prod_{p\mid q_0} A_p ,
$$

where $A_p$ is the corresponding normalized absolute prime sum. For each fixed tuple $\mathbf b$, $F$ is defined for all shifts whether or not a compatible progression exists. Each collision of two distinct shifts $s_\varepsilon+r t_\nu$ modulo $p\mid q_0$ is a linear equation with at least one unit coefficient $\pm q_i$ or $\pm r q_i$. When there is no collision, Weil's complete polynomial bound gives $A_p\le d/\sqrt p$ by the simple roots. Always $A_p\le1$.

In the product case $d\le D$. For a uniform shift vector modulo $p$, the collision probability is at most $D^2/p$. Since $H\ge q_0$, the probability of any given shift vector modulo $q_0$ is at most $2^{k+\ell}/q_0^{k+\ell}$. Applying the Chinese remainder theorem to a uniform vector modulo $q_0$ gives, for each fixed $\mathbf b$,

$$
\mathbb E_{\mathbf h,\mathbf h'} A
 \le D\prod_{p\mid q_0}\left(D/\sqrt p+D^2/p\right)
 \le D q_0^{-1/6}.
$$

Indeed $p\ge(2D)^3$ implies $D\le p^{1/3}/2$. On every subinterval the unweighted sum is bounded by $(T_{\mathbf b}+1)A+q_0$, separating complete periods and the remaining segment. Thus the expected normalized absolute sum, including the phase, is

$$
\ll n^{4\delta}\left(Dq_0^{-1/6}+q_0/T_{\mathbf b}\right).
$$

In the prime case $q_0=p\ge n^\rho$, $d\le D^2$. The bad shifts have fraction at most $D^4(1/p+1/H)$ by solving in one coordinate. Charge them the trivial normalized bound $O(1)$ with the phase retained. On all other shifts $A\le D^2/\sqrt p$. A remainder of length at most $p$ has unweighted sum $O((1+D^2)p^{3/4})$ with an absolute constant. Indeed $G$ has $d$ distinct roots modulo $p$ and $1\le d<p$ for large $n$. No nonzero translation preserves its root set since it would then contain the whole field. Consequently $G(z)G(z+h)$ has a simple root for each $h\not\equiv0\bmod p$. Weil bounds the complete correlation by $2d\sqrt p$. Average the remainder sum over translations by $1,\ldots,R_0$ with $R_0=\lfloor\sqrt p\rfloor$, at a cost of at most $2R_0$ in absolute difference. Cauchy–Schwarz, extending the sum of squares to a full period, bounds the translated average by

$$
\frac{\sqrt p}{R_0}\big(R_0p+2dR_0^2\sqrt p\big)^{1/2}.
$$

This gives the asserted remainder estimate. The expected normalized absolute sum is therefore

$$
\ll D^4(1/p+1/H)+n^{4\delta}
 \left(D^2/\sqrt p+(1+D^2)p^{3/4}/T_{\mathbf b}\right).
$$

Both estimates are uniform in $\mathbf b$. The remainder terms save a fixed positive power of $n$ since $T_{\mathbf b}\ge n^{1-1/(100M)}$, $p\le n$ and the product modulus is at most $n^{2\rho}$. The other terms are bounded by $n^{-\rho/6+4\delta+o(\rho)}$, with $4\delta<\rho/100$. Hence $V_\ell\le n^{-\rho/10}$ eventually.

Iterating (27) gives

$$
V_0\ll\exp(-\rho L/(10d_2)),\qquad
 U_k\le\exp(-\rho L/(20d_2))
$$

for large $n$. The factor $W_\ast$ has been absorbed using $DM=o(\rho L/D^2)$ and $d_2\le D^2$. Iterating (26) now gives

$$
U_0\ll\exp(-\rho L/(20d_1d_2))
 \le\exp(-\rho L/(20D^2)).
$$

In both iterations the diagonal terms are at most $n^{-9\rho}$ eventually, since $H=\lfloor n^{10\rho}\rfloor$. For a recursion $u_{j-1}^2\le C(n^{-9\rho}+u_j)$ use the larger summand twice. The accumulated powers of $\max(1,2C)$ have sum of exponents at most $\sum_{j\ge1}2^{-j}=1$, and the terminal upper bounds used here are at least $n^{-9\rho}$. No loss depends exponentially on the number of steps. As $Y/|\mathcal B|\ll X\log B$ and $\rho L/D^2\gg L^{1-3\theta}/M$, this proves (23).

## 5. From twisted sums to the signed squarefree cores

Apply [the growing estimate](2026-12-11-rough-cores.md) §§3–5 with (23) replacing (15), the present $\delta$, and

$$
\mathcal I=(n^{1-2\delta},n^{1-\delta}],\qquad
 \lambda=\delta/(100M),\qquad y=n^\lambda,\qquad Z=n^{1-\delta}.
$$

Here are the scale checks for that application.

* For the prime sums on the top band the convolution cut at $n^{3\delta}$ still leaves long variables at scale at least $n^{1-8\delta}\ge n^{1-\gamma}$. At any fixed nonzero integer frequency $h$ the phase variation is $O_h(n^{2\delta})\le n^{3\delta}$. The untwisted and bilinear savings beat every power of $L$, since $\delta L\asymp L^{1-\theta}/M$. This gives (16).
* We have $\lambda L\asymp L^{1-\theta}/M^2$, which eventually exceeds any fixed multiple of $L^{3/4}(\log\log L)^{1/4}$, and $Z\le n/L^A$ eventually for every fixed $A>0$. Thus [the digit estimate](2026-12-11-growing-digits.md) (1) at frequency $1/2$ gives (17) after the same transfer of weights.
* For the rough sum, removing a divisor at most $n^\delta$ leaves scale at least $n^{1-3\delta}$. The inclusion-exclusion tail still has the factor $\exp(-\delta/\lambda)=L^{-100}$. All terms polynomial in $L,M$ divided by $y$ are smaller than every fixed negative power of $L$. Hence the bound $S\ll_c L^{-10}$ and the finite interpolation (18)–(20) hold unchanged.

Explicitly put $z_p=(-1)^{v_p(n!)}$, $b(p)=\max(0,\chi(p)+z_p)$, $e(p)=b(p)-\chi(p)-z_p$ and

$$
E=\sum_{\substack{y<p\le Z\cr z_p=-1,\ \chi(p)=-1}}1/p.
$$

Since $b(p)=1+\chi(p)z_p-e(p)$ also at $\chi(p)=0$, (16) gives

$$
(1+o(1))\delta-2E-O(LM/y)
 \le\sum_{p\in\mathcal I} b(p)/p
 \ll_c L^{-10}+(1+\delta/\lambda)E ,
$$

where the upper bound is (20). It follows that $E\gg_c\lambda$. Multiplying by $\log y$ yields (21) because $\lambda^2 L\asymp L^{1-2\theta}/M^4$.

For (22), take the primitive quadratic characters of the signed squarefree integers $-\operatorname{sf}(a)$ and, if $\operatorname{sf}(b)>1$, $\operatorname{sf}(b)$. Each is nonprincipal and has conductor at most four times the absolute squarefree integer, with prime divisors at most $n$. At every odd prime of odd valuation in $n!$, each character is zero or one by the row hypotheses and coprimality. If either core were at most $n^{cM}$, (21) with any fixed slightly larger $c$ still below $1/(4\log 2)$ would contradict this. The distance consequence follows by applying (22) to the split for the nonidentity product of two distinct compatible cores, using [the distance proof](2026-12-11-row-distance.md) for $n\ge4$ with the rows restricted throughout to odd $p\mid D_n$.

## 6. Dependencies and scope

The differencing proof here uses the elementary arguments of [the dilation proof](2026-12-11-dilated-difference.md) §§2–4 and [the growing estimate](2026-12-11-rough-cores.md) §2 with the two sets of shifts separated. For the prime number theorem see [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3). For primitive quadratic characters see H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press (2006), [DOI](https://doi.org/10.1017/CBO9780511618314), [§9.3, Theorem 9.13](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16). For the complete prime-field polynomial estimate see M.-C. Chang (2014), [*Short character sums for composite moduli*](https://arxiv.org/pdf/1201.0299#page=6), J. Anal. Math. 123, [DOI](https://doi.org/10.1007/s11854-014-0012-y), §1, pp. 6–7, “Weil's Theorem”. Only the case of an order-two character and a polynomial with a simple root is used.

Section 5 imports [the growing estimate](2026-12-11-rough-cores.md) §§3–5 and their inputs [the prime-sum argument](2026-12-11-positive-jumps.md) §3 and [the digit estimate](2026-12-11-growing-digits.md) (1). There is no appeal to a uniform Burgess estimate, an analytic limit law, the generalized Riemann hypothesis, abc or an announcement. The starting point has not been evaluated. The stronger coefficient applies to logarithmic size. The earlier threshold on the number of distinct primes is unchanged.
