# An exact power for binary–ternary digit collisions

Use natural logarithms. Write $s_b(n)$ for the sum of the base $b$ digits of $n$. Define

$$
F(t)=\frac{\log(1+e^t)}{\log 2}+\frac{\log(1+e^{-t}+e^{-2t})}{\log3}-1,\qquad
 \sigma=\min_{t\in\mathbb R}F(t).
$$

For every integer $h=h(X)=o(\log X)$,

$$
\operatorname{card}\lbrace X\le n<2X:s_3(n)-s_2(n)=h\rbrace=X^{\sigma+o(1)}.                  \tag{1}
$$

This includes $h=2$, the condition $v_2(n!/4)=2v_3(n!/4)$, and $h=0$. The expression for $\sigma$ is approximately $0.98151$. The formula is exact on the logarithmic scale only. The proof uses the elementary transfer of a point mass from §§1–2 of [the accompanying carries argument](2026-12-11-exact-carries.md). The main ingredient is a weighted count in a thin strip for two independent digit processes, uniform even in the scale-dependent slope. Everything here concerns all integers of the given size and supplies no direct count of Brown solutions.

The scale changes use the independence of the two integer bases under taking powers. The proof gives the needed projection estimate directly. It does not assume a digit-sum limit theorem, a slicing theorem or any hypothesis about the joint distribution at a single integer.

## 1. Fourier mass and densities for almost every slope

For $4/5<z<1$, consider independent random numbers $U,V$ on $[0,1]$. Their digits after the point are independent with the respective probabilities

$$
p_i=\frac{z^{-i}}{1+z^{-1}}\quad(0\le i<2),\qquad
 q_j=\frac{z^j}{1+z+z^2}\quad(0\le j<3).
$$

Write $\mu,\nu$ for their laws, $P_a(i),Q_b(j)$ for the probabilities of their first $a,b$ digits interpreted as integers, with leading zeros allowed. We first prove

$$
\int_{-R}^R|\widehat\mu(\xi)|\thinspace d\xi\ll R^{\alpha_2},\qquad
 \int_{-R}^R|\widehat\nu(\xi)|\thinspace d\xi\ll R^{\alpha_3},\qquad
 \alpha_2+\alpha_3<1\qquad(R\ge1).                                  \tag{2}
$$

Use the Fourier convention $\widehat\mu(\xi)=\int e^{2\pi i x\xi}d\mu(x)$. For one base $b=2,3$ and its digit weights $w_i$ write

$$
g(y)=\left|\sum_j w_j e^{2\pi \mathrm i j y}\right|,\qquad
 Th(x)=\sum_{j=0}^{b-1}g((x+j)/b)h((x+j)/b)
$$

where $\mathrm i$ is the imaginary unit. For $b=3$ Cauchy–Schwarz and finite character orthogonality give

$$
T1\le 3\sqrt{\sum q_j^2}\le 3\sqrt{1+0.8^2+0.8^4}/(1+0.8+0.8^2)<9/5.
$$

The squared mass decreases as $z$ increases toward one because its logarithmic derivative with respect to $\log z$ is twice the difference of the mean indices at $z^2$ and $z$, with the mean increasing by positive variance. For $b=2$ take $h(x)=1+|\sin(\pi x)|$. Write $A=\cos(\pi x/2),B=\sin(\pi x/2)$ on $0\le x\le1$, $u=2AB$, $d=(1-z)/(1+z)\le1/9$. The two values of $g$ are at most $A+dB,B+dA$ respectively. Thus

$$
\frac{Th(x)}{h(x)}\le \frac{(1+d)\sqrt{1+u}+u+d}{1+u}
 \le (1+d)\frac{\sqrt2+1}{2}<27/20 .
$$

For the second inequality the sign of the derivative is the sign of $1-d-(1+d)\sqrt{1+u}/2>0$. By independence the integral over $[0,b^k]$ is bounded by the integral of $T^k1$ over $[0,1]$, by retaining the first $k$ Fourier factors and changing variable $\xi=b^k x$ (equivalently, summing over the $b^k$ inverse branches). Positivity and the bounds on $Th$ yield (2) with $\alpha_2=\log_2(27/20)<4/9$ and $\alpha_3=\log_3(9/5)<5/9$ by taking ninth powers.

