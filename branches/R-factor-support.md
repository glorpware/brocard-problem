# Prime support required by each normalized factor

**Research integration, 10 December 2026.** Let $n\ge4$ and

$$
N=\frac{n!}{4}=a(a+1).
$$

Every prime-power block of $N$ lies wholly in one of its two coprime neighbors.
The estimates below quantify how many such blocks each neighbor needs. All
mathematical claims here are unconditional; none uses the project's standing abc
hypotheses.

## Exact integer capacity

### R4.6 Sorted block products bound the support of each factor

**Plain statement:** Let the complete prime-power blocks of $N$ be sorted by
integer value as $b_1\ge b_2\ge\cdots\ge b_{\pi(n)}$, and put
$h=\lfloor\sqrt N\rfloor$. If $b_1\cdots b_k<h$, neither normalized neighbor
of a solution can have at most $k$ distinct prime factors. A version with specified
included and excluded blocks holds by multiplying the required blocks first and
then taking the largest permitted remaining blocks.

**Proof idea:** At a solution, $a^2<N<(a+1)^2$, so $a=h$ and the larger neighbor
is $h+1$. A unitary divisor with at most $k$ prime factors is a product of at most
$k$ complete blocks and is at most $b_1\cdots b_k$. Every block is greater than
one. Thus the displayed strict inequality makes that divisor too small for
either neighbor.

For the constrained version, let $T$ be the set of primes required on one side,
and $S$ the set forbidden there, with $T\cap S=\varnothing$. Form the product
$B_T$ of the blocks in $T$. If the product of $B_T$ with the largest $k$ remaining
blocks outside $S\cup T$ is below $h$, a possible neighbor needs more than
$|T|+k$ prime factors. One may use the larger target $h+1$ when its orientation
as the larger neighbor is known. This is a maximum-product argument on exact
integers, not an approximate ordering of the prime bases.

The even normalized neighbor contains the whole 2-block and the odd neighbor
omits it. If the resulting necessary minimum counts sum to more than $\pi(n)$,
coprimality makes the partition impossible. For $n=8$, the even side needs at
least two prime factors and the odd side at least three, but only four are
available. For other indices the count conditions may be compatible without
there being any adjacent pair.

The associated finite calculation is recorded separately in R4.9 below.

## The cardinality scale

### R4.7 Each normalized factor needs order $\sqrt n/\log n$ primes

**Plain statement:** Put $c_\ast=e^{\gamma-1/2}$. For every $\varepsilon>0$ there is
$n_0(\varepsilon)$ such that every solution with $n\ge n_0(\varepsilon)$ and
each $d\in\lbrace a,a+1\rbrace$ satisfies

$$
\frac{\omega(d)\log n}{\sqrt n}\ge2c_\ast-\varepsilon.
$$

The leading coefficient is $2c_\ast=2.1605500573\ldots$. The assertion does not
assume that there is an unbounded sequence of solutions.

**Proof idea:** Since $a+1\le2a$, both normalized neighbors satisfy

$$
\log d\ge\frac12\log(n!)-\frac32\log2
 =\frac n2\log n-\frac n2+O(\log n).
 \tag{1}
$$

Write $t=\omega(d)$ and let $p_j$ be the $j$-th prime. Legendre's formula gives
$v_p(d)\le v_p(n!)\le n/(p-1)$. Also $f(x)=\log x/(x-1)$ decreases for $x>1$.
Consequently

$$
\frac{\log d}{n}
 \le\sum_{p\mid d}\frac{\log p}{p-1}
 \le\sum_{j=1}^t\frac{\log p_j}{p_j-1}.
 \tag{2}
$$

The prime sum has the unconditional asymptotic

$$
\sum_{p\le x}\frac{\log p}{p-1}=\log x-\gamma+o(1).
 \tag{3}
$$

For an explicit primary-source derivation, Rosser–Schoenfeld (1962), equation
(2.8), defines

$$
E=-\gamma-\sum_p\sum_{k\ge2}\frac{\log p}{p^k},
$$

and equation (2.31) gives $\sum_{p\le x}\log p/p=\log x+E+o(1)$.
Adding the convergent correction yields (3). Axler (2024), equations (18)–(19)
and the intervening bound, records the same constant. The Rosser–Schoenfeld paper is L72 in the literature registry. The
source statements, rather than related conditional claims, supply the inputs.

As $n$ grows along any possible sequence, (1)–(2) force $t\to\infty$. Applying
(3) at $p_t$ gives

$$
\log p_t\ge\tfrac12\log n+\gamma-\tfrac12+o(1).
$$

Thus $p_t\ge(c_\ast-o(1))\sqrt n$. For every fixed $0<\delta<c_\ast$ and all sufficiently
large such indices,
$t\ge\pi((c_\ast-\delta)\sqrt n)$. The prime number theorem makes the latter
$\bigl(2(c_\ast-\delta)+o(1)\bigr)\sqrt n/\log n$. Letting $\delta$ decrease
proves the quantified statement.

This is a cardinality consequence of the same prime-mass comparison used by
[R3.20](R-prime-prefix-roots.md). That earlier claim studies the size of a
factorial prime prefix and also has a conditional abc part. The proof above does
not use that conditional part or assume any abc inequality.

## Excluded small primes change the leading constant

### R4.8 A fixed forbidden prime set and the 2,3 allocation

**Plain statement:** Fix a finite set $S$ of primes and put

$$
W(S)=\sum_{p\in S}\frac{\log p}{p-1}.
$$

