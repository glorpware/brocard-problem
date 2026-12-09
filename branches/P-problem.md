# P — The problem

For which natural numbers n is n! + 1 a perfect square? Here n! = 1·2·…·n. A pair (n, m)
with n! + 1 = m² is a **solution** (the values of m are often called Brown numbers).
The question is due to Brocard (1876, 1885) and Ramanujan (1913).

## Claims

### P The Brocard–Ramanujan conjecture

Status: conjecture. Under the project’s abc assumption, E1.1 proves finiteness. The exact classification remains open under that assumption. Unconditional finiteness also remains open. [Abc hypothesis and proof](E-geometry.md#e11-brocard-finiteness-under-abc)

Plain statement: n! + 1 is a square exactly when n is 4, 5 or 7.

Proof idea: none. The Lean file only states the conjecture; it proves nothing about it.

Lean: `Brocard.Conjecture`, the same statement as `Erdos398.erdos_398` in Google
DeepMind's Formal Conjectures.

### P1 The three known solutions

Plain statement: (4, 5), (5, 11) and (7, 71) solve n! + 1 = m².

Proof idea: evaluate both sides: 24 + 1 = 25, 120 + 1 = 121, 5040 + 1 = 5041.

Lean: `Brocard.known_solutions`.

### P2 Reported computations

The published search through n = 10⁹ is recorded in P2.1. In 2020, Epstein and
Glickman reported finding no further solutions among the first 10¹⁵ inputs. Their
larger range retains heuristic status here. The full searches have not been rerun
in this repository. [Epstein–Glickman, Findings](https://github.com/jhg023/brocard#findings)

### P2.1 Published search through n = 10⁹

Berndt and Galway (2000, p. 41) report that the only positive integers n ≤ 10⁹
for which n! + 1 is a square are 4, 5 and 7. Status: published.

They tested n! + 1 modulo the first forty primes greater than 10⁹. A square must
have Legendre symbol 0 or 1 at every one of those primes. Only 4, 5 and 7 passed
all forty tests, and P1 supplies their square roots. C5.6 uses this finite range
after excluding larger starting indices for gaps two and four.
[Berndt–Galway (L05)](https://doi.org/10.1023/A:1009873805276)

### P3 No other solution up to n = 1000

Plain statement: for n ≤ 1000, n! + 1 = m² holds exactly for the pairs (4, 5), (5, 11)
and (7, 71).

Proof idea: for each n a program proposes r, the integer square root of n! + 1. Lean's
kernel then checks r² < n! + 1 < (r + 1)² for every n other than 4, 5, 7, which shows
n! + 1 is not a square. The three solutions give the other direction.

Lean: `Brocard.pairs_up_to_1000`.

<a id="p4-proof"></a>

### P4 Exact solution pairs through n = 100000

Plain statement: For natural numbers $n\le100000$ and $m$, the equation $n!+1=m^2$ holds
exactly at $(4,5)$, $(5,11)$ and $(7,71)$.

Proof idea: Use 17 fixed primes above 100000, each congruent to 3 modulo 4.
Let $M$ be their product. Starting from $1!=1$, the checker maintains
$f=n!\bmod M$ by multiplying by $n+1$ and reducing modulo $M$ at each step.
For every index in $1,\ldots,100000$ other than 4, 5 and 7, a certificate
specifies one of the primes $p$ and an integer $w$. The checker verifies
$w\not\equiv0\pmod p$ and $f+1+w^2\equiv0\pmod p$. P4.1 then excludes
every possible natural square root at that index.

The certificate generator packs the prime choice and witness for 100 consecutive
indices into each block. The kernel checks all 1000 blocks in groups of ten
and verifies the factorial residue at each block boundary. P3 covers $n=0$
and supplies the exact square roots at 4, 5 and 7. The upper endpoint 100000
is included.

Lean: `Brocard.pairs_up_to_100000`. [Proof source](../lean/Brocard/Problem/CertifiedSieve.lean)

A single-threaded compile of this module with Lean 4.24.0 and cached dependencies
took 92.5 seconds and used 5.44 GiB of peak resident memory.

B3.3 records how far above each excluded index a witnessing prime can first occur.
[Moving-prime computations](B-modular.md)

### P4.1 A negative-square certificate

Plain statement: Let $p$ be a prime congruent to 3 modulo 4, let $p\mid M$, and suppose
$n!\bmod M=f$. If $p\nmid w$ and $f+1+w^2\equiv0\pmod p$, then
$n!+1$ has no natural square root.

Proof idea: Any putative root $m$ would
satisfy $m^2\equiv-w^2\pmod p$. Dividing by the nonzero square $w^2$
would make $-1$ a square modulo $p$, which is impossible for these primes.

Lean: `Brocard.modular_negative_square_excludes`. [Proof source](../lean/Brocard/Problem/ModularInterval.lean)

[Dependency tree for exact classification](../docs/brocard-proof-tree.md)