Let $1\le r<3$. On $R\le|\xi|\le 2R$, integration first in $r$ gives

$$
\int_1^3\int_{R\le|\xi|\le2R}|\widehat\mu(\xi)\widehat\nu(-r\xi)|\thinspace d\xi\thinspace dr
 \ll R^{\alpha_2+\alpha_3-1}.
$$

Consequently with any fixed $0<\beta<1-\alpha_2-\alpha_3$, for almost every $r$ the Fourier transform of $U-rV$ has finite absolute integral with weight $1+|\xi|^\beta$. Its law has a nonnegative continuous density $f_r$ supported on $[-r,1]$. Both its supremum and its Hölder constant of exponent $\beta$ are bounded by an absolute multiple of this integral, by Fourier inversion and $|e^{2\pi i u}-1|\ll |u|^\beta$. For the inversion one can pair the absolutely convergent inverse integral against smooth compactly supported test functions and use ordinary Fourier inversion for those tests. All these conditions on slopes are measurable by integrating the transforms, using countable dense sets when taking extrema of continuous functions.

## 2. Interior positivity

For almost every $r\in[1,3)$, $f_r(t)>0$ at **every** $-r<t<1$. To prove it, put

$$
m(a,r)=\lfloor\log_3(2^a r)\rfloor,\qquad r_a=2^a r/3^{m(a,r)} .
$$

On $\log_3 r\bmod 1$ this is a rotation through $a\log_3 2$, preserving Lebesgue measure in that coordinate. For almost every $r$ all these densities are continuous, $r$ is irrational, and there are arbitrarily large $a$ along a sequence with $r_a\to r$ and uniformly bounded Hölder constants for $f_{r_a}$. Indeed apply recurrence to each member of a countable family of rational intervals intersected with integer sublevel sets of the weighted integral in §1. In a finite measure space the points of a measurable set which never return have disjoint iterates under an invertible measure-preserving map, hence measure zero. Points with a last visit are contained in countably many preimages of that null set. This proves the claimed recurrence, keeping the integer bound fixed at any one exceeding the integral at $r$.

For $m=m(a,r)$ conditioning on prefixes gives the continuous identity

$$
f_r(t)=2^a\sum_{0\le i<2^a,\ 0\le j<3^m}
 P_a(i)Q_m(j) f_{r_a}(2^a t-i+r_a j).                                 \tag{3}
$$

The weights are positive. If an interior $t$ were a zero then every argument on the right would be a zero of $f_{r_a}$. Choose a closed interval of positive length inside $0<y<1$ on which $t+ry$ stays strictly inside $(0,1)$. For $j/3^m$ there, $2^a t+r_a j$ is a distance tending to infinity from either boundary of $[0,2^a]$. The fractional parts of these numbers become arbitrarily dense in the circle along the sequence. In fact for each tolerance a fixed finite consecutive segment of multiples of the irrational $r$ gives a net modulo one and still does to twice that tolerance with $r_a$ in place of $r$ for all large members. Translation preserves the net property. The net for an irrational follows from a nonzero arbitrarily small step modulo one by pigeonholing multiples and iterating the step. We may thus subtract integers $i$ in range to give a net of zeros in $[-3,1]$ to arbitrarily small tolerance. Uniform Hölder continuity would force $\sup f_{r_a}\to0$, contradicting integral one. This proves the assertion.

## 3. Uniform strip bounds at every slope

All constants below can depend on fixed $z$. For $r$ in a fixed compact subinterval of $(0,\infty)$ and $k\to\infty$ put $m=m(k,r)$, and define the new coordinate of a pair of prefixes by

$$
T_{i,j}=2^k t-i+r_k j .
$$

Uniformly for real $t$ and each fixed $C\ge4$,

$$
\sum_{|T_{i,j}|\le C}P_k(i)Q_m(j)\le 2^{-k+o(k)}.                    \tag{4}
$$

If $-r+\eta\le t\le1-\eta$ for a fixed $\eta>0$, then uniformly

$$
\sum_{|T_{i,j}|\le 4}P_k(i)Q_m(j)\ge 2^{-k-o(k)}.                    \tag{5}
$$

