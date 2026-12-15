# Almost all of the diagonal from higher products

Use the notation and hypothesis (1) of [the four-index proof](2026-12-11-four-motion.md). Here $s\ge2$ will be **any fixed integer**. Then the count through $X$ satisfies

$$
\operatorname{card}\lbrace i\le X:\ i\text{ Brown satisfying (1) there}\rbrace
 \ll_{B,\gamma,s}(\log X)^{3-\gamma+\gamma/s}(\log\log X)^2.            \tag{1}
$$

In particular for either neighbor a square this is
$O_\epsilon((\log X)^{11/4+\epsilon})$ for each fixed $\epsilon>0$. This proof does not give the exponent $11/4$ without a loss. Constants can grow with $s$.

## 1. From solution signs to a bound on additive energy

Take $N$ large, $L=\log N$, $M=\log L$, $\alpha=C L^{-\gamma}$ as before. Let $\mathcal A$ be any $k$ distinct qualifying indices in $[N,N+N/L]$, $1\le k\le L$. Use the measure $\mu(p)=(\log p)/(pL)$ on primes $p\le N$ and valuation signs $Y_i=-(-1)^{v_p(i!)}$. The following three inputs are from §§1–2 of the four-index proof and [C10.5](2026-12-11-joint-signs.md).

* Distinct indices have gap $\ge N\exp(-\alpha L)$.
* For every nonempty $J\subseteq\mathcal A$ of cardinality at most $2s$,

$$
\left|\int\prod_{i\in J}Y_i\thinspace d\mu\right|\ll_s\alpha.                   \tag{2}
$$

Indeed use the one- and two-index estimates for the actual signs or C10.5 at the fixed larger orders, with $O_s(1/\sqrt L)$ normalized correlation. Replace each sign by $Y_i$ at integrated cost $O(\alpha)$ per row.
* For a prime interval $I\subseteq[e^{10\alpha LM},N]$ the sum of $\mathrm e(A/(2p))$ with measure $\mu$ differs from its integral against $dx/(xL)$ by $O_D(L^{-D})$ for every fixed $D>0$, uniformly for $|A|\le N^3$. This is (6) of [the sharp gap proof](2026-12-11-sharp-gap.md). The integral is $O(\max(I)/(|A|L))$ for $A\ne0$, by parts.

Put $\Delta=L^{-\gamma(1-1/s)}$. For $\Delta\le\delta\le1/2$ we claim

$$
E_s(\delta)=\operatorname{card}\left\lbrace(\mathbf x,\mathbf y)\in\mathcal A^s\times\mathcal A^s:
         \left|\sum_j x_j-\sum_j y_j\right|\le N^{1-\delta}\right\rbrace
 \ll_s k^s/\delta .                                                   \tag{3}
$$

We count ordered tuples with repetitions. Subscripts on the implied constants here and below leave $B,\gamma$ implicit.

## 2. Tuples without an internal relation

For the next steps we may use the wider range $16\alpha\le\delta\le1/2$, increasing the lower constant in estimates that need it. Set $T=N^{1-\delta}$, $T'=N^{1-\delta/4}$, and choose a large **fixed** integer $Q$ depending only on $s$. Call a tuple $\mathbf x$ good when

$$
|\mathbf m\cdot\mathbf x|>T'
 \quad\text{for every }0\ne\mathbf m\in\mathbb Z^s,\quad
          \max |m_j|\le Q+1.                                         \tag{4}
$$

In particular its entries are distinct. We show that the number of good tuples having sum in any one interval $[z,z+T]$ is $O_s(1/\delta)$ for $\delta\ge C_s\alpha$.

Take the prime interval

$$
I=[N^{1-3\delta/4},N^{1-\delta/2}].
$$

It has mass $\delta/4+O(1/L)$. Throughout this interval $Y_i=-g(i/p)$ with $g(t)=(-1)^{\lfloor t\rfloor}$ because $p>\sqrt{N+N/L}$. On it

$$
\int_I\mathrm e(-z/(2p))\prod_{j=1}^sY_{x_j}(p)\thinspace d\mu
 =(-b_1)^s\mu(I)+O_s\left(\frac{\log(2Q)}{Q}\mu(I)\right)+o_s(\delta), \tag{5}
$$

where $b_1$ is the coefficient at frequency $1/2$ of the degree $Q$ Fejér mean of $g$. Its modulus tends to $2/\pi$. Indeed use the first-wave argument of §2 of the four-index proof. With $Q$ fixed the error estimate holds with the local mass factor, since the nonzero harmonic estimates are $O_D(L^{-D})$ on $I$ for every fixed power of $L$ in the frequency range. Specifically a jump neighborhood of width $u\ge1/Q$ has mass $O(u\mu(I))+O_D(L^{-D})$ by a linearly tapered majorant and Fejér approximation of sufficiently high degree. Sum the pointwise errors $O(\min(1,1/(Qu)))$ dyadically from $1/Q$. In the expansion the all-ones frequency vector gives the main term since $T/\min(I)\to0$. Every other vector has $|\sum_j m_j x_j-z|\ge T'-T$, by applying (4) to the difference from all ones. The third input above gives a negligible integral since $\max(I)/T'=N^{-\delta/4}$.

