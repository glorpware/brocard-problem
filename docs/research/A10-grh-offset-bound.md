# A10 — Explicit GRH bounds for every lower-square offset

**Written proofs with independent AI hostile-referee review, 2026-12-10.**
This note supplements the simultaneous-prime investigation with a bound for
every positive lower-square offset at least two. It also gives a second route
to the close-window classification, using local prime-power obstructions.
No novelty or priority claim is made.

The only conjectural input is **B3.15, Dirichlet GRH**: every zero of every
Dirichlet L-function in the strip `0 < Re(z) < 1` has real part `1/2`.
This is the precise hypothesis already recorded in
[B3.15 and its scope](../../branches/B-witness-scales.md). Ordinary integer
abc is not used. We use a published conditional theorem under B3.15, rather
than a new deduction from the unpublished announcement archive.

The accompanying [Lean source](../../lean/Brocard/Arithmetic/LowerSquareChebotarev.lean)
is a **draft** with a [scoped Lean check](A10-chebotarev-review.md). It gives
an algebraic bridge from an explicit
prime-witness property, using existing A10.15 and A10.1; it does not formalize
GRH, the number-field arguments, or the analytic bound below. No new axiom or
`sorry` is introduced. The full project build and audit remain a separate gate
before it can support a `formalized` claim.

## 1. The published explicit input

