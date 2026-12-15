# Consecutive smooth integers with prescribed factorial powers

For each $n\ge4$, take consecutive positive integers $a,b=a+1$. Require every prime of $ab$ to be at most $n$, and require

$$
2^{v_2(n!)-2}\thinspace3^{v_3(n!)}\mid ab.
$$

Only the two displayed valuations are prescribed. Both may be exceeded, and there is no upper limit on $a$. A solution $n!+1=m^2$ supplies such a pair with $a=(m-1)/2$. The converse fails even at $n=8$, where $224\cdot225=5(8!/4)$.

## What is now classified?

For the exact factorial subfamily $ab=n!/4$, the
[factor-support bounds R4.6–R4.9](../branches/R-factor-support.md) and
[exponent bound H5.7](../branches/H-bounded-exponents.md) give additional necessary
conditions on each neighbor. Those arguments use the full factorial valuations
and height. The broader two-depth family defined above permits other valuations
to be larger, so these capacity bounds cannot be transferred to it without
additional hypotheses.

| Family | Result |
|---|---|
| At most four distinct primes divide $ab$, with either allocation of 2 and 3 | Exactly $n=4,5,6,7,8$ occur. All pairs appear in the small table below. |
| At most five distinct primes divide $ab$, with 2 and 3 on opposite sides | No pair for any $n\ge9$. |
| At most five primes, either allocation | Exactly $n=4,5,6,7,8$ occur (T4.10). |
| Both depths on one member, exactly two primes on the opposite member | At least seven primes in the product for $n\ge304$ (T4.12). |
| One member $X=2^i3^j$ with $i,j>0$ | $\log X=O(n^2/(\log n)^2)$ with no restriction on the opposite support count (T4.13). |
| Either member is a prime power | No pair for $n\ge9$. The last is $63,64$ at $n=8$. |
| Both prescribed powers on one side, other side squarefree | Exactly $5,6$ at $n=5$ and $35,36$ at $n=7$. |
| The squarefree part $D$ of $ab$ satisfies $D\le\max\lbrace10^6,20n,(n\log2/(4\log n))^2\rbrace$ | Exactly $n=4,5,6,7,8$ occur. Beyond 8, $D$ must contain at least two distinct primes above 3. |
| All $n$-smooth pairs, arbitrary number of primes and height | The full depths exclude $9\le n\le100$ by the published complete catalogue. Ordinary abc gives eventual exclusion. Locating the last exception in this full family remains open. |

All finite classifications and the growing squarefree-kernel bound are unconditional. They combine written proofs with reproducible integer computations. In particular a candidate above 8 must have at least **six distinct primes** for either allocation. The exact factorial product already has all the primes through $n$. These restrictions advance the broader smooth-neighbour approach. They do not themselves lower the global upper bound for the Brocard equation. [Sparse-support proofs](../branches/T-depth-sparse.md) · [Simultaneous-depth extension](../branches/T-simultaneous-smooth-depth.md) · [Elementary classifications](../branches/T-depth-elementary.md) · [Pell proofs](../branches/T-depth-pell.md) · [Earlier Brocard bound](reducing-the-upper-bound.md)

| $n$ | Lower members $a$ of all pairs with at most four distinct primes |
|---:|---|
| 4 | 2, 3, 8 |
| 5 | 2, 3, 5, 8, 9, 15, 24, 80 |
| 6 | 8, 80 |
| 7 | 8, 27, 35, 63, 80, 224 |
| 8 | 63, 224 |

## Why the four-prime proof works

If one member is a prime power, a large 2- or 3-adic valuation in its neighbour would force a large divisor of its exponent. A primitive prime divisor then contradicts smoothness. Thus from $n=9$ onward, four primes must split into **two on each side**. Explicit real and $p$-adic logarithm estimates first bound $n$, then the exponents. What happens next depends on where 2 and 3 divide.

