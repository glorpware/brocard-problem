# Joint sign restrictions for Brown indices

## Local result

Throughout, log is natural and log₂ means base 2. For every fixed positive c and real b satisfying

$$
2^{-b}+\sqrt{c/(2\log 2)}<\log 2,
$$

all sufficiently large integer N have fewer than

$$
K=\lceil\log_2\log N+b\rceil
$$

Brown indices in

$$
[N,N+cN/((\log N)^2\log\log N)].
$$

For instance c=1/2, b=4 work. The sufficient range of c for some fixed b is 0<c<2(log 2)³.

This strengthens the local B(N+H)−B(N−1) bound at a shorter scale than the project’s C5.14, C5.22 and C8.3, which only give O(log N) here. The shorter interval prevents this consequence by itself from improving C5.17's global O(log³ X) estimate. The proof controls every product of prime-assignment signs. For windows of polynomially sublinear length it gives a logarithmic-logarithmic local bound even though the number of signs per product is allowed to grow. The result uses integer Padé approximation on the hyperelliptic quotient of a multiquadratic curve, without any genus-dependent theorem as input.

## Setup

Fix distinct Brown indices i≥N≥4. Put Z=N!/4, V=log Z, R_i=i!/N!, R=max R_i, X=8R, e=log X. Orient the square root y_i of 1+4R_iZ so that x_i=(y_i−1)/2 is even. Each prime p|Z has a sign σ_i(p)=+1 if p divides x_i and −1 otherwise. Exactly one of x_i and x_i+1 contains the full p-power in Z. Thus y_i is congruent to σ_i(p) modulo p^v where v=v_p(Z). At p=2 its sign is +1 and y_i is 1 modulo 2^{v+1}. These are the signed roots of C5.20.

For a nonempty subfamily J of size k let χ_J(p)=∏_{i∈J} σ_i(p) and

$$
C_J=\sum_{p\mid Z} v_p(Z)\log p\ \chi_J(p).
$$

Let D_+,D_- be the products of p^{v_p(Z)} on the two signs of χ_J. Their product is Z and C_J=log D_+−log D_-.

For k=1, D_+,D_- divide the two nonzero integers (y_i−1)/2, (y_i+1)/2. For k=2, they divide the two nonzero integers (y_i−y_j)/2,(y_i+y_j)/2 respectively. The factors 2 are legitimate by the stronger dyadic congruence. These integers have absolute value at most √(1+4RZ)≤√(XZ), whence |C_J|≤e.

## An integer bound for every k≥3

Set

$$
s=\lceil k/2\rceil-1,\quad l\ge2s,\quad d=l+s+1,
 \quad r=l+1-s,\quad m=d+r+1=2l+3
$$

with l integral. Define

$$
C=2^{k+2}(l+2),\quad
 E=rd+\tfrac12r(r+1)-\tfrac12l(l+1),\quad
 H=1+\lfloor (C^r X^E)^{1/s}\rfloor,
$$

$$
L=2(d+1)(l+1)2^k H X^d.
$$

All the quantities above are integers and E is positive. If L²<Z then

$$
D_+^m,\ D_-^m\le LZ^d,\qquad
 |C_J|\le\frac{(2s-1)V+2\log L}{2l+3}
            <\frac{2sV}{2l+3}. \tag{1}
$$

R need only be an upper bound for all R_i in J, so the same X can serve every subfamily.

**The auxiliary polynomial.** Let Q(t)=∏_{i∈J}(1+4R_i t) and S(t)=√Q(t) with constant term +1. It is an integer series. For each factor the coefficients of positive degree j are

$$
2(-1)^{j-1}\thinspace\mathrm{Cat} _ {j-1} R_i^j,
 \qquad \mathrm{Cat} _ {j-1}=\binom{2j-2}{j-1}/j.
$$

This follows by the binomial expansion, or by squaring and comparing coefficients. The Catalan integer is a difference of two binomial coefficients. Each coefficient of degree j in one factor has absolute value at most (4R)^j. Consequently the sum of absolute coefficients weighted by X^{-j} for one factor is at most 2. The corresponding norm for S, and also for Q directly, is at most 2^k. In particular |S_j|≤2^k X^j.

Consider polynomials B_0=∑_{j=0}^l b_j t^j with integer 0≤b_j≤H X^j. They number strictly more than H^{l+1} X^{l(l+1)/2}. Record the r coefficients of B_0 S in degrees d+1,...,d+r. The h-th has absolute value at most (l+1)2^k H X^{d+h}, so the number of resulting integer vectors is at most

$$
C^r H^r X^{rd+r(r+1)/2}.
$$

Our choice gives H^s>C^r X^E and l+1−r=s. There is a collision. Subtract the two polynomials to get a nonzero B with |B_j|≤H X^j. Let A be the negative of the truncation of BS through degree d. Then

$$
\deg A\le d,\quad\deg B\le l,\quad
 \operatorname{ord} _ 0(A+BS)\ge m,\quad
 |A_j|\le(l+1)2^k H X^j.
