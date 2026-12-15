# Pair sums of Brown indices and recovery of the moving signs

Let $i$ be Brown if $i!/4=u_i(u_i+1)$ for some positive integer $u_i$. Put

$$
S_i=\log\min(\operatorname{sf}(u_i),\operatorname{sf}(u_i+1)),
$$

where $\operatorname{sf}$ is the squarefree part modulo squares. Fix $0<\gamma\le 1/4$ and $B>0$. Count only the indices with

$$
S_i\le \exp(B(\log i)^{1-\gamma}).                                     \tag{1}
$$

This includes either neighbor a square, in particular the doubled branch. For $L=\log N$, $M=\log L$, the number of these indices in $[N,N+N/L]$ is

$$
O_{B,\gamma}(L^{1-\gamma/2}M^2).                                      \tag{2}
$$

Consequently the count through $X$ is

$$
O_{B,\gamma}((\log X)^{3-\gamma/2}(\log\log X)^2).                     \tag{3}
$$

For $\gamma=1/4$ the exponent of the logarithm is $23/8$. The improvement in the power is confined to the indicated subfamily. We give no numerical onset.

The mechanism uses the four-index case of [C10.5](2026-12-11-joint-signs.md). A near equality of two pair sums introduces a positive correlation among the four factorial valuation signs. The actual signs at four solutions must have little correlation. Agreement with the valuation signs is sufficiently close under (1) to force an additional rational relation among their differences. This bounds a fourth moment. We use the small primes to charge the cost of canceling the remaining moving signs.

## 1. Signs, individual balance and spacing

All constants below can depend on $B,\gamma$. Write $\alpha=C L^{-\gamma}$ with $C$ sufficiently large, in particular strictly larger than twice both $B$ and the cutoff constant in the sharp gap proof. On the window take any $k\le L$ distinct indices satisfying (1). Set

$$
w_p=\frac{\log p}p,\quad d\mu(p)=\frac{w_p}{L}\quad(p\le N),\qquad
 Y_i(p)=-(-1)^{v_p(i!)}.
$$

Write $s_i(p)$ for the signs on the blocks of $i!/4$, oriented so the side with smaller squarefree part is negative. Use $+1$ on the complement. The total $\mu$-mass of an interval $(x,y]$ of primes between 2 and $N$ is $\log(y/x)/L+O(1/L)$ by the Mertens estimate. By [the layer calculation](2026-12-11-doubled.md), replacing $v_p(N!/4)\log p/(NL)$ by $\mu(p)$ costs $O(1/L)$ in total variation. The omitted layers from $N$ to $i$ have the same bound after normalization. Thus

$$
\int s_i\thinspace d\mu=O(1/L),\qquad
 \left|\int s_i s_j\thinspace d\mu\right|\ll 1/L\quad(i\ne j).
 \tag{4}
$$

The individual estimate uses the exact balance $\pm\log(1+1/u_i)$ on the row itself. For any four distinct indices, C10.5 gives

$$
\left|\int s_{i_1}s_{i_2}s_{i_3}s_{i_4}\thinspace d\mu\right|\ll L^{-1/2},
$$

since the logarithm of the largest factorial ratio is $O(N)$ and $\log(N!/4)\sim NL$. Reorienting individual rows does not affect the absolute value.

From [the sharp gap proof](2026-12-11-sharp-gap.md), increasing $C$ once to absorb all constants, we have

$$
|i-j|\ge N e^{-\alpha L}\quad(i\ne j),\qquad
 \int_{p>y}Y_i\thinspace d\mu=O(1/L)\quad(e^{\alpha L}\le y\le N).              \tag{5}
$$

Use its gap result anchored at the smaller index with cutoff at most $e^{\alpha L/2}$, and the single estimate at $i$, trimming the interval above $N$. Also $S_i\le e^{\alpha L/2}$. On $p>e^{\alpha L}$ we have $s_i\ge Y_i$ unless $p$ divides the smaller squarefree part, of total $\mu$-mass at most $e^{-\alpha L/2}/L$. By (4), (5) and the mass below this cutoff,

