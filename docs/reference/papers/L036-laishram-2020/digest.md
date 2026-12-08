L036 | pp 1-12 of 12 | done

# On members of Lucas sequences which are products of factorials

## Results
[p. 1]

Let r,s be coprime nonzero integers, r^2+4s != 0; α,β the roots of x^2-rx-s=0, with α/β not a root of 1.

[p. 2]

(1.a) U_n=(α^n-β^n)/(α-β), V_n=α^n+β^n (n>=0); U_0=0, U_1=1, V_0=2, V_1=r; U_(n+2)=r*U_(n+1)+s*U_n, V_(n+2)=r*V_(n+1)+s*V_n (n>=0).

(1.b) PF={±prod_(j=1..k) m_j! : 1<m_1<=...<=m_k, k>=1}; an empty product is 1.

(1) prod_(i=1..t) U_(n_i) ∈ PF.

- For fixed integer t>=1, (1) has finitely many positive integer solutions n_1<=...<=n_t, all effectively computable [2].
- For (r,s)=(1,1), U_n=F_n; the largest solution with 1<=n_1<...<n_t is F_1 F_2 F_3 F_4 F_5 F_6 F_8 F_10 F_12=11! [3].

**Theorem 1.** Equation (1) with t=1 implies n_1<=3*10^5. When α,β are real, n_1<=210. Further, if s=±1, n_1<=150. The same results hold if U_(n_1) is replaced by V_(n_1) in (1) with t=1.

## Notation
[p. 2]

- ω(n): number of distinct prime factors; P(n): largest prime factor; μ(n): Möbius function; φ(n): Euler function (also written ϕ(n)); p_k: k-th prime.
- Δ=r^2+4s (p. 3). Primitive prime divisor p of U_n: p | U_n, p does not divide Δ or any U_m with 1<=m<=n-1.
- α_p=v_p(U_n), with p^(α_p) || U_n; u_n also denotes U_n (pp. 3-6).
- Φ_n(α,β)=prod_(1<=k<=n, gcd(k,n)=1) (α-exp(2πik/n)*β): homogeneous n-th cyclotomic polynomial specialized at (α,β) (p. 4); M_n defined in (3).
- σ_p(k): sum of the base-p digits of k (p. 6).
- π(x;n,a): number of primes p<=x with p ≡ a (mod n); π_1(x)=π(x;n,1), π_(-1)(x)=π(x;n,-1) (p. 7).

## Proofs
[p. 3]

**Theorem 1 (U_n): lower bound for |α| and the primitive part.**

- WLOG |α|>=|β|, n>=150, U_n=±m_1!...m_k!, k>=1, 1<m_1<=...<=m_k.
- Primitive p ≡ ±1 (mod n) exists for n>30 <= [1]; p | m_k! => m_k>=rn-1, where r=1 for even n, r=2 for odd n. [note: r is reused here, independently of the Lucas parameter.]
- m!>=sqrt(2π)*(m/e)^m>2(m/e)^m <= Stirling.

(2.a) 2|α|^n>=|(α^n-β^n)/(α-β)|=|U_n|>=m_k!>=(n-1)!>=2((rn-1)/e)^(rn-1).
[note: the last inequality as printed is not valid for r=2; the preceding m_k>=rn-1 is the relevant bound.]

- log|α|>=(r-1/n)(log(rn-1)-1) <= (2.a).
- This equals (r-1/4)log n+(1/4-1/n)log n+(r-1/n)log(r-1/n)-(r-1/n).
- This is >=(r-1/4)log n+(1/4-1/100)log 100+(r-1/100)log(r-1/100)-(r-1/100) <= n>=150>100.

(2) log|α|>(3/4)log n if n even; log|α|>(7/4)log n if n odd.

- In particular log|α|>(3/4)log n for all n under consideration.
- Primitive part = prod_(p^(α_p)||u_n, p primitive) p^(α_p)=Φ_n(α,β)/δ <= [1, Theorem 2.4].

[p. 4]

- δ ∈ {2,3,P(n)}; all primitive p are ≡ ±1 (mod n), hence

(3) M_n:=prod_(p^(α_p)||u_n, p≡±1 (mod n)) p^(α_p)>=prod_(p^(α_p)||u_n, p primitive) p^(α_p)>=|Φ_n(α,β)|/n.

(4) Φ_n(α,β)=prod_(m|n) (α^(n/m)-β^(n/m))^μ(m).
(4.a) |α^m-β^m|<=2|α|^m.

- For real α,β:

