# The largest residue discrepancy of factorial blocks at ordinary indices

This sharpens the error scale in the **sampled** version of [A7.9](../../branches/A-growing-digits.md) and controls the maximum with the modulus chosen after the index. The pointwise conclusion for all indices stays open at this scale. The result is compatible with every Brown index being exceptional.

## 1. Statement

Let $X\to\infty$, $L=\log X$. For a sufficiently large absolute $K$ take **any** interval of $T\ge\exp(K L^{3/4})$ consecutive integers in $[X,2X)$ and sample $n$ uniformly there. Put

$$
E_p(n)=v_p(n!/4),\qquad b_p(n)=E_p(n)\log p/n,\qquad
 C_n=\log(n!/4)/n.
$$

Define the discrepancy in A7.9 by

$$
\mathcal D_n=\sup_{h\ge1,\ u\bmod h,\ 0\le a\le b\le1}
 \left|\frac1{C_n}\sum_{n^a<p\le n^b} b_p(n)\mathbf1_{E_p(n)\equiv u\bmod h}
                  -\frac{b-a}{h}\right|.
$$

The moduli $h$ are integers. There is a nonconstant random variable $D$ such that, uniformly in the sampling intervals,

$$
(\log n)\mathcal D_n\ \Longrightarrow\ D                                      \tag{1}
$$

in law and with convergence of every fixed positive moment. In fact for some absolute $c>0$ the expectations of $\exp(c(\log n)\mathcal D_n)$ are bounded uniformly. The limit has unbounded support and is almost surely at least $\log 2+(\log 3)/2$. The root mean square discrepancy is therefore asymptotic to a positive constant times $1/\log X$, and $\mathcal D_n\le f(X)/\log X$ with probability tending to one for any $f(X)\to\infty$. No fixed multiplier suffices in this last assertion. Everything also holds for $n!$ in place of $n!/4$, with the same limit.

The proof separates the two ends of the prime range. At middle primes it needs uniform estimates even for very large moduli. For such moduli we exploit the exact relation $n-(p-1)E_p(n)=s_p(n)+2\mathbf1_{p=2}$, where $s_p(n)$ is the base $p$ digit sum. Many matching residues force many digit sums to lie on a common line. The proof uses the real-frequency version of the carry argument in A7.17 at smaller primes and counting modulo $p-1$ at larger primes.

## 2. A moving-frequency estimate

Write $\mathrm e(t)=\exp(2\pi\mathrm it)$, $\Vert t\Vert$ for distance to the nearest integer and $\tau=L^{-3/10}$. For any fixed $s$, at most $s$ distinct primes $p\le2L$, arbitrary real $\alpha_p,\omega$ and at least one $\Vert\alpha_p\Vert\ge\tau$, we have

$$
\left|\mathbb E_n\mathrm e\negthinspace\left(\omega n+\sum_p\alpha_p E_p(n)\right)\right|
                    \le e^{-L^{1/10}}.                              \tag{2}
$$

Here is the detail extending the parity case of [A7.17, §1](2026-12-11-growing.md). The constant correction at two has no effect. With $n=\sum_j d_jp^j$, Legendre's formula gives $v_p(n!)=\sum_j d_j(p^j-1)/(p-1)$. Consequently the mean on $0\le n<p^k$ for a single factor with any linear twist is the product of digit means $D_p(t_j)=p^{-1}\sum_{0\le d<p}\mathrm e(dt_j)$ where $t_{j+1}=pt_j+\alpha_p$. For $\Vert\alpha_p\Vert\ge\tau$, at least one member of each consecutive pair has $\Vert t_j\Vert\ge\tau/(2p)$. On this range $|D_p(t_j)|\le1-c_1\tau^2$ for an absolute $c_1>0$. Indeed for $\Vert t_j\Vert\ge 1/p$ the geometric sum gives $1/2$ as upper bound. Below that, expand $1-|D_p(t_j)|^2$ as the average of $1-\cos(2\pi(d-e)t_j)$ over digit pairs. A positive absolute proportion have $p/4\le |d-e|\le p/2$, and here $1-\cos(2\pi(d-e)t_j)\gg p^2\Vert t_j\Vert^2$. Thus the complete mean is $O(\exp(-c_2 k\tau^2))$.

