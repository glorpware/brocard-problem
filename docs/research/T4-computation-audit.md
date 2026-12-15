# T4 finite computation: exact scope and independent verification

Research date: 2026-12-10. The mathematical and source review is recorded in
[the referee report](T4-referee-review.md). This page documents the finite
assertion separately from the arguments that supply its exponent ceiling.

## Domain

For every pair of distinct primes `5<=p<q<=100000`, test the full lattice

$$
L_{p,q}=\lbrace(r,s)\in\mathbb Z^2:
  p^{2r}q^{2s}\equiv1\pmod{2^{96}},\quad
  p^{2r}q^{2s}\equiv1\pmod{3^{48}}\rbrace.
$$

Negative exponents here mean inverses of units. The finite assertion is

$$
L_{p,q}\cap[-2^{67},2^{67}]^2=\lbrace(0,0)\rbrace.
$$

The powers 95 and 48 prescribed at index 100 give these square moduli.
There are 9,590 eligible primes and 45,979,255 unordered pairs. Exponents
are not enumerated: a basis certificate excludes the entire signed square
for each pair. The common analytic ceiling `2^67` is a separately reviewed
application of Matveev, not an experimental search limit chosen for convenience.

The common-sign condition modulo 12 is deliberately omitted. The tested
lattice therefore includes some exponents that do not put the same sign
at 2 and 3. Excluding this larger lattice remains a valid necessary-condition
test for a neighbour divisible by both prescribed powers.

## Method A: verified logarithms and shortest vectors

[`same_side_support_lattice.cpp`](../../scripts/arithmetic/same_side_support_lattice.cpp)
uses a sieve to enumerate the primes. It constructs the unique logarithms

$$
25^{\lambda_2(p)}\equiv p^2\pmod{2^{96}},\quad
 4^{\lambda_3(p)}\equiv p^2\pmod{3^{48}},
$$

then verifies every reconstruction by direct modular exponentiation. Their
orders are `m2=2^93` and `m3=3^47`. Combining the logarithms gives a single
coefficient `c_p` modulo `M=m2*m3`.

For a pair, write `g=gcd(c_p,M)` and `d=gcd(c_q,g)`. A complete kernel
basis is

$$
(M/g,0),\qquad(w,g/d),\qquad
 (c_p/g)w\equiv-c_q/d\pmod{M/g}.
$$

When the modulus is one, the program uses `w=0`. The determinant is
`M/d`, the exact kernel index. This includes pairs where neither coefficient
is a unit. The program applies integer Gauss reduction and verifies the final
row membership in both local kernels, determinant, norm ordering, and
`2|u dot v|<=||u||^2`. The shorter row is then a shortest nonzero vector.
The certificate succeeds only if its squared norm exceeds `2*(2^67)^2`.

## Method B: polynomial unit maps and determinant bounds

[`audit_same_side_support.cpp`](../../scripts/arithmetic/audit_same_side_support.cpp)
does not compute or read the preceding logarithms. It generates primes by
trial division and processes prime pairs in reverse order. It constructs
the two local linear maps as follows.

For the binary map put `h=A-2=93`, choose
`k=max(3,ceil(h/2))`, and set `e=2^k`, `N=2^h`. Raise each odd base to
`d=2^(k-2)` modulo `eN`, obtaining `1+ew`. Use

$$
f_2(1+ew)=w-\frac e2w^2\pmod N.
$$

For the ternary map put `h=B-1=47`,
`k=max(1,ceil(h/2))`, `e=3^k`, `N=3^h`, and raise each base to
`d=2*3^(k-1)` modulo `eN`. Use

$$
f_3(1+ew)=2w-ew^2\pmod N.
$$

The group law in the `w` coordinate is `w=x+y+exy`. Substitution in
either polynomial leaves only error terms divisible by `e^2`, or by
`e^3/2` for the binary map. The selected `N` divides each error, so both
maps are homomorphisms. They are well defined when the representative
`w` changes by a multiple of `N`.

At 2, the factorization `f_2(w)=w(1-ew/2)` shows that the polynomial has
the same zero set as `w` modulo `N`, because its second factor is odd.
LTE gives

$$
v_2(Y^d-1)=v_2(Y^2-1)+k-3.
$$

Consequently `f_2(Y^d)=0` modulo `2^h` holds exactly when
`v_2(Y^2-1)>=h+3=A+1`. At 3, `f_3(w)=w(2-ew)` has the same zero set
as `w`, and

$$
v_3(Y^d-1)=v_3(Y^2-1)+k-1,
$$

so vanishing is equivalent to `v_3(Y^2-1)>=h+1=B`. For `Y=1` the
congruences are immediate. These maps therefore have exactly the intended
square-condition kernels, independently of Method A's logarithm algorithm.

The program starts with `Z^2` and intersects it successively with the
ternary and binary congruences. If a current basis turns the next condition
into `f*x+g*y=0 mod N`, put `g1=gcd(f,N)`, `g2=gcd(g,g1)`. The second
coordinate is a multiple of `g1/g2`; the first is determined modulo
`N/g1` by an invertible congruence. This gives the entire intersection,
not merely a sublattice. Integer row operations shorten the basis without
changing its determinant.

