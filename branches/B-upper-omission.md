# Recovering the omitted factor in the upper-square case

**Precise statements and proofs.** See [PRO-04 §§2–8 and 11](../docs/research/2026-12-12-pro-04-square-neighbor.md),
[PRO-02 on eligibility](A-eligibility.md) and
[the comparison at Wilson offsets](B-wilson-quartics.md).
Take $F=n!$, $n\ge4$, $e_p=v_p(F)$, $E=e_2$,
$U_p=F/p^{e_p}$ and $\Phi(t)=4t^2(t^2-1)$.
A solution with $(m+1)/2=t^2$ is equivalent to $F=\Phi(t)$ for
an integer $t\ge2$. The alternative Pell formulation appears in
[A6.99](A-pro-coefficients.md). Here $D$ denotes the integer
omission bound of PRO-04, not the squarefree kernel.

Let $V$ be the odd part of the capacity in A9.38. In odd mode take
$C=V$. In even mode take $C=2^h V$ with $E=2+2h$ and the admissible
dyadic unit of B8.41. Put $A=F/(4C^2)$. In both modes this is a
positive integer. The central target is $t$ and $t-1,t+1$ remain
separately labelled throughout.

### B8.40 Three labels with a complete central half-block

**Plain statement:** At $F=\Phi(t)$ each odd block belongs entirely to $t-1$ or $t+1$, or its exponent is even and $p^{e_p/2}\parallel t$. Even $t$ requires $E=2+2v_2(t)$, and odd $t$ gives outer valuations $1,E-3$ in some order with $E\ge5$.

**Proof idea:** The middle factor is coprime to both outer factors. Their gcd divides two. Thus each odd prime occurs at exactly one label, with the exponent doubled in the middle. At odd $t$ one outer factor is divisible by four and the other exactly by two. Conversely the labelled products give a solution precisely when they are the three required consecutive integers.

**Lean:** [`Brocard.Upper.three_labels`](../lean/Brocard/Modular/UpperLabels.lean) proves the complete allocation and the two exact dyadic possibilities. The same module derives the quartic from an upper square.

### B8.41 All local branches and the limitation of free internal choices

**Plain statement:** At odd $p\mid F$ both outer roots lift uniquely. Exactly two central roots exist when $p$ is eligible and none otherwise. At 2 odd roots exist exactly when $E\ge5$. Even roots require and suffice to have $E=2+2h$, $h\ge1$, with $U_2\equiv3\bmod8$ at $h=1$ or $7\bmod8$ at $h>1$.

**Proof idea:** At odd primes the two outer derivatives are units. In the central case divide by the exact even prime power and lift two simple roots. At two the substitution $t=1+4u$ gives a simple equation after division by 32. For $t=2^h z$ first solve for $z^2$ and use the square-unit condition. CRT realizes any finite internal precision on admissible branches by infinitely many integers. In particular every factorial from eight permits all outer choices at odd primes with odd parity at two.

**Lean:** [`Brocard.Upper.local_roots`](../lean/Brocard/Modular/QuarticLocalRoots.lean) classifies the roots in the rings of p-adic integers. `odd_depths` gives the valuations. `arbitrary_truncations` and `unbounded_outer` prove the finite-precision limitation.

### B8.42 The omitted integer is a determined endpoint

**Plain statement:** Let $D=\max\lbrace z\ge0:Az^4<C^2,\ z\in\mathbb Z\rbrace$. In the stated capacity mode a solution exists exactly when $D\ge1$ is odd and $C^2=AD^4+D^2$. Then $d=C/t=D$ is a unitary divisor of $V$.

**Proof idea:** Whole half-blocks imply $t\mid C$ and the omitted blocks give $d$ prime to $t$. Substitution gives $C^2=Ad^4+d^2$ strictly between $Ad^4$ and $A(d+1)^4$. Conversely $D^2\mid C^2$ supplies $t=C/D$ with $t^2=AD^2+1$. The oddness preserves the dyadic mode. For example $F=1560000,C=100$ reconstructs odd $t=25$ from even $D=4$ despite the even input capacity.

**Lean:** [`Brocard.Upper.omitted_endpoint`](../lean/Brocard/Modular/OmittedEndpoint.lean) uses `endpoint_max` to identify the maximum over the entire unbounded set. `full_omission` gives the unitary divisor and `recover` supplies the converse.

### B8.43 Labelled and extended dyadic precision for the omitted integer

**Plain statement:** For even $t$ set $M=2^{2h}$. Then $D^2\equiv -V^2/(U_2-M)\bmod16M$. For odd $t$ put $H=2^{E-3}$. Then $D\equiv H\pm C\bmod2H$ and $D^2\equiv C^2-A\bmod2^{E+2}$.

**Proof idea:** At $t=2^hz$, the odd fourth power of $z$ is one modulo sixteen. Thus $U_2-M\equiv-z^2\bmod16M$ and $V=zD$. At odd $t$ the valuation $E-3$ is exact on one of $C-D,C+D$, giving the two labels. Since $v_2(A)=E-2$, reducing $AD^4=C^2-D^2$ gives the last congruence. At $F=2397600,C=45$ the labels allow one but the stronger condition excludes it.

