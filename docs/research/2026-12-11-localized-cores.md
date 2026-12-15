# The scale in the inert mass estimate

This sharpens [the inert mass argument](2026-12-11-prime-profile.md). Use its equations (H4), (P1), (P6) and related notation throughout. The changes below remove a loss when the conductor is well below the threshold and locate the failing primes.

## 1. Statement

Keep $L=\log n$, $M=\log L$, $N=\log M$, $c,\eta$ and the conductor hypotheses of §1. Fix sufficiently large absolute $C_{\rm dig},D$ as there, and set

$$
\beta_\ast=10^5 D C_{\rm dig}L^{-1/4}\sqrt M/N .
$$

There is a sufficiently small fixed $\beta^\dagger=\beta^\dagger(c,\eta)>0$ for which the estimate below holds uniformly for $\beta_\ast\le\beta\le\beta^\dagger$. Define

$$
\delta=\beta/10^5,\qquad R=\log(1/\delta),\qquad
 a_0=\frac{\delta\log R}{D\sqrt R}.
$$

If the conductor fails (H1) at $\beta$, then for sufficiently large $n$

$$
\sum_{\substack{n^{a_0}\le p\le n^{1-\delta}\\
       p\text{ odd prime},\ v_p(n!)\text{ odd},\ \chi(p)=-1}}
      \frac{\log p}{p}
 \ge L\delta\exp(-C\sqrt{R\log R})                                  \tag{L1}
$$

for an absolute $C$. This also gives at least

$$
(\delta/a_0)n^{a_0}\exp(-C\sqrt{R\log R})
$$

distinct failing primes in that range, by the maximal size of $(\log p)/p$ there.

In particular, for $T=\log_n q$ and $P_\ast(n)=M/(4\log 2)-\tfrac12\log_2 M+\log_2 N$, there are absolute positive constants $C_0,C_1$ such that

$$
T\le P_\ast(n)-C_0\quad\Longrightarrow\quad
 I_n(\chi)\gg L\thinspace2^{-T}
   \exp\big(-C_1\sqrt{(T+1)\log(T+2)}\big) .                       \tag{L2}
$$

This holds uniformly for all nonprincipal primitive quadratic $\chi$ with all conductor primes at most $n$, at every sufficiently large $n$, with an absolute implied constant. The same lower bound holds for the sum restricted to

$$
n^{c_2 2^{-T}\log(T+2)/\sqrt{T+1}}\le p\le n^{1-c_2 2^{-T}}         \tag{L2a}
$$

for some absolute $c_2>0$. This recovers the order of magnitude of [A5.11](2026-12-11-dilated-difference.md) for bounded $T$ in this conductor class and applies up to the near-threshold profile.

## 2. A shorter sieve error

First we prove (L1) along every sequence with $n\to\infty$, $\beta\ge\beta_\ast$ and $\beta\to0$, with one fixed absolute $C$. This suffices for the stated fixed upper endpoint. Indeed if no $\beta^\dagger>0$ and $n_0$ worked for that $C$ and the fixed $c,\eta$, for every $j$ we could choose a failure at some $n\ge j$ with $\beta_\ast\le\beta\le1/j$, contradicting the sequential statement. We may decrease $\beta^\dagger$ to ensure $R>10$ throughout the final range.

Along such a sequence $R\to\infty$ and $R\le M$ eventually. We have

$$
a_0\ge C_{\rm dig}L^{-1/4}
$$

since $\log R/\sqrt R\ge N/\sqrt M$ eventually. Take

$$
\lambda=\delta/(100R),\qquad y=n^\lambda,\qquad Z=n^{1-\delta}.
$$

