# N4 continuation — dyadic block depth and gcd-adaptive gap certificates

This continuation returns from the logarithmic joint law to the absolute gap.
All statements here are unconditional, without using abc. The arithmetic
arguments are written proofs pending an independent hostile referee; the
finite computations are recorded separately as computed. No claim of
novelty or of a global resolution of Brocard is made.

## N4.19 Primitive gap and signed dyadic depth

Put $F=n!$, $H=F/4$, $e=v_2(H)$, for $n\ge4$. An odd unitary divisor of
$H$ is a product of a subset of the complete blocks $p^{v_p(F)}$ for odd
primes $p\le n$. Let $\mathcal U_n$ be the set of these products,
including the empty product $1$. Define

$$
d_n=\max_{D\in\mathcal U_n,\ D>1}\max\lbrace v_2(D-1),v_2(D+1)\rbrace.
$$

This maximum exists, since the set is finite and contains the block at 3.
If $d_n<e$, the Brocard equation has no solution at $n$.

Proof. For any positive primitive representation $m^2-t^2=F$,
$\gcd(m,t)=1$, the coordinates are odd because $8\mid F$. Their
half-sum and half-difference are positive integers with product $H$,
are coprime, and have opposite parity. Call the even one $E$, the odd
one $D$. All the power $2^e$ divides $E$ and $D\in\mathcal U_n$.
Therefore $D\equiv\pm t\pmod {2^e}$. If $t=1$, then $D>1$: otherwise
$E=H$ and $H-1\ge5$. Thus $d_n\ge e$ is necessary. The converse is
not asserted: a congruence does not impose the size of the complement.

Equivalently, if $d_n<e$, the least exponent $k$ such that *every
nonempty* odd-block product is different from both signs of 1
modulo $2^k$ is $k=d_n+1$. This is a changing-modulus, restricted
factor-partition test, not a square-residue test on $F+1$ alone.
For example at $n=8$, $H=10080$, $e=5$, $D=3^2\cdot7=63$ is
a nonempty product congruent to $-1$ modulo 32; its complement
is 160 and its actual gap is 97, not 1. The empty product is
always a congruence hit and must be excluded from this criterion.

## N4.20 Two exact meet-in-the-middle depth algorithms

For any cap $c$ with $1\le c\le e$, the capped statistic is
$\min(d_n,c)$. When $c\le2$ all odd integers are congruent to a sign
of 1 modulo $2^c$, so it equals $c$. When $c\ge3$, each odd integer
$x$ has a unique sign normalization $N(x)\equiv1\pmod4$, where
$N(x)=x$ or $-x$. Normalization is multiplicative. For $k\ge2$,
$x\equiv\pm1\pmod{2^k}$ if and only if $N(x)\equiv1\pmod{2^k}$.
There are two different exact ways to search all nonempty subsets
without enumerating all of them at once.

**A. Modular products and reversed-bit prefixes.** Partition the
normalized blocks into balanced halves. List all products of the
left half, and all inverse products of the right half, in
$(\mathbb Z/2^c\mathbb Z)^\times$. A left product $L$ and a right
inverse product $R$ have matching low $k$ bits precisely when the
corresponding complete subset product is 1 modulo $2^k$. Remove
the empty left product from the comparison and handle the
empty-left/nonempty-right case separately. Reverse the bits of
both lists and sort. The maximal common high-bit prefix of a
pair with different list labels occurs for consecutive differently
labelled entries in the sorted merge: all words with a given
prefix form a contiguous interval, and if that interval contains
both labels, it contains an adjacent label transition. Duplicates
are retained, and equality gives full prefix length. This argument
computes the capped maximum, not just a lower bound. The implementation
uses 64-bit unsigned wraparound, takes $c=\min(e,64)$, and clips each
prefix length to $c$. An odd modular inverse is obtained by six
Newton steps $y\gets y(2-xy)$ from $y=1$; the number of correct low
bits doubles at each step.

