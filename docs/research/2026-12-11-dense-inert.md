# A larger forbidden range for almost every index

Write $L=\log X$, $M=\log L$, $F=n!$, $D=\operatorname{sf}(F)$. For any signed squarefree integer $u\ne0,1$ let $\chi$ be its primitive quadratic character of conductor $q$, so $\chi(p)=(u/p)$ at odd primes. Write

$$
I_n(\chi)=\sum_{\substack{p\le n,\ p>2\cr v_p(F)\ {\rm odd},\ \chi(p)=-1}}\frac{\log p}{p}.
$$

**Theorem.** Fix

$$
1/\sqrt e<\theta\le1,\qquad 0<C<\frac{\theta\sqrt e}{2\log 2}.
$$

There are constants $\mu,\kappa>0$ depending only on these parameters such that for all sufficiently large $X$, in every interval of $Z\ge X^\theta$ consecutive integers in $[X,2X)$, outside $O(ZX^{-\kappa})$ indices,

$$
I_n(\chi)>\mu\log n                                           \tag{1}
$$

**simultaneously** for all such $u$ with $|u|\le n^{C\log\log n}$ and all prime factors at most $n$. Thus the lower size bound for nontrivial squareclasses from [A5.27](2026-12-11-prime-profile.md) holds here with $\log_n d>C\log\log n$. For $\theta=1$ the leading constant can approach $\sqrt e/(2\log 2)$, whereas the leading constant in the pointwise lower bound is $1/(4\log 2)$. The exceptional set could contain all hypothetical solutions.

In particular this size bound holds at the same indices for both $d$ and $\operatorname{sf}(Dd)$ for every nonidentity vector $d$ of the **ramified kernel alone** $W_1$ of [B5.12](2026-12-11-redei.md). At each odd prime of $D$ the characters of $d$ and $-\operatorname{sf}(Dd)$ are one and zero in some order by the ramified test, also if $d$ uses the extra column 2. Hence both have $I_n=0$. Each of these absolute values contains more than $C\log\log n$ primes. One may omit 2 from the size or count conclusions by first increasing $C$ slightly. This restriction on the support of **every** word does not show injectivity of the additional tests on $W_1$.

## 1. Short sums at a fixed power

Choose