(5) |α^m-β^m|>=|α|^(m-1).

(6) log|Φ_n(α,β)|>=φ(n)log|α|-2^(ω(n)-1)(log 2+log|α|) <= (4), (4.a), (5), sum_(m|n) μ(m)*n/m=φ(n).

- For s=±1, β=±α^(-1), |α|>=(1+sqrt(5))/2.
- Φ_n(α,β)>=|α|^φ(n) prod_(d>=1) (1-1/α^(2d))/(1+1/α^(2d))>|α|^φ(n)*0.278293 <= (4).

(7) log|Φ_n(α,β)|>=φ(n)log|α|-1.28.

- For complex conjugate α,β and m>=3, Baker-type two-logarithm estimates [7, Lemma 5(ii), Theorem 2(ii)]:

(8) log|α^m-β^m|>=m log|α|-(m/gcd(m,2)+(log 2)/4+0.02)log|α|.

[p. 5]

(9) log|α^m-β^m|>=m log|α|-73 log|α|*(log(m/gcd(m,2)))^2.

- For m∈{1,2}, |α^m-β^m|>=(m-1)log|α|. [note: the source has no logarithm on the left.]
- (8) is better for m<=5358 [7].
- Apply (9) in (4), as in [7, p. 416] between displays (9) and (10):

(10) log|Φ_n(α,β)|>=(φ(n)-1)log|α|-2^(ω(n)-1)log 2-73 log|α|*f(n),
(11) f(n)<=sum_(m|n, μ(m)=1) (log(n/m))^2.

- f(n)<=2^(ω(n)-1)(log n)^2 <= (11).

(12) log|Φ_n(α,β)|>=(φ(n)-1)log|α|-2^(ω(n)-1)(log 2+73 log|α|*(log n)^2) <= (10), (11).

(13) log M_n>=(φ(n)-1)log|α|-log n-2^(ω(n)-1)(log 2+73 log|α|*(log n)^2) <= (3), (6), (12).

**Theorem 1 (continued): upper bound for M_n.**

- Bound log M_n via the sum

(14) sum_(m_i>=n-1) m_i*(log m_i-1).

- m!>=sqrt(2πm)*(m/e)^m>2(m/e)^m.
- 2|α|^n>=|u_n|>=prod_i m_i!>=prod_(m_i>=n-1) 2(m_i/e)^m_i. At least one m_i>=n-1.

(15) n log|α|>=sum_(m_i>=n-1) m_i*(log m_i-1) <= logarithms.

[p. 6]

- For p≡±1 (mod n), α_p=v_p(M_n)<=v_p(u_n)=v_p(prod_i m_i!)<=sum_(m_i>=n-1) (m_i-1)/(p-1) <= p>=n-1 and v_p(k!)=(k-σ_p(k))/(p-1)<=(k-1)/(p-1).

(16) log M_n<=sum_(p≡±1 (mod n)) α_p log p<=sum_(m_i>=n-1) (m_i-1) sum_(p<=m_i, p≡±1 (mod n)) (log p)/(p-1).

- Split the inner sum at 3n (variation of [4]); p<3n => log p<log(3n).
- sum_(p<3n, p≡±1 (mod n)) (log p)/(p-1) <=
  - even n: (1/(n-2)+1/n+1/(2n-2)+1/(2n)+1/(3n-2))*log(3n)<=10.1 log(3n)/(3n);
  - odd n: (1/(2n-2)+1/(2n))*log(3n)<=3.1 log(3n)/(3n).
  - Both <= their stated bounds since n>=150.
- sum_(p>3n, p≡±1 (mod n)) (log p)/(p-1)<=sum_(p>3n, p≡±1 (mod n)) (log p)/p+sum_(t>=3n+1) (log(t-1)/(t-1)-log t/t)<=sum_(p>3n, p≡±1 (mod n)) (log p)/p+log(3n)/(3n).
- Even n: φ(n)<=n/2 => 11.1 log(3n)/(3n)<=11.1 log(3n)/(6φ(n)); odd n: 4.1 log(3n)/(3n)<=11.1 log(3n)/(6φ(n)).

(17) sum_(p<=m, p≡±1 (mod n)) (log p)/(p-1)<=sum_(3n<p<=m_i, p≡±1 (mod n)) (log p)/p+11.1 log(3n)/(6φ(n)).
[note: the source uses m on the left and m_i on the right.]

[p. 7]

(18) π(x;n,a)<=2x/(φ(n)log(x/n)) for a=±1, x>n.