**Lean:** [`Brocard.Upper.dyadic_precision`](../lean/Brocard/Modular/DyadicOmission.lean) writes the two signed substitutions as natural-number congruences and proves the required dyadic denominator is a unit.

### B8.44 Selection and recovery from one forced odd prime

**Plain statement:** For each odd selected $p\mid t$ one has $D^2\equiv-A^{-1}-C^2\bmod p^{2e_p}$. A block $p^{e_p/2}>D$ in $V$ forces selection, and the residue of $-A^{-1}\bmod p^{e_p}$ must already equal $D^2$ as an integer.

**Proof idea:** Set $X=D^2$ in $AX^2+X-C^2=0$. The unit root modulo $p$ has derivative $-1$ and lifts uniquely. Substitution of $-A^{-1}-C^2$ leaves $AC^4$, divisible by $p^{2e_p}$. The first precision follows by reduction. Unitary selection prevents partial omission of a block larger than $D$. For $F=11145600,C=45$ the first precision at three passes and the second fails.

**Higher precision.** Let $Y=t^2$ and $N=AC^2$. Then $Y^2-Y=N$ and $Y=1+AD^2$. The integer recurrence $b_0=0$, $b_{j+1}=b_j^2-N$ uses only the capacity data. For $j\ge0$ its errors satisfy

$$
Y-b_{j+1}=Y^{j+2}w_j,\qquad w_j\equiv2^j\pmod Y.
$$

Indeed $w_0=1$. Factoring the next difference of squares gives $w_{j+1}=w_j(2-Y^{j+1}w_j)$. At each odd $p\mid t$ the error therefore has **exact** valuation $(j+2)e_p$. Substituting $b_1=-AC^2$ gives the second precision above. The extra digits still require a reason why a prime belongs to the central factor.

**Lean:** [`Brocard.Upper.forced_omission`](../lean/Brocard/Modular/ForcedOmission.lean) also proves exact valuations for both congruences and for the error of an integer recurrence at every precision in `higher_precision`.

### B8.45 Two parity modes and the twelve capacity survivors

**Plain statement:** Through 10000 the odd capacity never suffices. Of the twelve even survivors only $(n,t)=(7,6)$ satisfies the equation. The dyadic size comparison alone eliminates the other eleven.

**Computation:** Check the same classification at each index by direct roots and by factored capacity with exterior witnesses. A separate digit-unit implementation tests the enhanced dyadic modulus. On the twelve indices the endpoint computation also finds six even omitted candidates and five odd nondivisors besides the genuine one. The two inputs 78 and 192 have no forced odd block. That final diagnosis is confined to the twelve survivors.

### B8.46 Exact support constants at the first cutoff

**Plain statement:** Taking the first 24 primes, 43 odd primes or 68 primes above three, the product of $p^{2/(p-1)}$ is less than 3678 in each case. Each next prime takes it above. The integer part of $10000!/(4\cdot3678^{10000})$ is 543.

**Computation:** Bracket roots by rational endpoints using integer powers. Compare independently with logarithm intervals from a geometric series after reduction to $[1,2)$. Include the next prime to check the direction of the inequalities. Compare the factorial function with an exact product tree.

### B8.47 Effective central support restriction

**Plain statement:** Other than $(7,6)$, a solution $n!=\Phi(t)$ with $n\ge4$ requires $\omega(t)\ge25$. Odd $t$ requires 44 distinct primes and $t$ coprime to six requires at least 69.

**Proof idea:** The valuation bound $4v_p(t)\le 2n/(p-1)$ gives $F<4t^4\le4\prod_{p\mid t}p^{2n/(p-1)}$. The weights $\log p/(p-1)$ decrease, so use the smallest allowed primes. The constants in B8.46 give a contradiction at and above 10000 by induction since every new multiplier exceeds 3678. B8.45 covers the rest.

**Check independent of the two experiments.** P4 and A6.9 give
$(7,6)$ as the only pair through $10^5$. The published range P2.1
gives the same through $10^9$. Above that, even the first 68 primes
give a product smaller than $2^{25}$. To check this by hand replace
them by the first 68 numbers in the larger list $2,3,5,7,11,13,\ldots$
comprising two, three and all integers $\ge5$ prime to six. Monotonicity
above allows this enlargement. In $2^{j-1}<p\le 2^j$ for $j=1,\ldots,8$
the counts are $1,1,2,2,6,10,22,24$. Bound each term
$2\log_2(p)/(p-1)$ by $2j/2^{j-1}$, giving total
$2+2+3+2+15/4+15/4+77/16+3<25$.
Integration of $\log x$ gives $n!>(n/e)^n>4\cdot 2^{25n}$ there.
This argument uses the published prefix and the support inequality
only. The certificates above retain the original smaller cutoff.
