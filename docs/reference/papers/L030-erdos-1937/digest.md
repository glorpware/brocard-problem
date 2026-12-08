L030 | pp 1-15 of 15 | done

# On Diophantine equations of the form n! = x^p ± y^p and n! ± m! = x^p

## Results
[p. 1] For positive integers x, y, p, n, the equations considered are

(I) n! = x^p + y^p (p > 1).

(II) n! = x^p - y^p (p > 2).

The conjecture mentioned is that they have no solution except x = y = 1, n = 2 in (I). [note: the authors themselves give the noncoprime exception below.]

(Ia) n! = x^2 + y^2.

[p. 2] (Ia) is impossible for n >= 7 and n = 3, 4, 5, but 6! = 12^2 + 24^2. The investigation of (I), (II) is henceforth restricted to (x,y) = 1.

(IIa) n! = x^8 - y^8.

(IIb) n! = x^4 - y^4.

[p. 3] The other equation considered is

(III) n! ± m! = x^p (n > m > 1, p > 1).

[p. 7] For a as in §1 and real x > 0,

(IV) Ψ(x,a) <= A^(x/(a-1)).

(IVa) Ψ(x,4) = prod_(r>=1) prod_(q prime, q ≡ 1 (mod 4), q <= x^(1/r)) q <= 2^x.

(V) T(n,a) <= A^(n/(a-1)*(log(n/q_0)+1)).

[p. 8] For p an odd prime,

(Va) T(n,2p) <= (4*p^(p/(p-1)))^(n/(2p-1)*(log n-log 7+1)).

(Vb) T(n,8) <= 16^(n/7*(log n-log 17+1)).

[p. 10] **Satz 1 (Theorem 1).** Except for 2! = 2, no factorial is the sum or difference of the p-th powers of two coprime numbers if p >= 3 is not a power of 2.

**Korollar (Corollary).** The numbers n! ± 1 (n > 2) are not p-th powers. [note: p is subject to the hypothesis of Satz 1, not unrestricted.]

[p. 11] **Satz 2 (Theorem 2).** The difference of the eighth powers of two coprime integers is never a factorial. In particular, n! + 1 is never an eighth power. Consequently (II) is impossible for p = 2^α, α >= 3 (§ introduction, p. 2). The positive-integer convention of the introduction is retained.

**Hilfssatz (Lemma, §4).** The sum sum_(q^r<=n) χ(q^r)*log q/q^r is always negative for sufficiently large n, where χ is the nonprincipal character mod 4 and q^r runs over prime powers.

[p. 14] **Satz 3 (Theorem 3).** For sufficiently large n, n! cannot be represented as the difference of the fourth powers of two coprime integers.

[p. 15] **Satz 4 (Theorem 4).** The Diophantine equation n! ± m! = x^p with n > m > 1, p > 1 is impossible in large numbers, i.e. it has at most finitely many solutions.

## Notation
[p. 3] q (or p in the product defining A): prime; n, m positive integers. u(n,q): exponent of q in n!. a,b with (a,b) = 1 and 0 < b < a specify the progression ak+b. T(n,a,b): contribution of primes q ≡ b (mod a) to n!.

[p. 4] Ψ(x,a,b): product of primes in that progression, counted once for each r >= 1 with q^r <= x. T(n,a) = T(n,a,1), Ψ(x,a) = Ψ(x,a,1).

(2.a) P(m,a) = (prod_(p prime, p|a) p^floor((m-1)/(p-1)))*(a+1)*(2a+1)*...*((m-1)a+1)/m!, m any positive integer.

[p. 5] A = A(a) as in (4). v(m,q): exponent of q in (a+1)(2a+1)...((m-1)a+1); v_r(m,q) = v_r(m,q,a): number of solutions of q^r*x ≡ 1 (mod a) with 1 <= q^r*x <= (m-1)a+1, equivalently 0 < q^r*x <= ma.

[p. 6] Q(m,a) = prod_(r>=1) prod_(q prime, q ≡ 1 (mod a), m^(1/r)<q<(am+1)^(1/r)) q. ceil(t) is the smallest integer >= t (the paper uses braces).

[p. 7] q_0: least prime of the form ak+1. log is natural. In the paper, the prime number theorem (PNT) generally means the PNT for the corresponding arithmetic progression.

[p. 8] B_1, B_2: factors of n!, defined separately in §§2,3,5.