Choose $Q$ large enough that rotation through a fixed phase makes the real part of each left side $\gg_s\delta$. Keep one tuple per permutation class and let $b$ be their number. The sum of their sign products has squared norm on **all** primes at most $2b+O_s(\alpha b^2)$ by (2), since different classes give a nonempty symmetric difference. Cauchy–Schwarz against the common test in (5) gives

$$
b^2\delta^2\ll_s\delta(b+\alpha b^2).
$$

Hence $b\ll_s1/\delta$ for $\delta\ge C_s\alpha$, and restoring permutations changes only the constant. This bounds the contribution to (3) from a good first tuple by $O_s(k^s/\delta)$, grouping by the second sum and covering its distance $T$ neighborhood by two intervals of length $T$.

## 3. Tuples with an internal relation

We use a recursion in **scale**, keeping $s$ fixed. Define $e(\delta)=E_s(\delta)/k^s\ge1$ and

$$
F(t)=\sum_{x\in\mathcal A}\mathrm e(tx),\quad
 d\nu_T(t)=T(1-T|t|) _ +\thinspace dt\quad(t\in\mathbb R).
$$

The measure has mass one and Fourier transform $(\sin(\pi y/T)/(\pi y/T))^2$ at $y$, with the continuous value at zero. This follows by convolving two interval indicators. In particular it is nonnegative, bounded below by an absolute positive constant for $|y|\le T/2$, and $O((1+|y|/T)^{-2})$.

For any $0<H\le 2T'$ and any translate of $\nu_H$,

$$
\int |F(t)|^{2s}\thinspace d\nu_H(t-t_0)\ll_s k^s e(\delta/4),
 \qquad
 \int |F(t)|^2\thinspace d\nu_H(t-t_0)\ll_s k .                               \tag{6}
$$

Indeed expand, take absolute values and bin the frequencies into intervals of length $T'$. The count of differences of two $s$-tuple sums in any such bin is at most twice $E_s(\delta/4)$, by putting the individual sums into bins of length $T'$ and applying Cauchy–Schwarz to each of two possible bin shifts. For half-open bins $[jT',(j+1)T')$ these shifts are $j,j+1$. For the second moment the corresponding count is $O(k)$ since by the gap the individual entries are more than $T'$ apart. Sum the inverse squares from the transform. Thus for $2\le u\le2s$ the corresponding $u$-th absolute moment is at most

$$
O_s\negthinspace\left(k^{u/2}e(\delta/4)^{(u-2)/(2s-2)}\right)                 \tag{7}
$$

