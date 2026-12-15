# Local squares, singular lifts, and the first prime interval

**Integration note, 10 December 2026.** These written proofs and exact certificates
repair the first-interval proposal in the July conversation and extend the existing
Wilson sieve. They do not establish a new solution bound. The mathematical claims
have no abc dependency. Lean proofs below cover the local criterion, smooth moduli,
the three counterexamples and the two cubic examples.

## Every old prime remains locally soluble

### B1.2 All moduli supported on primes at most the index

**Plain statement:** For every $n\ge4$ and every positive modulus $Q$ whose prime
divisors are at most $n$, the residue $n!+1\bmod Q$ is a square. There is no upper
bound on the exponents in $Q$. Equivalently, $n!+1$ is a square in $\mathbb Z_p$
for every prime $p\le n$.

**Proof idea:** Put $A=n!+1$. For an odd $p\le n$, the roots $\pm1$ modulo $p$
are simple. Given $x_j^2\equiv A\pmod {p^j}$, choose $t\pmod p$ such that

$$
2x_jt\equiv\frac{A-x_j^2}{p^j}\pmod p.
$$

The coefficient is invertible, so $x_{j+1}=x_j+t p^j$ is a compatible root at the
next precision. At 2, $A\equiv1\pmod8$. For $j\ge3$, changing an odd root by
$0$ or $2^{j-1}$ preserves its square modulo $2^j$ and selects the required next
square bit. These choices yield a convergent sequence of roots in $\mathbb Z_2$.
The Chinese remainder theorem then combines roots at the prime-power factors of
$Q$.