Both estimates hold with an arbitrary bounded change to the terminal ternary length $m$, provided we update $r_k=2^kr/3^m$ and, for the lower bound, enlarge the constant 4 if needed. We prove the case $m=\lfloor\log_3(2^k r)\rfloor$ first.

At an intermediate position the slope $s$ lies in $[1,3)$ and the current coordinate is denoted by $v$. A step of length $n$ takes $n$ new binary digits, $l=m(n,s)$ new ternary digits, and replaces $(s,v)$ by

$$
(s_n,\thinspace 2^n v-i+s_n j),\qquad (i,j)\ \text{of probabilities }P_n(i)Q_l(j).
$$

These steps compose exactly by integer division and independent digits. Denote the central interval by $J(s)=[-s+1/4,\thinspace3/4]$. The following elementary observation will allow bounded extra steps. Given $d_0>0$, $s$ in a fixed compact range of positive slopes, and $-s+d_0\le v\le1-d_0$, every sufficiently large step length admits some pair with resulting coordinate in $J(s_n)$. Indeed $y=(1-v)/(1+s)$ stays away from zero and one and $v+sy=1-y$. Round $3^l y$ to a nearest integer $j$. Then $2^n v+s_n j=2^n(1-y)+O(1)$ is strictly interior by a growing margin. Taking a nearest integer $i$ gives new coordinate in $[-1/2,1/2]\subset J(s_n)$. This pair has probability at least $\exp(-C_0 n)$ for an absolute $C_0$ when $n$ is sufficiently large, by positivity of all digit probabilities and $l=n\log_3 2+O(1)$.

Fix any small $\varepsilon>0$. We show that for every sufficiently large fixed $n$, on a set of slopes $s\in[1,3)$ of logarithmic probability at least $1-\varepsilon$ (a finite union of intervals), the following bounds hold with a constant $A_\varepsilon$ independent of $n$.

* For any $v$, the probability of landing in $[-D,D]$ is at most $A_\varepsilon 2^{-n}$ for fixed $D\ge 4+C$.
* For every $v\in J(s)$ the probability of landing in $J(s_n)$ is at least $2^{-n}/A_\varepsilon$.

Choose $0<c<1<M$ so that on a measurable set of logarithmic probability above $1-\varepsilon/4$ the density $f_s$ has minimum at least $c$ on $J(s)$, supremum at most $M$, and Hölder constant at most $M$, by §§1–2. The upper estimate follows there since landing in $[-D,D]$ forces $|U-sV-v|\le(D+3)2^{-n}$ regardless of the tails. For the lower bound choose $0<d_0<1/4$ very small in terms of $c,M,\beta$. Take a fixed sufficiently large number $b$ of binary steps for the preceding rounding observation with margin $d_0$. Require also that the slope after $a=n-b$ binary steps belongs to the same measurable set. The excluded logarithmic measure is at most $\varepsilon/2$, by rotation invariance. Apply (3) at length $a$ and $v\in J(s)$. Every nonzero density term has coordinate in $[-s_a,1]$ and such prefixes have total weight at most $8M2^{-a}$ by the upper argument with distance $4\cdot2^{-a}$ between the actual projection and $v$. The terms within distance $d_0$ of an endpoint contribute at most $8M^2d_0^\beta<c/2$ to (3), by vanishing at the endpoints. Thus the prefixes with margin at least $d_0$ have total weight at least $c2^{-a}/(2M)$. Apply the rounding observation with the last $b$ steps. This proves the claimed lower bound, with new coordinate actually in $[-1/2,1/2]$. All constants are fixed before increasing $n$.

For fixed $n$ these estimates, allowing doubled upper and halved lower constants, hold on a finite union of intervals of logarithmic probability at least $1-\varepsilon$. Indeed discard the finitely many breaks where an involved floor changes. The upper bound on the probability for a closed target holds on a neighborhood after relaxation by compactness, since the finite sum of closed indicators is upper semicontinuous in slope and initial coordinate, and one need only consider a bounded coordinate interval. For the lower bound use the open interior of $J(s_n)$, since the smaller interval just obtained lies inside it. The sum is lower semicontinuous and $J(s)$ has compact graph on compact slope intervals. A converging sequence of violating slopes and coordinates would contradict these semicontinuity statements. The open union of the neighborhoods has a finite subunion of measure at least $1-\varepsilon$.

