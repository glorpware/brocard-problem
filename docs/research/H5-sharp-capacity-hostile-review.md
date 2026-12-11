# Independent hostile review: sharp factorial-block capacity

Date: 2026-12-10. Reviewer: OpenAI ChatGPT, independent subagent
`/root/independent_certificate`.

**Outcome: PASSED for the written statements and deductions identified below.**
No mathematical blocker was found. This is an independent AI proof review,
not a human review, publication certification, Lean build, or axiom audit.

## Reviewed object and independence

I read the complete canonical manuscript
`docs/research/H5-sharp-capacity-proof.md`, including the final subsection
“Choosing a nonconsecutive split explicitly.” Its reviewed SHA-256 is

`eed6b5e678d430b53c6778dc0e484bd925d3832441edcd060cee60d353e9b8fd`.

I did not author the analytic proof or the constructive converse. My earlier
contribution was a separately written exact weighted-prime prefix verifier and
an elementary finite layer-identity check. Thus I independently reviewed the
mathematical deductions, including their use of the finite certificate I had
produced. I did not modify the manuscript or register claims during this review.

## Exact scope of the pass

1. The uniform weighted-prime estimate
   `sum_{p<=y} log(p)/(p-1) >= log(y)-.5782` for every real `y>=34000`,
   using the certified finite prefix and the stated published theta estimates.
2. For every hypothetical Brocard solution with `n>=10^9`, the strict bounds
   `K_odd(d_o)>.924 sqrt(n)` and `K_odd(d_e)>.462 sqrt(n)` on the odd and
   even normalized neighbors.
3. The 29220-free neighbor and 14610-free odd-part classifications as valid
   deductions from those bounds **and the repository's accepted published
   input P2.1**. This review does not rerun or independently certify the
   historical search.
4. The fixed-c complete-block capacity asymptotic, its subcritical exclusion,
   and its critical construction with logarithmic error `o(n)`.
5. The simple supercritical polynomial-balance construction.
6. The terminal-prime fixed-cardinality product lemma, including its PNT
   quantifiers and multiplicative mesh.
7. The minimum-capacity-crossing construction producing, for each prescribed
   selected-factor parity separately and every sufficiently large n, unitary
   splits with both factors asymptotic to `sqrt(n!/4)` and
   `K_odd(u)/sqrt(n) -> exp(1/2-gamma)/2^epsilon`.
8. The exact terminal-product algorithm and the explicit selection of a
   nonconsecutive split, without preserving a chosen size orientation after
   that last selection.

The pass does not cover unrelated exponent-count tables, a numerical onset for
the converse, a broader search range, full Brocard classification, or any Lean
formalization.

## Primary-source audit

I personally opened the primary author PDFs during this review:

- Broadbent–Kadiri–Lumley–Ng–Wilk, arXiv:2002.11068v2, via
  <https://arxiv.org/pdf/2002.11068>. I inspected Corollary 2.1 on PDF page 4
  and Corollaries 11.1–11.2 on PDF page 16, both in parsed text and rendered
  page images. Their applicable inputs are the global upper constant
  `1+1.93378e-8`, the upper error `.024334 x/log^3 x` for `x>1`, and the
  two-sided `.2 x/log^2 x` error for `x>=3594641`. The manuscript applies
  the last estimate only for `y>=3600000`, safely inside its domain.
- Dusart, arXiv:1002.0442v1, via <https://arxiv.org/pdf/1002.0442>. I inspected
  Theorem 6.11 and its proof on PDF pages 10–11, including the displayed
  identity and the definition of its constant. The geometric sum over powers
  of p equals `log p/[p(p-1)]`, yielding exactly the weighted-prime identity
  used in the manuscript. I inspected the rendered page containing it.
- Naciri, *Integers* 25 (2025), A71, via
  <https://math.colgate.edu/~integers/z71/z71.pdf>. Its Theorem 1(i) and its
  introductory description of the older search support the comparison made
  in the note.

I opened the Berndt–Galway publisher page at
<https://link.springer.com/article/10.1023/A:1009873805276>, whose abstract
states the search endpoint `10^9`, and read the exact P2.1 claim/source rows.
I did **not** obtain and inspect the full original Berndt–Galway paper or its
historical implementation in this review. The classification pass is therefore
a deduction from the already accepted P2.1 input. I also did not separately
open the original Rosser–Schoenfeld paper: Dusart's inspected primary article
states the exact identity needed here. The published theta proofs and the
prime number theorem were not independently reproved.

## Attempts to break the explicit argument

### Integral and tail signs

Adding the finite correction to Dusart's identity leaves a **negative** tail
over primes greater than y. Both that sign and the negative sign before the
theta-error integral are correct. An upper bound on the integral, rather than
an absolute-value estimate of the larger two-sided error, is sufficient.

The integer-tail summation-by-parts identity is correct, with the final
`log(K)/K` endpoint vanishing at infinity. Replacing prime terms by all integer
terms preserves the required upper bound. The floor-y denominators stay
positive on the stated range. Both resulting positive error functions
decrease there.

### Whole-block exclusion and normalization

For a capped factor, every odd prime `p<=n/(k+1)` is absent, because its
factorial exponent is at least `k+1`. Equality at the cutoff is therefore
handled in the right direction. The excluded prefix includes the full
factorial 2-block; adding `delta*n*log 2` is a valid overestimate for the
even normalized factor's actual 2-block, and adding nothing is correct for
the odd factor. Legendre's digit-sum error gives exactly the sum used in (5).