This strengthens [B1.1](B-modular.md#b11-a-fixed-modulus-stops-excluding): $Q$ may
vary with $n$ and need not divide $n!$. It does not exclude methods that also impose
an upper bound on one common integer root or retain the complete factorial block
allocation. Those global requirements are the content of the
[prime-prefix approach](R-prime-prefix-roots.md).

In particular, $x^2\equiv n!+1\pmod {n!\operatorname{rad}(n!)}$ always has roots.
It has $2^{\pi(n)+1}$ roots: two at every odd prime power and four at the 2-power.
The possible obstruction in that formulation concerns the least positive
representative, not local existence.

**Lean:** [`Brocard.LocalSquares.smooth_local_squares`](../lean/Brocard/Modular/SmoothLocalSquares.lean) constructs roots in the p-adic integers and reduces them at any finite precision before combining them by the Chinese remainder theorem.

## The proposed first-interval theorem is refuted

### B3.16 Universal first-interval obstruction

**Plain statement:** The assertion that every $n\ge8$ has a prime $n<p\le2n$
at which $n!+1$ is nonsquare, with an optional failed $p^2$ lift in the zero
case, is false. The stronger version permitting arbitrary prime powers in that
interval is also false.

**Proof idea:** B3.18 supplies the explicit counterexamples $n=12,15,23$.
At those indices every allowed prime admits all lifts, and Chinese remaindering
handles any product of them. This refutes the universal assertion. It neither
proves nor refutes an eventual assertion with a larger specified cutoff.

## The complete odd-prime lifting test

### B3.17 The valuation and unit both matter

**Plain statement:** Let $A>0$ and let $p$ be an odd prime. Write $A=p^v u$ with
$p\nmid u$. Then $A$ is a square modulo every power of $p$ exactly when $v$ is
even and $u$ is a nonzero square modulo $p$. If either condition fails, the first
obstructing modulus is exactly $p^{v+1}$.

**Proof idea:** A square has even valuation. After removing that valuation, its
unit is a square modulo $p$. Conversely, a root of $u\bmod p$ is simple and lifts
at every precision; multiplication by $p^{v/2}$ gives roots of $A$ when $v$ is
even. Every exponent $j\le v$ sees the zero square. At exponent $v+1$, an odd $v$
cannot equal the valuation of a square. If $v$ is even, dividing a putative square
congruence by $p^v$ would make $u$ a square modulo $p$.

Thus a nonzero square residue modulo $p$ can never be rejected by further lifting
at that prime. Additional obstruction is possible only in the zero-residue branch.
The requirement $p^2\mid A$ does not finish that branch: it controls neither the
parity of the full valuation nor the final unit.

**Lean:** [`Brocard.LocalSquares.odd_prime_square_depth`](../lean/Brocard/Modular/OddPrimeSquareDepth.lean) includes the equivalence at each precision, including the first failing one.

### B3.20 Cubic obstruction after removing a prime square

**Plain statement:** If $p$ is prime, $A\equiv p^2u\pmod {p^3}$ and $u$ is a
nonsquare modulo $p$, then no square is congruent to $A$ modulo $p^3$. In
particular $A$ is not an integer square. This implication does not require an
assumption about whether $p$ divides $u$; the nonsquare premise already excludes
the zero residue.

**Proof idea:** A putative congruence $m^2\equiv p^2u\pmod {p^3}$ first gives
$p\mid m$. Write $m=pw$ and cancel $p^2$ from both sides and the modulus. Then
$w^2\equiv u\pmod p$, a contradiction.

The two factorial examples are

$$
23!+1\equiv19\cdot47^2\pmod {47^3},\qquad
 19^{23}\equiv-1\pmod {47},
$$

and

$$
562!+1\equiv290\cdot563^2\pmod {563^3},\qquad
 290^{281}\equiv-1\pmod {563}.
$$

Both numbers therefore pass the square of the displayed prime and fail its cube.
The second example is also a Wilson-prime case: $p=n+1=563$.

**Lean:** `Brocard.LocalSquares.cubic_obstruction_and_controls`
combines the general cubic implication with both exact factorial certificates.
B3.17 and B1.2 have separate proofs. [Original verification record](../docs/research/B3-R4-H5-integration-2026-12-10.md#integration-validation).
[Proof source](../lean/Brocard/Modular/PrimeCubicUnit.lean).

## Three indices survive all first-interval prime powers

### B3.18 Nonsquares invisible to every $2n$-smooth modulus

**Plain statement:** At each of $n=12,15,23$, $n!+1$ is a nonsquare integer but is
a square modulo every positive modulus all of whose prime divisors are at most
$2n$. Consequently the universal first-interval obstruction proposed in the July
conversation is false even after allowing arbitrarily high prime powers.

**Proof idea:** B1.2 handles the primes at most $n$. The following is the complete
table for primes in $(n,2n]$:

| $n$ | $p$ | $(n!+1)\bmod p$ | A square root modulo $p$ |
|---:|---:|---:|---:|
| 12 | 13 | 0 | handled below |
| 12 | 17 | 13 | 8 |
| 12 | 19 | 11 | 7 |
| 12 | 23 | 13 | 6 |
| 15 | 17 | 2 | 6 |
| 15 | 19 | 17 | 6 |
| 15 | 23 | 9 | 3 |
| 15 | 29 | 7 | 6 |
| 23 | 29 | 23 | 9 |
| 23 | 31 | 20 | 12 |
| 23 | 37 | 25 | 5 |
| 23 | 41 | 23 | 8 |
| 23 | 43 | 11 | 21 |

Every nonzero root is simple and lifts. In the one zero case,

$$
12!+1=13^2\cdot2\thinspace834\thinspace329,\qquad2\thinspace834\thinspace329\equiv4\pmod {13}.
$$

Thus B3.17 also gives roots at every power of 13. Chinese remaindering proves
the assertion for every allowed composite modulus.

Nonsquareness is certified by primes outside the permitted support:

$$
12!+1\equiv17\pmod {29},\qquad17^{14}\equiv-1\pmod {29},
$$

$$
15!+1\equiv19\pmod {37},\qquad19^{18}\equiv-1\pmod {37},
$$

$$
23!+1\equiv39\pmod {59},\qquad39^{29}\equiv-1\pmod {59}.
$$

These examples disprove the assertion quantified over **all** $n\ge8$. They do not decide an
eventual version with an independently justified larger cutoff.

**Lean:** [`Brocard.LocalSquares.first_interval_counterexamples`](../lean/Brocard/Modular/FirstIntervalCounterexamples.lean) checks the finite residues in the kernel and treats the allowed exponents universally.

## Exact finite profile

### B3.19 Local tests through 1000

**Plain statement:** Two independent integer algorithms agree on all 72,576 pairs
$(n,p)$ with $8\le n\le1000$ and $n<p\le2n$. The indices that pass every
prime test are $12,14,15,23$. Testing every prime square leaves $12,15,23$;
the complete all-power criterion leaves exactly those same three indices.

**Proof idea:** The first method evaluates exact factorial integers, enumerates
primes by Eratosthenes and evaluates Euler's criterion after removing all powers
of the prime. The second uses trial primality, Wilson complementary factorials,
explicit square-residue sets and adaptively increased factorial products modulo
$p^j$. They agree on the residue, full valuation, unit character, first failing
power and complete per-index profile.

Of the 268 zero residues, 266 have valuation one. The two exceptions are
$(12,13)$, which has a square unit, and $(562,563)$, which has a nonsquare unit.
The complete lifting criterion supplies a valid new certificate at the latter
pair without eliminating an additional surviving index in this range.

The canonical profile rows have SHA-256
`224101cc29ebb40d52f68d9248393c6ef88c73655edf474709b0b91559e2fc61`.
The computation is a bounded audit of the local methods; it does not extend the
published global search range. Run from the repository root:

```sh
uv run python scripts/modular/local_square_audit.py --limit 1000 --output docs/data/b3-local-square-audit-1000.json
```

The recorded result is
[`docs/data/b3-local-square-audit-1000.json`](../docs/data/b3-local-square-audit-1000.json).
The independent-profile checks use explicit failures, so they remain active even
under Python's `-O` option.

## Cancellation and quantifier controls

The exact Wilson expression is

$$
t^2(n!+1)\equiv t\bigl(t+(-1)^k\bigr)\pmod p,
 \quad p=n+k,\quad t=(k-1)!.
$$

Replacing its right side by a squarefree representative is valid only when the
removed square factor is invertible modulo $p$. At $k=6$, the expression is
$120\cdot121=30\cdot22^2$. Cancelling the last square at $p=11$ would falsely
reject the known solution $5!+1=11^2$. This exception is already stated in
[B3](B-modular.md#b3-wilson-reduction-at-a-prime-above-the-index).

For fixed $n$, the character numerator $n!+1$ is fixed. The tail expression is
an evaluation method. An unrestricted nonresidue witness exists exactly when the
integer is nonsquare; witness bounds conditional on nonsquareness do not establish
that premise. The first-prime-base order also differs from numerical modulus
order: at $n=23$, the base 47 fails at $47^3$, whereas the smaller modulus 59
already supplies a nonresidue certificate.
