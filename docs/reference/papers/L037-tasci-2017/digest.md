L037 | pp 1-4 of 4 | done

# Pell and Pell-Lucas Numbers Associated with Brocard-Ramanujan Equation

## Results

[p. 2] **Theorem 2.1 (Primitive Divisor Theorem [2]).** Suppose α and β are real numbers, α+β and αβ are nonzero coprime integers, and αβ^(-1) is not a root of unity. If n != 1,2,6, then u_n has a primitive divisor except when n=12, α+β=1 and αβ=-1.

**Lemma 2.2.** For every m>=1,

(2.a) P_(m-1) P_(m+1) = P_m^2-1 if m odd; P_m^2+1 if m even.

[p. 3] **Lemma 2.3.** For every m>=1,

(i) Q_m^2-1 = 8P_(m-1) P_(m+1)+3 if m odd; P_(3m)/P_m if m even.

(ii) Q_m^2+1 = P_(3m)/P_m if m odd; 8P_(m-1) P_(m+1)-3 if m even.

**Theorem 3.1.** The equation

(3.1) P_(n_1) P_(n_2) ... P_(n_k)+1=P_m^2

in positive integers k,m and 3<=n_1<n_2<...<n_k has an infinite family of solutions given by

(3.a) P_(m-1) P_(m+1)+1=P_m^2.

[note: the statement gives no parity restriction. Lemma 2.2 makes (3.a) valid for odd m, whereas the proof ends with m>=14 without restricting parity.]

[p. 4] **Theorem 3.2.** The equation

(3.3) Q_(n_1) Q_(n_2) ... Q_(n_k)+1=Q_m^2

in positive integer k, even integer m and nonnegative integers n_1<n_2<...<n_k (n_i!=1) has no solution.

**Theorem 3.3.** The equation

(3.6) P_(n_1) P_(n_2) ... P_(n_k)+1=Q_m^2

in positive integer k, even integer m and nonnegative integers n_1<n_2<...<n_k (n_i!=1) has no solution.

## Notation

[p. 1]

- Original Brocard–Ramanujan equation: n!+1=m^2.
- F_n: Fibonacci sequence, F_0=0, F_1=1, F_n=F_(n-1)+F_(n-2) for n>=2. Earlier variant F_n F_(n+1) ... F_(n+k-1)+1=F_m^2 [5].
- P_n: Pell sequence for n>=0; P_0=0, P_1=1, P_n=2P_(n-1)+P_(n-2) for n>=2.
- Q_n: Pell–Lucas sequence for n>=0, same recurrence, Q_0=Q_1=2.
- k: number of factors, m: index of the squared term, n_i: ordered factor indices.

[p. 2]

- α,β algebraic numbers with α+β and αβ nonzero coprime integers and αβ^(-1) not a root of unity.
- (2.b) u_0=0, u_1=1, u_n=(α+β)u_(n-1)-(αβ)u_(n-2) for n>=2.
- (2.c) u_n=(α^n-β^n)/(α-β), n>=0 (Binet).
- α=1+sqrt(2), β=1-sqrt(2) gives u_n=P_n.
- Primitive divisor of u_n: prime p with p | u_n but p not dividing u_1 u_2 ... u_(n-1).

## Proofs

[p. 2] **Theorem 2.1.**

- Primitive Divisor Theorem cited from Carmichael [2]; no proof supplied. For the Pell sequence α+β=2, αβ=-1, so the exceptional pair of parameter values at n=12 does not occur.

[p. 2–3] **Lemma 2.2.**

- α+β=2, αβ=-1, α^2+β^2=6, (α-β)^2=8 <= Pell roots.
- P_(m-1) P_(m+1) = ((α^(m-1)-β^(m-1))(α^(m+1)-β^(m+1)))/(α-β)^2 <= (2.c).
- (2.d) P_(m-1) P_(m+1) = (α^(2m)+β^(2m)-(αβ)^(m-1)(α^2+β^2))/(α-β)^2 = (α^(2m)+β^(2m)-6(αβ)^(m-1))/(α-β)^2 = (α^(2m)+β^(2m)+6(αβ)^m)/(α-β)^2 <= expansion and αβ=-1.
- m even: (αβ)^m=1, hence numerator in (2.d) = α^(2m)+β^(2m)-2(αβ)^m+8 = α^(2m)+β^(2m)-2(αβ)^m+(α-β)^2.
- P_(m-1) P_(m+1)=P_m^2+1 <= (2.c), preceding numerator.
- m odd: (αβ)^m=-1, hence numerator in (2.d) = α^(2m)+β^(2m)-2(αβ)^m-8 = α^(2m)+β^(2m)-2(αβ)^m-(α-β)^2.
- P_(m-1) P_(m+1)=P_m^2-1 <= (2.c), preceding numerator.