$$
C<C'<\theta\sqrt e/(2\log 2),\qquad
 \max(1,2C'\log 2)<b_1<b_0<b<\theta\sqrt e .
$$

We can take $q\le X^{C'M}$, with prime divisors at most $2X$. For each fixed $A>0$, uniformly for $R\ge X^{b_1}$ we claim

$$
|\sum_{m\le R}\chi(m)|\ll_A R L^{-A}.                           \tag{2}
$$

The implied constants here and below can depend on our fixed parameters. We detail the choice of terminal factor since the conductor can have primes near $X$ and also many small primes.

Fix a small $h>0$ with $b_1-3h>\max(1,2C'\log 2)$, and choose a small $\eta>0$ with $2C'\log 2/(b_1-3h)<1-3\eta$. The conductor has squarefree odd part and 2-part dividing 8. For $q<X^h$ use complete periods and nonprincipality. Otherwise, separate a terminal odd part $q_0$ as follows.

* If any prime factor is at least $X^h$, take just that prime as $q_0$. Pack the remaining prime powers into factors $q_1,\ldots,q_t$ of size at most $X^{b_1-h}$, each power kept intact. By merging any two bins that fit until no such pair remains, all but possibly one bin have size at least $X^{(b_1-h)/2}$. Consequently $2^t\le L^{1-\eta}$.
* Otherwise, greedily take factors $p>L^{1-\eta}$ until their product $q_0$ first reaches $X^{h/4}$. They suffice since the omitted primes have total log weight $O(L^{1-\eta})=o(L)$, also allowing the 2-part. Now $q_0\le X^{5h/4}$. In this case take shifts up to $H=\lfloor X^{2h}\rfloor$ and pack the rest greedily into bins of size at most $X^{b_1-2h}$. All but possibly the last have size at least $X^{b_1-3h}$, so $2^t\le L^{(1-3\eta)/2}$ eventually, by the strict inequality on $\eta$.

In the first case take $H=\lfloor X^h\rfloor$. Use the differencing inequality (4) of [R1.52](2026-12-11-short-conductors.md) at scale $R$, since $H q_i\le R$ for $i>0$. It only requires periodicity and modulus at most one for the factor being removed, including at 2. We have

$$
R^{-1}|\sum_{m\le R}\chi(m)|\le 8\max(H^{-1},U_t)^{1/2^t},
$$

where $U_t$ is the average absolute terminal sum divided by $R$, over $t$ independent shifts uniform in $[1,H]$. Round the length or use integer endpoints, taking $R$ equal to the integer part in the inequality. The arguments of the terminal character are products of $2^t$ linear factors indexed by subset sums of the shifts times their respective $q_i$.

Periodicity costs $O(q_0/R)$ for a remainder. In the first case the probability of a collision modulo $q_0$ is at most $4^t(1/H+1/q_0)$ by fixing all but one variable. If there is no collision the normalized complete sum is $\le2^t/\sqrt{q_0}$ by the Weil bound in R1.52. In the second case $q_0\le H$. As in [A5.31](2026-12-11-sparse-signs.md) §2, replace the shifts by uniform residues modulo $q_0$ at cost $2^t$ for nonnegative averages. Independence at distinct primes bounds the average absolute normalized complete sum by

$$
2^t\prod_{p\mid q_0}\left(2^t/\sqrt p+4^t/p\right)\le 2^t q_0^{-\eta/2}.
$$

Indeed $p>L^{1-\eta}$ and $2^t\le L^{(1-3\eta)/2}$ imply $2^t/\sqrt p\le p^{-\eta/(1-\eta)}$. Thus $U_t\ll X^{-c}$ for a fixed $c>0$ in both cases. Since $L/2^t\ge L^\eta$, this proves (2).

## 2. Inert primes above a fixed positive power

Choose $r$ with $b/\sqrt e<r<\theta$. For some fixed sufficiently small $\delta>0$ we have uniformly under the same conditions on $q$ and its factors,

$$
\sum_{\substack{X^\delta<p\le X^r\cr\chi(p)=-1}}1/p\ \gg\ 1 .     \tag{3}
$$

This is a version of the least-nonresidue argument with a lower cutoff. It matters that $\delta$ is fixed, even if very small.

Let $\Delta=b-b_0$, fix $\epsilon>0$ small, and put $Y=X^\delta$, $V=\prod_{p\le Y}(1-1/p)\asymp 1/\log Y$. Call an integer rough if it has no prime divisor through $Y$. We first show on $J=(X^{b_0},X^b]$ that

$$
\sum_{m\in J\ \rm rough}1/m=(1+O(\epsilon))V\Delta L,\qquad
 \left|\sum_{m\in J\ \rm rough}\chi(m)/m\right|\ll\epsilon V\Delta L .  \tag{4}
$$

The constants multiplying $\epsilon$ can be taken independent of $\delta,\epsilon$. Here and below choose $\epsilon$ first, then $\delta$ sufficiently small and finally $X$ large.

Partition the primes through $Y$ into the nonempty groups $(Y^{2^{-j-1}},Y^{2^{-j}}]$, $j\ge0$. Each has $\sum 1/p\le K$ with absolute $K$ by the reciprocal prime estimate. Write $a_j(m)$ for its number of divisors of $m$ that are primes, $r_j=2(R_0+j)$ with $R_0$ a large fixed integer, and

$$
U_j=\sum_{i=0}^{r_j}(-1)^i\binom{a_j(m)}i,\qquad
 E_j=\binom{a_j(m)}{r_j+1}.
$$

By the alternating binomial identity $0\le U_j-\mathbf1_{a_j=0}\le E_j$. Thus $U=\prod U_j$ is an upper bound on the rough indicator, and its excess is at most $E=\sum_j E_j\prod_{k\ne j}U_k$ by telescoping. Both expand into signed sums of divisibility indicators at squarefree divisors $d\le X^\lambda$ with

$$
\lambda=\delta\sum_{j\ge0}(r_j+1)2^{-j}=\delta(4R_0+6)<b_0-b_1
$$

for sufficiently small $\delta$. Coefficients have absolute value at most one since the exceptional group in a term of $E$ is unique.

Under the independent model with prime divisibilities of probabilities $1/p$, each $\mathbb E E_j\le K^{r_j+1}/(r_j+1)!$, whereas each group avoidance probability is at least $e^{-2K}$. Choosing $R_0$ sufficiently large, their relative errors sum to at most $\epsilon$. Hence $\mathbb EU=(1+O(\epsilon))V$ and $\mathbb E E\ll\epsilon V$. These expectations replace each divisibility indicator by $1/d$. For the harmonic sum the true contribution of that indicator is $\Delta L/d+O(X^{-b_0})$ by integral comparison. Summing these errors costs $o(1)$. For the twisted sum with $U$, apply (2) to $m/d$ and partial summation to obtain $O_A(L^{1-A}/d)$ per term, hence $o(1)$ in total with $A=4$. The sum with the true rough indicator differs by at most the untwisted harmonic sum of $E$. Since $V\Delta L\asymp\Delta/\delta$ these estimates prove (4).

We need an upper bound also on translated intervals. Put $s=\sqrt\delta$. The sum of $1/d$ over integers composed only of primes through $Y$ is $1/V$, and the weighted mean of $\log d$ with weights $V/d$ is $\sum_{p\le Y}(\log p)/(p-1)=\delta L+O(1)$. Thus at least a fraction $1-O(s)$ is on $d\le X^s$. For any $t>0$, multiply the rough numbers in $J/t$ by all those $d$. Every product has a unique decomposition, so comparison with the full harmonic sum gives

$$
\sum_{m\in J/t\ \rm rough}1/m
 \le \frac{V}{1-O(s)}((\Delta+s)L+O(1))
 \le (1+O(\epsilon)) V\Delta L
$$

uniformly in $t$, making $s$ sufficiently small relative to $\epsilon\Delta$. This holds also when the interval starts below one by truncating the full harmonic sum at one.

A rough $m$ with $\chi(m)\ne1$ has a prime divisor $p>Y$ with $\chi(p)=-1$ or $p\mid q$. Use the last bound with $t=p$ to charge each such prime. The ramified primes here have reciprocal sum $O(LM/Y)$, and all primes in $(X^r,X^b]$ have reciprocal sum $\log(b/r)+o(1)$. By (4) the difference of the two harmonic sums is at least $(1-O(\epsilon)) V\Delta L$, and each charged integer contributes at most $2/m$. This yields

$$
\sum_{\substack{X^\delta<p\le X^r\cr\chi(p)=-1}}\frac1p
 \ \ge\ \frac12-\log(b/r)-O(\epsilon)-o(1).
$$

The strict choice of $r$ proves (3).

## 3. Simultaneous exclusion, including near agreement

To eliminate dependence of $\chi$ on $n$, form a list of all allowed $u$ for which $I_n(\chi)\le\nu L$ at **some** $n\in[X,2X)$, with $\nu>0$ small and fixed. We claim its size is $O_\gamma(X^\gamma L)$, for an arbitrarily small fixed $\gamma>0$ chosen before $\nu$.

Indeed split the interval into $O(X^\gamma)$ pieces of at most $X^{1-\gamma}$ integers. In each piece keep the odd-valuation primes in $(X^{1-\gamma/2},X]$ at the first index, omitting any prime dividing a subsequent integer of the piece. These primes retain their odd valuations throughout. For small fixed $\gamma$ their reciprocal sum is bounded below by a positive constant depending on $\gamma$ by [A7.13](2026-12-11-budgeted-digits.md), using its logarithmic mass estimate and $\log p\le L$. The omitted primes have total reciprocal weight $O(X^{-\gamma/2})$ by counting large prime factors of the intervening integers. The ramified primes have negligible reciprocal sum. A witness with $I_n\le\nu L$ therefore gives a fixed positive lower bound for $\sum\chi(p)/p$ on this common set, for $\nu$ sufficiently small as a function of $\gamma$. Apply [A5.31–34](2026-12-11-sparse-signs.md) §3, (4), regime I, with fixed moment $s$ sufficiently large for that proof, $a=1/2$, and the four possible reciprocity factors absorbed into the weights. This gives $O_\gamma(L)$ choices per piece. The height $X^{C'M}$ and primes through $2X$ fit that argument with fixed constants, taking $K=2$.

For each listed $u$ let $\mathcal P$ be the inert primes of (3). By (3) and $\log p\ge\delta L$ their $\lambda_p=(\log p)/(p-1)$ weights total at least $c_\ast L$ for some fixed $c_\ast>0$. For fixed $u$, the root mean square on our sample of length $Z$ of

$$
\sum_{p\in\mathcal P}\lambda_p(-1)^{v_p(n!)}
$$

is $O(L^{5/2}(X^{-\delta/2}+X^{(r-\theta)/2}))$ by the arbitrary-subset estimate [A7.16](2026-12-11-parity.md), §2 (3), summed over dyadic intervals. At any witness the displayed sum is at least $(c_\ast-4\nu)L$ since $\lambda_p\le2(\log p)/p$. Choose $\gamma<\min(\delta,\theta-r)/4$ and then $\nu<c_\ast/8$ also meeting the list requirement. By the second moment bound and a union bound, witnesses number

$$
\ll Z L^4 X^\gamma(X^{-\delta}+X^{r-\theta})\ll Z X^{-\kappa}
$$

for some $\kappa>0$. Taking $\mu=\nu/2$ proves (1).

The analytic inputs are as in [A5.31](2026-12-11-sparse-signs.md) §1, including the references there for primitive quadratic characters via reciprocity, the complete character bound with simple roots, and the prime number theorem. The elementary reciprocal prime estimate there implies the bounds here for $V$ and the grouped prime sums. For the conductor description see H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory* (Cambridge University Press, 2006), [DOI](https://doi.org/10.1017/CBO9780511618314), §9.3, Theorem 9.13. No zero hypothesis or abc bound enters.
