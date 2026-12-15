# What the binomial Pell chain determines

**Precise statements and proofs.** See [PRO-03](../docs/research/2026-12-12-pro-03-binomial-pell.md)
and [A6.64–68](../ai/A6.64.md). Take $n\ge4$, $F=n!$, $k=\lfloor n/2\rfloor$,
$L=k!$, $C=F/L^2$, $q_j=L/j!$ and $C_j=Cq_j^2$ for $1\le j\le k$.
All the orders in this note have the displayed **integral** basis.
A generator always means the generator greater than one of the
totally positive units. Powers of the top generator
$\eta=a+b\sqrt C$ are $A_r+B_r\sqrt C$. Let $\rho(d)$ be the
first positive exponent returning to scalars modulo $d$, so $d\mid B_r$.
For conductor and norm-sign changes see also
[A6.48–49](../ai/A6.48.md), [R4.21–28](../ai/R4.21.md)
and [PRO-02](A-pro-coefficients.md).

Where squarehood is used below it concerns an **actual** index unless
a modified radicand or multiplier is specified. The examples with
altered inputs identify the hypotheses a successful test must exploit.

### V1.16 Exact scalar return at the bottom of the chain

**Plain statement:** Row $j$ has generator $\eta^{\rho(q_j)}$. Every adjacent index is one exactly when $L\mid b$. A Brown solution is equivalent to $B_{\rho(L)}=L$, whether or not the chain is flat.

**Proof idea:** Scalar membership means divisibility of the coefficient. It defines a finite-index subgroup of the exponent group because reduction is into the units of a finite ring. The adjacent indices are $\rho(q_j)/\rho(q_{j+1})$ and telescope. The bottom generator has coefficient $B_{\rho(L)}/L$ on $\sqrt F$. A solution gives coefficient one, the smallest possible positive integer. Top-order primitivity in V1.7 would then force $b=L$.

**Lean:** [`Brocard.Orders.binomial_returns`](../lean/Brocard/V/BinomialReturns.lean) The power at each row is proved fundamental there. The final equivalence includes both directions without a flatness assumption.

### V1.17 First returns at repeated and composite conductor ratios

**Plain statement:** For $r_p=\rho(p)$ and $z_p=v_p(B_{r_p})$, $\rho(p^e)=r_pp^{\max(e-z_p,0)}$ for $e\ge1$. For any positive $d$, $\rho(d)$ is the least common multiple of its prime-power returns. At two, odd $b$ gives $(r_2,z_2)=(2,1+v_2(a))$.

**Proof idea:** After the first return, raising to a $\text{prime-to-}p$ power keeps the valuation of the coefficient. Raising to $p$ increases it by one by the binomial expansion, also at two by $2XY$ with $X$ odd. Intersect the subgroups for the prime powers. For odd $p\nmid C$, scalar norm-one elements are the two signs, so $r_p$ divides $(p-(C/p))/2$. A generator of negative norm in a larger unit group needs its square before this computation in the totally positive group.

**Lean:** [`Brocard.Orders.all_returns`](../lean/Brocard/V/PrimePowerReturns.lean) The prime-power step follows from a divisibility equivalence for every divisor of the discriminant parameter, including composite moduli.

### V1.18 Exact coordinates in chains with modified radicands

**Plain statement:** For all integers $L,t>0$ the generator at $t^2L^2+2t$ has coordinates $(tL^2+1,L)$. For every $n\ge4$ and $n$-smooth $M$ infinitely many $S>1$ coprime to $F$ and $1\bmod M$ give a common generator with second coordinates $j!$ in the chain at $SC_j$.

**Proof idea:** At $1\le y<L$, adding one to $(t^2L^2+2t)y^2$ places it strictly between $(tLy)^2$ and $(tLy+1)^2$. For the chain choose $Q$ by lifting $(F/4)Q^2+Q-1=0$ modulo $\operatorname{lcm}(M,\operatorname{rad} F)$, with derivative one at every internal prime. Set $S=Q(1+FQ/4)$ and $t=CQ/2$, integral by the binary carries. The top generator already belongs to every row. The Pell approximation has the required size, with the original height and prime support lost.

