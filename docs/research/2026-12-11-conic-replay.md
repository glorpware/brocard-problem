# Does the second conic level remove possible assignments?

**Finite evidence.** Run `.venv/bin/python -O -I scripts/modular/conic_affine.py`. This tests §7 of [the conic argument](2026-12-11-conic-tower.md) throughout $4\le n\le736$. There are no further inputs to this test for $737\le n\le8192$ by [B5.18](2026-12-11-order-replay.md). Here $u$ denotes a proposed 2-adic valuation of the exponent of the maximal-order positive unit. At $u=0$ we retain only $d\mid D$, while $u=1$ allows the extra ramified 2. In both tests $d=1$ is omitted. No size thresholds from B5.20 are used to prune either starting list.

| $u$ | Initial $(n,d)$ | Passing $(n,d)$ | Indices still represented | Last | Passing $(n,d,\text{pattern})$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 43 | 24 | 20 | 123 | 27 |
| 1 | 195 | 103 | 93 | 474 | 109 |

A pattern is a **joint** choice at the primes with $r_p=u+2$. Encode it by the product of those with the negative sign. Each passing vector has one or two such patterns in this range. At the known solutions, $(4,0,3),(5,0,6),(7,1,14)$ all retain pattern 1, the empty product. The nonsolution $(19,0,55)$ also retains pattern 1. This test answers a different question from the direct residue reconstruction that rejects it in B5.23. None of the counts implies eventual full rank or even a change in the asymptotic density of surviving vectors.

## How to verify the conic points

For a fixed $d$ take $g=\gcd(d,D)$, $b=D/g$, $a=d/g$. The search in [conic_points.py](../../scripts/modular/conic_points.py) looks for an integral point of

$$
gX^2-bY^2-aZ^2=0
$$

by first enforcing this congruence modulo $2gba$. It chooses a linear condition at each odd prime of $gb$ by a modular square root. At two, when all coefficients are odd require $X+Y+Z$ even. For example when $g$ is even require $Y\equiv Z$ and $X\equiv((a+b)/2)Z$ modulo two, giving divisibility by four. The other cases are permutations with the indicated coefficient signs. The code shortens a basis using the positive diagonal weights $(g,b,a)$, then tries a finite box of combinations. **No completeness assertion about this search is needed.** Failure to find a point interrupts the computation. Every actual certificate is checked by exact equality $x^2-Dy^2=dz^2$ for the triple $(x,y,z)=(gX,Y,Z)$ after sign choices.

We replace a point with denominator divisible by a tested odd prime using the triple

$$
\big((c^2+d)x-2cdz,\ (c^2-d)y,\ (c^2+d)z-2cx\big),
$$

where $c$ is the product of the other odd primes through $n$ not dividing $z$. This scales $x^2-dz^2$ by $(c^2-d)^2$. After dividing out common factors and choosing signs, the code checks positivity, norm and the required unit conditions again. The second method changes the point using a norm-one factor $(c+\sqrt D)/(c-\sqrt D)$, with $c$ the primorial through $n$. The integer triples are certificates as inputs to the two tests. The point finder is shared and the sign systems do not rely on its search bound.

## How the two calculations differ

For $\beta=(x+y\sqrt D)/z$ let $z_0$ be its denominator in the maximal order. The first implementation in [conic_affine.py](../../scripts/modular/conic_affine.py) uses parity of the primitive coordinates to find $z_0$. It computes the fourth-order character by powering $\beta/\bar\beta$ in the quadratic algebra, appends the affine constants to the row system of (3) and (8) and eliminates by highest pivot. At $p\mid D$ the denominator $z_0$ is a unit, since the norm has order 0 or 1 there. The second calculation uses a greatest common divisor in an integral basis for $z_0$, Euler powers on the norms, and column dependencies for the ramified system before testing candidates individually at the unramified primes. It uses a different representative, with its own denominators and affine constants.

For the second calculation take $p\nmid z$ and choose a residue $v$ with $v^2=d$ at a tested unramified prime $p$. Write $h=\beta/v$ in the residue algebra. Then $h\bar h=1$ and $h^2=\beta/\bar\beta$. For $M_p=p-(D/p)$ divisible by four,

$$
L_p=h^{M_p/2}=
 \left(\frac{2+2x/(zv)}p\right)
$$

when the numerator is nonzero modulo $p$. Indeed $h=(1+h)/(1+\bar h)$ and the displayed numerator is the norm of $1+h$, giving this character by B5.12. A vanishing numerator means $h=-1$ by its characteristic polynomial and the absence of nilpotents. Use $+1$ then since $4\mid M_p$. Either sign of $v$ works. The code cross-checks the individual signs on both points, then compares the full pattern sets and checks the number of possible patterns from the dimension formula.

## Two useful failures of uniqueness

At $n=22$ the same vector 42 gives the two possible patterns $1,11$. This vector is the actual distinguished one in the field. In fact $D=176358=420^2-42$, $\eta=8399+20\sqrt D$, $\alpha=420+\sqrt D$ and $N\alpha=42$. For $1\le y<20$ the number $Dy^2+1$ lies strictly between $(420y-1)^2$ and $(420y)^2$, so the unit is minimal. The two unramified primes are 5 and 11. At 11 one has $r_{11}=2$, $\eta^3=-1$ in the residue algebra and $(442/11)=-1$. The choices $b=1$ and $442=2\cdot13\cdot17$ meet the ramified equations. The latter is witnessed by $(8840+21\sqrt D)/29$ of norm 442. Thus a depth-two candidate can be spurious even if the initial ramified relation is correct.

In the separate control $D=33$, $\beta=(9+\sqrt{33})/4$ has norm 3 and **denominator 2** in the maximal order. At 37, with $\sqrt{33}=12$ in the first factor, $r_{37}=2$ and $L_{37}=(-7)^9=-1$. The ramified rows for $2b$ give $b=11,33$, with $(2b/37)=-1$ in both cases. This gives the positive sign, as one also sees from $\eta=23+4\sqrt{33}$ reducing to $-3$ of odd order. Using 4 as denominator would change the prediction. The automated controls also check $D=2,p=73$ and deliberate bad rational points.