- Abel summation gives, for the sum over 3n<p<=m_i, p≡±1 (mod n),

  sum (log p)/p <= (π_1(m_i)+π_(-1)(m_i))*log(m_i)/m_i-(π_1(3n)+π_(-1)(3n))*log(3n)/(3n)-int_(3n)^(m_1) (π_1(t)+π_(-1)(t))*(1-log t)/t^2 dt.
  [note: integral upper limit m_1 in this display; subsequent displays use m_i.]

- Apply (18), omit negative boundary term => <=4/φ(n)*[log(m_i)/log(m_i/n)+int_(3n)^(m_i) (log(t/n)+log n-1)/(t log(t/n)) dt]
  =4/φ(n)*[log(m_i)/log(m_i/n)+int_(3n)^(m_i) (1/t+(log n-1)/(t log(t/n))) dt]
  <4/φ(n)*[log(m_i)/log(m_i/n)+log m_i-log(3n)+(log n-1)loglog(m_i/n)].
- Set m_i=n^(1+c), c>=log 3/log n (m_i>=3n). From (17) the source bounds sum_(p<=m_i, p≡±1 (mod n)) (log p)/p by
  <=4/φ(n)*[(c+1)/c+(c+1)log n-log(3n)+(log n-1)(loglog n+log c)+11.1 log(3n)/24]
  <=4*((c+1)log n-1)/φ(n)*[1+(log n-1)/( (c+1)log n-1)*(loglog n+log c)-(12.9 log(3n)/24-2-1/c)/((c+1)log n-1)]
  <=4*(log m_i-1)/φ(n)*[1+(loglog n)/(c+1)+(log c)/(c+1)-(12.9 log(3n)/24-2-1/c)/((c+1)log n-1)].
  Label the last bracket (18.a).
- If c>=1 (m_i>=n^2), (18.a)<=1+(loglog n)/2.
- If c<1 and (log(3n))/2-2-1/c>=0, (18.a)<=1+loglog n.
- Otherwise log(3n)/2<2+1/c; n^c>=3 => 1/c<=log n/log 3.
- -(12.9 log(3n)/24-2-1/c)/((c+1)log n-1)<=(log n/log 3+2-12.9 log(3n)/24)/(log n+2)<=(0.38 log n+1.5)/(log n+2)<=.38+.74/(log n+2)<=.5.

[p. 8]

- 1/c>log(3n)/2-2>=log n/3 => log c<-loglog n+log 3.
- (18.a)<=1+log 3/(c+1)+.5<1.6<1+loglog n since n>=150.
  [note: the two numerical comparisons involving log n/3 and 1.6 do not follow as stated; in particular 1+log 3/(c+1)+.5 is >1.6 for c<1.]

(19) sum_(p<=m_i, p≡±1 (mod n)) (log p)/p <=
- 4*(log m_i-1)/φ(n)*(1+loglog n) if m_i<n^2;
- 4*(log m_i-1)/φ(n)*(1+(loglog n)/2) if m_i>=n^2.

[note: (19) has denominator p, whereas (16) and (17) use p-1 on the left. The text applies (19) to (16); it does not explicitly discuss the range m_i<3n in the c argument.]

- log M_n<=[4(1+loglog n)/φ(n)] sum_(m_i>=n-1) (m_i-1)*(log m_i-1) <= (16), (19), as in source.

(20) log M_n<=[4(1+loglog n)/φ(n)] n log|α| <= (15).

**Theorem 1 (continued): first reductions for general roots.**

- (φ(n)-1)log|α|-log n-2^(ω(n)-1)(log 2+73 log|α|*(log n)^2)<=[4(1+loglog n)/φ(n)] n log|α| <= (13), (20).
- Equivalently:

(20.a) (φ(n)/n)*[φ(n)-1-log n/log|α|-2^ω(n)*log 2/(2 log|α|)-73*2^(ω(n)-1)*(log n)^2]<=4+4 loglog n.

(20.b) φ(n)>n/(e^γ*loglog n+2.50637/loglog n); ω(n)<1.3841 log n/loglog n <= [5, Théorème 11], [6, Theorem 15].

- γ=0.57721...<0.5722 as printed. [note: this numerical inequality is false; retained verbatim.]
- n<18*10^6 <= (20.a), (20.b), log|α|>=0.5 log n from (2).
- ω(n)<=8 => φ(n)>=n prod_(k=1..8) (1-1/p_k).

[p. 9]