Fix this $n$, use a fixed long enough initial step to handle the original compact slope range and margin $\eta$, then use steps of length $n$. Leave a remainder between $n$ and $2n-1$, large enough for the rounding observation. Among the full steps the fraction of bad slopes has limit superior at most $\varepsilon$ uniformly in the initial slope, by irrational rotation through $n\log_3 2$ and the finite union of intervals. To see the uniformity, approximate the interval indicators above and below by continuous periodic functions with close integrals, then by trigonometric polynomials, whose nonconstant terms have uniformly vanishing averages by the geometric series. The approximation follows for instance by convolution with the Fejér kernels of integral one concentrating at zero.

For (4), a successful terminal pair has coordinate in $[-D,D]$ at every normal intermediate step. Indeed expressing an earlier coordinate as the remaining binary prefix fraction minus the current slope times the remaining ternary prefix fraction plus the rescaled terminal coordinate gives absolute value at most $3+C$. Thus multiply the upper step bounds, using one at bad steps and the ends. For (5) stay in the central intervals throughout, using the elementary observation at bad steps and both ends. The logarithms of both bounds differ from $-k\log2$ in the required direction by at most

$$
O((\varepsilon+o(1))k)+O(k\log(2A_\varepsilon)/n)+O(n+1).
$$

Take $k\to\infty$, then $n\to\infty$ and finally $\varepsilon\downarrow0$. This proves (4) and (5). For a bounded change of the final ternary length, dropping digits from the end or appending arbitrary digits changes the coordinate by a bounded amount and preserves the total prefix mass when summed over extensions. Applying the upper estimate with an enlarged $C$ and allowing a larger fixed strip in the lower estimate proves the last assertion.

## 4. Digit sums in the strip

The function $F$ is strictly convex, with positive second derivative the sum of two positive variances divided by the respective logs. Its derivative is negative at zero since $1/\log4<1/\log3$, and positive at $\log(5/4)$ since $(5/9)\log3>(52/61)\log2$ (equivalently $3^{305}>2^{468}$). Let $t_\ast$ be its minimizing point. With $z=e^{-t_\ast}$, integers $n<2X$ have binary length at most $k=\lceil\log_2(2X)\rceil$ and ternary length at most $m=\lceil\log_3(2X)\rceil$. Use (4) with $t=0$, $r=3^m/2^k$, so $m=m(k,r)$ and $r_k=1$. Each $i=j=n$ counted in (1) has the same prefix probability

$$
\frac{\exp(-t_\ast h)}{(1+e^{t_\ast})^k(1+e^{-t_\ast}+e^{-2t_\ast})^m}.
$$

The strip bound therefore proves the upper bound in (1).

We record a lower bound allowing the end positions of the digit expansions to move. Take fixed $0<\tau<\log(5/4)$ and $z=e^{-\tau}$. Write $\lambda_2,\lambda_3$ for the mean digits with the two laws of §1, and $H_2,H_3$ for their entropies in nats. Given $3\le a\le9$ integral, $1/2\le\kappa\le1$ and a large positive integer $K$, let

$$
k=\lceil K\log_2 3\rceil+4,\qquad
 I_j=\lfloor\kappa(a3^K+j)\rfloor .
$$

There are at least

$$
\exp(kH_2+K H_3-k\log 2-o(K))                                     \tag{6}
$$

integers $0\le j<3^K$ giving

$$
s_3(j)=K\lambda_3+o(K),\qquad
 s_2(I_j+v)=k\lambda_2+o(K)\quad(v=0,1).
$$

All errors can be taken uniform over $a,\kappa$.

To prove this choose $r=\kappa 3^K/2^k$, $t=ar$. Thus $1/64\le r\le1/16$, $t$ is uniformly interior, and the final ternary length $K$ differs by at most one from $m(k,r)$. By (4)–(5) the independent prefix weight of pairs

$$
|i-\kappa(a3^K+j)|\le C
$$

