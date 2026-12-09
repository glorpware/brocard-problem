# Independent mathematical review of the E6 continuation

Date: 2026-12-09. Reviewer: ChatGPT subagent hostile_math_review.

Scope: `branches/E-factorial-elliptic-refinements.md`, claims E6.7, E6.8, E6.9, and E6.11, using the previously reviewed E6.1–E6.6 as dependencies. E6.10 and its finite certificate are outside this review. The reviewer did not participate in drafting the new proofs and did not use the author's or scout's proof notes. The repository was not edited by this reviewer.

## Verdict

**PASS: E6.7, E6.8, E6.9, and E6.11. No substantive invalid inference remains in the reviewed text.** These conclusions require neither abc nor GRH. Completeness for all primitive tuples retains the explicitly acknowledged full Mordell–Weil database dependency from E6.1.

Two transcription errors were found in the initial review copy: equation (42) omitted the plus sign before its error term, and the valuation-loss display omitted the plus sign between its two fractions. The author corrected both, and the reviewer reread the corrected displays. The latter correction is mathematically necessary: the intended expression is a sum, not a product.

## E6.7 — PASS

The primitive doubling formula from E6.1 gives an equality for the reduced numerator, not merely an unreduced upper bound. Since `a_r^2 > 6 b_r^2`, its logarithmic error satisfies `0 < delta_r < log 4`. Summing the recurrence gives

\[
0<\kappa r^2-h_r<\frac{\log4}{3}
\]

uniformly for every positive integer `r`. The strict upper bound follows from the strict gap in the first summand, even when the remaining infinite tail is replaced by its geometric upper bound. Canonical-height quadraticity identifies the limit at `rQ` with `kappa r^2`.

The elementary logarithm estimates establish `3 < kappa < 4` and `D < 1/2` with the stated normalization. Consecutive positive squared indices differ by at least three, so the one-sided bounded error really does imply strict monotonicity at every positive index. It follows that `R_n Q` attains the minimum for every `n`, including `0,1,2`, and that `(5/2) R_n^2 < log H_min(n) < 4 R_n^2`. There is no unjustified inference from monotonicity along doubling alone; the uniform canonical-height error is the additional essential step.

## E6.8 — PASS

The local lower bound is valid also at `2` and `3`: at `2` it uses the mandatory exponent `max(k_2-1,0)`, and at `3` subtracting `lambda_3=1` only weakens the exact exponent `k_3`. The estimate `lambda_p log p < p^2/2` holds at good primes by E6.7 and `rho_p <= p/2`, and separately at the two bad primes. Summing these distinct prime-power constraints proves (23).

For `m=floor(n^(1/3))`, all inequalities in the explicit error accounting have the correct directions. In particular, the nonnegative coefficient `n/m-1` permits substitution of the possibly negative bound `log(m!) >= m log m-m` at `m=2`. The two polynomial costs total at most `m^3/2 <= n/2`; together with the logarithmic cutoff loss this gives (24), strictly, for every `n>=8`.

For `0<epsilon<=2/3`, the proposed onset is automatically at least eight and ensures `epsilon log(n!) >= 4n`. Combined with (21) and (24), this proves the stated strict height bound. For larger epsilon, `H>=25` suffices. The secondary asymptotic improvement (27) also follows: its prime-square loss is `O(n)`, and the factorial-block rounding errors are `o(n)` at the stated cutoff. The numerical onset is correctly restricted to the earlier `2/3-epsilon` exponent.

## E6.9 — PASS

Equation (28) correctly takes the maximum of the direct local exponent and the exponents supplied by other primes' ranks. The factors at `2` and `3` are already mandatory at their full exponents in `3n!/P(n)`, so their deficits vanish. Only good primes with `lambda_q>1` can contribute.

For fixed good `q`, the bound `M_q(n) <= floor(log_q(n/2))` is valid. At `n=2q lambda_q`, the difference between `k_q(n)` and this logarithmic bound is at least `lambda_q`. Thereafter it is nondecreasing: a jump of the logarithmic term occurs only at `n=2q^j`, where the factorial valuation jumps by exactly `j>=1`. This proves the explicit stabilization threshold.

