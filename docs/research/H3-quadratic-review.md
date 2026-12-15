# H3.26–H3.27 · Independent review of the quadratic cutoff and accelerated sieve

**Decision on 2026-12-10 — pass.** A separate OpenAI ChatGPT referee
reviewed [H3.26 and H3.27](../../branches/H-multistep-even-products.md), the implementations of
the degree-two cutoff, and the optional C++ traversal. The referee did
not write either implementation. The four quadratic computations agree
with the evidence recorded in the linked files. This is an AI review.
The review verifies no Lean declarations and makes no claim of priority.

## H3.26 · Degree, signs and strict inequalities

Let $k=2m$ with $m\ge2$ even. The substitution $t=a+(k-1)/2$ writes the
polynomial $F_k$ as

$$
F_k(t-(k-1)/2)=1+\prod_{i=0}^{m-1}
   \bigl(t^2-((k-1)/2-i)^2\bigr).
$$

This polynomial is even. Its monic square-root polynomial part $Q(t)$
of degree $m$ is unique. Indeed, if two such candidates existed, their
squares would differ by a polynomial of degree less than $m$. Their
sum has degree $m$, so their difference must vanish. Since $m$ is
even, $Q(-t)$ is also monic of degree $m$ and satisfies the same
cancellation property. It follows that $Q$ and the residual are even.
The degree of the residual is therefore at most $m-2$, including after
translation back to the starting variable. The zero residual at length
four shows why a separate nonzero check is essential. Symmetry alone
gives no coefficient sign condition in the starting variable.

For a verified identity $D^2F_k=Z^2-B$, take a positive integer $D$
and write the integer coefficients of $Z$ and $B$ in ascending order as $z_i$ and
$b_i$. Assume $z_i>0$ for $0\le i\le m$, all $b_i\ge0$, $B\ne0$ and
$\deg B\le m-2$. Choose an integer $J$ and put

$$
C_2=\max_{0\le i\le m-2}\left\lceil\frac{b_i}{2z_{i+2}}\right\rceil,
\qquad
A=1+\left\lfloor\sqrt{\left\lfloor\frac{C_2-1}{J}\right\rfloor}\right\rfloor,
\quad 1\le J<2z_0.
$$

Here $C_2\ge1$ and $J(A-1)^2<C_2\le JA^2$. This makes $A$ the
least positive integer satisfying the coefficient criterion. It need
not be the least possible starting point for a strict bracket.
For every $a\ge A$,

$$
2JZ(a)-J^2-B(a)=J(2z_0-J)+2Jz_1a+
  \sum_{i=0}^{m-2}a^i(2Ja^2z_{i+2}-b_i)>0.
$$

The first term is strictly positive, even at equality $Ja^2=C_2$.
The sum is termwise nonnegative. The short-gap argument in H3.22 applies
with this new lower bound. Specifically a square gives
$q=D|y|\ge0$, $q<Z(a)$ and $q^2>(Z(a)-J)^2$. If $Z(a)<J$ then
$Z(a)-q<J$ directly. Otherwise comparison of nonnegative square roots
gives the same strict inequality. Thus the half-open ranges $[1,A)$
and $[1,J)$ cover every required start or gap. The modular projection
in H3.23 is unchanged.

The default $J$ is the smaller of $\lfloor\sqrt[3]{C_2}\rfloor+1$
and $2z_0-1$. The former balances the scales of $A$ and $J$ whenever
the cap is inactive. This choice suffices for correctness without any
assumption of optimality.

## Numerical checks on the algebra

I independently constructed the centered product in $t^2$ over exact
rational numbers, matched the square coefficients from the leading
term downward, then expanded the result at $t=a+(k-1)/2$ with binomial
coefficients. I compared all $D,Z,B$ coefficients with the repository
generator at each of the 15 lengths $8,12,\ldots,64$. All agreed.
For each length I located the integer thresholds by doubling and
bisection and tested six evaluations, including $A-1$, $A$, and $A+1$.
I also checked the integer cube root on $n^3-1,n^3,n^3+1$ for all
$1\le n\le10000$. Every result $r$ met $r^3\le x<(r+1)^3$.
The extra lengths in these algebra checks carry no exclusion claim.

| Length | $D$ | $C_2$ | $A$ | $J$ |
| ---: | ---: | ---: | ---: | ---: |
| 36 | 128 | 25163208409105605111872 | 29303669 | 29303670 |
| 40 | 1 | 303271298937467120000000 | 67185740 | 67185740 |
| 44 | 256 | 145321956529175197797497227831 | 5257473336 | 5257473336 |
| 48 | 1 | 1267560889627804724508009431040 | 10822384101 | 10822384101 |

The verifier tests the two adjacent endpoint inequalities directly.
It rejected all 28 mutations across these four records. At each length
I changed $A$ by either sign of one, adjusting the prefix endpoint
consistently, changed $C_2$ by either sign of one, replaced the degree
gap by one or three, or deleted it to invoke the legacy default.
The exact records passed.

## H3.27 · Coverage and accelerated traversal

I checked that the [independent verification](../data/h3-multistep-quadratic-verification.json)
identifies the exact [primary certificate](../data/h3-multistep-quadratic-certificates.json)
by SHA-256, reports both required domain sizes, and agrees with its empty
survivor and solution lists at every target length. The total number
of positions is $\sum_{k\in\lbrace36,40,44,48\rbrace}(A_k+J_k-2)=32{,}352{,}693{,}685$.

I read the [C++ helper](../../scripts/variants/multistep_masks.cpp)
and its [Python caller](../../scripts/variants/multistep_even_products.py).
Each byte represents eight consecutive values with its low bit first.
At global bit offset $s$, always divisible by eight, the correct phase
in a template of $p$ bytes is $(s/8)\bmod p$. Storage contains the
template repeated for $4096+p$ bytes, enough for a 4096-byte slice at
every phase. Intersections only clear positions. Early termination
on an empty mask is therefore sound. The strict output condition
$0<x<\mathrm{stop}$ discards zero and all padded bits. The enforced
upper bound $2^{62}$ on the exclusive endpoint leaves enough space for
the last block increment and all offsets in unsigned 64-bit arithmetic.
The caller checks the exit status and requires the completion marker
with the same endpoint.

I compared the compiled traversal against direct pointwise predicates
on 156 cases. These included empty and full masks, stops on either side
of 32,768 and 65,536 bits, and 100 seeded combinations of modular sets.
Six malformed or out-of-range inputs failed as required. Length six
retained the genuine positive solution $(2,71)$ in the default prefix.
With $J=24$ the program refused to declare completion because a genuine
gap survived.

Finally I reran both domains of all four quadratic rows with the C++
helper. The replay used 32,768-bit blocks. Its records agreed in every
field with the Python generator's 1,048,576-bit records after accounting
for that block-size field. This replay shares the primary modular tables.
The distinct second implementation is the
[Python verifier](../../scripts/variants/verify_multistep_even_products.py),
which reconstructs the polynomial, builds roots separately and intersects
geometric-series masks.

The quadratic certificate SHA-256 is
`5cf9bc47ba6882b4379b465d42152e5df6c13022dc6403c23e91ae2d93018e2d`.
The independent verification SHA-256 is
`546adabbcaf6b9aef1d00976b4d91a1bb52d14b7142142825380889b92ba788d`.
The inspected C++ source SHA-256 is
`c7cb42439d85c7bdeeb7fcb2f824877ea5605f36ba59189ef6d8977cee3c3ca0`.

This pass supports the written proof of H3.26 and the computational
evidence for H3.27. It does not independently certify the full length-30
intervals. Those separate intervals require their own primary and
independent reports.