**Lean:** [`Brocard.Orders.modified_chain`](../lean/Brocard/V/ModifiedChain.lean) A finite permutation constructs each required residue class. The same first coordinate works at every row.

### V1.19 Flatness at eleven without a Brown solution

**Plain statement:** At $n=11$ the first five orders have the common generator $246401+4680\sqrt{2772}$. Its bottom coefficient is 39 and $11!+1$ is nonsquare.

**Proof idea:** Write $2772=6^2\cdot77$. The first six convergents of $\sqrt{77}$ have norms $-13,4,-7,4,-13,1$. The last gives $351+40\sqrt{77}$. Its first scalar return modulo six has exponent two and produces the displayed generator. Since $4680/5!=39$, V1.16 settles both assertions. Thus going on to the integral row $j=6$ changes the generator by an index of two.

**Lean:** [`Brocard.Orders.flat_at_eleven`](../lean/Brocard/V/FlatAtEleven.lean) The proof includes the return at six in the extended order of radicand 77.

### V1.20 Depth at the last removal of an odd conductor prime

**Plain statement:** Suppose $p$ is odd, $p^2\parallel C$, $d=C/p^2$ and the Brown unit generates the top order. If the index in $\mathbb Z[\sqrt d]$ is $r>1$ with larger-order generator $x+y\sqrt d$, then $p\nmid y$, $r\mid(p-(d/p))/2$ and $v_p(U_r(2x,1))=1+v_p(L)$.

**Proof idea:** The index is the first scalar return at $p$ in the larger order. The coefficient identity is $yU_r(2x,1)=pL$ with Lucas sequence $U_0=0,U_1=1,U_{j+2}=2xU_{j+1}-U_j$. This gives the depth exactly. For general comparisons take $x=pL/2$, $d=x^2-1$ and $C^\ast=p^2d$ for any odd prime $p\le k$. The first return is two with exactly the target depth. Even the actual $n=16,p=3$ attains depth three without attaining the full coordinate.

**Lean:** [`Brocard.Orders.last_prime_return`](../lean/Brocard/V/LastPrimeReturn.lean) Frobenius on a square root in an algebraic closure gives the two possible half-orders. The final identity uses the Lucas multiplier defined by the Pell power.

### V1.21 Sharp elementary height test for an integral generator

**Plain statement:** For $D>1$ nonsquare and $m,L>0$ integers with $m^2-DL^2=1$, the inequality $4D>L^2-4$ forces $m+L\sqrt D$ to generate in $\mathbb Z[\sqrt D]$. Equality cannot be included.

**Proof idea:** A proper positive power is at least the square of a smaller positive unit $x+y\sqrt D$ with positive integral coordinates. Its second coefficient is at least $2xy\ge2\sqrt{1+D}$ by monotonicity on norm-one units greater than one. This contradicts the strict inequality. At $D=x^2-1$ and $L=2x$ the unit $(x+\sqrt D)^2$ gives equality for every integer $x\ge2$.

**Lean:** [`Brocard.Orders.sharp_generator_height`](../lean/Brocard/V/GeneratorHeight.lean) Includes the infinite equality family indexed by every integer first coordinate at least two.

### V1.22 Exactly when the field can be held fixed in the precision examples

**Plain statement:** Let $A+B\sqrt F$ be the bottom generator. A multiplication of every $C_j$ by one $S>1$ preserves the field and all internal valuations and gives a common generator with coordinates $j!$ if and only if $\gcd(B,F)=1$. Then for every $n$-smooth $M$ infinitely many such $S\equiv1\bmod M$ work, with first coordinate $A\bmod F$.

**Proof idea:** Preserving the field requires $S=R^2$, and internal valuations require $R$ coprime to $F$. The solution at $R^2 F$ therefore forces the seed condition by A6.64. Conversely lift the second coordinate of an odd power to one at all prescribed internal moduli, adding $\operatorname{rad}F$ for roughness. At four use periodicity of the seed with coefficient one. Large powers with coefficient $R$ satisfy V1.21 in every modified order. The first coordinate reduces to $A$ since $A^2\equiv1\bmod F$.

