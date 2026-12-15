# Integer cancellation for the sum of the Legendre floors

This concerns integer arguments. A prime argument is required for the lower bound in A5.23 and remains open here.

## 1. Statement

Write $L=\log n$, $M=\log L$ and $\mathrm e(t)=\exp(2\pi\mathrm it)$. There are absolute $c,C>0$ with the following property. For every sufficiently large integer $n$ and integer $P$ with

$$
C L^{2/3} M^{2/3}\le l=\log P\le L/M,\qquad J=\lfloor L/l\rfloor,
$$

put $F_j(x)=n/x^j$. For any $S\subseteq\lbrace1,\ldots,J\rbrace$ meeting $\lbrace1,\ldots,J-1\rbrace$, any real $\theta$, and every subinterval $I\subseteq(P,2P]$,

$$
\left|\sum_{m\in I}\mathrm e(\theta m)(-1)^{\sum_{j\in S}\lfloor F_j(m)\rfloor}\right|\ll P \exp(-c\sqrt l/J). \tag{1}
$$

The sum is over integers. In particular $S=\lbrace1,\ldots,J\rbrace$ gives the parity of the sum of all the Legendre floors, since later floors vanish. There is no restriction on the arithmetic of $n$. The omitted case $S=\lbrace J\rbrace$ can lack cancellation at $\theta=0$, for example when $n=P^J$.

The proof uses the derivatives of the first smooth phase $F_j$ present in a test to control all the later phases simultaneously. A single Taylor polynomial suffices, with coefficients reduced modulo suitable even integers. At each scale we partition the possible polynomials into small balls for the supremum norm. If the desired sum has a bias then, on most short subintervals in a weighted sense, only a short list of values for the polynomial is possible at each sampling point. The reason is that a separated pair of polynomial values forces cancellation by a first derivative estimate, unless a complex root of their difference lies near that sampling point. There are at most $J$ roots per pair. Interpolation gives small balls at the next scale. As the interval of interpolation grows, most of its old sampling points can be reused. Iterating costs too little entropy to account for the distribution of even one of the late coefficients.

We use a smooth sum estimate also to handle the jumps, so no high derivative estimate is needed. The bounds in the proof are uniform in the indicated ranges. We use a parameter $V\ge M$, write $Z=\exp(V)$, and assume $l\ge C_0 J^2 V^2$ for a sufficiently large fixed $C_0$ to be specified. In particular $J\le L\le Z$, $V=o(l)$ and $J=o(l)$.

## 2. Elementary polynomial and entropy facts

For a polynomial $Q$ of degree less than $d\ge2$ write $\Vert Q\Vert_H=\sup_{[-H,H]}|Q|$. The Chebyshev polynomials are given by $T_i(\cos t)=\cos(it)$, or equivalently by the recurrence $T_0=1$, $T_1(X)=X$, $T_{i+1}=2X T_i-T_{i-1}$. On $[-1,1]$ one has $|T_i'|\le i^2$ by $|\sin(it)|\le i|\sin t|$. By integrating against cosines on $[0,\pi]$, each coefficient of $Q(HX)$ in the Chebyshev basis is bounded in absolute value by $2\Vert Q\Vert_H$. Hence

$$
\Vert Q^{(k)}\Vert_H\le(2d^3/H)^k\Vert Q\Vert_H,\qquad
 \Vert Q\Vert_{H\exp(t)}\le2d\exp(C d(\sqrt t+t))\Vert Q\Vert_H \quad(t\ge0). \tag{2}
$$

For the second inequality use $T_i(\cosh y)=\cosh(iy)$ with $i$ an integer and $\operatorname{arcosh}(e^t)\ll\sqrt t+t$, by the elementary power series for $\cosh$ for $t\le1$ and the inverse formula for larger $t$.

Fix a sufficiently small absolute $a>0$. For sample points $h_i\in[-H,H]$, suppose the angles $\arccos(h_i/H)$ form an $a/d$-net in $[0,\pi]$, meaning that every angle is within $a/d$ of a sampled one. Then

$$
\Vert Q\Vert_H\le2\max_i |Q(h_i)|. \tag{3}
$$

