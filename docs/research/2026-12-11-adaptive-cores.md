# Large conductor primes forced by the odd-valuation rows

The argument uses the [sharpened digit bound](2026-12-11-budgeted-digits.md) or the earlier A7.8 cutoff. Both versions are unconditional. The logarithm is natural except for $\log_2 x=(\log x)/\log 2$.

## 1. Statement

Let $L=\log n$, $M=\log L$ and $N=\log M$. Fix

$$
0<c<1/(2\log 2),\qquad
 0<\eta<\min(1/100,1-2c\log 2),\qquad \rho=\eta/10.
$$

For each nonprincipal primitive quadratic Dirichlet character $\chi$ of conductor $q\le n^{cM}$ with all prime factors through $n$, put

$$
I_n(\chi)=\sum_{\substack{p\le n,\ p\text{ odd}\\
                   v_p(n!)\text{ odd},\ \chi(p)=-1}}\frac{\log p}{p}.
$$

List the odd prime divisors of $q$ as $p_1>p_2>\cdots$, padding with ones. Take $g=N^{1/4}$, as in [A7.8](2026-12-11-growing-digits.md), or $g=1$ by A7.12–13 with cutoff $\exp(C L^{3/4})$. Choose a sufficiently large absolute $C_0$ and take

$$
C_0 L^{-1/4}\frac{Mg}{N}\le\beta\le1/M.
$$

**Conductor profile.** For all sufficiently large $n$, if even one integer $k\ge0$ satisfies

$$
2^k\beta\le\eta/100,\qquad
 p_{k+2}\le n^{1-10\beta 2^k},                                    \tag{1}
$$

then uniformly

$$
I_n(\chi)\gg_{c,\eta} L(\beta N/M)^2.                             \tag{2}
$$

Here is the arithmetic content. Let $ab=n!/4$ be a positive coprime split with $(b/p)=1$ for odd $p\mid a$ of odd factorial valuation and $(-a/p)=1$ for such $p\mid b$. This includes every Brown pair $b=a+1$. Each $d=\operatorname{sf}(a)$ and each $d=\operatorname{sf}(b)>1$ satisfies

$$
\log_n d\ge
 \frac{M}{4\log 2}-\log_2 M+\log_2(N/g)-O(1).                    \tag{3}
$$

For $g=N^{1/4}$ the third term is $(3/4)\log_2 N$. For $g=1$ it is $\log_2 N$. This sharpens the fixed $c'$ statement of A5.19 for every $c'<1/(4\log 2)$ without increasing its leading coefficient.

There is also a restriction beyond that coefficient. For *any* fixed $c'<1/(2\log 2)$, if $d\le n^{c'M}$ then its odd prime factors obey

$$
p_{k+2}>n^{1-10\beta_0 2^k}\quad(0\le k\le K),\qquad
 \beta_0=C_0 L^{-1/4} Mg/N,\qquad K=\lfloor\log_2(\eta/(100\beta_0))\rfloor,    \tag{4}
$$

