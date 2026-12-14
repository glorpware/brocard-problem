# Certifying the exact central factor

**Precise statements and proofs.** See [Checking selected blocks](../docs/research/2026-12-12-omission.md)
and [the definitions for B8.40–47](B-upper-omission.md). Write
$F=4AC^2$ with $A,C$ positive integers. Require the largest integer
$d\ge0$ with $Ad^4<C^2$ to be positive, odd and unitary in $C$.
Set $t=C/d=uv$ with $\gcd(u,v)=1$ and $v$ odd, $E=v_2(F)$,
$R=v^2$, $G=t^2-Ad^2-1$ and $T(d)=1-(d/(d+1))^4$.

The five rows, in order, use weak or strong precision at two for even
$t$, or no extra precision, a heavy-neighbor label or strong precision
for odd $t$ with $E\ge5$. Weak even precision means $2^{2v_2(t)}\mid G$.
Strong even precision requires $A$ odd and the first test of B8.43.
The odd label and strong precision use B8.43's second and third tests.
Each tested odd prime $p\mid u$ requires $p^{2v_p(t)}\mid Ad^2+1$.
For the sharpened bounds require $-A$ to be a **nonzero** square at
each skipped prime $p\mid v$. This holds for the full capacities of
B8.42. All sharpness examples vary $F$ outside the factorials.

### B8.48 First precision on all selected blocks suffices

**Plain statement:** Write $\delta=1,16,8,2^{E-1},2^{E+2}$ in row order. A false positive requires $G=wu^2$, $\delta\mid w$ and $0<w<R T(d)<4R/(d+2)$. In particular testing all selected blocks to first precision forces $F=4t^2(t^2-1)$.

**Proof idea:** By the strict endpoint inequality $G\ge0$. At the next integer $C^2\le A(d+1)^4$, so $(G+1)/t^2\le T(d)$. Clearing denominators bounds $T(d)$ by $4/(d+2)$. The checked prime powers give $u^2\mid G$. Odd fourth powers are one modulo sixteen, so B8.43 gives exactly the indicated extra powers of two. When $v=1$, $T(d)<1$ rules out a positive multiple.

**Lean:** [`Brocard.Upper.omission_defect`](../lean/Brocard/Modular/OmissionDefect.lean) The theorem uses cleared denominators. The strict comparison for the endpoint factor is `delta_bound`.

### B8.49 Exact endpoint bounds for a missed block

**Plain statement:** For the five rows a false positive necessarily has $d\le4R-3$, $d\le(R-29)/4$, $d\le(R-15)/2$, $d<4R/2^{E-1}-2$, $d<4R/2^{E+2}-2$, respectively, with the skipped-prime condition above. At $E=5$ the labelled row also has $d\le(R-29)/4$.

**Proof idea:** Apply B8.48 and oddness first. For the strong even row only $w=16$ needs sharpening. Then $R-4d=13,21$ are the only smaller possibilities. The equation $Ad^2=u^2(R-16)-1$ contradicts divisibility at three or five, or the Jacobi symbol of five modulo $d$. For $w=8$ exclude $R-2d=7,11$ at three and by the symbol of three modulo $d$. Larger multiples already give the claimed bounds.

**Lean:** [`Brocard.Upper.sharp_omission`](../lean/Brocard/Modular/SharpOmission.lean) The same file proves the skipped-prime hypothesis for full capacities.

### B8.50 Realizing false positives with full eligibility

**Plain statement:** Fix $w=\delta$ in a row and positive odd $v,d$ with $\gcd(v,15d)=1$. If $B=v^2-w>0$ is a unit square at all primes of $d$ and $T(d)>w/R$, infinitely many $u$ realize this false positive with $C=uvd$ the full capacity of its mode.

**Proof idea:** Take $A=(Bu^2-1)/d^2$. Lift roots at $d$ one digit farther to get $A=-1\bmod p$. At $v$ parameterize the conic for $1+wu^2$ a nonzero square, and at two choose $u$ of valuation two in even mode or prescribe $Bu^2$ modulo $2^{E+1}$ in odd mode. In the resulting progression remove square divisors at outside primes. At most two classes per $p^2$ disappear and $2\sum_{m\ge3}m^{-2}<1$ with rounding loss $o(1)$ in proportion. The odd part of $A$ is squarefree, and for large $u$ the endpoint is exactly $d$.

### B8.51 Three sharp additive constants

**Plain statement:** The first three bounds of B8.49 are attained by full capacities for unbounded skipped products $v$, as is the improved labelled bound when $E=5$.

