# Which factorial prime powers can lie on the same side of a solution?

At $n=12$, every modulus supported on primes through 24 admits a square root of $12!+1$. Yet a unit of $\mathbb Z[\sqrt{924}]$ forces $3^5$, $7$ and $11$ onto the **lower** member of any proposed pair $a(a+1)=12!/4$. Their product, $18{,}711$, is already too large. The calculation uses an auxiliary norm equation whose coefficient comes from the factorization of $12!$ alone.

At the tested primes every local choice of signs is possible. Among global Pell units of norm one with positive first coordinate and nonnegative second coordinate, at most two simultaneous sign patterns occur in the specified order. Even an assignment that occurs on a global unit can recur at arbitrarily large heights with the same exact valuations at every factorial prime. These statements are unconditional.

## How to read an assignment

Write $F=n!$, $N=F/4$ and $F=DY^2$, with $n\ge4$, $D$ squarefree and $Y>0$. A prime in $(n/2,n]$ occurs once, so $D>1$. A solution $m>0$ has $m=2a+1$ and $N=a(a+1)$. Write $b_p=p^{v_p(N)}$ for the **whole block** at $p$. Give it sign $+$ when it divides $a$ and $-$ when it divides $a+1$. The order of the two factors matters. [Consecutive factors, whole blocks and the Pell reduction](A-arithmetic.md)

Every assignment gives exactly one ordered coprime factorization $(u,v)$ of $N$. The Chinese remainder theorem (CRT) also gives exactly one residue $r\bmod N$ with $r=0\bmod u$ and $r=-1\bmod v$. Conversely $u=\gcd(r,N)$ and $v=N/u$. What still needs to be recovered is a positive representative with $r(r+1)=N$. Call $r(r+1)/N$ the height of a positive CRT root. All heights are positive integers and increase strictly with $r$. A solution exists exactly when the least positive root among all the classes has height one. Independent fair signs on the blocks give the random-split model its sample space of $2^{\omega(N)}$ equally likely assignments, where $\omega$ counts distinct primes. Counting its nearly balanced splits alone gives no estimate for the occurrence of an exact unit gap along the factorials. [Least-root criterion R3.1–R3.3](R-unit-shift-models.md) · [Random splits and the unit-gap scale I4.4, I4.9](I4-random-coprime-splits.md)

### R4.10 A single unit determines the two possible residues

**Plain statement:** Suppose $d$ is a positive nonsquare integer and $L\ge2$ divides $d$. For integral units $x+z\sqrt d$ of norm one with $x>0$ and $z\ge0$, at most two first-coordinate residues occur modulo $L$. If one such unit has $x=w\not\equiv1\bmod L$, the residues are exactly $1$ and $w$.

**Proof idea:** Multiplication sends the first coordinates $x,x'$ to $xx'+dzz'$, which reduces to $xx'$ modulo $L$. The norm equation gives $x^2\equiv1\bmod L$. The nonnegative powers of a single fundamental Pell unit exhaust these units, including the identity. Its even powers therefore give $1$ and its odd powers give the generator's residue. Any witness with a nonidentity residue recovers that residue without certifying a fundamental unit. Both residues also occur with strictly positive second coordinate by taking a witness and its square. [Pell generation in Mathlib, §Fundamental solutions](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Pell.html#Pell.IsFundamental.eq_pow_of_nonneg)

**Lean:** `Brocard.PellBlockSigns.scalar_alternatives` proves the arbitrary-witness statement. Its power lemma gives the two-residue bound. [Lean source](../lean/Brocard/Models/PellBlockSigns.lean)

### R4.11 From unit residues to full factorial blocks

**Plain statement:** Choose any nonempty set $S$ of primes dividing $N$. At most two assignments on $S$ can come from the positive norm-one Pell units of the order below, and a Brown solution must have one of them. One auxiliary unit with a nonidentity residue determines both assignments and can rule out a solution by the sizes of the forced blocks. All the local sign choices can be realized separately at the prescribed coefficient.