[p. 11] χ: nonprincipal character mod 4.

[p. 13] Θ(n) = sum_(q prime, q ≡ 3 (mod 4), q<=n) log q.

[p. 14] ϑ(n) = sum_(q prime, q<=n) log q.

## Proofs
[p. 1] **Introduction: (I), (II), (Ia).**

- For (I), it suffices to take p prime; for (II), p = 4 or p an odd prime <= absorb factors of the exponent into x and y.
- For n >= 7 there is a prime q of form 4k+3 between n/2 and n <= [3].
- [p. 2] q | n!, q^2 does not divide n!, so (Ia) is impossible <= prime 4k+3 dividing a sum of squares must divide both bases.
- For n = 3, 4, 5 use 3 | n! and 9 not dividing n!; n = 6 has 6! = 12^2 + 24^2.
- For the rest of (I), (II) assume (x,y) = 1. §2 treats odd prime exponents; §3 treats eighth powers; §5 treats fourth powers for sufficiently large n. §1 supplies an elementary estimate for the factorial prime factors in one progression (sharper than the earlier estimate [4]); §4 supplies the analytic input for §5.

[p. 3] **§1. Estimation of the contribution of certain prime factors to n!: identities (1), (2).**

(1) u(n,q) = floor(n/q)+floor(n/q^2)+floor(n/q^3)+... (Legendre).

(1.a) T(n,a,b) = prod_(q prime, q ≡ b (mod a)) q^u(n,q) = prod_(q prime, q ≡ b (mod a)) prod_(r>=1) q^floor(n/q^r).

- [p. 4] log T(n,a,b) = sum_(q prime, q ≡ b (mod a)) sum_(r>=1) floor(n/q^r)*log q = sum_(q prime, q ≡ b (mod a)) sum_(r>=1) sum_(s<=n/q^r) log q = sum_(s>=1) sum_(r>=1) sum_(q prime, q ≡ b (mod a), q<=(n/s)^(1/r)) log q <= (1.a), interchange of sums as in the Chebyshev-de Polignac identity [7]; only finitely many terms contribute (fn. 8).
- Define Ψ(x,a,b) = prod_(r>=1) prod_(q prime, q ≡ b (mod a), q<=x^(1/r)) q = prod_(q<=x) q * prod_(q<=sqrt(x)) q * prod_(q<=x^(1/3)) q * ... (q in the progression).

(2) T(n,a,b) = prod_(s>=1) Ψ(n/s,a,b) = Ψ(n,a,b)*Ψ(n/2,a,b)*Ψ(n/3,a,b)*... <= exponentiation.

[p. 4] **§1. Bound (3) and integrality of P(m,a).**

- From here take b = 1; consider P(m,a), (2.a), identical to P'_m(a,1) of [9].
- (ka+1)/(k+1) <= a for k = 1,2,...,m-1.

(3) P(m,a) <= prod_(p prime, p|a) p^((m-1)/(p-1))*a^(m-1) = A^(m-1) <= (2.a), preceding inequality, floor(t) <= t.

[p. 5]

(4) A = A(a) = a*prod_(p prime, p|a) p^(1/(p-1)).

(5) v(m,q) = v_1(m,q)+v_2(m,q)+v_3(m,q)+...

- For v_r the interval of possible x is 1 <= x <= floor(ma/q^r). It contains at least floor(m/q^r) complete residue systems mod a <= floor(ma/q^r) >= a*floor(m/q^r).
- For (q,a) = 1, q^r*x ≡ 1 (mod a) has one solution per residue system.

(6) v_r(m,q) >= floor(m/q^r) (r = 1,2,3,...).

- v(m,q) >= u(m,q) <= (1), (5), (6); hence primes coprime to a occur in the numerator of P(m,a) at least as often as in the denominator.
- For q|a: (q-1)*u(n,q) < (q-1)*(n/q+n/q^2+n/q^3+...) = n <= (1), geometric series.
- (q-1)*u(n,q) <= n-1; u(n,q) <= (n-1)/(q-1); u(n,q) <= floor((n-1)/(q-1)) <= integrality.
- Thus the numerator of P(m,a) also supplies the denominator's exponents at q|a (n = m in preceding bound), so P(m,a) is an integer.

[p. 5] **§1. Inequality (7), then (IV), (IVa).**