where $c$ may be any fixed number between $\max(0,c')$ and $1/(2\log 2)$ and $\eta$ is chosen as above. In particular for each fixed $0<\varepsilon<1/4$, at least $\lfloor(1/4-\varepsilon)\log_2 L\rfloor$ of its primes exceed $n^{1-L^{-\varepsilon/2}}$ eventually. Thus sparse support near the top forces a larger leading coefficient. There is no numerical onset and no claim against the square upper case.

The proof refines [the A5.17–19 argument](2026-12-11-two-stage-cores.md) in three places. The available interval length after expanding the dilation weights depends on the number of large factors actually removed. The short shifts and long shifts have different costs for collisions. In the rough sieve one can tilt by a growing multiple of $1/\log y$.

## 2. A twisted interval estimate

Let $\gamma=\beta/10$, $\delta=\beta/10^5$. Under (1), for each fixed $A>0$, whenever $n^{1-\gamma}\le X\le4n$, $I\subseteq[1,X]$ is an interval and $f$ is real continuously differentiable on $I$ with $\int_I|f'|\le n^{3\delta}$, we prove

$$
\left|\sum_{x\in I}\chi(x)\mathrm e(f(x))\right|
 \ll_{c,\eta,A} X L^{-A},\qquad \mathrm e(u)=\exp(2\pi i u).       \tag{5}
$$

The odd conductor part is squarefree with Legendre components and the dyadic part divides eight. If $q\le n^{3\rho}$, zero mean on complete periods and partial summation give $O(q(1+n^{3\delta}))$, sufficient. Put

$$
\theta'=c\log 2/(1-\eta)<1/2,\qquad
 H_1=\lfloor n^{\beta/2}\rfloor,\quad H_2=\lfloor n^{\eta/4}\rfloor.
$$

In the following all moduli in one factorization are pairwise coprime, keeping each prime power intact.

We use the elementary differencing inequality of A5.17. On an interval of at most $T+1$ integers let $a$ be periodic modulo $Q$ with $|a|\le1$ and let $|b|\le R$, extended by zero off the interval. If $HQ\le T$, then

$$
\left|T^{-1}\sum_u a(u)b(u)\right|^2
 \ll R^2/H+H^{-1}\sum_{h=1}^H T^{-1}
                  \left|\sum_u b(u+hQ)\overline{b(u)}\right|.    \tag{6}
$$

Indeed average the sum after translating $b$ by $jQ$, $1\le j\le H$. Cauchy–Schwarz on the union of the translated intervals costs $O(T)$, and each shift difference occurs at most $H$ times. At each step $a$ is the product of all translates of the component to be removed. By Cauchy–Schwarz the same recurrence applies to averages of normalized absolute sums over earlier shifts and any fixed probability distribution on other parameters. A weight at most one depending only on those earlier parameters can be retained in both averages.

For use below, if $U_{j-1}^2\le C(D+U_j)$ with $0\le D\le1$ and absolute $C\ge1$, iteration over $r$ steps gives
$U_0\le2C\max(D,U_r)^{1/2^r}$. Bound the sum by twice its larger term and use $\sum_{i\ge1}2^{-i}=1$.

### 2.1. A prime of size at least $n^\rho$

Reserve the largest odd prime $p_1=p$ as the last modulus, assuming $p\ge n^\rho$. Choose the least $k$ satisfying (1). For $1\le i\le k$, minimality gives $p_{i+1}>n^{1-10\beta 2^{i-1}}>n^{1-\eta}$. Remove these $k$ primes first. The remaining factors with size $>n^{1-\eta}$ will be removed next, say $r$ such factors. By (1) each of these is at most $n^{1-10\beta 2^k}$. Combine the other prime powers into $s$ factors $\le n^{1-\eta}$ by merging any pair whose product fits until no pair does. Denote the moduli in this order by $q_i$, $1\le i\le k+r+s$, and put

$$
d_0=2^k,\qquad d_1=2^{k+r},\qquad d=2^{k+r+s}.
$$

Then

$$
d_1\ll L^{\theta'},\qquad d\ll L^{2\theta'},\qquad
 d_1 M=o(\beta L),\qquad d M=o(L).                              \tag{7}
$$

Indeed the first $k+r$ factors all exceed $n^{1-\eta}$, and the final packing leaves at most one factor at most $n^{(1-\eta)/2}$. Thus $k+r\le cM/(1-\eta)$ and $k+r+s\le1+2cM/(1-\eta)$. The last two assertions follow from $\beta L\gg L^{3/4}$ and $\theta'<1/2$.

Set $B=\lfloor n^\beta\rfloor$, let $\mathcal B$ be the primes $B<b\le2B$ with $b\nmid q$ and put $Y=2BX$. The prime number theorem and $\omega(q)=O(LM)$ give $|\mathcal B|\gg B/\log B$. By complete multiplicativity

$$
|\mathcal B|\sum_{x\in I}\chi(x)\mathrm e(f(x))
 =\sum_{1\le y\le Y}\chi(y)W(y),\qquad
 W(y)=\sum_{\substack{b\in\mathcal B,\ b\mid y\cr y/b\in I}}
             \chi(b)\mathrm e(f(y/b)).
$$

The weight is bounded by $\log Y/\log B\ll1/\beta$. Apply (6) $k$ times with $T=Y$ and $H=H_1$. Each $H_1q_i\le Y$ and the squared weight after any of these steps is $\exp(O(d_0 M))$. At that point the $d_0$ translated weights have arguments $y+u_\epsilon$ with $u_\epsilon=\sum_{i\le k}\epsilon_i h_i q_i$, $\epsilon_i\in\lbrace0,1\rbrace$.

Expand just these $d_0$ weights. For each prime tuple $(b_\epsilon)\in\mathcal B^{d_0}$ the congruences $y\equiv-u_\epsilon\pmod{b_\epsilon}$ select at most one progression $y=a+w z$, where $w=\operatorname{lcm} _ \epsilon b_\epsilon$ is coprime to $q$. Its surviving $z$ interval has length at most $T=Y/w$ up to rounding. Put empty or incompatible sums equal to zero. We have

$$
w\le(2B)^{d_0}\le n^{2\beta d_0},\qquad
 T\ge n^{1-2\beta d_0},\qquad
 W_\ast:=\max\left(1,\sum_{\rm tuples}1/w\right)\le\exp(O(d_0 M)).
$$

For the last bound there are at most $d_0^{d_0}$ tuples for a fixed $w$, then use the harmonic sum through $(2B)^{d_0}$. Take each tuple with mass $1/(wW_\ast)$ independently of the shifts, assigning any missing probability to zero. By the triangle inequality the average normalized absolute sum just before expansion is at most $W_\ast$ times the new average, since $T/Y=1/w$.

In $z$ apply (6) first $r$ times with $H_1$, then $s$ times with $H_2$. The new weight is a phase of modulus one. For the middle factors $H_1 q_i\le n^{1-10\beta d_0+\beta/2}\le T$. For the final factors $H_2q_i\le n^{1-3\eta/4}\le T$ by (1). After all differences the surviving character is $\chi_p(G(z))$, with

$$
G(z)=\prod_{\epsilon\in\lbrace0,1\rbrace^{k+r+s}} (a+wz+v_\epsilon),
 \qquad v_\epsilon=\sum_{i\le k}\epsilon_i h_i q_i+
                     w\sum_{i>k}\epsilon_i h_i q_i .
$$

Here $h_i$ ranges from 1 through its corresponding $H_1$ or $H_2$. On the interval intersection the phase is a signed sum of $d$ translates and affine rescalings of the original $f$, each evaluated within $I$, so its total variation is at most $d n^{3\delta}$.

For each fixed tuple, discard at the end of the middle steps the shifts for which two of the $d_1$ initial translates coincide modulo $p$ (last $s$ bits zero). The fraction is at most $d_1^2(1/p+1/H_1)$ since any collision has a unit coefficient in some differing coordinate. This bound uses all shifts even for an inconsistent tuple. Their cost in the normalized average *at that point* is $O(d_1^2(1/p+1/H_1))$ by the trivial estimate with the phase retained. Apply the last $s$ steps of (6) to the remaining averages only, with the indicator of surviving initial shifts retained. Any further collision now has a differing coordinate among the last $s$, so its conditional fraction given the initial shifts and tuple is at most $d^2(1/p+1/H_2)$.

On collision-free shifts $G$ has $d$ distinct roots modulo $p$. Weil's estimate gives $d\sqrt p$ on a complete period. On a remainder interval of length at most $p$ the bound is $O((1+d)p^{3/4})$. For this, average the remainder over shifts $1,\ldots,R$, $R=\lfloor\sqrt p\rfloor$, at a cost at most $2R$. After Cauchy–Schwarz extend the square to one full period. For nonzero shift differences $h$ the polynomial $G(z)G(z+h)$ has a simple root, since the nonempty set of $d<p$ roots cannot be translation invariant. The averaged sum is therefore at most

$$
\frac{\sqrt p}{R}\left(Rp+2dR^2\sqrt p\right)^{1/2}
$$

in absolute value. Partial summation costs $O(1+d n^{3\delta})\le n^{4\delta}$, as these estimates hold for every subinterval with the original upper length $T$. Including the final collisions, the last normalized average with its indicator is

$$
\ll d^2(1/p+1/H_2)+n^{4\delta}\left(d/\sqrt p+(1+d)p^{3/4}/T\right)
 \le n^{-c_2}
$$

for some fixed $c_2>0$ depending on $\eta$, since $p\ge n^\rho$, $p\le n$, $T\ge n^{1-\eta/50}$ and $\delta\to0$.

Undo the $s$ final steps using (6), add the discarded initial shifts, then undo the $r$ middle steps. The resulting average just after expanding the weights is

$$
\ll \exp\left(-c_3\min(\beta L/2^r,L/2^{r+s})\right)
$$

for some $c_3>0$. Indeed the long-shift diagonal $1/H_2$ is exponentially small in $L$, and both the short-shift diagonal and discarded fraction are exponentially small in $\beta L$. By (7) multiplying by $W_\ast$ still preserves this bound with $c_3$ reduced. Undo the first $k$ steps, whose diagonal is at most $\exp(O(d_0M))/H_1$. The original normalized sum is at most

$$
O\left(\exp(-c_4\min(\beta L/d_1,L/d))\right).
$$

Empty groups require no recurrence. This saves every fixed power of $L$ by (7), even after the dilation normalization $Y/|\mathcal B|\ll X L$. This proves (5) in the prime case.

### 2.2. All odd prime factors below $n^\rho$

No dilation is needed. Fix $2\theta'<a<1$, discard the prime powers through $L^a$ when choosing a final modulus, and multiply the larger odd primes until the product $q_0$ first reaches $n^\rho$. There are enough since the discarded part has log size $O(L^a)=o(L)$ and $q>n^{3\rho}$. Then $q_0\le n^{2\rho}\le H_2$. Include the discarded powers in the remaining factors. Pack all remaining prime powers successively into factors of size at most $n^{1-\eta/2}$, starting the next one just before this cap would be exceeded. Each completed factor except possibly the last has size at least $n^{1-\eta/2-\rho}>n^{1-\eta}$. Thus there are $s\le 1+cM/(1-\eta)$ factors and $d=2^s\ll L^{\theta'}$. Each permits (6) with $H_2$ on the original length $X$ since $H_2 n^{1-\eta/2}\le X$ eventually.