is $2^{-k+o(k)}$ for a sufficiently large fixed $C$. Under this restriction each digit sum still differs from its tilted mean by $o(k)$ in conditional probability. In fact (4) holds unchanged when the two weights are parameterized by **separate** values of $z$ in $(4/5,1)$, as the proof only used the separate bounds (2) and positivity. For a fixed small real $\rho$, multiplying the binary weights by $e^{\rho s_2(i)}$ changes their normalized tilt from $\tau$ to $\tau+\rho$. Thus the conditional exponential moment of the centered sum is at most

$$
\exp\left(k\left[\log(1+e^{\tau+\rho})-\log(1+e^\tau)-\rho\lambda_2\right]+o(k)\right).
$$

The bracket is $O(\rho^2)$, proving exponential decay for each fixed positive relative deviation by the exponential Markov inequality with either sign. The ternary estimate follows by the same argument with digit parameter $-\tau$ perturbed to $-\tau+\rho$.

The $O(1)$ difference between $i$ and $I_j+v$ cannot create a macroscopic carry except on a negligible part of the strip. Take $l=\lfloor\delta k\rfloor$ with small fixed $\delta>0$, and $w=\lfloor l\log_3 2\rfloor$. Removing the last $l,w$ digits respectively puts the remaining prefixes in a strip of fixed width at the same initial slope and position. Their ternary length $K-w$ is within a bounded distance of $m(k-l,r)$. The upper bound for these prefixes is $2^{-k+l+o(k)}$. If $i$ lies within $C+2$ of a multiple of $2^l$, there are only $O_C(1)$ choices for the remaining binary word, and for each such choice only $O_C(1)$ ternary words by the original strip and $\kappa\ge1/2$. So the total weight of this event in the strip is

$$
\ll_C 2^{-k+l+o(k)}(\max_i p_i)^l(\max_j q_j)^w=2^{-k-\Omega_\delta(k)} .
$$

Indeed $(\max p_i)(\max q_j)^{\log_3 2}\le(5/9)(25/61)^{\log_3 2}<1/2$. Away from this event changing $i$ to $I_j+v$ affects only the last $l$ digits. First taking any fixed tolerances, then letting them decrease sufficiently slowly, yields the asserted $o(K)$ errors on a set of weight at least $2^{-k-o(k)}$. For each of its pairs $P_k(i)Q_K(j)=\exp(-kH_2-K H_3+o(K))$ by the formulas for the weights and the two digit estimates for $i,j$. Each $j$ has a bounded number of partners. This proves (6).

## 5. From a high block to an exact collision

We spell out the use of the transfer lemma to distinguish an exact equality from a small relative error. Write $\theta=\log3/\log4$. Choose fixed small $\epsilon>0$ and $0<\delta<\epsilon/4$ to be specified below. Set

$$
D=\lfloor\log_3(X/3)\rfloor,\quad a=\lceil X/3^D\rceil,\quad
 d=\lfloor\epsilon D\rfloor,\quad r=\lfloor\delta D\rfloor,\quad
 K=D-d-r,\quad M=3^d,\quad T=3^r .
$$

Here $r$ denotes a digit length only. We have $3\le a\le9$ and $[a3^D,(a+1)3^D)\subseteq[X,2X)$. Put $b=\lceil\log_2(MT)\rceil$, $\kappa=MT/2^b$. Choose $\tau$ near $t_\ast$ to satisfy

$$
\lambda_3-\lambda_2\log_2 3
   =-\frac{(1-\theta)(\epsilon+\delta)}{1-\epsilon-\delta}.             \tag{7}
$$

The left side equals $-(\log3)F'(\tau)$ so this is possible for all sufficiently small $\epsilon$, and $\tau\to t_\ast$ as $\epsilon\downarrow0$. Fix any $j$ from (6), and write

$$
u=MT(a3^K+j),\qquad n=u+Tm+w,\qquad 0\le m<M,\quad 0\le w<T .
$$

With $m$ uniform define $D_v(m)=s_3(m)-s_2(Tm+v)$ as in the transfer lemma. At $w=0$ the binary quotient $\lfloor(u+Tm)/2^b\rfloor$ equals $I_j$ or $I_j+1$. As in §4 of the carries proof, uniformly in $j$,

$$
\mathbb E\big(s_3(m)-s_2((u+Tm)\bmod 2^b)-d+b/2\big)^2\ll d .
$$

