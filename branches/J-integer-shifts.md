# Arbitrary integer shifts in $n!+p=m^k$

Here $n,m,k$ are positive integers and $p$ is the shift. The results for $p>0$ allow every composite value. Bounds in $|p|$ also hold below the factorial. The [local criterion for a prescribed shift](J-generalized.md#j24-solvability-at-all-factorial-moduli) gives an unconditional restriction on the possible exponents. For $k=1$, the solution is $m=n!+p$ whenever this is positive. In what follows $k\ge2$.

For a **prescribed** positive $p$, ordinary integer abc implies finitely many triples $(n,m,k)$ with a single bound on $n$ for all exponents. For a **varying** shift, the smallest positive composite shift leading to any perfect power has size $(n!)^{1/2+o(1)}$. If every prime factor of the shift occurs at least twice, the corresponding minimum is $(n!)^{1+o(1)}$. The exponent describes the ratio of logarithms as $n\to\infty$.

### J7.1 The primes of an arbitrary shift

**Plain statement:** Put $F=n!$, $X=m^k$, $D=|p|=|X-F|>0$, $H=\max(F,X)$ and $g=\gcd(F,X)=\gcd(F,D)$. For any positive integer $z$, let $r_n(z)$ be the product of its distinct prime factors $q>n$, and let $s_n(z)$ be the product of those $q>n$ with $v_q(z)=1$. Empty products equal one. Write $R_n=\prod_{q\le n}q$, with $q$ prime throughout. Assuming abc, choose $0<\varepsilon<1$, its constant $K_\varepsilon\ge1$, and $a=1/(1+\varepsilon)$. For all $m,n,k$ as above,

$$
r_n(D)\ge\frac{(H/g)^{a-1/k}}{K_\varepsilon^a R_n},\qquad
D\thinspace s_n(D)\ge\frac{H^{2a-1}}{K_\varepsilon^{2a} R_n^2}. \tag{1}
$$

In particular, for every $\eta>0$, eventually $D\thinspace s_n(D)\ge F^{1-\eta}$ uniformly in $m,k$. If $D\le F^{1-\delta}$ with fixed $0<\delta<1$, the primes above $n$ occurring exactly once in the shift have product at least $F^{\delta-\eta}$ eventually.

**Proof idea:** Divide the endpoints and their difference by $g$. The ordered positive abc triple has height $H/g$ and is pairwise coprime. Its small primes cost at most $R_n$ in total. Its primes above $n$ come from $m$ or $D$. Therefore

$$
(H/g)^a\le K_\varepsilon^a R_n\thinspace r_n(m)r_n(D).
$$

Since $g\mid F$, the part of $X/g$ above $n$ is a $k$-th power. Thus $r_n(m)\le(X/g)^{1/k}$, proving the first inequality in (1). Also $r_n(D)^2\le(D/g)s_n(D)$ by comparing prime exponents. Squaring the first bound and multiplying by $g$ gives a numerator $g(H/g)^{2a-2/k}\ge H^{2a-1}$, since $k\ge2$, $g\ge1$, and $H/g\ge1$. Finally $R_n\le4^n$, whereas $\log F\sim n\log n$. Choose $a$ close to one before letting $n$ grow. The proof uses the ordinary integer abc inequality. [Luca, equation (4)](https://hrcak.srce.hr/file/7833#page=2)

### J7.2 How small composite and powerful shifts can be

**Plain statement:** For fixed $h\ge2$, let $C_h(n)$ be the least positive composite shift for which $F+p=m^k$ for some $k\ge h$. For $n\ge7$ let $W(n)$ be the least positive powerful shift giving any exponent $k\ge2$. An integer is powerful if every prime dividing it occurs with exponent at least two. Let $B(n)$ be the least positive *square* shift giving a *square*. Under ordinary abc,

$$
\frac{\log C_h(n)}{\log F}\longrightarrow 1-\frac1h,\qquad
\frac{\log W(n)}{\log F}\longrightarrow 1,\qquad
\frac{\log B(n)}{\log F}\longrightarrow 1.
$$

**Proof idea:** Multiplying the first inequality in (1) by $g$ gives $D\ge H^{a-1/k}g^{1-a+1/k}/(K_\varepsilon^a R_n)$. This bounds every gap below by $F^{1-1/h-\eta}$ for all sufficiently large $n$ and all $k\ge h$, for any given $\eta>0$. For the upper bound choose $k=h$ and the first multiple of four strictly above $F^{1/h}$ as $m$. For $n\ge4$ the positive shift $m^h-F$ is divisible by four, and the mean value theorem bounds it by $4h(F^{1/h}+4)^{h-1}$. Thus the composite restriction costs no power of $F$.

For powerful shifts $s_n(D)=1$, so (1) gives the lower bound $F^{1-\eta}$. Conversely H2.2 supplies, for every $n\ge7$, a positive square shift $t^2$ making $F+t^2$ square, with $4n(n-1)t^2\le F$. Hence $W(n)\le B(n)\le F/[4n(n-1)]$. These bounds also explain how a square shift can be a vanishing fraction of $F$ and still have logarithmic exponent one. [Balanced factorial factorization, H2.2](H-variants.md#h22-a-balanced-pair)

### J7.3 What a prescribed shift implies for the index

**Plain statement:** Under abc, each fixed nonzero integer $p$ has only finitely many solutions with $m\ge2$, across all $k\ge2$. For positive $p$ the condition $m\ge2$ is automatic. For all sufficiently large $X$, let $N_h(X)$ be the largest $n$ permitting some $0<p\le X$ and $k\ge h$, for fixed $h\ge2$. Then

$$
N_h(X)\sim \frac{h}{h-1}\frac{\log X}{\log\log X}.
$$

Restricting $p$ to composite integers gives the same asymptotic. Restricting $p$ to powerful integers and allowing $k\ge2$ gives leading constant one. These are maxima over the allowed shifts and supply upper bounds for an individually prescribed shift.

**Proof idea:** The uniform gap bound in J7.2 tends to infinity for either sign of $p$. For bounded $n$ and $m\ge2$, the integer $F+p\ge2$ bounds $k\le\log_2(F+p)$, and each $k$ determines at most one positive $m$. When $m=1$ the shifts $p=1-n!$ admit every exponent at that index. For $p=0$, $1!=1$ accounts for $n=1$; beyond it Bertrand's postulate gives a prime of valuation one in $n!$. [Factorial power exclusion, J1.2](J-generalized.md#j12-shift-zero)

For the asymptotic, if a positive minimum $A(n)$ has $\log A(n)\sim\alpha n\log n$, evaluating at $n=\lfloor c\log X/\log\log X\rfloor$ gives $\log A(n)\sim\alpha c\log X$. Every $c<1/\alpha$ thus provides an admissible index eventually. For $c>1/\alpha$, the eventual lower bound $(\alpha-\eta)n\log n\le\log A(n)$ excludes all larger indices when $(\alpha-\eta)c>1$. Apply J7.2. For unrestricted positive shifts use the same lower bound and the available composite upper bound. The argument gives an asymptotic with an unspecified threshold. Luca's Proposition 1 gives fixed $p$, fixed $k$ finiteness upon substituting $P(x)=x^k-p$. [Luca, Proposition 1](https://hrcak.srce.hr/file/7833#page=2)

### J7.4 The composition of shifts near the nearest powers

**Plain statement:** Fix $k\ge2$. Take either the first $k$-th power above $F$ or the first below it, and put $D=|m^k-F|$. Under abc,

$$
\frac{\log s_n(D)}{\log F}\longrightarrow 1-1/k,\qquad
\frac{\log s_n(m)}{\log F}\longrightarrow 1/k,\qquad
\frac{\log\gcd(F,D)}{\log F}\longrightarrow0.
$$

For either shift separately, there is a prime occurring exactly once in it of size at least $(1-1/k-o(1))n\log n$. The corresponding bound in $m$ is $(1/k-o(1))n\log n$. Across $m$ and its shift together the coefficient is one.

**Proof idea:** In fact the argument covers any sequence with $D\le F^{1-1/k+o(1)}$. The nearest powers on each side satisfy this by the mean value theorem, and $H/F\to1$. By J7.2's gcd-sensitive inequality,
$g^{1-a+1/k}\le F^{1-a+o(1)}$ for each fixed $a<1$ sufficiently close to one. Take logarithms, then let $a$ tend to one to obtain $g=F^{o(1)}$. Equation (1) now gives $\log r_n(D)/\log F\to1-1/k$. The normalized abc triple in J7.1 then gives $\log r_n(m)/\log F\to1/k$ using $m=F^{1/k+o(1)}$. For either $z=m$ or $D$, the inequality $r_n(z)^2/z\le s_n(z)\le z$ transfers the limits to primes occurring once. For these shifts the two sets of primes are disjoint, since any prime dividing both $m$ and $D$ divides $F$. Finally $\log s_n(z)\le\theta(L)$ for the largest such prime $L$, where $\theta(x)=\sum_{q\le x}\log q\sim x$. The joint bound follows by applying the same argument to the product of the two disjoint sets. [Prime number theorem in Chebyshev form](https://doi.org/10.1007/s11139-016-9839-4)

### J7.5 Large exponents force large prime factors in every shift

**Plain statement:** Assume ordinary abc. There is a single $N$ such that for all $n\ge N$, every $m\ge1$ and every $k\ge10$,

$$
\prod_{\substack{q\mid |m^k-n!|\cr q>n}}q>\exp(n/1000).
$$

At least one prime factor of the shift exceeds $1.001n$ for all sufficiently large $n$. Both conclusions allow arbitrary shift size and either sign. More generally, along every sequence with $n\to\infty$ and $k\to\infty$, the largest prime factor of the shift divided by $n$ tends to infinity.

**Proof idea:** Let $T=F/g$, $U=m^k/g$, $H'=\max(T,U)$ and $Q=r_n(D)$. Write $U=U_s L^k$ with $U_s$ supported on primes at most $n$ and $L$ the part of $m$ above $n$, including multiplicities. Fix $a=999/1000$, corresponding to $\varepsilon=1/999$. The normalized abc inequality gives

$$
K_\varepsilon^a e^{\theta(n)}Q\ \ge\ (H')^a/L
\ \ge\ (T^{7/10}U_s^{3/10})^a.
$$

The second step uses $H'\ge T^{7/10}U^{3/10}$ and $3ak/10\ge1$.

For $q\le n$ let $j=v_q(F)$ and $e=v_q(m)$. Its coefficient in $\log(T^{7/10}U_s^{3/10})$ is
$[7(j-ke) _ ++3(ke-j) _ +]/10$, where $x_+=\max(x,0)$. With $r=j\bmod k$ this is at least $w_k(j)=\min(7r,3(k-r))/10$, as the two multiples of $k$ nearest to $j$ minimize the one-sided costs. For fixed $j$, every prime in $(n/(j+1),n/j]$ has $v_q(F)=j$ once $n>(j+1)^2$. The prime number theorem gives their logarithmic mass $n/[j(j+1)]+o(n)$.

| Exponents | Retained bands | Lower sum $S=\sum_j w(j)/(j(j+1))$ |
|---|---|---|
| $k=10$ | $1\le j\le17$, $w=w_{10}$ | $40948337/40840800$ |
| $k\ge11$ | $1\le j\le10$, $w=w_{11}$ | $30873/30800$ |

For the second row, $j<k$ and $w_k(j)\ge w_{11}(j)$. Dropping other bands costs only nonnegative contributions. The two finite lists of fixed intervals make the $o(n)$ uniform in $k$. Both rows have $aS>1001/1000$, so $\liminf\log Q/n\ge a\min(S)-1>1/1000$ uniformly. Primes confined to $(n,1.001n]$ would have total logarithmic mass at most $(1/1000+o(1))n$, contradicting that strict margin. [Lean verification of the valuation inequalities and exact margins](../lean/ShiftValuationBands.lean)

### J7.6 A sharp bound when the exponent grows

**Plain statement:** With $Q=r_n(|p|)$, for every $0<\eta<1$ there is a constant $C_\eta$ such that under ordinary abc

$$
\log Q\ge (1-\eta)n\log\min(k,n)-C_\eta n \qquad(n,k\ge2).
$$

In particular, along any sequence with $n,k\to\infty$, the largest prime factor of the shift is at least $(1-o(1))n\log\min(k,n)$. The coefficient one for $\log Q$ is optimal even for positive shifts. For every sequence $k\to\infty$ with $k\le n$ it is attained in the limit by a choice of positive shifts.

**Proof idea:** Choose the abc parameter $a<1$ and a weight $0<\lambda<1$ with $a\lambda>1-\eta$. For $k$ sufficiently large in terms of $\eta$, $ak(1-\lambda)\ge1$, so the argument of J7.5 gives

$$
K_\varepsilon^a e^{\theta(n)}Q\ge
   \big(T^\lambda U_s^{1-\lambda}\big)^a .
$$

For $Y=1+n/[(1-\lambda)k]$ and $Y<q\le n$, Legendre's formula gives $j=v_q(F)\le n/(q-1)<(1-\lambda)k$. If $q\nmid m$ the weight at this prime is $\lambda j$. If $q\mid m$, the weight is at least $(1-\lambda)(k-j)\ge\lambda j$. Since $j\ge n/q-1$, summing yields

$$
\sum_{Y<q\le n}j\log q\ \ge\ n\log\min(k,n)-O_\lambda(n).
$$

Indeed Mertens' formula gives $\sum_{q\le z}\log(q)/q=\log z+O(1)$ for $z\ge2$, and $\max(2,Y)\le (1+1/(1-\lambda))n/\min(k,n)$. The floor errors cost $\theta(n)=O(n)$. If $Y\ge n$, the right-hand side can be made nonpositive by the same $O_\lambda(n)$ allowance. Bounded $k$ can be absorbed into $C_\eta n$ using $Q\ge1$. The largest-prime assertion follows from $\log Q\le\theta(P^+(|p|))$ and the prime number theorem. [Vaughan, Theorem 9.24, equation (9.7)](https://personal.science.psu.edu/rcv4/FACPRIM.pdf#page=154)

For sharpness at prescribed $2\le k\le n$, write $F=h^kC$ with $h^k$ the largest $k$-th-power divisor. At $q\le n/k$ the exponent in $C$ is less than $k$, contributing in total at most $k\theta(n/k)=O(n)$ to $\log C$. The other primes contribute at most $n\sum_{n/k<q\le n}\log q/(q-1)\le n\log k+O(n)$ by the same Mertens formula and convergence of $\sum_q\log q/[q(q-1)]$. Take $t=\lfloor C^{1/k}\rfloor+1$, $m=ht$. The shift $p=h^k(t^k-C)$ is positive, and every prime of $h$ is at most $n$. Thus $Q\le t^k\le 2^k C$ and $\log Q\le n\log k+O(n)$. Together with the lower bound this proves the claimed limit. Another positive example is $m=2$, $k=\lceil\log_2(n!)\rceil$ for $n\ge3$. Here $0<p<n!$ since $3\mid n!$, and $k\ge n$ eventually. The lower bound and $Q\le p$ give $\log Q\sim\log(n!)$.

**Minimum on each side for a prescribed growing exponent.** Let $A_+(n,k)$ and $A_-(n,k)$ denote the minimum of $\log r_n(|m^k-F|)$ over positive integers $m$ with $m^k>F$ and $m^k<F$, respectively. Along every sequence with $n,k\to\infty$,

$$
A_-(n,k)\sim n\log\min(k,n),\qquad
A_+(n,k)\sim
\begin{cases}
 n\log k & k\le n,\\
 k\log\big(\lfloor F^{1/k}\rfloor+1\big) & k\ge n.
\end{cases}
$$

For $k\le n$, the positive construction above attains the upper bound. For the negative side use $m=h\lfloor C^{1/k}\rfloor$. Its shift is strictly negative because $F$ is not a $k$-th power, and its large-prime radical is at most $C$. For $k\ge n$ take $m=1$ on the negative side, giving $r_n(F-1)\le F$. The general lower bound proves the negative formula in both cases.

On the positive side with $k\ge n$, put $M=\lfloor F^{1/k}\rfloor+1$. Taking $m=M$ gives $A_+\le k\log M$. If $k/n$ stays bounded, $\log F<k\log M\le\log F+k\log2\sim\log F$, and the general lower bound suffices. If $k/n\to\infty$, then $g\le m^n$, since $v_q(F)\le n/(q-1)\le n\thinspace v_q(m)$ at every prime dividing $m$. The first bound in (1) gives, for all $m\ge M$,

$$
\log r_n(m^k-F)\ge(a-1/k)(k-n)\log M-O_a(n).
$$

Divide by $k\log M$, use $M\ge2$, then let $a\uparrow1$. Every sequence of ratios $k/n\ge1$ has either a bounded subsequence or a subsequence tending to infinity, including after restricting to any purported counterexample sequence. This proves the positive formula throughout. In particular if $k/\log(n!)\to\infty$, the respective minima are asymptotic to $k\log 2$ above the factorial and $\log(n!)$ below it.

**Verification.** These results have written proofs and independent AI referee review. The standalone Lean 4.24.0 file verifies the two valuation lemmas and the exact rational margins in J7.5. The abc, factorization and asymptotic arguments are written proofs.
