# A cost of preserving the shifted Legendre signs after dilation

This concerns a possible extension of [A7.21, §§3.2 and 4.1](2026-12-11-trajectory.md). Entropies are in nats. The proof below uses no prime distribution theorem. Here and below a probability on integer points in an interval is uniform unless another distribution is stated.

## 1. Statement

For positive integers $m,J$ put $\beta=1/\sqrt2$, and let $J\to\infty$, $X=2^m$, $y=\log X$, $V=\lfloor X^\beta\rfloor$, $P=VX$. Assume

$$
J^2\log J=o(y).
$$

Use integer arguments $9X/8<x\le 3X/2$, and one or two integer multipliers $V<v\le5V/4$. Denote the list of multipliers by $\mathcal V$. Choose an integer $n\in[P^J,2P^J)$, so that $\lfloor\log n/\log P\rfloor=J$. For each fixed $K\ge3$ allow integer shifts $|h|\le J^K$. For large $J$ each $v(x+h)$ lies in $(P,2P]$ and its floors at indices $J,J+1,\ldots$ vanish.

For a nonempty set $B\subseteq\lbrace2,\ldots,J-1\rbrace$ define

$$
s_B(x,h)=\prod_{v\in\mathcal V}\prod_{i\in B}
 (-1)^{\lfloor n/[v(x+h)]^i\rfloor}.
$$

For each fixed $A\ge1$ both statements below hold for a proportion $1-O_{A,K}(J^{-A})$ of the choices of $(n,\mathcal V)$ in each of the one- and two-multiplier models. Ordered pairs in the second model are sampled independently with replacement.

1. **Separate signs.** For $y\le c_0J^3$ with sufficiently small absolute $c_0>0$, use $b=\lceil C y/J^2\rceil$ distinct singleton sets $B\subseteq\lbrace2,\ldots,\lfloor J/100\rfloor\rbrace$ and any $t=\lfloor cJ^2\rfloor$ consecutive allowed shifts, where $C$ is sufficiently large and $c>0$ sufficiently small, both absolute. Simultaneously for all such choices the array $(s_B(x,h)) _ {B,h}$ distinguishes all $x$ up to $\exp(o(y))$ possibilities. More strongly, within each part of a partition into $\exp(o(y))$ parts, the arrays at any two distinct $x$ differ on at least $1/100$ of their $bt$ positions.

2. **Products over groups of digits.** Suppose $y\log^2 J=o(J^3)$. Set

$$
t=\lfloor c_A J^2/\log^2 J\rfloor,\qquad b=\lceil100y/t\rceil.
$$

Here $c_A>0$ is small enough in terms of $A,K$. Take any $b$ disjoint groups $B$ of indices in $\lbrace2,\ldots,J-1\rbrace$, each meeting $\lbrace2,\ldots,\lfloor J/100\rfloor\rbrace$. They can in particular partition all the later digits. Use any $t$ consecutive allowed shifts. The same separation holds simultaneously for all these choices after omitting at most a fraction $J^{-A}$ of the $x$. These omissions are common to all the choices. The groups may have very unequal sizes.

For the second assertion, on the retained $x$ one may replace every sign by any complex function of its argument agreeing with that sign outside a $J^{-D}$ neighborhood of the integers, where $D$ is a sufficiently large fixed constant depending on $A,K$. The width requirement is additional when applying this to the modulus-one smoothing of the trajectory proof.

In particular, let $\nu$ be any probability on all the $x$ with each mass $\le J^{A/2}/X$. In either assertion, suppose a partition identifies the displayed arrays with fewer than $bt/300$ wrong entries per $x$, on a set of $\nu$-probability $1-o(1)$. Then its entropy for $\nu$ is at least $(1-o(1))\log X$. This remains true for the conditional entropy of the partition given any preliminary information of entropy $o(\log X)$.

For example, the lower bound applies at $y\asymp J^2\log^2 J$, where $b=O_{A,K}(\log^4 J)$ in assertion 2. At this scale a Taylor polynomial for $n/(vx)$ in the variable $x$ needs only degree $O(J)$ on polynomial-size shifts. Its coefficients, including the constant term, reduced modulo 2 can be recorded to uniform polynomial accuracy on the shifts for $O_K(J^2\log J)=o(y)$ bits, with the accuracy exponent fixed. The same statement holds for a difference of two of these leading phases. Thus controlling the indicated later signs after paying for the leading trajectory still requires almost the full information in $x$.

