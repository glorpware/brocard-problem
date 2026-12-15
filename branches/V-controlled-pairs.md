# Testing orders obtained by removing conductor factors

**Precise statements and proofs.** See [Controlled pairs](../docs/research/2026-12-12-controlled-pairs.md)
and [V1.16–27](V-binomial-returns.md). Take $n\ge4$, $k=\lfloor n/2\rfloor$,
$L=k!$, $F=n!=Ds^2$, $C=F/L^2=Df^2$ with $D$ squarefree. Write
$E_d$ for the totally positive unit group in $\mathbb Z[\sqrt d]$.
At a solution put $U=m+s\sqrt D=\eta^H$ for the generator $\eta>1$
of $E_D$. This $H$ uses the integer-coordinate order and may differ
from the maximal-order exponent $h$. Here $\rho$ is the scalar return
for $\eta$. For $g\mid f$ set $d_g=C/g^2$ and $R(g)=[E_{d_g}:E_C]$.

Write $e_p=v_p(F)$, $W_d=\prod_{p\mid d}p^{e_p}$ and
$\Phi(x)=4x^2(x^2-1)$. For even $d$ with $F/d$ an integer square,
$K(d)$ is the product $V$ of [B8.42](B-upper-omission.md) restricted
to primes missing from $d$. A controlled pair has $p$ odd and
$p^2\parallel C$, with $d=C/p^2$ and $M_p=(p-(d/p))/2$.
For V1.42–43 see also [Period and support, §3](../docs/research/2026-12-12-period-and-support.md).

### V1.33 An elementary exponent bound at every index

**Plain statement:** At a solution, for every prime $q$ and $a\ge1$ with $q^a\mid H$ one has $2aq\le n$. In particular $H\mid L$.

**Proof idea:** For odd $q\mid H$ the last coefficient multiplier $T_q$ has an odd prime divisor $\ell$ with $\ell^2\mid F$. It either equals $q$ or gives an element of order $q$ in the norm-one group modulo scalars at $\ell$, so $q\le\ell$. For $a\ge2$ compare $(7/2)^{q^a}$ with $2\sqrt{F+1}$ using $\eta\ge2+\sqrt3$. The starting values in §1 and four direct integer checks give the bound by induction. Finally $v_q(H)\le\lfloor k/q\rfloor\le v_q(k!)$.

**Lean:** [`Brocard.Orders.exponent_divisibility`](../lean/Brocard/V/ExponentDivisibility.lean) The formal proof obtains the stronger prime-power inequality directly from the last multiplier, then deduces both assertions.

### V1.34 The radical of the remaining conductor suffices

**Plain statement:** At a solution $\rho(u)=\rho(\operatorname{rad}u)$ for every $u\mid f$, and $R(g)=\rho(f)/\rho(f/g)$. Partial reduction of a positive conductor exponent leaves the generated group unchanged.

**Proof idea:** For $p\mid s$ set $r_p=\rho(p)$ and let $z_p$ be its coefficient depth. V1.17 gives $z_p=v_p(s)-v_p(H)+v_p(r_p)\ge v_p(f)+v_p(r_p)$. Thus the first return already returns to the full required depth in $f$. Intersect the scalar subgroups to get the radical formula. Group containment gives the quotient.

**Lean:** [`Brocard.Orders.conductor_radical`](../lean/Brocard/V/ConductorRadical.lean) The prime-depth estimate needs only divisibility of the final coefficient by the conductor times the exponent. The factorial hypothesis supplies this divisibility.

### V1.35 Exactly when support-preserving removal changes the unit group

**Plain statement:** Suppose $U$ is a Brown unit and every prime of $C$ divides $d_g$. Then $R(g)=1$ except when $3\mid\gcd(f,D)$, $3\nmid f/g$, $\rho(3)=3$ and $3\nmid\rho(f/g)$, in which case $R(g)=3$. Always $\gcd(R(g),R(h))=R(\gcd(g,h))$.

