# Independent mathematical review: A9 square cofactors

Date: 2026-12-09. Reviewers: an independent fresh-context ChatGPT mathematical
referee and a separate computation subagent. This is AI review, not human
review, a novelty assessment, or an end-to-end Lean verification.

## Verdict and scope

| Claim | Verdict | Scope |
| --- | --- | --- |
| A9.16 | Passed, two independent reviews | Ordinary abc implies a uniform eventual Pell-index cap of two for every positive square-cofactor representation. |
| A9.17 | Passed | Integral Möbius components, the LCM identity for arbitrary finite divisor-closed sets, and the finite totient budget. |
| A9.12 | Passed | The unconditional asymptotic limsup bound with the stated exact constant. |
| A9.13–A9.15 | Passed after the recorded display correction | Normalization, unrestricted unique divisor classification, and trichotomy; source-to-English comparison completed. |
| A9.19 | Passed | Exact rational margin and the natural-number power contradiction; upstream analytic hypotheses remain explicit. |
| A9.8 / A9.18 | Separate computational evidence | A proof of an asymptotic estimate does not certify a finite enumeration. |

No invalid inference was found. The integrated proof uses the corrected exact
kernel sandwich. The decimal approximation of the counting constant was
corrected from a draft value to `2.36812877221268049234...`. The constant is
described as explicit; optimality for Pell admissible sets has not been proved.
An integration review also caught and corrected a displayed existential
quantifier that shadowed the fixed variable `x` in A9.13. The corrected
equivalence quantifies only `y`; the Lean statement already fixed `x`.

## Normalization and index conventions

Valuations in `s² | D Y²`, with `D` squarefree, force `s | Y`, since
`2 v_p(s) <= 1 + 2 v_p(Y)` has integral sides. Positive representations
therefore correspond exactly to positive Pell points with `y | Y`.

The fundamental unit is the least positive integer-coordinate unit of norm
`+1` in `Z[sqrt(D)]`. A generator of the maximal order or of norm `-1`
must not be silently substituted. For this convention the positive points
are unique positive powers. The addition formula and `gcd(x_k,y_k)=1`
give `gcd(y_(m+n),y_n)=gcd(y_m,y_n)`; the Euclidean algorithm proves strong
divisibility, including when `y_1 > 1`.

The counterexample `D=2, Y=420`, with indices `{1,2,3}` and not `6`, is
valid. General admissible sets need not be principal divisor ideals.

## A9.16: radical bound and uniform quantifiers

For even `x`, the triple `(x-1,2,x+1)` is positive and pairwise coprime.
Primes from `x²-1` divide `n!`; the remaining prime `2` does because `n>=2`.
For odd `x`, use `((x-1)/2,1,(x+1)/2)`. Its radical also divides
`R=rad(n!)`. The endpoints `x=2` and `x=3` cause no exception.

The resulting common estimate `x+1 < 2 K_epsilon R^(1+epsilon)` uses one
abc constant for one fixed epsilon. It does not require any coprimality
condition on `s`. Because `alpha > 2 sqrt(D)`, an index at least three
forces `x > 4 D^(3/2)`.

The integer criterion

```
2^100 D^150 >= B^100 R^101,  B >= max(1, K_(1/100)),
```

has the correct direction and exponents. Taking positive hundredth roots
gives the needed comparison, including equality because the height and
growth estimates are strict. Positivity of `B` is essential.

Both reviewers independently confirmed the sixteen-band alternative.
For `n>1024`, primes in `(n/(2j),n/(2j-1)]`, `1<=j<=16`, exceed `sqrt(n)`
and have factorial valuation `2j-1`. Exact arithmetic gives

```
H_32 - H_16 = 13981692518567 / 20629078984800,
(3/2)(H_32-H_16) - 101/100 = 18289200427 / 2750543864640 > 0.
```