For `lambda_q=2` and `q>=17`, the Hasse inequality implies `p>3q^a` whenever `q^a` divides `rho_p`. Therefore `k_q(n)>=a+2` whenever that rank is present. Cross-rank contributions are consequently absorbed by the direct exponent as soon as they occur; (31) follows, including the cases `k_q(n)=0,1,2`. The permanent correction at 211 is a theorem once the already certified exact datum `lambda_211=2` is supplied. It does not extrapolate the absence of other exceptional primes.

## E6.11 — PASS

The complex multiplication argument is valid at every split good prime.

1. The explicit automorphism defines the required Gaussian action over the residue field. The annihilator is an ideal, and the additive map `O -> O Qbar` has exactly that kernel. Since the Gaussian integers are a PID, a generator `alpha_p` has norm equal to the orbit size. The entire orbit lies in `2E(F_p)`, giving `0<N(alpha_p)<=#E(F_p)/4<p`. This also proves that `alpha_p` is a unit at the chosen prime above `p`.

2. Both `alpha_p Q` and `rho_p Q` belong to the formal group and are nonidentity points. The formal linear coefficients are respectively `alpha_p` and `rho_p`; both are units. Integrality of the higher coefficients makes every higher term have strictly greater valuation. Commutativity therefore identifies the parameter valuation at `alpha_p Q` with `lambda_p`. The cited threshold in Streng VI.1.4 is satisfied: the split local field is unramified, `v(p)=1`, and a positive integral valuation exceeds `1/(p-1)` for `p>=5`.

3. The absolute-height calculation includes both normalization factors correctly. At the selected split place, `v(x(alpha_p Q))=-2 lambda_p`, while the global normalization is `1/[Q(i):Q]=1/2`. Its contribution is exactly `lambda_p log p`. Uniform bounded difference and `hat h_x(alpha Q)=N(alpha) kappa` then prove the claimed `O(p)` bound. Streng uses the conventional half-x-height canonical normalization; multiplying that normalization by two yields exactly the report's formula, with no extra factor in the degree law. The alternative pairing argument is also valid: conjugation forces the pairing of `Q` and `iQ` to vanish.

4. Zhao's unconditional statement before Theorem 3 supplies the bounded twisted prime sum for the fixed character `chi_{-4}`; no GRH-dependent sign theorem is needed. Ordinary Mertens and an absolutely convergent correction give (41). Legendre's formula has error `O(pi(m) log n)` uniformly for `2<=m<=n`. At the square-root and cube-root cutoffs, these errors are `o(n)`, while the two initial-valuation losses are `O(n)`. The resulting coefficients are exactly `5/12` for both `n log n` and `n log log n`. Equation (21) doubles them to `5/6` for `log log H_min`. The final epsilon statement has the correct fixed-epsilon quantifier.

## Sources and limits

Primary texts independently consulted:

- [Milne, Elliptic Curves](https://www.jmilne.org/math/Books/ectext6.pdf), IV.4.7 and IV.4.9: the canonical-height facts already used in the original E6 review.
- [Streng, Elliptic Divisibility Sequences with Complex Multiplication (2006)](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf), III.3.8, V.3, VI.1.4, and VI.3.1–3.2: integral formal groups, valuation thresholds, absolute-height normalization, and the endomorphism degree law.
- [Zhao, On the mean values of the error terms in Mertens' theorems (2025)](https://link.springer.com/content/pdf/10.1007/s40993-025-00640-y.pdf), sections 1.1–1.2, especially the unconditional `o(1)` statement before Theorem 3.

The reviewed claims remain written proofs. Reading the new Lean source confirms its stated auxiliary scope; this review did not compile it or formalize the elliptic, limiting, or analytic arguments. No numerical onset for the `5/6-epsilon` bound is supplied, no global uniqueness of the exceptional prime 211 follows, and no additional Brocard index is excluded.