**B. Discrete-log subset sums.** The identity
$v_2(5^{2^i}-1)=i+2$ follows by induction: the base case is $5-1=4$,
and $5^{2^i}+1$ has valuation 1. Hence 5 has exact order
$2^{c-2}$ modulo $2^c$, so its powers exhaust the $2^{c-2}$ residues
that are 1 modulo 4. Each normalized block has a unique exponent
modulo $2^{c-2}$. Lift its bits successively: multiplying the current
approximation by $5^{2^i}$ changes exactly bit $i+2$ at the next
precision. The program checks the final modular exponentiation.
The product congruence at depth $k\ge2$ now becomes an additive
subset sum of these exponents equal to zero modulo $2^{k-2}$.
Partition the blocks differently (interleaved halves), list the
two sets of sums, and use complementary-residue membership to
decide the existence of a nonempty zero-sum subset. Existence is
monotone as precision decreases, so binary search finds the last
successful depth. The empty-empty combination is again excluded.
Factorial exponents are obtained in this method by incremental
trial factorization, rather than the prime sieve and Legendre sums
of method A; their agreement is checked.

For $r=\pi(n)-1$ odd blocks, both methods keep at most on the
order of $2^{\lceil r/2\rceil}$ subset records. For fixed word size
the sorted-product method takes $O(r2^{\lceil r/2\rceil})$ time;
the additive method uses hash-set membership at logarithmically
many precision levels (expected membership cost, not a worst-case
hashing guarantee). This remains an exponential search in the
number of primes. There is no general polynomial-time claim.

If the capped depth is strictly below the cap, the full integer
$d_n$ has been determined. If it equals the cap and $c<e$, the
result is inconclusive at the full modulus, not a full-modulus hit.

## N4.21 Finite signed-depth experiment

The two methods agree for every $4\le n\le180$ (177 rows).
For $4\le n\le8$ the capped depth equals $e$. For every
$9\le n\le180$ the capped depth is strictly below the cap,
so $d_n<e$ in that entire range and the exact $d_n$ is obtained.
The only nonempty hit at $n=8$ is $D=63$, which does not have gap 1.

Selected exact depths:

| n | e | odd blocks | d_n | least excluding exponent |
|---:|---:|---:|---:|---:|
| 9 | 5 | 3 | 4 | 5 |
| 20 | 16 | 7 | 11 | 12 |
| 50 | 45 | 14 | 16 | 17 |
| 70 | 65 | 18 | 29 | 30 |
| 100 | 95 | 24 | 24 | 25 |
| 120 | 114 | 29 | 29 | 30 |
| 160 | 156 | 36 | 37 | 38 |
| 180 | 174 | 40 | 44 | 45 |

Over the exact range $9\le n\le180$, the smallest $e-d_n$ is 1
and the largest $d_n-(\pi(n)-1)$ is 11 (attained at $n=70$).
The data suggest studying whether the depth grows with the number
of blocks rather than with $n$, but do not prove this for unbounded
$n$. In particular the stronger congruence conjecture $d_n<e$ for
all $n\ge9$ is open here. Neither the absence of a hit in the scan
nor the large margin can be extrapolated into a proof of it.

Data: [dyadic-block-depth.csv](../docs/computations/dyadic-block-depth.csv).
SHA-256: 645ec4f8c06109fe95c64a3944bd670f73a472900d85bd29edb7fa50f116b2b1.

## N4.22 Size-sensitive residues and all-gcd gap certificates

Define $\Vert D\Vert_{2^k}=\min(D\bmod2^k,2^k-(D\bmod2^k))$ for
$1\le k\le e$, and let

$$
R_n(k)=\min\lbrace\Vert D\Vert_{2^k}:D\in\mathcal U_n,\ D>2^{k-1}\rbrace.
$$

An empty set is represented by the sentinel $2^{k-1}+1$.
The size restriction matters: a small block product may have
a small residue simply because it is small, not because it is
near a nonzero multiple of the modulus.

**Primitive bound.** If $1\le t\le T$, $\gcd(m,t)=1$,
$H>4T^2$, and $T<2^{e-1}$, the even and odd factors $E,D$ above
satisfy $D>t$. Indeed $\sqrt H\le D+t$ from $ED=H$ and
$|E-D|=t$, so $\sqrt H>2t$ implies $D>t$. Since
$D\equiv\pm t\pmod{2^e}$ and $t<2^{e-1}$, if $D\le2^{e-1}$
then its signed residue is $D=t$, a contradiction. Therefore
$R_n(e)\le t$. It follows that every primitive shift parameter
exceeds the computable threshold

$$
P_n=\min\left(R_n(e)-1,\ 2^{e-1}-1,\space
\left\lfloor\sqrt{(H-1)/4}\right\rfloor\right).
$$

