# Independent hostile review: rational 2-isogeny discriminant maximum

**Verdict: PASSED within the exact scope below.**

Review date: 2026-12-10. The reviewer independently reconstructed the
quotient sequence and local valuations before reading the completed proof,
inspected the cited primary sources, checked the final written inequalities,
read both Python implementations, and reran the stated finite experiment.
This is a mathematical and reproducibility review, not a Lean certification.

No invalid inference remains in the reviewed mathematical claims. The
universal claim of four, six or eight *distinct* rational isomorphism classes
was deliberately removed from this note: its theorem now asserts an
exhaustive list of models sufficient to compute the maximum. The finite
experiment does establish those vertex counts for its explicitly bounded
input set. These are different scopes.

## 1. Reviewed scope and exact versions

The review covers the following assertions.

1. For all positive consecutive integers `a,b=a+1` with `v_2(ab)>=5`,
   the signed even root `A=a` or `A=-b` defines the semistable starting
   curve. Every curve reached by rational degree-two isogenies has conductor
   `rad(ab)`.
2. The displayed initial, square-factor and fourth-power-factor models
   exhaust this rational degree-two component, with quadratic twists
   transported as specified in the proof. No further continuation is
   possible after the fourth-power stage.
3. Formula (5) gives the exact maximum absolute minimal discriminant,
   including the required maxima over earlier levels for odd parameters.
4. The uniform bounds with exponents `5/2`, `11/4` and `23/8`, and lower
   constants `2^-10`, `2^-21` and `2^-35`, hold on their stated strata.
   Their interpretation as optimal structural exponents concerns the
   larger consecutive-factor family, not an assertion that infinitely
   many factorial solutions exist.
5. The exponent-seven Szpiro benchmarks in the verification document
   follow under the expressly stated uniform numerical hypotheses on
   the relevant maximizing curves.
6. The two exact programs reproduce the reported 3,530-case experiment,
   canonical-row hash, stored summaries and negative controls.

These correspond to registered statements **E3.20** (exact maximum and
closure), **E3.21** (structural exponents), **E3.22** (conditional numerical
benchmarks), and **E3.23** (finite computation). The raw polynomial
identities described by **E3.24** were also checked as ordinary algebra;
their proposed Lean implementation remains unbuilt and is not certified
by this review. The newly inserted registry summaries were inspected and
do not enlarge the proofs' scope.

The reviewed bytes have the following SHA-256 digests. A later edit changes
the version identified by this review even when that edit is only metadata.

| File | SHA-256 |
| --- | --- |
| `branches/E-frey-two-isogeny-optimality.md` | `c4bd5cf7896b3003f7fa16d24a1d0c121fcdef3ac477e33507e37ceec8ddd741` |
| `docs/research/E3-two-isogeny-verification.md` | `3fcf2be76df93f14f91237a3940df79dffb67b12a32a506f08dde55b73c28ae4` |
| `scripts/geometry/frey_two_isogeny.py` | `51be66c8ce10c1011825b6cfc22cddb48c932234e5f0ba9f82c913c7466b235b` |
| `scripts/geometry/verify_frey_two_isogeny.py` | `80f01ef0b84fb003b597dcff492d175a98c4dab58d16ccb7fa2c62e90abac21d` |
| `docs/data/E3-two-isogeny-catalogue.json` | `0aa74478547bc0e846d1191415b03328860eb12074489d80f084889d928393ac` |
| `docs/data/E3-two-isogeny-verifier.json` | `94edc4ed54c537a36a3ccbc4c5561dbbc8629affc82941fcd9a6443f5f7fb3d9` |

After the pass was recorded, four status/provenance paragraphs in the two
documents were updated. The reviewer inspected them and reversed those
exact text substitutions in memory: both reconstructed documents matched
their previously reviewed SHA-256 digests. Thus no other document content
changed. The two programs and two JSON summaries retain their earlier
hashes. The newly reported repository-maintenance and SQLite gates were
not rerun by this reviewer and do not enlarge this review's scope.

The no-odd-isogeny extension, optimization over the entire rational isogeny
class, arbitrary curves with this conductor, and arbitrary twists are
outside this review. The complementary branch's coordination reservation
does not supply a theorem dependency here. The existing P4 finite Brocard
certification was not rerun, and no new Lean source was compiled or
axiom-audited by this reviewer. Repository reconstruction and publication
claims are also outside the mathematical review.