- Consider a prime q = ak+1 in one of the intervals m<q<ma+1, sqrt(m)<q<sqrt(ma+1), m^(1/3)<q<(ma+1)^(1/3), ... .
- [p. 6] The intervals may overlap but cannot contain the same such prime in two intervals: from m^(1/r)<q<(ma+1)^(1/(r+1)), q = q^(r+1)/q^r < (ma+1)/m <= a+1, contradicting q >= a+1.
- If m^(1/s)<q<(am+1)^(1/s), then v_s(m,q) = 1 and floor(m/q^s) = 0; v(m,q) > u(m,q) <= (1), (5), (6). Hence q | P(m,a).
- Q(m,a) | P(m,a) <= integrality, distinctness of the primes just considered.
- Q(m,a) <= A^(m-1) <= (3).
- Set m_0=m, m_1=ceil(m/a), m_2=ceil(m/a^2), ..., m_s=ceil(m/a^s)=1 (a^(s-1)<m<=a^s).
- a*m_(r+1)+1 >= a*m/a^(r+1)+1 = m/a^r+1 > m_r (r=0,1,...,s-1).

(7) prod_(r>=1) prod_(q<(am+1)^(1/r)) q <= Q(m,a)*Q(m_1,a)*...*Q(m_s,a) <= A^(m+m_1+...+m_s-s-1) (q prime ≡ 1 mod a) <= interval coverage and multiplication of bounds for Q.

- q<(am+1)^(1/r) <=> q^r<am+1 <=> q^r<=am <=> q<= (am)^(1/r); Ψ(am,a) is the product in (7). [note: the text says "right side" of (7), but this product is printed on the left.]
- [p. 7] m+m_1+...+m_s <= m+(m+a-1)/a+(m+a^2-1)/a^2+...+(m+a^s-1)/a^s = (m-1)*(1+1/a+...+1/a^s)+s+1 < (m-1)*a/(a-1)+s+1.
- Ψ(am,a) <= A^(a/(a-1)*(m-1)) <= (7), previous bound.
- For given real x>0 choose m by a*(m-1)<x<=am; Ψ(x,a) <= Ψ(am,a), giving (IV). [note: the displayed strict geometric-series bound is equality when m=1; the product there is trivial.]
- (IVa) <= (IV), A(4)=4*2=8.

[p. 7] **§1. Factorial estimate (V), special cases (Va), (Vb).**

- Ψ(x,a)=1 for x<q_0.
- T(n,a) = prod_(s<=n/q_0) Ψ(n/s,a) <= A^(n/(a-1)*sum_(s<=n/q_0) 1/s) <= (2), (IV).
- sum_(s<=x) 1/s <= log x+1 (fn. 10: induction for integer x, then noninteger x).

(V) T(n,a) <= A^(n/(a-1)*(log(n/q_0)+1)).

[note: the harmonic estimate used here requires x>=1 (it fails for 0<x<1/e); (V) is printed without this restriction.]

- [p. 8] For a=2p, p odd prime, A(2p)=2p*2*p^(1/(p-1))=4*p^(p/(p-1)), q_0>=2p+1>=7 <= (4).

(Va) T(n,2p) <= (4*p^(p/(p-1)))^(n/(2p-1)*(log n-log 7+1)).

- For a=8, A(8)=8*2=16, q_0=17 <= (4).

(Vb) T(n,8) <= 16^(n/7*(log n-log 17+1)).

[p. 8] **§2. Satz 1: odd prime p.**

(8) n! = x^p ± y^p, x>y>0 integers, (x,y)=1, p odd prime; exclude x=y=1 for the plus sign.

- Set B_1=x±y, B_2=(x^p±y^p)/(x±y)=x^(p-1) ∓ x^(p-2)*y + x^(p-3)*y^2 ∓ ... + y^(p-1).

(9) n! = B_1*B_2.

- B_2 has prime divisors only of the form kp+1, i.e. 2kp+1, except possibly p, which occurs only to the first power <= Euler [11].

(10) B_2 <= p*T(n,2p) <= (9), prime divisor property.

- [p. 9] For the plus sign (fn. 12), (x+y)^3 <= (x+y)^3+3*(x+y)*(x-y)^2 = 4*(x^3+y^3) <= 4*(x^p+y^p).
- For the minus sign (fn. 12), (x-y)^2 < x^2+xy+y^2 < x^(p-1)+x^(p-2)*y+...+y^(p-1). [note: the second strict inequality is equality for p=3 as printed.]

