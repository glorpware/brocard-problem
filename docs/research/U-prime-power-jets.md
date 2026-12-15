# External-prime depth: computational evidence

Three exact comparisons distinguish first witness bases in a short window,
all reflected factorial indices at small primes, and the special midpoint
`p=2n+1` at larger primes. The ranges differ. The companion
[branch note](../../branches/U-external-prime-depth.md) gives the theory.
The integers involved are exact; no abc or distribution assumption is used.

## 1. First witnessing prime in a window

[Python code](../../scripts/modular/prime_power_jets.py) ·
[Deterministic output and selected certificates](../data/u-prime-power-jets-100000.json)

```sh
python scripts/modular/prime_power_jets.py --through 100000 --window 256 \
  --output docs/data/u-prime-power-jets-100000.json
```

Write $F_n=n!+1$. For each $4\le n\le100000$ consider prime **bases**
$n<p\le n+256$. A test at depth $j$ rejects if $F_n$ has no square root
modulo $p^j$. The first witness is the least rejecting prime base, with
missing represented by zero. Comparing $p-n$ is not comparing $p^j-n$.

Method A uses a prime sieve and sets $h=(p-1)/2$. For every odd prime,

$$
(p-1)!\equiv(-1)^h(h!)^2(2^p-1)\pmod {p^2}.
$$

Indeed pairing each $j$ with $p-j$ supplies the factor $1-pH_h$ after
expansion. In the binomial sum $2^p-2$, divide by $p$ and reduce modulo $p$:
$\sum_{j=1}^{p-1}(-1)^{j-1}/j=H_{p-1}-H_h=-H_h$ by pairing inverse residues.
This proves the identity. The program computes $h!$ with descending exact
128-factor chunks, obtains the Wilson quotient, traverses complementary
tails and applies Euler's criterion after scaling by the unit square $T^2$.
Method B uses trial division, direct forward factorials with 256-factor
integer blocks and Jacobi reciprocity. It uses no Wilson quotient. The two
methods compare every first-witness row and every singular event, sharing
Python integer arithmetic and the final reporting code.

For $p^2\mid F_n$ the program compares direct and backward complementary
residues to at least six digits, increasing precision if the residue is still
zero. Once a nonzero digit is known it checks the valuation and unit by Euler's
criterion and reciprocity. Every prime outside this list has its permanent
decision by depth two. Thus all-depth decisions use the proven local criterion,
not extrapolation from a fixed number of digits. Separate small checks cover
3,730 residues at primes 2, 3, 5, 7 through precision four, 1,593 exact
complementary identities for $p\le113$, and all 62 singular first-digit
formulas in that small range.

| Maximum $p-n$ | Excluded mod $p$ | Excluded mod $p^2$ | Excluded at any depth |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 9587 | 9588 |
| 2 | 4806 | 14393 | 14394 |
| 4 | 14135 | 23100 | 23101 |
| 8 | 30644 | 37892 | 37892 |
| 16 | 54929 | 59795 | 59795 |
| 32 | 81481 | 83406 | 83407 |
| 64 | 96856 | 97230 | 97230 |
| 128 | 99911 | 99918 | 99918 |
| 256 | 99994 | 99994 | 99994 |

Among the 99,997 indices, each test family leaves only 4, 5, 7 at width 256.
The largest first prime-base offset remains **215**, uniquely at **99888**.
There are 9,827 valuation-one incidences. Depth two improves the first prime
base at 9,593 indices: 9,587 at offset one and six at larger offsets:

| $n$ | Improved $p$ | $p-n$ | $F_n\bmod p^2$ |
| ---: | ---: | ---: | ---: |
| 14 | 23 | 9 | 23 |
| 43 | 59 | 16 | 2360 |
| 712 | 719 | 7 | 143800 |
| 3024 | 3041 | 17 | 8423570 |
| 14527 | 14557 | 30 | 3377224 |
| 59124 | 59167 | 43 | 2874214526 |

Exactly six pairs $(n,p)$ have $p^2\mid F_n$ in this scan:
$(4,5),(5,11),(7,71),(12,13),(23,47),(562,563)$. Each valuation is two.
The first three give the known squares; the fourth has unit four modulo 13.
At the last two, the leading units 19 and 290 are nonsquares modulo 47 and
563 respectively. Depth three improves the first prime base from 59 to 47
at $n=23$ and from 569 to 563 at $n=562$. It agrees with the all-depth
answer at **every** index in this window. This does not reduce the least
obstructing modulus or improve the already established search range.

