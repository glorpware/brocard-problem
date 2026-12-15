# V3 — Perfect powers near multinomial coefficients

For a composition $t_1+\cdots+t_s=N$ into positive parts, let

$$
B=\binom{N}{t_1,\ldots,t_s}=\frac{N!}{\prod_i t_i!}.
$$

This counts words with prescribed letter counts. Write $B_{q,r}=(qr)!/(r!)^q$
for $q\ge2$ letters used $r\ge1$ times each. The row $r=1$ gives Brocard's
factorial, while $q=2$ gives the central binomial coefficients. At their
intersection $B_{2,1}=2$. Outside the factorial row a small square occurs at
$B_{3,3}+1=1681=41^2$.

Berend and Harmse study this balanced sequence for fixed $q$ in
[(1.5.d), Proposition 5.2 and Proposition 7.9](https://www.ams.org/journals/tran/2006-358-04/S0002-9947-05-03780-3/S0002-9947-05-03780-3.pdf)
(L13). Their results give the valuation distribution and the fraction of the
logarithm contributed by suitable fixed prime sets. V3.1 allows both the
composition and a residue class to vary, which matters when a prime divisor
of a putative exponent grows. All logarithms are natural.

### V3.1 Prime factors in a varying residue class

**Plain statement:** Fix $c>0$. Uniformly over all compositions with
$\log B\ge cN$ and all $d\ge2$, $\gcd(a,d)=1$, as $N\to\infty$,

$$
\frac{\sum_{p\equiv a\bmod d}v_p(B)\log p}{\log B}
 =\frac{1}{\varphi(d)}+o(1).
$$

The error is additive. In a growing modulus this gives an upper bound
tending to zero, even when a relative asymptotic fails.

**Proof idea:** Weight each prime by
$w(p)={\bf1} _ {p\equiv a\bmod d}-1/\varphi(d)$. First,

$$
\Psi_w(x)=\sum_{p^j\le x,\ j\ge1}w(p)\log p=o(x)
$$

uniformly. Prime powers with $j\ge2$ cost at most $\sqrt{x}\log x$.
For bounded $d$ use the prime number theorem in progressions and partial
summation. If $d\to\infty$ and $d\le\sqrt{x}$, Brun–Titchmarsh bounds the
logarithmic prime sum in the class by $4x/\varphi(d)$, which is $o(x)$.
For larger $d$ there are at most $1+\sqrt{x}$ terms. The subtracted
ordinary prime sum divided by $\varphi(d)$ is also $o(x)$ when $d\to\infty$.
Together the cases give uniformity by subsequences.
[Kedlaya, Theorem 5.10](https://kskedlaya.org/ant/chapter-5.html) ·
[Montgomery–Vaughan as stated in Maynard, p. 2](https://arxiv.org/pdf/1201.1777#page=2)

Put $A(x)=\sum_{p^j\le x} w(p)\log(p)/p^j$ and
$E(x)=\sum_{p^j\le x} w(p)\log(p)\lbrace x/p^j\rbrace$, with $j\ge1$.
Then $E(x)=o(x)$ uniformly. For fixed $0<\eta<1$ the terms through
$\eta x$ cost $O(\eta x)$ by the unweighted prime number theorem.
On $(\eta x,x]$ the weight $\lbrace x/u\rbrace$ has bounded total variation depending
only on $\eta$, so summation by parts gives $o_\eta(x)$. Let $\eta$ tend to
zero. Also, given $\varepsilon>0$, choose $T$ with $|\Psi_w(u)|\le\varepsilon u$
and $|E(u)|\le\varepsilon u$ for $u\ge T$. Partial summation gives

$$
|A(N)-A(t)|\le\varepsilon(2+\log(N/t))\qquad(T\le t\le N).
$$

For $1\le t<T\le N$ the same bound holds with an added $O_T(1)$.

Legendre's formula for the weighted logarithm of $x!$ gives $xA(x)-E(x)$.
Subtract the denominator terms. The discrepancy from the desired main term
in the numerator is exactly

$$
\sum_i t_i(A(N)-A(t_i))-E(N)+\sum_i E(t_i).
$$

The entropy sum $H_\ast=\sum_i t_i\log(N/t_i)$ satisfies
$H_\ast\le\log B+N$ by $N!\ge(N/e)^N$ and $t!\le t^t$.
In particular $\sum_{t_i<T}t_i\le H_\ast/\log(N/T)$ for $N>T$.
The discrepancy is therefore bounded in absolute value by
$\varepsilon(4N+H_\ast)+O_T(H_\ast/\log(N/T))$. Divide by $\log B\ge cN$,
send $N$ to infinity, then let $\varepsilon$ tend to zero. This last step
handles compositions with an unbounded number of parts.

### V3.2 Which exponents can survive a unit shift?

**Plain statement:** Fix $c>0$. For all sufficiently large $N$, simultaneously
for every composition with $\log B\ge cN$ and integers $m\ge1,k\ge2$,

- $B-1=m^k$ is impossible.
- $B+1=m^k$ requires $k\in\lbrace2,4\rbrace$.

This is unconditional and applies to every $B_{q,r}$ once $qr$ is large.
Indeed, concatenating $r$ arbitrary permutations of the alphabet shows
$B_{q,r}\ge(q!)^r\ge2^{(q-1)r}\ge2^{N/2}$.

**Proof idea:** Suppose an odd prime $\ell$ divides $k$. Put $x=m^{k/\ell}$
and choose $s=\pm1$ with $B=x^\ell-s$. Eventually $x\ge2$. Then

$$
Q=\frac{x^\ell-s}{x-s}
 \ge\frac{B}{2(B+1)^{1/\ell}},
 \qquad \log Q\ge\tfrac23\log B-O(1).
$$

For a prime $p\mid Q$ the residue $sx$ satisfies $(sx)^\ell=1\bmod p$.
If $sx\not\equiv1$, its order is $\ell$. Otherwise the geometric sum
$Q$ is $\ell\bmod p$, forcing $p=\ell$, and expanding at $sx=1\bmod\ell$
gives $Q\equiv\ell\bmod\ell^2$ since $\ell$ is odd. This exceptional
prime, if present, is at most $N$ because $Q\mid B\mid N!$.
By V3.1 with $d=\ell$, $a=1$,

$$
\log Q\le\log N+\left(\frac1{\ell-1}+o(1)\right)\log B,
$$

a contradiction since $1/(\ell-1)\le1/2$.

For $B=m^k+1$ and even $k$ every odd prime divisor is $1\bmod4$ and
$v_2(B)\le1$, contradicting V3.1. For $B=m^k-1$ with $8\mid k$ put
$y=m^{k/8}$. The factor $y^4+1>\sqrt B$ has at most one factor of two,
and every odd prime divisor is $1\bmod8$ by order eight. V3.1 allows
only a quarter of the logarithm there. At $k=4$ the analogous factor
$y^2+1$ needs half of it and the class $1\bmod4$ supplies half.

The size condition is substantive. For $B=\binom N2$ the equation
$B+1=m^2$ is $(2N-1)^2-8m^2=-7$. Starting from $(u,m)=(11,4)$,
iterate $(u,m)\mapsto(3u+8m,u+3m)$. This preserves the norm and oddness
of $u$, giving infinitely many $N=(u+1)/2$. Even the exponent restriction
fails for arbitrary compositions, since $\binom N1=N$.

### V3.3 The radical of a balanced multinomial

**Plain statement:** For fixed $q\ge2$ as $r\to\infty$,

$$
\rho_q=\lim\frac{\log\operatorname{rad}(B_{q,r})}{\log B_{q,r}}
 =\frac{\lambda_q}{\log q},\qquad
 \lambda_q=1-\sum_{j\ge1}\frac1{qj(qj+1)}.
$$

For integer $k\ge2$ the strict inequality $\rho_q<1-1/k$ holds exactly
in the following ranges.

| Number of letters $q$ | Exponents $k$ |
| --- | --- |
| 2 | None |
| 3 | $k\ge5$ |
| 4–6 | $k\ge3$ |
| At least 7 | $k\ge2$ |

**Proof idea:** Stirling gives $\log B_{q,r}=N\log q+O_q(\log N)$.
For $\sqrt N<p\le N$ the valuation is
$\lfloor N/p\rfloor-q\lfloor r/p\rfloor$. It vanishes just on the bands
$N/(qj+1)<p\le N/(qj)$, $j\ge1$. Subtract these bands from the full
logarithmic prime sum. Each fixed band costs $N/(qj(qj+1))+o(N)$
by the prime number theorem. Bands after $J$ are contained below
$N/(qJ)$, and primes through $\sqrt N$ cost $o(N)$ in the radical.
This proves the formula by first fixing $J$ and then letting it grow.
It is also the radical specialization of L13, Proposition 5.2.

For $q=2$ summing the alternating harmonic series gives $\lambda_2=\log 2$.
For $q\ge8$ use $\rho_q\le1/\log8<1/2$. For $q=3,\ldots,7$ respectively,
$1000\rho_q$ lies in

$$
(774,785),\quad(658,663),\quad(585,588),\quad(535,537),\quad(498,500).
$$

These are rational comparisons. Truncate the sum after ten terms with
tail at most $1/(10q^2)$. For $z=(q-1)/(q+1)$ truncate
$\log q=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ before $j=32$ with tail at most
$2z^{65}/(65(1-z^2))$.
[Exact fraction checks](../tests/test_v_combinatorics.py)

### V3.4 Uniform gaps under ordinary abc

**Plain statement:** Assume ordinary integer abc. There exist $\delta>0$
and $N_0$ such that for every $q,r,k$ in the ranges of V3.3 with
$N=qr\ge N_0$ and every integer $m\ge1$,

$$
|B_{q,r}-m^k|\ge B_{q,r}^{\delta}.
$$

In particular there are only finitely many solutions with shift $+1$ or
$-1$ in these ranges. The same gap holds for every composition with
$\max t_i\le N/8$ and every $k\ge2$, with a common choice of constants.
No announced explicit inequality enters this claim.

**Proof idea:** For the general compositions, repeatedly merge two parts
whose sum is at most $N/8$ until none remain. There are at most 15 final
parts, since 16 would give eight disjoint pairs each summing to more than
$N/8$. Merging divides the coefficient by an integer binomial coefficient.
With final proportions $u_i$, Stirling gives

$$
\log B\ge N\sum_i u_i\log(1/u_i)-O(\log N)
 \ge N\log8-O(\log N).
$$

Since $B\mid N!$, $\log\operatorname{rad}(B)\le N+o(N)$. This covers
every balanced coefficient with $q\ge8$, including the original factorial
when $r=1$. For $3\le q\le7$ use the five fixed limits in V3.3.
Consequently some $\gamma>0$ works simultaneously for all the stated
families at sufficiently large $N$, giving
$\log\operatorname{rad}(B)/\log B\le1-1/k-\gamma$.
All these coefficients have a prime with valuation one since any prime
$N/2<p\le N$ works, and such a prime exists for large $N$.
Thus $B\ne m^k$.

Choose $\varepsilon>0$ so that $a=1/(1+\varepsilon)>1-\gamma/2$
and $a>1/2$. V3.10 gives
$|B-m^k|\ge B^{\gamma/2}/K^a$. Taking $\delta=\gamma/4$ suffices
eventually. The common $N_0$ is unspecified. Below it there are only
finitely many compositions and $m\ge2$ bounds $k$ for any fixed value of
$m^k$. The exceptional $m=1$ could give a unit gap only at $B=2$,
which lies outside these ranges.

The proof also survives a perturbation of any fixed admissible $q$.
If $q$ parts equal $N/q+o(N)$ each, the remaining parts have total
$o(N)$. Group those remaining parts to obtain
$\log B\ge N\log q-o(N)$. For any fixed $j\ge1$ the band
$N/(qj+1)<p\le\min_{i\le q}t_i/j$ still gives valuation zero for
large $N$, as the first $q$ denominator floors are each at least $j$
and the numerator floor is $qj$. This gives the same upper bound
$\limsup \log\operatorname{rad}(B)/N\le\lambda_q$ by finite truncation.
Here the onset can depend on the perturbation sequence.

### V3.5 A check on how much radical saving is sufficient

**Plain statement:** The condition $\operatorname{rad}(F_n)=o(F_n)$
allows $F_n+1$ to be a square for every $n$, even with $n!\mid F_n$.
Under ordinary abc a sufficient condition for finitely many squares is
$F_n\to\infty$ and
$\limsup\log\operatorname{rad}(F_n)/\log F_n<1/2$. The strict threshold
is sharp under the same hypothesis.

**Proof idea:** Set $F_n=n!(n!+2)$. Unconditionally
$F_n+1=(n!+1)^2$ and

$$
\operatorname{rad}(F_n)\le4^n(n!+2)=o(F_n)
$$

by the primorial bound in [E1.1](E-geometry.md). This gives an upper limit
at most $1/2$ for the logarithmic ratio. For any sequence of square hits
tending to infinity, V3.10 under abc gives
$\operatorname{rad}(F_n)\ge F_n^{a-1/2}/K^a$ for each fixed $a<1$
sufficiently close to one. Letting $a$ tend to one gives lower limit
at least $1/2$ along the hits. In the example the limit is therefore
exactly $1/2$ under abc.

The weak hypothesis is the one printed in
[Takeda, arXiv:1903.01076, Theorem 5.5, p. 19](https://arxiv.org/pdf/1903.01076#page=19)
(L15). For $P(X)=X^2-1$ the example satisfies its stated size condition
and has infinitely many solutions independently of abc. Thus the general
implication as written cannot be used alongside ordinary abc. This check
concerns that formulation alone. The example makes no assertion about
Bhargava factorials or a revised journal statement.

### V3.6 Two searches for adjacent squares

Among all 13,889 ordered pairs $q\ge2,r\ge1,qr\le2048$, the complete
list of $B_{q,r}+\sigma=m^2$ with $\sigma\in\lbrace-1,1\rbrace$ and $m\ge1$ is

| $q$ | $r$ | $\sigma$ | $m$ |
| ---: | ---: | ---: | ---: |
| 2 | 1 | −1 | 1 |
| 3 | 3 | 1 | 41 |
| 4 | 1 | 1 | 5 |
| 5 | 1 | 1 | 11 |
| 7 | 1 | 1 | 71 |

Run [python scripts/v_combinatorics.py](../scripts/v_combinatorics.py).
The first method loops over $q$, divides factorials and tests integer
square roots. The second loops over $r$, multiplying by $\binom{qr}r$
to extend a word by another letter class. It rejects nonsquares modulo
64, 63, 65 and 187 using complete residue tables. For the rest it
iterates $x\mapsto\lfloor(x+\lfloor n/x\rfloor)/2\rfloor$ from a power
of two above $\sqrt n$ and tests the final square exactly. For square $n$
the iterates decrease strictly above the root and never fall below it
by the arithmetic–geometric mean inequality. Both counts and sorted
lists agree. This is a finite check, without a search beyond the stated
range.

### V3.10 The scalar gap for a general integer

**Plain statement:** Assume ordinary integer abc. For every
$\varepsilon>0$ there exists $K\ge1$ such that for all positive integers
$B,m$ and integers $k\ge2$ with $B\ne m^k$, put
$D=|B-m^k|$, $H=\max(B,m^k)$, $g=\gcd(B,m^k)$,
$P=\operatorname{rad}(B)$ and $a=1/(1+\varepsilon)$. Then

$$
D\ge\frac{g^{1-a}H^{a-1/k}}{K^aP}.
$$

**Proof idea:** As in [E1.2](E-geometry.md), divide
$\min(B,m^k)+D=H$ by $g$. The three terms become pairwise coprime.
The radicals of the two endpoints are at most $P$ and $m$, and that of
the gap is at most $D/g$. Thus $(H/g)^a\le K^aPmD/g$.
Use $m\le H^{1/k}$ and rearrange.

**Lean:** `Brocard.power_gap_of_abc` in
[PowerGap.lean](../lean/Brocard/V/PowerGap.lean), with the explicit
hypothesis `habc : Brocard.AbcBound`.

## Remaining questions

- For $q=2,\ldots,6$, what additional argument handles the square shift?
  At $q=6$ the radical already exceeds the scalar threshold asymptotically.
- Can an explicit error term in V3.1 give a tractable last index for
  odd exponents at fixed $q$? The proof above proves eventual exclusion.
- At fourth powers, can one use the distribution of signs on primes
  $3\bmod4$ after reserving almost the entire $1\bmod4$ contribution for
  the quadratic factor? The equality of the leading terms is the obstacle
  shared with the factorial case.
