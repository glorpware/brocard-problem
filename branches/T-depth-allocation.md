# Small-prime powers, allocation and the radical of smooth neighbours

Write $b=a+1$, $B=ab$, $R=\operatorname{rad}(B)$, $u=v_2(n!)-2$, $v=v_3(n!)$ and $D=2^u3^v$. Require $D\mid B$, with $n\ge8$. Put $S=\log 2+(\log3)/2=1.24245332489\ldots$. By the digit form of Legendre's formula,

$$
S n-2\log n-3\log2-\log3\le\log D\le S n.
$$

### T1.17 Same-side allocation admits a much smaller explicit abc constant

**Plain statement:** This bound is conditional on [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) at $j=4$: the explicit rational abc inequality with exponent $1+1/5$ and constant $K_4$, where $K_j=2^{2^{2^{12j+90}}}$. It was announced without a published proof, the released archive states it with a proof placeholder, and this project assumes it. Under it, if $B$ is $n$-smooth and the powers of 2 and 3 divide the same neighbour, then $n<17\log_2K_4$. The earlier bound for an unrestricted allocation was $70\log_2K_8$ (E1.40, conditional on E1.43 at $j=8$). Thus, under E1.43, all candidates left between these bounds have opposite allocations.

**Proof idea:** Same-side allocation implies $D\le b$. At $j=4$ and $c=1.00000075$, E1.43 applied to the adjacent triple gives $\log b\le\log K_4+(6/5)\vartheta(n)<\log K_4+(6/5)cn$. At $n\ge2^{20}$ the displayed digit error costs less than $0.00004n$. Since $S>1.24245$ and $1.24245-0.00004-1.2c>\log2/17$, the bound follows. Smaller $n$ satisfy it immediately. With $j=3$ the slope $5/4$ already exceeds $S$. [Platt–Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2)

### T1.18 Which primes are missing, and which can repeat?

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 only skimmed it; no step was found wrong and none was checked in full.

**Plain statement:** Fix $c>0$ and allow the largest prime divisor of $B$ to be as large as $y=cn$. Put $P_y=\prod_{p\le y}p$ and $X=B/(R D/6)$. This last integer counts all prime powers beyond those forced in the excess by $2,3$. Under ordinary abc, uniformly along such pairs as $n\to\infty$,

$$
\log(P_y/R)+\log X \le(c-S+o(1))n .
$$

For fixed $0<\alpha<\beta\le c$, the primes of $(\alpha n,\beta n]$ that occur **exactly once** in $B$ have total log weight at least $(\beta-\alpha-c+S-o(1))n$. In particular, if $c>1$ then at least $(S-1-o(1))n/\log n$ distinct primes $>n$ occur exactly once whenever the largest prime stays below $cn$. At $P^+(B)=(S+o(1))n$, both the missing-prime weight and all extra repetitions cost $o(n)$. This constrains the relaxed problem near its minimum possible smoothness bound.

**Proof idea:** Write $m=\log(P_y/R)\ge0$ and $x=\log X\ge0$. At any numerical abc exponent $1+\epsilon$ the excess inequality gives the exact budget

$$
(1+2\epsilon)m+x<2\log K_\epsilon+(1+2\epsilon)\vartheta(y)-\log(D/6).
$$

Use the prime number theorem for $y=cn$, take the upper limit for fixed $\epsilon$, and then send $\epsilon$ to zero. A missing prime in the test interval costs its log in $m$; a prime occurring at least twice there costs at least its log in $x$ once $\alpha n>3$. Subtract this joint budget from the prime weight of the interval. At the boundary, $\log R,\log E$ and $\log b$ all equal $Sn+o(n)$ for $E=B/R$: the first two follow from the budget, the third from $ab=RE$ and $a=b-1$. The radical under the neighbour carrying both powers then has log weight $o(n)$ and the other neighbour has $Sn+o(n)$. In the split case the neighbour carrying 2 has radical log weight $(\log3)n/2+o(n)$ and the neighbour carrying 3 has $(\log2)n+o(n)$. Indeed the valuation excess of each neighbour differs from its forced contribution by at most $x$ and an absolute constant.

### T1.19 A two-prime member forces large reduced exponents

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 did not open Drmota and Spiegelhofer's Theorem 1.2 (arXiv:2501.00850) or Stewart's Theorem 1.1; the deduction from Stewart's bound as quoted here looked sound.

**Plain statement:** Suppose an $n$-smooth consecutive pair has one member $x=2^u3^v$ which carries both prescribed factorial depths, so $u\ge A=v_2(n!/4)$ and $v\ge B=v_3(n!)$. Put $h=\gcd(u,v)$. Unconditionally, for every fixed $0<\delta<1/104$, for all sufficiently large $n$,

$$
h < n\exp\negthinspace\left(-\delta\frac{\log n}{\log\log n}\right).
$$

Consequently both $u/h$ and $v/h$ exceed $\exp((\delta-o(1))\log n/\log\log n)$. The ratio of the two exponents on this side cannot have bounded numerator or denominator in lowest terms. This restriction allows arbitrary sizes for $u,v$ and arbitrary $n$-smooth prime support on the other member.

**Proof idea:** Take $z=2^{u/h}3^{v/h}$. Stewart's lower bound for the greatest prime factor of $\Phi_j(z,1)$ holds uniformly here for all sufficiently large $j$. Its threshold depends only on $\omega(z)=2$ and the discriminant of $\mathbb Q(z)=\mathbb Q$. If the other member is $x-1$, use $j=h$; for $x+1$, use $j=2h$, since $\Phi_{2h}(z,1)$ divides $z^h+1$. Thus for large $h$, $n> h\exp(\log h/(104\log\log h))$. If $h\ge n\exp(-\delta\log n/\log\log n)$ along an unbounded sequence, the inequality first gives $h<n$, then $\log h/\log\log h=(1+o(1))\log n/\log\log n$. Substitution contradicts $\delta<1/104$. Bounded $h$ already satisfies the bound. Finally $A\sim n$ and $B\sim n/2$. [Stewart, Theorem 1.1](https://doi.org/10.1007/s11511-013-0105-y)

**When the depth bounds are exact up to fixed additive offsets.** Write $u=A+i$, $v=B+j$ for fixed nonnegative $i,j$, and let $s_q(n)$ be the sum of its base $q$ digits. Legendre's formula gives

$$
u-2v=s_3(n)-s_2(n)-2+i-2j.
$$

Away from equality the common power index divides the nonzero right side, hence is $O_{i,j}(\log n)$. At equality the side is $2^i3^j Q_n=12^{B+j}$, where $Q_n=2^A3^B$. **For every fixed $i,j$ equality occurs for infinitely many $n$.** Indeed Drmota–Spiegelhofer's Theorem 1.2 realizes every sufficiently large comparable pair $(k,k+2-i+2j)$ of binary and ternary digit sums. For all sufficiently large such $n$, *both* adjacent integers $2^i3^jQ_n-1$ and $2^i3^jQ_n+1$ have greatest prime factor divided by $n$ tending to infinity along this subsequence. Apply Stewart at $B+j$ and $2(B+j)$, with $B\sim n/2$. Thus each fixed same-side CRT multiplier supported on 2 and 3 admits an infinite unconditional family of robust exclusions. The nonzero digit differences explain precisely where this perfect-power reduction loses its large index. [Drmota and Spiegelhofer, Theorem 1.2 and §1.1.1](https://arxiv.org/html/2501.00850v1) · [Stewart, Theorem 1.1](https://doi.org/10.1007/s11511-013-0105-y)
