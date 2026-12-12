# Elementary descent through the third square test

**Precise link.** These seven proofs connect the [order tests](B-order-ranks.md) and [size thresholds](B-order-descent.md) to elementary arithmetic. They work for general positive integers $F$, including $F=n!$. All variables in the statements are natural numbers. A square modulo a prime may be zero. A full block at $p$ means $p^{v_p(F)}$. The projected tests check the odd primes dividing $F$ and retain the factor of 2 in a squarefree divisor when needed.

For $F=7!$ the only surviving divisor in the third test is $14$. At $F=9408=97^2-1$ the third test retains none and the size bound is an equality. Both controls have Lean proofs in the last file. The formal results do not verify the software for solving the associated binary systems or assert full rank for all large factorials.

### B5.24 Selecting odd blocks without a unit calculation

**Plain statement:** Write a positive integer F as D s² with D squarefree. For a prime p, let e be its exponent in F. Then e is odd or −F/p^e is a nonsquare modulo p exactly when p divides D or −D is a nonsquare modulo p.

**Proof idea:** Multiplying an integer by a nonzero square adds an even amount to the prime exponent. After removing the whole prime power, the remaining factor changes by a nonzero square modulo the prime. The test therefore gives the same answer for F and D. The exponent in D is 1 at a prime divisor and 0 elsewhere.

Lean: [`Brocard.Descent.firstRow_iff_of_squarefree`](../lean/Brocard/Modular/FirstRowSquareClass.lean).

### B5.25 Divisibility and the exact bound at every depth

**Plain statement:** Let f(x) = 4x(x+1) and let W′ be the product of the full odd prime powers selected in B5.24 for F. If F > 0 comes from applying f to a exactly j times and a+1 is a square, then W′ divides a. Applying f to W′ the same number of times gives a lower bound for F, with equality exactly when a = W′.

**Proof idea:** Each step has f(x)+1=(2x+1)², so each input has a square successor. The quotient f(x)/x=4(x+1) is a square, hence B5.24 preserves the selection at each step. A selected odd prime cannot divide x+1, since x ≡ −1 would make its exponent zero and −x a square. Thus its entire exponent survives down to a. Multiply the coprime blocks and use strict monotonicity of f.

Lean: [`Brocard.Descent.firstModulus_dvd_and_bound`](../lean/Brocard/Modular/FirstModulusLadder.lean).

### B5.26 The sharp two-step threshold

**Plain statement:** Suppose F > 0, m² = F+1, m+1 = 2t² and t+1 = 2z². Then 2W′ divides t−1 and F ≥ 16W′(W′+1)(2W′+1)², where W′ is the modulus of B5.25. Equality holds exactly when t = 2W′+1.

**Proof idea:** Put a=z²−1, so t=2a+1 and t²−1=f(a). Then F=f(f(a)), and B5.25 gives W′ dividing a and F ≥ f(f(W′)). Expand the polynomial and use the equality case of B5.25. The helper square_upper_bound also checks the one-step threshold 4W′(W′+1). The helper double_square_boundary checks m=97, t=7, z=2 and W′=3.

Lean: [`Brocard.Descent.double_square_bound`](../lean/Brocard/Modular/DoubleSquareBound.lean).

### B5.27 The exact projected residue test

**Plain statement:** Let F = D s² be positive and divisible by 4, with D squarefree and F < 4W′(W′+1). For each divisor d > 1 of D passing the projected square tests, take the least Chinese remainder a modulo W′, using −1 at primes dividing d or where d is a nonsquare, and 0 elsewhere. Then F+1 is a square exactly when some such d gives F = 4a(a+1).

**Proof idea:** Write m²=F+1 and m=2a+1. Split a=cx² and a+1=dy² with cd=D by coprimality and prime-exponent parity. At odd p dividing d require −c square, and at p dividing c require d square. At any other odd p dividing F outside W′ also require d square. Indeed, p dividing a forces d square, whereas p dividing a+1 but avoiding d makes the test of B5.24 equivalent to d being nonsquare. This assigns every full block in W′ to its prescribed neighbor. The size inequality gives a<W′ and excludes d=1 by B5.25. The Chinese remainder theorem now fixes a, and the final equality gives the converse by squaring 2a+1.

Lean: [`Brocard.Descent.square_iff_projected_crt`](../lean/Brocard/Modular/LowerFactorCRT.lean).

### B5.28 Recovering the upper square root

**Plain statement:** Suppose F > 0, m² = F+1, m+1 = 2t² and 2(t+1) = d y². Use residues −1 and 1 for t on the full blocks in W′, with −1 selected by the test on d in B5.27. Add residue 0 modulo p^(e/2) for each other odd prime divisor p of F with exponent e where d is a nonsquare. If the combined modulus M satisfies F ≤ M⁴, then t is the least nonnegative Chinese remainder.

**Proof idea:** Use F=2(t−1)·2(t+1)·t². At a prime in W′, B5.24 rules out p dividing t, and the argument of B5.27 with gap 4 gives the full sign residue. At any other odd prime dividing F where d is nonsquare, neither neighbor is possible, so e=2vₚ(t). The bound t⁴<F follows from F=4t²(t²−1)>0. Thus t<M and the Chinese remainder theorem fixes t.

Lean: [`Brocard.Descent.upper_root_eq_crt`](../lean/Brocard/Modular/UpperRootCRT.lean).

### B5.29 A direct local proof of the third-level tests

**Plain statement:** Suppose F = a b k² > 0, a = c x², b = d y² and b = a+r². Assume each odd prime p dividing F avoids r and, if it divides k, satisfies b ≡ 2 modulo p. Then −c is square at p dividing d, and d is square at p dividing c or at an unselected p where 2 is square.

**Proof idea:** At a prime dividing d, reduction gives −cx² ≡ r², so −c is square. A prime dividing c forces d square in the same way. Outside W′, if d were nonsquare, the valuation argument of B5.28 would force p to divide k. Then dy² ≡ 2, which is impossible when 2 is square. For F=Ds² with D squarefree, thirdPrime_iff_eight_dvd identifies the last set of odd primes away from D by the condition 8 dividing p−(D/p), using the Legendre symbol.

Lean: [`Brocard.Descent.square_gap_third_rows`](../lean/Brocard/Modular/ThirdPowerRows.lean).

### B5.30 A sharp exclusion using the third-level tests

**Plain statement:** Let F = D s² be positive and divisible by 4, with D squarefree. Test the divisors d > 1 of D, also allowing a factor 2 when D ≡ 3 modulo 4, against B5.29 with c = D/d if d divides D and c = 4D/d otherwise. If none pass and F < 16W′(W′+1)(2W′+1)², then F+1 is not a square.

**Proof idea:** Writing F=4u(u+1), a nonsquare u+1 gives the split of B5.27 with d>1 and the test of B5.29 with gap 1. Otherwise write u+1=t² and apply B5.29 to 2(t−1), 2(t+1) and k=t, since any odd prime of t sees 2 in the upper neighbor. For odd t, split the coprime integers (t−1)/2 and (t+1)/2. Here d=1 forces t+1=2z² and contradicts B5.26. For even t, split the coprime neighbors t−1 and t+1. Since t²−1 is 3 modulo 4, its squarefree part D is too. Doubling both squarefree factors gives cd=4D and an even d>1. Each case produces a surviving divisor.

Lean: [`Brocard.Descent.third_rows_exclude`](../lean/Brocard/Modular/ThirdRowObstruction.lean).