**Proof idea:** Use modulus $\ell_2=4$ and $\ell_p=p$ at odd $p$. Set

$$
L=\prod_{p\in S}\ell_p,\qquad
c=2^{\mathbf1_{2\in S}}\prod_{\substack{p\in S,\ p\text{ odd}\cr p\nmid D}}p,\qquad d=Dc^2.
$$

Then $L\mid d$ and $c\mid Y$. Indeed, an odd tested prime outside $D$ has positive even valuation in $F$, and $v_2(F)\ge3$ gives $2\mid Y$. A solution supplies the unit $m+(Y/c)\sqrt d$ in the integer order $\mathbb Z[c\sqrt D]$. At odd $p$, its residue $+1$ puts $p$ in $a$ and $-1$ puts $p$ in $a+1$. At 2, the residue modulo 4 distinguishes the same two choices. Coprimality then places the **whole block** $p^{v_p(N)}$ on that side, including the reduced exponent $v_2(n!)-2$ at 2. R4.10 applies to the single product modulus $L$, so the parity of the unit exponent is shared across all the tested primes.

All $2^{|S|}$ sign choices are possible **locally with the same prescribed second coordinate** $Y/c$. At every tested odd prime $p$, the roots $\pm1$ of $F+1$ modulo $p$ lift since the derivative is a unit. At 2, $F+1\equiv1\bmod8$ has a 2-adic square root and its negative has the other sign modulo 4. For each sign independently select a $p$-adic root $x_p$. Then $x_p+(Y/c)\sqrt d$ has norm one in the local order. A global unit would have to supply one common first coordinate. For $|S|\ge2$, at least $2^{|S|}-2$ of these local assignments cannot arise from any positive global norm-one unit in this order, even after freeing its second coordinate. [Local square roots B1.2](B-local-power-audit.md)

For either possible residue let $U$ be the product of its plus blocks and $V$ the product of its minus blocks, with an empty product equal to one. The assignment is impossible if

$$
U(U+1)>N \quad\text{or}\quad V(V-1)>N.
$$