For clarity, let $H=\lfloor T^{1/(4s)}\rfloor$, $\nu=c_3\tau^2/\log(2L)$ for a sufficiently small positive $c_3$, and choose $R_p=p^{k_p}$ in $[H^{1+\nu},pH^{1+\nu})$. Then $\prod R_p\le T^{1/2}$ for large $X$. In the correlation at shift $1\le r<H$, each valuation difference agrees with its version truncated to the first $k_p$ digits and taken periodically, except for a carry of frequency $\le r/R_p+r/T$ on the interval. This follows by counting residues and observing cancellation of all higher digits. Truncating the interval to the overlap costs at most $r/T$. The mean of the periodic product factors by the Chinese remainder theorem with error $O(T^{-1/2})$, and the linear twist becomes constant.

At a prime with $\Vert\alpha_p\Vert\ge\tau$, the normalized Fourier coefficients of the periodic function have modulus $O(R_p^{-4\nu})$ by the complete mean above. The Fourier coefficients of its cyclic autocorrelation are their squared moduli, so the mean square of that correlation over its period is $O(R_p^{-8\nu})$ by Parseval. The mean absolute value over the $H-1$ shifts is $O((R_p/H)^{1/2}R_p^{-4\nu})\ll\sqrt{L}H^{-3\nu}$. All other factors have modulus at most one. Extending by zero, averaging $H$ translates and using Cauchy–Schwarz bounds the square of the left side in (2) by

$$
O_s(H^{-1}+H^{-\nu}+H/T+T^{-1/2}+\sqrt L H^{-3\nu}).
$$

Indeed the translated sum is supported on at most $T+H$ sites, and the shifted cross terms are bounded by the absolute correlations just estimated. Since $\nu\log H\gg_s L^{3/20}/\log L$, this proves (2). In particular all fixed finite tuples of the $E_p$ modulo any fixed integer converge to the independent uniform law.

## 3. Simultaneous control on a band

Put $\lambda_p=\log p/(p-1)$ and $Y=\exp(C_0 L^{3/4})$ for an absolute $C_0$ large enough for [A7.13](2026-12-11-budgeted-digits.md) throughout $[X,2X)$. Take $K\ge 300 C_0$, increasing $C_0$ to at least one. We prove that, for $4\le P\le Y$,

$$
D_P(n)=\sup_{h\ge1,\ u\bmod h,\ I\subseteq(P,2P]}
 \left|\sum_{p\in I}\lambda_p
       (\mathbf1_{E_p(n)\equiv u\bmod h}-1/h)\right|,\qquad
 \Vert D_P\Vert_2\ll P^{-1/200}.                                           \tag{3}
$$

