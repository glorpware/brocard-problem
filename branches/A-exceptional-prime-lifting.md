# A10 — Lifting at the exceptional prime

This branch studies the exceptional prime in
[A10.15](A-arithmetic.md#a1015-shape-of-a-close-lower-square). If a Brocard
solution satisfies

\[
n!+1=m^2,\qquad m=w^2+s,\qquad n\ge32,\qquad 2\le s<n,
\]

that theorem supplies an odd prime \(p\) with

\[
s=p+1,\qquad n/2<p\le n-2,\qquad p\equiv5,7\pmod8,\qquad p\mid w.
\]

Writing \(w=pz\) gives the exact identity

\[
n!=p(p+2)+p^2\bigl(2(p+1)z^2+p^2z^4\bigr). \tag{1}
\]

The older Wilson condition is \(n!\equiv2p\pmod{p^2}\). After it passes, put

\[
U=\frac{n!}{p},\qquad T=\frac{U-2}{p},\qquad
A=T-1=\frac{n!-p(p+2)}{p^2},\qquad
F_p(Z)=2(p+1)Z^2+p^2Z^4. \tag{2}
\]

Thus (1) is \(A=F_p(z)\). Division by 2 in a residue field below means
multiplication by its inverse. A square residue always includes zero unless
the statement expressly says *nonzero* square.

The local classification below is unconditional. It does not use ordinary abc,
and it does not assert that a local root is an integer root. The complete
finite-power result is an elementary instance of the established local
reduction of a nondegenerate quadratic critical point to a quadratic form.
No novelty claim is made.

A10.23–A10.25 and A10.31 are `formalized`: the full Lean build of the
repository (Lean 4.24.0, pinned Mathlib) and the axiom audit passed on
2026-12-09 with only the standard axioms. Each Lean theorem is the exact
statement given in its section and nothing more. A10.26–A10.28 are `derived`:
their written proofs were refereed on 2026-12-09 by a fresh Claude agent
(recorded in the claims database). The two finite experiments A10.29 and
A10.30 are `computed`.
The continuation [A10.32–A10.39](A-exceptional-prime-coupling.md) adds
the complete companion criterion, moving norm witnesses, a lower-distance
bound, and a Wilson pair beyond the scanned range whose least A10.1
witness exceeds 107.

### A10.23 Exact displacement at the exceptional prime

**Plain statement:** For \(n,m,w,p\in\mathbb N\), suppose \(n!+1=m^2\), \(m=w^2+p+1\), \(p\ne0\),
and \(p\mid w\). Then there is a natural \(z\) with \(w=pz\) for which
(1) holds, and the integer quotient \((n!-p(p+2))/p^2\) equals
\(z^2(2(p+1)+p^2z^2)\). Primality is unnecessary for this algebraic identity.

**Proof idea:** Substitute \(w=pz\) into the Brown equation, expand, and
cancel \(p^2\). The proof establishes that the division is exact; it does
not assume the desired identity of quotients.

**Lean:** `Brocard.ExceptionalPrime.exceptional_factorial_expansion` in
[ExceptionalExpansion.lean](../lean/Brocard/Arithmetic/ExceptionalExpansion.lean).
The helper `displacement n p` uses total integer division. Its interpretation
as the exact quotient is justified by this theorem's hypotheses.

### A10.24 The additional digit for an actual close lower square

**Plain statement:** If \(n\ge32\), \(n!+1=m^2\), and
\(m=w^2+s\) with \(2\le s<n\), there is an odd prime \(p\) with
\(s=p+1\), \(n<2p\), \(p\equiv5,7\pmod8\), and \(p\mid w\),
such that \(A/2\) is a square modulo \(p\), including zero.

**Proof idea:** Apply A10.15 to obtain the exceptional prime, then reduce
A10.23 modulo \(p\). Its unit factor becomes 2, so \(A/2\equiv z^2\).
This uses \(n!\) modulo \(p^3\), one digit beyond the older condition.

**Lean:** `Brocard.ExceptionalPrime.lower_square_third_digit` in
[ExceptionalThirdDigit.lean](../lean/Brocard/Arithmetic/ExceptionalThirdDigit.lean).
The statement imports and applies the actual A10.15 theorem; it is not an
algebraic implication with the exceptional-prime hypotheses left unproved.

### A10.25 Exact valuation of the displacement

**Plain statement:** Under A10.23's hypotheses, with \(p\) an odd prime,
\(v_p(A)=2v_p(w/p)\) when \(A\ne0\). In particular the valuation is
even. The formal statement also includes zero, using Mathlib's totalized
convention `padicValInt p 0 = 0`, rather than the extended valuation infinity.

**Proof idea:** In the product \(A=z^2(2(p+1)+p^2z^2)\) of A10.23, the second
factor is 2 modulo \(p\), hence a unit.
Valuations add across the product, and the first factor is a square.

**Lean:** `Brocard.ExceptionalPrime.exceptional_displacement_valuation` in
[ExceptionalValuation.lean](../lean/Brocard/Arithmetic/ExceptionalValuation.lean).
This is a necessary valuation identity; the sufficiency and the leading-unit
test are the separately reviewed written result A10.26.

### A10.26 Complete local classification and the first failing modulus

**Status:** derived; the written proof was refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database).
This section does not claim a Lean verification of the full classification.