Indeed $U\mid a$ and $V\mid a+1$. A solution needs at least one surviving assignment. Discarding both excludes the index. A witness congruent to $1$ alone leaves the other residue unknown. An arbitrary tuple of local norm-one units also lacks the common global exponent. This step uses first-coordinate signs. A6.37 uses scalar *orders* to bound an exponent, and A6.22 controls a square class under odd powers. [A6.37](A-pell-order-witnesses.md) · [A6.22](A-arithmetic.md#a622-odd-pell-powers-share-a-square-class) · [Existing factor-capacity bounds](R-factor-support.md)

If $S$ includes every prime, the all-plus assignment would put $N$ in $a$, which is too large. When a nonidentity witness exists, its two block products are the only remaining ordered factorization. It gives a solution **if and only if** $V=U+1$, since $UV=N$. In fact the two capacity inequalities then give $U+1\le V\le U+1$. For partial $S$, the products give lower bounds and there can be other blocks to allocate. Computing the unit of the full order $\mathbb Z[Y\sqrt D]$ with second coordinate one in the basis $1,Y\sqrt D$ would already decide the original square test. R4.11 permits a smaller coefficient $c$. Since $c\mid Y$, the auxiliary order $\mathbb Z[c\sqrt D]$ contains $\mathbb Z[Y\sqrt D]$ and admits witnesses with other second coordinates. The cost is finding a unit with an informative residue.

## Three tests on actual integers

**The solution at 7.** Here $N=1260=4\cdot9\cdot5\cdot7$, $D=35$ and $Y=12$. Taking all four primes gives $c=6$. The unit $(6+\sqrt{35})^2=71+12\sqrt{35}$ lies in that order. Its signs at $(2,3,5,7)$ are $(-,-,+,+)$. Thus $U=35$ and $V=36$, and $m=71$. Of the 16 CRT classes, the least positive root is 35, with quotient one. For comparison, $(20,63)$ is a coprime split of 1260 with its own CRT class. Its plus signs at 2 and 5 and minus signs at 3 and 7 differ from both global patterns. The two global sign patterns are attained by even and odd powers. The higher odd powers already illustrate the missing height.

**Local squareness at 12.** We have

$$
N=2^8\thinspace3^5\thinspace5^2\thinspace7\thinspace11=119{,}750{,}400,\qquad F=231\cdot1440^2.
$$

Take $S=\lbrace2,3,7,11\rbrace$, hence $c=2$ and $d=L=924$. Squaring $76+5\sqrt{231}$ gives $11{,}551+380\sqrt{924}$. Its first coordinate is $463\bmod924$, which is $3\bmod4$ and $1\bmod3,7,11$. Both possible global residues, $1$ and $463$, put $3^5\cdot7\cdot11=18{,}711$ in $a$. Already $18{,}711\cdot18{,}712=350{,}120{,}232>N$. The certificate uses coefficient 380, whereas a Brown unit would require 720.

For the different question of squareness of $F+1$ modulo prime powers, $F+1\equiv1\bmod8$ handles 2. At odd $p\le12$ the root 1 modulo $p$ lifts. At $17,19,23$ the roots $8,7,6$ lift. At 13, $F+1=13^2\cdot2{,}834{,}329$ and the remaining unit is $4\bmod13$, so it too has a 13-adic square root. CRT gives a square modulo **every** modulus supported through 24. A prime outside that set certifies nonsquareness by $F+1\equiv17\bmod29$ and $17^{14}\equiv-1\bmod29$. In the factor-allocation CRT, the least positive root among the 32 classes is $7{,}775{,}999$, with quotient $504{,}935$. These are two different congruence problems for the same factorial. [B1.2, B3.17–B3.18 and the refuted universal window B3.16](B-local-power-audit.md)

**Smooth neighbors at 8.** The pair $224=2^5\cdot7$ and $225=3^2\cdot5^2$ has exactly the required powers of 2 and 3. Its product is $5N$, with $N=10{,}080$. In fact 224 is the least positive root of $N\mid r(r+1)$. Its extra factor of 5 gives height five. For $D=70$, the auxiliary unit $251+15\sqrt{280}$ gives signs $(-,+,-)$ at $(2,5,7)$. The all-plus assignment would put $1120$ in the lower factor. The other would put $2^5\cdot7=224$ in the upper factor, which is also too large. At $n=9$ the kernel, these tested blocks and the unit are identical. The target is multiplied by nine, and the second assignment now passes both inequalities. Yet $602^2<9!+1<603^2$. Thus passing this capacity test has a concrete false positive. [Catalogue and factorizations T1.2](T-smooth-profiles.md)

### R4.12 Returning to the same residues at unbounded height

**Plain statement:** Fix a solution, its $a,m,N$, and any positive modulus $M$. Infinitely many $r>a$ satisfy $r\equiv a\bmod M$ and $r(r+1)=Nt^2$ with $t>1$ coprime to $N$. Each pair puts every factorial block on the original side with its exact original valuation.

**Proof idea:** Put $\alpha=m+\sqrt F$, of norm one. In the finite ring $(\mathbb Z/q)[X]/(X^2-F)$, with $q=2NM$, its reduction is a unit with inverse $m-X$. If its order is $h$, then $\alpha^{1+jh}=x_j+t_j\sqrt F$ has $(x_j,t_j)\equiv(m,1)\bmod q$. Both positive coordinates grow strictly with the exponent, by multiplication by $\alpha$. Thus $r=(x_j-1)/2$ is integral and congruent to $a$ modulo both $M$ and $N$. The norm gives $r(r+1)=Nt_j^2$ and $t_j\equiv1\bmod N$ preserves all internal valuations. Taking $j\ge1$ proves the assertion. [Earlier cofactor obstruction R2.4](R-unit-shift-models.md#r24-a-coprime-cofactor-always-exists)

**Lean:** `Brocard.PellReturns.valuation_returns` starts with any $a(a+1)=Nt_0^2$ with $t_0$ coprime to $N$. For every height bound it produces a larger pair and proves equality of the prime exponents on each side for every prime dividing $N$. Taking $t_0=1$ gives the solution case. The proof realizes multiplication by the seed unit as a permutation of coordinate pairs modulo $2NM$. The companion `ten_counterexample` verifies the seed at 10 and proves that its factorial successor is nonsquare. [Lean source](../lean/Brocard/Models/PellCongruenceReturns.lean)

Here $M$ is fixed **before** choosing the infinitely many pairs. The result gives no single larger $r$ congruent to $a$ for every $M$. At $n=7$ alone this construction supplies arbitrarily high pairs that pass any prescribed finite congruence precision, even with exact internal valuations and the same quadratic field.

The converse fails even for factorials. At $n=10$, take $N=907{,}200$ and

$$
r=4{,}096{,}575=3^4 5^2 7\cdot17^2,\qquad
r+1=4{,}096{,}576=2^6 11^2 23^2.
$$

Thus $r(r+1)=N\cdot4301^2$ with $4301=11\cdot17\cdot23$ coprime to $N$. The unit is $(8+3\sqrt7)^6=8{,}193{,}151+4301\sqrt{10!}$. For each fixed $M$, powers returning to this unit modulo $2NM$ reproduce its block assignment and its exact internal valuations at unbounded heights. Nevertheless $1904^2<10!+1<1905^2$. An entire such family of neighboring pairs can therefore exist at a nonsolution.

### R4.13 A bounded test with the target coefficient omitted

For each $4\le n\le50$, take $S=\lbrace2\rbrace\cup\lbrace p\text{ odd}:p\mid D\rbrace$, hence $d=4D$. Accept an auxiliary witness only for $1\le z\le1000$, $2z\ne Y$, and a first coordinate different from $1\bmod L$. There are witnesses at 17 of the 47 indices. Both assignment sizes rule out exactly **8, 12 and 22** within this experiment. At 15 and 23 a witness exists and its second assignment fits, although B3.18 supplies outside-prime exclusions for both.

One implementation gets the blocks by Legendre's formula, scans coefficients and compares products. The other factors $N$ by division, finds the fundamental unit by continued fractions, generates its powers, and assigns blocks by gcd before comparing each side with the largest $r$ satisfying $r(r+1)\le N$. They compare every witness, both block products and both methods' final verdict at each index, including empty lists. The cap measures the availability of small auxiliary units. An empty list supplies no exclusion. [Reproduction script](../scripts/arithmetic/pell_block_signs.py) · [Worked-example checks](../tests/test_pell_block_signs.py)

```sh
PYTHONPATH=src python3 scripts/arithmetic/pell_block_signs.py
```

## Precise connections to outside primes and elliptic conductors

| Representation | Forward and reverse information |
| --- | --- |
| Pell equation in the squarefree field | A solution gives $m+Y\sqrt D$. Recovering a solution from an arbitrary integral norm-one unit requires its second coordinate to be exactly $Y$. Even the existence of infinitely many units holds for every $D>1$ here. The selected order above recovers some block assignments before that equality is known. [A6.1 and A6.5](A-arithmetic.md) |
| Outside-prime witnesses | A nonsquare residue of $F+1$ modulo any prime power excludes an integer square. Failure to find one in a prescribed range is compatible with a nonsquare, as at 12. With unlimited prime-power moduli the converse follows by factoring the successor. A positive nonsquare has a prime $q$ of odd valuation $e$, and fails modulo $q^{e+1}$. Such $q$ exceeds $n$ since $\gcd(F,F+1)=1$. This gives no independent bound on witness size. [B3.16–18](B-local-power-audit.md) |
| Elliptic conductor | For $n\ge8$, write $F+1=s b^2$ with $s$ squarefree. E3.1 gives the minimum rational elliptic conductor at $j=256(N+1)^3/N^2$ as $P_n s^2$, with $P_n=\prod_{p\le n}p$. This minimum is attained and divides the conductor of every rational curve in the fiber. Thus existence in this specific fiber of a curve with good reduction outside the factorial primes is equivalent to a solution. Numerically obtaining $s$ by factoring $F+1$ already answers squareness. The conductor formula at a solution gives $P_n$ for every permitted split and specifies no orientation by itself. [E3.1–E3.3, hypotheses and proof](E-factorial-conductors.md) |

At $n=12$, the conductor formula gives $2310\cdot2{,}834{,}329^2$. The prime 29 certifies nonsquareness by a nonzero residue and is a prime of good reduction for the minimum-conductor curve. A prime dividing the squarefree part of $12!+1$ instead contributes to its conductor and certifies nonsquareness by odd valuation. [Conductor model and the worked value at 12](E-factorial-conductors.md)

## One index, an unbounded sequence, or an effective list

- **One further solution** at a particular $n$ refutes the three-pair conjecture. It gives an adjacent split, a prescribed Pell coefficient, and, for $n\ge8$, the elliptic conductor equality. Each of these exact conditions recovers a solution at the same $n$. The partial sign and capacity conditions have only the forward implication. One index also gives the infinitely many square dilations in R4.12, all at that same index. If the three-pair conjecture holds, every rational curve with the specified $j_n$ at every $n\ge8$ must have bad reduction at a prime above $n$. Conversely that assertion, together with the verified indices below 8, would prove the conjecture. [Minimum-conductor equivalence E3.1](E-factorial-conductors.md)
- **Infinitely many distinct solution indices** would contradict ordinary integer abc by the contrapositive of E1.1. A fourth solution is compatible with its finiteness conclusion. No reverse implication from failure of abc to infinitely many solutions is known. Infinitely many solutions of $x^2-Ft^2=1$ for a fixed $F$ concern a different quantifier. [E1.1 and its explicit Lean hypothesis](E-geometry.md#e11-brocard-finiteness-under-abc)
- **An effective upper bound** $B$ plus an exact check up to $B$ gives a complete list, which in turn supplies a bound by its largest index. Finiteness from ordinary abc supplies no numerical $B$ here. The separate explicit hypothesis E1.43 gives a conditional bound via E1.22. A bound beyond the verified range still leaves a finite interval to settle. A complete list would also classify the above minimal-conductor fibers with $s=1$ at $n\ge8$, by E3.1 in both directions. [E1.22–E1.23 and E1.43](E-conditional-abc.md)

**Follow-up.** At every sufficiently large nonsolution, some subset of block product at most $N^{3/4}$ forces both assignments to overflow. The construction selects one member of each pair $4^k-1,4^k$ for $k\ge10$ and admits a polynomial-length power-product certificate. The remaining question is whether the unit's two integer coordinates themselves have polynomial bit length on an explicit infinite family. [Partial certificates, infinite families and the regulator question](R-pell-block-families.md)

**Evidence.** The starting registry at `fbbc55d` and the separate local coherence repair `e785822` agree on the mathematical statuses of all 1,197 pre-existing claims. The repair reconciles 26 Lean build flags. For example B3.20 is a built auxiliary lemma there and its mathematical record remains `heuristic`. B3.18 is `derived`, B3.16 is `refuted`, and T1.2 is `computed` in both. G10, G13 and G21 record the obstacles from arbitrary roots, Pell dilations and excess cofactors. None of the four concurrent exclusion branches is needed here. A fresh AI referee reviewed R4.10–R4.13 and supplied the counterexample at 10. Lean 4.24.0 checked R4.10 and R4.12, including the counterexample at 10. The full project axiom audit passed. R4.11 has a refereed written proof, and R4.13 has two exact computations. [Project AI disclosure](../README.md#ai-disclosure) · [Discussion and attachment audit](../docs/research/discussion-evidence-2026-12-10.md) · [Integrated proof and computation record](../docs/research/branch-integration-2026-12-10.md) · [Claims index](../INDEX.md)
