# Exact internal valuations and the factorial conductor family

For a fixed factorial, exact internal prime valuations either forbid every
coprime square dilation or permit an explicit infinite family. For `n>=5`,
testing deeper conductor extensions using only primes at most `n` cannot
find an obstruction after every immediate prime extension has passed.
The precise failure at `n=4` is retained below.

Write `F=n!=Ds²`, `N=F/4`, with `D>1` squarefree. Let
`epsilon=x+y sqrt(D)` generate the positive norm-one units of the integer
order `Z[sqrt(D)]`, and put `h=min{k>0:s|y_k}`. Then
`beta=epsilon^h=A+B sqrt(F)` is the fundamental positive norm-one unit of
`Z[sqrt(F)]`. Write `beta^a=A_a+B_a sqrt(F)` and `r_a=(A_a-1)/2`.
The term *coprime dilation* means `r(r+1)=Nt²` with `gcd(t,F)=1`.
It preserves every factorial prime exponent on its assigned side.

All five unconditional deductions passed independent AI review. Lean also
checks A6.64 and A6.65. The finite census is a separate two-method
computation. No human review is claimed.
[Full proofs and rejected extensions](../docs/research/A6-exact-dilation-proof.md)
· [AI referee](../docs/research/A6-exact-dilation-referee.md)
· [Verification and reproduction](../docs/research/A6-exact-dilation-verification.md)

### A6.64 Exact gcd spectrum and complete coprime-dilation criterion

**Plain statement:** For any positive nonsquare integer `F` and integers
`A,B>0` with `A²-FB²=1`, the coefficient of its `a`th power satisfies

$$
\gcd(B_a,F)=\gcd(aB,F)\qquad(a\ge1).
$$

Writing `g=gcd(B,F)` and `F'=F/g`, the attainable gcds are exactly `g*d`
for `d|F'`; the exponents giving each value have density `phi(F'/d)/F'`.
For factorial `F` and the fundamental target-order generator, a coprime
dilation exists if and only if `gcd(B,F)=1`. In that case all such
dilations, at every height, are precisely the powers with `gcd(a,F)=1`,
or base-order indices `k=h*a`. Otherwise there are none.

**Proof idea:** Binomial expansion gives
`B_a = a*A^(a-1)*B (mod F)`. The norm equation makes `A` invertible
modulo `F`, so it can be removed from the gcd. Pell generation gives the
exhaustive parametrization. The seed is `a=1`, and the exponents `1+jF`
already give infinitely many. The complete proof is in sections 1–3 of
the proof note. This extends R4.12 from propagation of a supplied seed
to necessary and sufficient seed existence.

Brocard itself requires `B=1`. Coprimality alone allows `B>1`.

**Lean:** [`Brocard.Orders.dilation_spectrum`](../lean/Brocard/Arithmetic/DilationSpectrum.lean) The theorem includes natural densities as limits over initial segments. The base-order identity is `dilation_base_index`.

### A6.65 Full internal valuation law and the exact exception at four

**Plain statement:** If `n>=5`, `F=n!`, and `A,B>0` satisfy
`A²-FB²=1`, then for every prime `p<=n` and every `a>=1`,

$$
v_p(B_a)=v_p(B)+v_p(a).
$$

Thus the possible internal valuation vectors are exactly the vectors
coordinatewise above `(v_p(B):p<=n)`. The unit need not be fundamental
for this local statement. At `n=4`, the fundamental generator is
`5+sqrt(24)`: its coefficients instead have `v2(B_a)=v2(a)` and
`v3(B_a)=0` when `3` does not divide `a`, or `v3(a)+1` when it does.

**Proof idea:** A coprime exponent does not change the coefficient's
valuation. A `p`th power raises it by one: at two use doubling and odd
`A`; at `p>=5` the binomial expansion has exactly one lowest-valuation
term; at three use `9|n!` for `n>=6`. At `n=5`, the remaining expression
is `B_3/(3B)=1+160B²`, a unit modulo three. The cube at `n=4` is
`485+99 sqrt(24)`, providing the actual failure and its exact subsequent
law. See proof section 2. Sanna's Lucas valuation results supply the
primary-literature comparison; the proof handles these exceptions directly.

**Lean:** [`Brocard.Orders.internal_valuation`](../lean/Brocard/Arithmetic/InternalValuation.lean) This covers all target valuation vectors and computes both internal valuations for every positive exponent at four.

### A6.66 Complete terminal-prime and adjacent-class-number tests

**Plain statement:** A coprime dilation exists exactly when the full
positive-depth signature of A6.48 holds for every `p|s` and no prime
`n/2<q<=n` divides the fundamental base-order coefficient `y`.
Equivalently, with `H(f)=h⁺(4Df²)`, it exists exactly when

$$
H(ps)=H(s)\quad\text{for every prime }p\le n.
$$

Each ratio is either one or `p`. At a terminal prime the smaller test
`H(q)=q H(1)` is equivalent to `q|y` and excludes all coprime dilations,
including a Brocard solution, without needing the target conductor `s`.

**Proof idea:** The missing coefficient depths are zero precisely at
the terminal primes; these primes divide `D`. Modulo such a prime,
`y_k = k*x^(k-1)*y`. The index `h` has only primes at most `n/2`, since
`r2<=2`, ramified odd ranks are one or `p`, and unramified odd ranks
divide `(p-(D/p))/2`. Therefore the new conditions on the remaining
factor of the exponent are exactly coprimality to the terminal primes.
In the class-number formula `H(f)/H(1)=C_D(f)/t_f`, the Euler-factor
ratio `C_D(ps)/C_D(s)` equals `p`, even when `p` does not divide `s`,
because then it divides `D`. Sections 4–5 give both directions and the
integer-order normalization.

