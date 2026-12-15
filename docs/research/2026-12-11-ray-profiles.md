# Reading a factorial split from narrow ray class numbers

For $n\ge4$ put $F=n!=Ds^2$ with $D>1$ squarefree. There is a prime occurring just once by Bertrand's postulate. Write $N=F/4$, $d=2^{v_2(N)}$, $K=\mathbb Q(\sqrt D)$ and $\mathcal O=\mathcal O_K$. A Brown solution $m>0$ gives consecutive factors $a=(m-1)/2$, $b=(m+1)/2$ with $ab=N$. Each prime goes wholly to one side. The question is whether data attached to $K$ can determine the side **even when the prime occurs an even number of times**.

The answer is yes. This is a pointwise test, with no averaging over fields. Its cost includes global class information in a field that can have exponentially large discriminant. The [local controls](2026-12-11-ray-controls.md) explain why discarding that information is dangerous. The [registered claims](../../branches/A-ray-blocks.md) separate the criterion, the geometric interpretation and the quantitative restrictions.

## 1. Two-adic orders in the maximal field

For every odd prime $p\le n$, let $e_p=v_p(F)$, $\chi_p=(D/p)$ including zero, and $R_p$ the narrow ray class number for modulus $p\mathcal O$ with both real places. Put $H=h^+(K)$ and define the possibly negative scores

$$
\ell_p=v_2((p-1)(p-\chi_p))-v_2(R_p).
$$

Take $V$ to be the product of $p^{e_p}$ over the odd primes maximizing $\ell_p$. Let $U$ be the product over the remaining odd primes, so $dUV=N$.

**Claim A.** A positive square $m^2=F+1$ exists exactly when

$$
V-dU=1\quad\text{or}\quad dV-U=1 .
$$

At a solution $U,V$ are precisely the odd parts of $a,b$. Thus if partial information puts a product $A_0$ of blocks strictly below some observed score and $A_0(A_0+1)>N$, there is no solution. The criterion requires only relative scores. It has no separate input for $H$, a fundamental unit, the regulator, or a modulus at an outside prime. Each finite ray modulus has norm at most $n^2$.

