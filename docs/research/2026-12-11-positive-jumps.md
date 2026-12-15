# Quadratic fields admitting a factorial norm must have large discriminant

## 1. Statement

Here is a **pointwise**, unconditional restriction. For any fixed $\epsilon>0$ there is $c_\epsilon>0$ such that, for all sufficiently large $n$ and **every nonprincipal primitive quadratic character** $\chi$ of conductor $q\le n^{4-\epsilon}$,

$$
\sum_{\substack{p\le n,\ p\ {\rm odd}\cr v_p(n!)\ {\rm odd}\cr \chi(p)=-1}}
 \frac{\log p}{p}\ \ge c_\epsilon\log n.                    \tag{1}
$$

The sum runs over primes. In particular every quadratic field admitting an integral ideal of norm $n!$ has absolute discriminant $>n^{4-\epsilon}$. Indeed at such an odd prime the ring of integers modulo $p$ is the field of $p^2$ elements since the discriminant is a nonsquare. For an integral ideal $I$ put $V=\mathcal O/I$. Each layer $p^j V/p^{j+1}V$ is a vector space over that field, so the exponent of $p$ in $|V|$ is even. This does not assume that the norm comes from a principal ideal.

Suppose $m^2=n!+1$, $a=(m-1)/2$, $b=(m+1)/2$. For the squarefree part $\operatorname{sf}$ this implies, for every fixed $\epsilon>0$ and all sufficiently large solutions,

$$
\operatorname{sf}(a)> n^{4-\epsilon},\qquad
 \operatorname{sf}(b)=1\quad\text{or}\quad
 \operatorname{sf}(b)> n^{4-\epsilon}.                        \tag{2}
$$

For $a=k u^2$ take the character of $\mathbb Q(\sqrt{-k})$. At every odd prime of odd valuation in $n!$, either $p\mid k$ or $p\mid b$, whence $-ku^2\equiv1\bmod p$ in the second case. For $b=k u^2$ with $k>1$ use $\mathbb Q(\sqrt k)$ and $k u^2\equiv1\bmod p$ when $p\mid a$. The conductor in each case is at most $4k$. Apply (1) with a smaller $\epsilon$. In fact the same argument applies to any positive coprime split $ab=n!/4$ passing these [B5.6](../../branches/B-modular.md) rows at every odd prime $p$ of odd factorial valuation. Require $b$ to be a quadratic residue when $p\mid a$, and $-a$ a quadratic residue when $p\mid b$. For example when $a=k u^2$ and $p\mid b$, the required condition is that $-a$ be a square modulo $p$.

The point of the exponent four is the Burgess range. The step giving access to this range is to use the **positive part of a limiting Euler product**. Ignoring the quadratic zero case, the character is forced to be $+1$ on half of the weighted prime mass on every fixed logarithmic band. Thus signed prime mass has a nonnegative weak limit throughout $(0,1)$. Once we know this, ordinary character cancellation on long intervals rules out even a little extra positive bias near the top. But the parity of $\lfloor n/p\rfloor$ oscillates independently of the character in a thin fixed band near the top, and forces a large extra bias.

## 2. A support obstruction for the Euler product

Write $L=\log n$ and $\mathrm e(t)=\exp(2\pi i t)$. Suppose along some sequence $n\to\infty$ we have real Dirichlet characters $\chi=\chi_n$ and constants $0<\gamma,\sigma<1$ such that, uniformly for $X\ge n^{1-\gamma}$ and intervals $J$ containing at most $X$ integers,

$$
\left|\sum_{j\in J}\chi(j)\right|\ll X n^{-\sigma}.           \tag{3}
$$

In fact only subintervals of $[1,X]$ with $n^{1-\gamma}\le X\le4n$ are needed. Take $X$ twice the dyadic scale in the support lemma, and $X=2P/v$ in the prime sums. Consider the signed measures on the nonnegative axis

$$
\rho_n=\sum_p\chi(p)\frac{\log p}{pL}\thinspace\delta_{\log p/L}.
$$

Along a subsequence $\rho_n$ converge against compactly supported continuous functions to $g(t)\thinspace dt$ with $|g|\le1$. Indeed the unsigned measures with $\chi$ replaced by 1 converge to Lebesgue measure by the prime number theorem and partial summation, including near 0 where the mass on $[0,\tau]$ is $O(\tau)$ by $\sum_{p\le x}(\log p)/p\ll\log x$. Compactness follows by diagonal selection on a countable dense set of tests on bounded intervals, and the limit is dominated by Lebesgue measure. One can equivalently take limits of the positive and negative parts on intervals with rational endpoints and use their Lipschitz cumulative functions. In particular all bounded intervals are continuity sets.

