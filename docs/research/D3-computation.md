# D3.6 — Exact Padé triples and reciprocal certificates

**Date:** 2026-12-10. **Status:** computed. Two exact implementations
agree on every record of the specified grids. All programs, proofs and
reviews were produced by AI; no human validation is recorded.

## Question and research selection

The [original D3 notes](../../branches/D-approximation.md) give an example
in which the Wronskian changes sign and ask whether a local result survives.
The [branch inventory at selection](../data/D3-branch-reservation.json)
contains 22 GitHub heads including main. No D3 branch was present; the
existing C5 branch concerns counts and prescribed solution gaps. Named
empty reservations were treated as occupied. The D3 remote branch was
created and read back at the unmodified main commit
560e24a4f789da5a76ce2b73696b039e8d1effcf before research edits.
The independent local clone has shallow history; the observed branch tips
were checked against GitHub. The inventory describes that snapshot only.

This direction has a concrete success criterion: give a usable interval or
an obstruction, then test whether it controls the determinant actually used
in the counting argument. The [basis theorem](D3-local-wronskians-theory.md)
and [selected determinant theorem](D3-pade-determinant.md) address
different matrices. The [leading-coefficient argument](D3-arithmetic-exceptions.md)
adds a divisibility restriction. None assumes abc.

## Results