Indeed, the ternary term centered at $d$ has variance $2d/3$. On the bottom $b_0=\lceil\log_2 T\rceil$ bits the binary residue has at most twice uniform mass by oddness of $T$, and the $b-b_0$ bits above them have at most eight times uniform mass since the progression wraps at most once and meets each interval of size $2^{b_0}$ at most four times. Compare to the second moments about half the lengths for fair bits and use the square of a sum bound with $b\le3d$. In particular the second moment is at most $3(2d/3+2b)\le20d$.

It follows that for at least half the $m$, $s_3(a)+s_3(j)+D_u(m)$ lies in the union of two intervals of radius $O(\sqrt d)$ about

$$
s_3(a)+s_3(j)+d-b/2-s_2(I_j+v)
 = K(\lambda_3-\lambda_2\log_2 3)+d-\theta(d+r)+o(D)
 = -r+o(D)\qquad(v=0,1)
$$

by (7). Take radius $7\sqrt d$ in both intervals. Together they contain at most $30\sqrt d$ integers. Thus with $c=1/60$ some integer $y\in[h-2r,h]$ has probability at least $c/\sqrt{\log M}$. Here $h=o(\log X)$ and $\delta$ is fixed. Choose $w<T$ with $s_3(w)=h-y$, possible by writing any integer from 0 to $2r$ as the sum of $r$ ternary digits. Apply the estimate (3) of the carries proof with its $C=3/\epsilon$ and $\eta=c/2$. The required target in that estimate is $y-s_3(a)-s_3(j)$. Its $\rho>0$ is fixed by these parameters. We take $\delta<\min(\epsilon/4,\rho\epsilon/2)$ from the beginning. Thus $u\le M^{3/\epsilon}$, $T\le M^{1/2}$ and $w\le M^\rho$ eventually. After replacing $D_u$ by $D_{u+w}$ at least $cM/(2\sqrt{\log M})$ choices still yield $y$. For all those choices,

$$
s_3(n)-s_2(n)=s_3(a)+s_3(j)+D_{u+w}(m)+s_3(w)=h .
$$

Different $j,m$ give different $n$. By (6), dividing the logarithm of the resulting count by $\log X$ gives a limit inferior at least

$$
\epsilon+(1-\epsilon-\delta)\left(\frac{H_2}{\log2}+\frac{H_3}{\log3}-1\right).
$$

At $\tau=t_\ast$ the bracket is $F(t_\ast)-t_\ast F'(t_\ast)=\sigma$. Letting $\epsilon\downarrow0$ gives the lower bound in (1).

## 6. Reproduction and limits

Run `python3 -I scripts/arithmetic/tilted_digits.py` from the repository root. See [the script](../../scripts/arithmetic/tilted_digits.py) and [control tests](../../tests/test_tilted_digits.py). Two rational estimates give

$$
0.981512763473977611 < \sigma < 0.981512763473977612 .
$$

One brackets the positive stationary root in $z$ by the signs of $(1+z+z^2)\log3-(1+z)(z+2z^2)\log2$ at consecutive multiples of $10^{-23}$. It encloses the terms of $F$ separately with the geometric series for $2\operatorname{arctanh}((x-1)/(x+1))$. The other takes a single trial value and uses a tangent to the convex function $F$ on the interval $[0,1/4]$ containing the minimizer. The possible overestimate of the minimum is at most one quarter of the absolute slope. The logarithm bounds here use the series $\sum_{j\ge1}(1-1/x)^j/j$, $x\ge1$. Both methods bound the positive tails by geometric sums. These decimal bounds are finite numerical checks. The expression in (1) is independent of them.

For each shift modulo $2^b$ with $1\le b\le10$, propagation of the two carry states agrees with direct modular addition on the entire histogram of digit changes, checking 2,046 distributions and 1,398,100 input pairs. At every integer $16\le n<2^{21}$ direct digits and incremental valuations give the same difference $s_3(n)-s_2(n)=2+v_2(n!/4)-2v_3(n!/4)$. Exactly 244,290 indices have difference two. This tests the condition for [motions supported on 2 and 3](2026-12-11-cheap-jets.md), with no adjacency requirement. It gives no numerical onset in (1).