$$
\int |s_i-Y_i|\thinspace d\mu\ll\alpha,\qquad
 \left|\int Y_{i_1}Y_{i_2}Y_{i_3}Y_{i_4}\thinspace d\mu\right|\ll\alpha
 \quad(i_1,i_2,i_3,i_4\text{ distinct}).                             \tag{6}
$$

## 2. First frequencies and uniform errors

Put $g(t)=(-1)^{\lfloor t\rfloor}$ and $\mathrm e(t)=\exp(2\pi\mathrm i t)$. Then $Y_i=-g(i/p)H_i$ where $H_i$ is the product of $g(i/p^s)$ for $s\ge2$ through the last active digit. On the band

$$
\mathcal B=[e^{10\alpha LM},\thinspace N e^{-10\alpha L}]
$$

we shall use the following facts on any subinterval. Endpoints in prime integrals may be included or excluded.

* In a product of up to four signs we may replace each first wave $g(i/p)$ by its Fejér mean of degree $Q=\lfloor L^{100}\rfloor$ with total integrated absolute error $O(L^{-30})$. A mean of degree $Q_0=\lfloor L^{2/5}\rfloor$ instead costs $O(M/Q_0)$. Both are bounded by one, with odd nonzero frequencies $m/2$ only, coefficients $b_m$ satisfying $b_{-m}=\overline{b_m}$, $|b_m|\ll1/|m|$ and $|b_1|$ bounded below.
* Write $R=N e^{-3\alpha L}$. For any real $A$ with $R\le |A|\le N^3/2$, the integral of

$$
\mathrm e(A/(2p)) \prod_{\nu=1}^t H_{i_\nu}(p),\qquad 0\le t\le4,
 \tag{7}
$$

is $O(L^{-30})$ on any such subinterval, also for repeated indices. Below $2\sqrt N$ this holds on all dyadic pieces $(P,2P]$ with $|A|/(2P)\ge P^{.45}$ even without $|A|\ge R$.

Here are justifications with the required uniformity. For the first wave, (6) of the sharp gap proof transfers any fixed polynomial number of harmonics up to $L^{201}$, with arbitrary fixed inverse powers of $L$ for the errors. Their nonconstant integrals in $dx/x$ for $i/x$ are $O(e^{-10\alpha L})$ by substitution and integration by parts. The distribution modulo two therefore charges any neighborhood of the jumps of width $u\ge L^{-80}$ by $O(u)$. Indeed interpolate the indicator of the doubled neighborhoods linearly to zero before three times the width, then take the Fejér mean of degree $\lfloor L^{200}\rfloor$. The uniform error is $O(u^{-1}L^{-200}M)$ by the first moment of the kernel. The indicator can be majorized by adding that error. The kernel of degree $q$ is bounded, up to an absolute factor, by $\min(q+1,1/((q+1)|x|^2))$ for $|x|\le1$ by the geometric series. Thus the Fejér error at distance $u$ from a jump is $O(\min(1,1/(qu)))$. Summing dyadically down to $L^{-80}$ proves the first assertion.