The elementary bound `pi(y)<=y/3+2` follows by counting residues 1 and 5
modulo 6 and adding 2 and 3. It does not import the potentially unnecessary
external pi estimate. The cutoff inequalities point in the correct directions:
the lower bound places y above 34000, while the upper bound controls the
error through `y/n<1/(c sqrt(n))`.

### Uniformity, strictness and numerical margins

The functions replaced by their values at `10^9` are decreasing throughout
the required range. The integral upper bound on `log(n!)` and the factor
height lower bound are used in the correct directions. The resulting
negative contradiction margin excludes the non-strict cap, so the conclusion
is genuinely strict even when `c sqrt(n)` is an integer.

I recomputed the scalar checks with my own exact logarithm enclosures and
integer/rational arithmetic. In particular:

- `gamma < H_200000-log(200000) < .577218166 < .57722`;
- `.212167/(15.09)^2+17.1/3599999 < .000937`;
- `.5-log(.924)-.5782 > .000843`;
- the uniform error in (11) is below `.000617`;
- the less-rounded net margin exceeds `.000226680703623`.

The exact lower bound I obtained for that last margin is

`7521265746226911767 / 33180000000000000000000`.

The squares `29219^2=853749961` and `14609^2=213422881` give the stated
integer thresholds. The large 2-adic block supplies the larger threshold
on the even factor when classifying all prime exponents. Multiplication by
2 preserves odd exponents. All three known Brown pairs satisfy the very
weak k-free restrictions at these large k values.

## Attempts to break the converse

### Fixed versus moving parameters

For fixed `0<c<1`, the cutoff lies above `sqrt(n)` eventually, so every
allowed odd prime has only its first Legendre term. The equality of the
eligible blocks with the strict prime tail is exact, including a prime at
the cutoff. The weighted-prime asymptotic is evaluated only once; the
`O(pi(y) log n)` floor error is `O(sqrt(n))`, avoiding any invalid summation
of nonuniform PNT errors. Normalizing by 4 changes only a constant term.

The critical cap construction proves only logarithmic balance and is correctly
labelled as such. The stronger construction does not substitute a moving c
into that asymptotic: fixed lower and upper c values sandwich the first
crossing and prove `k_n/sqrt(n)->c_epsilon`.

### Existence and jump size

For sufficiently large n, a fixed supercritical c supplies a linear capacity
surplus, whereas the reservation `log R_n` is only of order `(log n)^2`.
The crossing therefore exists. Its minimality gives the stated overshoot
bound. Eventually `k_n>1` and `k_n+1<sqrt(n)`, so the jump from k-1 to k
contains exactly the primes in `(n/(k+1),n/k]`. That interval has bounded
length at `k=k_n`, and the jump mass is `O(sqrt(n) log n)`.

Thus T is simultaneously at least `10(log n)^2` and `o(n)`. There is no
problem with the definition starting at positive k: eventually the crossing
is above 1. Minimality also forces an actual jump and therefore an odd block
of exponent exactly k_n.

### Terminal-prime products

The total terminal-prime mass is asymptotic to n/2, so the least r exists.
Minimality gives both cardinality bounds. The lower bound on T forces
`r>=10 log n`; the upper bound gives `r=o(n/log n)`. PNT then provides
enough terminal primes in each of the two separated subintervals used in
the proof. The inequality `U_{r-1}>L_r` follows with a strict margin because
`10 log(5/4)>1`.

The coordinate path is valid: moving coordinates from the last to the first
preserves their strict ordering, and every elementary step changes one prime
to the next prime. Hence its multiplicative jumps are at most Gamma_n.
PNT supplies Gamma_n tending to one uniformly over these terminal primes;
no growing-parameter short-interval assertion is being smuggled into that
step. The finite algorithm skips whole monotone phases and binary-searches
the unique crossing phase, rather than needing exponential enumeration.

### Exact exponents and parity after removing products

Both straddling products are products of terminal primes already dividing B.
Removing either one leaves an integer unitary divisor with the prescribed
2-block allocation. Its exponent-k_n block survives because k_n>1 whereas
terminal blocks have exponent 1. Thus the exact maximum remains k_n, not
merely at most k_n. The size orientations in the manuscript are correct
despite the subscripts referring to removed products.

### Explicit nonconsecutivity

For every n>=4, Bertrand supplies an odd prime strictly above n/2 and at
most n. Its exponent in n!/4 is exactly one. Hence N is nonsquare, making
`B/sqrt(N)` irrational. The integer products cannot equal this target:
the two selected factors are strictly on opposite sides of sqrt(N).

They nevertheless have the same prescribed parity. Every unitary split of
this even N has one odd and one even member. Therefore these selections
cannot merely interchange the members of one unordered pair: they give
two distinct unordered pairs. Since `x(x+1)` is strictly increasing, at
most one unordered positive factor pair can be consecutive. The exact
comparison choosing a nonconsecutive pair is therefore valid. Either choice
has the same k_n and the same Gamma_n size bound, so choosing between them
preserves both limiting conclusions. The note correctly withdraws a fixed
size orientation after this selection.

## Limitations of the result and review

The sharpness theorem concerns relative size and complete-block capacity. It
does not approximate the unit difference on its own scale. The nonconsecutive
construction makes that distinction explicit, and does not show a failure of
methods that retain exact congruences, Pell structure, or the gap of one.
The odd and even caps are separate constructions, as they must be because
one factor receives the high 3-block.

No full repository test suite, published search replay, Lean compilation,
formal axiom audit, or publication-priority search was performed as part of
this proof review. The finite balanced-factor certificates, if supplied,
remain a separate replay obligation.