**Support lemma.** If $g\ge0$ almost everywhere on $(0,1)$, then $g=0$ almost everywhere on $(1-\gamma,1)$.

For the proof put $s_0=1+1/L$ and, for real $\xi$,

$$
B_n(\xi)=\frac{L(s_0+i\xi/L,\chi)}{L(s_0,\chi)}.
$$

Here $L(s,\chi)$ denotes the Dirichlet series, to distinguish it from $L=\log n$. Use only its absolutely convergent Euler product. Its denominator is positive and at least $1/\zeta(s_0)\gg1/L$. The logarithm given by the prime expansion is

$$
\log B_n(\xi)=
 \int_0^\infty \frac{(e^{-i\xi t}-1)e^{-t}}{t}\thinspace d\rho_n(t)
 +\sum_{p,\thinspace k\ge2}\frac{\chi(p)^k}{k p^{k s_0}}
                   (e^{-i\xi k\log p/L}-1).
$$

The last sum tends to zero by absolute domination, uniformly bounded for all $\xi$. The first term converges for each fixed $\xi$ by the measure convergence, continuity at zero and the exponential tail. Moreover

$$
|B_n(\xi)|\ll(2+|\xi|)^C                                      \tag{4}
$$

for an absolute $C$. Indeed $|\rho_n|([0,u])\ll u$ for all $u>0$. Bound $|e^{-i\xi t}-1|$ by $|\xi|t$ below $1/(2+|\xi|)$ and by 2 above. Dyadic summation to 1 costs $O(\log(2+|\xi|))$ in the logarithm and the remaining tail costs $O(1)$.

For any smooth $f$ supported in a compact subinterval of $(1-\gamma,1)$, (3) and partial summation give

$$
\frac1{L(s_0,\chi)}\sum_{j\ge1}\frac{\chi(j)}{j^{s_0}}
               f\left(\frac{\log j}{L}\right)=o(1).
$$

For example each intersecting dyadic interval of scale $Y$ contributes $O_f(n^{-\sigma})$ before normalization, and there are $O(L)$ intervals. On the other hand by Fourier inversion this quantity tends to

$$
\frac1{2\pi}\int_{\mathbb R}\widehat f(-\xi)
   \exp\left(\int_0^\infty(e^{-i\xi t}-1)g(t)e^{-t}\thinspace\frac{dt}t\right)d\xi, \tag{5}
$$

where $\widehat f(\xi)=\int f(t)e^{-i\xi t}\thinspace dt$. Interchange before the limit uses absolute convergence, and passage to the limit follows from (4) and rapid decay.

If $g\ge0$ on $(0,1)$ but has positive mass on $(1-\gamma,1)$, choose $0\le f\le1$ as above identically one on a closed interval with positive mass in its interior. Choose a smaller closed subinterval $I$ in that interior having positive mass and $b>0$ with $I+[0,b]$ still inside the plateau. We show that (5) is **strictly positive**.

First cut its inner measure off at $t=\tau>0$. This recovers (5) as $\tau\downarrow0$ by the same uniform polynomial estimate as in (4). Write $\nu(dt)=g(t)e^{-t}dt/t$. At the cutoff, the integral is the integral of $f$ against the convolution of the two measures

$$
\mathcal P(\mu)=e^{-\mu(\mathbb R)}
       \sum_{j\ge0}\mu^{\ast j}/j!,\qquad
 \mu=\nu| _ {[\tau,1)}\quad\text{and}\quad\mu=\nu| _ {[1,\infty)}.
$$

Here $\mu^{\ast0}$ is a point mass at zero. This follows by the absolutely convergent exponential series and the Fourier formula. The second measure may be signed. However, every term of it involving even one jump is supported on $[1,\infty)$, so only its positive point mass $e^{-\nu([1,\infty))}$ can contribute. The first is a probability law. Choose $0<r<\min(\inf I,b/2)$. In the series for jumps on $[r,1)$ retain just one jump in $I$, with total mass $e^{-\nu([r,1))}\nu(I)>0$. For jumps of size in $[\tau,r)$ the expectation of the sum is $\int_{[\tau,r)}t\thinspace d\nu(t)\le r$, by the same series. At least half the mass has sum at most $b$. The laws convolve by the binomial theorem. This gives a positive lower bound independent of $\tau<r$, a contradiction. This proves the support lemma. No positivity of the original character sums or assumption about zeros is needed.