- f(n)<=128(log n)^2-1886 log n+7913 <= [7, Lemma 7], improving f(n)<=128(log n)^2.
- n<3.9*10^6 <= substitute this into (10), repeat comparison with (20).
- ω(n)<=7 => φ(n)>=n prod_(k=1..7) (1-1/p_k).
- f(n)<=64(log n)^2-775 log n+2718 for ω(n)<=7 <= [7, Lemma 7].
- n<1.852*10^6 <= repeat calculation.
- If ω(n)=7 then n even, else n>=prod_(i=2..8) p_i>4*10^6.

**Lemma 1.** For n odd, with ω=ω(n),

(21) log M_n>=(φ(n)-1)log|α|-(1+2^ω/(4ω))log n-2^(ω-2)log 2-g_ω log|α|,

(22) g_ω =
- ω=6: 73(11(log n)^2-87.5 log n+194.1)+0.0027n+3.1;
- ω=5: 73(7(log n)^2-49.1 log n+101.6)+n/1155+0.2;
- ω=4: 73(4(log n)^2-22.6 log n+43.1);
- ω=3: 73(2(log n)^2-6.8 log n+11.6);
- ω<=2: 73(log n)^2.

For n even, with ω=ω(n),

(23) log M_n>=(φ(n)-1)log|α|-log n-2^(ω-2)log 2-h_ω log|α|,

(24) h_ω =
- ω=7: 73(16(log(n/2))^2-139 log(n/2)+327)+0.0032n+3.1;
- ω=6: 73(11(log(n/2))^2-87.5 log(n/2)+194.1)+0.002n+0.97;
- ω=5: 73(7(log(n/2))^2-49.1 log(n/2)+101.6)+0.0005n+0.2;
- ω=4: 73(4(log(n/2))^2-22.6 log(n/2)+43.1);
- ω=3: 73(2(log(n/2))^2-6.8 log(n/2)+11.6);
- ω<=2: 73(log(n/2))^2.

The standing ranges above are ω<=6 if n odd, ω<=7 if n even.

[p. 10]

**Proof of Lemma 1.**
- n=ab with a the radical of n; μ(d)=±1 and d|n => d|a. Set x=β/α.

(24.a) log|Φ(α,β)|=sum_(d|a) μ(d)log|α^(n/d)-β^(n/d)|=φ(n)log|α|+sum_(d|a) μ(d)log|1-x^(n/d)| <= (4).

- If ω(n)=1, n=p^r: log|1-x^n|-log|1-x^(n/p)|>=log|1-x^n|-log 2; assertion <= (9).
- Now ω(n)>=2. Let q be least prime divisor of n and a=qa_0, q does not divide a_0. Pair each d|a_0 with qd. [note: the source calls d,qd divisors of a_0, although qd divides a.]
- If μ(d)=-1 then μ(qd)=1:

(25) μ(d)log|1-x^(n/d)|+μ(qd)log|1-x^(n/(qd))|=log(|1-x^(n/(qd))|/|1-x^(n/d)|)>=-log q.

- If μ(d)=1 then μ(qd)=-1: μ(d)log|1-x^(n/d)|+μ(qd)log|1-x^(n/(qd))|>=log|1-x^(n/d)|-log 2.
- For μ(d)=1, q=2:

(26) μ(d)log|1-x^(n/d)|+μ(2d)log|1-x^(n/(dq))|=log|1+x^(n/(2d))|.

- Odd n: ω<=6, q>2. sum_(d|a) μ(d)log|1-x^(n/d)|>=sum_(d|a_0, μ(d)=1) log|1-x^(n/d)|-2^(ω-2)log(2q) <= pairing, ω(a_0)=ω-1.
- d|a_0 squarefree; use (8) for ω(d)=4, (9) for d=1 or ω(d)=2; log q<=log n/ω(n).
- For k∈{2,4}, binom(ω-1,k) divisors d|a_0 have ω(d)=k. Let d_(k,1)<d_(k,2)<... be the odd squarefree numbers with ω(d_(k,i))=k.
- sum_(d|a_0, μ(d)=1) log|1-x^(n/d)| >=
  -73 log α*[(log n)^2+sum_(i=1..binom(ω-1,2)) (log(n/d_(2,i)))^2]
  -log|α|*[n sum_(i=1..binom(ω-1,4)) 1/d_(4,i)+binom(ω-1,4)*((log 2)/4+0.02)]
  >=-log|α|*g_ω.

[p. 11]

