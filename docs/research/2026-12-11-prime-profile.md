# Inert mass and the largest primes in the squarefree parts

The odd factorial valuations impose a quadratic test on any coprime split of $n!/4$ coming from a Brown pair. We estimate the weight of the primes failing the test and deduce a size bound for each nontrivial signed squareclass that passes. The proof uses two estimates for translating a positive measure. Moving its summands by their quantiles controls a short range where we have no digit estimate. A second construction adds positive increments to the summands. This controls the effect of failed tests anywhere in the remaining range.

## 1. Statements

All results are unconditional and asymptotic. Write

$$
L=\log n,\qquad M=\log L,\qquad N=\log M,\qquad
 \log_2 x=\frac{\log x}{\log 2},\qquad \log_n x=\frac{\log x}{L}.
$$

Fix

$$
0<c<1/(2\log 2),\qquad 0<\eta<\min(1/100,1-2c\log 2).
$$

Consider a nonprincipal primitive quadratic Dirichlet character $\chi$ of conductor $q\le n^{cM}$ with all prime factors at most $n$. List the odd prime divisors of $q$ in decreasing order $p_1>p_2>\cdots$, padding with ones. Its inert mass at odd valuations is

$$
I_n(\chi)=
 \sum_{\substack{p\le n,\ p\text{ odd prime}\\
                   v_p(n!)\text{ odd},\ \chi(p)=-1}}\frac{\log p}{p}.
$$

Choose a sufficiently large absolute constant $C_{\rm dig}$ for [A7.13](2026-12-11-budgeted-digits.md), and then a sufficiently large absolute $D$. Put

$$
a_0=C_{\rm dig} L^{-1/4},\qquad
 \beta_\ast=10^5 D\sqrt M\thinspace a_0/N,\qquad
 \beta_\ast\le\beta\le1/M,\qquad \delta=\beta/10^5.
$$

The profile at $\beta$ is the collection of inequalities

$$
p_{k+2}>n^{1-10\beta 2^k}
 \qquad(0\le k\le K_\beta:=\lfloor\log_2(\eta/(100\beta))\rfloor,
        \ k\text{ an integer}).                                     \tag{H1}
$$

**Inert mass.** There is an absolute $C$ such that if even one inequality in (H1) fails, then

$$
I_n(\chi)\ge L\delta\exp(-C \sqrt{M\log M}) .                            \tag{U1}
$$

This holds uniformly for all sufficiently large $n$ depending on $c,\eta$. In particular zero inert mass forces the entire profile at $\beta_\ast$. Section 7 also gives a bound in terms of $q$ alone. For example, for every fixed $0<c'<1/(4\log 2)$, the characters above with $q\le n^{c'M}$ satisfy

$$
I_n(\chi)\gg_{c'} L^{1-c'\log 2}\exp(-C \sqrt{M\log M}).                  \tag{S1}
$$

For this last assertion one can take $c>c'$ and $\eta$ depending only on $c'$.

**Squarefree parts.** Let $a,b$ be coprime positive integers with $ab=n!/4$. At each odd prime $p$ of odd factorial valuation suppose the Legendre symbols satisfy

$$
(b/p)=1\text{ if }p\mid a,\qquad (-a/p)=1\text{ if }p\mid b.
$$

These are the odd-valuation rows. A Brown pair $m^2=n!+1$ gives such a split by $a=(m-1)/2$, $b=(m+1)/2$ for the positive root $m$ and $n\ge4$. For a positive integer $u$ let $\operatorname{sf}(u)$ be the squarefree integer with $u/\operatorname{sf}(u)$ a square. Take $d=\operatorname{sf}(a)$, or take $d=\operatorname{sf}(b)$ if the latter exceeds one. Write

$$
P_\ast(n)=\frac{M}{4\log 2}-\tfrac12\log_2 M+\log_2 N.
$$

Then for all sufficiently large $n$,

$$
\log_n d\ge P_\ast(n)-O(1).                                        \tag{Q1}
$$

The constant here is absolute. For every fixed $0<c'<1/(2\log 2)$, if $d\le n^{c'M}$, the odd prime divisors of $d$ satisfy (H1) at $\beta_\ast$, taking any admissible $c>c'$ and $\eta$ as above. Section 7 spells out the consequences for the support of $d$, for both distances in [A5.15](2026-12-11-row-distance.md) and for the ramified products in [A6.92](2026-12-11-ramified-growth.md).

Compared with [A5.22–23](2026-12-11-adaptive-cores.md), the lower endpoint for $\beta$ has a factor $\sqrt M$ in place of $M$. The coefficient of $M$ in (Q1) remains $1/(4\log 2)$. No conclusion about a square upper part follows from its principal character.

## 2. Analytic inputs on the smaller scale

Assume a failure of (H1) throughout the proof of (U1). We first check the range of [A5.20, §2, equation (5)](2026-12-11-adaptive-cores.md). Given any fixed $A>0$, whenever $n^{1-\beta/10}\le X\le4n$, $I\subseteq[1,X]$ is an interval and $f$ is real with continuous derivative on $I$ and $\int_I|f'|\le n^{3\delta}$, we use

$$
\left|\sum_{x\in I}\chi(x)\exp(2\pi i f(x))\right|
 \ll_{c,\eta,A} X L^{-A}.                                      \tag{H2}
$$

The sum over $x$ is over positive integers. We give the checks for applying the proof of A5.20 below the lower endpoint in its statement.