* **Opposite sides.** If the even member is $2^i q^j$, then it is $1$ or $-1$ modulo a large power of 3. Squaring gives $i+t_q j\equiv0\pmod {3^{96}}$, where $4^{t_q}\equiv q^2\pmod {3^{97}}$. For each of 283,144 possible primes $q$, an exact lattice calculation rules out all exponent pairs in the allowed box at once. The result is $n\le197$.
* **Same side.** If the even member is $2^i3^j$, each prime factor $p$ of the other member must divide $2^i3^j\pm1$. Two independent programs test the exponent congruence at every one of the 5,761,453 primes from 5 through $10^8$. They bound each prime power separately. The product of two such powers would be smaller than the required neighbour for $n\ge198$.
* **The remaining indices.** Write $4ab=D s^2$, so $(2a+1)^2-Ds^2=1$. At fixed $D$ there is a least Pell index attaining both prescribed depths. Its coefficient divides that of every other eligible power. Its smoothness decides existence for the whole field. The residual four-prime kernels satisfy $D\le6\cdot197^2<10^6$. A computation over all 607,925 squarefree $D$ from 2 through a million closes the range. For five split primes, two analogous sieves reduce to $n\le230$, followed by a separate check of the limited set of possible kernels.

The following diagram summarizes the earlier four-prime and five-prime split arguments. The two remaining five-prime cases are treated below.

```mermaid
flowchart TD
    A["Four supporting primes"] --> B["Both powers on one side"]
    A --> C["Powers on opposite sides"]
    F["Five primes with split powers"] --> C
    B --> D["Test each prime dividing a neighbour of 2ⁱ3ʲ"]
    C --> E["Test the exponent lattice at 2 or 3"]
    D --> G["Finite set of squarefree Pell kernels"]
    E --> G
    G --> H["Only indices 4 through 8 survive"]
```

The proofs give the exact exponents, rounding margins, primary sources and independent checks. [Logarithm bounds and finite sieves](../branches/T-depth-sparse.md) · [Pell reduction and finite checks](../branches/T-depth-pell.md)

## What the smaller calculations reveal

The fractional depths can vary independently. Across the complete catalogue for $9\le n\le100$, the attainable fractions form exactly two rectangles with upper corners $(1,1/2)$ and $(4/5,1)$. Full binary depth is compatible with half the ternary target at $63,64$. Full ternary depth is compatible with four fifths of the binary target at $80,81$. Both examples occur at $n=9$. In a separate unconditional height test for $101\le n\le1000$, every pair satisfying the two depths with $a<128\cdot 2^{v_2(n!)-2}3^{v_3(n!)}$ has a prime factor exceeding **$10n$**. A common height box also excludes all 10,000 indices from 110001 to 120000. [Depth regions, incomplete 200-smooth sample and height-box scope](../branches/T-depth-catalogues.md)

