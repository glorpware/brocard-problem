# Exact agreement up to a shift between binary and ternary digit sums

Write $s_b(n)$ for the sum of the base $b$ digits of a nonnegative integer $n$. Use natural logarithms and $\mathrm e(t)=\exp(2\pi\mathrm i t)$. Set $\theta=\log 3/\log 4$ and let $z>0$ satisfy

$$
\frac{z+2z^2}{1+z+z^2}=\theta .
$$

Define $p^\ast_i=z^i/(1+z+z^2)$ for $0\le i\le2$, and write $H(p)=-\sum_i p_i\log p_i$. We first show that for any integer $h=h(X)=o(\log X)$,

$$
\liminf_{X\to\infty}
 \frac{\log\operatorname{card}\lbrace X\le n<2X:s_3(n)-s_2(n)=h\rbrace}{\log X}
 \ \ge\ \frac{H(p^\ast)}{\log 3}>0.9703592.                  \tag{1}
$$

This intermediate bound applies at $h=2$. A [sharper result](2026-12-11-sliced-digits.md) uses §§1–2 and replaces the biased high block by a joint tilt. The proof uses a biased block of ternary digits at the high end. Its binary digits are typically balanced on the scale of the whole length. A free middle block gives a concentration estimate on the square-root scale. We can then tune the low ternary digits to reach the exact target, because this changes binary point probabilities by very little.

## 1. Smoothing by binary carries

Take an integer $M\to\infty$, an odd positive integer $T\le M^{1/2}$ and a nonnegative integer $u$. Let $m$ be uniform on $0,\ldots,M-1$, and put

$$
D_u=s_3(m)-s_2(Tm+u),\qquad \phi_u(t)=\mathbb E\thinspace\mathrm e(tD_u).
$$

For $|t|\le1/2$ we first show, uniformly including in $u$,

$$
|\phi_u(t)|\ll\exp(-c t^2\log M)                            \tag{2}
$$

with an absolute $c>0$.

Let $H=2^j\asymp M^{1/16}$. We have

$$
|\phi_u(t)|^2\ll H^{-1}+\frac1H\sum_{1\le l<H}
 \left|\mathbb E\thinspace\mathrm e\big(t(D_u(m+l)-D_u(m))\big)\right|+H/M .
$$

Indeed, extend the summands by zero outside the interval and sum the $H$ translates by $0,\ldots,H-1$. Cauchy–Schwarz over the at most $M+H$ sites, followed by expansion of the square and division by $H^2M^2$, gives the diagonal term and the indicated correlations. Restoring the omitted endpoints in each correlation costs $O(H/M)$ after averaging. Here $D_u(m+l)$ uses the same formula also for $m+l\ge M$.

Reduce the two arguments of the ternary difference modulo $3^a\asymp H^2$ and the two arguments of the binary difference modulo $2^b\asymp TH^2$. Use the least such powers at least the indicated sizes. A difference of digit sums is unchanged unless there is a carry past the retained positions. With $Q=3^a2^b$ the distribution of $m\bmod Q$ differs from uniform in total variation by $O(Q/M)$. Under the uniform law, $m\bmod 3^a$ and $(Tm+u)\bmod 2^b$ are independent uniform residues by the Chinese remainder theorem and oddness of $T$. The carry probability is therefore at most

$$
l/3^a+Tl/2^b+O(Q/M)\ll H^{-1}
$$

since $Q/M\ll M^{-1/4}$. The truncated correlation factors up to the same error. Bound the ternary factor by one.

For the binary factor set $k=Tl$ and $Z=\mathrm e(-t)$. Write $k_i$ for the bit at $2^i$ in $k$. The mean over the uniform binary residue $v$ of $Z^{s_2((v+k)\bmod 2^b)-s_2(v)}$ equals

$$
(1,0)A_{k_0}\cdots A_{k_{b-1}}(1,1)^{\mathsf T},\qquad
 A_0=\begin{pmatrix}1&0\cr Z/2&Z^{-1}/2\end{pmatrix},\qquad
 A_1=\begin{pmatrix}Z/2&Z^{-1}/2\cr0&1\end{pmatrix}.
$$

Rows and columns are the incoming and outgoing carries. If the incoming carry and the added bit total one, the digit changes by $1$ or $-1$ with equal probabilities. Otherwise it stays fixed. The last carry is discarded.

