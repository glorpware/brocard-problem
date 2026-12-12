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

## How many of the additional tests are needed?

Run `.venv/bin/python -O -I scripts/modular/order_margin.py`. This keeps the rejecting subsequence of the increasing list of prime divisors of $f_3$ for each of the 16,253 nonidentity vectors of $W_1$. The row method counts nonsquare parities on each subset. The column method evaluates Euler powers of the squarefree product itself. Both recompute eligibility and the vectors independently using the respective routines above. The comparison tests equality of all the lists including empties. At 736 the seven list lengths sorted are $0,2,2,5,5,7,7$. At 737 and beyond **within this sample** there are no empty lists.

| Range ending at 8,192 | Vectors | Smallest fraction of tests rejecting a vector | First index attaining it | Largest position of first rejection | Largest first rejecting prime |
|---:|---:|---:|---:|---:|---:|
| From 737 | 14,810 | 1/9 | 876 | 14 | 857 |
| From 1,024 | 14,243 | 2/18 | 1,543 | 14 | 857 |
| From 2,048 | 12,289 | 5/26 | 2,205 | 14 | 857 |
| From 4,096 | 8,219 | 9/37 | 4,194 | 14 | 857 |

At 6,508 the single nonidentity vector passes the first thirteen tests before failing at 601. At 4,194 one vector needs 857, the eighth eligible prime. Thus both maxima in the table are sharp in this sample. At 876 and 1,543 a requirement of one eighth would already fail. These are tests of a possible *uniform lower bound*, with no extrapolation of a fixed prime cutoff. For any fixed finite set of odd primes, [A7.17](../../branches/A-factorial-signs.md) even permits all of them to divide $D$ simultaneously at arbitrarily large indices. They would then supply no additional tests.

## Disjoint test through 16384

Run `.venv/bin/python -O -I scripts/modular/order_margin_extension.py`. Before extending the range we asked whether both the observed one-ninth margin and the basic requirement of **any rejection at all** would survive a fresh sample. The proof needs only the latter. The two procedures above agreed at every index from 8,193 through 16,384, with every nonidentity vector compared on the entire list of eligible primes. All 8,192 indices passed the mass inequality $W^4>n!$ and had trivial $W_{f_3}$.

| Statistic on the 16,380 nonidentity vectors | Value | First index attaining it |
|---|---:|---:|
| Smallest rejecting fraction | $25/81$ | 8,606 |
| Smallest number of rejections | 21 | 8,346 |
| Largest ordinal of first rejection | 16 | 12,957 |
| Largest prime giving a first rejection | 863 | 14,248 |
| Largest number of nonidentity vectors at one index | 15 | 11,498 |

Five indices in this interval have at least one vector below a third, last 11,845. None falls below a quarter. Both short lists suggested by the earlier range fail. At 12,957 a vector needs the 16th eligible prime, 719. At 14,248 the unique nonidentity vector passes every eligible prime through 857 and first fails at 863. Thus stopping at 14 tests or at the prime 857 would leave unresolved indices. Neither failure contradicts the conjectured zero kernel for the complete list. In the combined range from 737 through 16,384 the minimum fraction is still $1/9$ and the combined test leaves no index.