## 3. Separating valuation parity from a character

Still assume (3). Fix

$$
0<\delta<\min(1,\gamma,\sigma)/20,\qquad
 n^{1-2\delta}\le P\le n^{1-\delta}.
$$

For each fixed nonzero integer $h$, uniformly for subintervals of $(P,2P]$,

$$
\sum_{p}\chi(p)\log p\thinspace\mathrm e(h n/(2p))=o(P).              \tag{6}
$$

This holds also with $\chi$ replaced by 1. Here are details.

Let $D=n^{3\delta}$, denote arithmetic convolution by $\ast$ and split $\mu$ and $\Lambda$ into small and large arguments at $D$. Here $\mu$ denotes the Möbius function and $\Lambda$ the von Mangoldt function. With $\mathbf1$ the constant function,

$$
\Lambda=\Lambda_{\le D}+\mu_{\le D}\ast\log
 -\Lambda_{\le D}\ast\mu_{\le D}\ast\mathbf1
 +\Lambda_{>D}\ast(\mu_{>D}\ast\mathbf1).
$$

This version of Vaughan's identity follows on expanding and using $\Lambda\ast\mathbf1=\log$, $\mu\ast\mathbf1=\mathbf1_{\lbrace1\rbrace}$. After removing prime powers of exponent at least two at cost $O(\sqrt P L^2)$, it suffices to bound the expression with weight $\Lambda$. The first term vanishes. The next two have long variable $x$ and outer variable $v\le D^2$, with $vx$ in the given interval and outer coefficients bounded by $O(L)$ since $\sum_{d\mid v}\Lambda(d)=\log v$. The weight in $x$ is

$$
\chi(x)\mathrm e(hn/(2vx)),
$$

possibly multiplied by $\log x$. For the character case (3) and partial summation bound the inner sum by

$$
O_h\big((P/v)n^{-\sigma} L(1+n/P)\big)=o(P/(v L^3)).
$$

Indeed $P/v\ge n^{1-8\delta}$ and the total variation of the phase is $O_h(n/P)$. In the untwisted case the derivative of the phase on $[P/v,2P/v]$ is monotone and has magnitude comparable to $(n/P)/(P/v)$, below $1/2$ for large $n$. Thus the sum is $O_h((P/v)(P/n)L)$, again sufficient. The derivative estimate used here and below is elementary. For a monotone derivative of constant sign and magnitude in $[\lambda,1/2]$, telescope successive exponential differences using the reciprocal of $\mathrm e(f(x+1)-f(x))-1$. Its supremum and total variation are $O(1/\lambda)$ by monotonicity of the differences and integration of the derivative of the reciprocal, which is $O(t^{-2})$ in magnitude at difference $t$. End terms cost at most an absolute constant in addition.

In the last convolution split $x,v>D$ dyadically, $x\asymp U$, $v\asymp V$, $UV\asymp P$ and $U,V\ge D/2$. Complete multiplicativity absorbs $\chi$ into coefficients of magnitudes at most the divisor count $\tau(x)$ and $O(L)$ respectively. We may use $\tau(x)\ll_\eta x^\eta$ for each fixed $\eta>0$, from $j+1\le p^{j\eta}$ for all sufficiently large $p$ and a fixed loss at each smaller prime. By Cauchy–Schwarz in $x$ the square on one box is at most

$$
\ll_\eta U n^{2\eta} L^2
  \sum_{v,w}\left|\sum_x \mathrm e\left(\frac{h n}{2x}(1/v-1/w)\right)\right|.
$$

The inner sum is over an interval cut out by both product conditions. Pairs with $|v-w|\le Vn^{-\delta/2}$ contribute $O(V^2 n^{-\delta/2} U)$ before the outside factor. On the other pairs the derivative in $x$ has size between $c_h n^{\delta/2}/U$ and $C_h n^{2\delta}/U<1/2$, and is monotone. These pairs give the same total bound. Take $\eta<\delta/8$ and sum over $O(L^2)$ boxes. This proves (6).

In this range $e_p=v_p(n!)=\lfloor n/p\rfloor$. The function $(-1)^{e_p}$ is a mean-zero square wave of $n/(2p)$ modulo 1 with jumps at 0 and $1/2$. The estimate (6) thus gives

$$
\sum_{p}\chi(p)(-1)^{e_p}\log p=o(P)                         \tag{7}
$$