For each matrix, the maximum over its rows of the sum of absolute entries is one. For this submultiplicative norm,

$$
\Vert A_0A_1A_0\Vert_\infty\le \tfrac14+|\tfrac14+Z/2|
 \le 1-\tfrac43t^2 .
$$

Indeed the first row achieves the displayed left bound and the second already satisfies it after $A_0A_1$. Use $|\tfrac14+Z/2|^2=9/16-\tfrac12\sin^2(\pi t)$, concavity of the square root and $|\sin(\pi t)|\ge 2|t|$.

Include $l=0$ to upper-bound the sum of absolute binary correlations. Over $0\le l<H$, the low $j$ bits of $Tl$ are independent fair bits. We have $b\ge j$, so we may test disjoint consecutive triples among these bits. Each has probability $1/8$ of being $010$. The mean absolute correlation is at most $(1-t^2/6)^{\lfloor j/3\rfloor}$. This proves (2).

## 2. Transferring a point probability

For each fixed $C>0$ and each $\eta>0$ there is a fixed $\rho>0$ such that, for all sufficiently large $M$, uniformly for $u\le M^C$, $0\le w\le M^\rho$ integers and all integers $v$,

$$
\left|\Pr(D_{u+w}=v)-\Pr(D_u=v)\right|\le \frac{\eta}{\sqrt{\log M}}.   \tag{3}
$$

Take $0<\rho<1/2$ and let $B=2^b$ be the least power of two at least $M^\rho(\log M)^2$. Eventually $B\le M$. Since $T$ is odd, each residue of either $Tm+u$ or $Tm+u+w$ modulo $B$ has probability at most $2/B$. The low binary digit sums thus have mean absolute deviations $O(\sqrt b)$ from $b/2$, by the second moment for $b$ independent fair bits. A carry into the remaining part has probability at most $2w/B$ and changes its sum by at most $O_C(\log M)$. Consequently

$$
|\phi_{u+w}(t)-\phi_u(t)|\ll
 |t|\big(\sqrt b+O_C(1/\log M)\big).
$$

Integrate over $|t|\le R/\sqrt{\log M}$ for a fixed $R>0$ and use (2) elsewhere in $[-1/2,1/2]$. Fourier inversion bounds the left side of (3), multiplied by $\sqrt{\log M}$, by

$$
O(R^2\sqrt{\rho})+O\left(\int_R^\infty e^{-c x^2}\thinspace dx\right)+o_{C,R,\rho}(1).
$$

Choose $R$ large and then $\rho$ small. The bound also holds when the integer $v$ and shift $w$ are selected using the distribution at $u$.

## 3. Binary balance of a biased ternary block

Fix positive digit probabilities $p_0,p_1,p_2$ with sum one. For independent digits $\xi_i$ of this law put $U=\sum_{i=1}^K\xi_i3^{K-i}$. Let $k=K\log_2 3+O(1)$ be integral, $1/2\le\lambda\le1$, and $0\le c_0\le 11$. For $Y=c_0+\lambda U/3^K$ we have

$$
s_2(\lfloor 2^kY\rfloor)=k/2+o(K)
 \quad\text{in probability as }K\to\infty,                     \tag{4}
$$

allowing the deterministic parameters $c_0,\lambda$ to depend on $K$.

To prove this, fix an integer $h'\ne0$. It suffices to show

