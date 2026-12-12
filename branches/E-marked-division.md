# Division of the marked point and the rational twist

**Precise statements and proofs.** [The marked point](../docs/research/2026-12-12-marked-division.md).
For $n\ge8$ write $F=n!$, $F+1=dr^2$ with $d$ squarefree and signed
$r\equiv1\bmod4$. Take $D_c:y^2=x^3+c^3F$ for $c=1,d$,
$P=(d,d^2r)$ on $D_d$, and $B:y^2=x^3+drx^2+dFx/4$.
Set $\theta=\sqrt[3]F$ real, $K=\mathbb Q(\theta)$,
$M=K(\zeta_3)$. Let $S$ be all primes of $K$ over primes
through $n$, $T$ those over $d$, and $X_S$ the quadratic
character space of the ordinary class group modulo the classes in $S$.
Strict 2-Selmer means trivial locally at the rational primes
through $n$ and at infinity. These deductions give their own
proofs for the needed cases of the earlier E7 proposals.

### E7.15 A marked class supported over the external primes

**Plain statement:** The point $P$ has infinite order, is locally divisible by two at infinity and each $p\le n$, and has nonzero Kummer class $[d(1+\theta)]$. The quadratic extension of $K$ it defines ramifies exactly above each $q\mid d$ except at the factor where $\theta\equiv-1$.

**Proof idea:** Doubling gives first coordinate $9/(4r^2)-2d$, excluding torsion. Standard cubic descent gives the class. The tangent at a half yields $g(t)=t^4-6dt^2-8d^2rt-3d^2$. Local square roots of $d$ and a separate rescaling at two supply local halves. At $q\mid d$ the factor $d$ reverses all valuation parities of $1+\theta$. For $d=1$ the four possible rational-root candidates of $g$ fail.

### E7.16 The strict Selmer group before and after the twist

**Plain statement:** The strict group for $D_1$ is $X_S$. Its intersection with the strict group for $D_d$ is $X_{S\cup T}$. If $d>1$ and $h,h'$ are these two character dimensions, then $h'+1\le\dim\mathcal S_d\le2h'+w-h$, where $w$ sums the numbers of factors above each $q\mid d$ less one per prime.

**Proof idea:** At exterior good primes the local image consists of unit classes of square norm. Class field theory gives the first identity. At the twisting primes the valuation parities on the twisted image are an isomorphism to the norm kernel. The marked vector gives the lower bound. Mapping these parities to prime classes modulo two gives the upper bound without assuming global surjectivity.

### E7.17 A quartic resolvent with exact discriminant and local count

**Plain statement:** The field $H$ of one root of $g$ has Galois closure $L$ with group $S_4$, resolvent $K$ and signed discriminant $d^2D_K$. Exactly $2^h-1$ quartics with that group and resolvent have discriminant $D_K$ and a local root at all $p\le n$.

**Proof idea:** Signed sums of square roots of the three conjugate classes give the four roots. Projection to $S_3$ and absence of a rational half force $S_4$. A local half identifies the quartic algebra with the base field times the cubic algebra. At a twisting prime inertia exchanges two pairs and contributes discriminant exponent two. The resolvent correspondence identifies the prescribed local roots with splitting and gives the count from the nonzero strict classes.

### E7.18 The four halves and the four three-torsion lines coincide

**Plain statement:** The half of $P$ of slope $t$ maps equivariantly to the line of $B[3]$ of first coordinate $-(t^2-d)^2/(16dt)$. For primes $q>n$ prime to $d$, a local half exists exactly when $a_q(B)^2-4q$ is a square modulo three, including zero.

**Proof idea:** Use $g(t)=0$ to verify the division polynomial of $B$ at the indicated coordinate. The induced map is nonconstant and the $S_4$ action forces injectivity. At these good primes Frobenius fixes a line exactly when its characteristic polynomial splits. This criterion loses the trace sign.

### E7.19 The marked point belongs to a rational basis

**Plain statement:** Both $D_1(\mathbb Q)$ and $D_d(\mathbb Q)$ are torsion-free. The marked $P$ belongs to a basis of $D_d(\mathbb Q)$.

**Proof idea:** Scale to $y^2=x^3+1$ and put $Z=x^3/(c^3F)$ in the original coordinates. The pole calculation at two and doubling bound the difference of the quadratic height and the base-two height of $Z$ by four when $v_2(Z)<0$. A division by $\ell\ge5$ forces $Z=\pm1/b$ with $b\mid F$ containing the whole dyadic block. The height bound and real arc lengths near a point of order three contradict this. Tripling reduces to a solved Thue–Mahler table and leaves only $F=80,3024$. E7.15 excludes halving.

### E7.20 A rank-one test independent of factoring the successor