(11) B_1^2 <= 4*B_2 <= the two preceding inequalities.

- (n!)^2 = B_1^2*B_2^2 <= 4*B_2^3 <= 4*p^3*(4*p^(p/(p-1)))^(3*n/(2p-1)*(log n-log 7+1)) <= (Va), (9), (10), (11).
- e^n > n^(n-1)/(n-1)! + n^n/n! = 2*n^n/n! <= exponential series (fn. 13).
- (11.a) n! > 2*(n/e)^n = 2*e^(n*(log n-1)) <= previous inequality.

(12) (2/3)*n*(log n-1) < log p + (1/(2p-1))*(log 4+p/(p-1)*log p)*n*(log n-log 7+1) <= preceding upper and lower bounds.

- Necessarily n>=2p+1: otherwise no prime 2kp+1 divides n!, so B_2=1 or p <= (9), prime divisor property.
- Minus sign: B_2=x^(p-1)+x^(p-2)*y+x^(p-3)*y^2+...+y^(p-1)>p except x=y=1, not a solution of (II).
- Plus sign: B_2=1 means x^p+y^p=x+y, only the excluded x=y=1. B_2=p means x^p+y^p=p*(x+y).
- For B_2=p, x>=y implies y=1: otherwise x>=2,y>=2, x^(p-1)>p,y^(p-1)>p, hence x^p+y^p>p*(x+y).
- [p. 10] For x>=2, (x^p+1)/(x+1) >= x^(p-1)-x^(p-2)+1 = (x-1)*x^(p-2)+1 >= 2^(p-2)+1 >= p; equality throughout only for p=3,x=2.
- Thus B_2=p requires x=2,y=1,p=3, giving x^p+y^p=9, not a factorial. Hence n>=2p+1, n>=7, 3<=p<=(n-1)/2.
- Set c=n*(log n-log 7+1)>=n. The derivative of the RHS of (12) with respect to p (fn. 14) is 1/p - c*(2*p^2-1)/((p-1)^2*(2p-1)^2)*log p - c*(2*(log 4-1)*p-(2*log 4-1))/((p-1)*(2p-1)^2).
- Third term negative for p>=3; second term has magnitude > n/(2*(p-1)^2) > n/(2*p^2) >= n/(p*(n-1)) > 1/p for 3<=p<=(n-1)/2 <= log p>1, (2p-1)^2<2*(2*p^2-1), c>=n.
- RHS of (12) therefore monotonically decreases in p for n>=7, 3<=p<=(n-1)/2.
- (12.a) (2/3)*n*(log n-1) < log 3+(1/5)*(log 4+(3/2)*log 3)*n*(log n-log 7+1) <= (12), p=3 maximizes RHS.
- (12.a) false for n>=20, so (n!)^2>4*B_2^3 (as stated). For n<=19 a numerical check gives the same inequality <= fn. 15, (10); p<=(n-1)/2<=9, 2*7+1=15 not prime, so only p=3 and p=5 need checking (for p=7 there is no prime of the required form <=19).
- Contradiction to (11) and (9); no solution of (8).
- Satz 1 for any p>=3 not a power of 2 <= p has an odd prime divisor, absorb the complementary exponent factor into the coprime bases.
- Korollar <= take one base equal to 1 in Satz 1 (n>2).

[p. 10] **§3. Satz 2: p=8.**

- Assume (IIa) and (x,y)=1; set B_1=x^4-y^4, B_2=x^4+y^4.
- [p. 11] B_1<B_2.

(13) n! = B_1*B_2 < B_2^2 <= (IIa), B_1<B_2.

- B_2 has only primes 8k+1, except possibly the simple prime factor 2 <= [16].

(14) B_2 <= 2*T(n,8).

- n^n*e^(-n) < 2*16^(2*n/7*(log n-log 17+1)) <= (Vb), (13), (14), (11.a). [note: the text cites (12), not (14), here.]
- n*log n-n < log 2+(8/7)*n*log 2*(log n-log 17+1) <= logarithms.
- 0.208*n*log n+0.451*n < 0.694 <= numerical evaluation, constants as printed.
- Impossible already for n>=2; n=1 also plainly gives no solution of (IIa); hence Satz 2. [note: the use of (Vb) for small n is subject to the restriction on (V) noted above; no separate small-n calculation is printed except n=1.]
- (II) impossible for p=2^α, α>=3 <= absorb the factor 2^(α-3) into the coprime bases (p. 2); n!+1 not an eighth power <= y=1.