**Gcd-adaptive bound.** For an arbitrary positive representation let
$g=\gcd(m,t)$, $r=v_2(g)$, $x=m/g$, $d=t/g$. Suppose
$t^2<2^{e-1}$ and $H>4t^2$. Then $2^{2r}\le g^2\le t^2$,
so $k=e-2r\ge2$. The number $K=H/g^2$ is an integer, since
$g^2\mid F$ and $2r\le e-2$; its 2-adic valuation is $k$.
As $x,d$ are coprime and $x^2-d^2=4K$, they are odd.
In particular $v_2(t)=r$. The half-sum and half-difference
of $x,d$ are coprime factors of $K$; denote them by $E,D$
with $E$ even, $D$ odd. Now $2^k\mid E$ and $|E-D|=d$.

Lift the odd factor to an odd *full-block* divisor of the original
$H$: set

$$
h=\prod_{p\mid D}p^{v_p(g)},\qquad D_0=D h^2.
$$

Here the prime product is over the odd primes dividing $D$.
Because the factorization of $K$ is coprime, $D$ uses every
remaining power of each of those primes. Hence $D_0\in\mathcal U_n$,
and $h\mid g/2^r$. Multiplying the congruence for $D$ by $h^2$
gives

$$
D_0\equiv\pm s\pmod{2^k},\qquad s=d h^2
\le \frac{t g}{2^{2r}}\le (t/2^r)^2<2^{k-1}.
$$

Also $\sqrt K=\sqrt H/g>2d$ and $\sqrt K\le D+d$, so $D>d$ and
$D_0>s$. If $D_0\le2^{k-1}$, the signed residue would be $D_0=s$,
impossible. Thus $D_0$ belongs to the size-filtered set, and

$$
R_n(e-2r)\le (t/2^r)^2. \tag{1}
$$

No bound on the odd part of $g$ beyond $g\le t$ is assumed.
The strict size and modulus hypotheses prevent both wraparound
ambiguity and the case where removing $g^2$ exhausts the power of 2.

Write $\operatorname{osqrt}(a)$ for the least positive odd integer
whose square is at least $a$. Since $t/2^r$ is odd, (1) implies
$t\ge 2^r\operatorname{osqrt}(R_n(e-2r))$. Define

$$
C_n=\min\left(\left\lfloor\sqrt{2^{e-1}-1}\right\rfloor,\space
\left\lfloor\sqrt{(H-1)/4}\right\rfloor\right).
$$

If $C_n=0$ put $A_n=0$; otherwise put

$$
A_n=\min\left(C_n,\space
\min_{0\le r\le\lfloor\log_2 C_n\rfloor}
2^r\operatorname{osqrt}(R_n(e-2r))-1\right). \tag{2}
$$

Every positive shift parameter $t$ for $m^2-t^2=n!$ is strictly
greater than $A_n$. Indeed, if $t\le A_n$, its $r$ belongs to the
displayed range and (1) contradicts (2).

The important gain over a single worst-case modulus and target is that
both decrease by the same $2^{2r}$ factor. Splitting the 2-adic
valuation strata prevents paying this loss twice. The bounds are
certificates, not exact least gaps. A residue survivor may fail the
other divisibility and size conditions of an actual representation.
The notation $R_n(k)$ in this continuation is a minimum signed residue;
it is not the earlier gcd-multiplicity statistic.

## N4.23 Finite gap-window experiment

Two exact Python methods agree on all 1,056 queried pairs $(n,k)$
in the certificates for $4\le n\le70$ (67 rows).
The first computes actual integer unitary divisors from Legendre
exponents and minimizes the signed residue after the exact size
filter. The second factors $H$ by trial division, independently
forms the odd blocks, and enumerates in reverse order using residues
modulo $2^e$ and sizes saturated at $2^{e-1}+1$; this retains
exactly the information needed at every smaller modulus.
It computes centered residues instead of the first method's
minimum of two residues. Every queried minimum, not just the
final certificate, must agree.

| n | primitive P_n | all-gcd A_n |
|---:|---:|---:|
| 20 | 176 | 7 |
| 30 | 1032 | 32 |
| 40 | 30601602 | 2847 |
| 50 | 784473732 | 12315 |
| 60 | 25855008704 | 64959 |
| 70 | 127775076387908 | 262143 |

For every $26\le n\le70$ the all-gcd certificate has $A_n\ge n$;
for every $46\le n\le70$ it has $A_n\ge n^2$.
These are finite statements only, and concern the shift parameter
$t$, not the additive shift $t^2$. The bound may be far below the
actual least gap. At $n=70$, for example, the primitive certificate
excludes all $1\le t\le127775076387908$; the all-gcd certificate
excludes all $1\le t\le262143$.
The latter is limited by the $r=18$ stratum.