**Proof idea:** A prime removed from the conductor must remain ramified. At odd $p\ge5$ a nontrivial return would have rank $p$ and depth one, contrary to V1.34's depth inequality. At ramified two rank two would likewise have depth one. At three a cancellation can persist and the least common multiple changes exactly under the four clauses. The gcd identity follows from the return at the least common multiple without requiring a solution.

**Lean:** [`Brocard.Orders.preserve_support`](../lean/Brocard/V/PreserveSupport.lean) The four clauses are necessary and sufficient. The gcd law is proved separately for arbitrary positive conductors.

### V1.36 A relative-index test without top-order primitivity

**Plain statement:** For a controlled pair, $r=R(p)\mid M_p$. At a solution put $a=[E_C:\langle U\rangle]$. Ruling out $U$ as a $q$-th power in $E_d$ for every prime $q\mid M_p$ forces $r=1$ even when $a>1$. At $r>1$ the required depth in V1.20 is $1+v_p(L)-v_p(a)$.

**Proof idea:** The kernel of reduction modulo scalar signs in the larger order is exactly $E_C$. The exponent of $U$ in the larger order is $ar$, proving the first implication. When $r>1$ the larger generator has coefficient prime to $p$. At the first return, raising to $a$ increases the valuation by $v_p(a)$. The final coefficient is $pL$, proving the correction. The original L7 and L10 applications both took $a=1$.

**Lean:** [`Brocard.Orders.relative_criterion`](../lean/Brocard/V/RelativeCriterion.lean) The valuation correction is written additively to avoid truncated subtraction. The larger-order exponent is the product of the two indices.

### V1.37 Localizing the square test to one order

**Plain statement:** For even $d$ with $F/d$ an integer square, a square root of $U$ in $E_d$ forces $\Phi(K(d))\ge F$. For a controlled pair, $K(C/p^2)$ is $K(C)$ times $p^{e_p/2}$ when $M_p$ is even and is $K(C)$ otherwise.

**Proof idea:** For a root $x+y\sqrt d$, $x$ is odd and $x^2-1=dy^2$, $F=\Phi(x)$. Every prime of $x$ is absent from $d$, occurs to half its factorial valuation and sees $-d$ as a nonzero square. Hence $x\mid K(d)$. At $p$, $(-d/p)=1$ precisely when $p\equiv(d/p)\bmod4$. Finally $K(d)^2\le F/W_d$ so the strict test $\Phi(K(d))<F$ includes the older $W_d^2>4F$.

**Lean:** [`Brocard.Orders.local_capacity`](../lean/Brocard/V/LocalCapacity.lean) Includes the controlled-pair formula and the comparison with the global capacity.

### V1.38 Uniform primitivity test in all even radicands

**Plain statement:** Let $P$ multiply the odd-prime blocks of odd valuation, $Q$ the largest such block or one, $B=2^{e_2}P/Q$ and $V$ the global odd eligibility product. If $B^3>F$ and $\Phi(V)<F$, a Brown $U$ generates every $E_d$ with $d$ even and $F/d$ an integer square.

**Proof idea:** One has $K(d)\le V$ so V1.37 rules out squares. At an odd prime power step of prime degree $q$ from $x+y\sqrt d$, every block of $d$ other than the one at $q$ divides $A=dy^2$. Thus $A\ge B$ and the coefficient multiplier exceeds $A^{(q-1)/2}$, giving $F>A^q$. For at most $j$ deletions from the support of $C$, (11) gives the exact worst cases. For odd powers remove the $j$ largest optional blocks, then the greater of the next and $Q$. For squares remove the $j$ largest eligible ones.

**Lean:** [`Brocard.Orders.even_primitivity`](../lean/Brocard/V/EvenPrimitivity.lean) The proof also allows equality in the lower bound on the cube of the residual mass.

### V1.39 All four residual controlled pairs satisfy the square exclusion

**Plain statement:** In $4\le n\le500$ the order-specific test passes at all 428 even bounds among 834 pairs. This resolves the four residual implications for a hypothetical solution at $(26,5),(113,3),(240,5),(241,5)$.