## 2. Independent mathematical audit

### Quantifiers, sign and semistability

The domain excludes the singular parameters and supplies the required
dyadic divisibility. A hypothetical factorial solution with `n>=8` satisfies
this domain because `v_2(n!/4)>=5`. The final note explicitly chooses the
positive integer roots `t` and `s`; this matters because the displayed
discriminant formulas and the estimates `t>=8`, `s>=4` use those signs.

For odd `a`, twisting the positive-root curve by `-1` and translating its
coordinate by one gives the signed even model. Twisting transports rational
order-two kernels and preserves `j`. It does not justify using the raw
minimal discriminant of an arbitrary twist. The note correctly applies
`|Delta_min|=denominator(j)` only to the actual semistable component.

The quotient formula and invariants were independently expanded. The two
additional minimal integral models in Section 1.2 also give the stated
`c4` and discriminants. At primes dividing `ab`, their `c4` values are
units, including at two. Thus the four initial absolute minimal
discriminants are indeed

\[
\frac{(EO)^2}{2^8},\qquad
\frac{EO}{2^4},\qquad
\frac{EO^4}{2^4},\qquad
\frac{E^4O}{2^{16}}.
\]

Conductor invariance and preservation of multiplicative reduction are
supported by Dokchitser--Dokchitser, Section 1.1 and Theorem 5.4(4), with
the Tate-module argument in its proof. Their Theorem 2.2 supplies the
universal degree-two quotient, and Theorem 5.1(2) supplies the multiplicative
discriminant relation. The earlier citation to Theorem 1.1 was corrected;
that theorem alone concerns a discriminant ratio modulo powers.

