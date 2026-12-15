# Dilating before differencing removes every fixed power bound

## 1. Result

Let $\chi$ be a nonprincipal primitive quadratic Dirichlet character of conductor $q$. Fix any $A>0$. Suppose

$$
q\le n^A,\qquad p\mid q\Longrightarrow p\le n .
$$

Then the inert-mass conclusion (1) of [the Euler-product argument](2026-12-11-positive-jumps.md) holds with a positive constant depending only on $A$. In particular, if $a,b$ are coprime positive integers with $ab=n!/4$ satisfying

$$
p\mid a\ \Rightarrow\ (b/p)=1,\qquad
 p\mid b\ \Rightarrow\ (-a/p)=1
$$

for all odd primes $p$ of odd valuation in $n!$, then

$$
\operatorname{sf}(a)>n^A,\qquad
 \operatorname{sf}(b)=1\quad\text{or}\quad\operatorname{sf}(b)>n^A \tag{8}
$$

for every sufficiently large $n$, depending on $A$. This applies to every Brown split. Here $(\cdot/p)$ is the Legendre symbol. The conductor of the quadratic character used for a nontrivial signed class is at most four times the squarefree part, and its primes are at most $n$, so we may use the first assertion with $A+1$. The upper square exception is essential for the row test, as $a=n!/4,b=1$ always passes. There is no numerical onset or conclusion about the large remaining cores.

In fact the character argument allows $p\le n^{1+\eta}$ for some fixed $\eta=\eta(A)>0$. We prove this stronger form below. The previous note, whose (3) will be used only in the restricted form specified next, treats arbitrary conductors through $n^{4-\epsilon}$ by Burgess.

## 2. Short character sums

For every fixed $A>0$ there are $\eta,\gamma,\sigma>0$ such that

$$
\left|\sum_{x\in I}\chi(x)\right|\ll_A X n^{-\sigma},
 \qquad n^{1-\gamma}\le X\le 4n,\qquad I\subset[1,X]\text{ an interval}, \tag{9}
$$

whenever $q\le n^A$ and all its prime factors are at most $n^{1+\eta}$. This suffices in [the Euler-product argument](2026-12-11-positive-jumps.md). In the support argument the test function is compactly supported within $(1-\gamma,1)$, so take $X$ twice each dyadic scale. In the prime sum argument (6) take $X=2P/v$ for the long variable, with $0<\delta<\min(1,\gamma,\sigma)/20$. The same bounds hold for every subinterval required for partial summation. The Type II part needs no short character sum. The entire signed-prime argument therefore applies once (9) is proved.

We first dilate the interval by many integers of size $B$. Before differencing, the available interval then has length of order $BX$, longer than every prime factor. The cost is a divisor weight. We carry this through the differences without expansion until the last sum, where it restricts that sum to progressions with moduli bounded by a fixed power of $B$. That last sum has enough room to absorb this loss. The proof uses the differencing method for smooth moduli, as in R1.52. Only the ordinary polynomial Weil bound is needed, cited below.

Put

$$
K=\lceil 2A+4\rceil,\quad D=2^K,\quad \beta=1/(200D),
 \quad \gamma=\eta=\beta/10,\quad \rho=\beta/20,\quad
 H=\lfloor n^{\beta/2}\rfloor,\quad B=\lfloor n^\beta\rfloor .
$$

Implicit constants may depend on $A$. All factors $n^{o(1)}$ below can be bounded by every fixed positive power for large $n$, uniformly in the parameters with $A$ fixed. If $q\le n^{3\rho}$ use zero mean on complete periods and a final remainder of length at most $q$. Otherwise select an odd factor $q_0$ of $q$ by the following rule.

1. If an odd prime factor $p\ge n^\rho$ occurs, put $q_0=p$.
2. Otherwise discard from consideration for $q_0$ the primes below a large constant $C_K=(2D)^4$ depending only on $K$, and multiply remaining primes until the product first reaches $n^\rho$. Then $n^\rho\le q_0\le n^{2\rho}\le H$. This is possible since the product of the discarded prime-power factors is bounded in terms of $K$. A fundamental discriminant has odd part squarefree and 2-part dividing 8.