For each final row `u`, the program verifies

$$
E(|u_1|+|u_2|)<\Delta,\qquad E=2^{67},
$$

where `Delta` is the positive lattice determinant. A point in the exponent
square has determinants with both rows that are multiples of `Delta` of
smaller absolute value. They must both vanish, forcing the point to be zero.
This final argument does not use the shortest-vector theorem. The output's
squared norm is a diagnostic permitting comparison with Method A.

## Reproduction

Both programs use GMP exact integers and no floating-point decisions.
The observed compiler is GNU C++ 14.2.0 and GMP is 6.3.0. Compile each
source separately; the binaries share no custom code or generated tables.

```sh
g++ -O3 -std=c++17 scripts/arithmetic/same_side_support_lattice.cpp -lgmpxx -lgmp -o /tmp/brocard-same-side-lattice
g++ -O3 -std=c++17 scripts/arithmetic/audit_same_side_support.cpp -lgmpxx -lgmp -o /tmp/brocard-same-side-audit
/tmp/brocard-same-side-lattice 100000 100 67
/tmp/brocard-same-side-audit 100000 100 67
uv run --frozen python scripts/arithmetic/smooth_height_certificates.py
uv run --frozen python scripts/arithmetic/check_same_side_results.py
lean lean/SimultaneousSmoothDepth.lean
```

Canonical records:

- [Primary result](../data/T4-same-side-primary-100000.json).
- [Independent result](../data/T4-same-side-audit-100000.json).
- [All 46 rational scalar comparisons](../data/T4-height-comparisons.json).
- [Source and output hashes](../data/T4-reproduction.json).

Changing an argument makes a different finite claim. In particular,
increasing the prime ceiling without also justifying an appropriate
exponent ceiling does not extend the mathematical result.

## Completed full-domain results

Both processes exited successfully. The primary run took 824.245 seconds
and the independent audit 1129.287 seconds of elapsed time in the research
environment. These are observations for the two simultaneous runs, not
performance guarantees. All integer fields below are exact.

| Quantity | Result |
| --- | ---: |
| Prime limit | 100000 |
| Eligible primes | 9590 |
| Unordered pairs tested by each program | 45979255 |
| Failed primary norm certificates | 0 |
| Failed independent determinant certificates | 0 |
| Pairs with nontrivial common coefficient/modulus gcd (primary) | 15254583 |
| Smallest exponent-lattice index (primary) | 21429269460989280449496575992119321293129515008 |
| Minimum squared norm (both) | 3219696046921479608431278176991964199487376 |
| Squared exclusion threshold | 43556142965880123323311949751266331066368 |
| Extremal prime pair | 55457, 80513 |

The minimum-to-threshold ratio is greater than 73.92; the independent
determinant margin is greater than 8.84. A shortest vector at the extremal
pair is `(1530719719308339118800,-936265554125579859124)`. Its negative
second component is permitted because the certificate uses the **signed**
square, a relaxation of the positive-exponent domain. The second reduced
row is in the primary JSON. The Python output checker verifies both rows
by direct signed modular powers at both places, compares their determinant
and reduced-basis inequalities, and checks the complete-run counts, minima,
failure records and hashes. The checker inspects the saved results; rerun
both C++ programs to independently repeat exhaustive coverage.

## Controls and independence limits

Each program runs internal controls on small parameters before its sweep.
The primary compares direct modular powers to the logarithmic conditions
and checks 384 small complete kernels, including zero coefficients and
nonunits. The audit checks both polynomial homomorphisms against multiplication
and successive intersections against direct enumeration of small signed
vectors. A fresh referee additionally ran both programs at prime ceiling 31:
the index-100 control passed in both; an index-9 control failed all 36
certificates in both, with exit status 1 and minimum squared norm 2.

The pilot through prime 10000, with exponent ceiling `2^66`, covered
752,151 pairs. Both methods found the same minimum squared norm
`249560379388087374826215681352044808252995092` at `(3593,9103)`.
That pilot is not substituted for the final domain.

The implementations use different local maps, prime enumeration, kernel
construction order and final exclusion arguments. They share GMP, the
mathematical formulation, and the separate analytic exponent bound.
Agreement does not exclude a shared theorem or specification error;
the fresh mathematical/source audit addresses that distinct risk. No
machine-checked proof of either C++ program is claimed.

The full five-prime classification additionally invokes T1.6, T1.15,
T1.20 and T1.21. Those are inherited reviewed results, not computations
rerun by this particular pair of programs. The Lean auxiliary source was
compiled separately with Lean 4.24.0, commit
`797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. All four individual axiom
queries reported subsets of `propext`, `Classical.choice`, `Quot.sound`.
This checks determinant implications, not the finite enumeration or the
analytic inputs. The full Lean project and project-wide audit were not rerun.