**Plain statement:** Let \(p\) be an odd prime, and initially restrict the
variable to \(w\in p\mathbb Z_p\). Let \(V\in\mathbb Z_p\) (in particular,
\(V\) may be an integer) with
\(V\equiv2p\pmod{p^2}\), and set

\[
A=\frac{V-p(p+2)}{p^2}.
\]

The equation

\[
(w^2+p+1)^2=V+1 \tag{3}
\]

has a root in \(p\mathbb Z_p\) if and only if either \(A=0\), or

\[
v_p(A)=2e\text{ is even},\qquad
\frac{A}{2p^{2e}}\bmod p
\text{ is a nonzero square in }\mathbb F_p. \tag{4}
\]

Equivalently, \(A/2\) is a square in \(\mathbb Z_p\). If \(A\ne0\) and
(4) holds, there are exactly two roots in \(p\mathbb Z_p\), with
\(v_p(w)=e+1\). If \(A=0\), the only root in that domain is \(w=0\).

If \(A\ne0\) fails (4), write \(v=v_p(A)\). Among the powers of this prime,
the first modulus for which (3) has no root subject to \(p\mid w\) is

\[
\boxed{p^{v+3}.} \tag{5}
\]

Every lower power has such a root. If (4) holds, every power has such a root,
and the proof constructs a compatible sequence of roots.

For the factorial application, \(p\equiv5,7\pmod8\) makes \(-2\) a
quadratic nonresidue. Then the restriction \(p\mid w\) is forced by (3)
already modulo \(p\). Hence the classification and the first failing modulus
apply to **all** local roots of the quartic, not just to a selected branch.

More generally, suppose \(p\mid V\) and \(-2\) is a nonresidue modulo
\(p\). If the older condition \(V\equiv2p\pmod{p^2}\) fails, the first
failing modulus is \(p^2\). If it passes, (4)–(5) give the complete answer.

**Proof idea:** The substitution \(w=pz\) turns (3) into

\[
A=z^2\bigl(2(p+1)+p^2z^2\bigr). \tag{6}
\]

The second factor is a unit with residue 2 modulo \(p\). Consequently a
nonzero right side has even valuation \(2v_p(z)\), and its unit part divided
by 2 is a square modulo \(p\). This proves necessity, including the value of
\(v_p(w)\). If the right side is zero in \(\mathbb Z_p\), its unit factor
forces \(z=0\).

For sufficiency, let \(A=p^{2e}a\), with \(p\nmid a\), and choose
\(u_0\not\equiv0\pmod p\) such that \(2u_0^2\equiv a\pmod p\).
Consider