Let $\eta>1$ generate the totally positive units in $\mathcal O$. This is the generator of norm $+1$ positive in both embeddings even if there is a norm $-1$ unit. The ray exact sequence of Gene S. Kopp and Jeffrey C. Lagarias, [*Ray class groups and ray class fields for orders of number fields*](https://doi.org/10.2140/ent.2025.4.1), Essential Number Theory 4 (2025), 1–65, [§6.2, Corollary 6.7](https://arxiv.org/pdf/2212.09177v3#page=34), applied at $p\mathcal O$ and at the unit ideal, gives

$$
R_p/H=\frac{|(\mathcal O/p\mathcal O)^\times|}
                  {\operatorname{ord}(\eta\bmod p\mathcal O)} .
$$

Indeed, project the image of the units in the product of finite residue units and both sign groups onto its image in the sign groups. The kernel consists exactly of the reductions of the totally positive units. The residue algebra is split, a quadratic field or the dual numbers as $\chi_p=1,-1,0$. In each case its unit group has order $(p-1)(p-\chi_p)$. Hence

$$
\lambda_p:=v_2(\operatorname{ord}(\eta\bmod p\mathcal O))
             =\ell_p+v_2(H).                                      \tag{1}
$$

For any unit $\beta=A+B\sqrt F=\eta^h$ of norm one with positive integers $A,B$ put $t=v_2(h)$. Modulo $p\mathcal O$ the term $B\sqrt F$ has square zero. Thus $A\equiv\pm1\bmod p$ and $1+(B/A)\sqrt F$ has order 1 or $p$. The 2-adic order exponent of $\beta$ is 0 for $A\equiv1$ and 1 for $A\equiv-1$. It is also $\max(0,\lambda_p-t)$. In particular $\lambda_p\le t+1$ for every $p$, and the minus signs occur exactly at $\lambda_p=t+1$.

At a solution take $A=m,B=1$. An odd prime divides $b$ exactly for the minus sign. At least one such prime exists. Indeed $F>4^{n-2}$ by induction from 4 and $d\le 2^{n-3}$ by Legendre, hence $b>\sqrt N>d$. It follows that the top score selects exactly the odd part of $b$. Place the block $d$ on either side. Each gap of one constructs the solution by taking $m=a+b$. The argument includes $n=4$ with just one odd prime.

## 2. A tower of trace factors

**Claim B.** For any $\beta$ as above set $\gamma=\eta^{h/2^t}$, $z_j=\operatorname{Tr}(\gamma^{2^j})$ for $j\ge0$, and $P_i=\prod_{\lambda_p=i}p^{e_p}$ over the odd primes through $n$. Then $z_t=2A$ and

$$
(z_0-2)(z_0+2)\prod_{0\le j<t}z_j^2=4FB^2.                       \tag{2}
$$

The factors on the left have disjoint odd prime supports. For each odd prime $p\le n$ its entire part in $4FB^2$ belongs to the factor in this table.

| $\lambda_p$ | Factor |
|---|---|
| 0 | $z_0-2$ |
| 1 | $z_0+2$ |
| $j+2$, $0\le j<t$ | $z_j^2$ |

To prove this iterate $z_{j+1}=z_j^2-2$ in $z_t^2-4$. Once a trace equals $2$ or $-2$ modulo $p$, all later traces are $2$. After a zero the next is $-2$. This gives disjointness. The order of $\gamma$ has the same 2-part as that of $\eta$, by the odd exponent. When $z_0\equiv\pm2$, the reduced characteristic polynomial is $(X\mp1)^2$, so the 2-part is respectively 1 or 2. When $z_j\equiv0$, the characteristic equation gives $\gamma^{2^{j+1}}\equiv-1$. Thus $\lambda_p=j+2$. Every prime in the table occurs in (2), and the possible indices are distinct.

Write $W$ for the product of full blocks at odd primes with $e_p$ odd. Their valuations remain odd on the right of (2), so they all have $\lambda_p\le1$. Since $2<z_0$ and $z_j<2\gamma^{2^j}$,

$$
\log\beta\ge 2^t(\log\max(P_0,P_1)-\log4)
 \ge2^t(\tfrac12\log W-\log4).                                    \tag{3}
$$

For an occupied $i\ge2$ the same argument gives $\log\beta\ge2^{t-i+2}(\tfrac12\log P_i-\log2)$.

**Consequences.** We have $\log W=(1/2+o(1))\log F$ by [A7.9](2026-12-11-growing-digits.md), or by [B8.23](../../ai/B8.23.md) followed by shrinking the omitted end bands. The cost of the dyadic block is $O(n)$. Thus uniformly over these units

$$
\log\beta\ge2^t(1/4-o(1))\log F .                                \tag{4}
$$

For any fixed $r\ge3$, if $\max_p\lambda_p\ge r$ or the observed scores have spread at least $r$, then $t\ge r-1$ and $\log B\ge(2^{r-3}-1/2-o(1))\log F$, since $\beta\le3B\sqrt F$. This applies even to the least positive unit above one in the factorial order. At a sufficiently large Brown solution $t\le1$. The [stronger power bound](2026-12-11-unit-power.md) also controls the odd part of $h$.

At a sufficiently large solution every factor on the left of (2) has an odd prime. Indeed $\log z_0\ge(1/4-o(1))\log F$ by the product bound for $P_0,P_1$, whereas the log of the dyadic part of $4F$ is $O(n)$. In particular $z_0-2>2^{v_2(4F)}$. With $B=1$ all odd factors are supported through $n$. The occupied scores are therefore consecutive, with minimum $-v_2(H)$ and spread $t+1$. The limiting log-masses in increasing score order, divided by $\log F$, are

$$
(1/2,1/2)\ \text{if }t=0,\qquad
 (1/4,1/4,1/2)\ \text{if }t=1.
$$

This follows from $z_t=2m$ and (2) after removing only powers of 2. In the second case $z_0^2=2m+2$, so $u=z_0/2$ is integral and $b=u^2$. The products $P_0,P_1,P_2$ are exactly the odd parts of $u-1,u+1,u^2$ respectively.

## 3. A ramified relation

Let $S$ be the rational primes ramified in $K$, including 2 when ramified, and let $\mathfrak p_p$ be the unique prime ideal above $p\in S$. Exactly one nonempty subset $S_1\subseteq S$ has $\prod_{p\in S_1}\mathfrak p_p$ principal with a totally positive generator. Write $C=\prod_{p\in S_1}p$.

**Claim C.** The odd primes in $S_1$ are exactly the odd ramified primes with $\lambda_p=1$. At every sufficiently large doubled solution ($b$ square), the two sets of odd ramified primes, in $S_1$ and outside it, each have at least $n^{1/2-\epsilon}$ elements for any fixed $\epsilon>0$. Each carries block mass

$$
\sum e_p\log p=(1/4+o(1))\log F .                               \tag{5}
$$

The test needs one global ideal relation. It does not need ray class numbers.

To prove the assertion about $S_1$ take $\alpha=1+\eta$. It is totally positive and $\alpha/\alpha'=\eta$, where a prime denotes conjugation. Its ideal is invariant under conjugation. Removing a rational integer leaves a product of distinct ramified prime ideals, by matching split exponents and removing inert and paired ramified factors. An empty subset would make $\eta$ the square of a totally positive unit. Conversely, for any such product with totally positive generator $\xi$, write $\xi/\xi'=\eta^k$. For even $k$, $\xi/\eta^{k/2}$ is rational and the subset is empty. For odd $k$, $\xi/(\alpha\eta^{(k-1)/2})$ is rational and its ramified exponents are even. The subset is then the one from $\alpha$. Taking norms gives

$$
C=\operatorname{sf}(\operatorname{Tr}\eta+2).
$$

Since $(\operatorname{Tr}\eta)^2-4=D w^2$ for some nonzero integer $w$, each odd ramified prime occurs with odd valuation in exactly one of $\operatorname{Tr}\eta\pm2$. It divides the factor with plus sign exactly when $\lambda_p=1$ by the repeated-root argument in §2.

If $b=u^2$, then $\sqrt F=2u\sqrt{u^2-1}$, and $u+\sqrt{u^2-1}$ is a totally positive unit whose square is $m+\sqrt F$. Thus $t\ge1$ and eventually $t=1$ by (4). In that case the odd ramified blocks **in $S_1$ divide $u+1$** and those outside divide $u-1$. Each set contributes at most $(1/4+o(1))\log F$, and their total is $\log W$. This proves (5). For $0<\epsilon<1/2$, a set of fewer than $n^{1/2-\epsilon}$ primes could receive at most $(1/4-\epsilon/4+o(1))\log F$ below $n^{1/2-\epsilon/2}$ by the parity mass estimate. Its larger primes contribute $O(n^{1-\epsilon/2}\log n)$ by $e_p\le n/(p-1)$. This contradicts (5). Larger $\epsilon$ follow by weakening the bound.

A [separate bound on the same relation](2026-12-11-ramified-growth.md) holds even at nonsolutions.

## 4. What changes when the sign is retained

Earlier [A6.71–73](../../branches/A-pell-external-conductors.md) use the residue of a ring class ratio $J$ at **external** primes. The proposed bit there is the parity of $J/2$, since $J$ is even. The target is a squareclass, trivial in the doubled case. The base trace class in that discussion uses the generator in $\mathbb Z[\sqrt D]$. This is an odd power (1 or 3) of $\eta$. Indeed when $D\equiv1\bmod4$, the unit group modulo $2\mathcal O$ has order 1 or 3, and $\eta^3\in1+2\mathcal O\subseteq\mathbb Z[\sqrt D]$. Otherwise the orders agree. If $T=\operatorname{Tr}\eta$ then $\operatorname{Tr}(\eta^3)+2=(T+2)(T-1)^2$, so the squareclass is unchanged, as are all the odd-prime $\lambda_p$. The ray ratio in §1 works with the integer order as well, possibly with a different common score shift. The proof with ramified ideals uses the maximal order.

Here the measured order acts on a vector. Scalar orders as in A6.75–78 identify $+1$ and $-1$. At an unramified odd prime with $4\mid(p-\chi_p)$ both are squares in the norm-one group, but their order exponents are 0 and 1. This is a distinction between local invariants. [R4.10–11](../../branches/R-pell-block-signs.md) start with a global auxiliary Pell unit with a nonidentity sign. [R4.21–22](../../branches/R-factorial-pell-surfaces.md) study scalar gluing in the change-of-order sequence. Neither auxiliary assumption is needed as an input to Claim A.

A known positive power $\vartheta=\eta^k$ can be used without proving fundamentality if some order of $\vartheta$ modulo a tested prime is even. The observed exponents are $\max(0,\lambda_p-v_2(k))$, so a positive maximum preserves the old maximizers. An all-zero list does not suffice.

## 5. Congruence lifts as geometric data

**Claim D.** Take multiplication by $\eta$ on an integral basis of $\mathcal O$, a matrix $M\in\mathrm{SL} _ 2(\mathbb Z)$. Its projective class is primitive hyperbolic. In the full frame quotient $\mathrm{SL} _ 2(\mathbb Z)\backslash\mathrm{SL} _ 2(\mathbb R)$ take its closed flow orbit. In the cover $\Gamma_1(p)\backslash\mathrm{SL} _ 2(\mathbb R)$, with $\Gamma_1(p)$ the subgroup reducing to matrices with last row $(0,1)$, **every** connected lift of that orbit has degree $d_p$ satisfying

$$
v_2(d_p)=\lambda_p,\qquad 1\le d_p\le2p
$$

for odd $p$. One can therefore replace the scores in Claim A by these exponents of lift degrees.

The eigenvalues of $M$ are $\eta,\eta^{-1}$. A lift to $\mathrm{SL} _ 2(\mathbb Z)$ of any proper projective root would commute with $M$. Its rational commutant consists of multiplications by elements of $K=\mathbb Q[\eta]$. Preserving the lattice with determinant one means multiplication by a unit of norm $+1$. Negate if necessary to make it totally positive. Its power must then be $M$ itself by positivity, contrary to primitivity of $\eta$ in the positive unit group.

Choose $g\in\mathrm{SL} _ 2(\mathbb R)$ with $Mg=g\operatorname{diag}(\eta,\eta^{-1})$. The orbit of $g$ under $\operatorname{diag}(\exp(t/2),\exp(-t/2))$ has least period $2\log\eta$ by the same commutant argument. The fiber of the cover is indexed by the nonzero rows of $\mathbb F_p^2$, since reduction onto $\mathrm{SL} _ 2(\mathbb F_p)$ is surjective by elementary matrices and $\Gamma_1(p)$ fixes the last standard row. A return acts by right multiplication by $M\bmod p$. At an unramified prime its eigenvalues are reciprocal, of the same order dividing $p-\chi_p$, and the matrix diagonalizes over $\mathbb F_{p^2}$. Every nonzero row has that period. At a ramified prime the matrix is $\pm I$ times a unipotent of order 1 or $p$. All row periods have the same 2-part, given by the sign, and are at most $2p$. In both cases the 2-part equals that of the matrix order, the order of $\eta$ modulo $p\mathcal O$ by faithfulness of the regular module.

Passing to the center quotient upstairs would fold $v$ and $-v$ together. For a finite computation the marked vector 1 in the regular module has full period. A column basis or its transpose for rows implements the same calculation.

### A marked continued fraction

Take the reduced number $x=\lfloor\sqrt D\rfloor+\sqrt D$, so $x>1$ and $-1<x'<0$, and $L_x=\mathbb Z+\mathbb Zx=\mathbb Z[\sqrt D]$. A digit $a=\lfloor x\rfloor$ sends $x$ to $y=1/(x-a)$ with $yL_x=L_y$. A mark $u+vx$ becomes $v+(u+av)y$ by multiplication by $y$. Use **two** digits per step to make the multiplier totally positive. Starting with the mark 1 modulo $p$, the number of unmarked periods needed to return to the same reduced state with the same mark equals the order of the positive generator of $\mathbb Z[\sqrt D]$ modulo $p$. Its 2-part is $\lambda_p$ by §4.

To see why the first unmarked multiplier is the generator, let $\epsilon>1$ be the positive generator in the multiplier ring of the lattice. Its multiplication matrix on column coordinates in the basis $(1,x)$ has rows $(a,c),(b,d)$ and $(1,x)M=\epsilon(1,x)$. Here

$$
b>0,\quad a+b x'=\epsilon^{-1}\in(0,1),\quad c=-bxx'>0,\quad
 d=\epsilon^{-1}+bx>b .
$$

Thus $1\le a\le b$, $c<d$ from $c=(d-\epsilon^{-1})(-x')$, and $c\ge a$ from $ad-bc=1$ and $d>b$. A nonnegative determinant-one integer matrix factors into

$$
L=\begin{pmatrix}1&0\cr1&1\end{pmatrix},\qquad
 R=\begin{pmatrix}1&1\cr0&1\end{pmatrix}.
$$

Indeed, apart from the identity one row dominates the other entrywise, so subtract the smaller row and induct on the sum of entries. Crossed strict inequalities would give a negative determinant or a determinant at least two apart from the identity. The word starts with $L$ by row dominance and ends in $R$ by column dominance. Group alternating runs using $L^a R^b=D_aD_b$ with $D_k=\left(\begin{smallmatrix}0&1\cr1&k\end{smallmatrix}\right)$. Hence $M=D_{a_m}\cdots D_{a_1}$ for even $m$ and positive digits. Reading $(1,x)D_k=x(1,k+1/x)$ gives $x=[a_1,\ldots,a_m,x]$. The product of complete quotients over this period is $\epsilon$. Any shorter even return would have a totally positive unit multiplier strictly between 1 and $\epsilon$, impossible. Every digit multiplier is greater than one at the chosen embedding and negative at the other since reduction preserves the reduced condition. This proof works also for a fractional ideal with basis $(1,x)$ in the maximal order.

## 6. How few ray moduli suffice?

**Claim E.** Assume $n\ge6$. Add the dyadic modulus $4\mathcal O$, with narrow ray number $R_2$ and score $\ell_2=v_2(|(\mathcal O/4\mathcal O)^\times|)-v_2(R_2)$. The group size is $4(2-\chi_\Delta(2))$ with $\Delta$ the maximal discriminant and $\chi_\Delta$ its Kronecker character, by the four-element reduction kernel to units modulo 2. Formula (1) holds for $\lambda_2=v_2(\operatorname{ord}(\eta\bmod4\mathcal O))$. At a solution $4\mid s$ since $v_2(F)\ge4$. Hence $\beta\equiv m\equiv\pm1\bmod4\mathcal O$ and the minus sign occurs exactly when the block $d$ lies in $b$.

Choose any full prime-power blocks of $N$ with product $Q>\sqrt N$. The maximizers of $\ell_p$ **among these primes only** must divide $b$, and all the other chosen primes divide $a$. Indeed at least one must divide $b$ since $a<\sqrt N$. Its value of $\lambda_p$ is $t+1$, a global maximum. Use the Chinese remainder theorem to form $r\in[0,Q)$ with $r\equiv-1$ on the maximizing blocks and $r\equiv0$ on the rest. The only possible $a$ is $r$, and $r(r+1)=N$ suffices. By the unconditional mass estimate in [R3.20](../../branches/R-prime-prefix-roots.md) the primes through $c\sqrt n$ suffice for any fixed $c>\exp(\gamma_E-1/2)$ eventually, where $\gamma_E$ is Euler's constant. Indeed for this prefix $\log(Q/\sqrt N)=n\log(c/\exp(\gamma_E-1/2))+o(n)$. This uses the weighted prime sum from C. Axler, [*Effective estimates for some functions defined over primes*](https://math.colgate.edu/~integers/y34/y34.pdf#page=5), Integers 24 (2024), A34, [DOI](https://doi.org/10.5281/zenodo.10943995), (18)–(19) and the intervening estimate. It does not use the abc part of R3.20. Scores here supply **extra information** absent from the plain least-root test.

**Claim F.** For all sufficiently large $n$, if the ramified relation $S_1$ is supplied, at most two candidates remain using only finite ray moduli at primes through $n^{o(1)}$. In fact [A7.8](2026-12-11-growing-digits.md) permits a cutoff

$$
Y=\exp(C(\log n)^{3/4}(\log\log\log n)^{1/4})
$$

for a sufficiently large absolute $C$. The global relation is a separate input.

* If $t\ge1$ then $u=\operatorname{Tr}(\eta^{h/2})/2=\sqrt b$ is integral and $u<F^{1/4}$, by $\sqrt{F+1}+1<2\sqrt F$. Every odd ramified block divides $u^2-1=a$. The sign of $u$ modulo its prime lifts uniquely to the full block. Reduction modulo the ramified prime ideal gives $\eta\equiv-1$ on $S_1$ and $+1$ on its complement, from the repeated-root argument. If $t\ge2$ then $h/2$ is even and $W\mid u-1$, impossible as soon as $W>F^{1/4}+1$. At $t=1$ the exponent $h/2$ is odd, so $u\equiv-1$ on $S_1$ and $+1$ on the other odd ramified blocks. CRT over $W$ gives at most one $u$, tested by $4u^2(u^2-1)=F$. This part needs no rays.
* If $t=0$, the same ramified signs determine $m$ modulo the odd ramified blocks. Thus $a\equiv-1$ on those in $S_1$ and $a\equiv0$ on the others. If $W>\sqrt N$ this already determines $a$. Otherwise add full even-exponent blocks at odd primes through the least $y$ making the combined product exceed $\sqrt N$. Such a $y$ exists since $N>d^2$. Calibrate (1) at the least odd ramified prime $p_0$ using its known $\lambda_{p_0}$ from $S_1$. For each added prime, $\lambda_p=\ell_p-\ell_{p_0}+\lambda_{p_0}$. A value above 1 rejects this branch. Assign residue $-1$ to the blocks with $\lambda_p=1$ and 0 to the rest. The unique candidate is tested by $a(a+1)=N$.

All stated size conditions hold eventually. The odd-valuation mass gives $\log W=(1/2+o(1))\log F$. At every fixed $\epsilon\in(0,1)$ each parity at odd primes through $n^\epsilon$ contributes $(\epsilon/2+o(1))\log F$. This suffices for the subpower conclusion. The [last application in the uniform digit proof](2026-12-11-growing-digits.md) verifies that $p_0,y\le Y$ eventually, including the calibration prime.

The small size of the moduli does not give a short computation of the class numbers. The [two independent finite constructions](2026-12-11-ray-computation.md) illustrate that distinction. Equation (5) can reject a doubled solution even without computing the $R_p$. Proving a useful frequency of such rejections on the factorial sequence is still open.