**Plain statement:** If $D_1$ has rank one and an integral point of first coordinate $x\ne1$ with $h_2(x^3/F)\le(n+1)^2(\log_2 F-4)-4$, then $n$ is not Brown. Here $h_2(a/b)=\log_2\max(|a|,|b|)$ in lowest terms.

**Proof idea:** At a solution $d=1$ and $P$ generates by E7.19. For each $p\le n$, $pP$ has a pole at $p$ by the explicit cusp addition. Integrality therefore forces every prime of the multiplier to exceed $n$. The height comparison at two makes the displayed inequality impossible for a multiple other than $\pm P$.

### E7.21 Exact translation group order over all torsion

**Plain statement:** Let $\mathcal T$ be the full torsion field of $D_d$ and $U_m=[m]^{-1}P$. For every $m\ge1$ one has $[\mathcal T(U_m):\mathcal T]=m^2$, except that the degree is $m^2/3$ when $3\mid m$ and $z^2(z-3)=4F$ has an integer solution.

**Proof idea:** Complex multiplication gives a commutative centralizer over $\mathbb Q(\zeta_3)$. A suitable element minus the identity is invertible on each prime torsion group, excluding trivial division by a cocycle argument and primitivity. Galois stability then forces the full translation image except possibly the unique stable line at three. The first cubic of the tripling formula is the rational coset test for that line. Lifting its translates and combining coprime components gives the formula.

### E7.22 Unramified quotients from finite division fields

**Plain statement:** Set $m_n=\prod_{p\le n}p^{\max(0,\lfloor v_p(F)/6\rfloor-1)}$. If $3\le m\mid m_n$ then over $F_m=\mathbb Q(D_d[m])$ adjoining $U_m$ gives an unramified abelian quotient of order (18) split above every $p\le n$. For odd $m$ it also splits over $d$.

**Proof idea:** The finite field of definition already has the same translation image, including the exceptional coset at three. At factorial primes use the pole of $pP$ and local division to the specified depth after scaling. Away from the factorial and twisting primes use good reduction. At twisting primes $2qP$ is a pole for $q\mid d$, giving the additional odd-level assertion. Apply the ordinary class field correspondence.

### E7.23 Splitting at twisting primes for even levels

**Plain statement:** After replacing $F_m$ by $F_{2m}$ the same degree remains and all primes over $d$ split as well. At every $n\ge8$, even without $2\mid m_n$, the ordinary class group of $F_4$ modulo primes above $Fd$ surjects onto $(\mathbb Z/2)^2$.

**Proof idea:** The degree is trapped between the degrees over $F_m$ and over all torsion. For $q\mid d$, local division gives $2mR=2P$. Correct $R$ by a $2m$-torsion point to obtain a half or higher division point above $P$. The level-two assertion uses the direct halves of E7.15 at the internal primes.

### E7.24 The central sign is lost even over every marked division

**Plain statement:** Write $B_3=\mathbb Q(B[3])$ and $\mathcal A=\mathcal T(U_m:m\ge1)$. Then $B_3\cap\mathcal T=M$ and $B_3\cap\mathcal A=L$. The second identity persists after adjoining any further abelian extension of $\mathcal T$.

**Proof idea:** The torsion field is abelian over $\mathbb Q(\zeta_3)$, while the commutator of $A_4$ is the Klein group. Each nontrivial involution there lifts to an element squaring to $-I$. The full inverse image of that Klein group is nonabelian of order eight. Translations over $\mathcal T$ are abelian and the halves already generate $L$. Chebotarev gives either central sign while splitting any fixed finite Galois subextension of $\mathcal A$ enlarged by $i$ and $\sqrt[4]d$.

### E7.25 The exact class groups and the rational strict class at nine

**Plain statement:** At $n=9$, $K=\mathbb Q(\sqrt[3]{210})$ has class group $C_6\times C_3$ and ordinary $S$-class group $C_2$. The full 2-Selmer group of $D_1$ equals the strict group and is generated by the class of $R=(9,603)$.

**Proof idea:** The direct ideal certificate in §9 reduces the primes through the Minkowski bound to the four ramified primes and a factor over eleven. The ideal of $10+\sqrt[3]{210}$ kills twice the last class after inverting $S$. The exhibited rational class proves nontriviality. Norms and residue tests determine the full group and rule out further local images in the Selmer group.

### E7.26 A rational generator still cannot supply the unit coordinate

**Plain statement:** At nine the rational group of $D_1$ is $\mathbb Z R$. For nonzero $k$, $v_3(x(kR))=2$ if $3\nmid k$ and $-2v_3(k)$ otherwise. In particular no affine rational point has first coordinate a 3-adic unit.

**Proof idea:** The Selmer dimension and nonzero class give rank one and preclude division by two. The normalized height excludes primes at least five. Every triple has a pole at three, so $R$ cannot be a triple. Adding $\pm R$ to a nonzero triple gives a coordinate congruent to nine modulo 27 by the chord identity. Iterating tripling gives both valuations.