\[
H_e(X)=p^{2e+2}X^4+2(p+1)X^2-a.
\]

At \(u_0\), the polynomial is zero modulo \(p\), while

\[
H_e'(u_0)\equiv4u_0\not\equiv0\pmod p.
\]

Hensel's lemma gives one root \(u\in\mathbb Z_p\) above each of the two
roots \(u_0,-u_0\). Put \(z=p^e u\), then \(w=pz\). Conversely, every
root has that valuation and reduces to one of these two roots after division
by \(p^{e+1}\), so uniqueness in Hensel's lemma shows there are exactly two.
This uses the simple-root version only: the singular valuation was removed
before lifting. See [Conrad, Theorem 2.1 and Example 2.9](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf#page=1)
or [Sutherland, Theorem 8.8](https://math.mit.edu/classes/18.782/2013fa/LectureNotes8.pdf#page=4).

For the assertion about the first failure, suppose \(A\ne0\) and let
\(v=v_p(A)\). The choice \(z=0\) solves
\(F_p(z)\equiv A\pmod{p^h}\) for every \(h\le v\). At \(h=v+1\),
any solution must have \(2v_p(z)=v\): a smaller valuation would leave a
nonzero lower digit, and a larger one would leave the nonzero digit of
\(A/p^v\). Thus a solution at this first nonzero digit exists precisely
when \(v\) is even and its unit part satisfies (4). In the successful case
the Hensel argument supplies roots to all later precisions. Since

\[
(p^2z^2+p+1)^2-(V+1)=p^2\bigl(F_p(z)-A\bigr), \tag{7}
\]

the first impossible normalized modulus \(p^{v+1}\) becomes
\(p^{v+3}\) in (3). For all smaller original moduli, \(w=0\) suffices.

To exclude another local sign branch, reduce (3) modulo \(p\), assuming
\(p\mid V\):

\[
w^2(w^2+2)\equiv0\pmod p.
\]

If \(-2\) is a nonresidue, this forces \(w\equiv0\pmod p\). For such
\(w\), the left side of (3) is \((p+1)^2\) modulo \(p^2\), giving the
older Wilson condition. Modulo \(p\), \(w=0\) always works. Therefore its
failure is first seen modulo \(p^2\), as asserted. Quadratic reciprocity
gives \((-2/p)=-1\) precisely for \(p\equiv5,7\pmod8\).

The residue-class hypothesis matters. If instead \((-2/p)=1\), a root
\(w_0^2\equiv-2\pmod p\) is nonzero and the derivative of the left side
minus the right side of (3) is

\[
4w_0(w_0^2+p+1)\equiv-4w_0\not\equiv0\pmod p.
\]

This other branch lifts for every \(V\) divisible by \(p\). One cannot
discard it without the nonresidue hypothesis.

**Finite congruences versus a single local root.** The proof of sufficiency
uses unique successive lifts after scaling and therefore produces one root
of (3) in \(\mathbb Z_p\). It does not assume that arbitrary roots chosen
separately at each precision are compatible. In general, existence at all
precisions is equivalent to existence of a \(\mathbb Z_p\)-root; see
[Sutherland, Theorem 8.4](https://math.mit.edu/classes/18.782/2013fa/LectureNotes8.pdf#page=2).
Neither conclusion implies an integer root. Some individual singular roots
at a finite precision can die even when another compatible path survives.

**The zero boundary in the factorial application.** In A10.15 one has
\(p\le n-2\) and \(n\ge32\). Thus

\[
p(p+2)\le n(n-2)<n(n-1)\le n!,
\]

so \(A>0\). The \(A=0\) case is required for the general local theorem,
but it cannot occur for these factorial candidates. In particular the
adaptive valuation test terminates for each actual candidate, without abc.

### A10.27 Exact finite images and numbers of roots

**Status:** derived; the written proof was refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database).
No full Lean verification is claimed here.

**Plain statement:** For every odd prime \(p\), every \(h\ge1\), and every
target \(A\) modulo \(p^h\), the two congruences

\[
2(p+1)z^2+p^2z^4\equiv A\pmod{p^h},\qquad
2y^2\equiv A\pmod{p^h} \tag{8}
\]

have the same number of roots in \(\mathbb Z/p^h\mathbb Z\). In
particular, their images are exactly equal at every finite precision.

The common number of roots is

\[
\begin{cases}
p^{\lfloor h/2\rfloor},& A\equiv0\pmod{p^h},\\
2p^e,&v_p(A)=2e<h\text{ and }A/(2p^{2e})\text{ is a square modulo }p,\\
0,&\text{otherwise}.
\end{cases} \tag{9}
\]

In the middle line the normalized residue is nonzero. Its valuation and
residue do not depend on the representative chosen for \(A\) modulo
\(p^h\).

**Proof idea:** A slightly more general statement makes the mechanism
explicit. Let \(a\) be an integer with \(p\nmid a\), and let \(B\) be
an integer polynomial. Define

\[
f(t)=at+ptB(t),\qquad P(z)=f(z^2).
\]

For every \(h\ge1\), the map \(f\) is a permutation of
\(R=\mathbb Z/p^h\mathbb Z\). Indeed, since \(tB(t)\) is an integer
polynomial,

\[
f(x)-f(y)=(x-y)\bigl(a+pC(x,y)\bigr)
\]

for an integer polynomial \(C\). The second factor is a unit in \(R\),
so equality of the outputs implies equality of the inputs. A one-to-one
map on this finite ring is onto.

Moreover,

\[
f(t)=at\left(1+\frac{pB(t)}a\right),
\]

where the parenthesized unit has a square root in \(R\). To see the last
assertion without an infinite limit, start with the root 1 modulo \(p\).
If \(r_j^2\equiv u\pmod{p^j}\), choose the unique digit
\(d\pmod p\) for which

\[
(r_j+dp^j)^2\equiv u\pmod{p^{j+1}}.
\]

This digit exists and is unique because \(2r_j\) is a unit modulo \(p\).
Induction reaches every finite precision. This is the usual elementary
square-root lifting in \(1+p\mathbb Z_p\); the source is
[Conrad, Examples 2.8–2.9](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf#page=4).

For a fixed target \(A\), let \(t\) be its unique preimage under \(f\),
and let \(r\) be a square root of \(1+pB(t)/a\) in \(R\). Then
\(A/a=tr^2\). Roots of \(P(z)=A\) are exactly roots of \(z^2=t\).
Multiplication by the unit \(r\) bijects those roots with the roots of
\(ay^2=A\). This proves equality of the target fiber cardinalities, not
just equality of the images.

For (8), take \(a=2\) and \(B(t)=2+pt\). Then
\(f(t)=2(p+1)t+p^2t^2\), as required. The proof applies to every unit
perturbation \(z^2(a+pB(z^2))\), so the conclusion does not depend on the
specific quartic coefficient.

It remains to count roots of \(2y^2\equiv A\pmod{p^h}\). If the target
vanishes, the condition is \(p^{\lceil h/2\rceil}\mid y\), giving the
first line of (9). Otherwise its valuation must be even, say \(2e<h\).
Writing \(y=p^e u\) reduces the equation to

\[
2u^2\equiv A/p^{2e}\pmod{p^{h-2e}}.
\]

There are either no roots, or two simple roots, each uniquely lifted from
modulo \(p\). The variable \(u\) is considered modulo \(p^{h-e}\),
which gives \(p^e\) copies of each root at the required smaller precision.
This yields the middle line of (9).

**Back in the original variable.** After the old Wilson condition passes,
for \(K\ge3\) the number of roots of (3) modulo \(p^K\) subject to
\(p\mid w\) is \(p\) times the number in (9) with \(h=K-2\). The
extra factor comes from \(w=pz\): \(z\) ranges modulo \(p^{K-1}\),
whereas (7) only tests it modulo \(p^{K-2}\). This statement also counts
all roots when \((-2/p)=-1\). At \(K=2\), every multiple of \(p\) is
a root after the older condition passes, giving \(p\) roots.

**Relation to existing theory.** The local quadratic reduction is consistent
with the \(p\)-adic Morse lemma of Cluckers and Herremans, Lemma 3.3,
pp. 482–483. The direct finite-ring proof above specifies the coefficient,
the domain, and the number of roots for this special family; the general
Morse lemma is context, not an extra assumption. Their lemma concerns a
nondegenerate critical point in odd residue characteristic. Here
\(w\mapsto2(p+1)w^2+w^4\) on \(p\mathbb Z_p\) has its critical point
at zero, with second derivative \(4(p+1)\) a unit. [Author's full text](https://rcluckers.perso.math.cnrs.fr/prints/smf-bull-herr.pdf#page=9)

### A10.28 Exact finite counts and local measure

**Status:** derived; the written proof was refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database).
The counts in this section are consequences of A10.27, rather than a scan of factorials.

**Plain statement:** Let \(S_h\) be the number of target residues modulo
\(p^h\) that are values of \(F_p\). For every odd prime \(p\) and
\(h\ge1\),

\[
S_h=1+\frac{p-1}{2}
\sum_{e=0}^{\lfloor(h-1)/2\rfloor}p^{h-2e-1}. \tag{10}
\]

Equivalently, for \(r\ge1\) in the even case and \(r\ge0\) in the odd
case,

\[
S_{2r}=\frac{p^{2r+1}+p+2}{2(p+1)},\qquad
S_{2r+1}=\frac{p^{2r+2}+2p+1}{2(p+1)}. \tag{11}
\]

With normalized additive Haar measure on \(\mathbb Z_p\), the set of
coefficients \(A\) for which \(F_p(z)=A\) is soluble has measure

\[
\boxed{\frac{p}{2(p+1)}.} \tag{12}
\]

This is also the conditional measure of soluble coefficients \(U\) in the
single residue class \(U\equiv2\pmod p\), using
\(A=(U-2)/p-1\). It is **not** an assertion that the factorial values
\(U=n!/p\), with \(p\) and \(n\) constrained as in A10.15, have that
frequency. No equidistribution or independence assertion about those
factorial values is proved here.

**Proof idea:** By A10.27 the images are twice the square residues. Besides
zero, a square target has valuation \(2e<h\). There are

\[
\frac{\varphi(p^{h-2e})}{2}
=\frac{p-1}{2}p^{h-2e-1}
\]

such residues. These disjoint classes give (10). Summing the two finite
geometric series gives (11).

The \(p\)-adic criterion in A10.26 gives the measure directly. The set
of unit square residues has measure \((p-1)/(2p)\). Multiplication by
\(p^{2e}\) scales additive measure by \(p^{-2e}\); zero has measure
zero. Therefore the measure of all admissible targets is

\[
\sum_{e\ge0}\frac{p-1}{2p}p^{-2e}
=\frac{p-1}{2p}\frac1{1-p^{-2}}
=\frac{p}{2(p+1)}.
\]

One can obtain the same value as \(\lim_{h\to\infty}S_h/p^h\), using
(11). The affine bijection \(U\mapsto(U-2)/p-1\) takes the normalized
measure on the specified residue class to normalized measure on
\(\mathbb Z_p\), proving the conditional statement.

**What the third digit leaves undecided.** At the first normalized digit,
there are \((p-1)/2\) nonzero admissible residues and the zero residue,
so the fraction passing that digit is \((p+1)/(2p)\). Every nonzero
admissible residue lifts indefinitely; subsequent failures lie entirely in
the singular class \(A\equiv0\pmod p\). Within that class, the fraction
of coefficients soluble at every depth is exactly \(1/(2(p+1))\): the
total measure of soluble targets divisible by \(p\) is
\(1/(2p(p+1))\), and the class itself has measure \(1/p\).

These are measures in a coefficient space. They do not predict a proven
proportion among the factorial candidates or allow multiplication of
survival rates at different primes.

### A10.29 Two-method factorial comparison through 100000

**Status:** computed, with complete agreement of two independent exact methods.

The search covers all pairs with \(32\le n\le100000\), \(p\) prime,
\(p\equiv5,7\pmod8\), \(p+2\le n<2p\), and the older Wilson
condition \((n-p)!\equiv-2\pmod p\). Its counts are counts of pairs,
not distinct indices and not Brocard solutions.

| Inclusive index range | Wilson pairs | After companion norm | After third digit | After full local criterion |
| --- | ---: | ---: | ---: | ---: |
| 1001–20000 | 981 | 357 | 188 | 188 |
| 20001–100000 | 3278 | 1127 | 591 | 591 |
| 32–100000 | 4326 | 1517 | 797 | 797 |

The companion condition requires even valuations in \(p+2\) at primes
\(q\equiv3,5\pmod8\), as in A10.8. The two methods agree on every
candidate's normalized unit, exact valuation, filter outcomes and least
A10.1 prime witness. The recorded first obstruction exponent is not a
separate observation: both methods derive it from the valuation by A10.26
(valuation plus 3).

**Method A:** sieve of Eratosthenes; forward Wilson tails \(k!\equiv-2\);
direct products for \(n!/p\pmod{p^r}\); trial factorization for the companion
condition; Euler's criterion. A zero normalized digit triggers increasing
precision until the first nonzero digit is found. Positivity of \(A\),
proved in A10.26, ensures termination on these factorial inputs.

**Method B:** trial-division primality; reflected Wilson tails
\(2j!\equiv(-1)^j\), \(n=2p-1-j\); a paired Wilson block and the first
two coefficients of \(\prod_{i=1}^k(X+i)\); an exact-valuation sieve for the
companion condition; Jacobi reciprocity. Singular cases use the full exact
factorial integer, independently of method A's adaptive modular products.

There is exactly one singular Wilson pair in the full range:

\[
(n,p)=(42565,31357),\qquad v_p(A)=1,\qquad A/(2p)\equiv21896\pmod p.
\]

It passes the third digit but first fails modulo \(p^4\) in the original
quartic. Equivalently,
\((n!-p(p+2))/p^3\equiv12435\pmod p\). It already fails the companion
condition, which explains why the third-digit and full-criterion columns
coincide after that condition is imposed. There is no singular pair in the
historical range \(1001\le n\le20000\).

The historical finite counts in A10.21 are reproduced. That older claim's
additional density-zero assertion is not established by this computation;
A10.21 retains its heuristic status.

**Reproduction:**

```sh
uv run python scripts/arithmetic/exceptional_prime_lifting.py \
  --start 32 --through 100000 \
  --output docs/data/a10-exceptional-prime-lifting.json
```

Use `--rows PATH` to write the complete CSV. The compact
[report](../docs/data/a10-exceptional-prime-lifting.json) records the source
hash, finite ranges, witness histograms, singular pair, and canonical full-row
SHA-256 `72a4394941aaeb47bf0831edd2b0f0ae1b3bb8287ae9f761f47f781fed8b0913`.
The [script](../scripts/arithmetic/exceptional_prime_lifting.py) generates the
two complete tables and refuses to report success if any row differs.

### A10.30 Comparison with existing shift obstructions

**Status:** computed; the same two independent tables record the least witness.

Every one of the 4326 Wilson candidates in A10.29 has a prime \(q\le107\),
with \(q\le n\), for which both \(-p\) and \(-p-2\) are quadratic
nonresidues modulo \(q\). A10.1 therefore already excludes the configuration
\(m=w^2+p+1\). The least witness is computed with Euler's criterion in
method A and Jacobi reciprocity in method B; small cases are checked again by
explicitly enumerating square residues in the tests.

The third digit rejects 720 of the 1517 pairs that pass Wilson and the norm
condition, including 169 of 357 in the historical range. **All of these
rejections are already covered by A10.1.** The 797 pairs that pass the complete
exceptional-prime criterion are also covered by A10.1. The added exclusion
count beyond those existing shift tests is therefore zero in this range.

The singular example in A10.29 has its least shift witness at 19. These are
local obstructions to close-square configurations; they are not a new bounded
classification of all solutions to the Brocard equation.

### A10.31 Nonsingular candidates lift to every finite precision

**Plain statement:** Let \(p\) be an odd prime and \(A,a\in\mathbb Z\),
with \(p\nmid a\) and \(2a^2\equiv A\pmod p\). For every
\(k\ge0\), there is an integer \(z\equiv a\pmod p\) such that
\(F_p(z)\equiv A\pmod{p^k}\). Thus no higher power of this same prime
can reject a nonsingular third-digit survivor.

**Proof idea:** The normalized quartic has derivative \(4a\) modulo \(p\),
which is nonzero. An integer Taylor expansion constructs one successive
correction digit at a time. The implementation proves the finite simple-root
lifting lemma directly, then applies it to this quartic.

**Lean:** `Brocard.ExceptionalPrime.exceptional_nonsingular_lifts` in
[ExceptionalNonsingular.lean](../lean/Brocard/Arithmetic/ExceptionalNonsingular.lean).
Its formal conclusion is a root at each finite precision. Compatible local
roots, uniqueness, singular classification, finite fiber counts, and Haar
measure remain part of the separately reviewed written proofs.

## Research conclusion

The exceptional-prime local problem has a complete criterion. Further testing
at the same prime has a precise stopping point, and the singular case has an
explicit first possible obstruction depth. This gives a reusable local result
and a reproducible experiment. The comparison supplies no evidence of improved
finite coverage over the existing shift tests, and no global exclusion theorem
for additional Brocard indices. A continuation would need a demonstrated
interaction with independent constraints or a global size argument; repeating
nonsingular lifts cannot supply it.

## Sources and verification scope

None of these sources has a DOI except the journal article. Each cited item
was read in the linked PDF on 2026-12-09.

- Keith Conrad, *Hensel's lemma*, expository note, University of Connecticut
  (undated; retrieved 2026-12-09): Theorem 2.1 (simple-root lifting),
  Remarks 2.3–2.4 (unique lifting at each finite level, and the version over
  the integers) and Examples 2.8–2.9 (roots of elements of \(1+p\mathbb Z_p\);
  a unit is a square exactly when it is one modulo an odd \(p\)), pp. 1–4.
  [Full text](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).
- Andrew V. Sutherland (2013), *18.782 Introduction to Arithmetic Geometry,
  Lecture 8*, MIT lecture notes, 1 October 2013: Theorem 8.4, p. 2 (a
  polynomial has a root in \(\mathbb Z_p\) exactly when it has one modulo
  every power of \(p\)) and Theorem 8.8, p. 4 (Hensel's lemma).
  [Full text](https://math.mit.edu/classes/18.782/2013fa/LectureNotes8.pdf).
- Raf Cluckers and Adriaan Herremans (2007), *The fundamental theorem of
  prehomogeneous vector spaces modulo \(p^m\)* (with an appendix by F. Sato),
  Bulletin de la Société Mathématique de France 135(4), 475–494,
  [doi:10.24033/bsmf.2543](https://doi.org/10.24033/bsmf.2543): Lemma 3.3
  (Morse), pp. 482–483. The statement and the square-root change of
  coordinates in its proof were read as prior context for the local
  quadratic reduction; nothing here depends on it.
  [Author's full text](https://rcluckers.perso.math.cnrs.fr/prints/smf-bull-herr.pdf#page=9).

The algebraic specializations, finite fiber counts, and coefficient measures
are proved in this note. They are not quoted as theorems about factorials
from any of these sources. The coefficient domain in A10.26 is
\(\mathbb Z_p\), which the measure statement of A10.28 needs. The compiled
Lean statements cover A10.23–A10.25 and A10.31 only; they do not verify the
full written classification A10.26–A10.28.