After the $s$ differences, the polynomial has roots given by negatives of the $d$ subset sums of $h_i q_i$. For a uniform shift vector modulo each $p\mid q_0$ the collision probability is at most $d^2/p$. For the actual independent shifts through $H_2$ any vector modulo $q_0$ has probability at most $d/q_0^s$. The Chinese remainder theorem and Weil on the prime components thus bound the expected absolute complete sum divided by $q_0$ by

$$
d\prod_{p\mid q_0}(d/\sqrt p+d^2/p)\le d q_0^{-c_5}
$$

for a constant $c_5>0$, since $p>L^a$ and $\theta'/a<1/2$. Add $q_0/X$ for the incomplete period and multiply by $n^{4\delta}$ for the phase as before. The result is $\le n^{-c_6}$ eventually for some $c_6>0$. Undoing the differences gives $O(\exp(-c_7L/d))$, proving (5).

## 3. From character sums to inert primes

Apply [A5.13, §§3–5](2026-12-11-rough-cores.md) with

$$
\lambda=\delta N/(100M),\qquad y=n^\lambda,\qquad
 Z=n^{1-\delta},\qquad \mathcal I=(n^{1-2\delta},Z],\qquad z_p=(-1)^{v_p(n!)}.
$$

We give the parameter checks and the modified sieve estimate. All constants are uniform in the indicated $\beta$ range.