Data: [dyadic-gap-windows.csv](../docs/computations/dyadic-gap-windows.csv).
SHA-256: 85d5478bf32c8d64197fb3ca3ea92bec8db15834b8e08eafe9be9ae070adbcca.
The columns primitive_T and all_T give inclusive excluded upper bounds;
limiting_v2 and least_threshold describe the minimum in (2), before
the final cap, or the sentinel (-1,0) when the cap is zero.

### Reproduction and audit

From the repository root:
~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic scripts/side/dyadic_block_depth.cpp -o /tmp/dyadic-depth
/tmp/dyadic-depth 180 > /tmp/dyadic-block-depth.csv
cmp /tmp/dyadic-block-depth.csv docs/computations/dyadic-block-depth.csv
python3 scripts/side/dyadic_gap_windows.py --through 70 --output /tmp/dyadic-gap-windows.csv
cmp /tmp/dyadic-gap-windows.csv docs/computations/dyadic-gap-windows.csv
python3 -m pytest -q tests/test_dyadic_gap_windows.py
~~~
The two programs were executed locally (C++ scan about 17 seconds,
Python scan about 18 seconds). The C++ compilation emitted no warnings.
Four focused Python regression tests passed. The direct divisor scan
for $4\le n\le10$ checks the certificate against all actual factor
pairs; an additional direct complete odd-block product enumeration
for $4\le n\le40$ checks the capped depth against the C++ table.
The test also checks odd ceiling square roots and empty-set handling.
The two scans make no floating-point decisions.

### N4.24 Auxiliary scalar bound in Lean

Plain statement: The file lean/Brocard/Side/GcdDyadicTarget.lean contains the simple
natural-number inequality used for the target $d h^2\le(d a)^2$,
where $h\le a=g/2^r$ and $d\ge1$.
It is only an auxiliary proof source, not a Lean formalization
of the complete arithmetic reductions or computations.

Proof idea: Squaring preserves the order of natural numbers. Multiply by d and use d ≤ d².

Lean: `Brocard.GcdDyadic.target_le_square` passed the pinned project build and
axiom audit.

## Scope, overlap and next steps

This run continues the earlier N4 factor-pair/gcd work on the existing
branch. A4 already studies prime-power partitions; A9 studies
square-cofactor/Pell packing, and I4 studies coprime split laws.
The new emphasis here is the exact maximal signed 2-adic depth and
its size-sensitive extension across gcd strata, rather than a
probability law or an ordinary modular-square sieve. The related
branch list and relevant chapters were inspected. Literature searches
located Peixoto's 2026 generative p-adic sieve (arXiv:2606.23485)
as a related lead; its full text was not retrieved, so no priority
or theorem attribution is made. The elementary group and valuation
arguments above are given directly.

Self-audit: the empty product is excluded from the depth search;
both signs are retained; equality at a precision cap is not mistaken
for an exclusion; the large-divisor filter is required in the residue
certificate; the all-gcd argument uses the strict inequalities
$t^2<2^{e-1}$ and $H>4t^2$ and separately accounts for every allowed
2-adic gcd valuation. The test covers the two parity extremes only
within these hypotheses; the general odd reduced-quotient case
outside the window is not excluded by (1).

No independent subagent/hostile-referee interface or pinned Lean
environment was available in this continuation. The workspace-level
AGENTS and mathematics-rule files referred to by the repository were
also unavailable; the repository's AGENTS and existing claim schema
were followed. The written results remain heuristic in the registry. The original
continuation did not run the full repository suite or Lean audit. The GitHub connector supplies the source
reads and non-force branch update; the locally executed code and
tables are matched by Git blob hash. Other research branches and main
are left unchanged.

A next direct target is a deterministic upper bound on signed depth
$d_n$ that is $o(n)$ (or simply below $v_2(n!/4)$ eventually).
One may try to exploit the structured factorial valuations in the
additive 2-adic discrete-log subset-sum problem. The finite data
identify this as a sharper obstruction than the earlier distributional
approach, but they do not establish that global bound. Further
computation should seek counterexamples as well as additional
certificates; any full-cap hit above the word-size limit needs
higher-precision arithmetic before interpretation. 

The next continuation combines the signed depth with B5 character equations,
free-even block reduction and sign-sensitive size intervals; see
[N4.25–N4.30](N4-character-dyadic-certificates.md). The unrestricted
depth conjecture remains open.