[p. 11] **§4. Hilfssatz: characters.**

- The prime classes 4k+1 and 4k+3 are asymptotically equidistributed, so the preceding method is insufficient for p=4.
- [p. 12] Formal Dirichlet series identity [17]:

(15) sum_(n>=1) χ(n)*log n/n = (sum_(q prime,r>=1) χ(q^r)*log q/q^r)*(sum_(n>=1) χ(n)/n).

- First and third series converge by alternating signs and decreasing absolute values (nonzero terms, eventually for the first); middle series converges by PNT for 4k+1 and 4k+3; conversely the paper says this convergence implies the PNT.
- (15) holds for the sums <= classical theorem [18]: if two Dirichlet series converge and their formal Dirichlet product also converges, its sum is the product of their sums.
- sum_(n>=1) χ(n)/n (=π/4)>0.
- sum_(n>=1) χ(n)*log n/n = -(log 3/3-log 5/5)-(log 7/7-log 9/9)-... <0.
- Hence sum_(q prime,r>=1) χ(q^r)*log q/q^r<0 <= (15), preceding signs.
- Its partial sums sum_(q^r<=n) χ(q^r)*log q/q^r are negative for sufficiently large n <= convergence to a negative sum; Hilfssatz.

[p. 12] **§5. Satz 3: p=4.**

- Assume (IIb) with coprime bases. Set B_1=x^2-y^2, B_2=x^2+y^2. B_1<B_2, B_1*B_2=n!.
- B_2 only has prime divisors 4k+1 apart from possibly a simple factor 2.
- [p. 13] B_2<=2*T(n,4,1), B_1>=2^(u(n,2)-1)*T(n,4,3) <= (1.a), prime divisor property.
- 2^u(n,2)*T(n,4,3)<4*T(n,4,1) <= B_1<B_2.
- (15.a) u(n,2)*log 2 + sum_(q prime, q ≡ 3 (mod 4), q^r<=n) floor(n/q^r)*log q < log 4 + sum_(q prime, q ≡ 1 (mod 4), q^r<=n) floor(n/q^r)*log q <= logarithms, (1).
- u(n,2)=sum_(r>=1) floor(n/2^r)=sum_(r<=log n/log 2) floor(n/2^r)>=sum_(r<=log n/log 2) n/2^r-floor(log n/log 2)=n-n/2^floor(log n/log 2)-floor(log n/log 2)>=n-1-log n/log 2.
- (15.b) n*log 2-log(8n) < sum_(q prime, q ≡ 1 (mod 4), q^r<=n) (n/q^r)*log q - sum_(q prime, q ≡ 3 (mod 4), q^r<=n) (n/q^r-1)*log q = n*sum_(q prime, q^r<=n) χ(q^r)*log q/q^r + sum_(q prime, q ≡ 3 (mod 4), q^r<=n) log q <= (15.a), preceding bound, floor(t)>=t-1 and floor(t)<=t.
- [note: (15.b) retains the printed equality, although the preceding sums are classified by q mod 4 and χ(q^r) is positive for even r when q ≡ 3 mod 4; the equality is not literal.]
- First sum in last expression of (15.b) negative for sufficiently large n <= Hilfssatz.
- Θ(n)~n/2 <= Hadamard form of PNT for 4k+3 (fn. 19); thus Θ(n)+Θ(sqrt(n))+Θ(n^(1/3))+...~n/2.
- Second sum in (15.b) is asymptotic to n/2 <= previous formula.
- Contradiction for sufficiently large n (log 2>1/2); hence Satz 3 (p. 14). No explicit threshold is supplied.

[p. 14] **§6. Satz 4: (III).**

- Assume (III), n>m>1,p>1.
- Necessarily n<=2m: by Bertrand's postulate a prime q lies in the interval (ceil(m/2),m), and q occurs in m! to the first power. If n>2m>=2q then q^2 | n!, so q | n!±m! but q^2 does not divide it, incompatible with x^p, p>1. [note: the interval notation is as printed; the prime condition actually used is m/2<q<=m.]
- Infinitely many solutions of (III) would give arbitrarily large m <= n<=2m.
- For sufficiently large m there is a prime q with m/2<q<=m/2+m/(12*log m) <= sharper PNT, fn. 20.
- Indeed ϑ(n)=n+O(n/log^2 n); hence ϑ(m/2+m/(12*log m))-ϑ(m/2)=m/(12*log m)+O(m/log^2 m)>0 for sufficiently large m.