Source inspected: [Dokchitser--Dokchitser, arXiv:1208.5519v4](https://arxiv.org/pdf/1208.5519).

### Closure and the terminal obstruction

The extra quadratic discriminants at the three initial quotient curves
are `-16a`, `16ab` and `16b`. The negative case is impossible, and a
product of two positive consecutive integers is not a square. Hence only
the upper factor being square permits continuation.

At `b=t^2`, the translated parent coefficients governing the two new
quotients are `-4t(t-1)^2` and `4t(t+1)^2`. Only the second can continue,
and it does so precisely when `t` is square. At `t=s^2`, the analogous
coefficients are `-BD` and `CD`. The remaining condition is exactly

\[
w^2=2s(s^2+1).
\]

The substitution `(X,Y)=(2s,2w)` gives `Y^2=X^3+4X`. Conrad's proved
Corollary 3.18 excludes such a point for `s>1`. The alternative map to
`Y^2=X^3-X` and the rational triangle of area one also checks algebraically.
There is no finite-search assumption in this endpoint argument.

Source inspected: [Keith Conrad, Proofs by Descent, Corollaries 3.18 and 3.19](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/descent.pdf).

Every nonzero rational order-two point has been accounted for at each
listed model; a dual kernel returns to its predecessor up to rational
isomorphism. This proves the exhaustion needed for the maximum. It does
not require asserting that all listed classes are distinct. The standard
T4/T6/T8 graph discussion was inspected as context, but is not used to
silently enlarge the final theorem's cardinality scope.

Source inspected: [Chiloyan--Lozano-Robledo, arXiv:2001.05616v3, Section 6](https://arxiv.org/pdf/2001.05616).

### Dyadic cancellation and exact maxima

The potentially delicate dyadic cancellations are correct. In the odd
cases, let `U` be the member of `{t-1,t+1}` or `{s-1,s+1}` with the higher
two-adic valuation, and `V` the other member.

| Stage | Parameter condition | Raw `v_2(c4)` | Absolute minimal discriminants of the two new models |
| --- | --- | --- | --- |
| Square | `t` even | `4,4` | `t(t-1)^2(t+1)^8/4` and its swapped-factor counterpart |
| Square | `t` odd, `16|U`, `v_2(V)=1` | `8,12` | `tU^2V^8/2^14`, `tU^8V^2/2^26` |
| Fourth | `s` even | `4,4` | `s(s^2+1)(s-1)^4(s+1)^16/2` and its swapped-factor counterpart |
| Fourth | `s` odd, `8|U`, `v_2(V)=1` | `12,16` | `s(s^2+1)U^4V^16/2^25`, `s(s^2+1)U^16V^4/2^37` |

For the fourth-power case, the identity
`C^2+14CD+D^2=B^2+16CD` resolves the cancellation in the larger raw
`c4` valuation. The proof now explicitly checks every possible odd prime
dividing the new discriminants; no odd cancellation remains. All formulas
therefore follow from the denominator of `j`, including at two.

The ratios used to select the larger new value are correct. The comparison
with earlier levels is indispensable for odd parameters. In particular,
`A=224` gives `M0=35880468750` and `M1=345888060`, so selecting the deepest
new curve as the maximum would fail. Conversely, `A=-64` gives an actual
gain from `63011844` to `4218578658`. These examples are controls in the
larger family, not Brocard solution indices.

### Structural exponents and numerical consequences

The upper and lower estimates in Theorem 2 were checked as inequalities
for the full parameter ranges, not inferred from sampled values. The
positive minimum parameters and parity restrictions justify all endpoint
estimates. The integer comparisons used in those estimates were also
executed exactly. The unbounded examples in each stratum establish the
stated structural interpretation; they make no claim about unbounded
families of factorial solutions.

For the numerical corollary, the square comparison is obtained by raising
`(10^5/3)^(11/4)/4^7>10^8` to the fourth power. The fourth-power comparison
is obtained by raising
`(10^5/3)^(23/8)/4^7>10^(351/40)` to the fortieth power. The displayed
integer exponents are correct in both cases.

At the square endpoint, `n>=100001` supplies an extra factor of `10^8`,
which exceeds `2^21`. At the fourth-power endpoint, the exponent is at
least `877500`; the margin above `875000` absorbs `2^35`. Thus the
benchmarks `K<=10^800000` and `K<=10^875000` imply precisely the stated
subclass exclusions, conditional on the uniform exponent-seven Szpiro
inequalities. No such numerical Szpiro constant is proved or tacitly
imported by the argument.

## 3. Reproduction actually performed

The following commands were executed independently from the repository
root. Both Python commands and both byte comparisons exited with status
zero.

```sh
python3 -I scripts/geometry/frey_two_isogeny.py --output /tmp/referee-frey-catalogue.json
python3 -I scripts/geometry/verify_frey_two_isogeny.py --output /tmp/referee-frey-verifier.json --check-producer /tmp/referee-frey-catalogue.json
cmp /tmp/referee-frey-catalogue.json docs/data/E3-two-isogeny-catalogue.json
cmp /tmp/referee-frey-verifier.json docs/data/E3-two-isogeny-verifier.json
```

The reproduced input counts are 491 nonsquare, 992 square but not
fourth-power, and 2,047 fourth-power cases, totaling 3,530. The canonical
row hash is

```text
f70e44f3dc7f2e8594a9f2f975508536e9e728536d59c53d23997d7959e41d00
```

Code inspection confirmed that the verifier exhausts its queue before
checking the predicted count, enumerates every rational root of each
integral monic cubic, and uses an exact rational-isomorphism test rather
than identifying curves solely by their `j`-invariants. The support test
and the edge identity `D1*D2=gcd(D1,D2)^3` correctly check the claimed
finite conductor support and local degree-two discriminant relations.

All seven persistent negative controls passed: recognition of the dual
composition, rejection of both the `2` and `-1` twists as rationally
isomorphic, rejection of corrupted counts, hashes and example maxima,
and preservation of the source fixture. These runs support the finite
claims only; the unrestricted exhaustion and maximum rest on the proof.

## 4. Issues resolved during review

- The distinction between an exhaustive model list and a universal
  count of distinct rational isomorphism classes is now explicit.
- The fourth-power calculation now includes the missing odd-prime
  `c4` unit argument.
- The terminal Fermat obstruction now cites a directly applicable,
  proved rational-point classification.
- The conductor citation was narrowed to the relevant local-invariant
  statements and their proof.
- Positive integer square and fourth roots are now specified wherever
  their signs are used.

There is no outstanding mathematical blocker for the reviewed scope.