A single prescribed factorial power may also force a structural restriction. A written argument says: if the opposite neighbour draws all its factors from a fixed finite set, there can only be finitely many such $n$, with no abc hypothesis, even when the first neighbour is allowed every prime through $n$. This is T1.22, which is `heuristic`: the argument awaits a completed referee pass. [Fixed-support argument (T1.22)](../branches/T-depth-sparse.md#t122-a-fixed-set-of-primes-on-the-side-opposite-one-deep-power)

At the opposite scale, unconditionally any unbounded sequence of pairs must have at least $(1-o(1))\log n/\log\log n$ prime divisors in the union (T1.13). A written argument that awaits a completed referee pass would give coefficient two for split allocations (T1.23, `heuristic`). Ordinary abc already excludes both-depth $n$-smooth pairs eventually. Its more informative limiting prediction can be tested after allowing primes through $cn$. The rest of this paragraph reports T1.18, which is `heuristic` and awaits a completed referee pass. At the critical scale $c=\log 2+(\log3)/2+o(1)$, almost all available prime weight occurs exactly once outside the prescribed powers. The same-side neighbour carrying both powers then contributes only $o(n)$ log radical. For split allocations the two neighbours have different positive limiting radical weights. [Unconditional support growth](../branches/T-depth-sparse.md) · [Quantitative abc and the distribution of repeated primes](../branches/T-depth-allocation.md)

## Five primes with both depths on one member

After excluding prime-power members, two cases remain. For $X=2^i3^j t^k$
opposite two primes, two new exact binary checks cover the finite prime
range and a separate interpolation argument rules out every index from
100000. For $X=2^i3^j$ opposite three primes, at $n\ge10^8$ no one
prime can contribute even a third of $\log X-1$ to $\log(X\pm1)$.
The earlier finite proof handles the complementary range. These give
the full classification T4.10. [Both proofs and verification record](../branches/T-simultaneous-smooth-depth.md).

In the pure case the stronger finite bound requires more than
$(\log n)/4$ distinct primes on the opposite member at $n\ge10^8$.
Along any unbounded sequence with both depths on $X$, the lower limit
of the opposite prime count divided by $\log n$ is at least
$1/\log3+1/(2\log2)>1.631$.
[Growing support](research/T4-growing-support.md) · [Unrestricted opposite support and height](research/T4-pure-height.md).

## Remaining proof obligations

| Remaining case | What an extension needs to control |
|---|---|
| Six primes, common depths | With two primes opposite the deep member, only indices below 304 remain. With four opposite $2^i3^j$, only indices below $10^8$ remain. The three-versus-three configuration needs a different argument. |
| Six primes, split allocation | A two-prime side still admits a one-variable prime sieve. The first new arrangement with no two-prime side has three primes on each side, which gives a congruence in three exponents. |
| Arbitrarily many primes | Any proof needs a uniform way to exclude the remaining Pell kernels or control an arbitrary set of prime divisors. Individual exclusions and bounded-height searches leave this obligation open. |

[T4 proofs, data and limits](../branches/T-simultaneous-smooth-depth.md) · [Full proof dependency tree](brocard-proof-tree.md)

## Verification

Run the standard-library programs with the pinned Python. The C++ verifiers use GMP and can use OpenMP. The directory can be changed to any writable build location for their binaries.

```sh
uv run --frozen python scripts/arithmetic/smooth_depth_obstructions.py
uv run --frozen python scripts/arithmetic/smooth_depth_crt.py --large
uv run --frozen python scripts/arithmetic/smooth_pell_depths.py
uv run --frozen python scripts/arithmetic/sparse_pell_kernels.py
uv run --frozen python scripts/arithmetic/sparse_pell_kernels.py --through 401
uv run --frozen python scripts/arithmetic/split_support_lattices.py
uv run --frozen python scripts/arithmetic/split_support_lattices.py --five-prime
g++ -std=c++17 -O3 -fopenmp scripts/arithmetic/sparse_neighbour_kernel.cpp -lgmpxx -lgmp -o /tmp/brocard-sparse
g++ -std=c++17 -O3 -fopenmp scripts/arithmetic/audit_sparse_neighbour_kernel.cpp -lgmpxx -lgmp -o /tmp/brocard-sparse-audit
/tmp/brocard-sparse
/tmp/brocard-sparse-audit
/tmp/brocard-sparse 100000000 --five
/tmp/brocard-sparse-audit --five
uv run --frozen python scripts/arithmetic/smooth_height_certificates.py
uv run --frozen python scripts/arithmetic/depth_transfer.py
uv run --frozen python scripts/arithmetic/mixed_determinant.py
uv run --frozen python scripts/arithmetic/six_mixed.py
```

The catalogue program's default replays the self-contained Lehmer range. The larger catalogue results need the two author tables, which are kept outside the repository and read from the folder named by the environment variable `BROCARD_SMOOTH_PAIR_TABLES` (default `../data/smooth-pair-tables` beside the checkout); each is accepted only with its recorded SHA-256. The standalone Lean files check the integer determinant argument and the least-power transfer; each compiles on its own with `lake env lean` under Lean 4.24.0 and the pinned Mathlib, outside the project build and axiom audit. The T1 proofs retain their recorded 2026-12-09 reviews. The T4 extensions received separate AI reviews. [Binary computation commands](research/T4-binary-certificates.md) · [T4 extension review](research/T4-extension-review.md). [Catalogue downloads and reproduction](../branches/T-depth-catalogues.md) · [Lean determinant argument](../lean/SmoothDepthLattice.lean) · [Lean least-power argument](../lean/SmoothPellDepths.lean)
