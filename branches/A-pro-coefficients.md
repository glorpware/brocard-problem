# The two coefficients in the maximal order

**Precise statements and proofs.** [PRO-02](../docs/research/2026-12-12-pro-02-fundamental-unit.md)
studies a single factorial. The controls change the field and the
multiplier. See also [the binomial chain](../docs/research/2026-12-12-pro-03-binomial-pell.md)
and [the period and support bounds](../docs/research/2026-12-12-period-and-support.md).

Write $F=n!=Ds^2$, $n\ge2$, $D$ squarefree. Let $\eta=(x+y\sqrt D)/2$
be the least totally positive unit above one in the maximal order.
At a solution take $m>0$ and $m+s\sqrt D=\eta^h$.
Integral coordinates mean membership in $\mathbb Z[\sqrt D]$, also when
this is a proper suborder. In the control constructions $M$ is an
arbitrary positive integer with no prime factor exceeding the fixed $n$.
All the controls lose exact factorial support.

### A6.99 Exact coefficient identities and norm sign

**Plain statement:** The identities $y=2s$ and $xy=2s$ are equivalent to a Brown solution with $h=1$ and $h=2$, respectively. At any solution, $2\mid h$ exactly when $(m+1)/2$ is square. The field has a unit of norm $-1$ precisely at $n=2,6$.

**Proof idea:** The norm equation is $x^2-Dy^2=4$. Either identity forces both coordinates even, and either $\eta$ or its square gives the required coefficient. The parity argument applies to any square root, and in the converse direction $(m+1)/2=u^2$ gives $u^2-1=Dv^2$, $s=2uv$. For $n\ge7$, Erdős gives an odd prime $3\bmod4$ in $(n/2,n]$, ruling out norm $-1$ even with denominator two. At $3,4,5$ use 3 itself. At 2 and 6 use $1+\sqrt2$ and $(1+\sqrt5)/2$.

### A6.100 The exact dyadic scalar return, including odd trace

**Plain statement:** For $\eta=a+b\sqrt D$ in integral coordinates and $j\ge0$, let $k=\max(0,j-[D\equiv1\bmod4])$. The first positive power in the order of conductor $2^j$ has exponent $2^{\max(0,k-v_2(b))}$ for odd $a$, and for even $a$ it is 1 at $k=0$ and $2^{\max(1,k-v_2(a))}$ otherwise. For nonintegral coordinates the return at $j\ge1$ is $3\cdot2^{\max(0,j-1-v_2(B))}$ where $\eta^3=A+B\sqrt D$.

**Proof idea:** A power returns when its coefficient on the maximal integral basis is divisible by $2^j$. Odd powering preserves the second coordinate valuation, and doubling multiplies the second coordinate by twice the first. For even $a$ an odd power keeps the first valuation by the linear term in the trace polynomial. Half-integral coordinates require $D\equiv5\bmod8$. Modulo 2 the field has four elements, so one must first cube, obtaining $A$ odd and $B=y(x^2-1)/2$. This is a return to a scalar, which can be $-1$.

### A6.101 Complete odd blocks outside two and three

**Plain statement:** Let $W$ contain the complete $p$-blocks of $F$ with $p\ge5$ and $v_p(F)$ odd. Then $W\mid (x^2-4)h^2$ and $W^h\le (4h^2)^h F$ at a solution. Three fixed prime bands already force $h\le2$ eventually.

**Proof idea:** The Lucas quotient $U_h$ of the second coordinates gives $4F=(x^2-4)U_h^2$ and $F\ge((x^2-4)/4)^h$. At the indicated ramified primes, binomial expansion or Sanna gives $v_p(U_h)=v_p(h)$. At 3 the trace 8 gives $U_3=63$, so that extension fails. Apply Sander’s Theorem 3 in $(n^a,n^b]$ with $(a,b)=(.51,.99),(.34,.49),(.26,.33)$. Half the boxes in each band have odd parity, giving at least $(7/20-o(1))\log F$ in $\log W$. Since $h=O(\log F)$, this excludes $h\ge3$ eventually. Compare [A6.94](A-ray-blocks.md).

### A6.102 Classification at period at most two

**Plain statement:** If $\sqrt D$ has ordinary period at most two, $y=2s$ holds exactly at 4 and 5, and $xy=2s$ exactly at 7.

**Proof idea:** Write $D=u^2+r$ with $u=\lfloor\sqrt D\rfloor$. These periods require $r\mid2u$. The least integral-coordinate unit of norm one has coefficient $2u/r$, by direct comparison between successive squares. Either target makes the maximal generator integral, giving $F<4D^2$ or $F<64D^4$. Removing $\lfloor n/2\rfloor!^2$ bounds $D<n2^{n-1}$, so comparison at 14 and 57 and successive ratios exclude the respective tails. [P3](P-problem.md) handles the prefix, with the three fields checked directly.

