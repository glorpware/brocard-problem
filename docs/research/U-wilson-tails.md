# Prime-power local obstructions through Wilson tail expansions

Research notes, 2026-12-10. These written arguments passed [independent AI review](U-prime-referee.md).
The local square criterion and the cubic examples are also in the concurrent
[local-power audit](https://github.com/glorpware/brocard-problem/blob/490c4b92c9de39157f600f1062fa47203e4d7818/branches/B-local-power-audit.md).
The local statements and sparsity bounds use no abc or announced hypothesis.
A separate asymptotic for the Wilson contribution explicitly assumes scarcity
of Wilson primes.

## 1. Exact objects and the information preserved

Let `n >= 4`, let `p > n` be an odd prime, and set

$$
F_n=n!+1,\qquad k=p-1-n,\qquad
 T_{p,k}=\prod_{j=1}^{k}(p-j),\qquad
 W_p=\frac{(p-1)!+1}{p}.
$$

The empty product is one. Wilson's theorem makes `W_p` an integer; every
factor of `T` is prime to `p`. Define

$$
D_{p,k}=T_{p,k}-1+pW_p.
$$

**Exact transport identity.**

$$
T_{p,k}F_n=D_{p,k},\qquad
 T_{p,k}^{2}F_n=T_{p,k}D_{p,k}.
\tag{1}
$$

Indeed `n! T = (p-1)! = p W_p - 1`. Thus the change of variable preserves
all `p`-adic valuations and all quadratic residue questions for `r>=1`:

$$
v_p(F_n)=v_p(D_{p,k}),\qquad
 F_n\text{ square modulo }p^r
 \iff T_{p,k}D_{p,k}\text{ square modulo }p^r.
\tag{2}
$$

The second equivalence uses multiplication by the invertible square `T²`,
not multiplication by the possibly nonsquare unit `T` alone. This detail
matters for leading-unit tests at higher precision.

## 2. Complete depth classification

Write `v = v_p(D)` and `u=D/p^v`. For every integer `r>=1`,

$$
F_n\text{ is a square modulo }p^r
 \iff
 \left[v\ge r\right]
 \ \text{or}\quad
 \left[v<r,\ v\text{ even},\quad
 \left(\frac{T u}{p}\right)=1\right].
\tag{3}
$$

If `v>=r`, zero is a square root of the reduced value. Otherwise a square
root must have valuation exactly `v/2`, which requires `v` even. Dividing
by `p^v` reduces the question to the unit `u/T`. Its Legendre symbol is
`(u T / p)` since `T^{-1}` and `T` have the same square class. A nonzero
square root modulo an odd prime lifts to every prime power: from
`x² = a (mod p^s)`, choose `t (mod p)` so that
`2xt = (a-x²)/p^s (mod p)` and replace `x` by `x+t p^s`.
The coefficient `2x` is invertible, so the step exists. For the standard
local criterion see [Conrad, *Hensel’s lemma*, Theorem 2.1 and Example 2.9](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).

Consequences:

* If `p` does not divide `F_n`, every higher-power test has exactly the same
  accept/reject decision as the test modulo `p`.
* If `v` is odd, the first rejecting modulus is exactly `p^(v+1)`.
* If `v` is even and `(T u / p)=-1`, the first rejecting modulus is also
  exactly `p^(v+1)`.
* If `v` is even and `(T u / p)=1`, every power of this prime accepts.

In particular, depth two adds precisely the primes of valuation one.
Depth three can additionally detect valuation two with a nonsquare leading
unit. Divisibility by `p²` is therefore necessary but not sufficient for
all-depth local squareness at a prime that divides the number.

## 3. Every factorial prime is locally blind, at every depth

For `n>=4`, `F_n` is a square modulo every power of every prime `q<=n`.
For odd `q`, `F_n=1 (mod q)` and the elementary lifting argument above
applies. At two, `8 | n!`, hence `F_n=1 (mod 8)`; every odd integer
congruent to one modulo eight is a square modulo every power of two.
For the latter existence assertion, given an odd root modulo `2^s`,
`s>=3`, replacing it by `x+t 2^(s-1)` changes its square by
`t 2^s` modulo `2^(s+1)`, and thus permits the next bit to be chosen.
The Chinese remainder theorem then proves that `F_n` is a square modulo
every positive integer whose prime factors are at most `n`.

This statement concerns existence of modular roots. Restrictions on the
height of a root, such as the repository's R3 prefix method, retain
additional information and are not ruled out by this local blindness.

There is an exact complementary formulation. Since `F_n>0`, it is a
nonsquare if and only if at least one of its prime divisors has odd
valuation. Every such divisor exceeds `n` and yields an obstruction at
`p^(v_p(F_n)+1)`. This is a completeness statement, not an efficient
factoring procedure. The squarefree part of `F_n` already appears in the
repository's conductor and abc work; it should not be presented as a new
invariant.

## 4. All-order tail expansion

Put

$$
A_k=(-1)^k k!,\qquad
 E_j(k)=\sum_{1\le i_1<\cdots<i_j\le k}\frac{1}{i_1\cdots i_j},
 \quad E_0(k)=1.
$$

Use `E_j(k)=0` when `j>k`. These are rational numbers with denominators prime to `p`, because
`k<p`. In the localization of the integers at `p`,

$$
T_{p,k}=A_k\prod_{j=1}^k(1-p/j)
       =A_k\sum_{j=0}^k(-p)^j E_j(k),
$$

and therefore the exact finite identity is

$$
D_{p,k}
 =(A_k-1)+p\bigl(W_p-A_k H_k\bigr)
   +p^2 A_k E_2(k)-p^3 A_k E_3(k)+\cdots,
\tag{4}
$$

where `H_k=E_1(k)` and `H_0=0`. This is a finite polynomial expansion,
so no analytic convergence issue is involved. The first terms coincide with
[Dobson, *A characterization of Wilson–Lerch primes*, equations (16), (18)](https://math.colgate.edu/~integers/q51/q51.pdf),
since `T=k! binom(p-1,k)`. Modulo `p^r`, only terms of
degree below `r` and `W_p modulo p^(r-1)` are needed.

A prime is **singular for this factorial index** when `p | F_n`. By (1),
this is equivalent to `A_k=1 (mod p)`. At such a prime the first digit after
the zero residue is

$$
\frac{D_{p,k}}p
 \equiv W_p+\frac{A_k-1}{p}-H_k\pmod p.
\tag{5}
$$

Here `(A_k-1)/p` is an ordinary integer, not a division of a residue.
Since `T=A_k=1 (mod p)` in the singular case, (5) is also
`F_n/p modulo p`. A nonzero value proves valuation one. A zero value
means only that the valuation is at least two; equation (4), together
with (3), supplies subsequent decisions.

At `k=0`, equations (1) and (4) become the exact identity

$$
F_{p-1}=pW_p.
$$

Thus the prime test always accepts at this offset, the depth-two test
rejects precisely when `p` is not a Wilson prime, and all-depth squareness
requires `v_p(W_p)` odd with square leading unit. The Wilson-prime
necessary condition itself is already B3.4 in the repository.

## 5. A rigorous lower bound on offsets where depth can help

For fixed `k>=1`, `A_k-1` is nonzero. Thus only the finitely many prime
divisors of that fixed integer can be singular. At all other primes,
passing the test modulo `p` already implies passing at every depth.
Consequently higher prime powers can add infinitely many new exclusions
at a fixed offset only at the offset `k=0`, the Wilson case. No assertion
on the infinitude or density of Wilson primes is used.

There is also a uniform, index-dependent statement. If `k>=1` and a
higher-power test gives a rejection that was absent modulo `p`, then

$$
\begin{cases}
  k!\ge n+k, & k\text{ odd},\\
  k!\ge n+k+2, & k\text{ even}.
 \end{cases}
\tag{6}
$$

Indeed a new rejection requires singularity, so the positive prime
`p=n+k+1` divides `|A_k-1|`. This integer is `k!+1` for odd `k` and
`k!-1` for even `k`. It is therefore at least `p`, giving (6).

Define `b(n)=min { k>=1 : k!>=n+k }`. Then all new non-Wilson witnesses
have `k>=b(n)`. Stirling's formula gives

$$
b(n)\sim\frac{\log n}{\log\log n}.
$$

In particular, if `K(n)=o(log n/log log n)`, then for all sufficiently
large `n` no prime `p>n` with `1<=p-1-n<=K(n)` can improve a modular
square test by going to higher powers. This is a limitation on the
method and an exact pruning rule, not an exclusion of Brocard solutions.
A still simpler non-asymptotic bound is
`k >= log n/log log n` for `n>=16`: when `k<=log n`, use
`log n<=log(k!)<=k log k<=k log log n`; if `k>log n` the conclusion
is immediate.

### Counting indices where greater depth can change a decision

Let `X>=4` and `H>=1` be integers. Among `X<=n<=2X`, count the indices for
which at least one prime `p=n+1+k` with `1<=k<=H` accepts modulo `p` but
rejects modulo some higher power. Denote this number by `C(X,H)`. Then

$$
C(X,H)\le \frac{\sum_{k=1}^H\log |A_k-1|}{\log(X+1)}
 \le\frac{H\log 2+\tfrac12H(H+1)\log H}{\log(X+1)}.
\tag{9}
$$

For fixed `k` every such prime is at least `X+1` and divides the nonzero
integer `A_k-1`. The product of the distinct primes in question divides
`|A_k-1|`, so their number is at most `log |A_k-1| / log(X+1)`. Each
pair `(p,k)` determines a single `n`. Summing over `k` can only overcount.
The second inequality uses `|A_k-1| <= 2 k! <= 2 H^k`. In particular,
`H=O(log X)` gives `C(X,H)=O(log X log log X)`, while `H=o(sqrt X)`
gives `C(X,H)=o(X)`. Including the Wilson offset `k=0` adds at most
`pi(2X+1)-pi(X)` indices, which is `O(X/log X)` by the prime number
theorem (an upper Chebyshev bound suffices). Thus even with that offset,
for `H=o(sqrt X)` the proportion of indices benefiting from any extra
prime-power depth tends to zero.

This upper bound counts gains **at individual primes**. It therefore
also bounds changes to the least witness prime and changes in the
accept/reject decision for the entire window, but these three statistics
need not agree: an earlier prime or a later prime in the same window
may already reject. Here the window is defined by `0<=k<=H`, i.e.
`1<=p-n<=H+1`; changing to a bound on the offset `p-n` shifts it by one.

### The exact fixed-window reduction

Fix `H>=1` and take `X` so large that `X+1>max_{1<=k<=H}|A_k-1|`.
Only the offset `k=0` can then give any new prime-power rejection.
Let `P(X)=pi(2X+1)-pi(X)` and let `W(X)` count the primes in
`[X+1,2X+1]` with `p | W_p`. The number of indices with a new
**depth-two rejection at some individual prime** is exactly

$$
P(X)-W(X).
\tag{10}
$$

This is also the number with a strictly earlier first witness prime
when depth two is added, taking a missing witness as infinity: that new
prime is `n+1`, necessarily the earliest possible. For all depths,
replace `W(X)` in (10) by the count of primes in that interval for which
`v_p(W_p)` is odd and the leading unit is a quadratic residue. This count
is at most `W(X)`. These formulas follow directly from (3) at `k=0` and
require no conjecture on Wilson primes. Under the additional hypothesis
`W(X)=o(X/log X)`, both statistics are asymptotic to `X/log X` by the
prime number theorem. Unconditionally each is `O(X/log X)`.

A whole-window gain at depth two also requires that **no** other prime
in the window already reject modulo that prime. It is therefore counted
by (10) minus the number of non-Wilson `p` in the interval for which at
least one `p+k`, `1<=k<=H`, is prime and rejects the factorial at
`n=p-1` by its ordinary quadratic character. This last correction is
bounded above by the number of pairs of primes separated by one of the
fixed positive differences through `H`.

This correction is `o(X/log X)` for fixed `H`, unconditionally. For each
fixed difference `d` from one through `H`, fix `Y` and take the product `M`
of the odd primes `q<=Y` not dividing `d`. Once `X>Y`, every pair `p,p+d`
of primes with `X<p<=2X+1` has `p` in a reduced residue class modulo `M`.
At each such `q` the class `-d` is also forbidden. The Chinese remainder
theorem and the prime number theorem in fixed arithmetic progressions give

$$
\limsup_{X\to\infty}
 \frac{\operatorname{card}\lbrace X<p\le 2X+1:p,\ p+d\text{ prime}\rbrace}{P(X)}
 \le\prod_{\substack{q\le Y\cr q\nmid 2d\cr q\text{ prime}}}
 \left(1-\frac{1}{q-1}\right).
$$

The product tends to zero as `Y` tends to infinity, by divergence of the
sum of prime reciprocals; deleting finitely many prime divisors of `2d`
does not alter divergence. The order of limits is essential: the modulus
is fixed in the prime number theorem. Sum over the finitely many `d` to
obtain the assertion. For the progression theorem see
[the reference used in I3.6, Chapter 11](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf).

Hence the number of **whole-window** gains at depth two is
`P(X)-W(X)+o(X/log X)`; at all depths use the smaller Wilson count specified
after (10). Under the stated scarcity hypothesis these too are asymptotic
to `X/log X`. The correction estimate itself is unconditional, but it is
only an additive estimate: it gives no relative bound if `P(X)-W(X)` is
small. The whole-window argument does not apply to a growing `H` without
additional uniform estimates.

## 6. Reflection between factorial indices

The relation `n+k=p-1` preserves parity. If `k` is odd, then
`A_k-1=-(k!+1)`, so

$$
p\mid n!+1\iff p\mid k!+1.
\tag{7}
$$

At an even `k`, the corresponding right-hand condition is
`p | k!-1`, not `p | k!+1`. The signs must be kept distinct.

For odd `k` with `p² | k!+1`, equation (5) specializes to

$$
\frac{n!+1}{p}\equiv W_p-H_k\pmod p.
\tag{8}
$$

Hence `W_p != H_k (mod p)` forces exact valuation one at the reflected
index. In particular, divisibility by `p²` at one factorial index does
not generally propagate to its Wilson-reflected index.

Examples (ordinary integer arithmetic):

| `p` | `k` | `n=p-1-k` | `W_p mod p` | `H_k mod p` | `v_p(n!+1)` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 0 | 4 | 0 | 0 | 2 |
| 11 | 5 | 5 | 1 | 1 | 2 |
| 23 | 4 | 18 | 8 | 4 | 1 |
| 71 | 7 | 63 | 69 | 67 | 1 |
| 719 | 6 | 712 | 525 | 326 | 1 |

For example, `7!+1=71²`, but `v_71(63!+1)=1`; the first new rejecting
modulus at the reflected index is `71²`. At `(p,k)=(23,4)`, the integer
carry `(A_k-1)/p` equals one, and (5) gives `8+1-4=5 (mod 23)`.
The even rows do not use (8).

### Controls at the three known solutions and Wilson primes

The known solutions are `F_4=5²`, `F_5=11²`, and `F_7=71²`.
Their singular primes `5,11,71` all have valuation two and leading unit one,
so every depth accepts, as the exact classification requires.

The three Wilson primes `5,13,563` illustrate why the valuation and leading
unit must both be retained. The following entries are direct exact checks;
calling them Wilson primes asserts only the displayed divisibility, not
that this is a complete list.

| `p` | `n=p-1` | `v_p(n!+1)` | `(n!+1)/p² mod p` | Local result |
| ---: | ---: | ---: | ---: | --- |
| 5 | 4 | 2 | 1 | Every depth accepts; this is a Brown solution. |
| 13 | 12 | 2 | 4 | Every depth accepts at 13, although `12!+1` is not a square. |
| 563 | 562 | 2 | 290 | Depths one and two accept; depth three rejects. |

For the last row, `290^281=-1 (mod 563)` (equivalently the residue is
562), so the first rejecting modulus is `563³`. For the middle row,
`12!+1=169*2834329` and the leading residue is the nonzero square four;
`21886² < 479001601 < 21887²` proves global nonsquareness.
Thus Wilson-prime status alone does not determine the next square test.

## 7. What remains unresolved

The exact transport and all-order expansions provide a way to organize
and certify every local obstruction. They do not establish that a useful
obstruction occurs at a uniformly bounded distance above every index.
Away from singular primes, more precision gives no additional information.
At singular primes it demands information about Wilson quotients and
higher digits, whose distribution is not supplied by these identities.
The method therefore gives an exact hierarchy and explicit barriers,
not a global solution or an asymptotic elimination theorem.