Pack $q/q_0$ into pairwise coprime factors $q_1,\ldots,q_t$, each at most $n^{1+\eta}$, keeping any dyadic part whole. Start with prime powers and merge any two factors whose product does not exceed this bound until none remain. At most one remaining factor is $\le n^{(1+\eta)/2}$, so $t\le K$. Empty lists are allowed. Factor $\chi=\prod_{j=0}^t\chi_j$ accordingly. Every character on an odd prime component is the Legendre symbol by primitivity.

Let $\mathcal B$ be the integers $b$ with $B<b\le2B$ and $(b,q)=1$. By inclusion-exclusion $|\mathcal B|=B\varphi(q)/q+O(2^{\omega(q)})\ge B n^{-o(1)}$ for large $n$, since $q/\varphi(q)\le2^{\omega(q)}\le\tau(q)=n^{o(1)}$. Put $Y=2BX$. With

$$
W(y)=\sum_{\substack{b\in\mathcal B\cr b\mid y,\ y/b\in I}}\chi(b),
 \qquad
 \sum_{1\le y\le Y} \chi(y)W(y)
       =|\mathcal B|\sum_{x\in I}\chi(x),                        \tag{10}
$$

we have $|W(y)|\le \tau(y)=n^{o(1)}$. Equality in (10) is by complete multiplicativity and $\chi(b)^2=1$. Hence a saving by a fixed power of $n$ relative to $Y$ on the left suffices. Notice $H q_j\le Y$ for all $j$.

## 3. Differencing with the weight attached

Given a sum over an interval $J$ of length at most $Y$ (up to integer rounding) of $f(y)g(y)$ with $|f|\le1$ periodic modulo $q_j$, $|g|\le n^{o(1)}$, the square of its absolute value divided by $Y^2$ is at most

$$
\ll \frac{n^{o(1)}}H+
   \frac1H\sum_{h=1}^H\frac1Y
    \left|\sum_{y\in J\cap(J-hq_j)}g(y+hq_j)\overline{g(y)}\right| . \tag{11}
$$

Translate the whole sum by $l q_j$, $1\le l\le H$, average, pull out the periodic factor and use Cauchy–Schwarz on the union of the translated intervals, of size $O(Y)$. Expanding the square gives the diagonal term and the indicated correlations by grouping equal differences.

Successively apply this to $j=1,\ldots,t$, using as $f$ all currently shifted factors of $\chi_j$, still periodic and bounded by one. Keep the weights inside $g$. Their product has at most $D$ factors, so the bound $n^{o(1)}$ persists. Jensen's inequality for the averages over earlier shifts shows that it suffices to save a fixed power in the **average** of the final normalized absolute sums. Indeed the consecutive averages $U_j$ satisfy $U_{j-1}^2\ll n^{o(1)}/H+U_j$ and $t\le K$ is bounded independently of $n$.

For a fixed shift tuple $\mathbf h\in[1,H]^t$ write

$$
s_\varepsilon=\sum_{j=1}^t\varepsilon_j h_j q_j,\qquad
 F(y)=\prod_{\varepsilon\in\lbrace0,1\rbrace^t}(y+s_\varepsilon),\qquad d=2^t .
$$

The final sum over the intersection interval inside $[1,Y]$ has summand $\chi_0(F(y))\prod_\varepsilon W(y+s_\varepsilon)$, since the functions are real. Expand only these weights now. Each tuple of choices $b_\varepsilon$ restricts $y$ to an interval and to at most one class modulo $r=\operatorname{lcm} _ \varepsilon b_\varepsilon$. This uses the individual conditions $b_\varepsilon\mid y+s_\varepsilon$ and $(y+s_\varepsilon)/b_\varepsilon\in I$. We have $(r,q_0)=1$. There are at most $(2B)^D\le n^{1/200+o(1)}$ tuples. Moreover

$$
\sum_{\mathbf b}\frac1r\le
 \sum_{r\le(2B)^D}\frac{\tau(r)^D}{r}=n^{o(1)}.                  \tag{12}
$$

This avoids a power loss on complete periods no matter how small $\rho$ is.