on the same subintervals. To justify the discontinuities, approximate the wave by a continuous periodic function agreeing outside neighborhoods of width $\zeta$ about the jumps and bounded by one. Majorize the neighborhoods by a continuous envelope with integral $O(\zeta)$. Uniform trigonometric approximation with error $\zeta$ and the untwisted (6) bound their total weight by $O(\zeta P)+o_\zeta(P)$, using $\sum_{p\le 2P}\log p\ll P$. The constant coefficient of the approximant for the wave is $O(\zeta)$. Use (6) for the other coefficients and then send $\zeta$ to zero. This also proves (7) for 1.

## 4. Inert mass and the Burgess range

We first show that if the character modulus $q$ is at most $n^{O(1)}$ and (3) holds along the sequence, the sum on the left of (1) **cannot** be $o(L)$. If it were, pass to a subsequence giving a limiting $g$. On each fixed band $(n^\alpha,n^\beta]$, $0<\alpha<\beta<1$, the odd-valuation primes have weight

$$
\sum_{v_p(n!)\ {\rm odd}}\frac{\log p}{p}
   =\left(\frac{\beta-\alpha}{2}+o(1)\right)L
$$

with the primes restricted to that band, by B8.23. To convert its factorial weights, Legendre gives $v_p(n!)=n/(p-1)+O_\alpha(1)$ there. The change after dividing the weighted mass by $n$ is $o(1)$ by $\sum_{p\le x}\log p\ll x$ and $\sum_{p>n^\alpha}\log p/p^2=o(1)$. The primes dividing $q$ have weight at most $n^{-\alpha}\log q=o(1)$ in the band. Hence the odd-exponent primes contribute their full weight up to $o(L)$ to the signed sum, the others at worst minus their weight. This gives $g\ge0$ almost everywhere on $(0,1)$, by considering all rational subintervals there.

Inside $(1-2\delta,1-\delta)$, the weighted sum of $\chi(p)(-1)^{e_p}$ on each such band is $o(L)$, by (7), partial summation and $O(L)$ dyadic pieces. The signed mass on the whole band is therefore twice the signed mass on its odd-valuation primes up to $o(L)$. This forces $g=1$ almost everywhere on this nonempty interval, contrary to the support lemma.

Finally (3) holds uniformly whenever $q\le n^{4-\epsilon}$ for the primitive characters of (1). We may suppose $0<\epsilon<1$. Write $q=2^j d$ with $j\le3$ and $d$ odd squarefree. For $d>1$ split by residue class modulo 8, absorbing the dyadic character and converting each progression into an ordinary interval sum modulo $d$ by invertibility of 8. The odd character is nonprincipal. By Burgess, the resulting bound is

$$
\ll_{r,\beta} X^{1-1/r} d^{(r+1)/(4r^2)+\beta}
$$

for integers $r\ge2$ and $\beta>0$. Choose $r>8/\epsilon$, then choose $\beta,\gamma,\sigma>0$ small enough that

$$
(4-\epsilon)((r+1)/(4r^2)+\beta)+\sigma<(1-\gamma)/r .
$$

For $d=1$ use periodicity and zero mean. This gives (3) as required. If no uniform positive constant in (1) existed, we could choose a sequence with sum $o(L)$, the contradiction just proved. The constants and starting point are not numerically evaluated.

## 5. Scope and inputs

This takes the small-discriminant idea of A5.4 beyond a fixed unspecified exponent. N4.67 gives a short list of fields across an interval, with no exclusion of the whole list. N4.68 gives a much larger bound under Dirichlet GRH. Here all assertions are unconditional. They leave the square upper member and large nonsquare kernels unresolved. At $n=4,5,7$ the consecutive pairs are $(2,3),(5,6),(35,36)$, all with the stated local compatibility, including the trivial upper class at seven.

* D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, in *Number Theory and Related Fields*, Springer Proceedings in Mathematics & Statistics 43 (2013), [DOI](https://doi.org/10.1007/978-1-4614-6642-0_10), [§1, (1)](https://arxiv.org/pdf/1203.5219v2#page=1). Only cubefree odd moduli and $r\ge2$ are used.
* Prime number theorem and partial summation, [NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).
* [B8.23](../../ai/B8.23.md) for the fixed power-band weights with $h=2$, $d=1$, including its reviewed derivation and primary sources. The rest of the argument uses only elementary character properties, Fourier inversion for smooth compactly supported functions and the inequalities proved above.
* H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press (2006), [§9.3, Theorem 9.13, pp. 295–297](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16), [DOI](https://doi.org/10.1017/CBO9780511618314). Primitive quadratic characters, including the dyadic conductor.