$$
\mathbb E\left|\frac1k\sum_{j=0}^{k-1}\mathrm e(h'2^jY)\right|^2=o(1).
$$

Indeed, the sum of the first $k$ binary digits after the point counts $\lbrace2^jY\rbrace\in[1/2,1)$ for $0\le j<k$, using the terminating convention. The integer part contributes $O(1)$. Bound the interval indicator from above and below by continuous periodic functions with integrals arbitrarily close to $1/2$ and approximate each uniformly by a fixed trigonometric polynomial. The displayed second moment gives convergence in probability for every nonconstant harmonic. For this approximation one may convolve with $n^{-1}|\sum_{j<n}\mathrm e(jx)|^2$ where the sum starts at zero. The kernel has integral one and mass tending to zero outside every neighborhood of zero modulo one by the geometric series.

When the square is expanded, the absolute value of the expectation for $j>l$ is

$$
\prod_{i=1}^K |f(h'\lambda(2^j-2^l)3^{-i})|,
 \qquad f(t)=p_0+p_1\mathrm e(t)+p_2\mathrm e(2t).
$$

Fix an integer $W\ge1$. Write $a_j+\beta_j=\log_3(|h'|\lambda)+j\log_3 2$ with $a_j$ integral and $0\le\beta_j<1$. Except for $O_{h',W}(1)$ indices, $W\le a_j\le K$. Retain the $W$ factors with $i=a_j,a_j-1,\ldots,a_j-W+1$ and bound the others by one. This gives

$$
G_W((1-2^{l-j})3^{\beta_j}),\qquad
 G_W(t)=\prod_{r=0}^{W-1}|f(3^r t)|.
$$

The diagonal, the exceptional indices, and pairs of distance less than $\sqrt k$ cost $o(1)$ in the second moment. For the other pairs we may replace this bound by $G_W(3^{\beta_j})+o(1)$ by uniform continuity for fixed $W$.

Since $\log_3 2$ is irrational, the average of $G_W(3^{\beta_j})$ over $j<k$ tends to $\int_0^1 G_W(3^t)\thinspace dt$ uniformly in the initial angle. This follows by the same trigonometric approximation, with continuous upper and lower bounds at the endpoints. Each nonconstant harmonic has average tending uniformly to zero by the geometric series. The limit superior of the second moment is thus at most

$$
2\int_0^1 G_W(3^t)\thinspace dt\ll \int_0^1 G_W(x)\thinspace dx
 \le ((2+\tau)/3)^W,
 \qquad \tau=\max_{1/3\le x\le2/3}|f(x)|<1 .
$$

The first bound uses $x=3^t$ and period one. In the last integral the first $W$ ternary digits of $x$ are independent uniform, and each digit equal to one bounds the corresponding factor by $\tau$. Letting $W$ tend to infinity proves (4).

## 4. Reaching the exact target

Choose fixed $0<\epsilon<1/10$ and $0<\delta<\epsilon/4$. We will take $\delta$ small enough in terms of $\epsilon$. Let $D=\lfloor\log_3(X/3)\rfloor$ and $a=\lceil X/3^D\rceil$. Thus $3\le a\le9$ and $[a3^D,(a+1)3^D)\subseteq[X,2X)$. Put

$$
d=\lfloor\epsilon D\rfloor,\quad r=\lfloor\delta D\rfloor,\quad
 K=D-d-r,\quad M=3^d,\quad T=3^r .
$$

For $0\le U<3^K$ consider integers

$$
n=u+Tm+w,\qquad
 u=3^{d+r}(a3^K+U),\quad 0\le m<M,\quad 0\le w<T .
$$

They lie in the designated interval and have unique block representations. In particular

$$
s_3(n)-s_2(n)=s_3(a)+s_3(U)+s_3(w)+D_{u+w}(m).             \tag{5}
$$

Let $2^b$ be the least power of two at least $MT$ and set $Q=\lfloor u/2^b\rfloor$. For $w=0$ the binary quotient $\lfloor(u+Tm)/2^b\rfloor$ is either $Q$ or $Q+1$.

First vary $U$ according to §3. Choose probabilities $p_i\propto z_0^i$ with mean

$$
\mu=\frac{\theta-\epsilon-\delta}{1-\epsilon-\delta}.
$$

This is possible since $0<\mu<2$, and the mean increases continuously from zero to two as $z_0$ runs from zero to infinity. Its derivative in $\log z_0$ is the positive variance. Set $k=\lceil D\log_2 3\rceil-b=K\log_2 3+O(1)$ and $\lambda=3^D/2^{b+k}$. For $v=0,1$ we have

$$
Q+v=\lfloor 2^k(\lambda a+v2^{-k}+\lambda U/3^K)\rfloor .
$$

Therefore (4) and the law of large numbers yield simultaneously

$$
s_2(Q+v)=k/2+o(D)\quad(v=0,1),\qquad
 s_3(U)=\mu K+o(D),\qquad -\log\Pr(U)=K H(p)+o(D) .           \tag{6}
$$

Here $\Pr(U)$ means the mass of the particular word. For the last two estimates apply Chebyshev's inequality to the independent digits and their negative log probabilities. We can choose all the error bounds in (6) to be deterministic $o(D)$ on a set of probability tending to one, by taking successively smaller fixed relative tolerances. The number of such words is at least $\exp(KH(p)-o(D))$ by the last estimate.

Fix any such word $U$ and now vary $m$ uniformly. We claim with an absolute constant

$$
\mathbb E_m\left[\left(s_3(m)-s_2((u+Tm)\bmod 2^b)-d+b/2\right)^2\right]\ll d .
$$

The ternary term has mean $d$ and variance $2d/3$. For the binary part split at the least power $2^{b_0}$ at least $T$. Since $2^{b_0}<2T\le M$ eventually, each residue of the bottom $b_0$ bits has mass at most twice uniform. For the next $b-b_0$ bits, the progression of length $M$ with step $T$ spans less than $2^b$. Modulo $2^b$ it meets each interval of length $2^{b_0}$ in at most four points, since there is at most one wrap and $2^{b_0}<2T$. Thus each block value has mass at most eight times uniform, by $2^{b-b_0}\le2M$. Each of the two bit sums has mean squared deviation from half its length bounded by a constant times that length, by comparison with independent fair bits. Summing these bounds proves the claim since $b=O(d)$. No independence between the blocks of different bases is needed.

Consequently on at least half the $m$, the integer

$$
s_3(a)+s_3(U)+D_u(m)
$$

belongs to the union of two intervals of radius $C_1\sqrt d$ with $C_1$ absolute. Their centers, for $v=0,1$, are

$$
s_3(a)+s_3(U)+d-b/2-s_2(Q+v)
 =\mu K+d-\theta D+o(D)=-r+o(D).
$$

Since $h=o(D)$ and $\delta>0$ is fixed, both intervals lie in $[h-2r,h]$ eventually. Some integer $y$ in this range therefore occurs with probability at least $c_1/\sqrt{\log M}$, with $c_1>0$ absolute. Choose $0\le w<3^r$ with $s_3(w)=h-y$. Every integer between $0$ and $2r$ is available by using twos and at most one digit equal to one.

In (3) take $C=3/\epsilon$ and $\eta=c_1/2$. Choose $\delta<\min(\epsilon/4,\rho\epsilon/2)$ from the outset. Then $T\le M^{1/2}$, $u\le M^C$ and $w\le M^\rho$ eventually. Thus $s_3(a)+s_3(U)+D_{u+w}(m)=y$ still holds with probability at least $c_1/(2\sqrt{\log M})$. By (5) each successful $m$ gives the desired target $h$. Different words and different $m$ give distinct integers.

The count is at least $\exp(KH(p)-o(D))M/\sqrt{\log M}$ up to an absolute factor. Taking logarithms and dividing by $\log X=D\log3+O(1)$ gives a limit inferior at least

$$
\epsilon+(1-\epsilon-\delta)\frac{H(p)}{\log 3}.
$$

Let $\epsilon$ decrease to zero with any admissible fixed choice of $\delta$ for each $\epsilon$. The probabilities converge to $p^\ast$ by continuity, proving the first inequality in (1).

## 5. Checking the numerical comparison

For any positive probability vector $p$ of mean $\theta$, the inequality $\log x\le x-1$ gives $H(p)\le-\sum_i p_i\log p^\ast_i=H(p^\ast)$. Take

$$
p=(1-\theta+47/200,\ \theta-47/100,\ 47/200).
$$

For rational $x\ge1$ put $v=(x-1)/(x+1)$ and $S(x)=2\sum_{j=0}^{29}v^{2j+1}/(2j+1)$. By integrating a geometric series,

$$
S(x)\le\log x\le S(x)+\frac{2v^{61}}{61(1-v^2)}.
$$

Using $x=3,4$ gives $0.7924812503<\theta<0.7924812504$ and $\log3<1.0986122887$. If $p_i^-,p_i^+$ are the lower and upper endpoints obtained from these rational bounds on $\theta$, direct rational substitution gives

$$
H(p)\ge \sum_i p_i^- S(1/p_i^+)>1.0660485838
 \gt 0.9703592\cdot1.0986122887 .
$$

This proves the numerical inequality without any digit-distribution input.
