# Finite checks of the order-rank test

Run `.venv/bin/python -O -I scripts/modular/order_ranks.py` from the repository root with Python 3.14.6. This computes the matrices for [the order criterion](2026-12-11-redei.md) at every $4\le n\le8192$. It compares sets of squarefree products and conductors, including all trivial vectors. The zero vector represents the integer 1 throughout.

## What was measured

| System | Indices with a nonzero vector | Last | Maximum dimension | Total nonzero vectors |
|---|---:|---:|---:|---:|
| $W_1$ using every ramified column | 8,189 | 8,192 | 4 | 16,253 |
| $W_{f_2}$ restricted to $d\mid D$ | 35 | 474 | 2 | 43 |
| $W_{f_2}$ | 40 | 474 | 2 | 50 |
| $W_{f_3}$ | 155 | 736 | 2 | 195 |
| $W_{f_4}$ | 346 | 2,534 | 3 | 476 |

The separate test $W^4>n!$ fails at $6,10,11,26,48,49,50,54,78,79,112,370$. In conjunction with the zero-kernel test on $W_{f_3}$ this leaves **159** indices for further testing. The last five above 474 are $511,512,704,727,736$. The combined test therefore excludes every integer from 737 to 8,192 inclusive. The largest observed exception can move if the range is extended.

For comparison, [A5.16](../../branches/A-factorial-inert-mass.md) checked the second system through 2,048. [N4.64–65](../../branches/N4-dyadic-root-and-core-syndromes.md) used different variables, additional dyadic conditions and higher roots to exclude all $8\le n\le8000$. Here the point is to test a sufficient **class-group generation condition** for both types of solution without computing a unit or any class numbers. The 159 survivors include the three known solutions and many nonsolutions.

## Methods

1. Sieve for the primes and compute $v_p(n!)$ by floors. Precompute row masks using tables of nonzero squares. The symbol of $-1$ and the parity of the nonsquares among the primes of $D$ other than the row prime give the diagonal or the unramified placement criterion, as appropriate. Do not include an auxiliary 2 in that parity unless it really divides $D$. Eliminate the highest bit of each ramified row and back-substitute. Test all extra rows using dot products. Compare $W^4$ to a direct factorial.
2. Trial-divide successive integers and update the prime exponents and factorial. Compute column masks by Euler powers, with the exact cofactor $-D/p$ for a diagonal at an odd ramified prime $p$. Eliminate columns from the lowest bit, recording the dependencies. For each unramified prime compute $p-(D/p)$ and its 2-part directly. Test each surviving product by modular exponentiation at those primes. Compare $W^3$ to $n!/W$.

In both methods the support includes 2 exactly when it ramifies in the real field. The independent enumeration in `tests/test_order_ranks.py` also checks every subset directly for $4\le n\le17$. The code rejects disagreement even under optimized Python. The finite check does not compute the corresponding class groups separately. The interpretation of the matrix uses the proofs in [the real field](2026-12-11-redei.md) and [the imaginary field](2026-12-11-mirrored.md).