## 4. The last modulus

Define

$$
M(\mathbf h)=q_0^{-1}
   \left|\sum_{y\bmod q_0}\chi_0(F(y))\right|.
$$

Each progression contributes at most $(Y/r+1)M(\mathbf h)$ from full periods, since the step is a unit. By CRT, $M$ is the product over $p\mid q_0$ of the analogous absolute normalized complete sums $M_p$. If the $s_\varepsilon$ are pairwise distinct modulo $p$, the polynomial has distinct simple roots and Weil gives $M_p\le d/\sqrt p$. Otherwise use 1. For a uniform shift vector modulo $p$, any collision of two distinct subsets is a nontrivial linear equation, since $p\nmid q_j$ for $j>0$. Thus the fraction having some collision is at most $D^2/p$.

For the small product case $q_0\le n^{2\rho}$, use CRT on the shift vector and $H\ge q_0$ to get

$$
\mathbb E_{\mathbf h}M(\mathbf h)
 \le 2^t\prod_{p\mid q_0}(D/\sqrt p+D^2/p)
 \le 2^t q_0^{-1/4}
$$

by taking $C_K$ sufficiently large. Each vector modulo $q_0$ has probability at most $2^t/q_0^t$. Each incomplete period costs at most $q_0$, so after (12) the average final absolute sum divided by $Y$ is

$$
\ll n^{o(1)}q_0^{-1/4}+(2B)^D q_0/Y ,
$$

as required.

For a single prime $q_0=p\ge n^\rho$, a collision occurs on a fraction at most $D^2(1/p+1/H)$ of the shift tuples by fixing all but one involved coordinate. On these tuples use the trivial bound $Yn^{o(1)}$ for the **unexpanded** sum. On the others $M\le D/\sqrt p$. A remainder of length at most $p$ on any of the progressions costs $O_D(p^{3/4})$, as follows.

Write the new polynomial as $G(z)=F(c+rz)$ with $p\nmid r$. Its roots are distinct modulo $p$, and $1\le d<p$. For $1\le h<p$ the sets of roots of $G(z)$ and $G(z+h)$ are different, because a nonzero translation generates the entire additive group. Thus $G(z)G(z+h)$ has a simple root. Weil bounds the complete correlation of $\chi_p(G(z))$ and its translate by $2D\sqrt p$. To bound the sum on an interval of length at most $p$, translate by $1,\ldots,T$ with $T=\lfloor\sqrt p\rfloor$ and average, changing the sum by at most $2T$. Cauchy–Schwarz in the interval, extending the sum of squares to a full period, bounds the translated average in magnitude by

$$
\frac{\sqrt p}T(Tp+2DT^2\sqrt p)^{1/2}\ll_D p^{3/4}.
$$

Therefore (12) bounds the average normalized final absolute sum by

$$
\ll n^{o(1)}(p^{-1/2}+H^{-1})+(2B)^D p^{3/4}/Y.
$$

This saves a fixed power since $p\le n^{1+\eta}$, $Y\gg n^{1-\gamma+\beta}$ and $\beta D=1/200$. This finishes the differencing argument, proves (9) and hence (8). The last average is $\le n^{-\rho/4+o(1)}$, so for example $\sigma=\rho/(8D)$ suffices.

## 5. Scope

Nothing in this proof permits $A$ to tend to infinity inside a single bound with uniform $\gamma,\sigma$. The order of quantifiers is that each fixed $A$ is excluded for all sufficiently large $n$. An interval of arbitrary starting point in (9) would require a change to the dilation argument. No such estimate has been used.

* M.-C. Chang (2014), [*Short character sums for composite moduli*](https://arxiv.org/pdf/1201.0299#page=6), J. Anal. Math. 123, [DOI](https://doi.org/10.1007/s11854-014-0012-y), §1, pp. 6–7, “Weil's Theorem”, and §3 for background on differencing. Only the complete prime-field estimate with a simple root is invoked.
* See [the Euler-product argument](2026-12-11-positive-jumps.md) for the signed Euler-product and prime-sum argument and its references. All sources used in (9) apart from the complete estimate are elementary identities and inequalities proved above.
