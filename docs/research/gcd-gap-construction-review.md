# Independent review of the exact-gcd attainable-region proof

**Date:** 2026-12-09.

**Reviewer:** the abc-theory subagent, independent of the research-map subagent
who wrote the construction.

**Object reviewed:** [gcd-gap-construction.md](gcd-gap-construction.md), the
construction and converse intended for J8.4.

**Verdict:** the written mathematical argument is accepted. The existence of
every point in the stated closed triangle is unconditional. Identification of
that triangle as the entire limiting region uses ordinary abc through J7.1.
This verdict is an independent AI review of the written proof; it is not Lean
verification and does not certify a priority claim in the literature.

## Claims and scope checked

For fixed k >= 2, the statement prescribes any pair

\[
0\le\gamma\le1,\qquad
1-1/k+\gamma/k\le\delta\le1.
\]

It constructs powers strictly above and below F = n!, with power-to-factorial
ratio tending to one, logarithmic gap exponent delta, and logarithmic gcd
exponent gamma. The actual gcd on both sides is an explicitly chosen h^k.
The fixed-degree qualification is necessary and is present. The assertion is
eventual in n, so excluding finitely many indices when defining the construction
causes no quantifier gap.

## Adversarial checks of the construction

1. **The endpoint gamma = 1 leaves enough room.** The quantity
   c_n = k log(n R^2)/log F tends to zero from above using only R <= 4^n and
   log F/n tending to infinity. Taking theta_n = min(gamma,1-c_n) therefore
   gives theta_n tending to gamma while ensuring
   y = F^{1/k}/h >= n R^2. Without this adjustment, the full kth-power divisor
   can leave y smaller than the primorial step. The supplied proof explicitly
   repairs that genuine endpoint obstacle.

2. **The floor loss has the correct direction.** For
   h = product p^{floor(theta_n v_p(F)/k)}, one has h^k dividing F and
   0 <= theta_n log F-k log h < k log R. Hence log h/log F tends to gamma/k.
   The estimate remains valid at theta_n = 0. It does not require the prime
   number theorem or an asymptotic formula for factorial power-free parts.

3. **The displacement remains small even when delta = 1.** With
   B = R+F^{delta-1+1/k}/(n h), division by y gives the exact expression
   R/y+F^{delta-1}/n. Because y >= n R^2 and delta <= 1, it is at most
   1/(nR)+1/n <= 3/(2n). Thus B/y tends to zero at every edge and vertex of
   the region, including gamma = delta = 1.

4. **The floor/ceiling choices have the required signs.** The proposed t_+
   lies in [y+B,y+B+R), and t_- lies in (y-B-R,y-B]. Since B >= R, both have
   distance between B and 2B from y. For n >= 6, 2B <= y/2, so t_- is
   positive and both t values lie in [y/2,3y/2]. They cannot equal y. There is
   no hidden use of the non-power property of n! in this step: the deliberate
   displacement enforces strict signs even if y were an integer.

5. **The gcd is exact, including shared primes of h and F/h^k.** Both t
   values are congruent to one modulo R, so gcd(F,t) = 1. Therefore
   gcd(F,h^k t^k) = h^k gcd(F/h^k,t^k) = h^k. The conclusion is unaffected
   by common prime factors between h and F/h^k. This removes a possible
   ambiguity that a heuristic replacement of the actual gcd would introduce.

6. **The two gap bounds control the logarithm from both sides.** Factoring
   t^k-y^k into (t-y) times its k positive monomials, and using
   y/2 <= t <= 3y/2, gives exactly
   k 2^{-(k-1)} h B F^{1-1/k} <= D
   <= 2k (3/2)^{k-1} h B F^{1-1/k}.
   The factor h results from h^k y^{k-1} = h F^{1-1/k}; no power of h is
   lost. The constants depend only on the fixed k.

7. **The logarithm of a sum is handled correctly at zero excess.** Put
   e = delta-(1-1/k+gamma/k) >= 0. The two terms in B have normalized
   logarithms tending to 0 and e. The maximum/sum comparison proves
   log B/log F tending to e, including e = 0. The argument does not assume
   that the second term dominates the primorial or even tends to infinity.

8. **All requested limits follow simultaneously.** The exact gcd and floor
   estimate give gamma. The two-sided gap estimate gives
   (1-1/k)+gamma/k+e = delta. The separate displacement bound gives
   m_+^k/F and m_-^k/F tending to one. In particular, delta = 1 is compatible
   with D/F tending to zero: the normalizations involve different scales.

## Conditional converse checked

J7.1 supplies r_n(D) >= (H/g)^{a-1/k}/(K^aR), for every fixed a below one
and above 1/k. Since every prime divisor of g is at most n, r_n(D) divides
D/g. Multiplication by g gives

\[
D\ge H^{a-1/k}g^{1-a+1/k}/(K^aR).
\]

For a sequence with m^k/F tending to one, log H/log F tends to one. Taking
the limit first for a fixed a, then sending a to one, yields
delta >= 1-1/k+gamma/k. The constant K may depend on a, and this order of
limits correctly avoids requiring a uniform or numerical abc constant.

The remaining sides of the triangle follow from 1 <= g <= F and 1 <= D < F
eventually. The proof expressly concerns convergent pairs or subsequences with
limits; it does not assert convergence for every sequence. The earlier,
weaker E1.2 inequality would not suffice for the stated boundary, but the note
correctly identifies the stronger J7.1 input.

## Limitations and editorial points

No mathematical correction is required. The unconditional existence theorem
should remain distinguishable from its conditional converse when registered
or summarized. Its h differs from the direct rounding construction at the
endpoint gamma = 1; the reduction in theta_n is intentional. The proof is not
a computational search, an effective abc estimate, or a classification of
unit shifts. The branch-overlap and literature-priority assessments are
separate provenance questions and were not inferred from this mathematical
review.