* The top-band argument of A5.13 gives $\sum_{p\in\mathcal I}\chi(p)z_p/p=o(\delta)$ and $\sum_{p\in\mathcal I}1/p\sim\delta$. Indeed its convolution cutoff $n^{3\delta}$ leaves inner scales at least $n^{1-8\delta}\ge n^{1-\gamma}$. At any fixed nonzero integer frequency $h$ the variation of $hn/(2vx)$ on $vx\asymp P$ in this band is $O_h(n^{2\delta})\le n^{3\delta}$. The bilinear and untwisted bounds there still save every fixed power of $L$ since $\delta L\gg L^{3/4}$. Continuous approximants to the square wave have fixed accuracy before taking the limit.
* For every interval $J\subseteq(y,Z]$, $\sum_{p\in J} z_p/p\ll_A L^{-A}$ for each fixed $A$. In fact $\lambda L\ge C_0 L^{3/4}g/10^7$, so the stated A7.8 version applies with $C_0$ sufficiently large. As in A5.13, replacing $v_p(n!)\log p/n$ by $(\log p)/p$ costs $O(n^{-\delta}+\log y/y)$ by Legendre and the prime number theorem. Then use partial summation.
* The rough sum $S=\sum_{m\in\mathcal I,\ p\mid m\Rightarrow p>y}\chi(m)/m$ is $O(L^{-10})$. In inclusion-exclusion over $d\mid\prod_{p\le y}p$, those $d\le n^\delta$ use (5) with phase zero on scales at least $n^{1-3\delta}$, by partial summation on dyadic intervals, with the outer $1/d$ sum $O(L)$. For the remaining divisors set $u=N/2$. Their total reciprocal weight is

