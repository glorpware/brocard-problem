# Can three assignments share a full target?

The [three-word theorem](2026-12-11-unique-middle.md) leaves the question of attainment open. The following finite exclusion applies to all pairwise coprime integer blocks greater than one and every full target. It concerns a product $B$ of lost blocks in the extreme pair of a hypothetical triple. It does not impose a search cutoff on factorial indices.

## Result and command

From the repository root run

```sh
.venv/bin/python -O -I scripts/arithmetic/triple_search.py
```

For every $2\le B\le8192$ the two searches found exactly the same sets of candidate extreme pairs. There were 25,744 triples of parameters $(B,G,C)$ in total. The first method excluded 17,187 by rational reconstruction, 8,274 by a negative discriminant and 283 by a nonsquare positive discriminant. Independently the second method tested 24,046,228 middle assignments after normalizing constant columns. No triple survived. A positive discriminant test uses the product of numerator and denominator of a reduced fraction. It is a square exactly when both are squares. No square-root rounding is used.

## Exhausting the extreme data

Use [A4.18 and A4.24](2026-12-11-triple-restrictions.md). Refine each block into the full powers of its constituent primes with the same bits. This preserves the required equalities, since the coordinate is either $b$ or $-1/a$ at each constituent prime power. Thus exclusion on prime powers suffices. For fixed $B>1$ a triple requires

$$
G>4B,\quad C>B,\quad G<B^3,\quad
 G\mid1+CB^2,\quad B\mid1+CG^2
$$

with $B,G,C$ pairwise coprime. Both $h=(G-B)/C$ and $r=(B^3-h)/G$ are positive integers.

**First enumeration.** Put $d=(1+CB^2)/G$. Substitution gives $hd+r=B^2$ and $Bd-1=Cr$. Since $C>B$ we have $0<r<d$ and $2\le d<B^2$. Given $d$, take $(h,r)$ by Euclidean division of $B^2$ by $d$, then compute $C=(Bd-1)/r$ and $G=B+hC$ and check the conditions above.

Try all $2\le d<B$ directly. For $d\ge B$ we have $1\le h<B$. Modulo $B$ one has $dG\equiv1$, $C\equiv-d^2$ and $G\equiv-hd^2$, hence $hd^3\equiv-1$. Enumerate the units $z$ modulo $B$, compute the least positive $h\equiv-z^{-3}$, and test exactly the $d\equiv z$ with $d\ge B$ and $B^2/(h+1)<d<B^2/h$.

**Second enumeration.** Since $hB<G$ and $rG<B^3$, we have $hr<B^2$. Now use the unit $j=G\bmod B$. The changed-block congruences give $h\equiv-j^3$ and $r\equiv j^2\bmod B$. Also $r\equiv B^2\bmod h$ since $G\equiv B\bmod h$ and $\gcd(B,h)=1$.

- For $h<B$ take the least positive residue of $-j^3$ for $h$. Try $r\equiv j^2\bmod B$, $r\equiv B^2\bmod h$ with $0<r<B^2/h$.
- For $h\ge B$ we have $r<B$, so take the least positive residue of $j^2$ for $r$. Try $h\equiv-j^3\bmod B$, $h\equiv B^3\bmod r$ with $B\le h<B^2/r$.

The moduli in each step are coprime, including the case that one is 1. Recover $G,C$ by exact division and check the combined changed-block equation $BG\mid1+C(G-B)^2$. Thus the second search has no need for the auxiliary quotient $d$.

## Two different exclusions of the middle assignment

1. Use [the accelerated mediant algorithm](2026-12-11-unique-middle.md#recovering-the-only-possible-middle-ratios) at $A/B^2$, where $A$ is the least residue of $r^2/h$ modulo $B^2$. For the only possible reduced $k/D$ with $D^2<B$ and $A/B^2-1/B\le k/D<A/B^2$ take $s=AD-kB^2$. Test the quadratic with root sum $s/(DB)-1/N$ and product $B/G$, $N=GBC$. All candidates fail before any further check such as $D\mid C$ is needed.
2. Use the original unit tests directly. On prime powers in $C$ there are three choices. Both extreme bits may be 1 with middle 0 (product $U$), both 0 with middle 1 (product $V$), or all equal. Set all-equal columns to zero, since a simultaneous flip multiplies each coordinate by a unit independent of the word. Try every such partition. The endpoints are $b_1=BU$, $b_3=GU$, and the middle is $b_2=P Q V$, where $P,Q$ run through products of any of the prime powers in $B,G$ respectively. Restrict to $b_1<b_2<b_3$. Set $a_i=N/b_i$ and $t=b_1-a_1(a_1^{-2}\bmod b_1)$. This is $b_1$ modulo $a_1$ and $-1/a_1$ modulo $b_1$. Thus $b_i\equiv t\bmod a_i$ and $a_it\equiv-1\bmod b_i$ are exactly the two required tests. The program checks both endpoints and every ordered middle candidate.

The code stops on any disagreement, on an empty search or even on a rational-root candidate in the first method. [Tests](../../tests/test_triple_search.py) check unaccelerated quotients, exact Farey endpoints, nested pairs, invalid input and all three exclusion types.