For (7) above $2\sqrt N$ only the first phase occurs. Use (6) of the sharp gap proof and the same integral estimate with $|A|/p\ge e^{7\alpha L}$. Below $2\sqrt N$ use (3) of that proof for smooth phases. On a dyadic piece set $\ell=\log P$, $Z=\ell^3/L^2$, $J=\lfloor\log(N+N/L)/\ell\rfloor$. Split once per row if necessary at the last digit's transition. Smooth the remaining waves $g(i/p^s)$ to degree $\lfloor L^{2000}\rfloor$ as for the square wave in [the moving parity proof, §1](2026-12-11-doubled.md), averaging in a radius $L^{-500}$ before truncation. The error outside the jump neighborhoods is $O(L^{-500})$, and each resulting factor has supremum at most $1+O(L^{-500})$. By the jump count in the sharp gap proof §3 the total error is $O(L^{-100})$, replacing its $10,20$ by $500,1000$. Explicitly for $i/P^s\le P^{.9}$ on the active part the preimage count is $O(L^{-500}P+P^{.9})$ by variation of $i/x^s$ or summing the inverse images around each integer $r\ge1$ of lengths $O(PL^{-500}/(sr))$ with $\sum 1/r=O(1+s)$ since the range of active integers spans a ratio $O(2^s)$. Otherwise apply (3) of the sharp gap proof at harmonics through $L^{1000}$ to the smoothed enlarged indicator. These losses allow the $O(L^2)$ digit-piece count and conversion to $\mu$. Total Fourier coefficient sums are at most $\exp(O(J\log M))$. Since $Z/J\gg\ell^4/L^3\gg M^4$ and $Z\gg L^{1/4}$, (3) absorbs this cost. The first coefficient in every term is $A/2$, giving the required size independently of all higher terms. Its lower bound in the case $|A|\ge R$ follows from $P\le2\sqrt N$. Partial summation gives the asserted $\mu$-estimates.


## 3. A constraint on four nearby terms

Let $\Delta=L^{-\gamma/2}$ and $\Delta\le\delta\le1/2$. Suppose four distinct indices have

$$
r=i_1+i_2-i_3-i_4,\qquad |r|\le N^{1-\delta}.
$$

Order each pair so $d=i_1-i_2>0$ and $e=i_3-i_4>0$. We prove that some coprime positive integers $a,b$ satisfy

$$
ab\ll 1/\delta,\qquad |b d-a e|\le 4R.                              \tag{8}
$$

Expand the **first** waves on $\mathcal B$ using $Q_0$. Contributions with $|\sum m_j i_j|\ge R$ have total $o(\alpha)$ by (7). For the others $\sum m_j=0$, since $4Q_0/L=o(1)$. Write

$$
(m_1,m_2,m_3,m_4)=(z+u,z-u,-z+v,-z-v)
$$

with integers $z,u,v$ of absolute value at most $Q_0$. Then $|ud+ve|\le R+Q_0|r|\le2R$. Either $u=v=0$ or both are nonzero of opposite signs by (5). In the second case $(u,v)=t(b,-a)$ for some nonzero integer $t$ and one fixed reduced ratio $a/b$. Indeed two nonproportional choices imply $d$ or $e$ is at most $4Q_0R$ by elimination, impossible by (5). In particular $|bd-ae|\le2R$.

The total absolute coefficient mass for this second case is $\ll1/(ab)$. To see this, for an integer $n\ne0$,

$$
\sum_{z\ne\pm n}\frac1{(z+n)^2(z-n)^2}\ll\frac1{n^2}
$$

since the larger magnitude is at least $|n|$. Apply Cauchy–Schwarz in $z$ with $n=bt,at$ on the two pairs, omitting zero frequencies, and sum over $t\ne0$. All remaining $H_i$ are bounded by one, so this is also a bound for the contribution. If this case never occurs, its contribution is zero.

It remains to lower bound the terms $u=v=0$. They give the integral of

$$
G(r/p)\prod_{j=1}^4 H_{i_j}(p),\qquad
 G(x)=\sum_{z}|b_z|^4\mathrm e(zx/2).
$$

Here $c_\ast=G(0)\gg1$, $|G|\le c_\ast$, and $G(x)=c_\ast+O(|x|)$ uniformly. This function is real. Put $\beta=\log\max(1,|r|)/L$ so $\beta\le1-\delta$.

On $p>2\sqrt N$ this contribution equals

$$
c_\ast\left(1-\max(\beta,1/2)\right)+O(\alpha).
$$

Indeed $H_i=1$ there. For $r\ne0$ use (6) of the sharp gap proof to replace the sum by the integral. The range $p\le |r|$ costs $O(1/L)$ by integrating each harmonic, and above $|r|$ the error in using $G(0)$ costs $O(1/L)$ as well. The truncation at the upper end of $\mathcal B$ costs $O(\alpha)$. For $r=0$ the same assertion follows from the mass alone.