Sixteen fixed applications of PNT and `log R ~ n` therefore make the
criterion hold for all sufficiently large `n`. The constant is fixed
before `n` varies, so the cutoff is uniform over `s,x`. No numerical
cutoff or effective abc constant follows. The result does not assume
`n!+1` is square and does not prove eventual absence of representations.

## Kernel asymptotic used in A9.12

For fixed `J` and `n>(2J+1)^2`, define

```
T_J(n) = sum_(j=1)^J [theta(n/(2j-1)) - theta(n/(2j))].
```

All primes above `n/(2J+1)` exceed `sqrt(n)`, so their odd valuations
correspond precisely to these bands. Therefore

```
T_J(n) <= log D_n <= T_J(n) + theta(n/(2J+1)).
```

The open lower and closed upper endpoints are correct. Fixed-`J` PNT,
followed by `J -> infinity`, proves `log D_n / n -> log 2`. This does
not assume a quantitative error estimate from the older heuristic A5.1
or uniformity in a growing family of prime intervals.

## A9.17: LCM and logarithmic error

For a prime power `p^a` that occurs in the sequence, let `r_a` be its
least positive occurrence. Strong divisibility implies
`p^a | y_k iff r_a | k`, and `r_a | r_(a+1)` when both are defined.
Möbius inversion then yields

```
v_p(C_k) = #{a : r_a = k} >= 0.
```

This proves the integrality of each positive rational Möbius component.
For a divisor-closed set `S`, the exponents whose ranks belong to `S`
form an initial segment of length `max_(k in S) v_p(y_k)`. This proves
the LCM identity prime by prime. The proof establishes the arbitrary
finite divisor-closed version directly, rather than assuming Nowicki's
initial-interval theorem already states it.

For `k>1` the denominator term in the Binet formula cancels by
`sum_(d|k) mu(k/d)=0`. With `q=alpha^(-2)`, the absolute logarithmic
error is at most

```
sum_(d>=1) q^d/(1-q) = q/(1-q)^2 = 1/(4 D y_1²) <= 1/12.
```

The last inequality uses `D y_1²=x_1²-1>=3`. The exception `C_1=y_1`
is handled separately, as required. The sign and number of error terms
in the packing inequality are correct.

## A9.12: counting constant and uniformity

Put `L=log alpha`, `T=log(Y/y_1)` and `E=1/(4 D y_1²)`.
Growth gives `M-1 <= T/L`. The finite packing budget implies

```
sum_(k in S) phi(k) <= 1 + T/L + T E/L²
                    <= 1 + log(Y)/L + log(Y)/(12L²).
```

For factorials, `L >= (log D)/2 + log 2` has linear growth in `n`,
while `log Y=O(n log n)`. The error is consequently
`O(log n/n)`, uniformly in the changing fundamental unit. The main
term gives the coefficient `1/log 2`.

Bateman's counting theorem counts indices with multiplicities of totient
values, not distinct totient values. If `A=zeta(2)zeta(3)/zeta(6)`, then
for each fixed positive `delta`, sorting all totients gives a constant
`C_delta` such that every finite set of `M` distinct indices satisfies

```
sum phi(k) >= M(M+1)/(2(A+delta)) - C_delta.
```

Combining the bounds, dividing by `log n`, taking the upper limit and
then letting `delta` decrease proves the exact stated limsup constant.
This argument also handles sequences along which `M(n)` alternates
between bounded and unbounded values. It supplies no finite cutoff.

## Sources checked during review

- Bateman (1972), §1, definition of `A(x)` and equation (1.1),
  <https://matwbn.icm.edu.pl/ksiazki/aa/aa21/aa2115.pdf>.
- Nowicki, arXiv:1310.2416, Theorem 2.1,
  <https://arxiv.org/pdf/1310.2416>.
- Selberg (1949), equation (1.1), p. 305,
  <https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf>.

The branch's written proof passed these independent reviews. Machine
verification and finite computational results have their own records.
