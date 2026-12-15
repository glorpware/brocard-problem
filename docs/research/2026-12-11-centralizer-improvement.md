# Tests on twenty-four letters and an upper construction

Use the notation of [the centralizer and lattice proof](2026-12-11-defect.md). Thus $\tau$ is a $q$-cycle for an odd prime $q$, $\chi$ a virtual character of $A_n$ taking a constant value $\alpha\in\lbrace\pm1\rbrace$ on nonidentity 2-elements and $\beta=-\alpha$ on nonidentity powers of $\tau$. Write $m=\chi(1)$. Take $L$ a positive multiple of 24, $r\ge1$ and $rL+q+2\le n$. Embed $H=(S_L)^r$ correcting parity on two spare letters, disjoint from $\tau$. Then $h(g)=\chi(g\tau)$ is a virtual character of $H$, as in that proof. Let $D_+(h),D_-(h)$ be its positive and negative degrees, meaning the sums of the dimensions of the constituents with their respective positive or absolute negative multiplicities.

Put $\kappa_1=-(5/12)\log(5/12)-(7/12)\log(7/12)$. Then

$$
D_\pm(h)\ge\exp\lbrace r(\kappa_1 L-C\log(L+1))\rbrace-1                        \tag{1}
$$

for absolute $C$. The lattice and graph bounds in the centralizer proof improve with this same exponent, still requiring $q>L$ for the lattice assertion. At sufficiently large Brown indices, take $L=24\lfloor n^{1/4}/24\rfloor$ with $r=\lfloor(n-q-2)/L\rfloor$ for the $\gg\sqrt n/(\log n)^2$ opposite primes $n^{1/3}\le q\le n/\log n$ supplied by the proof of [V5.17](2026-12-11-character-disk.md). This gives
$\exp((\kappa_1-o(1))n)$ in all four places, replacing the entropy at $2/5$.

## 1. An integer certificate

To find the weights, list the even types independently of the choice of odd prime. There are 47 of them including the identity. Treat their coefficients as unknowns and solve the 46 homogeneous moment equations (2) over the rationals, normalizing the identity coefficient to one. The system need not have full row rank. Only existence of this explicit solution is used.

Here are the nonzero weights of a signed test on even 2-elements in $S_{24}$. The columns are $m_2,m_4,m_8,m_{16}$ and the coefficient $c$, with $m_1$ determined by the size. The identity coefficient is one.

```
0 2 2 0 -3072
0 6 0 0 4800
2 1 0 1 16384
2 3 1 0 -22016
4 0 2 0 768
4 4 0 0 7216
6 1 1 0 -5760
8 2 0 0 1780
12 0 0 0 -75
1 5 0 0 -6912
3 0 0 1 -24576
3 2 1 0 39936
5 3 0 0 -14208
7 0 1 0 6912
9 1 0 0 -1392
0 3 1 0 4608
2 0 2 0 4608
2 4 0 0 -3168
4 1 1 0 -8064
6 2 0 0 3312
10 0 0 0 -270
1 0 0 1 8192
1 2 1 0 -22528
3 3 0 0 12800
5 0 1 0 -1536
7 1 0 0 512
0 0 2 0 -2304
0 4 0 0 5616
2 1 1 0 10368
4 2 0 0 -9576
8 0 0 0 -9
1 3 0 0 -5760
3 0 1 0 -2304
5 1 0 0 3744
0 1 1 0 384
2 2 0 0 3120
6 0 0 0 -564
3 1 0 0 -1152
0 2 0 0 -108
4 0 0 0 243
1 1 0 0 80
2 0 0 0 -30
0 0 0 0 1
```

The verification is the finite identity

$$
\sum c\prod_{j\in\lbrace1,2,4,8\rbrace}\binom{m_j}{b_j}=0
 \qquad(b_j\ge0,\ \sum j b_j<10).                                  \tag{2}
$$

For a reproducible check, one may multiply out the integer polynomial

$$
\sum c\thinspace(1+z_1)^{m_1}(1+z_2)^{m_2}(1+z_4)^{m_4}(1+z_8)^{m_8}
$$

through weighted degree nine. Equivalently for each $b_8=0,1$ and each $0\le b_4\le(9-8b_8)/4$, form the polynomial in $u,v$

$$
\sum c\binom{m_8}{b_8}\binom{m_4}{b_4}(1+u)^{m_1}(1+v)^{m_2}.
$$

For $(b_8,b_4)=(0,0),(0,1),(0,2),(1,0)$ respectively, its coefficients at $u^a v^b$ are zero through $a+2b=9,5,1,1$ respectively. All entries use the ordinary binomial theorem. At loss ten the sum against $m_2m_8$ is $65536$, so the threshold is sharp for this test. The [Lean certificate](../../lean/Brocard/V/CycleCertificate.lean) checks these identities, the size, parity and identity coefficient. It does not formalize the remaining character estimates.

