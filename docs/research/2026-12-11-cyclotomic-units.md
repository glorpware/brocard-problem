# Higher residue symbols and actual free blocks

Use the notation of [the quadratic argument](2026-12-11-factorial-unit-law.md), in particular
$N=n!/4$, $e_p=v_p(N)$, $U_p=N/p^{e_p}$, $b_{n,p}=e_p\log p/n$,
$\lambda_p=\log p/(p-1)$. Write $L=\log X$, $M=\log L$, and let $I$ be $Z\ge X^\theta$ consecutive integers in $[X,2X)$, for fixed $0<\theta\le1$. All norms are root mean squares over this interval. A restriction to any one fixed progression is allowed in the conclusions. Implicit constants in this case may also depend on its modulus. Fix a positive integer $m\ge2$ throughout.

## 1. Large primes by cyclotomic reciprocity

Both (1) and (5) of the quadratic argument hold with $\xi_p$ replaced by $\chi_p(-U_p)$ where each $\chi_p$ is an arbitrarily chosen nontrivial multiplicative character modulo $p$ of order dividing $m$. Arbitrary primes may be omitted. Constants may depend on $m$. In particular for $X^\alpha\le P\le X^B$, $0<\alpha<B$ fixed, this says

$$
\left\Vert\frac{\log P}{P}\sum_{P<p\le2P}
       \gamma_p(e_p)\chi_p(-U_p)\right\Vert_2
 \ll_{m,\alpha,B,\theta} H^{-1/2},                                  \tag{1}
$$

where $|\gamma_p(j)|\le1$ and $H=\lfloor aL/M\rfloor$ if $\theta>1/2$ with $a>0$ sufficiently small, $H=\lfloor L^{\theta/2}\rfloor$ otherwise. No choices may depend on the sampled index except through the stated argument of $\gamma_p$. Formula (5) of the quadratic argument uses only the complete character bound with distinct simple roots, valid for every nontrivial character by the same cited proof. The crossings and second moment there work with zero coordinates at omitted primes.

For (1), partition by exact order $r\mid m$. Fix the surviving subset $\mathcal P$ of primes of one order, still using the full count $D=\pi(2P)-\pi(P)$ to normalize. Unit phases for the $\gamma_p$ suffice by taking two such families and averaging, always vanishing off the subset. The row vectors have coordinates $\gamma_p(e_p)\chi_p(-U_p)/\sqrt D$ on this subset and zero elsewhere. For $1\le h\le H$, write $d$ for the positive $r$-th-power-free kernel of $P_h(n)=\prod_{i=1}^h(n+i)$, reducing valuations modulo $r$ to $[0,r-1]$. The inner product of rows $n+h,n$ is

$$
D^{-1}\sum_{p\in\mathcal P}\chi_p(d)+O_\alpha(h/D).
$$

Indeed, the factors stripped from $P_h(n)$ have trivial character off the crossing primes, of which there are $O_\alpha(h)$. Extend characters by zero at nonunits.

We show that at most $\exp(O_{m,\alpha,B}(hM))$ such kernels $1\le d\le (2X)^h$ have prime sum of modulus above $D/H$. For $r=2$, (3) of the quadratic argument already gives this with omitted primes allowed. For $r>2$ the characters need not arise from Dirichlet characters in the prime variable. Instead we work over $K=\mathbb Q(\zeta_r)$ with $s=\varphi(r)$, $\mathcal O=\mathbb Z[\zeta_r]$, fixing its power basis.

### 1.1. Orthogonality on a lattice

Each $p\in\mathcal P$ is $1\bmod r$. Choose **one** degree-one prime $\mathfrak p$ of $K$ over $p$ so that

$$
(d/\mathfrak p) _ r=\chi_p(d)
$$

for all integers $d$, extending the power residue symbol by zero at nonunits. For a generator $g$ of the rational residue group, send the primitive root $\chi_p(g)\in\mu_r$ to $g^{(p-1)/r}$ under reduction. This specifies a map from $\mathcal O$ onto $\mathbb F_p$ with the required property by the defining congruence of the power residue symbol.

