# P — The problem

For which natural numbers n is n! + 1 a perfect square? Here n! = 1·2·…·n. A pair (n, m)
with n! + 1 = m² is a **solution** (the values of m are often called Brown numbers).
The question is due to Brocard (1876, 1885) and Ramanujan (1913).

## Claims

### P The Brocard–Ramanujan conjecture

The registry keeps P as the conjecture statement. In a [separate Lean
4.36.0 build](../docs/research/height-verification.md), [E8.21](E8-conditional-height.md#e821-the-final-classification)
proves the classification using the cyclic estimate from the OpenAI Math
release. This proof has no abc hypothesis. [E1.1](E-geometry.md#e11-brocard-finiteness-under-abc)
gives a different finiteness argument under ordinary abc.

Plain statement: n! + 1 is a square exactly when n is 4, 5 or 7.

Proof idea: [E8](E8-conditional-height.md#e8-the-classification) reduces
the problem to the height bound H with a factorial estimate and P4.
[E8.1](E8-conditional-height.md#e81-the-height-input) supplies H.
The file registered here only gives the target definition.

Lean: `Brocard.Conjecture`, the same statement as `Erdos398.erdos_398` in Google
DeepMind's Formal Conjectures.

### P1 The three known solutions

Plain statement: (4, 5), (5, 11) and (7, 71) solve n! + 1 = m².

Proof idea: evaluate both sides: 24 + 1 = 25, 120 + 1 = 121, 5040 + 1 = 5041.

Lean: `Brocard.known_solutions`.

### P2 Reported computations

The published search through n = 10⁹ is recorded in P2.1. In 2020, Epstein and
Glickman reported finding no further solutions among the first 10¹⁵ inputs. Their
larger range retains heuristic status here. P2.2 documents a wrong quadratic-residue test in an archived revision. The full searches have not been rerun in this repository. [Epstein–Glickman, Findings](https://github.com/jhg023/brocard#findings)

### P2.1 Published search through n = 10⁹

Berndt and Galway (2000, p. 41) report that the only positive integers n ≤ 10⁹
for which n! + 1 is a square are 4, 5 and 7. Status: published.

They tested n! + 1 modulo the first forty primes greater than 10⁹. A square must
have Legendre symbol 0 or 1 at every one of those primes. Only 4, 5 and 7 passed
all forty tests, and P1 supplies their square roots. C5.6 uses this finite range
after excluding larger starting indices for gaps two and four.
[Berndt–Galway (L05)](https://doi.org/10.1023/A:1009873805276)

### P2.2 A wrong first-prime test in an archived search revision

**Plain statement:** At $n=562942503673650$, in the default partition of the May 2, 2020 revision of the Epstein–Glickman search, the first prime is $p=562942504864393$. Given the correct preceding factorial residue, the archived modular multiplication produces a value for which the first test rejects. The exact first test passes. A different prime proves that this particular $n$ is a nonsolution. [May 2 reduction code](https://github.com/jhg023/brocard/blob/1a420d3c2e22904a91e328652d89e83a59c65563/Brocard.cpp#L45-L63) · [Search loop](https://github.com/jhg023/brocard/blob/1a420d3c2e22904a91e328652d89e83a59c65563/Brocard.cpp#L194-L215)

**Finite check:** Partition 36892, numbered from zero, ends at 562942504864366. Wilson’s theorem evaluates the factorial via its short complement modulo $p$. Independent checks using the archived C++ function and exact integer arithmetic give the following values.

| Quantity | Exact arithmetic | Archived reduction from the exact input |
| --- | ---: | ---: |
| $(n-1)!$ modulo $p$ (input) | 385396746557896 | 385396746557896 |
| Residue after multiplication by $n$ | 8844959300 | 1396402381 |
| Legendre symbol after adding one | $+1$ | $-1$ |

The preinverse quotient estimate is one below the exact normalized quotient. The subsequent 64-bit subtraction wraps, giving the recorded wrong residue. At $q=n+23=562942503673673$ the short Wilson complement gives $n!\equiv484399450319371\pmod q$ and the Legendre symbol of $n!+1$ is $-1$. Run `python3 scripts/check_p2_reducer.py` for the exact integer check. Supplying `--source /path/to/Brocard.cpp` also verifies the archived file’s hash, compiles the historical routines and checks both decisions. [Standalone check](../scripts/check_p2_reducer.py) · [FLINT preinverse convention](https://flintlib.org/doc/ulong_extras/preinv.html)

The archived loop updates the first-prime residue at every index. With that revision and partition, its first-prime residues at $n-1$ and $n$ cannot both be correct. The production accumulator, compiler binary and coverage of the January–May run were not reconstructed. The example neither exhibits a Brown solution nor determines the truth of the claimed classification through $10^{15}$. Novaković’s 2025 account attributes the range to the same computation. [Novaković, §1, p. 22](https://hrcak.srce.hr/file/480955#page=2)

### P2.3 One hundred million indices above the reported search

For every integer $10^{15}<n\le10^{15}+10^8$ a prime greater than $n$
witnesses that $n!+1$ is a quadratic nonresidue. The two exact computations
agree on the first rejecting prime above the block's right endpoint for
**each** index in ten consecutive blocks of ten million. This finite result extends the separate checks in
[I5.1](../ai/I5.1.md) and [A8.75](../ai/A8.75.md). It leaves the prefix
issue in P2.2 unresolved.

The first method sieves primes and walks backwards along the Wilson
complements. It clears a square denominator before Euler's criterion.
The second proves each used prime by a full-order witness, inverts the
ordinary Wilson complement at the first index, then walks forwards
with the Jacobi symbol. They share the ordered list of candidate moduli.
Every ordinal must be positive and the arrays must agree byte for byte.
Exactly 49,998,440 indices failed at the first prime of their block.
The largest first-rejecting ordinal was 31.

```bash
python3 -I scripts/distances/wilson_frontier.py --blocks 1 2 3 4 5 6 7 8 9 10
```

[Script](../scripts/distances/wilson_frontier.py) · [Block counts, offsets and checksums](../docs/data/wilson-frontier-1212.json).
The checksums are for the uncompressed ordinal bytes in increasing order
of $n$ within each block. Replaying a block is independent of its neighbors.
No formal verification of this interval is claimed.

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
