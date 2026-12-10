# Three billion binary congruence certificates

## Finite assertion T4.7

For **all** distinct primes $5\le p,q\le10^6$, the only signed
integer exponents $x,y$ with $\max(|x|,|y|)\le2^{78}$ and
$$
                   p^x q^y\equiv\pm1\pmod{2^{296}}
$$
are $x=y=0$. Negative exponents are interpreted in the unit group.
The two proofs use different maps to additive groups and different
criteria for excluding short vectors. The smaller modulus here is an
input depth. The programs may do arithmetic at higher precision.

For the application, $v_2(304!)-2=299$, so monotonicity gives
the required depth for every $n\ge304$. The target is a full
square of exponents, including the axes and both signs. It exceeds the
five-prime ceiling of T4.2 by a factor of 1024. The extra margin is
useful for the six-prime problem. In this range the ternary condition
is unnecessary for the finite step.

## Primary method

Write $M=2^{192}$. As in T4.1 compute
$25^{\ell_p}\equiv p^2\pmod{2^{215}}$ for $0\le\ell_p<2^{212}$.
The order of 25 is exactly $2^{212}$ by repeated squaring from
$v_2(25-1)=3$. Each stage of the lifting toggles exactly the next
undetermined bit when its generator is used. The program checks the
final residue. A relation already at depth 214 squares to 1 at depth
215 and therefore gives
$x\ell_p+y\ell_q\equiv0\pmod{2^{212}}$.

Write $\ell_p=2^{d_p}u_p$ with odd $u_p$. The program checks
that every coefficient is nonzero and $d_p\le20$.
Reorder primes by this defect, with $d_p\le d_q$. Dividing by
$2^{d_p}$, reducing to modulus $M$ and multiplying by the
checked inverse of $u_p$ gives
$$
 x+Ty\equiv0\pmod M,\qquad
 T=2^{d_q-d_p}u_q u_p^{-1}\bmod M .
$$
It suffices to find positive integers $h,k,a,b<2^{113}$ with
$hT\equiv a$ and $kT\equiv-b$ modulo $M$.
Then $hx+ay$ and $kx-by$ are multiples of $M$ with absolute
value strictly below $2\cdot2^{113}\cdot2^{78}=M$.
Both vanish. Since $hb+ka>0$, this forces $x=y=0$.
There is no need for a shortest vector or even a full lattice basis.

The fast path guesses multipliers with Euclidean quotients of leading
64-bit windows, accumulating candidates in unsigned 128-bit arithmetic.
Every acceptance recomputes the **two residues from the original slope**
and checks both the sign and the size conditions. Even wraparound of
a proposed multiplier is harmless. A failed guess causes an exact
integer Euclidean search from scratch. In that search the initial
residues are $T,M-T$ with multipliers 1,1. Subtracting a multiple of
one residue from the other adds the same multiple of its multiplier,
preserving the opposite signs. Both congruences are verified at exit.

The fixed-width multiplication uses three 64-bit limbs, keeping terms
through degree two in base $2^{64}$. If the low product is $x$,
the next two partial products are $a_1 b_0+\operatorname{hi}(x)$
and $a_0 b_1+\operatorname{lo}(a_1 b_0+\operatorname{hi}(x))$.
Both fit unsigned 128 bits. Their high halves and the three terms of
degree two are summed modulo $2^{64}$. Negation propagates a borrow
precisely when a less significant limb is nonzero. The zero shift is
handled separately, and leading-zero counts only receive nonzero inputs.

## Independent method and its input depth

The [independent proof and implementation notes](T4-transducer.md)
describe the additive map
$$
 c(z)=(z^{2^{312}}-1)/2^{314}\bmod 2^{314}.
$$
The algorithm uses only the congruence modulo $2^{294}$, replacing
each exponent by its product with a power of 2 before bounding the
resulting box. **Depth 296 is enough.** If $z\equiv\pm1\bmod2^{296}$
then 312 successive squarings give
$z^{2^{312}}\equiv1\bmod 2^{608}$.
The quotient is zero modulo $2^{608-314}=2^{294}$.
Only the first 294 bits of the odd parts are needed. Thus the recorded
628-bit working modulus computes sufficient coefficients for the
stated 296-bit input, with no change to the enumeration.

## Reproduction and checks

Run in the repository root with GCC 14.2, GMP and OpenMP. The vectorized
audit is selected when AVX-512BW and AVX-512CD are enabled. Other builds
take the scalar reference path. Both generate their prime lists internally.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp scripts/arithmetic/mixed_depth.cpp -lgmpxx -lgmp -o /tmp/mixed
g++ -std=c++17 -O3 -march=native -fopenmp scripts/arithmetic/audit_mixed_depth.cpp -lgmpxx -lgmp -o /tmp/audit-mixed
OMP_NUM_THREADS=5 /tmp/mixed 1000000 > /tmp/t4-primary.json
OMP_NUM_THREADS=3 /tmp/audit-mixed 1000000 > /tmp/t4-audit.json
cmp /tmp/t4-primary.json docs/data/T4-mixed-primary-1000000.json
cmp /tmp/t4-audit.json docs/data/T4-mixed-audit-1000000.json
```

| Check | Primary | Independent |
| --- | ---: | ---: |
| Eligible primes | 78,496 | 78,496 |
| Unordered pairs | 3,080,771,760 | 3,080,771,760 |
| Fast certificates | 3,080,731,263 | 3,080,767,424 |
| Exact fallbacks | 40,497 | 4,336 |
| Unresolved | 0 | 0 |

Each count is $78496\cdot78495/2$ before the split into fast and
fallback paths. The outputs are [primary](../data/T4-mixed-primary-1000000.json)
and [audit](../data/T4-mixed-audit-1000000.json).
The primary full run took 137 seconds on five threads in this environment.
A fresh AI referee rebuilt both programs and reproduced both JSON files
byte for byte with three threads each. Its ad hoc sanitizer tests included
500,000 large-integer word comparisons, 50,000 planted relations including
an exponent at the bound, and 65,536 comparisons of vectorized and scalar
scores. These extra stress tests are review observations. The committed
full-run programs and outputs are the reproducible evidence.

The two programs share a compiler family and GMP. Their agreement does
not verify the analytic exponent bound. The separate mixed interpolation
proof bypasses this enumeration altogether for indices from 100000 onward.
The Lean source [DepthTransfer.lean](../../lean/DepthTransfer.lean)
checks the short-multiple and opposite-residue implications, with the
linear-form inequalities explicit. It does not check the C++ programs.