(16) n <= m+m/(6*log m) <= same valuation argument as for n<=2m, using this q.

(17) m!*(n!/m! ± 1)=x^p <= (III).

- Every prime q with m/2<q<=m occurs in m! exactly once; thus n!/m!±1 contains all such primes as factors <= (17), p>1.
- [p. 15] prod_(q prime, m/2<q<=m) q = e^(m/2+o(m)) <= PNT (fn. 21).
- The product is >2^(m/2)+1 for sufficiently large m.

(18) n!/m! > 2^(m/2) <= (17), divisibility by the product.

- n<=m+m/(6*log m)<2m <= (16).
- n!/m! = n*(n-1)*...*(m+1) < n^(n-m) < (2m)^(m/(6*log m)) = 2^(m/(6*log m))*e^(m/6). [note: the first strict inequality is equality if n=m+1; retained as printed.]
- Contradicts (18) for sufficiently large m; hence Satz 4.

## Computations
[p. 10] For §2 the paper states that the numerical verification of (n!)^2>4*B_2^3 for n<=19 uses (10). The necessary range is 7<=n<=19, p<=9; p=7 is excluded because 2*7+1=15 is not prime and the next prime candidate of form 2kp+1 exceeds 19. Only p=3,5 need verification. Individual computations and runtime are not printed.

[p. 11] For §3 the logarithmic inequality is evaluated as 0.208*n*log n+0.451*n<0.694, impossible for n>=2; n=1 dismissed separately. No search runtime is given.

[p. 15] The known solutions of (III) listed are 2!+2!=2^2; 3!+2!=2^3; 5!+4!=12^2; 3!-2!=2^2. [note: the first has n=m, outside the stated n>m>1 range.] No search range, algorithm or runtime is specified for this list.

## Remarks
[p. 1] The general conjecture for (I), (II) is not proved in the absence of the coprimality assumption. The paper's introduction itself gives the exception to the unrestricted sum-of-squares claim on p. 2.

[p. 2] The elementary estimate (V) is sharper than the earlier estimate [4]; the PNT for arithmetic progressions would give sharper bounds but determining an explicit numerical domain of validity takes long computations [6].

[p. 3] The case p=4 of (II) is addressed only for sufficiently large n, because the required information on the distribution of primes 4k+1 versus 4k+3 is analytic. No explicit cutoff is computed.

[p. 15] The authors conjecture that their listed solutions of (III) are the only ones. After completing the paper, Erdős found an elementary arithmetic proof of Satz 4, described as non-simple and longer than the analytic proof; it is not supplied in this paper.

## Cites
[p. 2] [3] Breusch 1932, Math. Zeitschrift 34, 505-526; Erdős 1935, Math. Zeitschrift 39, 473-491: Bertrand-type theorem for primes 4k+3 in the required interval.
[p. 2] [4] Erdős 1935, p. 485, formula (12): earlier estimate and method for primes in an arithmetic progression; see also Ricci 1933, Bollettino dell'Unione Matematica Italiana 12, 304-309.
[p. 2] [6] Breusch 1932: example of computation of the domain of validity of PNT estimates.
[p. 3] [7] Landau 1909, Handbuch der Lehre von der Verteilung der Primzahlen, I, p. 87: Chebyshev-de Polignac identity.
[p. 4] [9] Erdős 1935: P(m,a) is his P'_m(a,1).
[p. 8] [11] Euler 1747, Commentationes Arithmeticae Collectae (1849), I, p. 50; II, p. 523; also Wertheim 1902, Anfangsgründe der Zahlenlehre, p. 298: prime divisor property of B_2 for odd p.
[p. 11] [16] Euler 1747, as in [11]: prime divisor property for x^4+y^4.
[p. 12] [17] Landau 1909, I, p. 447: formal character identity (15).
[p. 12] [18] Landau 1909, II, p. 765: convergent Dirichlet product theorem.
[p. 13] [19] Hadamard form of PNT for primes 3 mod 4: Θ(n)~n/2.
[p. 14] [20] Sharper ordinary PNT: ϑ(n)=n+O(n/log^2 n), yielding the short interval prime.
[p. 15] [21] Ordinary PNT: product of primes between m/2 and m equals e^(m/2+o(m)).