SHA-256 of ASCII rows `n,p_mod_p,p_mod_p_squared` followed by LF:
`588ca227ad364e03c565c6dc78797a80cec75b0df05e3ac9252a7446d5257885`.
For singular valuation-one rows `n,p,((n!+1)/p mod p)` followed by LF:
`67971d9f6097e6eb7d6fc4b685299cef6303bd13516bb17bd0d9137bbfecaaa8`.
Rows are sorted by $n$, then by $p$ where applicable.

## 2. The full triangular domain

[C++ code](../../scripts/modular/prime_jet_reflections.cpp) ·
[Complete lifted and odd resonant lists](../data/u-prime-reflections-100000.json)

```sh
g++ -O3 -std=c++17 scripts/modular/prime_jet_reflections.cpp -o /tmp/jetreflect
/tmp/jetreflect 100000 > docs/data/u-prime-reflections-100000.json
```

All 454,396,535 pairs $(p,n)$ with odd prime $p\le100000$ and $0\le n<p$
are covered, without a restriction on $p-n$. There are 9,591 primes, 21,533
singular rows $p\mid F_n$, and 7,186 singular rows with odd $n$. The seven
rows with $p^2\mid F_n$ are the six above and $(n,p)=(229,613)$. For that
row the reflected index $k=p-1-n=383$ has $F_k\equiv253p\pmod {p^2}$.
The only odd singular rows with $H_n=W_p\pmod p$ are $(n,p)=(5,11)$ and
$(23,47)$, both self-reflected. There is no distinct odd pair in this range
whose two members are both divisible by $p^2$. This finite result leaves
open the possible existence of nonzero opposite digits elsewhere.

The first program uses a sieve, tabulates $n!$ forward modulo $p^2$ and
compares the two actual digits. The second uses trial division and a backward
Wilson factorial, then tracks $T_k=\prod_{j=1}^k(p-j)$ modulo $p^2$ and its
polynomial derivative $T' _ k$ modulo $p$. It updates the derivative before
updating the product. At a singular row, $T_k=1\pmod p$, so
$T' _ k=-H_k=-H_n\pmod p$. The second computation therefore tests harmonic
resonance by $W_p+T' _ k=0\pmod p$, independently of the first computation's
digit sum. The two computations compare all lifted and odd resonant rows,
including their two residues, plus the four counts above. All intermediate
products fit into unsigned 64-bit integers for the allowed range.

## 3. Midpoint primes through one million

[C++ code](../../scripts/modular/prime_jet_midpoint.cpp) ·
[Counts and every combined quotient hit](../data/u-midpoint-1000000.json) ·
[Midpoint proof](U-midpoint.md)

```sh
g++ -O3 -std=c++17 scripts/modular/prime_jet_midpoint.cpp -lgmpxx -lgmp -o /tmp/jetmid
/tmp/jetmid 1000000 > docs/data/u-midpoint-1000000.json
```

The code requires GMP's C++ headers and libraries and a compiler supporting
unsigned 128-bit intermediates. It covers all primes $11\le p\le10^6$ with
$p\equiv3\pmod4$, hence $n=(p-1)/2\ge4$. The first method uses a sieve
and two GMP accumulating remainder trees: one for $(p-1)!\bmod p^2$ and one
for $n!\bmod p$. Each tree passes the product preceding a node modulo its
modulus to its children, multiplying by the left sibling's product on a
right descent. Initial factors before the first leaf are included as a seed.
The second method tests primality by trial division and multiplies $n!$
directly modulo $p^2$. Both the sign and the congruence

$$
(n!)^2\equiv1-p\bigl(W_p+2q_p(2)\bigr)\pmod {p^2}
$$

are checked at every prime. The direct method uses a reciprocal to estimate
an unsigned quotient: for $a<2^{64}$ and odd $m=p^2$, replacing $2^{64}/m$
by its floor gives an estimate for $\lfloor a/m\rfloor$ at most one too small.
One conditional subtraction restores the exact residue. Here $a<p^3<2^{64}$.

| $p\bmod 8$ | Primes | $n!\equiv+1$ | $n!\equiv-1$ | Unit rejects | Valuation-one rejects | Additional depth-three rejects |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 19652 | 9786 | 9866 | 9786 | 9865 | 0 |
| 7 | 19668 | 9917 | 9751 | 0 | 9750 | 1 |

Among those 39,320 primes, only 11, 31 and 47 satisfy
$W_p+2q_p(2)\equiv0\pmod p$. At 31, $15!\equiv+1\pmod{31^2}$, so this
quotient hit is **not** singular for the successor. At 11 and 47 the minus
sign lifts; the leading units are 1 and 19. The latter rejects at depth
three. Thus for $2n+1\equiv3\pmod8$ prime in the stated range, only $n=5$
survives at that prime. For residue seven, the 9,917 positive signs all
pass at every depth. No conclusion is drawn here about other prime bases
or the distribution of the combined quotient beyond the scan.