$$
\le \exp(-u\delta/\lambda)\prod_{p\le y}(1+p^{-1+u/\log y})
 \le \exp(-50M+M+O(\sqrt M))\le L^{-40}.
$$

Indeed $\exp(ut)-1\le t(\exp u-1)$ for $0\le t\le1$. Apply $\sum_{p\le y}\log p/p=\log y+O(1)$ and $\sum_{p\le y}1/p=\log\log y+O(1)$ as proved in A5.13. The remaining inner sums cost $O(L)$ each. This growing tilt accounts for the factor $N$ in $\lambda$.

For completeness let $b(p)=\max(0,\chi(p)+z_p)$, $e(p)=b(p)-\chi(p)-z_p$ and $E=\sum_{y<p\le Z,\ z_p=\chi(p)=-1}1/p$. The finite exponential sum over prime products of A5.13 is

$$
\mathcal E(w;J)=\sum_{j\ge0}\frac1{j!}
   \sum_{\substack{y<p_1,\ldots,p_j\le Z\cr p_1\cdots p_j\in J}}
   \prod_i w(p_i)/p_i .
$$

The empty product is included. For $w=\chi$ this is $S+O(L/y)$ on $\mathcal I$ by the repeated-prime error. Interpolate $w=(1-t)\chi+tb$, $0\le t\le1$. Differentiation costs one factor $(z_p+e(p))/p$ times $\mathcal E(w;\mathcal I/p)$. Sum over $p$ first for the $z_p$ term by expanding the remaining product. Its range is always an interval and the other factors cost $\exp(2\sum_{p\le Z}1/p)\ll L^2$. The $e(p)$ term uses $\sum e(p)/p\le2E+O(LM/y)$ and

