# Factorial Pell surfaces and the arithmetic of specialization

For integers $x,h\ge0$, put $n=x+h$, $P_h(X)=\prod_{j=1}^h(X+j)$ and write $x!=ds^2$ with $d>0$ squarefree and $s>0$. Then

$$
m^2=n!+1\quad\Longleftrightarrow\quad m^2-dP_h(x)s^2=1.
$$

The surface has variables $X,U,V$. A Brown solution requires the integral point with **both** $X=x$ and $V=s$. All five deductions are unconditional and passed independent AI proof review. The last five entries give the statements checked separately in Lean.

The nearby branch results address different uses of consecutive factors. W1.3–5 on `06bb75b` bound common divisors and repeated residues of factorial successors. R1.35–41 on `2e75bd0` concern shifted probes, squareclasses and signed elliptic heights. The elliptic point below is fixed over the polynomial family and its order is computed before any integer specialization.

### R4.19 — Four factors and the marked divisor

**Plain statement:** For four consecutive factors, the difference of the two points at infinity has order two. The least degree of a nonconstant $U$ is two. Among the positive squarefree twists, only $d=1$ has a nonconstant solution over the rationals, and its minimal solution has integer coefficients.

**Proof idea:** A unit gives a principal divisor supported at the two infinities. The pole of its trace recovers the degree. Pullback from a conic kills twice the divisor difference, and genus one excludes order one.