This lower bound applies to refinements that preserve all the indicated digit groups on a common cell, even if the labels are chosen successively. It leaves open controlling just the single product of all later signs, comparing different groups on different cells without retaining their labels, and proving cancellation of the later weights instead of matching them. It concerns the cost of a proof step on actual inputs and does not assert that these inputs have a bias. These multipliers give composite arguments. The argument supplies no bound on a sum over primes.

## 2. Short vectors of powers

We need two elementary facts about bounded integers $k_h$ on $t$ consecutive positions. Write $d=\lfloor J/20\rfloor$. Unless all $k_h=0$, one has

$$
\sum_h k_h h^r\ne0\quad\text{for at least one }0\le r\le d.       \tag{1}
$$

This holds with the $t$ of assertion 1 for $|k_h|\le2$, and with the $t$ of assertion 2 for $|k_h|\le J^{D'}$, for any fixed $D'$ if $c_A$ is small enough in terms of $D'$.

Indeed, if not, all polynomials of degree at most $d$ have zero weighted sum. Translate the argument to put the first nonzero label at zero. For $r_0=\lfloor d/2\rfloor+1$ and $0\le u\le t$, set $\cos\theta=1-2u/t$. The fourth power of $\sin(r_0\theta/2)/(r_0\sin(\theta/2))$ is a polynomial in $u$ of degree $2(r_0-1)$ by squaring the normalized Fejér expansion. It equals one at zero. At positive integral $u$ it is bounded by $(t/(r_0^2u))^2$. The total absolute contribution from these positions is less than one for $|k_h|\le2$ and $t\le r_0^2/10$. For the second assertion take instead $r_0=\lceil 2\sqrt t\rceil$, using the power $2q$ in place of four with $q=\lceil(D'+4)\log J\rceil$. Its degree is $q(r_0-1)\le d$ for small enough $c_A$, and the positive positions contribute at most $t J^{D'}4^{-q}<1$. Both contradict the nonzero integer label at zero.

## 3. Separating the frequencies

Fix $D'\ge2$ for the moment. For the one- and two-multiplier cases we construct a common partition of the $x$ into $\exp(o(y))$ parts. In the two-multiplier case we also omit at most $O_{K,D'}(\exp(-J\log J))$ of the pairs. For $x\ne x'$ in one part consider the frequency

