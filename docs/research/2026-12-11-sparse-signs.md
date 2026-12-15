# Counting conductors from factorial signs

The size lower bound A5.27 is an exclusion at every index. We give list bounds further into the allowed range. They include approximate tests and permit a different requested sign at each prime. They do not prove that the resulting lists are empty.

## 1. Statements

Put $L=\log n$, $M=\log L$, and let $E_n$ be the odd primes with $v_p(n!)$ odd. Take the primitive quadratic character $\chi_u$ associated to a signed squarefree integer $u\ne0$, allowing $1$ as well. At odd primes its values are $(u/p)$. We count $u$ with all prime factors at most $n^K$, for fixed $K\ge1$. Use either of the height bounds

$$
\mathrm{I}:\ |u|\le n^{C M},\qquad
 \mathrm{II}:\ |u|\le \exp\left(\frac{cL^2}{2\log 2}\right)
$$

with fixed $C,c>0$ respectively. Implied constants may depend on the fixed parameters. For $p\in E_n$ prescribe arbitrary signs $\sigma_p$. Write

$$
W(u)=\sum_{\substack{p\in E_n\cr\chi_u(p)=-\sigma_p}}\frac{\log p}{p}.
$$

For each large $n$ we have the following bounds, uniform in the signs.

* In I, for each fixed $\epsilon>0$, all but $O_\epsilon(L)$ of the $u$ satisfy

$$
|W(u)-L/4|\le\epsilon L.                                         \tag{1}
$$

Under II the exception count is at most $n^{c/a+o(1)}$ for any fixed $0<a<\min(1,2\epsilon)$.
* In I, the number with $W(u)\le A L^{3/4}$, for any fixed $A\ge0$, is $O_A(L^{7/8})$. For $W(u)=0$ the bound improves to $L^{1/2+o(1)}$ on a density-one set of $n$ independent of the signs.
* In II, even the number of different $u$ with $W(u)=0$ for **some** $n\in[X,2X]$ is at most $X^{c+o(1)}$ if $\sigma_p$ is fixed across indices, in particular for the all-plus target. The height is tested at the witnessing index. Under I the analogous bound is $O((\log X)^s)$ for some fixed positive integer $s=s(C,K)$.

These results apply to the squarefree labels of a coprime split of $n!/4$ passing the odd-valuation rows. Take $u=\operatorname{sf}(b)$ or $-\operatorname{sf}(a)$ with all target signs plus as in [A5.27](2026-12-11-prime-profile.md). To count labels $k\mid\operatorname{sf}(n!)$ near an arbitrary word of row outputs, discard the rows at primes dividing $k$ when testing $\chi_k$. If $E(k)$ is the weight of erroneous rows, then by the [row formula](2026-12-11-noisy-rows.md)

$$
0\le E(k)-W(k)\le\sum_{p\mid k}\frac{\log p}p=o(L)
$$

uniformly by the estimate in §3. Apply (1) with a slightly smaller $\epsilon'$ keeping $a<2\epsilon'$ for the two-sided statement. In particular all these upper list bounds at fixed $n$ hold for the row test. They concern labels, without any restriction on how many assignments of the even-exponent blocks could have the same label.