Thus $a_0/\lambda=100\sqrt R\log R/D$, which exceeds one eventually. In §2 of the manuscript (H2) still holds. In the proof of [A5.20, §2](2026-12-11-adaptive-cores.md) the upper bound $\beta\le1/M$ can be replaced by $\beta=o(1)$. The counts and weight losses use $\log(1/\beta)=O(M)$, $d_1 M=o(\beta L)$ and $d M=o(L)$ as before. The shifts on the progressions use $\beta 2^k\le\eta/100$ at the first failed index. Fitting the long shifts on the undilated interval needs $\beta/10<\eta/4$, and absorbing the final phase factor $n^{4\delta}$ and the complete-period error needs only $\delta=o(1)$ relative to the fixed savings there. All these conditions hold. The (H3) argument uses $\delta=o(1)$ and $\delta L\gg L^{3/4}$. Formula (H3a) follows unchanged from [A7.13](2026-12-11-budgeted-digits.md).

We replace (H4) by

$$
\sum_{\substack{\log m/L\in K\cr p\mid m\ \Rightarrow\ p>y}}\chi(m)/m
 \ll L^{-10}+e^{-20R}
 \qquad(K\subseteq[1-5\delta,1-\delta]\text{ an interval}).          \tag{L3}
$$

To avoid a factor $L$ in the sieve error, group the primes through $y$ in finite bands

$$
\mathcal B_i=\lbrace p:y^{2^{-i-1}}<p\le y^{2^{-i}}\rbrace,\qquad i=0,1,\ldots
$$

stopping once the upper endpoint falls below 2. Let $k_i$ be the smallest even integer at least $10(R+i)$. For $m$ let $r_i(m)$ count its distinct prime divisors in $\mathcal B_i$, and define

$$
P_i(m)=\sum_{j=0}^{k_i}(-1)^j\binom{r_i(m)}j,\qquad
 Q_i(m)=\binom{r_i(m)}{k_i},\qquad B_i(m)=\mathbf1_{r_i(m)=0}.
$$

Then $0\le P_i-B_i\le Q_i$, by the alternating binomial identity giving $P_i=\binom{r_i-1}{k_i}$ for $r_i\ge1$. Consequently

$$
0\le\prod_i P_i-\prod_i B_i\le\sum_i Q_i\prod_{j\ne i}P_j.         \tag{L4}
$$

Each product on the right, and $\prod_i P_i$, expands in indicators $\mathbf1_{d\mid m}$ with coefficients of modulus at most one. All divisors satisfy

$$
d\le y^{\sum_i k_i2^{-i}}\le y^{20R+24}\le n^\delta
$$

eventually, since the bands are disjoint. Thus $\prod_i P_i$ can be used against $\chi(m)/m$ at cost $O(L^{-10})$ by (H2) and the small-divisor proof of (H4).

For the nonnegative majorant on the right of (L4), first sum against $1/m$ on the interval. For each divisor the answer is

$$
L|K|/d+O(n^{-1+5\delta})
$$

by harmonic summation, since the original lower endpoint is at least $n^{1-5\delta}$. There are at most $n^\delta$ divisors per product and $O(1+\log\log y)=O(M)$ products. The total endpoint error is negligible. Evaluate the main term by treating the prime divisibility events independently with probabilities $1/p$, which gives exactly $1/d$ on each squarefree divisor.

Write $V_i=\prod_{p\in\mathcal B_i}(1-1/p)$ and $S_i=\sum_{p\in\mathcal B_i}1/p$. Mertens gives $S_i=O(1)$ and hence $V_i\gg1$ uniformly, including the final bounded range. In the independent model $\mathbb E B_i=V_i$ and $\mathbb E Q_i\le S_i^{k_i}/k_i!$. Thus for all sufficiently large $R$,

$$
\epsilon_i:=\mathbb E Q_i/V_i\le e^{-30(R+i)},
 \qquad \mathbb E P_i\le V_i(1+\epsilon_i).
$$

Independence between bands bounds the full main term by

$$
L|K|\left(\prod_i V_i\right)\exp\Big(\sum_i\epsilon_i\Big)
    \sum_i\epsilon_i
 \ll \frac{L\delta}{\log y}e^{-30R}
 =100R\thinspace O(e^{-30R}) .
$$

This proves (L3) by (L4) and $|\chi|\le1$.

## 3. Other parameter checks