Here and below $I$ in a prime sum is an interval. Constants are absolute. It suffices to treat large $P$. The trivial pointwise bound $D_P\ll1$ follows from $\sum_{p\le x}\log p\ll x$. We use the prime number theorem in the form $\vartheta(x)=x+O_B(x/(\log x)^B)$ for each fixed $B$, from D. R. Johnston and A. Yang (2023), [Some explicit estimates for the error term in the prime number theorem](https://arxiv.org/abs/2204.01980), J. Math. Anal. Appl. 527, 127460, [DOI](https://doi.org/10.1016/j.jmaa.2023.127460), Corollary 1.2 and Table 1.

### 3.1. Moduli up to $P^{1/4}$

Fix $0<|\alpha|\le1/2$. Fourier inversion of $\mathrm e(-\alpha(n\bmod p)/p)$ on residues gives

$$
\mathrm e(\alpha\lfloor n/p\rfloor)=
   \sum_{|r|\le(p-1)/2} c_{p,r}\mathrm e((r+\alpha)n/p),\qquad
 |c_{p,r}|\ll(1+|r|)^{-1}
$$

by the geometric series. The remaining factor $\mathrm e(\alpha(E_p(n)-\lfloor n/p\rfloor))$ has modulus one and changes only at multiples of $p^2$.

For fixed $r$, among the primes having this term the frequencies have a common sign, lie in $[-1/2,1/2]$ and differ for $p\ne q$ by at least $|\alpha|\thinspace|p-q|/(4P^2)$. In the square of the sum on any subset of the primes, split each pair at the $O(1+T/P^2)$ multiples of $p^2$ or $q^2$. The absolute value of the normalized off-diagonal mean of the two waves including the remaining factors is $O(1/(|\alpha|\thinspace|p-q|))$, since $T\ge P^2$. The absolute row sums of the Gram matrix are $O(\log(2P)/|\alpha|)$ including the diagonal. Thus the mean square is at most that bound times the coefficient square sum on the subset, by $2|uv|\le|u|^2+|v|^2$.

Pad the prime list to a power of two and write any interval as $O(\log P)$ disjoint aligned dyadic blocks. Cauchy–Schwarz bounds the square of the maximum by $O(\log P)$ times the sum over all aligned blocks of squared sums. At each depth the coefficient squares add disjointly. This costs $O(\log^2 P)$ in the mean square. Using $\sum_{P<p\le2P}\lambda_p^2\ll (\log P)^2/P$, then taking the triangle inequality in $L^2$ over $r$, proves

$$
\mathbb E\sup_I\left|\sum_{p\in I}\lambda_p\mathrm e(\alpha E_p(n))\right|^2
       \ll (\log P)^7/(P|\alpha|).
$$

Fourier inversion bounds each centered class sum by the maximum over its nonzero modes. Sum the displayed bounds over $1\le j<h\le P^{1/4}$ with $|\alpha|=\Vert j/h\Vert$. Since $\sum_{j=1}^{h-1}\Vert j/h\Vert^{-1}\ll h\log(2h)$, the mean square of the maximum in this range is $O(P^{-1/2}\log^8 P)$.

### 3.2. Large moduli and an exact line

We claim that except with probability $O(P^{-10})$ no class at any $h>P^{1/4}$ contains as many as $P^{99/100}$ primes of the band. This suffices for (3), since the exceptional contribution uses the trivial bound, while the other weighted sums are $O(P^{-1/100}\log P+P^{-1/4})$.

Write $d_p=n-(p-1)E_p(n)=s_p(n)+2\mathbf1_{p=2}$. The equality follows by expanding the digits. Thus $|d_p|\le 10LP$ in the band. If $E_p\equiv u\pmod h$, then $d_p\equiv n-(p-1)u\pmod h$. Any three matching points $(p,d_p)$ are therefore collinear modulo $h$, meaning the determinant with a column of ones vanishes modulo $h$. For $h>H_0=100 LP^2$ the determinant is smaller than $h$ in absolute value, so they are collinear over the rationals. A whole matching set of at least two primes then lies on one line. Using two of the primes to write the line, there exist integers $1\le D\le P$ and $|c|\le 100 LP^2$ common to the set such that

$$
D(n-(p-1)E_p(n))=a(p-1)+c                         \tag{4}
$$

for some common integer $a$ with $|a|\le20LP$. Indeed use the difference of the prime coordinates for $D$, the difference of their digit sums for $a$, and substitute into the line. In particular $p-1\mid Dn-c$.

### 3.3. The range $P\le L$

Set $k=200$. For $k$ distinct fixed primes in the band the probability that all $E_p$ have the specified residue $u$ modulo $h$ is

$$
\le (1/h+2\tau)^k+e^{-L^{1/10}}.
$$

Indeed apply Fourier inversion and (2). The fraction of modes with $\Vert j/h\Vert<\tau$ is at most $1/h+2\tau$. If a class contains $P^{99/100}$ primes, there are at least $(P^{99/100}/2)^k$ matching ordered distinct tuples for large $P$. Sum the probability bounds over at most $O(P^k)$ ordered tuples and over $P^{1/4}<h\le H_0$, with $h$ choices of $u$. Dividing by the tuple threshold gives

$$
\ll_k P^{k/100}\left(P^{-(k-2)/4}+L^6(\tau^k+e^{-L^{1/10}})\right)
 \ll P^{-10}.
$$

For $h>H_0$ use (4). For fixed $D,a,c$ the condition at each $p$ implies $E_p(n)=(n-(a(p-1)+c)/D)/(p-1)$. Majorize this equality by

$$
Q^{-2}\left|\sum_{j=0}^{Q-1}
  \mathrm e\left(\frac jQ\left(E_p(n)-\frac{n-(a(p-1)+c)/D}{p-1}\right)\right)\right|^2,
 \qquad Q=\lfloor L^{3/10}\rfloor.
$$

The Fourier coefficients in the displayed difference are nonnegative with sum one and constant term $1/Q$. Each nonconstant mode has valuation frequency of distance at least $1/Q\ge\tau$ from an integer, and (2) allows the accompanying linear twist. Multiplying the majorants on the distinct primes gives mean at most $Q^{-k}+e^{-L^{1/10}}$. The number of parameter triples is $O(L^2P^4)\ll L^6$. The same tuple bound proves the claim here too.

### 3.4. The range $P>L$

We use the elementary bound

$$
\sum_{P<p\le2P}\frac{\gcd(d,p-1)}{p-1}\ll_k P^{1/20},
               \qquad 1\le d\le (2P)^{k+1}.                         \tag{5}
$$

Indeed bound the numerator by the sum of all divisors of $d$ dividing $p-1$, and count multiples over all integers. This gives a constant times the divisor count of $d$. For every fixed $\epsilon>0$ that count is $O_\epsilon(d^\epsilon)$, since $a+1\le p^{\epsilon a}$ for all sufficiently large $p$ and each $a\ge0$, with a bounded additional factor at each remaining prime.

First take $P^{1/4}<h\le H_0$ and fix $u$. Divide the sampling interval into blocks of length $h\lceil 2P\rceil^k$, extending only the last block as needed. This costs at most a factor two since $T$ exceeds the block length. Inside a block write $n=n_0+t$, $0\le t<h\lceil 2P\rceil^k$. For $b=k+10$,

$$
E_p(n)=C_p+t/(p-1)+O_k(1)                           \tag{6}
$$

where $C_p$ takes at most two values on the block. Indeed the floors beyond $b$ can change only at multiples of $p^{b+1}$, at most once since $H_0\ll P^3$. In the first $b$ floors use their arguments with error at most $b$, absorbing the constant parts and using $t/((p-1)p^b)\le1$.

Condition on $t\bmod h$ and write $t=h z+r$. By (6), the condition $E_p\equiv u\bmod h$ implies $z/(p-1)$ belongs modulo one to the union of two fixed arcs of length $O_k(1/h)$. For any ordered $k$-tuple of primes, we may upper bound the probability for these necessary conditions by twice the corresponding probability for $z$ uniform modulo the least common multiple of the $p-1$, since $z$ ranges over $\lceil2P\rceil^k$ consecutive values. Within that complete distribution, given its residues for earlier primes, the next residue $z\bmod(p-1)$ is uniform on one progression of step $\gcd(d,p-1)$, with $d$ the least common multiple of the earlier denominators. Thus the conditional probability is

$$
O_k(1/h+\gcd(d,p-1)/(p-1)).
$$

Summing over the tuple from its last entry backwards by (5), the expected number of matching ordered distinct tuples is $O_k((P/h+P^{1/20})^k)$. The block comparison factors occur only once each. Division by $(P^{99/100}/2)^k$ and summation over $O(H_0^2)=O(P^6)$ choices of modulus and residue give $O(P^{-10})$.

For $h>H_0$ it suffices to count $p-1\mid Dn-c$ for the parameters in §3.2. Use uniform $n$ modulo the least common multiple for each tuple, again at cost at most two. The next congruence has conditional probability at most $\gcd(Dd,p-1)/(p-1)$ given the earlier residues, by counting solutions in one progression. Equation (5) now bounds the expected tuple count by $O_k(P^{k/20})$. There are $O(LP^3)=O(P^4)$ choices of $D,c$. Dividing by the tuple threshold and taking the union bound finishes (3).

## 4. Reduction to the two ends

Write $a_{h,u}(j)=\mathbf1_{j\equiv u\bmod h}-1/h$. For every fixed $r\ge2$,

$$
\lim_{B\to\infty}\limsup_{X\to\infty}
 \left\Vert\sup_{h,u,I\subseteq(B,n/B]}
   \left|\sum_{p\in I} b_p(n)a_{h,u}(E_p(n))\right|\right\Vert_r=0.    \tag{7}
$$

Here the notation under the supremum means all $h,u$ and intervals $I$ in the displayed band, with $B$ an integer.

On $p\le Y$ replacing $b_p$ by $\lambda_p$ has total cost $O(YL/X)$ by the digit identity. By (3) and the trivial bound, $\Vert D_P\Vert_r\ll P^{-1/(100r)}$ with a constant independent of $r\ge2$. Summing dyadically from $B$ gives $O(rB^{-1/(100r)})$.

On $Y<p\le n/(\log n)^D$ the reviewed [A7.13 consequence for all moduli, §5](2026-12-11-budgeted-digits.md) gives $O(L^{-2})$ with some fixed $D$. Explicitly take $m=\lceil(\log n)^4\rceil$ and use the Fourier estimate with first frequency separated by at least $(\log n)^{-5}$ and saving $(\log n)^{-3}$. For $h\le m$ invert the residue indicator. For $h>m$ put $v=\lfloor h/m\rfloor$ and majorize that indicator by $m^{-2}|\sum_{j=0}^{m-1}\mathrm e(jv(E_p-u)/h)|^2$. Its nonzero frequencies have distance at least $1/(2m)$ from the integers, and its mean term costs $O(L/m)$. The subtracted mean costs at most the same in this last case.

For $n/(\log n)^D<p\le n/B$ only the first floor occurs. Group by $j=\lfloor n/p\rfloor\ge B$. A whole group has $b_p$ mass $1/(j+1)$ up to errors summing to $o(1)$ over $j\le (\log n)^D$, by the prime number theorem of §3 with exponent greater than $D+3$, applied at $n/j$ and $n/(j+1)$. Partial groups at the endpoints cost $O(1/B)+o(1)$. The sums of $a_{h,u}$ on consecutive integers are bounded by one, so summation by parts gives $O(1/B)+o(1)$ overall. This proves (7).

Put

$$
F_{n,h,u}(x)=\sum_{p\le x} b_p(n)\mathbf1_{E_p(n)\equiv u\bmod h}
                     -\frac{C_n}{\log n}\frac{\log x}{h},
                    \qquad 1\le x\le n.
$$

Then $C_n\mathcal D_n$ is the supremum over $h,u$ of its range, meaning supremum minus infimum. For $B\le x\le n/B$ the difference $F_{n,h,u}(x)-F_{n,h,u}(B)$ is, up to a uniform error tending to zero in the sense of (7),

$$
(1-C_n/\log n)\frac{\log(x/B)}h.                      \tag{8}
$$

Indeed the prime number theorem and partial summation give $\sum_{p\le x}\lambda_p=\log x+c_\ast+o(1)$ for some fixed constant, since the partial summation error for $\log p/p$ is integrable and the difference to $\lambda_p$ is absolutely summable. The digit identity gives $|b_p-\lambda_p|\ll L/n$, and $\pi(n/B)\ll n/(B\log(n/B))$, so the replacement costs $O(1/B)$ for fixed $B$ and large $X$. The centered part is (7). The affine function in (8) takes its extreme values at the endpoints. Hence we can compute the range using only $[1,B]$ and $[n/B,n]$ with a vanishing uniform error in that same sense.

For fixed integer $B\ge4$ and a list $e=(e_p) _ {p\le B}$ of residues specified modulo each integer, define

$$
S_{h,u,B}(e)=\sum_{p\le B}\lambda_p a_{h,u}(e_p)
                    +\sum_{1\le j<B}\frac{a_{h,u}(j)}{j+1}.
$$

Let $R_{h,u,B}(e)$ be the range of the union of the values of the following two functions on $1\le x,t\le B$,

$$
\begin{split}
 &\sum_{p\le x}\lambda_p\mathbf1_{e_p\equiv u\bmod h}-\frac{\log x}{h},\\
 &S_{h,u,B}(e)-\int_1^t\negthinspace\lfloor z\rfloor\mathbf1_{\lfloor z\rfloor\equiv u\bmod h}\frac{dz}{z^2}
                   +\frac{\log t}{h}.
 \end{split}                                                        \tag{9}
$$

Write $D_{n,B}=\sup_{h,u} R_{h,u,B}((E_p(n)) _ {p\le B})$. Then

$$
\lim_{B\to\infty}\limsup_{X\to\infty}
             \Vert C_n\mathcal D_n-D_{n,B}\Vert_r=0.                        \tag{10}
$$

In fact the first expression models $F_{n,h,u}(x)$ directly, with $C_n/\log n\to1$ by integral comparison for $\log n!$. At $n$, $F_{n,h,u}(n)=\sum_{p\le n} b_p a_{h,u}(E_p)$ exactly. Its two endpoint contributions give $S_{h,u,B}$ using the prime number theorem and (7). Subtracting the actual mass in $(n/t,n]$ gives the second expression in (9) for $F_{n,h,u}(n/t)$, by the same prime number theorem on finitely many complete or partial groups, or by substituting $z=n/p$ in the main integral. Individual boundary primes cost $o(1)$ here. This proves (10).

We also have $\Vert C_n\mathcal D_n\Vert_r\ll r$ uniformly in $r\ge2$ and all sufficiently large $X$. Use (7)'s proof from $B=4$, including its uniform $O(r)$ dyadic bound, and bound the two endpoint pieces trivially. The deterministic mean profile is $O(1)$ by the argument for (8) and $C_n=\log n+O(1)$. The exponential moment assertion follows by the power series and $r!\ge(r/e)^r$ for integer $r$.

## 5. Moduli escaping to infinity at the ends

For fixed $B$, consider the finite list with entries $E_p(n)$ for $p\le B$ and $1,\ldots,B-1$. We prove

$$
\limsup_{X\to\infty}
 \Pr(\text{some class modulo some }h>R\text{ contains at least three list entries})
              \ll_B 1/R\qquad (R>B).                               \tag{11}
$$

Only triples of different primes or two primes and a fixed integer $j<B$ need consideration. Three matching entries require two simultaneous congruences, respectively

$$
E_p-E_q\equiv E_r-E_q\equiv0\pmod h,\qquad
 E_p-j\equiv E_q-j\equiv0\pmod h .
$$

For each $h$ their probability is at most $(1/h+2\tau)^2+e^{-L^{1/10}}$ by (2), since the two free Fourier coordinates occur at two separate primes. Summing for $R<h\le1/\tau$ gives $O(1/R)+o(1)$.

For larger $h$, the same congruences imply $h\mid W$, where respectively

$$
W=(q-r)d_p+(r-p)d_q+(p-q)d_r,\qquad W=d_p-d_q+(p-q)j.
$$

Here $|W|\ll_B L$. The probability of $W=0$ is $o_B(1)$. To see this majorize equality by $Q^{-2}|\sum_{a=0}^{Q-1}\mathrm e(aW/Q)|^2$ with $Q=\lfloor1/\tau\rfloor$. At a fixed prime with nonzero coefficient in $W$ the induced valuation frequency is an integer only for $O_B(1)$ differences of indices, with coefficient at most $1/Q$ each. The rest are controlled by (2), allowing the linear term in $n$.

There is a deterministic set of $O_B(L^{.55})$ possible values of $W$ outside an event of probability $o_B(1)$, allowed to depend on the sampling interval. Indeed for any of the fixed primes write $b=\lfloor\log T/\log p\rfloor$. The leading quotient $\lfloor n/p^b\rfloor$ assumes at most $p+2$ possible values. The lower $b$ digits are distributed with density at most twice uniform on the complete strings. Under that uniform law their sum has variance $O_B(L)$ by independence, and lies within $L^{.55}$ of its mean except with probability $O_B(L^{-.1})$. Combining the bounded number of possibilities for the leading digit sums proves the assertion. Each nonzero possible $W$ has at most $O_B(L^{.02})$ positive divisors by the elementary divisor bound of §3.4. Thus it suffices to test $O_B(L^{.57})$ further moduli, each with matching probability $O(L^{-.6})$. This proves (11).

The two largest individual weights in (9), counting $1/(j+1)$ as the weight of $j$, have sum

$$
M_\ast = \log 2 + (\log 3)/2 .
$$

Indeed $\log p/(p-1)$ decreases and $1/(j+1)\le1/2$. When no triple of (11) occurs, the ranges for $h>R$ are at most $M_\ast+O_B(1/R)$. In (9) dropping all terms divided by $h$ costs $O_B(1/R)$ and leaves cumulative sums of nonnegative matching weights. Conversely for every sufficiently large $n$ the modulus $h=E_2(n)-E_3(n)\sim n/2$ matches these two primes in one class, yielding range at least $M_\ast-o(1)$ from the first expression between 1 and 3. Thus, for fixed $B$, $D_{n,B}$ may be replaced by

$$
\max\left(M_\ast,\ \max_{1\le h\le R,\ u\bmod h} R_{h,u,B}((E_p(n)) _ {p\le B})\right)
$$

with an error tending to zero in any fixed moment as $X\to\infty$ followed by $R\to\infty$, by (11) and the deterministic bound $O_B(1)$.

## 6. The limit

Independently for each prime choose $\xi_p$ uniform in the profinite integers, meaning compatible residues uniform modulo every positive integer. For example choose recursively independent uniform lifts from residues modulo $j!$ to residues modulo $(j+1)!$. On this one probability space put

$$
D_B^\ast=\max(M_\ast,\sup_{h,u}R_{h,u,B}((\xi_p) _ {p\le B})).
$$

For each finite collection of $B$ the variables $D_{n,B}$ converge jointly in distribution and moments to $D_B^\ast$. Indeed for any fixed $R$ this follows for the capped expression of §5 by the finite residue result of §2. Let $R\to\infty$ using §5 for the actual variables and bounded monotone convergence for the limit variables.

By (10), the variables $D_B^\ast$ are Cauchy in every fixed $L^r$, $r\ge2$, since the norm of the difference for fixed $B,B'$ is the limit of the actual difference norm. Call their limit $D$. Approximation first by fixed $B$ proves (1) and moment convergence, using $C_n/\log n\to1$. Lower moments follow by uniform integrability. Unbounded support follows from the event that all $\xi_p$ through a fixed large $U$ are even, of probability $2^{-\pi(U)}$. For every $B\ge U$, the first expression of (9) at $x=U$ with $h=2,u=0$ and its value at 1 give range at least $(\log U)/2+O(1)$ on that event. This lower bound passes to the limit in probability for each fixed $U$.

Removing the fixed correction at two changes none of the estimates or the uniform limiting residues. The limiting law is the same for the two normalizations as a marginal distribution. The proof allows every modulus to depend on the entire sampled index and gives no restriction on exceptional individual indices.