For every $\varepsilon>0$ there is $n_0(S,\varepsilon)$ such that, at every
solution with $n\ge n_0(S,\varepsilon)$, any $d\in\lbrace a,a+1\rbrace$ containing no
prime of $S$ satisfies

$$
\frac{\omega(d)\log n}{\sqrt n}
 \ge2c_\ast e^{W(S)}-\varepsilon.
$$

The set $S$ is fixed before taking the limit; this statement claims no uniformity
for a forbidden set growing with $n$.

**Proof idea:** Let $r_j$ be the $j$-th prime outside $S$. In (2), replace the
first $t$ primes by the first $t$ permitted primes. Their sum is

$$
\sum_{j\le t}\frac{\log r_j}{r_j-1}
 =\log r_t-\gamma-W(S)+o(1).
$$

The subtraction is a fixed constant. Removing a fixed finite set leaves the
prime-counting asymptotic unchanged. The proof of R4.7 now gives
$r_t\ge(c_\ast e^{W(S)}-o(1))\sqrt n$ and the stated coefficient.

One normalized neighbor is odd and therefore excludes 2. If the assignment of 3
is also recorded, the coefficients multiplying $\sqrt n/\log n$ are:

| Allocation | Even normalized neighbor | Odd normalized neighbor |
|---|---:|---:|
| No information about 3 | $2c_\ast\approx2.16055$ | $4c_\ast\approx4.32110$ |
| 2 and 3 together | $2c_\ast\approx2.16055$ | $4\sqrt3c_\ast\approx7.48436$ |
| 2 and 3 split | $2\sqrt3c_\ast\approx3.74218$ | $4c_\ast\approx4.32110$ |

Here $W(\lbrace2\rbrace)=\log2$ and $W(\lbrace3\rbrace)=\frac12\log3$. These are necessary lower
coefficients with the quantified interpretation above, not estimates asserting
that the minimum is attained. Each remains much smaller than
$\pi(n)\sim n/\log n$, so it does not contradict the full partition by itself.

For finite searches, R4.6 retains the same assignments exactly. In the same-side
case the even factor starts with both blocks and the odd factor excludes both.
In the split case, force the 2-block and omit 3 on the even side; force the
3-block and omit 2 on the odd side. These constraints can be applied before a
CRT or subset-product enumeration. Their value as a performance improvement
must be measured on actual searches separately from the mathematical validity.

## A dual finite capacity calculation

### R4.9 Exact parity-specific capacities at thirteen indices

**Plain statement:** Two independent integer algorithms give the same necessary
minimum support counts in the following thirteen cases. This is a finite list of
indices, not an exhaustive interval through 10000.

| $n$ | Available primes | Minimum on either side | Minimum on even side | Minimum on odd side |
|---:|---:|---:|---:|---:|
| 4 | 2 | 1 | 1 | 1 |
| 5 | 3 | 1 | 2 | 1 |
| 6 | 3 | 2 | 2 | 2 |
| 7 | 4 | 2 | 2 | 2 |
| 8 | 4 | 2 | 2 | 3 |
| 12 | 5 | 2 | 2 | 3 |
| 15 | 6 | 3 | 3 | 3 |
| 23 | 9 | 3 | 3 | 4 |
| 50 | 15 | 3 | 3 | 5 |
| 100 | 25 | 4 | 4 | 7 |
| 500 | 95 | 8 | 8 | 13 |
| 1000 | 168 | 10 | 10 | 17 |
| 10000 | 1229 | 26 | 26 | 45 |

**Proof idea:** Method A lists primes by Eratosthenes, computes complete block
exponents by Legendre's formula, sorts the blocks, and compares cumulative
products with an integer square root. Method B trial-factors every integer from
2 through $n$ to reconstruct the blocks independently, then uses a cardinality
dynamic program to maximize a product at each support size. Descending updates
prevent reuse of a block. It tests $(x+1)^2>N$, equivalent to
$x\ge\lfloor\sqrt N\rfloor$, instead of taking a square root.

The independent methods agree on all thirteen rows. Exactly $n=6,8$ in this
list are excluded by the sum of the parity-specific lower counts exceeding
$\pi(n)$. Known solutions $4,5,7$ are preserved. The other rows pass this
necessary capacity test; no existence claim follows.

Run from the repository root:

```sh
uv run python scripts/arithmetic/factor_capacity.py --output docs/data/r4-factor-capacity.json
```

The script otherwise prints to standard output. The recorded data are
[`docs/data/r4-factor-capacity.json`](../docs/data/r4-factor-capacity.json).
Canonical capacity rows have SHA-256
`7b24190dafe86faab91338b8d17be5f195cb92e3aacfaba2d89f99e7e79fa5c5`.
Verification uses explicit failures rather than removable assertions, so its
agreement checks also remain active under Python's `-O` option.

## Verification and sources

The written inequalities are unconditional and have been independently checked
in the research review. They do not have a new Lean formalization. No assumption
that a large solution exists is introduced except within the implications being
proved. No claim of mathematical priority is made for these consequences of
classical factorial and prime estimates.

- J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime
  numbers*, Illinois Journal of Mathematics 6 (1962), 64–94, equations (2.8) and
  (2.31). [DOI](https://doi.org/10.1215/ijm/1255631807),
  [primary scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
- C. Axler, *Effective estimates for some functions defined over primes*, Integers
  24 (2024), A34, equations (18)–(19).
  [Journal paper](https://math.colgate.edu/~integers/y34/y34.pdf).