by interpolation. These statements also hold for $F(t_0+m v)$ integrated in $d\nu_{2T'}(v)$ when $m$ is a fixed nonzero integer, by change of variables with $H=2T'/|m|$.

Fix a nonzero vector violating (4). It has $a\ge2$ nonzero entries, since a single nonzero term has magnitude at least $N$. The number of pairs satisfying the condition in (3) and $|\mathbf m\cdot\mathbf x|\le T'$ is bounded by an absolute multiple of

$$
\iint \overline{F(t)}^{\thinspace s}\prod_{j=1}^s F(t+m_jv)\thinspace
                          d\nu_{2T}(t)\thinspace d\nu_{2T'}(v).
$$

Indeed expansion gives nonnegative weights which are bounded below on all counted pairs. In absolute value there is a factor $|F(t)|^{2s-a}$ outside the $v$-integral. Apply Hölder to the remaining $a$ factors in $v$, using (7) at $u=a$. Apply (7) to the outer integral with $u=2s-a$. The result is

$$
\ll_s k^s e(\delta/4)^\rho,\qquad
 \rho=\frac{s-2}{s-1}<1.
$$

The same power holds for every possible support size $a$. There are only boundedly many vectors because $Q$ is fixed. Combining with §2 gives

$$
e(\delta)\le C_s\left(\delta^{-1}+ e(\delta/4)^\rho\right)
 \quad(C_s\alpha\le\delta\le1/2).                                     \tag{8}
$$

To see the uniform conclusion, put $b(\delta)=\max(1,\delta e(\delta))$. Then $\log b(\delta)\le O_s(1)+\rho\log b(\delta/4)$. If $s=2$ this already suffices. Otherwise iterate $j=\lceil 2\log M/|\log\rho|\rceil$ times. Even at $\delta=\Delta$ we have $\Delta/(4^j\alpha)\to\infty$ since the numerator in $\Delta/\alpha$ grows as a fixed positive power of $L$ and $4^j$ is a fixed power of $M$ up to constants. The final logarithm is at most $s\log k\le sM$ trivially and $\rho^j\le M^{-2}$. The geometric sum is bounded for fixed $s$. This proves (3).


## 4. The moving moment and the count

Let $U=\sum_{i\in\mathcal A}Y_i$ and put $\mathcal P=[e^{10\alpha LM},N^{1-2\Delta}]$ on primes. Then

$$
\int_{\mathcal P} U^{2s}\thinspace d\mu\ll_s k^s M^{2s+1}.                    \tag{9}
$$

Here are details on uniformity of the expansion. Increase the exponents in the first-wave and higher-wave smoothing proof in §2 of the four-index note in proportion to $s$. For example take Fejér degree $\lfloor L^{100s}\rfloor$ for the first wave and multiply its jump-majorant degree exponent 200 by $s$ and minimum-width exponent 80 by $s$. Multiply the other smoothing exponents $500,1000,2000$ by $s$ too. There are now at most $2s$ signs in a product. The required prime input (3) of the sharp gap proof has the same constants because $s$ is fixed, all Fourier frequencies are bounded by fixed powers of $L$, and even the coefficients of a product phase have magnitude $O_s(N L^{2000s+1})\le N^3$ eventually. The Fourier cost becomes $\exp(O_s(J\log M))$ in the notation of that argument, still absorbed by $\exp(-bZ)$ there. Thus the integrated first-wave error per product and the negligible bounds in (7) of the four-index proof are $O_s(L^{-30s})$. No change to the prime cutoff is needed for fixed $s$.

Partition the primes by $2\delta\le1-\log p/L<4\delta$ with $\delta=2^j\Delta$ as in §4 of that proof. For a fixed odd first harmonic $m$ expand the $2s$-th absolute power of $\sum_i \mathrm e(mi/(2p))H_i(p)$, where $H_i$ contains the higher waves. Its first phase has numerator $m(\sum x_i-\sum y_i)$ over $2p$. By (3) the close sums cost $\ll_s (k^s/\delta)\delta$ on the strip. For the other terms the frequency comparisons in §4 of the four-index proof are unchanged. Below $2\sqrt N$, on dyadic blocks $(P,2P]$ meeting the strip, $N^{1-\delta}/(2P)\ge P^{.45}$ for large $N$ by using $P\le 2\sqrt N$ when $\delta\le1/4$ and $P\le N^{1-2\delta}$ otherwise. Above $2\sqrt N$ the first phase alone occurs with numerator over $p$ larger than $N^\delta$ in magnitude before the factor two. Thus the other terms cost $O_s(k^{2s}L^{-30s})$. Sum $O(M)$ strips and use the triangle inequality in $L^{2s}$ over harmonics with coefficient sum $O_s(M)$. Restoring the first waves with error $O_s(k^{2s}L^{-30s})$ proves (9). The second moment lower bound of the four-index proof also holds with the present $\Delta$, since $\alpha M=o(\Delta)$.

Finally repeat §5 there with $V=\sum_{i\in\mathcal A}s_i$ on the actual signs. For $D>0$ the pointwise lower bound is now

$$
V^2\ge U^2-2D|V-U|-|U|^{2s}/D^{2s-2}.
$$

With $E$ the squared norm of $V$ below or at $e^{\alpha L}$, (11) there gives $\int_{\mathcal P}|V-U|\thinspace d\mu\ll\sqrt{\alpha E}+k/L$. Completing the square in $\sqrt E$ gives

$$
E+\int_{\mathcal P}V^2\thinspace d\mu
 \ge k-O_s(k\Delta+k^2/L^2+\alpha D^2+Dk/L+k^sM^{2s+1}/D^{2s-2}).
$$

Take $D=\sqrt k\thinspace M^{1+1/(2s)}\alpha^{-1/(2s)}$. The error is $O_s(k\Delta M^3)$ since $k\le L$ and $\gamma\le1/4$. The disjoint stable bands contribute $\gg k^2 M/L$ as before, while the full squared norm is at most $k+O((k+k^2)/L)$. Thus $k\ll_s L\Delta M^2=o(L)$. This proves the claimed count as in the four-index proof. More precisely, the two terms $\alpha D^2$ and $k^s M^{2s+1}/D^{2s-2}$ are both $k M^{2+1/s}\alpha^{1-1/s}$. The term $Dk/L$ is smaller since $k\le L$ and $L^{-1/2}\alpha^{-1+1/(2s)}=o(1)$. Thus $k\ll_s L\Delta M^{1+1/s}$ and the exponent of $\log\log X$ in (1) can be taken to be $1+1/s$.

The arbitrary-order argument requires the actual higher sign products. Pair sparsity alone would not justify (2). The proof gives a bound for one specified index family, with no control over the complement where (1) of the four-index proof fails.

Two controls illustrate the role of the hypotheses. For $k=\lfloor L\rfloor$ evenly spaced arbitrary integers with step $\lfloor N/L^2\rfloor$ the gap holds, yet at most $s(k-1)+1$ exact sums give $E_s(1/2)\ge k^{2s}/(s(k-1)+1)$ by Cauchy–Schwarz. Also take $2s-1$ independent uniform signs and define one further sign as their product. Every proper nonempty product of the $2s$ signs has expectation zero, whereas the full product is one. Controlling all orders below $2s$ alone need not control a pair of disjoint $s$-tuples.