Put $p_j(x)=\sum_i x_i^j$. In $\sum c\prod p_j^{m_j}$ the coefficient of degree $24-a$ in the first variable is obtained by assigning $b_j$ factors to other variables with $\sum jb_j=a$. Thus (2) bounds the degree in that variable by 14. Take the product test on $L/24$ disjoint blocks. As in the proof of (1) of the centralizer note, a contributing irreducible of $S_L$ must have first row and first column lengths at most $7L/12$ by the character coefficient formula and conjugation, since all the types are even. In its degree estimate stop removing large rows or columns when the total removed reaches $5L/12$. The cap on the parts of the final multinomial is now $7L/12$, giving $\kappa_1$ by the same entropy argument. If the total cannot be reached the remaining size is above $7L/12$, and its factorial bound still exceeds $\exp(\kappa_1 L)$ for large $L$. This proves (1) by the same reduction modulo $q$ on tensor products. In particular the coefficient test is genuinely integral, not just a calculation in a finite field.

## 2. A limitation of the test with just 1, 2 and 4 cycles

One tempting interpolation to try to reach $\log2$ uses the even types on $2D$ letters

$$
m_1=2D-2t,\qquad m_2=t-2w,\qquad m_4=w,\qquad
 0\le2w\le t\le D,\qquad w\equiv t\bmod2 .
$$

Killing all polynomials of weighted degree at most $D-2$ with weights 1 on $t$ and 4 on $w$ is insufficient. Assigning a single 2-cycle to the other variables already contributes $m_2=t-2w$, so the correct cost of $w$ is at most two. For example $D=4$ and weights $1,-3,2$ on $(t,w)=(0,0),(2,0),(3,1)$ kill $1,t$, but not $m_2$. Even killing $1,t,t^2$ by weights $1,-6,8,-3$ on $(0,0),(2,0),(3,1),(4,0)$ gives a nonzero sum on $m_2$. An ordinary-degree interpolation with $w$ assigned weight four cannot justify the hoped-for exponent.

## 3. An exponential ceiling for these two trace conditions

Suppose $q>L$. Without prescribing $m$ or values on any further elements, there exists an **honest** character with these two sets of prescribed traces and

$$
D_+(h)+D_-(h)\le 1+2(q-1)2^{n-q}.                                   \tag{3}
$$

In particular $\log2$ is a ceiling for the asymptotic exponent per letter obtainable solely under these two trace conditions when $q=o(n)$, $q\to\infty$ and $rL=(1-o(1))n$. This construction makes no assertion at Brown degree.

Use the complex standard representation $W_j$ of $S_j$ on the complement of the constant vectors in its permutation module. Let $\Lambda_n$ be the sum of all its exterior powers at $j=n$, with character $\det(1+g|W_n)$. Let $\Phi_q$ be the alternating sum for $j=q$, with character $\det(1-g|W_q)$. These formulas follow by diagonalization. A permutation with an even cycle has $\Lambda_n$ trace zero, and one with only odd cycles has trace $2^{\operatorname{card}\mathrm{cycles}-1}$ by factoring its characteristic polynomial on the permutation module. Also $\Phi_q$ is $q$ on a single $q$-cycle and zero otherwise by counting the fixed eigenvalues and evaluating $(X^q-1)/(X-1)$ at one.

Induce $\Phi_q\otimes\mathbf1$ from $S_q\times S_{n-q}$ to $S_n$, obtaining a virtual character $J$. Its value is $q$ times the number of $q$-cycles, by summing over invariant subsets of size $q$. Restrict the following virtual character to $A_n$:

$$
\chi_0=\alpha\mathbf1+b\Lambda_n+cJ,\qquad
 0\le b<q,\quad b2^{n-q}\equiv\beta-\alpha\bmod q,\quad
 c=(\beta-\alpha-b2^{n-q})/q .
$$

Every nonidentity 2-element contains an even cycle, so its trace is $\alpha$. Every nonidentity power of $\tau$ has trace $\beta$. Add sufficiently many regular characters of $A_n$ to achieve nonnegative irreducible multiplicities. This does not change $h$ since $g\tau$ is never the identity for $g\in H$.

Every such $g\tau$ has exactly one $q$-cycle since $q>L$. The character $g\mapsto\Lambda_n(g\tau)$ on $H$ is honest of degree $2^{n-q}$, being twice the total exterior character of $W_{n-q}$ on the other letters. This follows directly from the cycle formula. The other two terms together give the constant $\alpha+cq$. Hence the sum of absolute degrees of $h$ is at most $|\alpha+cq|+b2^{n-q}\le 1+2b2^{n-q}$, proving (3). The restricted lattice construction in the centralizer note then gives the same upper scale for a suitable lattice of the restriction. There is no claim of a globally compatible minimizing lattice or graph action.