In the rest of the manuscript keep the smoothing length $h_0=L^{-7/8}$. The new $\lambda$ is at least $\delta/(100M)$. The smoothing error in §3.1 still satisfies the same $O(L^{-1/3})$ bound and (H6) becomes $O(L^{-1/3}+e^{-20R})$ by (L3). Only these replacements are needed.

* Assume the left side in (L1) at most $L\delta T_0$, where $T_0=\exp(-C\sqrt{R\log R})$. In (U2) only this localized mass is needed for $\xi_1$ since $t_p\ge a_0$ and $p\le Z$ on that part. We now have $\mu_0=O(\log R)$, $\xi_0\ll\delta R^{O(1)}$ and $\mu_1\ll R T_0$. Conductor errors are still negligible since $\lambda L\gg L^{3/4}/M$.
* For (H11) set $s_0=(\log R)/(10a_0)$. Thus $s_0\delta=D\sqrt R/10$ and $s_0=o(\lambda L)$. The moment is $\le\exp(O((\log R)R^{1/5}))$. The lower bound in (Q2) is unchanged. The upper bound now costs $O(L^{-1/3}+e^{-20R})$. Multiplying by $E(\mathbb R)=R^{O(1)}$ gives $o(\delta)$ as needed for (U3), since $R\le M$ and $\delta\gg L^{-1/4}$.
* In the translation estimates only, use $R$ in place of $M$ as the large parameter. In §4 rename the local cell width $2v$ to avoid conflict with $R$. On $\delta\le v\le R\delta$ the small-jump mass is $O(R^2)$, the sum of the outside cell coefficients is $O(R)$ by $\log(1/\delta)=R$, and $R\delta=o(1)$. Thus (Q3) holds with exponent $C_Q\sqrt{R\log(32v/\delta)}$. In §6.1 use the same coefficient bound and $A_\ast\ll R$ to get (P6) with exponent $C_P\sqrt{R\log R}$.
* In §6.2 the moment tail beyond $R\delta$ costs $\exp(-(D/10)R^{3/2}+O((\log R)R^{1/5}))$ against $B(\mathbb R)\ll1/\lambda=100R e^R$ up to an absolute factor. Up to $R\delta$ the exponent after (Q3) is at most $-(D/10-3C_Q)\sqrt R+O((\log R)R^{1/5})$. The residual measure $R_1$ has mass $R^{O(1)}T_0$ and first moment $\delta R^{O(1)}T_0$ as upper bounds. Thus the original choices $D>10(3C_Q+1)$ and $C>C_P+1$ give the same contradiction.

This proves (L1). The sieve and all changes above use only the estimates already cited in the manuscript.

## 4. A single bound at all conductor sizes up to the profile threshold

Fix absolute $1/(4\log 2)<c<1/(2\log 2)$ and admissible $\eta$. With $\beta^\dagger$ as established for these fixed parameters, set

$$
b_\ast=\min\lbrace\beta^\dagger,\eta/200\rbrace,\qquad \beta=b_\ast2^{-T}.
$$

Choose an absolute $C_0$ so that $T\le P_\ast(n)-C_0$ implies $T\le\log_2(b_\ast/\beta_\ast)$ and $T\le cM$ eventually. This is possible since $\log_2(b_\ast/\beta_\ast)=P_\ast(n)+\log_2(b_\ast/(10^5 D C_{\rm dig}))$. Thus $\beta_\ast\le\beta\le\beta^\dagger$. The profile (H1) fails by (U4) of the manuscript since $\log_2(\eta/(100\beta))\ge T+1$.

Now $\delta=(b_\ast/10^5)2^{-T}$ and $R=T\log 2+\log(10^5/b_\ast)$. Hence $R\asymp T+1$, $\log R\asymp\log(T+2)$ and

$$
a_0\asymp 2^{-T}\log(T+2)/\sqrt{T+1}
$$

with absolute constants. Estimate (L1) gives (L2) on taking $C_1$ sufficiently large. Its prime interval is contained in (L2a) for sufficiently small absolute $c_2$, proving that assertion as well. This argument uses no effective onset or change to the leading coefficient in (Q1).