For each odd pair $1\le A<B\le9$ and each integer degree $0\le d\le6$,
solve for $P_0,P_1,P_2$ with degrees at most $d$ and
$\operatorname{ord} _ 0(P_0+P_1 f_A+P_2 f_B)\ge3d+2$. The odd indices
correspond to the even offsets $\beta_i=J_i+1$ in the quadratic
specialization of [Bui–Pratt–Zaharescu, Lemma 3.3](https://arxiv.org/html/2204.08423v1#S3).
All ten pairs and all seven degrees are included, without filtering
by known solution gaps or by outcome. Some degrees are below the
sufficient theoretical threshold $d\ge B-1$; the verifier checks the
three nonzero components directly.

| Check | Padé triples | Degree-one basis |
|---|---:|---:|
| Parameter configurations | 70 | 9 |
| Independent polynomial identity evaluations | 1,960 | 225 |
| Taylor coefficients of the selected form checked | 840 | — |
| Independent full-row-rank minor checks | 70 | — |
| Translated positive tails | 70 | 9 |
| Integers checked before the tail | 50 | 14 |
| Integer reciprocal zeros in the regular range | 0 | 0 |

All 70 Padé systems have nullity one. All three components have exact
degree $d$, and the form order is exactly $3d+2$. The determinant numerator
has order $3d$ at zero. After removing it, all 70 residuals attain degree
$2B-3$. This is explained by [D3.10](D3-arithmetic-exceptions.md).
For every one of the 70 resulting triples, $\Delta_B(1/n)\ne0$ for
**every integer $n>B$**. This covers an infinite set of evaluation
points for each of finitely many triples.

The basis certificates cover $J=3,\ldots,11$. The first positive
translations used are $13,7,7,8,9,9,10,11,12$. For $J=3,\ldots,7$
the numerator is negative at the preceding regular reciprocal, giving
the sharpness argument by continuity. For $J=8,\ldots,11$ the previous
reciprocal is the pole $1/J$; the stored preceding value evaluates only
the numerator polynomial. An interval can contain a real zero even
when none of its integer reciprocal points is a zero.

### Coefficient sizes

For each degree the table gives the range, over the ten pairs, of the
bit length of the largest absolute coefficient in the primitive integer
triple. This finite observation does not estimate asymptotic growth.

| Degree | Minimum bits | Maximum bits | Prefix evaluations | Largest tail start |
|---:|---:|---:|---:|---:|
| 0 | 2 | 6 | 0 | 10 |
| 1 | 11 | 31 | 1 | 10 |
| 2 | 21 | 73 | 29 | 33 |
| 3 | 38 | 120 | 13 | 15 |
| 4 | 55 | 180 | 4 | 11 |
| 5 | 74 | 249 | 2 | 10 |
| 6 | 97 | 322 | 1 | 10 |

### Worked example: $A=1,B=3,d=2$

The primitive solution, with its first nonzero coefficient positive, is

$$
\begin{aligned}
P_0&=1355640-885653z+58761z^2,\\
P_1&=-1476736+1881472z-334256z^2,\\
P_2&=121096-620739z+781984z^2.
\end{aligned}
$$

The form has order eight and $\mathcal N$ has order six. After removing
the origin power and the content 672, the residual is

$$
H(z)=3229641619034357-7939245696998425z
 +1729197515988696z^2+4936859129135232z^3.
$$

For $G(x)=x^3H(1/x)$ the coefficients of $G(4+y)$ in ascending order
are $91522781659314064$, $93238029653650432$, $30816453731413859$,
and $3229641619034357$. They are positive. Consequently $G(n)>0$
for every real $n\ge4$. There is no missing integer between the largest
pole index 3 and this tail.

## Why the checks are sufficient

The [generator](../../scripts/approximation/pade_certificates.py) uses
the differential equation $2Q_Jf_J'+Q_J'f_J=0$ to obtain Taylor
coefficients. It solves the homogeneous equations over the rationals,
clears denominators and divides by the integer content. For the three
columns it starts with $C_{0,i}=P_i$ and uses

$$
C_{r+1,i}=2Q_B C_{r,i}'-
 \left(2rQ_B'+Q_B Q_{J_i}'/Q_{J_i}\right)C_{r,i}.
$$

Rows 0 through 2 have determinant $8Q_B^3 W/(f_Af_B)$.
Exact polynomial division by $Q_B$ gives the stored integral numerator
$\mathcal N$. The reported residual is primitive, with positive constant
coefficient, after all powers of $z$ are removed. On this grid the number
of powers is exactly $m-2$. The degree-one generator uses the derivative
recurrence for $f_J$ and the fourth-Wronskian identity separately.

The [independent verifier](../../scripts/approximation/pade_verify.py)
does not import the generator. Around a rational regular point $a$ it
uses the product of the series

$$
\sum_{r\ge0}\frac{\binom{2r}{r}}{4^r}
 \left(\frac{j}{1-ja}\right)^r t^r
$$

for the normalized factors of $f_J(a+t)/f_J(a)$. It multiplies by
the translated polynomial and computes the derivative determinant by
rational elimination. At zero it checks the Taylor constraints, the
first nonzero coefficient, and a nonzero maximal minor of each system.
The nonzero vector and this minor together establish nullity one.

The generic cleared determinant has degree at most $3d+3(B-1)$ before
any pole cancellation, by the row degrees. Comparing it with
$Q_B\mathcal N$ at that bound plus one distinct points
$0,-1,-2,\ldots$ determines the entire polynomial. All points are
regular. This check does not assume the improved degree bound. The
degree-one numerator has degree at most $4(J-1)$ by the explicit
moment formula and is checked in the same way at $4(J-1)+1$ points.

For a residual $H$ of degree $e$ with positive constant term, reverse
the coefficients to obtain $G(x)=x^eH(1/x)$. The generator finds a
threshold $t>B$ where $G(t+y)$ has nonnegative coefficients and
positive constant term. Such thresholds exist because the leading
coefficient of $G$ is positive. They persist under further positive
translation by the binomial theorem. The verifier recomputes every
translated coefficient and checks the remaining integers $B<n<t$
exhaustively. The generator refuses an excessively long prefix instead of
silently truncating it. The same procedure applies with $J$ in place of
$B$ for the basis data. All arithmetic is exact.

## Verification boundaries

The two [written](D3-local-referee.md) [referee reports](D3-determinant-referee.md)
record independent AI review of the unrestricted arguments and corrections.
The [Lean source](../../lean/PadeLocalCertificates.lean) imports only Init.
Lean 4.24.0 compiled it and audited seven integer auxiliary statements.
Only standard axioms occur in the [audit output](../data/D3-lean-audit.txt).
It is a standalone file outside the project-wide build. Earlier Mathlib
import probes timed out in this checkout; no full Lean project rebuild
or project-wide audit is claimed. None of the analytic results is assigned
formalized status. The auxiliary source does not prove the Wronskian
identification, all real intervals, or the general Padé theorem.

The repository's Python project check passed with zero errors or warnings;
284 tests passed, including five D3 tests. Ruff lint and formatting passed
and strict mypy checked 123 source files. The coefficient-height issue
remains open: the maximal-order determinant bound alone does not improve
the Brocard counting exponent. No other solution index is excluded here.

## Reproduction

Run from the repository root. Both research programs use only the Python
standard library. The verification commands expect the complete committed
grids. The generator also accepts `--first A --last B --degree d` for
exploratory single records; those are outside the certified dataset.

```sh
python3 scripts/approximation/pade_certificates.py --max-index 9 --max-degree 6 --output /tmp/D3-pade.json
python3 scripts/approximation/pade_certificates.py --degree-one --output /tmp/D3-degree-one.json
cmp /tmp/D3-pade.json docs/data/D3-pade-certificates.json
cmp /tmp/D3-degree-one.json docs/data/D3-degree-one-certificates.json
python3 scripts/approximation/pade_verify.py self-check
python3 scripts/approximation/pade_verify.py verify-dataset docs/data/D3-pade-certificates.json
python3 scripts/approximation/pade_verify.py verify-degree-one docs/data/D3-degree-one-certificates.json
python3 -I scripts/check.py
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run mypy
lean -j1 -o /tmp/PadeLocalCertificates.olean lean/PadeLocalCertificates.lean
```

Use the pinned Lean 4.24.0 executable for the final line. The original
run used the matching Python 3.14.6 development environment and the
repository-pinned versions of the testing and checking tools.

| File | SHA-256 |
|---|---|
| [70 triples](../data/D3-pade-certificates.json) | `b3f85197ccbed40e620482fd69303b9115f03442e0b7b1865217d6867f027b70` |
| [Nine intervals](../data/D3-degree-one-certificates.json) | `89c22b709b175c4e96d12505f47a85516d9810ab266f3d30d02ee0e2e381f62a` |
| [Lean source](../../lean/PadeLocalCertificates.lean) | `bc228aa77e42c2215e7642afd9329e2d2cfed6858adac1fbff4e0a9e6bbd1e1f` |