$$

**Nonvanishing at the true integer point.** The polynomial U=A²−QB² is nonzero because the distinct R_i make Q squarefree and nonconstant. Its degree is at most 2d since k≤2s+2. With the norm ||P||=∑|P_j| X^{-j} one has

$$
\Vert A\Vert\le(d+1)(l+1)2^kH,\qquad
 \Vert B\Vert\le(l+1)H,\qquad
 \Vert U\Vert\le\Vert A\Vert^2+2^k\Vert B\Vert^2.
$$

Every coefficient of U is at most X^{2d}||U||≤L² in absolute value. When L²<Z, U(Z)=0 would force its first nonzero coefficient to be divisible by Z after dividing out the initial power of t. This is impossible. In particular both A(Z)±B(Z)Y, Y=∏_{i∈J}y_i, are nonzero. Since |Y|≤2^{k/2}(XZ)^{k/2} and l+k/2≤d, each is at most L Z^d in absolute value.

**Local divisibility.** For each p|Z, truncate each individual square-root series through degree m and evaluate it at Z. Its square is 1+4R_iZ modulo p^{(m+1)v}. The truncation and σ_i(p)y_i agree modulo p, and at p=2 both equal 1 modulo 4. Their sum is a p-adic unit at odd p and has valuation exactly one at 2. Subtract the two squares to see that the truncation equals σ_i(p)y_i modulo p^{mv}. Products of truncations agree with S modulo t^{m+1} before evaluation. The order condition therefore gives

$$
p^{mv}\mid A(Z)+B(Z)\chi_J(p) Y.
$$

Multiply over the primes of each sign and apply the nonvanishing bound. This proves (1).

## Asymptotics and the large atom

Take N tending to infinity with at least three indices, possibly varying in number. For all subfamilies with $k\ge3$ and $s e=o(V)$, the finite bound gives uniformly

$$
|C_J|\le(1+o(1))\sqrt{2sVe}. \tag{2}
$$

To see this, write l_* = √(sV/(2e)). For fixed 0<ε<1 take l=⌊(1−ε)l_*⌋. Then l/s tends to infinity uniformly. The definitions and

$$
E+ds=(l+1)(l+2)+s(s-1)/2
$$

give

$$
\log L\le
 \left(\frac{(l+1)(l+2)}s+\frac{s-1}2\right)e
 +\frac{r}{s}\log C+\log[4(d+1)(l+1)2^k].
$$

Here e≥log(8(N+1)) and log(l+2)=O(log V)=O(e). The last two terms are O((l/s)(s+e)+s+e)=o(V), and the main term is (1−ε)²V/2+o(V). Thus L²<Z eventually. Use (1), then take ε arbitrarily small. The bounds also justify uniformity over every subfamily once the full size K satisfies K e=o(V).

For completeness, write W(τ)=∑_{p: σ_i(p)=τ_i for all i} v_p(Z) log p for the mass of any fixed sign word τ on K indices. Expand its indicator as 2^{-K}∏(1+τ_i σ_i(p)). The empty term is V/2^K. For all other terms use (2), 2s≤k and the single and pair bounds e≤√(kVe). Cauchy–Schwarz and the identity 2^{-K}∑_J |J|=K/2 give

$$
\left|W(\tau)-2^{-K}V\right|
 \le(1+o(1))\sqrt{KVe/2}. \tag{3}
$$

One can replace the square-root factor by the corresponding exact binomial average with (1). No independence of actual assignment signs is assumed.

In the proposed interval, suppose there are K=⌈log₂ log N+b⌉ Brown indices and select any such K. The all-positive word has mass at least (N−s₂(N)−2)log 2=(log 2+o(1))N from the dyadic block. Here s₂ is binary digit sum. Meanwhile

$$
V\le N\log N,\quad V\sim N\log N,\quad
 e\le\log 8+\frac{cN\log(2N)}{(\log N)^2\log\log N}.
$$

The asymptotic for V follows by comparing log N! to the integral of log. In particular K e=o(V). Formula (3) bounds this same mass by

$$
\big(2^{-b}+\sqrt{c/(2\log 2)}+o(1)\big)N,
$$

contradicting the strict hypothesis. Endpoints are included, and the argument also rules out more than K indices by choosing a subset of size K.

## Controls and boundaries

* The three known indices at N=4 give Z=6, R_i=1,5,210, with canonical y_i=5,−11,−71. Their words at p=2,3 are (+,+,+), (−,+,+), respectively. Thus the triple correlation is log 2−log 3. Here L²<Z fails, so (1) is not applied.
* The hypothesis on nonvanishing cannot be deleted from the height argument. Even for a fixed Q with Q(Z)=Y², the pair A=−Y, B=1 makes U vanish at Z. Multiplying both by $t^m$ also gives order at least $m$ at zero, outside the degree budget for (1). The coefficient-size guard explicitly rules this out in the degree range of (1). Repeated R_i would also permit a square Q.
* A direct Parseval comparison needs care. With p distributed by weight v_p(Z)log p/V and W normalized by V,
  ∑_τ(W(τ)/V)²=2^{-K}∑_J(C_J/V)². A single atom of mass ≍1/log N forces average squared bias ≳1/log² N once 2^{-K} is negligible. The upper bound from (2) is of order K e/V. This comparison alone keeps the log² N denominator in the window length. No implication to global finiteness follows.