[p. 3] **Lemma 2.3.**

- Both cases of (i) and (ii) follow from Binet's formula, according to the paper. [omitted: Binet verification not displayed in source, p. 3.]

[p. 3] **Theorem 3.1.**

- (3.b) P_(n_1) ... P_(n_k)=P_(m-1) P_(m+1) <= (3.1), Lemma 2.2. [note: this substitution requires odd m; no parity assumption made in the proof.]
- Suppose m>=14. Then 13<=m-1<=m+1, so P_(m+1) has a primitive divisor <= Theorem 2.1.
- n_k=m+1 <= primitive-divisor argument.
- Cancel P_(m+1) in (3.b):

(3.2) P_(n_1) ... P_(n_(k-1))=P_(m-1).

- k>=2 <= P_(m-1)>1.
- n_(k-1)=m-1 <= same primitive-divisor argument applied to (3.2).
- k=2 <= cancellation, no more terms since all n_i>=3.
- Infinite family (3.a), m>=14, as concluded in source. [note: the stated range includes even m, for which (3.a) conflicts with Lemma 2.2. The theorem claims an infinite family, not a classification of all solutions.]

[p. 4] **Theorem 3.2.**

- (3.c) P_n Q_n=P_(2n) (identity invoked without proof).
- For even m, substitute Lemma 2.3(i) and (3.c) in (3.3):

(3.4) (P_(2n_1)/P_(n_1)) ... (P_(2n_k)/P_(n_k))=P_(3m)/P_m.

- [note: (3.4) divides by P_m and P_(n_i); the hypotheses allow n_i=0, and the theorem does not explicitly exclude m=0. P_0=0. The source does not treat the zero indices separately.]
- Suppose m>=14. Then P_(3m) has a primitive divisor <= Theorem 2.1.
- 2n_k=3m, i.e. n_k=3m/2>m <= primitive-divisor argument.
- Case k=1: P_m=P_(n_1) <= (3.4), cancellation of P_(3m)=P_(2n_1). Then m=n_1 contradicts n_k>m.
- Case k=2:

(3.d) (P_(2n_1)/P_(n_1)) P_m=P_(n_2) <= (3.4), cancellation of P_(3m)=P_(2n_2).

- P_(n_2) has a primitive divisor since n_2>m>=14.
- n_2=2n_1 <= primitive-divisor argument on (3.d); then m=n_1 <= cancellation. Contradicts n_2=3m/2.
- Case k>=3: n_(k-1)<m; otherwise Q_(n_(k-1)) Q_(n_k)>Q_m^2, a contradiction to (3.3).
- Cancel P_(3m)=P_(2n_k) in (3.4), obtaining the equation printed in the paper:

(3.5) (P_(2n_1)/P_(n_1)) ... (P_(2n_(k-2))/P_(n_(k-2))) P_m=P_(n_(k-1)).

- [note: the right-hand index n_(k-1) in (3.5) is as printed. Direct cancellation of the last numerator in (3.4) gives a right-hand term P_(n_k) if all first k-1 quotients are retained, not the displayed (3.5). No intermediate step justifying (3.5) is supplied.]
- (3.5) impossible <= m>=14 implies a primitive divisor of P_m on the left, absent on the right since n_(k-1)<m.
- [note: proof stops here; no treatment of even m<14 is given.]

[p. 4] **Theorem 3.3.**

- Suppose m>3. By Lemma 2.3(i) (m even), (3.6) becomes

(3.7) P_(n_1) P_(n_2) ... P_(n_k) P_m=P_(3m).

- P_(3m) has a primitive divisor <= Theorem 2.1; hence n_k=3m by primitive-divisor argument.
- (3.e) P_(n_1) ... P_(n_(k-1)) P_m=1 <= cancel P_(3m) in (3.7).
- Contradiction: 1=P_(n_1) ... P_(n_(k-1)) P_m>P_m>P_3=5. [note: strict >P_m fails for k=1, when the product before P_m is empty; retained as printed.]
- Therefore m<3, i.e. m=0 or 2 (as stated; m even).
- No solution for m=0 or 2 by direct check, asserted in source. [omitted: details of small-case check not displayed, p. 4.]

## Computations

[p. 4] Theorem 3.3 states that m=0 and 2 can be checked directly and have no solutions; neither enumeration nor method is given. No computational experiment, code, runtime or numerical table is reported.

## Remarks

[p. 3–4] No explicit open question or suggested improvement is stated. The notes in Proofs flag the source's parity omission, division by zero for allowed indices, unjustified (3.5), missing small-m cases and strict-inequality issue; none is silently repaired.

## Cites

[p. 4]

- [2] Carmichael 1913: Primitive Divisor Theorem for real Lucas parameters; used in Theorems 3.1–3.3.

[Other references in the introduction concern background and related variants, not the proofs.]