Here are details of the derivative bound needed for this assertion. The trigonometric polynomial $Q(H\cos t)$ has degree $<d$. The Fejér kernel $K_d(t)=d^{-1}|\sum_{k=0}^{d-1}\exp(\mathrm i k t)|^2$ has mean one and Fourier coefficients $(1-|k|/d) _ +$. Thus convolution with $2K_{2d}-K_d$ using normalized integration reproduces this polynomial. The integral of $|K' _ d|$ over $[-\pi,\pi]$ is $O(d)$, by the trivial $O(d^2)$ Fourier bound for $|t|\le 1/d$ and $O(1/t^2+1/(d|t|^3))$ elsewhere from differentiating $\sin^2(dt/2)/(d\sin^2(t/2))$. Differentiation of the convolution bounds the angular derivative by $O(d)\Vert Q\Vert_H$, proving (3).

An existing net on $[-H,H]$ still covers that same interior in the angular coordinate for $[-H',H']$ if $H'>H$, since $t\mapsto\arccos((H/H')\cos t)$ has derivative bounded by one. The two missing angular intervals each have length $\arccos(H/H')\ll\min(1,\sqrt{\log(H'/H)})$. Thus one can complete the net with $O(1+d\min(1,\sqrt{\log(H'/H)}))$ further samples, or start a fresh net with $O(d)$ samples. For new samples take an angular mesh of step at most $a/(3d)$ including endpoints of the missing intervals. In the real variable each new sample may be perturbed by $H' Z^{-10}$ in either direction within the domain. This changes its angle by $O(Z^{-5})$ by the cosine difference formula or integration of the inverse derivative. The already covered interior keeps the same net tolerance, so perturbation losses do not add up.

For finite probability distributions $\mu,\nu$ write $D(\mu\Vert\nu)=\sum \mu\log(\mu/\nu)$, with zero terms omitted and $\nu>0$ on the support of $\mu$. Jensen's inequality gives $D(\mu\Vert\nu)\ge\int f\thinspace d\mu-\log\int e^f\thinspace d\nu$. In particular for every event $E$,

$$
\mu(E)\le D(\mu\Vert\nu)+(e-1)\nu(E),\qquad
 (1-e^{-1})\nu(E)\le D(\mu\Vert\nu)+\mu(E). \tag{4}
$$

Use $f=\pm\mathbf1_E$ and $\log(1+t)\le t$. The entropy of a partition with cell probabilities $p_i$ is $-\sum p_i\log p_i$. It is at most the logarithm of the number of cells by Jensen. The increase under refinement is the probability-weighted average of the entropies of the refinements within the cells, by expanding the logarithm. In particular a code consisting of several labels costs at most the sum of their individual entropies, by concavity of $-t\log t$ (or by the nonnegativity of relative entropy).

## 3. A version for Taylor polynomials

We first prove a general assertion for $2\le d\le J$. Take real coefficients $c_s(x)$ for $1\le s\le d$ and integer $x\in I$. Associate to $x$ the polynomial

$$
P_x(t)=\sum_{s=1}^d s c_s(x)t^{s-1}.
$$

In distances between these polynomials one may reduce each $c_s$ modulo a fixed positive even integer $q_s\le 2^{J+2}$, independent of $x$. For a real function $G$ on $I$ suppose that for integer $|h|\le 3\exp(l/(3d))$ with $x,x+h\in I$,

$$
G(x+h)=G(x)+\sum_{s=1}^d c_s(x)h^s+O(P^{-1/5}). \tag{5}
$$

Suppose also that $W$ on $I$ has modulus one, and that for some fixed $B\ge1$ it satisfies the following condition. With $H=\exp(w)$, $K V\le w\le l/(3d)$, with $K$ a sufficiently large fixed constant chosen in §3.2, define

$$
\Delta=\left\Vert\sum_{s=1}^d s(c_s(x)-c_s(x')-q_s m_s)t^{s-1}\right\Vert_H
$$

for arbitrary integers $m_s$. For $|h|\le H(1+Z^{-10})$ integral, with $x,x',x+h,x'+h\in I$, require

$$
|W(x+h)-W(x'+h)|\le Z^B(\Delta+P^{-1/5}). \tag{6}
$$

Finally with $w_\ast=l/(3d)$ suppose at least one $s\le d$ satisfies for some fixed $c>0$ and every $u\in\mathbb R$,

$$
\operatorname{card}\lbrace x\in I:\ c_s(x)\bmod 2\text{ lies within }(2d^3 e^{-w_\ast})^{s-1}\text{ of }u\bmod 2\rbrace\le P^{1-c}. \tag{7}
$$

We will use only $s\ge2$. Then for every fixed $A>0$ and every real $\theta$ and integer $k$ with $1\le |k|\le Z^B$,

$$
\left|\sum_{x\in I}\mathrm e(\theta x+kG(x)/2)W(x)\right|\ll_{A,B,c} P Z^{-A}. \tag{8}
$$

Here the implied constant in (5) is absolute or fixed, and $C_0$ may have to be chosen sufficiently large in terms of $A,B,c$. This is a sufficient condition for the argument, with no derivative bound on $G$ outside (5).

### 3.1. A probability distribution from a putative bias

Suppose the left side in (8) exceeds $PZ^{-A}$. Choose a complex number $z$ of modulus one so that the real part of $z$ times the sum equals its magnitude. Let $s(x)$ be the real part of $z\mathrm e(\theta x+kG(x)/2)W(x)$ on $I$ and zero elsewhere. Enclose $I$ in a consecutive block $\Omega$ of $N$ integers with $P\le N<2P$ a power of two. Put $\delta=N^{-1}\sum_{x\in\Omega}s(x)\ge Z^{-A}/2$.

Write $g(U)=\max(0,|U|^{-1}\sum_{x\in U}s(x))$ on the successive dyadic subdivisions of $\Omega$. Choose a path down this tree starting at the root, choosing each of the two children with probabilities proportional to their $g$ values. Whenever the parent has positive $g$, the average of its children's values is at least the parent's value. This defines a probability $\mu$ on the leaves supported in $I$, with

$$
\mu(U)\le |U|g(U)/(N\delta),\qquad
 D(\mu\Vert\text{uniform on }\Omega)\le\log(1/\delta)=O_A(V). \tag{9}
$$

The first bound follows by induction. At the leaves it gives the second. Let $e_j$ be the average relative entropy of the conditional choices at depth $j$ against the fair choice, weighted by the $\mu$ mass of each parent at that depth. By factoring the path probability and expanding the logarithm, $\sum_j e_j\le\log(1/\delta)$ and $e_j\ge0$. More generally the average relative entropy of the conditional distribution on descendants of one fixed size inside ancestors of another fixed size, relative to uniform, is the sum of the $e_j$ between the two levels.

Take a fixed parameter $D>A+B+100$, and put $\xi=Z^{-D}$. Use integer powers of two $T,R$ in

$$
HZ^{100D}\le T<2HZ^{100D},\qquad H Z^{-100D}/2<R\le H Z^{-100D}.
$$

For large $n$ these sizes lie in $[1,N]$. Let $E(w)$ denote the sum of the $e_j$ from size $T$ down to size $R$. Fix an integer $h$ with $|h|\le H$. Except on a set of $\mu$ mass $O(E(w)+Z^{-20})$, the size $R$ dyadic block containing $x+h$ lies in the same size $T$ block as $x$ and its average of $s$ is at least $\xi$.

To check this assertion call size $R$ blocks with average below $\xi$ bad. Their total $\mu$ mass is at most $\xi/\delta$ by (9). Inside each size $T$ block, the uniform fraction of bad descendants is bounded by the second inequality of (4), with the conditional relative entropy and conditional bad mass. For a uniform descendant containing $x$, the shift $h$ causes either a boundary crossing or a hit on a bad descendant on at most twice that fraction plus $O((H+R)/T)$ of descendants, since a shifted block meets at most two descendants of the same size. Apply the first inequality of (4) to these possible starting descendants and average over size $T$ blocks. This proves the assertion, including points shifted off $\Omega$.

### 3.2. A short list of possible values at one sampling point

Choose $K\ge10^4 D$ sufficiently large. Constants in all estimates below are independent of $K$ unless explicitly indicated. Fix $\rho=Z^{-20D}$, take any $u$ with $KV\le u\le\min(w,KdV)$, and put $\tau=\exp(-u/2)$. Consider any cell of $x$ values in which each $P_x$ has a representative modulo the periods $q_s s t^{s-1}$ within distance $\rho$ in $\Vert\cdot\Vert_H$ of a common polynomial. Fix such representatives, retaining the notation $P_x$. Use the conditional law of $\mu$ in this cell, denoted by $\nu$. For any pair in the cell the difference $Q=P_x-P_{x'}$ has norm at most $2\rho$.

For each proposed new sample point from §2, choose $h$ uniformly among the integers within $HZ^{-10}$ of that point inside $[-H,H]$. Say a pair is exceptional at $h$ if $Q$ is nonzero and some complex root of $Q$ lies within $100d R$ of $h$. For each pair the probability is $O(d^2 R Z^{10}/H)\ll Z^{-90D}$, by counting roots. This includes constant polynomials by the empty root set convention.

Suppose the pair is not exceptional and $|Q(h)|\ge\tau$. For $|t-h|\le 2R$, factorization over the complex numbers gives $|Q(t)|\asymp|Q(h)|$ with absolute constants by bounding each ratio of linear factors between $1-1/(50d)$ and $1+1/(50d)$. The real polynomial with derivative $kQ/2$ has derivative of fixed sign with magnitude between $c_1\tau$ and $1/2$ there for an absolute $c_1>0$. It can be split into at most $d$ pieces of monotone derivative. On any subinterval the sum of its exponential over consecutive integers is $O(d/\tau)$. Indeed on each piece the successive phase increments are monotone and their absolute values are between $c_1\tau$ and $1/2$, omitting at most two endpoint terms. Sum the first differences of the exponentials after multiplying by $1/(\mathrm e(t)-1)$ at those increments. The supremum plus total variation of this multiplier is $O(1/\tau)$, by differentiation on either signed range. This proves the estimate.

For an integer offset $r\in[-R,0]$, form the vector on $i=0,\ldots,R-1$ with entries

$$
V_x(i)=z\mathrm e(\theta(x+h+r+i)+kG(x+h+r+i)/2)W(x+h+r+i),
$$

using zero off $I$. If the pair satisfies the preceding hypotheses, (5) and (6) imply

$$
\left|R^{-1}\sum_{i=0}^{R-1} V_x(i)\overline{V_{x'}(i)}\right|
 \ll d/(R\tau)+Z^B(\rho+P^{-1/5})\le Z^{-10D}. \tag{10}
$$

Indeed the overlap is an interval. The product of the $W$ factors there differs from 1 by the bound in (6). The phase difference is the polynomial just considered up to a constant and the error in (5), since integer shifts make changes of coefficients by even integers harmless. Here $R\tau\gg\exp(w/2)Z^{-100D}$, and $w\ge KV$.

Call $x$ good at $h$ if the shifted block in §3.1 is available with average at least $\xi$. For such $x$ there exists an offset $r$ in a fixed list of $O(1/\xi)$ integers in $[-R,0]$ for which $\operatorname{Re}(R^{-1}\sum_i V_x(i))\ge\xi/2$. Round the exact initial offset to a mesh with step $\lfloor\xi R/10\rfloor$, using the bound 1 on entries. Assign each good $x$ to one such offset.

Partition the possible real values $P_x(h)$ into fixed half-open bins of length $\tau$. For each offset use the $K_1=\lceil Z^{20D}\rceil$ bins of greatest $\nu$ mass among the points assigned that offset, or all bins reached if fewer. Write $a_r$ for the mass of assigned points missed by that list. Apply Cauchy–Schwarz to the sum of their vectors with weights $\nu(x)$, followed by expansion of the square. With $B_h$ the $\nu\times\nu$ mass of all exceptional pairs,

$$
(\xi a_r/2)^2\le 3/K_1+B_h+Z^{-10D}.
$$

For values less than $\tau$ apart use the same bin or a neighboring bin, each remaining bin having mass at most $1/K_1$. For other nonexceptional pairs use (10). Average over the random $h$ and sum over offsets. Since the expected $B_h$ is at most $Z^{-90D}$, the expected missed good mass is $O(Z^{-2D})$. The union of the lists has size $O(Z^{21D})$.

### 3.3. Passing to the next scale

Start at $w_0=KV$ using representatives $0\le c_s<q_s$. Partition the coefficients into bins of width $\rho/(d^2\exp((s-1)w_0))$. This gives cells of the required radius $\rho$ at entropy cost $O_D(d^2 K V+dJ)$ since $\log q_s\ll J$. For large $n$ we have $w_\ast/w_0\to\infty$ since $l\ge C_0 J^2 V^2$ and $d\le J$.

Suppose a partition with the required cells is available at scale $H=\exp(w)$. Use the list construction in every cell of positive mass, for each of $m$ proposed new sample points. After taking the weighted average over cells, the expected mass missed at each point, including points which are not good, is $O(E(w)+Z^{-20})$ by §3.1. Choose one integer sample at each of these points so that the total missed mass summed over them is $O(m(E(w)+Z^{-20}))$. The same samples can be used in all cells.

Within each cell refine by specifying the bin for $P_x(h)$ at each new sample. A listed bin can be specified at entropy cost $O_D(V)$, including a bit for list membership. A missed value can always be specified by one of $O(1+\rho/\tau)$ bins since the diameter of all values in the cell at that sample is at most $2\rho$. By the entropy rules of §2 the total increase in partition entropy is at most

$$
O_D\big(mV+m u(E(w)+Z^{-20})\big). \tag{11}
$$

Divide $[w_0,w_\ast]$ into stages $[W,\min(2W,w_\ast)]$ with $W=2^j w_0$. Within one stage keep $u=\min(W,KdV)$ fixed and use successive increments

$$
\Delta w=c_2\min((W/d)^2,W/d,K V)
$$

with $c_2>0$ an absolute small constant, clipping just the last increment at the end of the stage. At each $w$ before an increment, start a fresh sampling net as in §2 if this is the first step of its stage. Otherwise just complete the existing net on the enlarged interval. Retain the same representatives throughout the refinements. Within a resulting cell, pairwise differences have size at most $\tau$ at every sample of the current stage, since all bin widths have been kept fixed. Thus their norm at $H$ is at most $2\tau$ by (3). At the next scale (2) bounds the norm by $4d\tau\exp(u/4)\le\rho$ for $K$ sufficiently large, by choosing $c_2$ small enough that $C d(\sqrt{\Delta w}+\Delta w)\le u/4$. This gives cells for the next step by taking any one representative in a cell as center.

Here are the total costs. The number of stages is $O(\log l)=O(V)$. Refreshing the net costs $O(d)$ samples at each stage. Other steps use $O(1+\min(W,d))$ samples per step by §2. For $W\le d$ there are $O(1+d^2/W)$ steps in a stage, for $d\le W\le KdV$ there are $O(1+d)$, and past this range there are $O(1+W/(KV))$. Consequently the total number of samples is

$$
O(d^2 V+d w_\ast/(KV)).
$$

The constant in this estimate is independent of $K$.

Each branching entropy $e_j$ in (9) is included in $E(w)$ only for $w$ within $O_D(V)$ of the logarithm of its block size. Such a band meets only $O_D(1)$ stages since $w_0=K V$. In one stage the sum of $m u$ over steps in this band is $O_D(K d^2 V)$. Indeed a fresh net contributes at most $O(d u)$. When $W\le d$ the other steps cost $O_D(W^2(1+Vd^2/W^2))$. For $d\le W\le KdV$ they cost $O_D(dW(1+Vd/W))$, and later $O_D(K d^2 V(1+1/K))$. Thus (9) and (11) bound the final entropy by

$$
O_{A,B,D}\left(J^2+K d^2 V^2+l/K\right). \tag{12}
$$

Here the $Z^{-20}$ terms are negligible since $K$ is fixed, $l\le Z$, and $u\le KdV$. First choose $K$ large enough and then $C_0$ large enough in $l\ge C_0 J^2 V^2$ to make (12) less than $cl/2$, with $c$ as in (7).

Within a final cell, coefficient differences modulo 2 have representatives bounded at index $s$ by $(2d^3 e^{-w_\ast})^{s-1}$ by taking the derivative of order $s-1$ at zero in (2) and dividing by $s!$. Thus by (7) and (9) each cell has probability at most $P^{-c}/\delta$. Its information $-\log p$ is at least $c l-O_A(V)$, contradicting (12) on averaging. This proves (8).

## 4. Application to the floors

### 4.1. Checking the Taylor polynomials

Write $Y=n/P^J$, so $1\le Y<P$. Take $G=F_j$ with $1\le j\le J-2$, also allowing $j=J-1$ when $Y>P^{9/10}$. Set $d=J+1-j\ge2$. Then (5) holds with

$$
c_s(x)=(-1)^s\binom{j+s-1}{s}F_{j+s}(x).
$$

Indeed Taylor's remainder is bounded by $2^{J+2} n P^{-J-2}|h|^{d+1}$ since the segment is above $P$. This is $\le P^{-1+(d+1)/(3d)+o(1)}$ on the required range, since $n<P^{J+1}$ and $J=o(l)$.

If $Y\le P^{9/10}$ then $d\ge3$ and we take $s=d-1$. The absolute coefficient has range contained in $[0,P^{o(1)}Y]$ and derivative magnitude at least $P^{-1-o(1)}Y$ on $(P,2P]$. For any fixed residue modulo 2 the sum of lengths of the preimages of intervals of radius $\lambda=(2d^3 e^{-w_\ast})^{s-1}$ around its translates by 2 is at most $P^{1+o(1)}\lambda$. Counting integers adds $O(P^{o(1)}Y)$ by monotonicity. Here $\lambda\le P^{-1/9+o(1)}$ because $(s-1)/(3d)\ge1/9$. If $Y>P^{9/10}$ take $s=d$. The same bounds hold with $Y$ replaced by $Y/P$, provided one allows $1+P^{o(1)}Y/P$ intervals. Thus their preimages contain at most $P^{1+1/10+o(1)}\lambda+P^{o(1)}$ integers with $\lambda\le P^{-1/6+o(1)}$. This verifies (7) with $c=1/25$ in either case.

For $W=1$ the remaining condition (6) is automatic. For any allowed $j$ we can also use any weight of the form

$$
W(x)=\prod_{i=j+1}^{J}g_i(F_i(x)),
$$

where the $g_i$ have period 2, modulus one and Lipschitz constants at most a fixed power of $Z$, choosing $B$ sufficiently large. Use periods $q_s=2\binom{j+s-1}{s}\le2^{J+2}$. To verify (6), the Taylor expansion of $F_i(x+h)$ through degree $J+1-i$ has error at most $P^{-1/5}$ by the same calculation as for (5), since $J+1-i\le d$. For $Q$ the polynomial inside the norm defining $\Delta$ and $r=i-j\ge1$, one has modulo 2

$$
F_i(x+h)-F_i(x'+h)=\frac{(-1)^r}{r!\binom{j+r-1}{r}}Q^{(r-1)}(h)+O(P^{-1/5}).
$$

This follows term by term from $\binom{s}{r}\binom{j+s-1}{s}=\binom{j+r-1}{r}\binom{j+s-1}{s-r}$, which also makes the changes from the periods even integers for integral $h$. By (2) each displayed derivative term after division is $O(L\Delta)$ on $|h|\le H(1+Z^{-10})$. Telescoping the product proves (6).

### 4.2. The two late digits and approximation at jumps

For $j=J-1$ when $Y\le P^{9/10}$, and for $j=J$ when $Y>P^{9/10}$, the smooth sum estimate (8) with $W=1$ follows instead from the elementary derivative argument below. For $1\le |k|\le Z^B$ the second derivative of $f=\theta x+k F_j/2$ has fixed sign and magnitude between $P^{-o(1)}\lambda$ and $P^{o(1)}\lambda$ with $\lambda=n/P^{j+2}$, $P^{-11/10}\le\lambda\le P^{-1/10}$. Remove real intervals where $\Vert f'\Vert_{\mathbb R/\mathbb Z}\le\sqrt\lambda$. There are $O(P^{o(1)}(1+P\lambda))$ intervals, each of length at most $P^{o(1)}/\sqrt\lambda$. Between them split the monotone derivative at half-integers and subtract an integer linear phase on each piece. The first derivative argument of §3.2 bounds the sum there by $O(1/\sqrt\lambda)$ per piece. The same estimates apply when $j=J-1$, $Y\le P^{9/10}$ and one adds $k'F_J/2$ with $|k'|\le Z^B$, since the ratio of the second derivatives is $P^{-1+o(1)}$ or smaller. The total including the removed intervals is $\ll P^{o(1)}(1+P\lambda)/\sqrt\lambda\ll P^{0.97}$.

For any fixed $C>0$, choosing $C_0$ accordingly, for each digit with smooth cancellation as above, the number of $x\in I$ with $F_j(x)$ within $\zeta=Z^{-C}$ of an integer is $O_C(P\zeta)$. Use the Fejér kernel $K_R(2\pi t)=R^{-1}|\sum_{k=0}^{R-1}\mathrm e(kt)|^2$ with $R=\lfloor 1/(2\zeta)\rfloor$. On that neighborhood it is at least $4R/\pi^2$ by the geometric series and the sine bound on $[0,\pi/2]$. It has mean one and frequencies below $R$ with Fourier coefficients of absolute value at most one. Apply smooth cancellation with a sufficiently large exponent to the nonzero frequencies.

If $j=J$ and $Y\le P^{9/10}$, split $I$ at $n^{1/J}$ and omit the last factor altogether on the part with $F_J<1$. On the other part the number within $\zeta$ of an integer is $O(P\zeta(1+\log Y)+Y)$ by $|dx/dF_J|=x/(J F_J)$ and summing over the integers up to $Y+1$.

### 4.3. Completing (1)

Write $j=\min S$. First let $j$ be in the range of §4.1. In each selected factor after $j$ use a period-two approximation of modulus one to $g(t)=(-1)^{\lfloor t\rfloor}$ agreeing outside the $\zeta=Z^{-20}$ neighborhoods of integers. Join opposite values along a half-circle at constant speed inside each neighborhood, so the Lipschitz constant is $O(1/\zeta)$. Use the constant 1 on an omitted digit, splitting the interval as in §4.2 if needed. The preceding counts make the total error $o(P Z^{-1})$.

For the first selected factor take instead a period-two continuous approximation by linear interpolation across the same neighborhoods. It is bounded by 1, has Lipschitz constant $O(1/\zeta)$ and mean zero by antisymmetry under translation by 1. Its convolution with the period-two Fejér kernel $K_R(\pi t)$, with normalized integration over a period, differs from it uniformly by $O((1+\log R)/(R\zeta))$, by integrating the geometric-series bound $K_R(2\pi t)\ll\min(R,1/(R\Vert t\Vert_{\mathbb R/\mathbb Z}^2))$ against distance. Take $R=\lceil Z^{60}\rceil$. There is no constant coefficient and the other coefficients of $\mathrm e(kt/2)$ have modulus at most 1. Apply (8) at $j$ with the weight just constructed, increasing its exponent to 100. In the remaining case $j=J-1$ with $Y\le P^{9/10}$ simply use this Fourier approximation for both selected factors when present, and apply the second derivative estimate of §4.2 to each term, using $Z^{120}=P^{o(1)}$.

This proves a bound $O(PZ^{-1})$. All the exponents used in the approximations, smooth sums and counts were fixed, so the constant $C_0$ can be chosen once sufficiently large. Set $V=\sqrt l/(\sqrt{C_0} J)$, which is at least $M$ if $l\ge C L^{2/3}M^{2/3}$ for large enough absolute $C$ by $J\le L/l$. This proves (1).

## 5. Consequences and scope

For any integer modulus $r\ge1$ the same bound holds on a specified progression modulo $r$, with the same absolute scale $P$ on the right, by expanding the progression indicator as $r^{-1}\sum_{k=0}^{r-1}\mathrm e(k(m-m_0)/r)$. This gives a relative saving for $r\le\exp(c\sqrt l/(2J))$ on the scale $P/r$. Restricting to squarefree integers also preserves (1) up to reducing $c$. Indeed expand $\sum_{a^2\mid m}\mu(a)$ with the Möbius function $\mu$. The identity for the squarefree indicator follows by multiplying the local factors $1-1$ for primes whose square divides $m$. Use the progression bound for $a\le\exp(c\sqrt l/(2J))$ and bound larger $a$ trivially by summing $2P/a^2$.

For fixed parities of any $r$ of the first $J-1$ floors, the number of matching integers in $I$ differs from $2^{-r}\operatorname{card}(I\cap\mathbb Z)$ by $O(P\exp(-c\sqrt l/J))$. This follows by expanding the indicators $(1\pm(-1)^{\lfloor F_j\rfloor})/2$, whose total absolute coefficient sum is one. One can condition both counts on a fixed parity of the final floor by keeping the two terms without an early digit together. This gives a relative asymptotic on full-length intervals when $r\log 2<c\sqrt l/(2J)$ without conditioning on the last floor. The corresponding absolute bounds hold on a progression or for squarefree integers as just explained.


For prime $m$ and the full set $S$, the exponent of $-1$ in (1) is the valuation $v_m(n!)$. For general integers $m$ it is only the indicated floor sum, so (1) does not give a new lower cutoff for the prime sum in A7.13. In particular no larger leading coefficient in A5.23 follows from this calculation. In a sum on $m=vx$ with arbitrary large fixed $v$, the Taylor coefficients of $n/(vx)$ in $x$ are $(-1)^s v^s F_{s+1}(vx)$. Reducing them modulo 2 no longer controls $F_{s+1}(vx)$ modulo 2. A difference of $2/v^s$ already disappears in the reduced coefficient but need not disappear in the floor. The hypothesis (6) would require a separate argument in this setting.
