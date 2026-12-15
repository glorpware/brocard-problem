# Independent binary audit for the two-prime neighbour

For every unordered pair of distinct primes in $[5,10^6]$, the audit
tests whether a nonzero signed exponent pair $(r,s)$ with
$\max(|r|,|s|)\le 2^{78}$ can satisfy

$$
p^r q^s \equiv \pm1 \pmod{2^{628}}.
$$

Here negative powers denote inverses. The binary depth 628 suffices for
the mixed case above 100000 since $v_2(n!)-2\ge\lfloor n/2\rfloor-2$.
This check uses neither the third prime on the opposite neighbour nor a
ternary congruence. It needs an independent exponent ceiling to apply to
the consecutive-integer problem.

A sharper input threshold of 296 follows from the same computation by
lifting before evaluating the quotient. The [precision argument](T4-binary-certificates.md)
distinguishes this threshold from the 628-bit internal modulus.

## Additive coefficients

Set $H=314$. Repeated squaring from $z^2\equiv1\pmod8$ gives
$z^{2^{H-2}}\equiv1\pmod{2^H}$ for odd $z$. Define

$$
c(z)=\frac{z^{2^{H-2}}-1}{2^H}\pmod{2^H}
$$

using modular powering modulo $2^{2H}$. Multiplying two units of the
form $1+2^H w$ adds their parameters modulo $2^H$. Hence this map
is a homomorphism to the additive group, and it kills both signs.
The program checks $c(p)\ne0$ and $a_p=v_2(c(p))\le20$ for each
prime in its table. It stores the odd parts $u_p=c(p)/2^{a_p}$
modulo $2^{294}$. The target congruence forces

$$
u_p x+u_q y\equiv0\pmod{2^{294}},\qquad
   (x,y)=(2^{a_p} r,2^{a_q} s).
$$

Thus the input box has radius $2^b$ for
$b=78+\max(a_p,a_q)$. The widened box includes vectors with arbitrary
parity. Excluding all its nonzero points suffices.

## Seven-bit transitions and the certificate

Let $C$ be a column of two coefficients with at least one odd entry.
For every such column modulo $R=128$ the lookup table stores a
two-by-two integral matrix $T$. The constructor verifies that
$TC\equiv0\pmod R$, $|\det T|=R$ and
$\Vert T\Vert_\infty\le R$, where the norm is the maximum absolute row sum.
The kernel of $C^t$ modulo $R$ has index $R$ because an odd
coefficient is a unit. Consequently its full set of integer points is
$T^t\mathbb Z^2$.

If $C^t z\equiv0\pmod{2^d}$ with $d\ge7$, write $z=T^t z'$.
The new congruence is $(TC/R)^t z'\equiv0\pmod{2^{d-7}}$.
Whenever another step remains, $TC/R$ still has an odd entry.
Otherwise the entire kernel modulo $R$ would already be in the
kernel modulo $2R$, which has twice its index. Thus only the
checked table entries are reachable.

Compose two transitions into $B=T_2T_1$, of determinant $\pm2^{14}$.
For a two-by-two matrix, the maximum absolute row sum of
$\operatorname{adj}(B^t)$ equals that of $B$. Hence
$z=B^t z''$ implies

$$
\Vert z''\Vert_\infty\le 2^{-g(B)}\Vert z\Vert_\infty,\qquad
  g(B)=14-\lceil\log_2\Vert B\Vert_\infty\rceil.
$$

After 21 blocks, a positive integer score $\sum_i g(B_i)-b$
forces the final integral vector to be zero. All earlier vectors then
vanish. For nonpositive scores the audit recomputes the whole matrix
$P=B_{21}\cdots B_1$ with GMP integers, checks its determinant in
absolute value is $2^{294}$, both original congruences on its rows,
and the sharper strict inequality $\Vert P\Vert_\infty<2^{294-b}$.
The same inverse bound for $P^t$ concludes the test. A failed
inequality would leave a pair unresolved and the program would exit
unsuccessfully.

## Implementation and reproduction

The scalar reference divides by 128 at each transition. The AVX-512
implementation processes 16 pairs independently. The low 14 bits suffice
for the two lookups. Products of table matrices have row norm at most
$M=2^{14}$, so their entries fit signed 16-bit words. Multiplying a row
by two base $M$ digits and adding a carry of absolute value at most $M$
gives absolute value at most $M^2$. The next carry under floor division
by $M$ again has absolute value at most $M$. All these operations
fit signed 32-bit words. Dropping the high carry preserves exactly the
remaining residue precision. Leading-zero counts on $\Vert B\Vert_\infty-1$
evaluate the ceiling in the score without floating point.

The audit generates primes by trial division. The repeated-prime negative
control admits $(1,-1)$ and must remain unresolved. The vector build
compares 1536 individual scores with scalar reference results before
enumeration. A generic x86-64 build without AVX-512BW and AVX-512CD
uses the slower scalar path throughout. Both builds gave identical
output through 1000, covering 13695 pairs.

From the repository root, with GMP, OpenMP and GCC 14.2, the full run used

```sh
g++ -std=c++17 -O3 -fopenmp -march=native scripts/arithmetic/audit_mixed_depth.cpp -lgmpxx -lgmp -o /tmp/audit-mixed
OMP_NUM_THREADS=3 /tmp/audit-mixed 1000000 > /tmp/audit-mixed.json
cmp /tmp/audit-mixed.json docs/data/T4-mixed-audit-1000000.json
```

## Outcome

The [recorded run](../data/T4-mixed-audit-1000000.json) on 2026-12-10
included 78496 primes and all 3080771760 unordered distinct pairs.
The score certified 3080767424 pairs. All 4336 remaining pairs passed
the full GMP matrix test. The number of unresolved pairs was zero.
An additional GCC undefined-behaviour sanitizer run through 10000
exercised the full matrix fallback once and completed without a diagnostic.

This establishes the stated signed-box exclusion as a finite computation,
independent of the separate 192-bit slope certificate. The prime cap,
depth and exponent box all matter. It gives no claim for unbounded
primes or for a neighbour with three or more variable bases.