For nonzero $z\in\mathcal O$ prime to $rd$, set $f_d(z)=(d/(z)) _ r$ by multiplying the symbols on prime ideals with multiplicities. Set it to zero otherwise. Hilbert reciprocity gives

$$
f_d(z)=\prod_{v\mid rd}(z,d) _ v^{-1}.
$$

Indeed the infinite places are complex, and off $rd$ the local symbol is the power residue symbol of $d$ raised to the valuation of $z$. Consequently $f_d$ is periodic modulo $q_d\mathcal O$ with the rational integer $q_d=r^3 d$. At $v\mid d$, $v\nmid r$, the residue of the unit $z$ suffices by the tame formula. At $v\mid r$, changing $z$ by this modulus multiplies it by a local $r$-th power. In fact for a ratio $u\equiv1\bmod r^3$ of such units, $x^r-u$ at $x=1$ has error valuation greater than twice the derivative valuation. Newton iteration stays integral, keeps the derivative valuation fixed and at least doubles the positive excess over twice that valuation by Taylor expansion, hence converges to a root.

Partition the kernels by their exponents at rational primes dividing $r$ into $O_r(1)$ families. Within one family distinct $d,e$ give orthogonal functions on the common finite group $\mathcal O/(q_d q_e)\mathcal O$, with uniform measure. Indeed there is a rational prime $\ell\nmid r$ where the exponents differ modulo $r$. Such a prime is unramified. At one prime over $\ell$ the quotient of local factors on units is a nontrivial character by the tame formula, since the residue field contains $\mu_r$ and the exponent difference is nonzero modulo $r$. In the product $f_d\overline{f_e}$ the support is precisely the units at all primes over $rde$. The Chinese remainder theorem lets this one coordinate vary independently, giving zero mean.

Take the normalized additive Fourier coefficients of each $f_d$, indexed via the power basis by vectors in $(\mathbb Q/\mathbb Z)^s$ of denominator dividing $q_d$, and extend by zero to the union of frequencies. Passing to any common multiple of periods makes precisely this zero extension. Parseval therefore gives orthogonal coefficient vectors of norm at most one within each family, including possible $d=1$.