The analytic tools are the differencing argument of [R1.52](2026-12-11-short-conductors.md), the parity estimate [A7.13](2026-12-11-budgeted-digits.md), and elementary estimates. We use the prime number theorem and quadratic reciprocity with its supplements as in [DLMF §27.2(i), 27.2.3](https://dlmf.nist.gov/27.2#E3) and [§27.9, 27.9.1–3](https://dlmf.nist.gov/27.9#E1). The bound on a complete sum with distinct linear factors is the one stated in M.-C. Chang (2014), [Short character sums for composite moduli](https://doi.org/10.1007/s11854-014-0012-y), J. Anal. Math. 123, [§1, pp. 6–7, Weil's Theorem](https://arxiv.org/pdf/1201.0299#page=6). We use $\sum_{p\le x}(\log p)/p=\log x+O(1)$, which follows by expanding $\log(\lfloor x\rfloor!)$ into prime powers, with $O(x)$ error before division by $x$ for the floors at primes and all higher powers by the prime number theorem and convergence of $\sum_{j\ge2}(\log j)/j^2$. Partial summation gives $\sum_{p\le x}1/p=\log\log x+B+O(1/\log x)$ with an absolute constant $B$.

## 2. Nearly orthogonal characters with small prime factors allowed

Separate the characters into at most four families on the odd arguments, according to the factor $\xi$ in

$$
\chi_u(p)=\xi(p)(p/d),\qquad d=\text{odd part of } |u|,\qquad
 \xi(p)=(v/p),\quad v\in\lbrace1,-1,2,-2\rbrace.
$$

This follows by reciprocity and for fixed $\xi,d$ there is at most one $u$. Absorb $\xi$ into the prescribed signs. We use $f_d(x)=(x/d)$ on **all** positive integers $x$, including even integers. The tested arguments will all be odd.

We claim that given a fixed $A_0>0$, for distinct such $d,e$ the correlation satisfies

$$
\left|\sum_{x\le Z} f_d(x) f_e(x)\right|
 \le\begin{cases}
  Z L^{-A_0} &(\mathrm{I},\ Z\ge n^{b}),\\
  Z n^{-A_0} &(\mathrm{II},\ \log Z\ge bL^2/M)
 \end{cases}                                                       \tag{2}
$$

eventually, with any sufficiently large fixed $b=b(C,K)$ in I, and any fixed $b>c$ in II. We may choose $b$ in I independently of $A_0$. The estimates hold for intervals of at most $Z$ integers with the same right sides.

First prove the assertion for $(x/q)$ with $q>1$ the odd squarefree product of the primes in exactly one of $d,e$. Allow a small fixed decrease of $b$ preserving the indicated conditions. Put $\ell=\log Z$ and fix a small $\delta>0$. If $q<Z^{\delta/4}$ use periodicity and zero mean. Otherwise we may split

$$
q=q_0q_1\cdots q_t,\quad Z^{\delta/8}\le q_0\le Z^{\delta/4},\quad q_i\le Z^{1-\delta}.
$$

Here are the additional details compared with R1.52. Set $r=1$ in I and $r=2$ in II, and choose $\eta>0$ sufficiently small. Take $q_0$ using only primes $p>L^{r-\eta}$, whose omitted smaller primes have total log weight $O(L^{r-\eta})=o(\ell)$. Each prime is at most $Z^{\delta/8}$ by taking $b$ large enough in I, automatically in II. Thus one may stop at first passage of the lower limit for $q_0$. Pack the other factors greedily, so all but possibly the last have log size at least $(1-2\delta)\ell$. Then

$$
t\le 1+\frac{\log q}{(1-2\delta)\ell},\qquad 2^t\le L^{r/2-\eta}
$$

eventually. In II this follows by choosing $\delta,\eta$ so small that $c/((1-2\delta)b)<1-\eta$. In I we need $2C\log 2/((1-2\delta)b)<1/2-\eta$, possible by enlargement of $b$.

Set $H=\lfloor Z^{\delta/2}\rfloor$. Apply (4) of R1.52 with $X=Z$, so $U_0\le 8\max(H^{-1},U_t)^{1/2^t}$ in that notation. The terminal polynomial has $2^t$ linear factors indexed by cube vertices. At a prime $p\mid q_0$, the normalized complete sum in absolute value is at most $2^t/\sqrt p$ plus the indicator of a collision of two shifts. For independent uniform shift coordinates modulo $p$ that indicator has mean at most $4^t/p$, by a union bound over the nonzero linear equations with some coefficient invertible modulo $p$. Averaging the product of the bounds first for uniform residues modulo $q_0$, then for the actual shifts, costs at most $2^t$ since $H\ge q_0$. The Chinese remainder theorem yields

$$
U_t\le q_0/Z+2^t\prod_{p\mid q_0}(2^t/\sqrt p+4^t/p)
 \ll Z^{-\delta'}
$$

for some $\delta'>0$. Indeed $2^t/\sqrt p\le p^{-\eta/(2(r-\eta))}$ at these primes, so after absorbing the factor two each local factor is at most $p^{-\eta/(4r)}$ for large $n$. Thus the saving in the exponent at depth zero is $\gg\ell/2^t$, larger than every fixed multiple of $M$ in I or $L$ in II. This proves the required estimates with arbitrary power saving in the indicated parameter.

To recover (2), put $g=\gcd(d,e)$. The extra factor is the indicator of coprimality with $g$. Apply inclusion-exclusion on $v\mid g$. For $v\le Z^\lambda$ with $\lambda>0$ sufficiently small, the preceding estimates apply at scale $Z/v$ using the allowed decrease in $b$ and $(v,q)=1$. For integer endpoints one can enlarge this scale by one, affecting only the absolute factors. The reciprocal sum of all these divisors is polynomial in $L$, since their product bound $\prod_{p\mid g}(1+1/p)$ is at most the product for $p\le n^K$. For larger $v$ the sum of $1/v$ is at most

$$
Z^{-\lambda/2}\prod_{p\mid g}(1+p^{-1/2})\le Z^{-\lambda/2}\exp(O(\sqrt{\log(2g)}))=Z^{-\lambda/2+o(1)}.
$$

For this inequality enumerate the primes increasingly and use $p_j\ge j+1$. For initial intervals the trivial estimate $Z/v$ now suffices. For arbitrary intervals, to avoid a rounding error for very large divisors, truncate the inclusion-exclusion as follows. In increasing order of the primes of $g$, expand each factor $1-\mathbf1_{p\mid x}$ until the product $v$ of selected primes first exceeds $Z^\lambda$. Bound the remaining unexpanded product by one on that term. All stopped divisors are distinct and at most $Z^\lambda n^K$. Hence by taking $b$ large enough in I they are $\le Z$, so counting their multiples costs at most $2Z/v$. This proves (2).

## 3. Product tests

Take any subset of $R$ different $d$ from one family and suppose $R$ is bounded by an arbitrary fixed power of $L$ in I or $n$ in II. We can always test a subset of a proposed larger family. By (2) with $A_0$ sufficiently large, on $Z/2<x\le Z$ the Gram matrix of the $f_d$ has operator norm at most $2Z$ whenever $Z$ meets the lower bound. Indeed the diagonal is at most $Z$ and the remaining absolute row sums are at most $Z$. Thus for any coefficients $b_x$ supported there

$$
\sum_d\Big|\sum_x b_x f_d(x)\Big|^2\le2Z\sum_x |b_x|^2              \tag{3}
$$

by duality.

Fix $0<a<1$, any set of odd primes $\mathcal P\subseteq[n^a,n]$ and real weights $|\alpha_p|\le1$. Write

$$
S_d=\sum_{p\in\mathcal P}\frac{\alpha_p f_d(p)}p,\qquad
 \mu=\sum_{p\in\mathcal P}1/p=O_a(1).
$$

Choose a positive integer $s$ with $n^{as}$ meeting the lower bound for $Z$ in (2). In I this can be fixed. In II we may take $s=\lceil b L/(aM)\rceil$. Expanding $S_d^s$ as $\sum_x b_x f_d(x)$ gives

$$
\sum_x x |b_x|^2\le s!\mu^s.
$$

Indeed $x|b_x|\le s!$ by unique factorization and $\sum|b_x|\le\mu^s$. There are $O(sL)$ dyadic intervals, each with upper endpoint large enough for (3). Cauchy–Schwarz across intervals therefore gives

$$
\sum_d |S_d|^{2s}\ll sL\thinspace s!\thinspace\mu^s .                                 \tag{4}
$$

For every fixed $\nu>0$ the number with $|S_d|\ge\nu$ is thus $O(L)$ in I and $\le n^{b/a+o(1)}$ in II by $s\log s=(b/a+o(1))L$. Taking subsets one larger than the asserted upper estimate, or subsets of size $\lceil n^{b/a+\epsilon'}\rceil$ for fixed $\epsilon'>0$, justifies the initial restriction on $R$.

Apply this with $\mathcal P=E_n\cap[n^a,n]$ and $\alpha_p=\xi(p)\sigma_p(\log p)/L$. By A7.13 and A7.9 the total weight $\sum_{p\in E_n}(\log p)/p=L/2+o(L)$, with the part below $n^a$ equal to $aL/2+o(L)$. Indeed $v_p(n!)/n=1/p+O(1/p^2+L/(n\log p))$ with total weighted error $O(1)$ after summing, by the prime number theorem. The ramified primes of $u$ have total weight $o(L)$ uniformly by splitting at $L^3$ and using $\log|u|=O(L^2)$. The normalized full correlation is therefore $1/2-2W(u)/L+o(1)$. Omitting $p<n^a$ changes it by at most $a/2+o(1)$, leaving a fixed nonzero magnitude at each failure of (1). Let $b\downarrow c$ in II. This proves the first assertion.

## 4. Using the smaller primes

Work in I. Fix $a=1/2$ and use the same large-prime sum with $\alpha_p=\xi(p)\sigma_p$. If $W(u)\le A L^{3/4}$ its absolute value is bounded below by a positive constant, by the logarithmic weights just estimated, or by the unweighted reciprocal sum with at most $2W(u)/(a L)$ loss for negatives. Ramified primes above $n^a$ cost $o(1)$. For an additional set $\mathcal B\subseteq E_n$ of primes below $n^a$, write

$$
\nu=\sum_{p\in\mathcal B}1/p,\qquad
 V_d=\prod_{p\in\mathcal B}(1+\xi(p)\sigma_p f_d(p)/p).
$$

In (3) now use the coefficients of $S_d^s V_d$. They satisfy

$$
\sum_x x|b_x|^2(1+\log x/L)^2\ll_s s!\mu^s e^\nu .
$$

Indeed the two prime sets are disjoint, and the extra product on a squarefree $v$ contributes squared weight $1/v$ after multiplication by $v$. With these weights normalized to a probability, the primes in $\mathcal B$ are independently chosen with probabilities $1/(p+1)$. The first two moments of $\log v/L$ are $O(1)$ by the elementary prime estimates above. The large-prime product has $\log(x/v)\le sL$. Cauchy–Schwarz in the dyadic intervals with weights $(1+\log Z/L)^2$ gives the analogue of (4)

$$
\sum_d |S_d^s V_d|^2\ll_s L e^\nu ,                               \tag{5}
$$

since the sum of the reciprocal dyadic weights is $O(L)$.

Take first $\mathcal B=E_n\cap(Y,n^a)$, $Y=\exp(C_{\rm dig} L^{3/4})$ of A7.13. Then $\nu=M/8+O(1)$. Indeed the uniform logarithmic mass estimate with error $O(L^{3/4})$ on all subintervals by A7.13 gives this through partial summation, since the total error is $O(L^{3/4}/\log Y)=O(1)$. Ramification costs $o(1)$ in the reciprocal sum, and $W(u)\le A L^{3/4}$ costs $O_A(1)$ there. Thus $\log V_d\ge\nu-O_A(1)$ by the Taylor bound at zero with summable quadratic errors. Equation (5) gives $O_A(L^{7/8})$ as claimed.

For exact agreement use all of $E_n$ below $n^a$. Now the loss from ramification is $o(M)$ by splitting at $L^3$ as above. We prove that $\nu=M/2+o(M)$ for a density-one set of indices. For $n$ uniform in $[X,2X]$ it suffices to take primes up to $\sqrt X$ by the reciprocal estimate. For odd primes $p<r\le\sqrt X$, the expected product of the signs $(-1)^{v_p(n!)}$ and $(-1)^{v_r(n!)}$ is

$$
O(p/X+1/p+p/r).
$$

Split at multiples of $p^2$ and $r$. On every piece the only varying factor is $(-1)^{\lfloor n/p\rfloor}$, with interval sums $O(p)$ by period $2p$. Summing with weights $1/(pr)$ gives a second moment $O(\log\log X)$ for the signed reciprocal sum, using $\sum_{r\le\sqrt X}\pi(r)/r^2=O(\log\log X)$ even by $\pi(r)\le r$. Thus outside a set of relative density tending to zero the signed sum is $o(\log\log X)$ by Chebyshev, for example with threshold $(\log\log X)^{3/4}$. Summing the exceptional estimates over dyadic intervals gives the density-one assertion. This proves the exact version by (5).

## 5. Counting across an interval of indices

Replace $n$ by $X$ in (2)–(4) and enlarge $K,C,c$ slightly to cover all heights through $2X$. Under I split $[X,2X]$ into a bounded number of intervals $[Z,5Z/4]$, allowing a truncated final interval. Every prime $3Z/4<p\le Z$ has valuation one throughout. Use these primes alone as $\mathcal P$ with $\alpha_p=\xi(p)\sigma_p$, choosing $a=1/2$ and allowing primes up to $2X$ in the product argument. Then $\mu\asymp1/\log X$ by the prime number theorem. If there is a witnessing index then $S_d\ge\mu/2$ for large $X$, since the reciprocal sum at ramified primes in this band is negligible. The product test uses only $O_s(1)$ dyadic intervals now since all primes lie in one bounded ratio. Hence the right side of (4) is $O_s(\mu^s)$ and the count is $O_s((\log X)^s)$.

Under II fix $0<\theta<1/4$. Split the interval into $O(X^\theta)$ pieces of integer length at most $X^{1-\theta}$. In each use the primes between $X^{1-\theta/2}$ and $X$ having odd valuation at the first index, omitting those dividing any integer since that first index up through the last index of the piece, exclusively at the left endpoint. This costs $O(X^{-\theta/2})$ in reciprocal weight since every such integer has at most two prime factors that large. The remaining set is in $E_n$ for every index of this piece, with reciprocal sum bounded below in terms of $\theta$ by A7.13 and the logarithmic weight estimate. Use (4) with $a=1-\theta/2$ and these primes. Summing over the pieces yields exponent at most $\theta+b/(1-\theta/2)+o(1)$ with any fixed $b>c$. Let $\theta$ decrease to zero and $b$ decrease to $c$. This proves the last assertion.