Eric Bach and Jonathan Sorenson, *Explicit bounds for primes in residue
classes*, Mathematics of Computation **65** (216), 1717–1735 (1996),
[DOI: 10.1090/S0025-5718-96-00763-6](https://doi.org/10.1090/S0025-5718-96-00763-6).
The original paper was read on 2026-12-10 through the
[author-uploaded full paper](https://www.researchgate.net/profile/Jonathan-Sorenson-2/publication/220576951_Explicit_bounds_for_primes_in_residue_classes/links/55100ea70cf2ac2905afbceb/Explicit-bounds-for-primes-in-residue-classes.pdf).
[The author's university record](https://digitalcommons.butler.edu/facsch_papers/1121/)
confirms the publication metadata. The theorem used is **Theorem 5.1**, printed
page 1729, PDF page 13, specialized to a Galois extension of the rational numbers:

Under its ERH hypothesis, for a Galois number field K different from Q and
a specified conjugacy class in Gal(K/Q), there is an unramified rational prime
q with that Frobenius class and

$$
q\le\bigl(4\log\Delta_K+\tfrac52[K:\mathbb Q]+5\bigr)^2.
\tag{BS}
$$

Here `Delta_K` is the absolute field discriminant and all logarithms are
natural. The preceding text in Section 2, printed page 1720, specifies that the
zeta functions of the field and of Q have their nontrivial zeros on the critical
line. The paper's equations (2.2)–(2.3) give the zeta-factorization and
conductor–discriminant framework. Every field used here is multiquadratic and
therefore abelian over Q. Its Dedekind zeta function is a product of the
Dirichlet L-functions attached to its quadratic characters, including the
principal character's zeta factor. Consequently B3.15 supplies the analytic
hypothesis of (BS) for every field in this note. There is no exceptional set
of offsets in this application.

The numerical constants in (BS) are the uniform constants of Theorem 5.1.
No optimized entry from its numerical tables is needed. A Frobenius element
of an abelian extension is itself a conjugacy class.

## 2. A biquadratic field attached to an offset

Let `s >= 2` be an integer. Put

$$
a=1-s=-(s-1),\qquad b=-1-s=-(s+1),\qquad T=s^2-1=ab,
$$

$$
E_s=\mathbb Q(\sqrt a,\sqrt b).
$$

Both a and b are negative and hence are not rational squares. Moreover,

$$
(s-1)^2<s^2-1<s^2,
$$

so `T` is not an integer square. An integer that is a rational square is an
integer square. Thus a and b represent independent rational squareclasses,
and

$$
[E_s:\mathbb Q]=4.
\tag{1}
$$

In particular there is an automorphism `sigma` of `E_s` negating both square
roots. It is the simultaneous negative character class we will prescribe.

### 2.1 A direct discriminant bound

The integral elements

$$
1,\quad\alpha=\sqrt a,\quad\beta=\sqrt b,\quad\alpha\beta
$$

are a rational basis of `E_s` and span an order. Products remain in their
integer span since `alpha^2 = a` and `beta^2 = b` are integers. The trace-pairing
matrix in this basis is diagonal, with entries

$$
4,\quad4a,\quad4b,\quad4ab.
$$

Its determinant is `256 a^2 b^2 = 256 T^2`. If an order has index I in the
ring of integers, the change-of-basis formula for the trace determinant
multiplies the field discriminant by `I^2`. Therefore

$$
\Delta_{E_s}\le256T^2<256s^4.
\tag{2}
$$

This calculation does not assume that the displayed basis is an integral
basis of the full ring of integers.

### 2.2 The prime 2 always ramifies

For a squarefree integer d, the discriminant of the quadratic field Q(sqrt d)
is d when `d = 1 mod 4`, and `4d` otherwise. We apply this usual quadratic
discriminant formula after removing square factors from the radicands.

If s is even, both a and b are odd and exactly one is `3 mod 4`. Removing
an odd square preserves that residue, so the corresponding quadratic field
has even discriminant. If s is odd, exactly one of `s-1` and `s+1` has
2-adic valuation one. Its squarefree part is even, and its quadratic field
again has even discriminant. In either case 2 ramifies in a quadratic
subfield and hence in `E_s`.

Thus any prime unramified in `E_s`, or in an extension containing `E_s`,
is odd. This removes a possible supplementary-law exception before we use
Legendre symbols.

### 2.3 Why the square parts require attention

Suppose an odd prime q divides `s-1` or `s+1` to an even positive exponent.
It can be unramified in `E_s`: the relevant quadratic field discards that
square factor. The selected negative Frobenius character then concerns
the squarefree radicand, whereas one of the raw symbols `(a/q)` and `(b/q)`
is zero. It is invalid to call such a q a simultaneous nonresidue witness
for the raw integers a and b.

Sections 3 and 4 address this issue in different ways. Section 3 makes all
raw divisors ramified by adjoining one more square root. Section 4 retains
the smaller field and uses the resulting prime-power obstruction when
`s < n`. No argument here infers two negative prime characters merely from
two negative characters of a composite integer.

## 3. A10.46: a bound for every lower-square offset

**Statement, conditional on B3.15.** For natural numbers n, m and w and an
integer `s >= 2`, if

$$
n!+1=m^2,\qquad m=w^2+s,
$$

then

$$
\boxed{\ n<(64\log s+93)^2\ }.
\tag{3}
$$

Equivalently,

$$
s>\exp\left(\frac{\sqrt n-93}{64}\right).
\tag{4}
$$

The statement has no large-n qualification, no restriction on the height
of w, and no unspecified constant. The offsets zero and one are excluded
by its hypotheses.

### 3.1 Force every divisor of the raw radicands to ramify

Let `R = rad(T)` be the product of the distinct primes dividing `T`, and set

$$
L_s=E_s(\sqrt R).
$$

Here `T >= 3`, so R is squarefree and greater than one. The field `L_s` is
Galois and multiquadratic, of degree either four or eight. Restriction gives
a surjection

$$
\operatorname{Gal}(L_s/\mathbb Q)\longrightarrow
\operatorname{Gal}(E_s/\mathbb Q).
$$

Choose any lift of `sigma`, the automorphism negating both original square
roots. No prescribed sign on `sqrt R` is required; this is important if
the third square root is already in `E_s`.

Every odd prime dividing T divides the squarefree number R and ramifies
in the quadratic field Q(sqrt R), hence in `L_s`. The prime 2 ramifies
in `E_s` by Section 2.2. Therefore every prime unramified in `L_s` satisfies

$$
q\nmid2T.
\tag{5}
$$

At a prime with the chosen Frobenius lift, restriction to the two original
quadratic subfields now gives the genuine raw-symbol identities

$$
\left(\frac{1-s}{q}\right)=
\left(\frac{-1-s}{q}\right)=-1.
\tag{6}
$$

### 3.2 Bound the discriminant in both degree cases

If `[L_s:Q] = 4`, then `L_s = E_s`, so (2) applies and in particular

$$
\Delta_{L_s}<2^{24}s^{16}.
$$

If `[L_s:Q] = 8`, the eight monomials

$$
\alpha^i\beta^j\gamma^k\quad(i,j,k\in\lbrace0,1\rbrace),
\qquad \gamma=\sqrt R,
$$

are linearly independent and span an order. For distinct monomials, their
product has zero trace because at least one of the independent sign changes
negates it. The trace-pairing matrix is diagonal. Its determinant is

$$
8^8(a b R)^4=2^{24}(TR)^4.
$$

Since `R <= T`, the field discriminant satisfies

$$
\Delta_{L_s}\le2^{24}T^8<2^{24}s^{16}.
\tag{7}
$$

The eight-element basis argument is used only in the degree-eight case;
using it when the third square root is dependent would give a singular
trace matrix and would not prove (7).

### 3.3 Apply the published bound and the factorial congruence

Apply (BS) to the chosen automorphism of `L_s`. From (7), the degree bound,
and `log 2 < 7/10`,

$$
\begin{aligned}
q
&\le\left(4\log\Delta_{L_s}+\tfrac52[L_s:\mathbb Q]+5\right)^2\\
&<\left(64\log s+96\log2+25\right)^2\\
&<(64\log s+93)^2.
\end{aligned}
\tag{8}
$$

All quantities inside the squares are positive. The final comparison uses
`96(7/10)+25 = 461/5 < 93`.

If `q <= n`, then q divides `n!`, so the Brown equation gives
`m^2 = 1 mod q` and hence `m = 1 or -1 mod q`. But then

$$
w^2=m-s\equiv1-s\quad\hbox{or}\quad-1-s\pmod q,
$$

contradicting (6). Thus `n < q`, and (8) proves (3). Taking the positive
square root and rearranging proves (4), including when its exponential
right-hand side is less than one.

## 4. A10.47: the degree-four local proof for a close offset

**Statement, conditional on B3.15.** There are no natural numbers n, m, w
and s satisfying

$$
n\ge100000,\qquad n!+1=m^2,\qquad m=w^2+s,\qquad2\le s<n.
\tag{9}
$$

This second proof uses the degree-four field `E_s` directly. Its selected
prime need not be a raw-symbol witness, but is always a local obstruction
at an available factorial prime power. It uses neither the general
degree-eight bound (3) nor the exceptional-prime reduction A10.15.

### 4.1 The smaller Chebotarev prime

Applying (BS) with (1)–(2) and the automorphism `sigma` gives an unramified
prime q satisfying

$$
q\le(4\log\Delta_{E_s}+15)^2
<(16\log s+32\log2+15)^2
<(16\log s+38)^2.
\tag{10}
$$

Here `32(7/10)+15 = 187/5 < 38`. The prime is odd by Section 2.2.

### 4.2 Every such prime at most n is impossible

If `q` does not divide T, both raw characters are negative and the
argument of Section 3.3 applies. Suppose instead that q divides T. Since
q is odd and `gcd(s-1,s+1)` divides 2, it divides exactly one of the two
positive integers `s-1` and `s+1`. Call that integer t, and write

$$
t=q^r c,\qquad q\nmid c.
$$

Because q is unramified in the corresponding quadratic subfield, r is
even. Since q divides t, we have `r >= 2`. The negative Frobenius sign at
this subfield says

$$
\left(\frac{-c}{q}\right)=-1.
\tag{11}
$$

Removing any further square factors of c does not change this symbol.

The condition `s < n` gives `t <= s+1 <= n`, hence `q^r <= n`. Put
`E = v_q(n!)`. Counting the multiples of `q,q^2,...,q^r` among the first
`q^r` positive integers gives

$$
E\ge1+q+\cdots+q^{r-1}>r.
\tag{12}
$$

The strict inequality follows from `q >= 3` and `r >= 2`: the first two
terms sum to at least four, and each remaining term is at least one.

If `t = s-1`, then `s = 1 mod q`. At the other quadratic subfield the
negative Frobenius sign says that `-s-1 = -2 mod q` is a nonsquare. The
Brown equation gives `m = 1 or -1 mod q`. The branch `m = -1` would make
`w^2 = -2 mod q`, so `m = 1 mod q`. As q is odd, `m+1` is a q-unit.
From

$$
(m-1)(m+1)=n!
$$

we get `v_q(m-1) = E > r`. But

$$
w^2=(m-1)-t
$$

then has valuation r and, after division by `q^r`, leading residue `-c`
modulo q. A square with even valuation r has a nonzero square leading
residue, contradicting (11).

If `t = s+1`, the other negative character makes `1-s = 2 mod q` a
nonsquare. This rules out the branch `m = 1 mod q`, so `m = -1 mod q`.
Now `m-1` is a q-unit, `v_q(m+1) = E > r`, and

$$
w^2=(m+1)-t
$$

gives the identical contradiction. This proves that every prime furnished
by (10) is greater than n in an actual configuration (9).

### 4.3 The scalar estimate meets the certified finite range

For real `x >= 100000`,

$$
(16\log x+38)^2<x.
\tag{13}
$$

For an elementary verification, `log 100000 < 12`: indeed
`e > 8/3`, by the first five terms of its positive Taylor series, and
`8^12 > 100000 * 3^12`. Therefore

$$
16\log100000+38<230<\sqrt{100000}.
$$

The derivative of `sqrt x - 16 log x - 38` equals

$$
\frac{\sqrt x-32}{2x},
$$

which is positive for `x > 1024`. This proves (13). Since `s < n`,
(10) and (13) give `q < n`, contradicting Section 4.2 and proving (9).

## 5. A10.48: complete finite completion of the close-window result

**Statement, conditional on B3.15.** Among natural numbers n, m, w and s,

$$
n!+1=m^2,\qquad m=w^2+s,\qquad2\le s<n
$$

holds exactly for

$$
\boxed{(n,m,w,s)=(5,11,3,2).}
\tag{14}
$$

For `n >= 100000`, Section 4 excludes the configuration. For `n < 100000`,
[P4](../../branches/P-problem.md#p4-proof), whose bounded statement is
kernel-checked in the repository, leaves only `(n,m) = (4,5),(5,11),(7,71)`.
The remaining square checks are exact:

| Pair (n,m) | Consequence of `2 <= s < n` | Result |
| --- | --- | --- |
| (4,5) | `2 <= w^2 <= 3` | No square |
| (5,11) | `7 <= w^2 <= 9` | `w = 3`, `s = 2` |
| (7,71) | `65 <= w^2 <= 69` | No square, between 64 and 81 |

Conversely, `5!+1 = 121 = 11^2` and `11 = 3^2+2`, with `2 < 5`.
This proves (14). In particular, for `n >= 32` and every `s >= 2`, a
Brown root of the form `m = w^2+s` must have `s >= n` under B3.15.

## 6. Evidence boundary and relationship to the main investigation

The general offset bound (3), the degree-four local proof (9), and the
finite completion (14) are written deductions with the explicit hypothesis
B3.15. They do not prove the Brocard–Ramanujan classification: a hypothetical
further solution need not have a square this close below its root. They do
not address the offsets zero and one. They give no unconditional replacement
for the GRH input.

The main prime-witness route starts instead from A10.15, reduces a close
offset to `s = p+1`, and seeks a pure simultaneous character witness below
p. Its elementary algebraic bridge is the proposed Lean claim A10.45.
The alternative proof in Section 4 retains general s and permits a prime-power
obstruction at a square-part divisor. These are different sufficient
certificates for the same close-window exclusion.

No new finite computation is needed to join (9) to P4. Independent scratch
checks of many offsets are useful consistency tests, but the proof of (3)
and the tail proof of (9) are not inferred from such data. The scoped
Lean check covers only its stated algebraic implications; the number-field
and analytic arguments remain written deductions.