**Computation:** One method computes $C,d$ by division and uses Euler powers. The other tracks stripped units and counts norm-one pairs against a table of squares. Both checked the exact blocks and prime tests. Each remaining bound is two. The bit lengths of $\Phi(K)$ versus $F$ are $62/89,277/613,625/1557,907/1565$. These certificates do not assert that the actual relative indices are one. At $(26,5)$ the index is two.

### V1.40 Simultaneous even-order certificates through ten thousand

**Plain statement:** Both inequalities of V1.38 hold at every $4\le n\le10\thinspace000$.

**Computation:** Compute all valuations directly with Legendre sums and independently update them by stripping each successive integer. Compare exact membership and products with direct and complementary inequalities. The nonfactorial square $17+12\sqrt2$ at $F=288$ tests equality and a cube at $6\cdot198^2$ tests the other obstruction. Neither control requires a Brown search.

### V1.41 A prime-power bound by the last coefficient multiplier

**Plain statement:** At a solution $q^a\mid H$ with prime $q$ and $a\ge1$ forces $4q^a-2\le n$. Thus $H\mid J=\operatorname{lcm}(1,\ldots,\lfloor(n+2)/4\rfloor)\mid L$, and $\rho(u)=\rho(\operatorname{rad}u)$ for every $u\mid s/J$.

**Proof idea:** Take $w=\eta^{H/q^a}$. The final multiplier in $U=(w^{q^{a-1}})^q$ has an odd prime divisor $\ell\ne q$. For $q\ge5$ its $q$-valuation is at most one, at three it splits into coprime factors $2x\pm1$ and at two with $a\ge2$ the intermediate first coordinate is odd. Then $w$ has exact order $q^a$ in the norm-one group modulo signs at $\ell$, so $2q^a-1\le\ell\le n/2$. For $q^a=2$, $v_2(F)\ge4$. Substitute $J$ in the proof of V1.34.

**Lean:** [`Brocard.Orders.exponent_lcm`](../lean/Brocard/V/ExponentLcm.lean) The stronger bound used in V1.33 also gives the lcm and the extended radical range.

### V1.42 The exceptional coefficient fibers at four

**Plain statement:** Use the bottom generator and odd exponent map of V1.31 at $n=4$ and a positive $4$-smooth $N$. It is bijective as there if $9\nmid N$. Otherwise the image consists of $0,1,-1\bmod9$ with oddness when $N$ is even, each target having three preimages.

**Proof idea:** Here $B_3=99$. The valuation of $B_i-B_j$ at three is zero for distinct residues of $i,j$ modulo three and gains one digit over $i-j$ for equal residues. At two it agrees exactly. For $9\mid N$ equality of outputs is equality of inputs modulo $\operatorname{lcm}(N,2)/3$. Exponents $3,1,-1$ give the three indicated residues and counting finishes.

**Lean:** [`Brocard.Orders.four_fibers`](../lean/Brocard/V/FourFibers.lean) characterizes the image and computes the size of each fiber at four.

### V1.43 The smallest ratio in the nested coefficient construction

**Plain statement:** For the bottom generator of V1.31 with $n\ge4$, $(B,F)=1$, take a positive $n$-smooth multiple $N$ of $F$. Put $\Delta=N$ except at $n=4$, $9\mid N$ when $\Delta=N/3$. For $B_a\equiv1\bmod N$ the larger $B_b\equiv1\bmod N$ divisible by $B_a$ have exactly the ratios $b/a\in1+\Delta\mathbb Z_{>0}$.

**Proof idea:** Reducing $B_{ka+r}$ modulo $B_a$ gives $A_a^kB_r$ with invertible $A_a$ and strictly smaller positive $B_r$ for $0<r<a$. Hence coefficient divisibility is equivalent to exponent divisibility. By A6.65, $a$ is prime to $N$. Apply the exact odd fibers to $b=ca$. Even the least ratio $1+\Delta$ works in the tower of V1.32 because for each proper quotient and $j/i_s\ge3$ one has $B_j/B_{i_s}\ge3(1+FB_{i_s}^2)>B_{i_s}L$.

**Lean:** [`Brocard.Orders.least_dilation_ratio`](../lean/Brocard/V/LeastDilationRatio.lean) proves minimality, including the exceptional factor of three for nine dividing the modulus at four.