Over $k=\overline{\mathbb Q}$, let $Y^2=P(X)$ with $P$ monic, squarefree and of degree $2e>0$. On the smooth projective curve write $I_\pm$ for the points where $Y/X^e\to\pm1$, and $D=[I_+-I_-]$. A polynomial solution $U^2-PV^2=1$ gives a unit $U+YV$ on the affine curve. Its divisor is supported at the two infinities and has degree zero. Conversely, if $jD=0$ for some $j>0$, take a function with divisor $j(I_+-I_-)$. It and its inverse are regular on the smooth affine curve, so it has the form $U+YV$ with polynomial coefficients. The product with its conjugate has divisor zero and is a nonzero constant. Scaling by a square root of the reciprocal gives norm one. At the pole, the trace $2U$ has pole order $j$, since the conjugate vanishes there. Thus the least possible degree of a nonconstant $U$ is the order of $D$. This direction uses an algebraically closed constant field. [Kollár, *Pell surfaces*, Acta Math. Hungar. 160 (2020), §4, ¶¶23–28](https://arxiv.org/pdf/1906.08818)

For four factors use $z=2X+5, y=4Y$. The quotient $w=z^2, v=y$ satisfies $v^2=(w-1)(w-9)$. Its smooth projective conic has genus zero, hence the two points $J_\pm$ with $v/w\to\pm1$ have principal difference. At each infinity $1/w=(1/z)^2$ gives ramification index two, so pullback kills $2D$. The original quartic has genus one, so two distinct points cannot have principal difference (that would give a degree-one map to the projective line). Thus $D$ has order two. In the original coordinates the minimal unit is

$$
X^2+5X+5+Y,\qquad (X^2+5X+5)^2-P_4(X)=1.
$$

On $Y_d^2=dP_4$ this gives $U=X^2+5X+5, V=1/\sqrt d$ geometrically. Over $\mathbb Q$, any solution with $V\ne0$ must satisfy $\operatorname{lc}(U)^2=d\operatorname{lc}(V)^2$, so among positive squarefree $d$ precisely $d=1$ descends. For that twist the displayed unit already has integral coefficients. Its specialization has $V=1$, hence agrees with the prescribed $s$ only when $s=1$.

### R4.20 — Six factors have no nonconstant polynomial unit

**Plain statement:** For six factors the difference of the two points at infinity has infinite order. For every nonzero twist the only polynomial solutions over the algebraic numbers are $U=\pm1$ and $V=0$.

**Proof idea:** Push the infinity difference to the elliptic quotient. Its image has a nonintegral coordinate whose denominator grows at each doubling. Pullback accounts for the possible factor of two in the order.

Now $z=2X+7, y=8Y$, giving $y^2=(z^2-1)(z^2-9)(z^2-25)$. The involution $(z,y)\mapsto(-z,y)$ gives the cubic quotient $y^2=(w-1)(w-9)(w-25)$ with coordinates $(z^2,y)$, and exchanges the infinities. Compose it with hyperelliptic conjugation to obtain the quotient that distinguishes them:

$$
w=z^2,\qquad v=zy,\qquad v^2=w(w-1)(w-9)(w-25).
$$

This map $f$ has degree two since adjoining $z$ recovers $y=v/z$ in the function field and the involution acts nontrivially. On smooth projective models $v/w^2=y/z^3\to\pm1$. Thus $f(I_\pm)=J_\pm$ separately, with index two by the same uniformizer calculation as above. Write $T=[J_+-J_-]$. Pushforward gives $f_\ast D=T$ and pullback gives $f^\ast T=2D$. In particular if $T$ had finite order $r$, the order of $D$ would be divisible by $r$ and divide $2r$. An infinite-order $T$ forces infinite order upstairs.

Use $t=-225/w, b=225v/w^2$. The quotient becomes the nonsingular cubic

$$
b^2=(t+225)(t+25)(t+9)=t^3+259t^2+7875t+50625.
$$

Its origin is the point at infinity. The substitutions are birational and send $J_\pm$ to $\pm Q=(0,\pm225)$, so $T=2Q$. The slope at $Q$ is $7875/450=35/2$, and

$$
t(2Q)= (35/2)^2-259=189/4,\qquad b(2Q)=-225-(35/2)(189/4)=-8415/8 .
$$

The tangent formula also proves that this point has infinite order. For a point with $t$-coordinate $t$ on $b^2=t^3+At^2+Bt+C$, the tangent formula gives

$$
t(2P)=\frac{t^4-2Bt^2-8Ct+B^2-4AC}{4(t^3+At^2+Bt+C)}.
$$

If $A,B,C\in\mathbb Z$ and $v_2(t)=-k<0$, the unique lowest-valuation terms in the numerator and in the cubic are their leading terms. Both are nonzero and $v_2(t(2P))=-k-2$. Starting at $189/4$ the successive doubles therefore have distinct denominators at 2. This proves $T$ has infinite order over $\mathbb Q$, and the same rational points remain distinct over $k$. R4.19's divisor criterion rules out nonconstant polynomial units on the six-factor curve. For every nonzero twist $d$, scaling $Y_d/\sqrt d$ identifies the curves over $k$. Every affine unit has constant nonzero norm by hyperelliptic conjugation, so scalar normalization also rules out all nonconstant affine units over $k$. The only polynomial norm-one pairs there, and consequently over $\mathbb Q$ or $\mathbb Z$ for integral $d$, are $(\pm1,0)$.

### R4.21 — The narrow class group kernel

**Plain statement:** The two narrow ideal classes at coprime conductors lift to a single class at their product whenever they agree in the maximal order. A cyclic kernel acts freely and transitively on the choices of lift. Its order is the greatest common divisor of the two scalar return indices.

**Proof idea:** Keep both real places in the change-of-order sequence. After applying the Chinese remainder theorem, two local powers glue precisely when their exponents agree modulo the greatest common divisor of the return indices.

Let $K$ be real quadratic, $O$ its maximal order, $\mathcal O_c=\mathbb Z+cO$, and $A_c=\operatorname{Pic}^+(\mathcal O_c)$, the proper invertible ideal classes modulo totally positive principal ideals. Fix the generator $\epsilon>1$ of the totally positive units of $O$. For $c>1$ put $G_c=(O/cO)^\times/(\mathbb Z/c)^\times$, $e_c=[\epsilon]$ and $r_c=\operatorname{ord}(e_c)$. At $c=1$ take the trivial group and $r_1=1$. A power is scalar modulo $cO$ exactly when it belongs to $\mathcal O_c$. Its inverse belongs too by conjugation.

Use the change-of-order sequence with trivial finite modulus, conductor ideal $cO$ and **both real places on both sides**. The identical sign conditions leave the quotient of residue units, modulo the image of the totally positive global units. Extension of ideals gives the natural short exact sequence

$$
1\longrightarrow G_c/\langle e_c\rangle\longrightarrow A_c\longrightarrow A_1\longrightarrow1.
$$

[Kopp and Lagarias, *Ray Class Groups and Ray Class Fields for Orders of Number Fields*, Essential Number Theory 4 (2025), §6.2, Theorem 6.5](https://gskopp.com/wp-content/uploads/2024/12/rayclassgroupsrayclassfields_kopplagarias.pdf)

Take coprime $u,v\ge1$. The Chinese remainder theorem identifies $G_{uv}=G_u\times G_v$ and $e_{uv}=(e_u,e_v)$, so $r_{uv}=\operatorname{lcm}(r_u,r_v)$. To lift two classes with the same image in $A_1$, lift that common image to $A_{uv}$, then correct its two projections using independent residues in $G_u,G_v$. Thus the map onto the fiber product is surjective. A kernel element has trivial image already in $A_1$. Applying the three left terms of the exact sequences gives

$$
H=\ker(A_{uv}\to A_u\times_{A_1}A_v)
  \simeq (\langle e_u\rangle\times\langle e_v\rangle)/\langle(e_u,e_v)\rangle
  \simeq \mathbb Z/g,\qquad g=\gcd(r_u,r_v).
$$

The last map takes $(e_u^i,e_v^j)$ to $i-j\bmod g$. The generalized Chinese remainder theorem makes its kernel exactly the diagonal powers. This proof includes a trivial conductor or $g=1$.

### R4.22 — Which characters see the kernel?

**Plain statement:** At odd conductors prime to the field discriminant, every quadratic character of the narrow class group is trivial on the kernel. A nontrivial kernel can be detected by a higher-order character, even when its own order is two.

**Proof idea:** The residue of the positive generator is a square modulo scalars at every allowed prime power. This puts the whole kernel in the ambient squares. Extend a faithful character of the cyclic kernel to find a detecting character.

Assume now $uv$ is odd and coprime to the field discriminant. Intrinsically, $H\simeq C_g$ has a nontrivial quadratic character exactly for even $g$, where its value on exponent difference $i-j$ is $(-1)^{i-j}$. All characters pulled back from the fiber product are trivial on $H$. In fact **every quadratic character of $A_{uv}$** is trivial there, even when $g$ is even.

To see this, reduce at each $p^a\parallel uv$. The kernel of $G_{p^a}\to G_p$ is a $p$-group by the successive principal-unit filtration, hence of odd order. A square class modulo $p$ therefore lifts to a square in $G_{p^a}$. At a split prime the ratio identifies $G_p$ with $\mathbb F_p^\times$, and a norm-one element $(t,t^{-1})$ has square ratio. At an inert prime write the residue as a power of a generator of $\mathbb F_{p^2}^\times$. Norm one forces the exponent to be a multiple of $p-1$, hence even. Since the field norm of $\epsilon$ equals one, its class is a square at each prime power. CRT now makes $(e_u,1)$ a square in $G_{uv}$. Its image generates $H$ and remains a square in $A_{uv}$. Every homomorphism to $\lbrace\pm1\rbrace$ kills that image.

For $g>1$, higher-order ambient characters are necessary and sufficient to detect each nonidentity element. Indeed a faithful character of $C_g$ into the complex roots of unity extends to the finite abelian ambient group: adjoin one generator at a time, taking an $m$-th root of the assigned value of its $m$-th power, where $m$ is its order modulo the current subgroup. The extension respects exactly the required relation. Its order may exceed the order of the restriction. For example, a nontrivial order-two element of $H$ lies in the squares of the ambient group, so detecting it requires character order divisible by four. This argument makes no assertion about quadratic visibility at excluded primes.

### R4.23 — The coefficient at a factorial fiber

**Plain statement:** A factorial fiber has the prescribed unit exactly when its first positive return at the full conductor attains the target coefficient. The two-conductor kernel recovers the local return indices’ greatest common divisor. At $n=10$ the first full return exceeds the target by a factor of 4301.

**Proof idea:** Scalar reduction gives divisibility of the coefficient in a maximal integral basis. At the first full return, monotonicity turns the prescribed coefficient into an equality test. The sixth power of the positive generator at $n=10$ tests its distinction from exact internal valuations.

Fix $h=6$ and $x\ge0$, put $L=dP_6(x)=Da^2$ with $D$ squarefree. Then $n!=D(as)^2$. Assume $L>0$ nonsquare, so $D>1$. Ordinary Pell theory gives infinitely many integral units for $L$. To track the prescribed coefficient use the maximal order of $K=\mathbb Q(\sqrt D)$. Put $\delta=2$ if $D\equiv1\pmod4$ and $1$ otherwise. Choose $\omega=(1+\sqrt D)/2$ in the first case and $\omega=\sqrt D$ in the second. In the integral basis $1,\omega$, the target unit $m+s\sqrt L$ has coefficient

$$
C=\delta as=[O:\mathbb Z[\sqrt{n!}]].
$$

Write $\epsilon^j=A_j+B_j\omega$, $j\ge1$. A Brown pair with $m>0$ exists precisely if $B_j=C$ **and** the rational part in the basis $1,\sqrt D$ is integral. At $B_j=C$ that part is $A_j$ or $A_j+C/2$, integral automatically since $\delta=2$ in the latter case. Norm one then supplies the positive integer $m$. Thus coefficient equality alone suffices.

From the prime factorization of $C$, select disjoint sets of odd primes away from $\operatorname{disc}K$ and take $u,v$ to be the products of their full prime powers in $C$ (empty product one). Other prime powers, including those at 2 or ramified primes, remain part of the full target. A Brown exponent satisfies $r_{uv}\mid j$. At each selected $p$ exact depth further requires $r_{p^{v_p(C)+1}}\nmid j$. In particular if $r_{p uv}=r_{uv}$, every simultaneous return overshoots at $p$ and the target is impossible. The narrow class number ratio $|A_{p uv}|/|A_{uv}|=p\thinspace r_{uv}/r_{p uv}$ for $p\mid uv$ follows since the residue quotient grows by $p$ in that step. This recovers the late-growth test A6.49 and the divisibility part of the rank and exact-depth criteria A6.37, A6.48. Their base unit in $\mathbb Z[\sqrt D]$ equals $\epsilon^{r_\delta}$; an index $k$ there means $j=r_\delta k$ here. The corresponding relative return index at conductor $\delta f$ is $r_{\delta f}/r_\delta$. The higher-precision locks A6.59–61 estimate or constrain such local data under their stated hypotheses.

The kernel size supplies precisely $r_ur_v/r_{uv}=\gcd(r_u,r_v)$. No extra compatibility condition on a single exponent comes from that size or its characters. What divisibility cannot measure is the positive integer $B_{r_C}/C$. Indeed $B_j= (\epsilon^j-\epsilon^{-j})/(\omega-\omega')$ strictly increases for $j\ge1$, with prime denoting conjugation. All positive exponents with $C\mid B_j$ are the multiples of $r_C$. Thus the first coefficient is already at least $C$, and **a Brown solution exists if and only if $B_{r_C}/C=1$**. Equivalently the positive norm-one regulator of the factorial order is $r_C\log\epsilon$. Its hyperbolic sine is $(B_{r_C}/C)\sqrt{n!}$, by subtracting the conjugate and dividing by two. Equality with $\operatorname{arsinh}(\sqrt{n!})$ for the regulator is precisely the existing [E3.4 criterion](E-factorial-orders.md). A separate height estimate or control of the excess prime factors of this quotient could decide equality. Knowing the scalar return indices alone in the two-conductor diagram supplies no such estimate.

**Check at $n=10$.** Here $x=4, d=6, s=2, L=7\cdot360^2, C=720=16\cdot9\cdot5$. The least positive unit above one is $8+3\sqrt7$ (coefficients 1 and 2 fail). Its first three coefficients are $3,48,765$, giving $r_9=r_5=r_{45}=3$ and $r_{16}=2$. Thus $u=9,v=5$ give kernel order three, and $r_{720}=6$. Squaring the cube $2024+765\sqrt7$ gives $8193151+3096720\sqrt7$. The excess factor is $3096720/720=4301$, coprime to $10!/4$. This is precisely R4.12's $r=(8193151-1)/2=4096575$, with $r(r+1)=(10!/4)4301^2$. For each fixed positive modulus, R4.12 gives arbitrarily large returns preserving all internal valuations and the seed congruences at this nonsolution. In the six-factor coordinates they have $V=s\thinspace t$ with the internal valuations of $s$, whereas a Brown point needs $t=1$. The example tests the limits of the conductor argument on the very fiber it describes. At $n=7$, $x=1,d=s=1$, the specialized pair $(71,1)$ satisfies the six-factor equation despite R4.20.

## Algebraic statements checked in Lean

### R4.24 — Factorial specialization with the prescribed coefficient

**Plain statement:** For natural x,h,d,s,m with x!=d s², m²=(x+h)!+1 iff m²=d P_h(x) s²+1.

**Proof idea:** Use the ascending factorial product identity, substitute the given square part and rearrange.

**Lean:** [Brocard.FactorialPell.factorial_fiber](../lean/Brocard/Models/FactorialFiber.lean).

### R4.25 — Reciprocal cubic chart of the six-factor quotient

**Plain statement:** Over a field, if w≠0 and v²=w(w−1)(w−9)(w−25), the coordinates t=−225/w and b=225v/w² satisfy b²=(t+225)(t+25)(t+9).

**Proof idea:** Clear the nonzero denominator and use the quartic identity. The file also proves the centered product, the quartic quotient, the doubling numerator and the exact marked double.

**Lean:** [Brocard.FactorialPell.quotient_cubic](../lean/Brocard/Models/SixFactorQuotient.lean).

### R4.26 — Order transfer for pushforward and doubled pullback

**Plain statement:** For homomorphisms of additive commutative groups with push(d)=t and pull(t)=2d, ord(t) divides ord(d), and ord(d) divides 2 ord(t), using order zero for infinite order.

**Proof idea:** Apply each homomorphism to the multiple killed by the order on its source and use the given images.

**Lean:** [Brocard.FactorialPell.ramified_order_transfer](../lean/Brocard/Models/RamifiedOrderTransfer.lean).

### R4.27 — Return indices for two scalar classes

**Plain statement:** For a pair of monoid elements the j-th power is the identity iff lcm(ord(u),ord(v)) divides j.

**Proof idea:** Use the order of a pair in a product monoid and the power criterion for divisibility by its order.

**Lean:** [Brocard.FactorialPell.simultaneous_return](../lean/Brocard/Models/SimultaneousScalarReturn.lean).

### R4.28 — Exact coefficient at the first return

**Plain statement:** For a strictly increasing natural coefficient sequence B, r>0, and C dividing B_j iff r divides j for all j, some positive index attains C iff B_r=C.

**Proof idea:** The first positive return divides every positive return index. Its coefficient is a positive multiple of the target and monotonicity bounds it by any later hit.

**Lean:** [Brocard.FactorialPell.first_coefficient](../lean/Brocard/Models/FirstScalarCoefficient.lean).

## Verification

An independent AI referee checked R4.19–23 against the two cited sources, recomputed the tangent and successive doubles, and reproduced the ranks at 5, 9, 16, 45 and 720. The reviews are attached to those five claim IDs in the register. R4.24–28 cover the algebraic identities and transfer implications. The identification of divisor classes, the ideal class sequence and the character argument are written proofs.

With the pinned Lean 4.24.0 and Mathlib, run the following from the repository root to replay the build and the axiom report for every registered Lean declaration.

```sh
cd lean
lake build && lake env lean Audit.lean
```