In that proof the failure at the least eligible $k$ supplies $\beta 2^k\le\eta/100$ and $p_{k+2}\le n^{1-10\beta 2^k}$. These are exactly the inequalities used to fit the shifts on the progressions. With $\theta'=c\log 2/(1-\eta)<1/2$, the counts there give $d_1\ll L^{\theta'}$ initial translates and $d\ll L^{2\theta'}$ total translates. Since

$$
\beta L\gg L^{3/4},\qquad \log(1/\beta)=O(M),\qquad \beta\le1/M,
$$

the weight losses are still $\exp(O(2^k M))$, $d_1 M=o(\beta L)$ and $d M=o(L)$. Thus the saving $\exp(-c_4\min(\beta L/d_1,L/d))$ there beats every fixed negative power of $L$, including the dilation cost $O(L)$. In the case with all odd factors below $n^{\eta/10}$ the proof uses the fixed long shifts only and $d\ll L^{\theta'}$. In both cases the variation factor $O(1+d n^{3\delta})\le n^{4\delta}$ still holds, with $\delta=o(1)$. The complete-period argument for $q\le n^{3\eta/10}$ is unchanged. The larger cutoff in §3 of that proof file was needed for the digit sum. We treat its range separately.

Define the scales

$$
\lambda=\delta/(100 M),\qquad y=n^\lambda,\qquad Z=n^{1-\delta},
 \qquad t_p=\log p/L,
$$

and for the rest of the proof restrict prime weights to $y<p\le Z$. Write

$$
z_p=\begin{cases}
       (-1)^{v_p(n!)} & t_p\ge a_0,\\
       0 & t_p<a_0 .
      \end{cases}
$$

One has $a_0/\lambda\le100\sqrt M N/D$. Thus the range without a parity estimate is short on the logarithmic scale, and can be empty. Let

$$
x_0=1-3\delta/2,\qquad b_0=\delta/4,\qquad
 J=(x_0-b_0,x_0+b_0],\qquad J'=(x_0-b_0/2,x_0].
$$

We need three estimates from [the argument of A5.13, §§3–4](2026-12-11-rough-cores.md). We recall that $\sum_{p\le x}\log p/p=\log x+O(1)$ and $\sum_{p\le x}1/p=\log\log x+O(1)$, as shown there.

**Prime terms near the top.** We have

$$
\sum_{t_p\in J'}(1+\chi(p)z_p)/p\sim b_0/2.                     \tag{H3}
$$

Indeed $J'$ lies in $[1-2\delta,1-\delta]$, where $v_p(n!)=\lfloor n/p\rfloor$. The dyadic argument of [A5.13, equation (16)](2026-12-11-rough-cores.md) and [the parity separation proof, §3](2026-12-11-positive-jumps.md) applies on each subinterval. Its convolution cutoff $n^{3\delta}$ leaves long variables at scales at least $n^{1-8\delta}\ge n^{1-\beta/10}$. For a fixed nonzero integer frequency $h$ the phase $hn/(2vx)$ with $vx$ in the prime band has variation $O_h(n^{2\delta})\le n^{3\delta}$. Thus (H2) applies with the phase included. In the untwisted estimate the gain before logarithms is $\gg_h n^\delta$, and in the bilinear estimate the squared sum per box at prime scale $P$ is $O_h(P^2 L^5 n^{-\delta/2})$. These savings beat every power of $L$ since $\delta L\gg L^{3/4}$. Continuous approximants to the square wave, first with fixed accuracy and then with accuracy tending to zero, give $o(P)$ uniformly for the sum of $\chi(p) z_p\log p$ on each subinterval. Partial summation costs $o(1/L)$ per dyadic piece in the reciprocal sum. There are $O(1+b_0 L)$ such pieces. The unsigned term is asymptotic to $b_0/2$ by the first Mertens estimate since $t_p=1+O(\delta)$ there and $b_0 L\to\infty$.

**Prime parity on the remaining range.** Uniformly for every interval $I\subseteq(y,Z]$ we have

$$
\left|\sum_{p\in I} z_p/p\right|\ll L^{-20}.                    \tag{H3a}
$$

Restrict to $t_p\ge a_0$ and use [A7.13, §5](2026-12-11-budgeted-digits.md) in the form of [A7.8, equation (1)](2026-12-11-growing-digits.md) at frequency $1/2$, with $C_{\rm dig}$ larger than its cutoff constant. The upper endpoint $Z$ is below $n/L^A$ for every fixed $A$ eventually. Replacing $v_p(n!)\log p/n$ by $(\log p)/p$ costs $O(n^{-\delta}+(a_0 L)n^{-a_0})$ by Legendre's formula and the prime number theorem, as in A5.13. Partial summation gives (H3a).

**Integers free of small prime divisors.** For every interval $K\subseteq[1-5\delta,1-\delta]$,

$$
\sum_{\substack{\log m/L\in K\cr p\mid m\ \Rightarrow\ p>y}}
                    \chi(m)/m\ll L^{-10}.                         \tag{H4}
$$

Use inclusion-exclusion as in A5.13. For divisors $d\le n^\delta$ of $\prod_{p\le y}p$, the inner sum of $\chi(k)/k$ over $dk$ in the indicated range costs $O(L^{-20})$ by (H2) with $A=22$ and phase zero, followed by partial summation on dyadic intervals. Every inner scale is at least $n^{1-6\delta}$ and the outer $1/d$ sum is $O(L)$. Larger divisors have total reciprocal weight

$$
\le e^{-\delta/\lambda}\prod_{p\le y}(1+p^{-1+1/\log y})
 \ll L^{-100}\log y ,
$$

since $p^{1/\log y}-1\ll\log p/\log y$ and $\delta/\lambda=100 M$. Their inner sums cost $O(L)$ each.

## 3. Positive and signed convolution products

For $y<p\le Z$ put

$$
b(p)=\max(0,\chi(p)+z_p),\qquad e(p)=b(p)-\chi(p)-z_p.
$$

Thus $0\le b(p)\le1+z_p$ and $e(p)\ge0$. Use $h_0=L^{-7/8}$ and, for any prime weight $r$, let $\nu_r$ put mass $r(p)/p$ uniformly on each $[t_p,t_p+h_0]$, summed over the indicated primes. Write $\ast$ for additive convolution. For a finite signed measure $\nu$ let

$$
\mathcal P(\nu)=\sum_{j\ge0}\nu^{\ast j}/j!,\qquad \nu^{\ast0}=\delta_0,
$$

where $\delta_0$ is unit point mass at zero. This series converges absolutely in total variation. Set

$$
B=\mathcal P(\nu_b),\qquad H=\mathcal P(\nu_{\chi+z}),\qquad
 E=\mathcal P(\nu_e).
$$

By the binomial theorem and $H=B\ast\mathcal P(-\nu_e)$ we have

$$
B=H\ast E,\qquad |H|\le B\ast E,                                       \tag{H5}
$$

where $|H|$ is the total variation measure.

### 3.1. The signed measure is small on intervals near the top

Uniformly for intervals $K\subseteq[1-5\delta,1-\delta]$ we have

$$
|H(K)|\ll L^{-1/3}.                                              \tag{H6}
$$

First take the product with unsmoothed prime masses $\chi(p)/p$ at $t_p$. Its value on $K$ equals the sum in (H4) up to $O(L/y)$. All eligible integers there are at most $Z$, coefficients agree on squarefree integers, and the sum of $1/m$ through $n$ over multiples of $p^2$ for some $p>y$ is $O(L/y)$.

Each term with $j$ prime factors moves to the right by at most $jh_0$ under smoothing, and only $j\le1/\lambda$ can contribute before or after this change. The original absolute coefficient at each integer $m$ is at most $1/m$ and is zero unless $m$ has no prime divisor through $y$. Thus only the intervals of width $h_0/\lambda$ at the two endpoints matter. These cost

$$
O\big(1/(\lambda L)+h_0/\lambda^2\big)=O(L^{-1/3})
$$

in total, using $1/\lambda\ll L^{1/4}\sqrt M N$. To see this, for $T=n^{1-O(\delta)}$ the eligible integers in $(T/2,T]$ number $O(T/\log y)$. For their small-prime exclusion indicator $g$, defined on all positive integers, the Euler product and Mertens give $\sum_{m\le T}g(m)/m\ll\log T/\log y$. Sum

$$
g(m)\log m=\sum_{p^j\mid m,\ p>y,\ j\ge1}(\log p) g(m/p^j)
$$

and use $\sum_{p^j\le X}\log p\ll X$ to obtain the count. Now sum over $O(1+Lh_0/\lambda)$ dyadic pieces.

Finally interpolate $\mathcal P(\nu_\chi+s\nu_z)$ from $s=0$ to 1. Its derivative in total variation is its convolution with $\nu_z$, by the absolutely convergent series on bounded $s$-intervals. Every interval has $\nu_z$ mass $O(L^{-20})$ in absolute value by averaging (H3a) over the displacement, and for $0\le s\le1$ the other factor has total variation at most $\exp(2\sum_{p\le Z}1/p)\ll L^2$. Integrating proves (H6).

### 3.2. The positive measure has bounded jump density

Write the measure of individual summands, called jumps below, as $\nu_b(dt)=w(t)dt/t$. It has support in $[\lambda,1]$ since $h_0=o(\delta)$, and

$$
0\le w(t)\le1+\epsilon,\qquad
 \epsilon=O(h_0/\lambda+1/(h_0 L))=o(1/M).
$$

Indeed $w(t)\le(t/h_0)\sum_{t-h_0\le t_p\le t}(1+z_p)/p$. The $z$ part is negligible by (H3a). The unsigned sum is at most $(h_0 L+O(1))/((t-h_0)L)$ by Mertens on the support. Hence $B(\mathbb R)\ll1/\lambda$ as $\epsilon\log(1/\lambda)=o(1)$.

We use the identity

$$
t\thinspace dB(t)=(w\ast B)(t)\thinspace dt.                                         \tag{H7}
$$

In each convolution term multiply by the sum of its jumps and mark one jump at a time. Its density times its value is $w$, and the $j$ equal contributions replace $1/j!$ by $1/(j-1)!$. Summation gives (H7).

### 3.3. Two sources of error

We argue by contradiction. Suppose

$$
I_n(\chi)\le L\delta T_0,\qquad T_0=\exp(-C \sqrt{M\log M})
$$

with $C>0$ to be fixed. Split $\nu_e=\nu_0+\nu_1$, putting into $\nu_0$ the terms with $t_p<a_0$ and all conductor-prime terms. The remaining terms have $e(p)=2$ exactly at the inert odd-valuation primes and zero elsewhere. For $i=0,1$ put

$$
E_i=\mathcal P(\nu_i),\quad \mu_i=\int d\nu_i,\quad \xi_i=\int t\thinspace d\nu_i(t).
$$

Then $E=E_0\ast E_1$, $E_i(\mathbb R)=e^{\mu_i}$ and $\int t\thinspace dE_i(t)=\xi_i e^{\mu_i}$ by marking one jump. We have

$$
\mu_0=O(N),\qquad \xi_0\ll\delta M^{O(1)},\qquad
 \xi_1\ll I_n(\chi)/L\le\delta T_0,\qquad
 \mu_1\le\xi_1/\lambda\ll M T_0.                                 \tag{U2}
$$

Indeed below $a_0$ each $e(p)$ is at most one. Mertens and $a_0/\lambda\le100\sqrt M N/D$ give mass $O(N)$ there, and displacement $h_0=o(a_0)$ leaves these jumps below $2a_0$. Conductor primes cost $O(LM/y)$ since $\omega(q)=O(LM)$, with $\omega$ counting distinct prime divisors. For $\nu_1$ use $h_0=o(\lambda)$ and $t_p=(\log p)/L$.

The small jumps also satisfy

$$
\int e^{s_0 t}dE_0(t)\le\exp(O(N M^{1/5})),\qquad s_0=N/(10a_0). \tag{H11}
$$

The logarithm of this moment is $\int e^{s_0 t}d\nu_0(t)$ by the exponential series. The part below the digit cutoff before displacement contributes $O(N e^{2s_0 a_0})$. The conductor terms contribute $O(e^{s_0} LM/y)=o(1)$ because $s_0=o(\lambda L)$.

The starting comparison now reads

$$
B(J)\gg\delta,\qquad \sup_{0\le u\le\delta}|H(J-u)|\ll L^{-1/3}. \tag{Q2}
$$

The first estimate retains only the one-jump terms from $J'$ in (H3). There $z_p=\pm1$ and $b(p)=1+\chi(p)z_p-e(p)$ by checking the two signs. Conductor primes cost $O(LM/y)$, and the other errors cost $O(\xi_1)$ since $t_p>1/2$ there. The displacement is $o(b_0)$, so these terms remain inside $J$. The second estimate is (H6) since $J-u\subseteq[1-5\delta,1-\delta]$.

By (H5) we can therefore write

$$
B(J)\le o(\delta)+\int_{v>\delta} B(J-v)\thinspace d(E\ast E)(v).             \tag{U3}
$$

Indeed in $B=H\ast E$ the shifts at most $\delta$ cost $O(L^{-1/3}e^{\mu_0+\mu_1})=o(\delta)$. For larger shifts bound $|H|$ by $B\ast E$ and enlarge the domain using nonnegativity. The next two sections control the integral by different estimates for translated intervals.

## 4. Small translations by moving quantiles

We first show that for $\delta\le v\le M\delta$,

$$
B(J-v)\le\exp\left(C_Q\sqrt{M\log(32v/\delta)}\right)(B(J)+\delta)    \tag{Q3}
$$

with an absolute constant $C_Q$ independent of fixed $D\ge1$. For this estimate we can work with any jump density as in §3.2. Put

$$
R=2v,\qquad \zeta=\delta/(32v),\qquad
 U=\log(1/\zeta),\qquad K=\sqrt{MU}.
$$

Thus $R\zeta=b_0/4$. Separate the jumps through $R$. Their exponential product has mass $O(R/\lambda)=O(M^2)$ by the density bound. For the jumps larger than $R$ partition into cells $[jR,(j+1)R)$, $1\le j\le\lfloor1/R\rfloor$. On the $j$-th cell put $t=jR+Rx$. Then the jump measure is $(2/j) f_j(x)dx$ for a function $0\le f_j\le1$ supported in $[0,1]$, by $w\le2$. Write $Q=\sum_{1\le j\le1/R} 2/j=O(M)$.

### 4.1. Moving one variable

For any such $f$ put $\Phi(x)=\int_{-\infty}^x f(t)dt$ and

$$
\sigma(x)=\min_{\zeta\le r\le1}
           (\Phi(x+r)-\Phi(x))/r .
$$

For each $a>0$, the $f$-mass of $\lbrace x\in[0,1]:\sigma(x)\le a\rbrace$ is at most $2a$. In fact from the remaining set choose an $x$ within $\varepsilon$ of its infimum and discard everything through $x+r$ using a witnessing $r$. Each discarded part has mass at most $\varepsilon+ar$, and the witnessing intervals have disjoint interiors in $[0,2]$. There are at most $2/\zeta$ of them. Let $\varepsilon\downarrow0$. The interval integral is continuous in the two endpoints, ensuring measurability and attainment. Consequently for every $s>0$,

$$
\int e^{-s\sigma(x)} f(x)dx\le 2/s                              \tag{Q4}
$$

by integrating $s e^{-sa}$ over $a\ge\sigma(x)$.

Assume $m_f=\int f>0$, since zero-mass cells contribute nothing. For $0<q<m_f$ define the left quantile

$$
G(q)=\inf\lbrace x\in[0,1]:\Phi(x)\ge q\rbrace.
$$

It is measurable and nondecreasing. Continuity gives $\Phi(G(q))=q$, and the set of $q$ with $G(q)\le x$ has length $\Phi(x)$ for every real $x$. Thus $G$ takes Lebesgue measure on $(0,m_f)$ to $f(x)dx$, and $\Phi$ takes the latter back to Lebesgue measure. In particular $G(\Phi(x))=x$ for $f(x)dx$-almost every $x$. This single full-measure set applies to all residuals below.

For $r\in(\zeta,1]$ and $0<\alpha\le1/2$, move such an $x$ to

$$
y=G\big((1-\alpha)\Phi(x)+\alpha\Phi(x+r)\big).
$$

The argument of $G$ lies in $(0,m_f)$. Leave $x$ unchanged on the null complement. The map is jointly measurable in $x,r$. Almost everywhere with respect to the input measure,

$$
x\le y\le x+r,\qquad y-x\ge\alpha r\sigma(x).
$$

For the first assertion use the left quantile and the inequalities between the cumulative masses. For the second use $\Phi(y)-\Phi(x)=\alpha(\Phi(x+r)-\Phi(x))$ and the fact that $\Phi$ is 1-Lipschitz.

The image of $f(x)dx$ under this map is at most $(1-\alpha)^{-1}f(y)dy$ as a measure. In the coordinate $q=\Phi(x)$ the map before applying $G$ is

$$
q\mapsto(1-\alpha)q+\alpha\Phi(G(q)+r).
$$

Its increases are at least $1-\alpha$ times the increases of $q$. The preimage of any interval therefore has length at most its length divided by $1-\alpha$. Interval covers extend this to Borel sets, and applying $G$ gives the stated bound. This proof includes densities vanishing on intervals.

### 4.2. Moving several variables

Take any fixed ordered tuple of $d\ge1$ cell choices in the exponential series, ignoring the outside coefficients $2/j$ temporarily. The input variables have product density from their respective $f_j$. For any desired increase $Rr_0$ with $0\le r_0\le1$, start at residual $r=r_0$ and use

$$
\alpha=\tfrac12\min(1,K/d).
$$

In order, while $r>\zeta$, move the next variable as in §4.1 with the present $r$ and then subtract $y_i-x_i$ from $r$. Once $r\le\zeta$ leave the remaining coordinates unchanged. The residual stays nonnegative. It ends at most $\zeta$ unless

$$
\sum_{i=1}^d \sigma_i(x_i)<U/\alpha.                             \tag{Q5}
$$

Indeed, if all steps are active each reduces the current residual by a fraction at least $\alpha\sigma_i(x_i)$. Use $1-t\le e^{-t}$ and $r_0\le1$.

The image of the whole product measure, and hence also of any restriction, is at most $(1-\alpha)^{-d}\le e^K$ times that same product measure. To check this integrate any nonnegative Borel test of the output variables starting with the last input coordinate. Given the earlier inputs its residual is fixed and its image satisfies the one-variable estimate. After using that estimate the last output is integrated against its original density, independently of the earlier inputs. Repeat backwards. This also covers the unchanged variables.

Set $s=K/U=\sqrt{M/U}$. The absolute mass of inputs satisfying (Q5) is at most

$$
\exp(sU/\alpha)(2/s)^d
 \le e^{2K}(2e^2/s)^d
$$

by (Q4), since $sU/\alpha=2\max(K,d)$. The same final bound covers the empty tuple as an exception. Restoring coefficients and factorials, the total exceptional mass is at most

$$
e^{2K}\exp(2e^2 Q/s)=\exp(O(K)).                                \tag{Q6}
$$

The jumps through $R$ remain unchanged. Integrating over their product costs $O(M^2)$ in exceptional mass, still giving $\exp(O(K))$, and does not change the image factor $e^K$ relative to $B$.

Thus in the series defining $B$ the sum of the jumps can be increased by any prescribed amount from 0 to $R$ to within $R\zeta=b_0/4$ from below, with the image and exceptional bounds just proved. The construction acts on ordered tuples of jumps. It requires no choice of a representation from the value of their sum.

### 4.3. Paying only the interval width on exceptions

Split $J$ into its left and right halves $J_-,J_+$. For each half consider

$$
\int w(x)\int\mathbf1_{J_\pm}(x+t+v)\thinspace dB(t)\thinspace dx
   =\int_{J_\pm-v} t\thinspace dB(t)
$$

by (H7). In the inner integral use the transport rule with desired increase $v+b_0/2$ for the left half, $v-b_0/2$ for the right half. Both are in $[0,R]$. For every nonexceptional contribution the moved sum $t'$ has $x+t'\in J$, since the allowed error is at most $b_0/4$. For each half the image bound charges these contributions to $e^K\int_J t\thinspace dB(t)\le e^K B(J)$. The exceptional mass costs only $O(b_0)$ per unit of mass, because $x+t+v\in J_\pm$ restricts $x$ to an interval of length $b_0$ and $w\le2$. The exceptional set is independent of $x$. Finally $M\delta\le10^{-5}$, so $t\ge1/2$ throughout $J-v$ eventually. This proves (Q3).

## 5. A translation in a long convolution

To handle the error from failed rows we need an estimate for shifts much larger than $M\delta$. We first prove a lemma on the real line.

### 5.1. Statement

For $d\ge1$ let $f_i$ be measurable functions supported in $[0,1]$ with $0\le f_i\le1$, and $F=f_1\ast\cdots\ast f_d$. Write $\tau_v$ for translation to the right by $v$. There is an absolute $C_1$ such that

$$
F=G+D_f,\qquad G,D_f\ge0,\qquad \tau_1 G\le e^{C_1d} F,\qquad
 \int D_f\le\left(\frac{C_1\log(d+1)}{d}\right)^d .                \tag{P1}
$$

This is an inequality of measures. We take Borel representatives for the input functions, extending by zero outside their intervals. For the bounded range $1\le d<d_0$ omitted in §5.4 take $G=0$, $D_f=F$, enlarging $C_1$ to at least $\max_{1\le d<d_0} d/\log(d+1)$ since $\int F\le1$.

For a tuple $x=(x_i)$ outside a set of small absolute product mass, we will have many choices of increments $u_i\ge0$ adding up to one for which all $f_i(x_i+u_i)$ are still available. Some increments can be zero. The key is to grow the set of attainable sums on each initial interval $[0,t]$, with control of the measure giving those sums.

### 5.2. A covering observation on the line

Suppose $S\subseteq[0,h]$ is compact, contains zero and has positive Lebesgue measure $s$. For every integer $m\ge1$ and $0<T\le ms$, at least $T$ in length of points of $[0,\max(T,h)]$ are sums of at most $2m$ members of $S\cup(-S)$. If $T\ge h$ every point of $[0,T]$ is such a sum.

To prove this put $H=\max S>0$. On the circle of circumference $H$ the $m$-fold sum of $S$ has measure at least $\min(ms,H)$. Here is an elementary proof of that circle fact. In the field of residues modulo a prime $p$, nonempty subsets $A,B$ satisfy

$$
|A+B|\ge\min(p,|A|+|B|-1).
$$

If $|A|+|B|>p$ every residue is represented by intersection. Otherwise set $a=|A|-1$, $b=|B|-1$. If $A+B$ were contained in a set $C$ of size $a+b$, the polynomial $\prod_{t\in C}(X+Y-t)$ would vanish on $A\times B$ while its $X^aY^b$ coefficient is $\binom{a+b}{a}\ne0$ in this field. For a polynomial $P$ of total degree at most $a+b$, that coefficient is

$$
\sum_{x\in A,y\in B}
 \frac{P(x,y)}
 {\prod_{x'\in A\setminus\lbrace x\rbrace}(x-x')\prod_{y'\in B\setminus\lbrace y\rbrace}(y-y')}.
$$

Indeed on monomials use univariate Lagrange interpolation in each variable. Unless the monomial is $X^aY^b$, one degree is strictly below its target and gives zero.

Partition the circle into $p$ equal half-open intervals. At least $ps/H$ intervals meet $S$ modulo $H$. By iterating the finite inequality the sum of their index sets modulo $p$ occupies at least $\min(p,mps/H-m+1)$ indices. Each corresponding whole interval lies within distance $(m+1)H/p$ of the actual $m$-fold sum. Take $p$ to infinity through primes, using compactness of the sum and continuity of measure on decreasing neighborhoods. This proves the circle bound.

If $ms<H$, representatives in $[0,H]$ of the resulting set give at least $ms$ in length. Each is a sum of $m$ elements of $S$ minus at most $m$ copies of $H\in S$. If $ms\ge H$, the compact sum covers the circle, so every $t\in[0,T]$ is represented by a sum of $m$ elements of $S$ plus an integer multiple of $H$. The multiple has absolute value at most $m$ since $t\le ms\le mH$ and the original sum lies in $[0,mH]$. This proves the observation.

Any such signed representation of $t\ge0$ can be ordered so the partial sums stay in $[0,\max(2h,t)]$. While negative terms remain, take a negative term whenever it fits without dropping below zero. Otherwise the partial sum is below $h$ and one can add a positive term, since the total is nonnegative. After exhausting the negative terms the partial sums increase to $t$.

### 5.3. Growth of sets of attainable sums

Use the absolute constants

$$
h=1/100,\qquad c_\ast=10^{-8}.
$$

Take a sufficiently large integer $k$ and put

$$
\sigma=4/(c_\ast k)\le1,\qquad \gamma=c_\ast\sigma=4/k,\qquad
 \rho=e^{-2k},\qquad \tau=c_\ast^2\sigma^2,\qquad
 j_\ast=\lceil 0.6/\gamma\rceil .
$$

Thus $2j_\ast\le k$ and $j_\ast\gamma\le0.7$ for all sufficiently large $k$.

Suppose $0\le g_i\le1$ are Borel functions on $[0,1]$ with

$$
\int_0^r g_i(u)du\ge\sigma r\qquad(\rho\le r\le1).               \tag{P2}
$$

Consider the measures

$$
W_i=\delta_0+w_i(u)du,\qquad
 w_i(u)=\mathbf1_{[\rho,1]}(u)g_i(u)/u .
$$

In products $W_1\ast\cdots\ast W_j=\delta_0+F_j(t)dt$ use the pointwise density given by expanding all nonempty subsets and taking ordinary convolution integrals. In particular $F_0=0$ and $F_j=F_{j-1}+w_j+F_{j-1}\ast w_j$. These auxiliary densities depend on the functions $g_i$ in (P2). The functions are bounded for fixed $k,j$ and measurable. For $1\le j\le j_\ast$ put

$$
A_j=\lbrace t\in[0,1]: F_j(t)\ge\tau^j\rbrace.
$$

We claim for every $0<x\le1$ that

$$
|A_j\cap[0,x]|\ge x\thinspace(j\gamma+\gamma\log x).                     \tag{P3}
$$

Proceed by induction. Put $b=j\gamma+\gamma\log x$. For $b\le0$ there is nothing to show. Otherwise $x>e^{-j}\ge e^{-k}$, so $\rho/x\le e^{-k}$, and $hx\ge\rho$. If $0<b\le\sigma/2$, the subset of $[\rho,x]$ where $g_j\ge\tau$ has length at least $\sigma x-\rho-\tau x\ge\sigma x/2$ by (P2). There $w_j\ge\tau\ge\tau^j$. This also proves the base case $j=1$.

Suppose now that $b>\sigma/2$ and (P3) fails. Rescale $[0,x]$ to $[0,1]$, writing

$$
A=\lbrace z\in[0,1]:xz\in A_{j-1}\rbrace,\qquad A'=\lbrace z\in[0,1]:xz\in A_j\rbrace,
 \qquad a=|A|.
$$

As $F_j\ge F_{j-1}$, $A\subseteq A'$. Induction and the assumed failure give

$$
\sigma/3\le b-\gamma\le a\le|A'|<b\le0.7,\qquad
 |A\cap[0,t]|\ge at-2\gamma\quad(0\le t\le1).                    \tag{P4}
$$

Indeed the lower bound for $t>0$ is $(b-\gamma)t+\gamma t\log t$, and $-t\log t\le1$. In particular $|A'\setminus A|\le\gamma$.

Define $W(t)=g_j(xt)\mathbf1_{xt\ge\rho}$ for $0\le t\le1$, extended by zero elsewhere. Then $m_0=\int_0^h W(t)dt\ge\sigma h-\rho/x\ge\sigma h/2$. For $z\in[0,1]\setminus A'$ we have

$$
(\mathbf1_A\ast W)(z)<\tau.
$$

In fact the integral term of $F_j(xz)$ is at least $\tau^{j-1}\int_0^z\mathbf1_A(z-t) W(t)dt$, since changing variable from $xt$ to $t$ in $w_j$ gives the extra factor $1/t\ge1$.

For $0\le t\le1$ put

$$
\Delta_+(t)=|\lbrace u\in[0,1-t]:u\in A,\ u+t\notin A\rbrace|,\qquad
 \Delta_-(t)=|\lbrace u\in[0,1-t]:u\notin A,\ u+t\in A\rbrace|.
$$

Then

$$
\int_0^h W(t)\Delta_+(t)dt\le\tau+\gamma m_0 .
$$

Indeed landing outside $A'$ costs at most $\tau$ by the convolution inequality and integration over $z$. Landing in $A'\setminus A$ costs at most $\gamma m_0$. Thus the set

$$
S=\lbrace t\in[0,h]:\Delta_+(t)\le3\gamma\rbrace
$$

has measure $s\ge m_0/2\ge\sigma h/4$, since $\tau/m_0\le\gamma/2$ and $W\le1$. It contains zero and is compact by continuity of translations of integrable functions in $L^1$, here also obtained by approximating the indicator by step functions. On $S$,

$$
\Delta_-(t)-\Delta_+(t)
  =a-|A\cap[0,t]|-|A\cap[0,1-t]|\le4\gamma,
$$

by (P4). Each step from $S\cup(-S)$ thus loses at most $7\gamma$ in measure from $A$ when both endpoints are in $[0,1]$.

By §5.2, if $t\in[0,1]$ is represented using at most $2m$ steps, then from any starting region in $[0,1-\max(2h,t)]$ at most $14m\gamma$ in measure of starting points in $A$ can end outside $A$. Order the steps as in §5.2 to keep the whole path in $[0,1]$. At the first exit from $A$, translate back by the preceding partial sum and use the bound for a single step. There are two cases.

* If $a\le1/5$, take $m=\lceil2a/s\rceil\le803a/\sigma$, using $a\ge\sigma/3$. By §5.2 at least $2a$ in length of shifts in $[0,\max(2a,h)]\subseteq[0,0.4]$ are representable. For each such shift the starting interval $[0,0.6]$ gives

$$
|A\cap(A-t)|\ge0.6a-2\gamma-14m\gamma\ge0.59a.
$$

This contradicts $\int_0^1 |A\cap(A-t)|dt=a^2/2$, obtained by counting ordered pairs in $A$ with the second point larger than the first.
* If $a>1/5$, take $m=\lceil1/s\rceil\le401/\sigma$. Every shift in $[0,1]$ is representable. For $t\ge2h$ the starting interval can be all of $[0,1-t]$, so $\Delta_+(t)\le14m\gamma$. Thus $\int_0^1\Delta_+(t)dt\le2h+14m\gamma<0.03$. But (P4) and the same ordered-pair integral give

$$
\int_0^1\Delta_+(t)dt
 =\int_0^1|A\cap[0,1-t]|dt-a^2/2
 \ge a(1-a)/2-2\gamma>0.07 .
$$

This proves (P3). Apply it to two disjoint groups of $j_\ast$ variables each, with $x=1$. Both sets of attainable sums at density at least $\tau^{j_\ast}$ have measure at least $0.6$ in $[0,1]$. Reflecting one about $1/2$ gives intersection of length at least $0.2$. Convolving the two densities and retaining atoms at zero in any remaining coordinates proves the pointwise bound

$$
F_k(1)\ge0.2\thinspace\tau^{2j_\ast}\ge\exp(-O(k\log k)).                   \tag{P5}
$$

Convolving groups gives the same subset expansion at the point 1 by Fubini and translations, using the specified representatives.

### 5.4. Using the increments on an ordered tuple

Return to $f_1,\ldots,f_d$ and take $d\ge d_0$ for a sufficiently large absolute $d_0$. Choose $k=\lceil d/\log d\rceil$ and the parameters of §5.3. Restrict to $x_i\in[0,1]$ in the covering argument. Call $x_i$ good when $g_i(u)=f_i(x_i+u)$ satisfies (P2). The $f_i(x_i)dx_i$-mass of bad coordinates is at most $2\sigma$ by the covering argument of §4.1. In detail the bad set consists of points with a witnessing right interval of length $r\in[\rho,1]$ of mass below $\sigma r$. Choose a remaining bad point within $\varepsilon$ of the infimum of the remaining bad set. The infimum need not be attained. Discard all points through the end of a witnessing interval for the chosen point and repeat. The intervals have disjoint interiors in $[0,2]$, so the lost mass is at most $2\sigma+2\varepsilon/\rho$. Send $\varepsilon$ to zero. The test for goodness is measurable by continuity of interval integrals.

Take $D_f$ to be the distribution of $\sum x_i$ under the product of $f_i(x_i)dx_i$ restricted to tuples with fewer than $k$ good coordinates. Its mass is at most

$$
2^d(2\sigma)^{d-k}\le(C_1\log(d+1)/d)^d.
$$

Indeed the remaining coordinates have individual mass at most one, $\sigma=4/(c_\ast k)$, and $k\log k=O(d)$. Let $G$ be the distribution from the other tuples.

For any nonnegative Borel function $\Psi$ we estimate the integral of $\Psi(1+\sum x_i)$ over the latter tuples. It suffices to sum over at most $2^d$ choices of $k$ designated good coordinates. For a fixed choice (P5) lets us insert the density $F_k(1)$ constructed from those coordinates, multiplying the upper bound by $\exp(O(k\log k))$. Expand it over the nonempty subsets $S$ of the $k$ coordinates, of size $j=|S|$. Each subset gives

$$
\int_{\substack{\sum_{i\in S}u_i=1\cr \rho\le u_i\le1}}
     \prod_{i\in S}\frac{f_i(x_i+u_i)}{u_i}\thinspace
     \prod_{i\in S\setminus\lbrace i_0\rbrace}du_i ,
$$

where $i_0\in S$ is any distinguished coordinate and $u_{i_0}$ is determined by the others. For $j=1$ the integral means evaluation at $u_{i_0}=1$. The integral is independent of the distinguished coordinate by the change of variables of determinant of absolute value one between these parametrizations.

Drop the goodness restrictions and integrate first in all the $x_i$ with the original product density. For fixed increments change $x_i$ to $y_i=x_i+u_i$ for $i\in S$, leaving other coordinates unchanged. The test becomes $\Psi(\sum y_i)$. For changed coordinates drop the original factors $f_i(x_i)\le1$, keeping the new factors $f_i(y_i)$. For unchanged coordinates the original factors are already $f_i(y_i)$. Extending the integrations to the line gives at most $\int\Psi\thinspace dF$ times the remaining integral of the factors $1/u_i$. The latter integral is bounded by

$$
j^2 (\log(1/\rho))^{j-1}=j^2(2k)^{j-1}.
$$

Indeed one of the $j$ coordinates is at least $1/j$. Sum over that choice, use it for $i_0$ and bound its reciprocal by $j$, integrating each other reciprocal independently from $\rho$ to 1. This includes the case $j=1$. Sum over $S$ and the designated coordinates. All costs together are at most $\exp(O(d+k\log k))=\exp(O(d))$, proving (P1).

## 6. Large translations and the inert mass estimate

### 6.1. Applying the convolution lemma

For $v\ge0$ put $A_v=\exp(\nu_b([0,v]))$, $A_\ast=A_\delta$. For $\delta\le v\le1$ the density bound gives

$$
A_v\ll A_\ast v/\delta,\qquad A_\ast\ll\delta/\lambda\ll M,
$$

since $\epsilon\log(1/\lambda)=o(1)$. Write $B=\delta_0+f(x)dx$. Then (H7) yields $xf(x)=(w\ast B)(x)\ll A_x$ almost everywhere, because $B([0,x])\le A_x$ and $0\le w\le2$. Thus $f(x)\ll A_\ast/\delta$ on $[\delta,1]$ almost everywhere. Every interval of length at most $\delta$ below 1 has mass $O(A_\ast)$, including those meeting zero.

We claim that for every $v\ge\delta$,

$$
B(J-v)\ll e^{C_P\sqrt{M\log M}}\big(B(J)+A_\ast v\big)              \tag{P6}
$$

for an absolute $C_P$. For $v\ge1/4$ this follows from the uniform interval estimate, since $A_\ast\le4A_\ast v$. For $\delta\le v<1/4$ split off the jumps through $v$, whose exponential product has mass $A_v$. Partition the remaining jumps into cells $[jv,(j+1)v)$, $1\le j\le1/v$. As in §4 the jump measure under $t=jv+vx$ is $(2/j) f_j(x)dx$ with $0\le f_j\le1$, supported in $[0,1]$. Put $Q=\sum_{j\le1/v}2/j\ll M$.

Put $K_0=\sqrt{M\log M}$, $r=\lceil K_0\rceil$ and take $C_2$ a sufficiently large absolute constant. For each ordered tuple of $1\le d\le C_2 M$ cell choices divide the $d$ variables into groups of sizes from $r$ to $2r$ if $d\ge r$. This is possible by adjoining the final remainder to the last full group. If $d<r$ take one group.

Apply (P1) to each group and write the convolution as a sum according to the first group using $G$ instead of $D_f$, leaving later groups unchanged. Translate such a term by one by translating this first $G$ factor only. As each earlier $D_f$ is bounded by its full group measure, the translated term is bounded by $e^{2 C_1 r}$ times the original full convolution. There are at most $C_2 M$ such terms. In the original units the shift is $v$. Only the convolution using $D_f$ in every group is exceptional.

After restoring the coefficients and factorials, the exceptional mass from $d\ge r$ up to $C_2 M$ is bounded by

$$
\sum_{d\ge r}\frac{Q^d}{d!}
   \left(\frac{C_1\log(2r+1)}r\right)^d
 \le\exp(O(M\log(2r+1)/r))\le\exp(O(K_0)),
$$

since $Q\ll M$. For $1\le d<r$ the bound is

$$
\sum_{1\le d<r}\left(\frac{e C_1 Q\log(r+1)}{d^2}\right)^d
 \le\exp(O(K_0)).
$$

Indeed $d\log(X/d^2)\le 2\sqrt X/e$ for $X>0$. Charge the empty tuple and $d>C_2 M$ entirely as exceptional, with the latter mass bounded by $\exp(-C_2 M+\exp(1)Q)=o(1)$. Restoring the small jumps yields a positive exceptional measure $D_v$ such that

$$
\tau_v B\le \exp(C_P K_0) B+D_v,\qquad
 D_v(\mathbb R)\le A_v\exp(C_P K_0)
$$

after choosing $C_P$ large enough. Convolve with $w$ and integrate on $J$. By (H7) the left side becomes $\int_{J-v}t\thinspace dB(t)\ge B(J-v)/2$, since $v\le1/4$. The first term on the right costs at most $e^{C_P K_0}B(J)$, and the second costs $O(\delta A_v e^{C_P K_0})$ by $w\le2$. This proves (P6).

### 6.2. Removing the two errors

In (U3) first take the contribution with measure $E_0\ast E_0$. For $v>M\delta$ use the trivial $B(\mathbb R)\ll1/\lambda$ and (H11). This part is $o(\delta)$ since

$$
s_0 M\delta\ge(D/10)M^{3/2},\qquad
 \int e^{s_0 v}d(E_0\ast E_0)(v)\le\exp(O(N M^{1/5})).
$$

For $\delta<v\le M\delta$ put $r=v/\delta\ge1$. By (Q3) and $\sqrt{\log(32r)}\le3r$, the remaining contribution is at most

$$
(B(J)+\delta)\exp\left(-(D/10-3C_Q)\sqrt M+O(N M^{1/5})\right).
$$

Indeed $s_0 v\ge(D/10)\sqrt M\thinspace r$ and we can insert the same exponential moment. Fix $D>10(3C_Q+1)$, making this $o(B(J)+\delta)$.

The remaining measure in (U3) is

$$
R_1=E_0\ast E_0\ast(E_1\ast E_1-\delta_0).
$$

It is positive with

$$
\begin{aligned}
 \int dR_1&=e^{2\mu_0}(e^{2\mu_1}-1)\ll M^{O(1)} T_0,\\
 \int v\thinspace dR_1(v)&=2\xi_0\int dR_1+2\xi_1 e^{2\mu_0+2\mu_1}
                 \ll \delta M^{O(1)} T_0
 \end{aligned}
$$

by (U2) and the mass and first moment identities in §3.3. Apply (P6), using $A_\ast\ll M$. This part is $o(B(J)+\delta)$ for any fixed $C>C_P+1$, since $M^{O(1)}e^{-(C-C_P)\sqrt{M\log M}}=o(1)$. The constants $C_Q,C_P$ came from the universal density bound and $\log(1/\delta)\le M$ eventually, so the choices of $D,C$ are absolute. We conclude that $B(J)\le o(B(J)+\delta)$, contradicting (Q2). This proves (U1).

## 7. Arithmetic consequences

### 7.1. A uniform bound in terms of the conductor

If (H1) holds then even omitting the largest prime gives

$$
\log_n q\ge K_\beta+1-20\beta 2^{K_\beta}
 \ge K_\beta+1-\eta/5.                                          \tag{U4}
$$

Here we have summed the geometric losses $10\beta 2^k$. For $T=\log_n q$, suppose

$$
T\le\log_2(\eta/(200\beta_\ast)),\qquad
 \beta=\min\lbrace1/M,(\eta/200)2^{-T}\rbrace.
$$

Then $\beta\ge\beta_\ast$ eventually and $\log_2(\eta/(100\beta))\ge T+1$. Thus (U4) is impossible and (U1) gives

$$
I_n(\chi)\gg_{\eta} L\min\lbrace1/M,2^{-T}\rbrace\exp(-C \sqrt{M\log M}).         \tag{U5}
$$

For absolute constants in this assertion one can fix once and for all $1/(4\log 2)<c<1/(2\log 2)$ and any admissible $\eta$, since $\log_2(\eta/(200\beta_\ast))=P_\ast(n)+O(1)$. Then (U5) holds for every nonprincipal primitive quadratic character with prime factors through $n$ and $T\le P_\ast(n)-C_0$ for some absolute $C_0$. For every fixed $0<c'<1/(4\log 2)$ the range $T\le c'M$ is eventually included. Since $L^{-c'\log 2}\le1/M$ eventually, this proves (S1).

### 7.2. The two sides of a split

For the row hypotheses in §1 use the primitive quadratic characters associated with the signed squareclasses $-\operatorname{sf}(a)$ and $\operatorname{sf}(b)$, the latter only when $\operatorname{sf}(b)>1$. As in [A5.19, §6](2026-12-11-two-stage-cores.md) and [A5.22, §4](2026-12-11-adaptive-cores.md), these are nonprincipal of conductor at most $4d$, with exactly the odd prime divisors of $d$. At odd primes their values are the Legendre symbols of the signed squarefree representatives. For each odd prime of odd factorial valuation precisely one side contains that prime to odd exponent, so the corresponding signed character vanishes there. The other character, when used, is one by the row condition. Thus $I_n=0$ for both relevant characters.

Fix $0<c'<1/(2\log 2)$ and take any admissible $c>c'$ and $\eta$. If $d\le n^{c'M}$ then $4d\le n^{cM}$ eventually. All prime factors are through $n$, hence (U1) forces (H1) at $\beta_\ast$. More explicitly, for any real $10\beta_\ast\le t\le\eta/10$, at least

$$
2+\left\lfloor\log_2\negthinspace\left(\frac{t}{10\beta_\ast}\right)\right\rfloor
$$

of the odd primes dividing $d$ exceed $n^{1-t}$. Take $k=\lfloor\log_2(t/(10\beta_\ast))\rfloor$ in (H1). In particular for each fixed $0<\varepsilon<1/4$, taking $t=L^{-\varepsilon/2}$ gives at least $\lfloor(1/4-\varepsilon)\log_2 L\rfloor$ primes above $n^{1-L^{-\varepsilon/2}}$ eventually.

For the absolute bound (Q1) choose fresh fixed numbers

$$
1/(4\log 2)<c'<c<1/(2\log 2),\qquad 0<\eta<\min(1/100,1-2c\log 2).
$$

If $d>n^{c'M}$ the size bound follows directly. Otherwise apply (H1) and sum over the odd prime factors of $d$ as in (U4). The result is

$$
\log_n d\ge K_{\beta_\ast}+1-\eta/5
 \ge \log_2(1/\beta_\ast)-O(1)=P_\ast(n)-O(1).
$$

This proves (Q1), also for the odd part of $d$.

### 7.3. Distances and ramified products

Write $F=n!=D_F s^2$ with $D_F$ squarefree. Then $D_F=\operatorname{sf}(n!/4)$ for $n\ge4$. For distinct upper squarefree parts $k,l$ arising in splits that pass the odd-valuation rows, [A5.15](2026-12-11-row-distance.md) shows that $d_1=\operatorname{sf}(kl)>1$ is also such an upper part, with lower part $d_2=D_F/d_1$. Thus both $d_1$ and $d_2$ satisfy (Q1) and the individual profile and support bounds of §7.2 whenever the corresponding size hypothesis holds. Their prime supports are the symmetric difference of the original supports and its complement in the support of $D_F$.

When $D_F>1$ let $T_F$ be the trace of the generator greater than one of the totally positive units in the maximal order of $\mathbb Q(\sqrt{D_F})$. Put $C_\pm=\operatorname{sf}(T_F\pm2)$. The proof of [A6.92](2026-12-11-ramified-growth.md) gives nonprincipal primitive quadratic characters for $C_+$ and $-C_-$ with zero inert mass. Indeed $C_+>1$, their odd prime supports partition the odd primes of $D_F$, and each of the two opposite trace factors gives the required symbol at the primes of the other. The same conductor argument therefore gives (Q1) and the individual profile and support conclusions for $C_+,C_-$. These assertions hold without assuming that $F+1$ is a square.

In all applications one can state the final conclusions for the odd parts alone, even with the size hypothesis imposed only on an odd part. In this case $q\le8d_{\rm odd}$ still fits the margin $c-c'$. Use the original signed squareclass when forming the character, since discarding a factor of two can change its values at odd primes.

## 8. A limitation of the small-translation estimate

Take $\beta=\beta_\ast$ and keep $\delta,\lambda,x_0,b_0,J$ as above. Thus $\log(1/\delta)=M/4+o(M)$. For general nonnegative jump densities the $\sqrt M$ in the exponent of (Q3) at $v\asymp\delta$ cannot be replaced by $o(\sqrt M)$. We give an example with $w=1$ throughout the top band $[1-2\delta,1-\delta]$. This concerns the positive translation estimate alone. It uses no signed product or character.

Set $v=16\delta$, $P=4v$, $a=1/(100\sqrt M)$ and $k=\lfloor\sqrt M\rfloor$. Define $w=1$ on the union of the following three sets and zero elsewhere.

1. For $P\le t\le M^{-2}$ take the points with $t\bmod P\in[0,aP]$.
2. For $3/4\le t\le1-8\delta$ take points at distance at most $P/50$ from $x_0-v$ modulo $P$.
3. Take $[1-2\delta,1-\delta]$.

Write $B=\mathcal P(w(t)dt/t)$. Call jumps in the first set small and the others large. The small-jump measure has mass

$$
m=a\log(M^{-2}/P)+O(a)=(1/400+o(1))\sqrt M,
$$

by summing $\log(1+a/j)=a/j+O(a^2/j^2)$ over full periods. Thus the product of the small jumps has total mass $e^m$. Its terms with more than $k$ jumps have mass $\le\exp(-k+\exp(1)m)=o(1)$ by weighting each term of order $j$ by $\exp(j-k)$. A sum $s$ of at most $k$ small jumps satisfies $0\le s\le M^{-3/2}$ and has residue in $[0,P/100]$ modulo $P$. If nonempty it is at least $P$.

For each such $s$, the interval $J-v-s$ lies in the second set for large $n$, since $P/100+b_0<P/50$. A single large jump there contributes $\gg\delta$. Factoring the two exponential products thus gives

$$
B(J-v)\gg\delta(e^m-o(1)).
$$

For $B(J)$ two large jumps are impossible and no large jump would require at least $M^2/2$ small jumps, costing at most $\exp(-M^2/2+\exp(1)m)=o(\delta)$. With one large jump its integral costs $O(\delta)$ uniformly in $s$, accounting for the empty small sum and the tail with more than $k$ small jumps. For one through $k$ small jumps, a jump in the top band plus $s$ exceeds $x_0+b_0$, and one in the second set plus $s$ has distance at least $v-P/50-P/100>b_0$ from $x_0$ modulo $P$. Thus $B(J)\ll\delta$. Since $v\le M\delta$ eventually, this proves the claimed obstruction. It does not show that the loss in (Q1) or (U1) is necessary.

## 9. Inputs and scope

The estimates use the proofs of [A5.20](2026-12-11-adaptive-cores.md) and [A5.13](2026-12-11-rough-cores.md) with the parameter checks in §2, and the digit estimate of [A7.13](2026-12-11-budgeted-digits.md). For primitive characters and the applications see [A5.19](2026-12-11-two-stage-cores.md), [A5.15](2026-12-11-row-distance.md) and [A6.92](2026-12-11-ramified-growth.md). The proofs of the two translation estimates include the elementary sumset argument in §5.2.

The cited arguments record their analytic inputs. The following references identify the primary estimates used through those proofs.

* H. L. Montgomery and R. C. Vaughan (2006), *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, [§9.3, Theorem 9.13 and proof, pp. 295–297](https://doi.org/10.1017/CBO9780511618314), for primitive quadratic characters.
* M.-C. Chang (2014), [*Short character sums for composite moduli*](https://doi.org/10.1007/s11854-014-0012-y), J. Anal. Math. 123, [§1, pp. 6–7, Weil's theorem](https://arxiv.org/pdf/1201.0299#page=6), for the complete character sum estimate used in A5.20. The prime number theorem is stated in [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).
* J. W. Sander (1992), [*Prime power divisors of binomial coefficients*](https://doi.org/10.1515/crll.1992.430.1), J. reine angew. Math. 430, 1–20, Lemma 1, pp. 2–3, and Theorem 2, p. 13. See also Y.-F. S. Pétermann (1998), [*On an estimate of Walfisz and Saltykov for an error term related to the Euler function*](https://doi.org/10.5802/jtnb.225), J. Théor. Nombres Bordeaux 10, 203–236, Lemma C, p. 209, for the uniform derivative test in the digit arguments.

None of these conclusions uses abc or an announcement hypothesis. The character estimate still needs a failure of (H1). A conductor built from about $\tfrac14\log_2 L$ primes all above $n/2$ can satisfy the profile at $\beta_\ast$ without a larger leading coefficient. This describes the room left by the argument and supplies no character passing the rows. No numerical onset has been evaluated.
