# What several roots force on the same factorial blocks

[Manuscript and proofs](../docs/research/web-higher-intersection-determinants.md) •
[Existing global order](../ai/C8.3.md) •
[Earlier symmetric estimate](C-brown-symmetric-gap-packing.md)

**Status.** C5.131–150 are provisional AI deductions. C5.151 records
an open sufficient condition. No fresh independent review, human
verification or Lean check was made. The earlier symmetric leading
coefficient is itself a written proof candidate.

## Two local bounds with the same coefficient

Let $K(N,H)$ count Brown indices in $[N,N+H]$ and $L_n(U)$ count
positive $m>1$ with $m^2-1=R n!$ for $1\le R\le U$ integral.
The strongest short-range statements, C5.141 and C5.143, propose

$$
\begin{aligned}
 H=o(N/\log N) &\implies K(N,H)\le(1/(2\log2)+o(1))\log N,\\
 \log U=o(n) &\implies L_n(U)\le(1/(2\log2)+o(1))\log n.
\end{aligned}
$$

The second includes the first by taking $n=N$ and
$U=(N+H)!/N!$. The proofs handle different spacing assumptions.
The first has further bounds for several prescribed signs and
larger windows. The second uses the exact dyadic valuation to avoid
requiring separated multipliers. Compare the provisional scalar
estimate [W4.13](../ai/W4.13.md).

## Why the determinant is divisible and nonzero

Write $x_i(x_i+1)=F R_i$. For a tuple of indices $n_i$ take
$F=n_1!/4$, $R_i=n_i!/n_1!$. At each prime dividing $F$ either
$x_i$ or $x_i+1$ gets its entire block. Each fixed pattern of those
choices defines one cell of primes. On the branch with $p\mid x_i$,
$x_i$ has an integral expansion in $F R_i$ with alternating Catalan
coefficients. On the other branch expand $-1-x_i$ instead. Polynomial
columns of a determinant absorb the common initial terms. The constant
column is needed if primes are on different but locally constant sides.

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.131](../ai/C5.131.md) | HID.1 §2 (2.1)–(2.7) | Integral inversion on either local branch |
| [C5.132](../ai/C5.132.md) | HID.2 §3 (3.1)–(3.15) | One common cell forces k powers |
| [C5.133](../ai/C5.133.md) | HID.3 §4 (4.1)–(4.9) | A constant column handles complementary cells |
| [C5.134](../ai/C5.134.md) | HID.4 §5 (1.4)–(1.8) | Finite determinant bound for a window of Brown indices |
| [C5.135](../ai/C5.135.md) | HID.5 §6 (1.10)–(1.12) | The first short-window coefficient |
| [C5.136](../ai/C5.136.md) | HID.6 §7 (7.1)–(7.9) | Grouping by fixed prime signs |
| [C5.137](../ai/C5.137.md) | HID.7 §8 (8.1)–(8.4) | Vandermonde and Catalan factors in a common cell |
| [C5.138](../ai/C5.138.md) | HID.8 §8.1 (8.11)–(8.14), §§9–11 | Exact dyadic correction and the factorial divisor |

With $a$ polynomial and $b$ root columns, $a\ge b$, the minority size
$r_p\le b$ costs $(a-r_p)(b-r_p)$ powers of the block. The factorial
ratios form a divisibility chain, so each term of the determinant has
the factor $G$ from (12.3). For well-separated nodes there is a unique
dominant term in the real height estimate. A different nonvanishing
test uses the two within-sign Vandermonde products and the leading
shifted Catalan determinant from [Krattenthaler, Theorem 33 (5.67)](https://arxiv.org/abs/math/0503507).
It needs the strict valuation comparison in (13.5).

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.139](../ai/C5.139.md) | HID.9 §12 (12.1)–(12.8) | A determinant using multiple root columns |
| [C5.140](../ai/C5.140.md) | HID.10 §13 (13.1)–(13.8) | Exact split Vandermonde valuation |
| [C5.141](../ai/C5.141.md) | HID.11 §14 (14.1)–(14.11) | A smaller coefficient on the N/log N scale |
| [C5.142](../ai/C5.142.md) | HID.12 §15 (15.1)–(15.3) | Upper bounds on large simultaneous sign biases |
| [C5.143](../ai/C5.143.md) | HID.13 §16 (16.1)–(16.4) | Few roots at a single factorial with small multipliers |
| [C5.144](../ai/C5.144.md) | HID.14 §17.1 (17.1)–(17.3) | Summing the dispersion of consecutive tuples |
| [C5.145](../ai/C5.145.md) | HID.15 §17.2 (17.4)–(17.5) | Global constant from the determinant sum |
| [C5.146](../ai/C5.146.md) | HID.16 §§17.3–18 (17.6)–(17.7) | Scalar limitation of determinant counting |

## What can survive discarding primes?

**Precise reduction.** For distinct multipliers, a nonzero integer
relation $c$ on a set of sign columns gives moments
$M_d=\sum_i c_i(2x_i+1)R_i^d$. A Vandermonde argument supplies a first
nonzero moment before the support size of $c$. In the inverse square
root expansion every earlier moment vanishes exactly. With $Q$ the
product of the **full** blocks on the selected columns this gives
$Q^{d+1}\mid\binom{2d}d F^d M_d$, so $Q\mid\binom{2d}d M_d$.
The cofactor bound in §20.2 supplies a small integer relation for
columns in a proper real subspace. This is why retaining any fixed
fraction above half of the *logarithmic weight* suffices in C5.150.

Repeated multipliers need a different argument. Divide the alternant
as a polynomial before specializing coincident rows. Check the
dyadic hypothesis (19.8) and keep $s^2\log(2k)=o(N)$ in the
asymptotic application. Multiplying all integer weights by a large
integer does not increase (19.16) quadratically.

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.147](../ai/C5.147.md) | HID.17 §§19.1–19.3 (19.1)–(19.13) | An integral staircase quotient with repeated rows |
| [C5.148](../ai/C5.148.md) | HID.18 §§19.4–19.5 (19.14)–(19.16) | Lower bound on weighted sign mass outside fixed primes |
| [C5.149](../ai/C5.149.md) | HID.19 §20.1 (20.1)–(20.4) | The first nonzero moment limits integer relations |
| [C5.150](../ai/C5.150.md) | HID.20 §§20.2–20.3 (20.5)–(20.6) | Full sign rank on any fixed majority of the mass |
| [C5.151](../ai/C5.151.md) | HID.21 §21 (21.1) | An open surplus for the cosine weights (open) |

**Speculation.** To improve the global coefficient, seek (21.1)
directly for the real cosine weights. Rounding to integer copies can
cost as much as the proposed gain. Full row rank gives positivity
but no lower bound at the required scale. Even an improved global
count would leave the possibility of an isolated additional solution.