### A6.103 When a small integral coefficient forces maximal primitivity

**Plain statement:** For squarefree $D>1$, if $a+b\sqrt D>1$ of norm one with positive integral coordinates fails to generate the totally positive units in the maximal order, then $D\le\max(b^2/4-1,2b-3)$. For $D>b^2/4+1$ it generates and the field has no unit of norm $-1$.

**Proof idea:** In a square the square root must have integral coordinates, since an odd trace would give a nonintegral first coordinate after squaring. Its coordinates $c,d$ then give $b=2cd$ and $D=(c^2-1)/d^2$. For an odd power at least three, $2b\ge y(x^2-1)\ge D+3$ by the Lucas recurrence. Both bounds are at most $b^2/4+1$. A negative-norm generator in the remaining case would give the square calculation with $c^2+1$ in the numerator. The example $3+2\sqrt2$ requires the strict inequality.

### A6.104 Period two with the exact coefficient or its doubled profile

**Plain statement:** For fixed $n\ge6$ infinitely many squarefree $Q>1$, prime to $F$ and $1\bmod M$, have $FQ+1=t^2$ with $t+s\sqrt{DQ}$ the least totally positive unit. The period is two and norm $-1$ is absent. For $n\ge8$ the same period and sign restriction occur with $FR+1=t^2$, $t+\sqrt{FR}$ the square of the generator and $R=Qa^2\equiv1\bmod M$ prime to $F$, where $Q$ is squarefree.

**Proof idea:** Use $g=K(B^2K+1)$ squarefree with $K>1$ and $a=2B^2K+1$. The period is $[BK;\overline{2B,2BK}]$ and $a+2B\sqrt g$ generates by the inequalities in §5.1 or A6.103. Take $B=s/2$ or $s/4$ respectively. Lift $g$ or $ga^2$ to $D$ modulo $\operatorname{lcm}(\operatorname{rad}(F)^2,DM)$ by a unit derivative. The two linear factors of $g$ are coprime. Sieving out squares leaves positive density in that progression and $g=DQ$. Only in the first family is the final second coefficient fixed at $s$.

### A6.105 Mixed assignments at arbitrary internal precision

**Plain statement:** For fixed $n\ge4$ and a choice of one local square root of $1+F$ at each $p\le n$, prescribe any finite precision at each prime. Infinitely many $Q>1$ squarefree, prime to $F$ and $1\bmod M$ have $FQ+1=t^2$ with those approximations, $t+s\sqrt{DQ}$ the least totally positive unit and no norm $-1$ unit.

**Proof idea:** Allocate $F/4=AB$ into coprime factors according to the given signs, using the residue modulo four at 2. Solve $Bv-Au=1$ in a linear family. The product $Q=uv$ has unit derivative at each prescribed prime since $Bv-Au=1$ and that prime divides $AB$. Lift to $Q\equiv1$ to the desired and a few extra dyadic digits, and sieve out square factors as in A6.104. The identity $t=2Au+1$ gives the indicated signs. Factor the difference of the two squares to obtain the precision, and apply A6.103 as $DQ$ grows. Compare [A6.90](A-ray-blocks.md).

### A6.106 Complete return comparison in the integer-coordinate cases

**Plain statement:** For squarefree $2\le D\le1000$ in residues 2 and 3 modulo 4 and exponents $j=0,\ldots,8$, all 3672 return indices agree.

**Computation:** Compute the generator by continued fractions and use the explicit dyadic law. Independently search by multiplication until the coefficient is actually divisible. The corrected search detects an artificially early prediction, for example predicting 1 for $3+2\sqrt2$ at depth 2. This table does not sample the index-three case. Appendix A separately checks the four small factorials by maximal-coordinate enumeration.

### A6.107 How often the odd-block certificate forces a small exponent

**Plain statement:** Among the 997 indices from 4 through 1000, the odd-block test forces $h\le2$ at 783. The simpler cubic certificate suffices at 775.

**Computation:** Bound the trace below by $\lceil\sqrt{D+4}\rceil$ for $D\equiv5\bmod8$ and $2\lceil\sqrt{D+1}\rceil$ otherwise. This gives an upper limit $H$ on the exponent, at most 9 in the range. Apply A6.101 to each exponent from 3 through $H$, or just test $W^3>64H^6 F$. The 214 indices left by the former test are undecided by this criterion alone.
