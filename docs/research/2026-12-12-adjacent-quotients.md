# An analytic cutoff and restrictions on the multiplier

**PRO-11. Unconditional.** For every integer $n\ge 250\thinspace000\thinspace000\thinspace000\thinspace000$, at least one of $n!+1$ and $(n+1)!+1$ is nonsquare. This lowers the analytic cutoff in [C5.10](../../ai/C5.10.md) by a factor of four. Moreover, at any adjacent pair other than $(4,5)$ the starting index has at least two distinct odd prime factors or is divisible by eight and has an odd prime factor.

These conclusions use no unverified prefix search. The first is analytic. The second uses the published computation through $10^9$ for the small starts.

## 1. Analytic cutoff

Write $L=\log n$, $r=15+(6/5)\log(L/\log(10^9))$. For adjacent Brown indices the [regulator bound (3)](2026-12-12-regulator-gap.md) with $R=n+1$ applies, since $B=\log(R-1)=L$ and $n\ge10^9$. Using $\operatorname{sf}(R)\le n+1$ and $h_K\ge1$ it requires

$$
\sqrt n < 215 r^2 L \sqrt{1+1/n}\left(\tfrac14\log(n+1)+\log 2\right).
$$

At $n_0=25\cdot10^{13}$ the left side exceeds $15\thinspace800\thinspace000$. The right side is below $15\thinspace560\thinspace000$ by $L<33.16$, $r<15.58$, $\log(n+1)<33.161$, $\log2<.70$ and $\sqrt{1+1/n}<1.00001$. The logarithm bounds follow for example by the rational series in the [quarter estimate](2026-12-12-quarter.md). The right side divided by $\sqrt n$ decreases. Its logarithmic derivative with respect to $L$ is at most $(2+12/(5r))/L-1/2<0$ since $\log(n+1)\ge L$. This proves the cutoff.

## 2. A denominator test that applies below the cutoff

For integers $n\ge10^9$, $n+1\le R\le(n/14)^2$, suppose $x^2=1+n!$, $y^2=1+R n!$ for positive integers $x,y$. The [full-exponent argument](2026-12-12-full-exponent.md) applies, since $2L\le\sqrt n/45$. Neither ratio $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ can be a unit. Otherwise the logarithm $H$ of the least unit greater than one satisfies

$$
\frac{n(L-1)}{24}<\frac{\log n!}{24}<H
 \le\sqrt R\left(\tfrac14\log R+\log2\right)
 \le\frac{n}{14}\left(\tfrac12 L+\log 2\right),
$$

which is impossible for $L>20.72$. Here we used the [class number bound](2026-12-12-regulator-gap.md#5-exceptional-cases-and-the-class-number) and the elementary integral lower bound for $\log n!$.

In the notation of the [four cells](2026-12-12-cross-factors.md#application), the two traces are

$$
\operatorname{Tr}\gamma_+=4qD^2/k-2,\qquad
 \operatorname{Tr}\gamma_-=4pC^2/\ell-2,\qquad k\ell=R-1.
$$

These identities are algebraic, as shown in [§2 of the Dirichlet argument](2026-12-12-dirichlet-gap.md#2-additional-restrictions-on-the-cells). In particular $k$ and $\ell$ can **neither** divide four, since an integral trace and norm one give a unit.

If a prime divides both $k$ and $\ell$, it divides both $(y-x)/2$ and $(y+x)/2$, hence $x$ and $y$. Such a prime exceeds $n$, impossible since its square would divide $R-1<n^2$. Therefore $R-1$ must factor into two coprime integers neither dividing four. Equivalently, writing $R-1=2^e u$ with $u$ odd, $u$ has at least two distinct prime factors or $u>1$ and $e\ge3$. For $R=n+1$ this gives the stated restriction. The only adjacent pair starting below $10^9$ is $(4,5)$ by [P2.1](../../ai/P2.1.md).

This also excludes all simultaneous squares for prime-power $R-1$ in the displayed range of §2. It does not exclude other possible adjacent pairs between the published search and the analytic cutoff, or an isolated large Brown index.

The finite input is B. C. Berndt and W. F. Galway (2000), [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$, *Ramanujan Journal* 4, pp. 41–42, p. 41 near (2). The computation was not rerun. Analytic sources with page and theorem numbers are recorded in the two proofs linked above.