$$
\lambda=\sum_{a\in\lbrace x,x'\rbrace}\sum_{v\in\mathcal V}
          \sum_{i=2}^{J-1}\sum_{|h|\le J^K}
       \frac{k_{a,v,i,h}}{[v(a+h)]^i},\qquad |k_{a,v,i,h}|\le J^{D'},    \tag{2}
$$

where the labels are integers. Suppose (1) holds for the labels of at least one fixed triple $(a,v,i)$ with $i\le J/100$. We claim

$$
\exp(-Jy/6)\le |\lambda|\le1/2.                           \tag{3}
$$

To see this expand $(a+h)^{-i}$ through order $R=\lfloor J/3\rfloor$ in $h$. The total error in (2) is $O(\exp(-Jy/4))$, by Taylor's theorem and $|h|\le J^K$, $a-|h|\ge X$, $\binom{i+R}{R+1}\le 2^{i+R}$. For each $(i,r)$ the integer multipliers of $v^{-i}a^{-(i+r)}$ are

$$
M_{a,v,i,r}=(-1)^r\binom{i+r-1}{r}\sum_h k_{a,v,i,h} h^r .
$$

Their absolute values and those of their sums over $a$ are $\le e^U$ for $U=C_1 J\log J$ with $C_1$ sufficiently large in terms of $K,D'$.

For two multipliers $v,w$, discard a pair if for some $2\le i<J$ and integers $|M|,|N|\le e^U$ not both zero,

$$
|M(v/X^\beta)^{-i}+N(w/X^\beta)^{-i}|<e^{-10U}.                       \tag{4}
$$

For $N=0$ this is impossible. Otherwise at fixed $v$ the derivative magnitude in $w$ is $\ge e^{-U}/V$ for large $J$, so at most $O(1+Ve^{-9U})$ integers $w$ are discarded for each test. A union bound proves the stated omission bound since $U=o(y)$. The one-multiplier version of (4) is impossible. Consequently each

$$
C_{a,i,r}=\sum_{v\in\mathcal V} M_{a,v,i,r}(v/X^\beta)^{-i}
$$

and each sum over $a$ is zero only when all its corresponding integer components are zero. Otherwise its magnitude is between $e^{-10U}$ and $e^{2U}$.

Put $E_{ir}=(1+\beta)i+r$. Distinct such exponents differ by $\gg 1/J$, since for integers $a,b=O(J)$, not both zero, $(a+\beta b)(a-\beta b)=a^2-b^2/2$ has absolute value at least $1/2$. For a pair of arguments put $z=\log(X/|x-x'|)$. We require

$$
|z-(E_{ir}-E_{i'r'})y|>100U                                          \tag{5}
$$

for all differences, including zero. Only $O(J)$ different numbers in this requirement can matter. Indeed for any value of $i-i'$ there are only $O(1)$ integer differences $r-r'$ putting the exponent difference in $[-1,2]$, and $0\le z\le y$.

For an explicit partition, record the bits of $x-X-1$ in a binary string of length $m$, numbered starting with 1 at the most significant end. Record each $J$-th bit, and every bit whose number $j$ satisfies $|j\log2-(E_{ir}-E_{i'r'})y|\le 110U$ for some difference. This costs $O(m/J+J U)=o(y)$ bits. If $j$ is the first differing position of two strings in one part, their integer distance is at most $2^{m-j+1}$ and at least $2^{m-j-J}$. Indeed within the next $J$ positions there is a matching recorded bit, unless fewer than $J$ positions remain, when integrality suffices. Thus $|z-j\log2|\le(J+1)\log2$ and (5) follows.

For every $(i,r)$ with some nonzero component, put $k=i+r$. Its combined Taylor term is

$$
e^{-E_{ir}y}\big(C_{x,i,r}(x/X)^{-k}+C_{x',i,r}(x'/X)^{-k}\big).
$$

If the sum of the two $C$'s is nonzero, its absolute value is $\exp(-E_{ir}y+u)$ with $|u|\le20U$. This follows by replacing $x'$ with $x$ in the second factor at cost $\le e^{2U} k e^{-z}$ inside the parentheses, using $z>100U$. If their sum vanishes then the mean value theorem gives absolute value $\exp(-E_{ir}y-z+u)$ with the same bound on $u$. All these nonzero terms have pairwise separated logarithms, by more than $50U$ for large $J$, using (5) and $y/J\gg U$ with the ratio tending to infinity. Thus the largest dominates the sum of the others. Some nonzero component has $i\le J/100,r\le d$ by the hypothesis on (2). Its magnitude exceeds $\exp(-Jy/8)$, even allowing the extra $z\le y$. The Taylor remainder is smaller still. The upper bound in (3) follows directly from (2). This proves the claim.

For an exponential $\mathrm e(n\lambda/2)$ the mean over the prescribed $n$ therefore has magnitude $O(\exp(-Jy))$ by the geometric series and $\log P=(1+\beta)y+o(1)$.

## 4. Matching individual signs

For one position $(i,h)$ form the product $u$ of the $2|\mathcal V|$ sines

$$
\sin\negthinspace\left(\frac{\pi n}{[v(a+h)]^i}\right),\quad
          a\in\lbrace x,x'\rbrace,\quad v\in\mathcal V .
$$

If the two signs $s_{\lbrace i\rbrace}(x,h)$ and $s_{\lbrace i\rbrace}(x',h)$ agree, then $u\ge0$, also at integral arguments. The polynomial $1+(u-u^2)/4$ is at least one in that case, and always at least $1/2$. Its torus mean in the independent period-two arguments is $1-2^{-2|\mathcal V|}/4\le 63/64$, and its Fourier coefficient sum in absolute value is at most $3/2$.

Multiply these polynomials over all $bt$ positions. Every nonconstant Fourier term in the independent arguments has a nonzero label at some fixed $(a,v,i)$, with all labels bounded by two. Distinct positions use distinct formal coordinates. Thus (1) and (3) apply. The actual mean over $n$ of the product is at most

$$
(63/64)^{bt}+O((3/2)^{bt}e^{-Jy}).
$$

If at most $bt/100$ entries disagree then the product is at least $2^{-bt/100}$. Take $C$ large enough that $bt\ge 2000y$ for large $J$, with $bt=O(y)$, and choose $c_0$ accordingly so that there are enough singleton indices. The probability of this event is $O(e^{-10y})$. There are at most $X^2$ pairs $x,x'$, and at most $\exp(O_K(J\log J))$ choices of the singleton sets and interval of shifts. The union bound proves assertion 1 for every retained multiplier list up to an $O(e^{-6y})$ exceptional fraction of $n$.

## 5. Matching signs of products

Let $D>A$ be large enough, for example $D=4A+2K+20$. For each multiplier list and each $x$ call $x$ irregular for $n$ if any of the arguments $n/[v(x+h)]^i$ with $2\le i<J$, $|h|\le J^K$ lies within $J^{-D}$ of an integer. The mean fraction of irregular $x$ is $O_K(J^{K+1-D})$. Indeed for the integer denominator $q=[v(x+h)]^i$ the relevant fraction of $n$ is $O(J^{-D}+1/q+q/P^J)$ by counting periods. Here $q\ge P^2$ and $q/P^J\le 2^J/P$, both estimates being more than sufficient. Except for $O(J^{-A})$ of the choices of $n$, at most a fraction $J^{-A}$ of the $x$ are irregular by Markov's inequality.

Use the real Fejér average $g$ of degree less than $J^{D'}$ of $(-1)^{\lfloor t\rfloor}$, with period two, where $D'=\lceil D+10\rceil$. This has zero mean, modulus at most one, coefficient sum at most $2J^{D'}$, and uniform error $O(J^{D-D'})$ outside the jumps just excluded. For example convolve in the normalized circle variable $t/2$ with $H^{-1}|\sum_{r=0}^{H-1}\mathrm e(ru)|^2$, $H=\lfloor J^{D'}\rfloor$. Its integral at distance $\ge J^{-D}/2$ from zero is $O(J^D/H)$ by the geometric series.

For a group $B$ and a shift $h$ use the nonnegative polynomial

$$
1+\frac9{10}\prod_{a\in\lbrace x,x'\rbrace}\prod_{v\in\mathcal V}
                    \prod_{i\in B}g\negthinspace\left(\frac{n}{[v(a+h)]^i}\right).
$$

It is at least $1/10$ everywhere, and at least $1.8$ if both $x,x'$ are regular and the two group signs agree. This uses the telescoping bound for at most $4J$ factors.

Multiply over all positions. The constant term on the independent torus is one. Every nonconstant term selects some group at some shift, and then selects a nonzero harmonic for every digit of this group at that shift, since $g$ has zero mean. In particular at least one triple $(a,v,i)$ with $i\le J/100$ has a nonzero label. Its complete list over the consecutive shifts satisfies (1). Disjointness of the groups is essential here. Thus (3) again applies. The coefficient sum in absolute value is at most $\exp(O_{A,K}(tJ\log J))$ by disjointness and the bound on $g$. This is $\exp(o(Jy))$ since $t\ll J^2/\log^2 J$ and $J^2\log J=o(y)$. The actual mean over $n$ is consequently $1+o(1)$.

When both $x,x'$ are regular and their arrays differ on at most $1/100$ of the positions, the product is at least

$$
(1.8^{99/100}10^{-1/100})^{bt}\ge e^{bt/2}.
$$

Since $bt\ge100y$, a union bound over the pairs and all $(b+1)^J O_K(J^K)=\exp(o(y))$ possible group and shift choices gives an exceptional fraction $O(e^{-40y})$. This proves assertion 2 with the irregular points omitted. The assertion on smoothing follows directly from regularity.

## 6. Entropy consequence

Within any one part from §3, a proposed array with fewer than $bt/300$ errors determines at most one retained $x$, by the triangle inequality for the number of differing entries. Thus a cell of a partition encoding such approximations contains at most $\exp(o(y))$ successfully encoded retained arguments. The $\nu$-mass of the irregular points is $O(J^{-A/2})$. Conditional on a retained successful argument, an event of probability $1-o(1)$, every cell therefore has probability at most $\exp(-y+o(y))$. Its entropy on that event is at least $y-o(y)$. Concavity gives the result without the conditioning, and conditioning on preliminary information can reduce entropy by at most the entropy of that information, by the chain rule.

For the leading comparison mentioned in §1, expand $n/(v(x+h))$ in $h$ using the geometric series up to degree $3J$. The error is exponentially small in $Jy$ by $|h|\le J^K$, $x>X$ and $n<2P^J$. Modulo 2 on integer shifts, bin the coefficient of $h^r$ for each $0\le r\le3J$ to precision $J^{-B-Kr}$ with fixed large $B$. Each term costs $O((B+Kr)\log J)$ bits, and the total phase and first derivative errors from the bins are $O(J^{2-B})$ on the shifts. Necessity of uniform matching of all the indicated groups, if imposed in addition to this first comparison, is precisely the extra hypothesis being costed.
