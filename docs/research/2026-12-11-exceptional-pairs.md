# Large-sieve control of intervals with too little modulus

Let $X$ be large, $L=\log X$, $R=L^{3/4}$. For $X\le n<2X$, write $F=n!=Ds^2$ with $D$ squarefree. Let $W'$ be the product of the full blocks $p^{v_p(F)}$ for odd primes $p\le n$ which have odd valuation or $(-D/p)=-1$. Put

$$
\mathcal E=\lbrace n: 4W'(W'+1)\le F\rbrace.
$$

These are precisely the integers at which the first strict size test of B5.20 fails. A Brown solution with square upper neighbor $(m+1)/2=t^2$ must have its index in $\mathcal E$ by [B5.20](../../branches/B-order-descent.md). Indeed every odd prime $p\mid t$ has even exponent and $-U_p(n)\equiv4(t/p^{v_p(t)})^2$ modulo $p$, with $U_p(n)$ defined below. Hence $W'\mid t^2-1$. No square at all is required for membership.

**Theorem.** For any interval $I\subseteq[X,2X)$ of $Z\ge1$ consecutive integers,

$$
|\mathcal E\cap I|\ll Z^{3/4}\exp(CR)                            \tag{1}
$$

for an absolute $C$. The same conclusion holds if we replace the condition defining $\mathcal E$ by $\log W'\le\tfrac12\log F+C_0 nR$ with a fixed constant $C_0\ge0$, with constants allowed to depend on $C_0$. This improves B5.22, including when no Brown pair is present. For fixed $\epsilon,\gamma>0$ the exceptional count is $O_{\epsilon,\gamma}(Z^{3/4+\epsilon})$ whenever $Z\ge X^\gamma$. It does not improve the count for actual Brown indices, which is already polylogarithmic.

## 1. A pairing argument

Write $e_p(n)=v_p(n!)$, $U_p(n)=n!/p^{e_p(n)}$, $w_p=\log p/p$ and $\chi_p$ for the Legendre symbol. For the larger exceptional set, the total mass in the even-valuation negative symbols satisfies

$$
\sum_{\substack{3\le p\le n,\ 2\mid e_p(n)\cr \chi_p(-U_p(n))=-1}}
      w_p \le A R                                                  \tag{2}
$$