At `n=8,9`, positive-depth compatibility holds, but the generator
`251+30 sqrt(70)` has the forbidden terminal divisor five. This is a
distinct obstruction beyond A6.48–A6.49's selected positive depths.

**Lean:** The standalone source
[`PellExactDilationDraft.lean`](../lean/PellExactDilationDraft.lean)
contains only the elementary fundamental-coefficient divisibility
ingredient. It is **unbuilt**, is not registered as a proof of A6.66,
and does not formalize the terminal criterion or class numbers. No Lean
or Lake executable was available, so no new `formalized` status is used.

### A6.67 Complete factorial-prime conductor profile and a closed route

**Plain statement:** Suppose `n>=5`, and keep the **fundamental**
target-order generator `A+B sqrt(F)`. For every positive `n`-smooth
integer `d` (every prime divisor at most `n`),

$$
t_{sd}=h\frac{d}{\gcd(d,B)},\qquad
\frac{H(sd)}{H(s)}=\gcd(d,B).
$$

Consequently, if every immediate equality `H(ps)=H(s)` holds at
`p<=n`, then `H(sd)=H(s)` for every such `d`. Deeper extensions within
this restricted family supply no further exact-valuation obstruction.
Any relative class-number growth there is already detected at an
immediate prime extension. This does not address extensions at primes
above `n`, absolute class numbers, or the missing size of `B`.

**Proof idea:** A6.65 makes `d|B_a` equivalent to
`d/gcd(d,B)|a`. The least such exponent is the unit index of the
suborder. Every extra conductor prime is already a factorial prime, so
the Euler-factor ratio is exactly `d`. Apply the narrow class-number
formula. The local valuation law permits an arbitrary unit; this
conductor conclusion requires the fundamental generator.

The threshold is sharp: at `n=4`, `s=2`, all immediate ratios are one,
but `H(18)=3H(2)` because the third power has coefficient 99. The full
exceptional ratio at `d=2^u*3^v` is one for `v<=1` and three for `v>=2`.
At `n=10`, the entire permitted conductor family is flat while the
smallest multiplier is 4301, so flatness does not imply a Brown solution.

### A6.68 Unique block assignment, next exponent, and exact counts

**Plain statement:** In the compatible case all coprime dilations have
one ordered factorial-block assignment, and

$$
r_a\equiv r_1\pmod{F/2},\qquad B_a\equiv aB\pmod F
\quad\text{when }\gcd(a,F)=1.
$$

Their multipliers attain every invertible residue modulo `F`. The next
permitted target-order exponent after one is the first prime `q>n`,
with `B_q/B>beta^(q-1)`. For fixed `n`, the exact number of admissible
base-order exponents at most `K` is
`sum(mu(d)*floor(K/(h*d)):d|rad(F))`; its density is
`(1/h)*product(1-1/p:p<=n)`. The lower-coordinate count has logarithmic
growth with coefficient `product(1-1/p)/log(beta)`, with `n` fixed.

**Proof idea:** Allowed exponents are odd, and `A²=1 (mod F)` makes
`A_a=A (mod F)`. Divide by two for the lower-coordinate congruence.
The coefficient congruence follows from A6.64, and invertibility of `B`
permutes all unit residues. Inclusion-exclusion counts the exponents.
Proof sections 3, 6 and 7 retain the compatibility assumption and all
parameter dependencies. The densities concern exponents at one index;
they give no probability or coverage result for varying factorial indices.

### A6.69 Two-method exact spectrum census through 55

**Plain statement:** At every `4<=n<=55`, two independent implementations
agree on the minimal target-order exponent, all 512 prime profiles,
the complete compatibility verdict and 61,440 uncapped coefficient
valuations for `1<=a<=120`. There are 34 compatible and 18 incompatible
indices. Exactly `8,9,19,44,55` pass every positive-depth condition
but fail the terminal-prime condition, respectively at `5,5,11,23,53`.
All 61,200 valuation comparisons for `n>=5` satisfy A6.65; the 40
expected failures at `n=4,p=3` are retained.

**Proof idea:** The first method uses full integer continued fractions,
Legendre exponents, direct rank scans and the earlier exact lifting
formula. The second uses trial division of the individual factorial
factors, modular continued fractions and certified order stripping,
then adaptive-precision direct coefficient recurrences. Their shared
mathematical input is the standard Pell/continued-fraction correspondence;
they share no implementation. Class-number ratios in the data are
deductions from unit indices, not independent class-number counts.

The known seeds at `n=4,5,7` are recovered. At `n=10` the minimal seed is
`r=4096575,t=4301`; at `n=12` compatibility holds with `h=24` despite
nonsquareness of the factorial successor. These finite examples do not
extend the established Brocard search range.

```sh
python3 scripts/arithmetic/verify_pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-independent.json
python3 scripts/arithmetic/pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-primary.json --compare docs/data/pell-exact-dilation-independent.json
```

## Remaining mathematical question

At compatible indices all factorial-prime conductor ratios above the
target order are fixed by this theorem. Brocard requires the smallest
multiplier `B` to equal one. A useful next obstruction must control its
size or its prime divisors above `n`, or introduce genuinely additional
information from another order or another invariant. This branch gives
no uniform bound for that missing information and no finiteness theorem.