If $\beta\ge3/10$, on $p\le \min(2\sqrt N,N^{2\beta/3}/4)$ the integral is negligible by (7), with $A=zr$. Indeed $|r|/(2P)\ge P^{.45}$ on pieces meeting this range. Thus the loss from the lower range is at most

$$
c_\ast\max(0,1/2-2\beta/3)+O(1/L).
$$

The difference from the positive main term is $\gg\delta$. This follows on $[.3,.5]$ from $2\beta/3\ge.2$, on $[.5,.75]$ from $1/2-\beta/3\ge.25$, and above $.75$ from $1-\beta\ge\delta$.

If $\beta<3/10$, on $N^{.34}<p\le N^{.38}$ we have $G(r/p)=c_\ast+o(1)$ and exactly the second waves remain in the $H_i$. Their product has integral bounded below by $-O(1/(ab))-o(1)$, with the first error omitted if there is no second case. For detail, expand $g(i/p^2)$ to the same degree $Q_0$. The jump and Fejér bounds of §2 apply since $i/P^2\gg P^{.45}$ on these pieces, using (3) of the sharp gap proof on each nonconstant harmonic. Terms with $|\sum m_j i_j|\ge R$ are negligible by that same estimate since $R/(2P^2)\gg P^{.45}$. For the remaining terms the same integer frequencies are possible as for the first waves. The second case again costs $O(1/(ab))$, and the first case gives $G(r/p^2)=c_\ast+o(1)$. On all the rest below $2\sqrt N$ use $-c_\ast$ as a lower bound. This leaves a fixed positive margin from the indicated band of width $.04$ in $\log p/L$.

Combining, the integral in (6) is bounded below by $c\delta-O(\alpha M+M/Q_0)-O(1/(ab))$ for some absolute $c>0$, with the last term omitted in the absence of the second case. This includes the mass outside $\mathcal B$. As $\alpha M+M/Q_0=o(\Delta)$, (6) forces the second case and (8).

Consequently, counting ordered quadruples with repetitions allowed, we have

$$
\operatorname{card}\lbrace|i_1+i_2-i_3-i_4|\le N^{1-\delta}\rbrace
 \ll k^2(1+\log(1/\delta))/\delta.                                   \tag{9}
$$

For distinct entries choose the first pair and the integers in (8). There are $O((1+\log(1/\delta))/\delta)$ possible integer pairs by summing $1/a$. The other sum is known to within $N^{1-\delta}$ and the other difference to within $4R$, so (5) determines both entries uniquely up to their order. A repeated entry on opposite sides forces equality of the remaining entries. For a repeat on one side choose that index and one opposite entry, then (5) leaves at most one possibility. This gives $O(k^2)$ more.

## 4. A fourth moment throughout the moving range

Take $\mathcal P=[e^{10\alpha LM},N^{1-2\Delta}]$ on primes and let $U=\sum_i Y_i$. We claim

$$
\int_{\mathcal P} U^2\thinspace d\mu\ge k(1-O(\Delta))-O(k^2/L^2),\qquad
 \int_{\mathcal P} U^4\thinspace d\mu\ll k^2 M^6.                              \tag{10}
$$

For two distinct indices expand the first waves to $Q$ as in §2. As before all terms except $|m i+l j|<R$ are negligible. The exceptional terms are on one rational line, since two independent vectors would force $i\le2QR$ by elimination. In a reduced pair the entries have opposite signs, unequal magnitudes by (5), and both magnitudes $\gg L$, because $i,j$ are within $N/L$ and $R=o(N)$. Thus their multiples have total absolute coefficient $O(L^{-2})$. This proves the first assertion by keeping the diagonal and using $\alpha M=o(\Delta)$.

For the fourth moment partition $\mathcal P$ by

$$
2\delta\le1-\log p/L<4\delta,\qquad \delta=2^j\Delta,\quad j=0,1,\ldots
$$

stopping once the band is covered. For a fixed odd $m$ with $|m|\le Q$ consider

$$
U_m=\sum_i\mathrm e(mi/(2p))H_i(p).
$$