- Last bound for each ω(n)<=6 by expanding log^2(n/d)=log^2 n-2(log d)(log n)+log^2 d.
- (21) <= (3), (24.a), preceding odd bounds (including log q<=log n/ω(n)).
- Even case, q=2 [note: source says "Let d be even"]. sum_(d|a) μ(d)log|1-x^(n/d)|>=sum_(d|a_0, μ(d)=1) log|1+x^(n/(2d))|-2^(ω-2)log 2 <= (25), (26).
- Right sides of (8), (9) also lower bounds for α^m+β^m for m>=3 [7, proof of Lemma 5]; [note: source does not write log|α^m+β^m| here.] d|a_0 are odd squarefree; use (8) for ω(d)=4,6, (9) for d=1 or ω(d)=2.
- sum_(d|a_0, μ(d)=1) log|1+x^(n/(2d))| >=
  -73 log α*[(log(n/2))^2+sum_(i=1..binom(ω-1,2)) (log(n/(2d_(2,i))))^2]
  -log|α|*[n sum_(i=1..binom(ω-1,4)) 1/(2d_(4,i))+binom(ω-1,4)*((log 2)/4+0.02)]
  -log|α|*[n sum_(i=1..binom(ω-1,6)) 1/(2d_(6,i))+binom(ω-1,6)*((log 2)/4+0.02)]
  >=-log|α|*h_ω.
- (23) <= (3), (24.a), even bounds.
[note: both long sums above print log α without absolute values in their first term, while the conclusion uses log|α|.]

**Theorem 1 (continued): final reductions.**
- φ(n)>=n prod_(k=1..ω(n)) (1-1/p_k) if n even; φ(n)>=n prod_(k=2..ω(n)+1) (1-1/p_k) if n odd.
- n<=500000 => ω(n)<=6 <= Lemma 1 lower bounds and (20), with the preceding φ(n) bounds.
- Repeat => n<270000 if even, n<150000 if odd; hence n<=3*10^5.
- Real α,β: use (6) instead of (13), ω(n)∈{3,4,5,6,7}, φ(n)>=n prod_(k=1..ω(n)) (1-1/p_k).
- n<=167, 252, 1000 for ω(n)=3,4,>4 respectively; hence ω(n)<=4 and further n<=2*3*5*7=210 as stated. [note: the text does not detail the last numerical reduction or the cases ω(n)<=2.]
- s=±1: use (7) instead; check no n∈[151,210] satisfies the resulting inequality => n<=150.

[p. 12]

**Theorem 1 (V_n).**
- |V_n|<=2|α|^n, just as |U_n|<=2|α|^n.
- V_n=U_(2n)/U_n => primitive part of V_n is at least log|Φ_(2n)(α,β)|/δ as stated. [note: the source includes the logarithm in this bound, unlike the primitive-part formula for U_n.]
- Primitive p of V_n satisfy p≡±1 (mod 2n).
- Same arguments give 2n<=3*10^5 in general, <=210 if α,β real, <=150 if s=±1; in particular the stated bounds for V_n.

## Computations
[p. 8-11]

Numerical reductions compare the displayed analytic bounds; n<18*10^6, n<3.9*10^6, n<1.852*10^6, n<=500000, then n<270000 (even), n<150000 (odd). Lemma 1 uses the least odd squarefree integers with specified numbers of prime factors and expansion of the log-squares; coefficients in (22), (24) are given. Real roots: n<=167,252,1000 by ω, then n<=210. For s=±1 the authors check n∈[151,210] using (7), with no admissible value. No software, runtime, detailed numerical checks or code are specified.

## Remarks
[p. 2]

Challenge: prove that there exists an absolute n_0 (and find its value) such that the largest solution of (1) with 1<=n_1<...<n_t, t also variable, satisfies n_t<n_0.

[p. 9]

The authors suggest that the ideas in Lemma 1 can be exploited further to reduce the bound.

## Cites
[p. 2-12]

[1] Bilu, Hanrot, Voutier 2001: primitive divisors for n>30; congruences and primitive part, Theorem 2.4.
[2] Luca 1999: effective finiteness of (1) for fixed t.
[3] Luca, Stănică 2006: maximal distinct-index Fibonacci solution.
[4] Luca 2007: sieve argument adapted for (16)-(20).
[5] Robin 1983, Théorème 11: explicit bound on ω(n).
[6] Rosser, Schoenfeld 1962, Theorem 15: explicit lower bound on φ(n).
[7] Voutier 1998: Lemma 5(ii), Theorem 2(ii) give (8), (9); p. 416 derives the cyclotomic estimate; Lemma 7 bounds f(n); proof of Lemma 5 supplies the analogous plus-sign estimates.