The algebraic inputs are Jürgen Neukirch (1999), *Algebraic Number Theory*, translated by Norbert Schappacher, Grundlehren 322, Springer, [DOI](https://doi.org/10.1007/978-3-662-03983-0), [book](https://web.math.ucsb.edu/~agboola/teaching/2021/fall/225A/neukirch.pdf), I §10 Propositions 10.2–10.3 for cyclotomic integers and decomposition, V §3 Propositions 3.2 and 3.4, pp. 334–336 for the bilinear pairing and tame formula, and [VI §8 Theorem 8.1 and Definition 8.2, pp. 414–415](https://web.math.ucsb.edu/~agboola/teaching/2021/fall/225A/neukirch.pdf#page=434) for the product formula and residue symbol. We use the convention with the uniformizer in the first entry.

### 1.2. Amplification in one ideal class

We use two elementary lattice consequences of ideal arithmetic. Every nonzero integral ideal $J$ contains a nonzero $\beta$ with basis coefficients $O_K(\mathrm N(J)^{1/s})$, by taking differences from a box containing more than $\mathrm N(J)$ points and reducing modulo $J$. Then $(\beta)J^{-1}$ is integral of bounded norm by the determinant formula for the field norm. There are finitely many such ideals, as each contains its positive integer norm. This proves finiteness of the class group, of order $h_K$ say. When $J$ is principal, dividing $\beta$ by a fixed generator of each possible principal quotient gives a generator of $J$ with the same coefficient bound, since multiplication by each fixed inverse is a bounded linear map.

Separate the chosen prime ideals by class. A large sum has one class subsum exceeding $D/(H h_K)$ in modulus. Fix the class and raise its sum to the $k$-th power where $k$ is the smallest positive multiple of $h_K$ at least $4hs/\alpha$. Every product of $k$ chosen ideals is principal of norm at most $(2P)^k$. Assign one generator to each product ideal with coordinates bounded by $T=C_K (2P)^{k/s}$. The resulting powered sum has form $\sum_z a_z f_d(z)$ with

$$
\sum_z a_z\le D^k,\qquad 0\le a_z\le k!,\qquad \sum_z a_z^2\le k!D^k
$$

by unique factorization of ideals. This includes products meeting $d$, for which both evaluations vanish.

Write $\mathrm e(t)=\exp(2\pi i t)$ and $Q=\lceil r^3(2X)^h\rceil$. For a single family of kernels Bessel's inequality applied to the conjugate Fourier vectors gives

$$
\sum_d\left|\sum_z a_z f_d(z)\right|^2
 \le\sum_{\nu\in\mathcal R^s}\left|\sum_z a_z\mathrm e(z\cdot\nu)\right|^2
 \ll_s (T+Q^2\log(2Q))^s k!D^k,                                      \tag{2}
$$

where $\mathcal R$ consists of all reduced rational frequencies modulo one of denominator at most $Q$. For the last inequality take the matrix of exponentials on the full integer box with frequency rows. In one dimension the absolute row sum of its Gram matrix is $O(T+Q^2\log(2Q))$ by the geometric sum and $Q^{-2}$ spacing, summing reciprocals of distances in order on both sides. The row sums multiply in the product box. The operator bound follows by $2|uv|\le |u|^2+|v|^2$ and duality.

Now $Q^2\log(2Q)\le T$ for sufficiently large $X$ and $k=O_{r,\alpha}(h)$. Dividing (2) by $(D/(Hh_K))^{2k}$ gives an upper bound $O_K((C_{K,B} k L H^2)^k)$ on the number, which yields the asserted exceptional list after summing the boundedly many families and classes.

### 1.3. Fibers and the mean square

If $d$ is fixed, the $r$-th-power-free kernel $u$ of $n+1$ has prime support in $A=d\prod_{p\le h}p$. Writing $n+1=u j^r$, the number of possibilities for fixed $u\le 2X$ is at most

$$
1+O_r(Z X^{-1+1/r} u^{-1/r})\le 1+O_r(Z/\sqrt{Xu}).
$$

The second bound uses $(u/X)^{1/2-1/r}=O(1)$. In the fiber estimate (4) of the quadratic argument replace the factors $1+p^{-t}$ by $(1-p^{-t})^{-1}$. Their product still has logarithm $O_t((hL)^{1-t})$ for $0<t\le1/2$ by distinctness. With $t=1/2$ for $\theta>1/2$ and $t=3\theta/4$ otherwise, that proof gives at most $O(Z X^{-c})$ exceptional close pairs for some $c>0$, taking the constant multiplying $aL$ in the log list bound times $a$ less than $(\theta-1/2)/2$ when $\theta>1/2$. Apply the block Gram argument of its §1.3. The rows have norm at most one even for sparse subsets, and restriction to a fixed progression costs a bounded factor at the end. This proves (1).


## 2. A count law in every polynomial length interval

Define

$$
\mathcal F_m(n)=\lbrace p\le n:p\nmid 2m,\ m\mid e_p,\thinspace
                   -U_p\in(\mathbb F_p^\times)^m\rbrace,\qquad
 V^{(m)}=\prod_{p\in\mathcal F_m(n)}p^{e_p}.
$$

Put $\rho_p=1/\gcd(m,p-1)$ for $p\nmid 2m$, and $\rho_p=0$ otherwise. Let $\bar\rho$ be the average of $1/\gcd(m,a-1)$ over reduced residues $a\bmod 2m$. Then for uniform $n\in I$,

$$
\frac{|\mathcal F_m(n)|}{\pi(n)}
 \ \longrightarrow\thinspace
 \bar\rho \sum_{j\ge1}\frac{1}{mj(mj+1)}                               \tag{3}
$$

in mean square. At $m=2^k$ the definition agrees with N4.50, including the factor $1/4$ in the unit. Thus (3) gives concentration at the first-moment constant of N4.55. No independence of nearby prime symbols at a fixed index is presumed.

Indeed restrict first to $p>\delta X$ for any small fixed $\delta>0$. Smaller primes cost $O(\delta)$ after normalization by the prime number theorem. The power indicator is $\rho_p\sum_{\chi^m=1}\chi(-U_p)$ at eligible primes by orthogonality in a cyclic group. The nonprincipal terms on the retained range have norm $o(1)$ after division by $\pi(n)$ by (1), with $\gamma_p$ including $\rho_p\mathbf1_{e_p>0,\thinspace m\mid e_p}$ and using that $X/(\pi(n)L)$ is bounded. Use a bounded number of dyadic bands and at most $m-1$ slots for the characters. For the principal term, on each range $n/(a+1)<p\le n/a$ with fixed $a\ge1$ the exponent equals $a$ for large $X$. The weighted prime count divided by $\pi(n)$ tends to $\bar\rho/(a(a+1))$ by the prime number theorem in fixed progressions. One may restore the small primes in this principal term at cost $O(\delta)$, sum first over $a\le A$ with $m\mid a$ and then let $A$ grow, since the remaining primes are $\le n/(A+1)$. Let $\delta$ decrease to zero. This proves (3).

For the prime counts and the estimates below we use Nickolas Andersen (2018), *Analytic Number Theory*, UCLA Math 205A notes, [Theorem 19.3](https://mathdept.byu.edu/~nick/ucla/205a/205a-notes.pdf#page=83), at fixed modulus $2m$ and reduced residues. In the $\log p$ weighted prime sum the error is $O_m(x\exp(-c_m\sqrt{\log x}))$, $c_m>0$, since prime powers of exponent at least two contribute $O(\sqrt x\log^2 x)$. Partial summation gives the counts.

## 3. Centered mass through any fixed power

Assume now $\log(X/Z)=o(\sqrt{L/M})$. Set

$$
J_m=\sum_{j\ge1}\frac{\mathbf1_{m\mid j}-1/m}{j+1},\qquad
 C_m=\bar\rho J_m+\frac1m\sum_p\lambda_p(\rho_p-\bar\rho).
$$

The first sum converges by bounded partial sums. The prime sum is taken in increasing order and converges by partial summation using the same fixed progression estimate. If the $B_{m,p}$ for $p\nmid 2m$ are independent Bernoulli variables of parameter $\rho_p/m$, then

$$
\frac{\log V^{(m)}-(\bar\rho/m)\log N}{n}
 \quad\Longrightarrow\quad
 C_m+\sum_{p\nmid2m}\lambda_p(B_{m,p}-\rho_p/m).                       \tag{4}
$$

The series converges in mean square, and the second moments on the left converge to those on the right. For any finite family of $m$ the conclusions hold jointly, using at each odd prime one uniform valuation modulo the common multiple and one independent uniform unit modulo $p$ in all the definitions of $B_{m,p}$. Explicitly, with these limiting data $(E_p^\ast,U_p^\ast)$ take $B_{m,p}=\mathbf1_{m\mid E_p^\ast,\ -U_p^\ast\in(\mathbb F_p^\times)^m}$ for $p\nmid 2m$. Different primes have independent data. In particular (3) and (4) also hold for natural density, by joining dyadic intervals with a negligible bounded initial range.

Here are the tail estimates. Separate the centered expression by adding and subtracting the principal term and its expected mass. In order, the pieces are

$$
\sum_{p\nmid2m} b_{n,p}\rho_p\mathbf1_{m\mid e_p}
                  \sum_{\chi^m=1,\ \chi\ne1}\chi(-U_p),\quad
 \sum_p b_{n,p}\rho_p F(e_p),\quad
 \frac1m\sum_p b_{n,p}(\rho_p-\bar\rho),
 \qquad F(j)=\mathbf1_{m\mid j}-1/m.                                  \tag{5}
$$

All sums on the sampled side may stop at $p=n$. For the first piece the sum over $p>Y$ has norm tending to zero as $X$ and then $Y$ tend to infinity. Indeed use (7) of the quadratic argument with the allowed characters, encoding the bounded factors and the divisibility test in the coefficient. In particular with $V=Z/L^{12}$ the top bands from $V$ to $2X$ cost $O_m((M+\log(X/Z))\sqrt{M/L})$ by (1), using $\theta=3/4,\alpha=1/2,B=2$, and the lower bands use (5) there.

Below $V$ in the last two pieces one may replace $b_{n,p}$ by $\lambda_p$ at total cost $O(VL/X)$ by the floor sum for $e_p$, also allowing the fixed change at two. In the last piece this gives the convergent prime series in $C_m$. In the middle piece apply the proof of [the parity estimate](2026-12-11-parity.md), (3)–(4), to $F$ by finite Fourier expansion. For each nontrivial $m$-th root $\zeta$, the wave $\zeta^{\lfloor n/p\rfloor}$ has mean zero and period $mp$, with Fourier coefficients $O_m(1/|h|)$ by geometric summation or bounded variation over a period. The higher floor terms change only at multiples of $p^2$. The period is at most $Z$ on dyadic blocks below $V$ for large $X$. Retained frequencies $0<|h|\le P/2$ have differences $(hq-kp)/(mpq)$ of modulus at most $1/2$ and nonzero for distinct primes. Thus the same proof with bounded weights $\rho_p$ gives the tail norm for $Y<p\le V$ bounded by

$$
O_m\left(\frac{\log^{5/2}(2Y)}{\sqrt Y}+
          \sqrt{V/Z}\log^{5/2}(2V)\right).
$$

Above $V$ the last two pieces have uniform deterministic estimates. We have $V>\sqrt{2X}$ for large $X$. Group by $j=\lfloor n/p\rfloor$ up to $K=\lfloor n/V\rfloor$. With weights $\rho_p$ a full band contributes $\bar\rho/(j+1)$ to the sum of $b_{n,p}\rho_p$, up to $O_m(\exp(-c' _ m\sqrt L))$ by the stated progression estimate. With weights $\rho_p-\bar\rho$ the main term is zero. The last, possibly incomplete, band costs $O_m(1/K+\exp(-c' _ m\sqrt L))$ by the full band estimate with absolute weights bounded by one. Since $K\to\infty$ and $\log K=o(\sqrt L)$, total errors tend to zero. These top bands therefore supply $\bar\rho J_m$ and zero respectively.

Finally at finitely many odd primes the uniform valuation and unit assertion follows from [the digit proof](2026-12-11-growing.md), (10)–(11), with the following modification. Write $b$ for the common multiple of the fixed moduli. For a valuation character $\mathrm e(u e_p/b)$ with trivial unit character and $u\not\equiv0\bmod b$, the successive digit frequencies satisfy $\omega_{i+1}=p\omega_i+u/b$ modulo one. Two consecutive frequencies cannot both be within $1/(2b(p+1))$ of an integer. The geometric mean of the digit phases has maximum strictly below one away from this neighborhood, for each fixed $p,b$, by compactness. This proves exponential contraction in the number of digits. For nontrivial unit character the consecutive-ratio calculation there is unchanged, since the valuation factor supplies only digitwise linear phases. The carry and Fourier argument there now gives vanishing of every nontrivial joint character average, also on a fixed progression. The changes from $n!$ to $N$ and the minus sign are fixed phases. Finite truncation of (5), followed by the tail bounds, proves the claimed convergence, including the second moments by the triangle inequality for norms.

For $m=2^k$, averaging over reduced classes gives
$\bar\rho=\sum_{i=1}^{k-1}4^{-i}+2\cdot4^{-k}=(1+2\cdot4^{-k})/3$, recovering the coefficient in N4.51. At $m=2$, $J_2=(\log2-1)/2$ and $C_2=-1/4$. The complementary product $W'=N/(2^{e_2} V^{(2)})$ recovers the shift $1/4-\log2$ when centered at three quarters. At no point does a law at ordinary indices imply a law conditioned on the Brown equation.