$$
|\mathcal E(w;\mathcal I/p)|\ll 1+\delta/\lambda.
$$

For this last estimate the nonnegative coefficients $g_m$ of $\mathcal E(|w|;J)=\sum_{m\in J}g_m/m$ have $\sum_{m\le T}g_m/m\ll\log T/\log y$ for $y\le T\le Z$ by $|w(p)|\le1+t z_p$ and the second check above. The identity $g_m\log m=\sum_{p\mid m}|w(p)|\log p\thinspace g_{m/p}$, with weights zero off the allowed primes, bounds $\sum_{m\le T}g_m\log m\ll T\log T/\log y$ by summing first over $p$. Thus each dyadic segment through $Z$ above $y$ costs $O(1/\log y)$ and only 1 contributes below $y$.

Since all terms for $b$ are nonnegative the prime terms alone yield

$$
(1+o(1))\delta-2E-O(LM/y)
 \le \sum_{p\in\mathcal I} b(p)/p
 \ll L^{-10}+(1+\delta/\lambda)E .
$$

The left inequality uses $b(p)=1+\chi(p)z_p-e(p)$ and the first check. Hence $E\gg\lambda$. Multiplying by $\log y$ proves (2).

## 4. The split and the remaining barrier

For $-\operatorname{sf}(a)$ and for $\operatorname{sf}(b)>1$ the associated primitive quadratic characters have conductor at most $4d$, with exactly the odd prime factors of $d$. Both have $I_n=0$ by the row hypotheses since at every test prime the value is zero or one. If $d\le n^{c'M}$ choose $c>c'$ as above. Taking $\beta=\beta_0$ in (1) now proves (4). Summing those inequalities gives $\log_n d\ge K+1-20\beta_0 2^K$ even if the largest prime is omitted from the sum. This proves (3) after fixing any $c'\in(1/(4\log 2),1/(2\log 2))$ and including the immediate case $d>n^{c'M}$. The same deductions apply to the two distances in [A5.15](2026-12-11-row-distance.md) and the two ramified products in [A6.92](2026-12-11-ramified-growth.md) wherever those constructions supply the same nonprincipal characters with vanishing inert mass. Use the original signed squareclasses for the character argument. Only in the final size or support conclusion may one drop the possible factor of two. Doing so earlier could change the character at odd primes.

For fixed $0<c'<1/(4\log 2)$ one also obtains a quantitative refinement of A5.18 under $q\le n^{c'M}$ with all prime factors of $q$ at most $n$. Set $\beta=b_\ast L^{-c'\log 2}$ with $b_\ast>0$ a sufficiently small fixed constant. If (1) never holds, the preceding geometric sum gives $\log_n q\ge\lfloor\log_2(\eta/(100\beta))\rfloor+1-\eta/5>c'M$ for small enough $b_\ast$. Thus

$$
I_n(\chi)\gg_{c'} L^{1-2c'\log 2}(N/M)^2 .
$$

Here one can fix $c$ and $\eta$ as functions of $c'$ alone and take $b_\ast=\eta/200$.

A conductor supported on roughly $\tfrac14\log_2 L$ primes all above $n/2$ need not satisfy (1). No character with the required row behavior is constructed. Raising the leading coefficient in (3) still requires a further idea.

**Primary sources.** H. L. Montgomery and R. C. Vaughan (2006), *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, [DOI](https://doi.org/10.1017/CBO9780511618314), [§9.3, Theorem 9.13 and proof, pp. 295–297](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16) for primitive quadratic characters. M.-C. Chang (2014), [*Short character sums for composite moduli*](https://arxiv.org/pdf/1201.0299#page=6), J. Anal. Math. 123, [DOI](https://doi.org/10.1007/s11854-014-0012-y), §1, pp. 6–7, “Weil's Theorem”, for the complete character sum of a polynomial with a simple root. Prime number theorem as in [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3). The imported A5.13 and A7.8 arguments and their sources are identified above.