for a constant $A$ depending at most on $C_0$. Indeed the odd-valuation blocks at odd primes carry $\tfrac12\log F+O(nR)$ by the sharpened A7.9 law. At even exponents $(U_p(n)/p)=(D/p)$ in Legendre notation. Replacing $e_p(n)/n$ by $1/p$ costs $O(1)$ after multiplying by $\log p$ and summing, since the first floor has total error $O(\vartheta(n)/n)$ and the higher floors cost at most $\sum_p\log p/(p(p-1))$. Here and below prime sums use the [prime number theorem](https://dlmf.nist.gov/27.2#E3).

We may assume $Z\ge\exp(KR)$ for an arbitrarily large fixed $K$, since the other case follows trivially by increasing $C$. Choose a large fixed $B>20(A+1)$. Take $K>10(B+1)$ so large that uniformly at all these indices the entire prime band

$$
P_0=\sqrt Z <p\le P_1=\sqrt Z\thinspace e^{BR}
$$

lies above the sharpened cutoff $Y=\exp(C_1(\log n)^{3/4})$ of the digit estimate and below $n^{2/3}$. Increase $K$ if necessary and use $Z\le X$. By the sharpened A7.8 estimate at frequency $1/2$ and the weight transfer just given, on the whole band

$$
\sum_{2\mid e_p(n)}w_p=BR/2+O(1).
$$

Use the elementary estimate $\sum_{p\le t}\log p/p=\log t+O(1)$, as in A5.14. Sharpened here means the cumulative Fourier argument in [A7.12–14](2026-12-11-budgeted-digits.md). The same proof with the older $R=L^{3/4}(\log\log L)^{1/4}$ uses A7.8 directly.

Let $H=\lfloor Z^{1/4}/L^3\rfloor$. For a pair of exceptional integers $n,n+h$ in $I$, $1\le h\le H$, put $P_h(x)=\prod_{i=1}^h(x+i)$. Then

$$
T_h(n)=\sum_{P_0<p\le P_1}w_p\thinspace\mathbf1_{2\mid e_p(n)}\chi_p(P_h(n))
       \ \ge\ BR/4 .                                              \tag{3}
$$

Primes crossing a multiple between $n$ and $n+h$, that is, dividing $P_h(n)$, have total weight $\le h\log(2X)/P_0=o(1)$. Else the exponents agree and $\chi_p(P_h(n))=\chi_p(-U_p(n))\chi_p(-U_p(n+h))$. At every remaining even-valuation prime this is $+1$ except possibly on weight $2AR$ by (2). The loss is at most twice that weight, proving (3).

## 2. A large sieve with one change of sign

Fix $h$ in that range and take any dyadic piece $(P,2P]$ of this band, allowing a shortened final piece. Write

$$
(-1)^{e_p(n)}
  =(-1)^{\lfloor n/p\rfloor}\delta_p(n),\qquad
 \delta_p(n)=(-1)^{\sum_{j\ge2}\lfloor n/p^j\rfloor}.
$$

For each $p$ there is **at most one change** of $\delta_p$ on $I$, since $p^2>Z$ and all the jumps for $j\ge2$ occur at multiples of $p^2$. Thus the summand without $w_p$ is one half the sum of two functions of period $2p$, with a possible sign on the second changing once. The periodic functions are

$$
g_p(n)=\chi_p(P_h(n)),\qquad
 b_p(n)=(-1)^{\lfloor n/p\rfloor}g_p(n).
$$

Expand these periodic functions in additive characters at frequencies $a/(2p)$ modulo 1 with normalized coefficients. For distinct $p$ the only shared frequencies are 0 and $1/2$. Each shared coefficient of either function is $O(h\log p/\sqrt p)$. In detail $h<p$, so $P_h$ has $h$ distinct simple roots modulo $p$. Its complete multiplicative-character sum with arbitrary additive twist is $O(h\sqrt p)$ by the mixed Weil bound used in B8.32. For $g_p$ the frequency $1/2$ cancels between the two periods. For $b_p$ it is the constant coefficient which cancels, leaving $p^{-1}\sum_{a=0}^{p-1}(-1)^a g_p(a)$ at $1/2$. The alternating weight on $[0,p-1]$ has Fourier coefficient sum $O(\log p)$ modulo $p$ by the geometric series and harmonic summation at the half-integral frequency. This proves the claimed bound. With $p>P_0$ it is $O(L^{-2})$ uniformly, so even after arbitrary sign changes the shared contributions across the entire band are $o(BR)$.

All other frequencies in a piece are separated modulo 1 by at least $1/(8P^2)$. For any subset of the primes of the piece, take the remaining frequencies in their expansions, with coefficients $c_\theta$ already multiplied by $w_p$ and any fixed signs. For either family one has

$$
\sum_{n\in I}\left|\sum_\theta c_\theta\mathrm e(\theta n)\right|^2
 \ll (Z+P^2\log(2P))\sum_\theta |c_\theta|^2,\qquad
 \mathrm e(x)=\exp(2\pi i x).
$$

Indeed expand and bound each geometric sum at a frequency difference $t$ by $\min(Z,1/(2\Vert t\Vert))$, with the diagonal interpreted as $Z$. The separation bounds the absolute row sums of this matrix by the indicated factor, and $2|uv|\le |u|^2+|v|^2$ suffices. By Parseval the coefficient square sum is $\le\sum w_p^2$ on the selected primes.

For the possibly changing signs, order the primes by their change times, putting the ones with no change last. At each $n$ their sum is the sum with initial signs minus twice some prefix with the initial signs. Pad the list with zeros to a power of two. Any prefix is a disjoint union of at most $O(L)$ aligned dyadic blocks. Cauchy–Schwarz bounds its square by $O(L)$ times the sum of squares over **all** blocks of all scales. At each scale the preceding mean-square bound adds by disjointness of the primes. Thus allowing changes costs at most $O(L^2)$ in the mean square. This argument also bounds the maximum over prefixes, without any dependence assumption on the changes.

Since $\sum_{P<p\le2P}w_p^2\ll L^2/P$, the mean-square sum on one piece for the unshared part is

$$
\ll L^5(Z/P+P)\ll L^5\sqrt Z\thinspace e^{BR}.
$$

There are $O(L)$ pieces. Using Cauchy–Schwarz once more, the number of $n$ in $I$ satisfying (3) at **this** $h$ is at most $\sqrt Z\exp(O_B(R))$. All estimates are uniform in the indicated $h$. The complete mixed bound used here is the one in M. Z. Garaev, F. Luca and I. E. Shparlinski, [*Character sums and congruences with n!*](https://arxiv.org/pdf/math/0403422#page=5), §2, proof of Theorem 1, pp. 4–5 of the preprint, Trans. Amer. Math. Soc. 356 (2004), 5089–5102, [DOI](https://doi.org/10.1090/S0002-9947-04-03612-8). Use $k=h,m=0,K=h+1<p$, constant polynomial phase and every linear twist.

## 3. Counting pairs

Let $E$ count the exceptional indices in $I$. Splitting into $\lceil Z/H\rceil$ consecutive pieces of length at most $H$, the number of unordered pairs at distance between 1 and $H$ is at least

$$
\tfrac12(E^2/\lceil Z/H\rceil-E)
$$

by Cauchy–Schwarz. The preceding section bounds the same number from above by $H\sqrt Z\exp(O_B(R))$. Thus

$$
E\ll Z/H+Z^{3/4}\exp(O_B(R)),
$$

proving (1). In particular the stronger first-modulus test is usable at all but $X^{3/4+o(1)}$ integers through $X$, by summing dyadic intervals. A small exceptional set still need not miss any hypothetical solutions. The proof uses no distribution of actual Brown indices, abc, zero hypothesis or class-group heuristics.

For controls, $n=7$ gives equality with $W'=35$, while $n=6$ gives $W'=5$ and the strict inequality $4W'(W'+1)<F$ without a solution. The known solutions at 4 and 5 are outside the exceptional set.