**Lean:** [`Brocard.Orders.fixed_field`](../lean/Brocard/V/FixedField.lean) compares the actual generated subfields of the reals. The construction prescribes the precision and both generator coordinates along the chain.

### V1.23 Separate support tests for each prime index

**Plain statement:** Let $F=dt^2$ with $W_d=\prod_{p\mid d}p^{v_p(F)}$. If the Brown unit is a $q$-th power in the totally positive group of $\mathbb Z[\sqrt d]$ for prime $q$, then $W_d^2<4F$ at $q=2$ and $W_d^q<Fq^{qv_q(F)\mathbf1_{q\mid d}}$ otherwise.

**Proof idea:** Write the root as $x+y\sqrt d$ and put $A=dy^2=x^2-1$. Then $F=AV_q^2$ with $V_q\equiv qx^{q-1}\bmod A$. For odd $q$, every supported block except possibly at $q$ divides $A$, and positivity gives $F>A^q$. At two one has $F=4A(A+1)$ and $W_d\mid4A$, giving the strict bound. Compare V1.5 when $n\ge100$. To test a single enlargement under the primitivity premise of V1.20 it suffices to treat the prime divisors of the local index bound.

**Lean:** [`Brocard.Orders.support_bounds`](../lean/Brocard/V/SupportBounds.lean) The result applies to arbitrary positive factorizations from a Pell power. The odd case transfers the product with the exceptional block deleted.

### V1.24 Few support deletions preserve primitivity

**Plain statement:** Fix $0<\epsilon<1/2$. For all sufficiently large $n$, if $g^2\mid C$ and at most $n^{1/2-\epsilon}$ primes divide $C$ without dividing $C/g^2$, every Brown unit generates in $\mathbb Z[\sqrt{C/g^2}]$. This includes every integral factorial row past $k$.

**Proof idea:** This is implicit in V1.8. Keep the blocks of the squarefree kernel, and also a fixed band $n^a<p\le n^b$ with $\max(1/3,1/2-\epsilon)<a<b<1/2$ and both Legendre quotients odd. The latter blocks have positive limiting logarithmic mass and miss the kernel. Each deletion there costs $O(n^{1-a}\log n)$, so the lost mass is negligible. Apply the support criterion V1.5. At any extra integral row $j$ the binary valuation gives $j-k=O(\log n)$, hence at most $O((\log n)^2)$ possible deletions.

### V1.25 Complete divisibility census through sixty

**Plain statement:** For $4\le n\le60$ the flat chains have $(n,b/L)=(4,1),(5,1),(7,1),(11,39)$ and no others.

**Computation:** Compare modular continued fractions directly at $C$ with full-integer calculations after removing the square factor and transferring by its first scalar return. Use coordinate enumeration as a control where the radicands agree. The two cases 53 and 60 left open by the earlier cap have $v_2(b)=2,1$ against $v_2(L)=23,26$. The comparison concerns divisibility and the listed excesses. The direct modular calculation does not reconstruct every large integer.

### V1.26 Composite returns and modified factorial chains in finite controls

**Plain statement:** All 1548 tested conductor returns and 141 precision rows agree. The actual first returns at $(n,p)=(16,3),(26,5)$ have depths 3 and 1 against targets 3 and 3.

**Computation:** Compare prime-power ranks, recurrence and the generator in the changed order. For the altered chains compare continued fractions and complete coordinate enumeration. At sixteen the necessary depth holds without the required coefficient. At twenty-six the depth is insufficient. Verify the 85 local lifts with binary powering and linear recurrence, keeping roughness separate from the chosen precision in the 20 mixed controls.

### V1.27 Which controlled enlargements the support test decides

**Plain statement:** For the 834 pairs with $4\le n\le500$, $p$ odd and $p^2\parallel C$, the index bound is one in 57 cases and V1.23 removes all permitted prime factors in 773 further cases. Only $(26,5),(113,3),(240,5),(241,5)$ remain under this test.

**Computation:** Use divisibility versus carries to enumerate the pairs, Euler symbols versus residue enumeration for the local bound and products versus gcd saturation for the support. The coarser all-prime inequality passes in 826 cases. These are necessary tests under the Brown and top-order primitivity premises. At sixteen the actual index is two even though the corresponding Brown configuration fails.