* The coefficient of the logarithmic-logarithmic local count is base 2 by the number of binary words. The proof has no use for a numerical upper bound on the abc constant or any announcement hypothesis.

## Parity collisions of low-weight words

Use (1)–(2) above. Take $K,D\ge1$ throughout the averaging argument. Write $L=\log N$, $M=\log L$ and $T=\log M$. Let $K$ Brown indices occur in $[N,N+H]$ with $H\le N$. For positive $Y\le N$, mark a subset $A$ of the $K$ indices by the word $\left(\prod_{i\in A}\sigma_i(p)\right) _ {p\le Y}$. A family $\mathcal A$ of $D$ distinct subsets with one mark gives

$$
W_Y=\sum_{p\le Y}v_p(Z)\log p
 \le \sum_{p\mid Z} v_p(Z)\log p
 \left(\frac1D\sum_{A\in\mathcal A}\prod_{i\in A}\sigma_i(p)\right)^2
 = D^{-2}\sum_{A,B\in\mathcal A} C_{A\triangle B},\quad C_\varnothing=V.
$$

This is positivity at *all* primes. If $|A|\le r\le K/2$, two independent uniform choices from the family satisfy

$$
\mathbf E|A\triangle B|=2\sum_i x_i(1-x_i)\le 2 r(1-r/K),\qquad x_i=\Pr(i\in A),
$$

by concavity and $\sum x_i\le r$. The full power set instead gives the bound $K/2$ for every subfamily. For $r e=o(V)$, (2), its single and pair complements and Cauchy–Schwarz therefore imply

$$
W_Y\le V/D+(1+o(1))\sqrt{2r(1-r/K)Ve}.
 \tag{4}
$$

In the full case replace $2r(1-r/K)$ by $K/2$ and assume $Ke=o(V)$. For fixed $r\ge2$ in (4), the multiplier $2r(1-r/K)$ may instead be replaced by $2r-2$ because $|A\triangle B|\le2r$ gives $2s\le 2r-2$ in (2), while $e=o(\sqrt{Ve})$. The size estimate $D\ge\binom Kr2^{-\pi(Y)}$ follows by pigeonholing the $r$-sets, or $D\ge2^{K-\pi(Y)}$ for the full power set. No freeness assumption on small prime signs is necessary.

Take $Y=\lfloor M/T\rfloor$. From the elementary prime estimate in the factorial-signs note, $W_Y=N\log Y+O(N+Y L)=(1+o(1))NT$, and $\pi(Y)=O(M/T^2)$. The following three bounds hold for all sufficiently large $N$ with $c>0$ fixed.

1. With $H=cNT^2/(L^2M)$ and $c<2\log2$ there are fewer than $K=\lceil(M+M/T)/\log 2\rceil$ indices. Otherwise apply the full case. Here $D/L\to\infty$, $V\sim NL$, $e\le\log 8+H\log(2N)$, and (4) gives an upper bound $(\sqrt{c/(2\log 2)}+o(1))NT$, impossible.
2. With the same $H$ and **any** $c>0$ the count is $O_c(M)$. Choose constants $0<\delta<1/2$, $\beta>0$ with $\beta h(\delta)>1$ and $2c\beta\delta(1-\delta)<1$, where $h(u)=-u\log u-(1-u)\log(1-u)$. They exist since $h(\delta)/\delta\to\infty$. Use $K=\lceil\beta M\rceil$, $r=\lfloor\delta K\rfloor$. Integrating log in the three factorials gives $\log \binom Kr=\beta M h(\delta)+o(M)$. Thus $D/L\to\infty$, and (4) again contradicts $W_Y\sim NT$.
3. With fixed integer $r\ge2$, take $H=cNT^2/L^2$, $c<1/(2r-2)$. There are fewer than $K=\lceil L^{1/r}\exp(M/T)\rceil=L^{1/r+o(1)}$ indices. Here $D/L\to\infty$ as $\binom Kr\sim K^r/r!$, and the fixed $r$ refinement of (4) gives the contradiction. In all three arguments $r e=o(V)$ (or $K e=o(V)$ in the full case) holds for the selected indices. Any excess indices may be discarded first. In particular with $c<1/2$ the third bound has exponent $1/2+o(1)$ on the single logarithm.

The factor $T^2$ in the first two window lengths arises from gathering the weights of many primes with a common parity mark. The argument still does not improve the cubic logarithm globally. For the three known solutions and $N=4,Y=3$ the subsets $\lbrace5\rbrace$ and $\lbrace7\rbrace$ have identical marks. Every contributing prime has identical subset signs so the initial inequality is an equality, but the asymptotic comparisons are inapplicable.