**Proof idea:** Take $v=r^2+1$, $(13r^2-33)/4$ or $(7r^2-19)/4$ in the first three rows with the respective progressions of §§3 and 5. Take $d$ equal to the bound. A sum of two squares or the identities $4d=(v+2)^2-13r^2$, $2d=(v+2)^2-7r^2$ give the required unit squares. The lower bound $T(d)>4/(d+1)-6/(d+1)^2$ gives strictness in B8.50. The labelled case at five uses the second construction with the odd choice at two.

### B8.52 Sharp leading constants even for one prescribed skipped prime

**Plain statement:** For each prime $q\ge7$ and each row, keeping $E$ fixed where it occurs in the bound, there are full capacities with $v=q^e\to\infty$ and $d/v^2\to4/\delta$.

**Proof idea:** For $w=\delta$ put $D_0=q^2-w$, $a=|4q^2D_0-1|^j$. Choose $y$ in the fixed progression of §5 so $b=y^2-D_0$ satisfies $b/a\to w/4$ from above. For each $j$ choose large $e$ returning $q^e$ to $q$ modulo $ab$ and the prime-to-$q$ part of $y$. Then $d=a(v^2-w-y^2)/b$ is integral. At its primes $v^2-w$ is a unit square represented by $(2qD_0)^2$ or $y^2$. For sufficiently large $e$ one has $R T(d)>w$ and B8.50 applies.

### B8.53 Second precision on the largest half suffices

**Plain statement:** For a full capacity let $s$ multiply the odd prime powers tested to second precision within $u$. A false positive requires $\delta s^2<v^2T(d)$. Thus it suffices to test the largest $\lceil k/2\rceil$ of the $k$ odd prime-power blocks of $t$ to second precision, with weak dyadic precision for even $t$.

**Proof idea:** At $p^h\parallel t$ odd we have $v_p(F)=2h$ and $p\nmid A$. By $Ad^2+1+AC^2=t^4-(1+t^2)G$, B8.44's second test is precisely $p^{4h}\mid G$. Hence $\delta s^2\mid w$. With the stated ordering $s\ge v$ and $T(d)<1$ give the contradiction.

**Lean:** [`Brocard.Upper.second_precision`](../lean/Brocard/Modular/SecondPrecision.lean) `largest_half` gives the stated selection rule. `largest_fraction` proves the analogous rule for every precision level, described below.

**Extension to arbitrary precision.** Let $Y=t^2$, $D=Ad^2+1$,
$N=AC^2$. Thus $Y=D+G$ and $Y^2=Y+N+YG$. Put $b_0=0$ and
$b_{j+1}=b_j^2-N$. For each $j\ge0$ and every $M\mid Y^{j+1}$,
$$
            D\equiv b_j\pmod M \quad\Longleftrightarrow\quad M\mid G .
$$
Indeed $Y\mid b_j$ by induction. The identity
$$
 D-b_{j+1}=(D-b_j+G)(Y+b_j)-(Y+1)G
$$
propagates a representation $D-b_j=Y^{j+1}a+G(Yc-1)$ for integers
$a,c$, starting from $a=1,c=0$. The coefficient $Yc-1$ is coprime
to $M$, even if $G$ is positive.

At precision $r=j+1$, take $M=p^{2rv_p(t)}$ at each chosen odd
prime. With the same dyadic tests as in B8.48, choose the largest
$\lceil k/r\rceil$ of the $k$ odd prime powers. Their product $s$
satisfies $v\le s^{r-1}$ because each skipped block is at most
each chosen block and there are at most $(r-1)$ times as many
skipped blocks as chosen ones. A positive defect would require
$\delta s^{2(r-1)}<v^2T(d)$, which is impossible. The proof in
[SecondPrecision.lean](../lean/Brocard/Modular/SecondPrecision.lean)
uses only the candidate hypotheses of B8.48. This certifies the
equation for a given candidate. The existence of any further factorial
candidate remains open.

### B8.54 One of three need not suffice

**Plain statement:** There is a full nonfactorial even capacity with three odd selected prime powers for which testing only the largest twice fails to detect a positive defect, even with strong dyadic precision.

**Proof idea:** Use $t=C=2\cdot7\cdot67\cdot97$, $A=23\cdot61\cdot101\cdot103\cdot179$. One has $A<C^2<16A$ so $d=1$. The odd residues $3,15,1$ square to $-A$ at $7,67,97$, and $F/16\equiv3\bmod8$. Yet $G=64\cdot97^4$ passes both required tests.

**Lean:** [`Brocard.Upper.one_of_three`](../lean/Brocard/Modular/OneOfThree.lean) This verifies the full capacity, selected blocks, dyadic test and positive defect. It also proves that the example lies outside the factorials.