In the integral of $|U_m|^4$ the terms with $|r|\le N^{1-\delta}$ cost $O(\delta)$ each, by the mass of the strip. All others cost $O(L^{-30})$ each. Indeed for $P\le2\sqrt N$ the first phase has $|mr|/(2P)\gg P^{.45}$ when $\delta\le1/4$. For $\delta>1/4$ use $P\le N^{1-2\delta}$, giving $|mr|/(2P)\ge N^\delta/2\gg P^{.45}$. So (7) covers the lower pieces. Above $2\sqrt N$ integrate the first phase as in §2, now using $|mr|/p>N^\delta$. By (9) the strip costs $O(k^2(1+\log(1/\delta)))$ in the fourth moment. There are $O(M)$ strips, so the fourth moment for $U_m$ is $O(k^2 M^2)$. The triangle inequality in $L^4$ and $\sum_m |b_m|\ll M$ give the stated bound after Fejér replacement. The replacement alters the integral of the fourth power by $O(k^4 L^{-30})$ by §2.


## 5. Charging corrections to the small primes

Put $V=\sum_i s_i$ and $E=\int_{p\le e^{\alpha L}} V^2\thinspace d\mu$. The integrated cost of correcting the moving sum satisfies

$$
\int_{\mathcal P}|V-U|\thinspace d\mu\ll \sqrt{\alpha E}+k/L.                 \tag{11}
$$

In fact on the entire range $p>e^{\alpha L}$ the negative part of $V-U$ has integral at most $2k e^{-\alpha L/2}/L$. The integral of $V-U$ on that entire range is at most $O(k/L)$ plus the absolute integral of $V$ below the cutoff by (4) and (5). Use Cauchy–Schwarz on the latter and the mass $O(\alpha)$. It matters here that (11) charges the omitted primes at the upper end as well.

Pointwise for $T>0$,

$$
V^2\ge U^2-2T|V-U|-U^4/T^2.
$$

This follows by splitting at $|U|=T$. Integrate on $\mathcal P$ and add $E$ on its disjoint small-prime range. Completing the square in $\sqrt E$ gives

$$
E+\int_{\mathcal P} V^2\thinspace d\mu
 \ \ge\ k-O\negthinspace\left(k\Delta+k^2/L^2+\alpha T^2+Tk/L+k^2M^6/T^2\right).
$$

Take $T=\sqrt k M^{3/2}\alpha^{-1/4}$ for $k\ge1$. Since $k\le L$ the error is $O(k\Delta M^3)$.

There is one more disjoint range. For odd $1\le j\le\sqrt L$ use the primes

$$
(N+N/L)/(j+1)<p\le N/j.
$$

They lie above $N^{1-2\Delta}$ and have exponent exactly $j$ throughout the window. Their total $\mu$-mass is $\gg M/L$. Indeed partial summation using the prime number theorem with arbitrary log power error as in (6) of the sharp gap proof gives the sum of $\log(1+1/j)-\log(1+1/L)$ over these $j$, divided by $L$, up to $O(1/L)$. Outside a union of mass $\le k e^{-\alpha L/2}/L$ all these signs are positive, so this part contributes $\gg k^2 M/L$ to the squared norm. But by (4) the full integral of $V^2$ is at most $k+O((k+k^2)/L)$. Thus $k\ll L\Delta M^2$, which is $o(L)$. We may take the smaller of the actual count and $\lfloor L\rfloor$, proving (2). On $[e^j,e^{j+1}]$ use $O(j)$ windows of this sort. Summation gives (3).

At $4,5,7$ the splits are $(2,3),(5,6),(35,36)$. Only the last has $S_i=0$. No four distinct known solutions exist on which to test (8). It would be invalid to assert (9) for arbitrary evenly spaced indices without the other hypotheses. For instance $k$ terms of an arithmetic progression have $\gg k^3$ equal pair sums counted with multiplicity by Cauchy–Schwarz. This remains true for spacing of order $N/L^2$ and $k\asymp L$ in the window, despite that spacing satisfying (5).
