L118 | pp 1-26 of 26 | done

# On Some Exponential Equations of S. S. Pillai

## Results

[p. 1] For positive integers a,b,x,y and a fixed nonzero integer c, consider

(1.1) a^x - b^y = c.

[p. 2] The examples with two positive solutions are:

(1.2)
- 3 - 2 = 3^2 - 2^3 = 1
- 2^3 - 3 = 2^5 - 3^3 = 5
- 2^4 - 3 = 2^8 - 3^5 = 13
- 2^3 - 5 = 2^7 - 5^3 = 3
- 13 - 3 = 13^3 - 3^7 = 10
- 91 - 2 = 91^2 - 2^13 = 89
- 6 - 2 = 6^2 - 2^5 = 4
- 15 - 6 = 15^2 - 6^3 = 9
- 280 - 5 = 280^2 - 5^7 = 275
- 4930 - 30 = 4930^2 - 30^5 = 4900
- 6^4 - 3^4 = 6^5 - 3^8 = 1215.

**Theorem 1.1.** If a,b,c are nonzero integers with a,b >= 2, (1.1) has at most two solutions in positive integers x,y.

**Conjecture 1.2.** If a,b,c are positive integers with a,b >= 2, (1.1) has at most one solution in positive integers x,y, except for triples (a,b,c) corresponding to (1.2). [note: Theorem 1.5 explicitly includes perfect-power variants (4,3,13), (16,3,13).]

[p. 3] **Theorem 1.3.** If a,b,c are positive integers with a,b >= 2 and c >= b^(2a^2 log a) (or, if a is prime, c >= b^a), (1.1) has at most one solution in positive integers x,y.

**Theorem 1.4.** If a,b,c are positive integers with a,b >= 2, (1.1) has at most one solution in positive integers x,y with b^y >= 6000 c^(1/δ*(a,b)).

**Theorem 1.5.** If a,b,c are integers with a,b >= 2 and 1 <= c <= 100, (1.1) has at most one solution in positive integers x,y except for
(a,b,c) in {(3,2,1),(2,3,5),(2,3,13),(4,3,13),(16,3,13),(2,5,3),(13,3,10),(91,2,89),(6,2,4),(15,6,9)}.
In each exception (1.1) has precisely two positive solutions.

[p. 4] **Theorem 1.6.** If a,b >= 2 and c are positive integers, with a prime and b ≡ ±1 (mod a), (1.1) has at most one positive solution (x,y) unless (a,b,c) in {(3,2,1),(2,3,5),(2,3,13)}. In each exception there are precisely two such solutions.

**Corollary 1.7.** If a in {3,5,17,257,65537} and b >= 2, (1.1) has at most one positive solution (x,y) unless (a,b,c)=(3,2,1), in which case there are two solutions (x,y)=(1,1),(2,3).

## Notation

[p. 3] For integers a,b > 1, a0 = largest positive integer divisor of a relatively prime to b; δ(a,b)=log a0/log a; δ*(a,b)=max{δ(a,b),1-δ(a,b)}. [p. 16] b0 = largest positive divisor of b relatively prime to a.

[p. 5] Solutions (xi,yi) ordered x1 < x2 < x3, hence y1 < y2 < y3 when three exist (similarly for two); Λi=xi log a - yi log b. ord_p denotes the exponent of prime p in an integer. [p. 8] ω(a) counts distinct prime factors. [p. 6] For algebraic integer α, h(α)=log(prod_(σ) max{1,|σ(α)|})/[Q(α):Q], σ over embeddings Q(α) into C (absolute logarithmic Weil height). [p. 9] p_r/q_r is the r-th simple continued-fraction convergent to log b/log a, a_r the r-th partial quotient (not the base a).

[p. 10] For gcd(a,b)=1 define positive integers m(a,b), n(a,b) by
(4.a) b^n(a,b)=1+l a^m(a,b), l integer, gcd(l,a)=1, m(a,b)>=2, n(a,b) minimal.
Existence <= [Ri, (C6.5)]. φ is Euler's totient.

## Proofs

### [p. 4] §2. Elementary results

**Proposition 2.1.** If b>1 and c are positive integers and a is a positive rational prime, (1.1) has at most one solution in positive integers x,y unless either (a,b,c)=(3,2,1),(2,3,5),(2,3,13) or (2,5,3), or a>2, gcd(a,b)=1 and the smallest t in N with b^t ≡ 1 (mod a) satisfies t ≡ 1 (mod 2). In these situations there are at most two such solutions. If (1.1), with the above hypotheses, has distinct positive solutions (x1,y1),(x2,y2), then y2-y1 ≡ 1 (mod 2) unless (a,b,c)=(3,2,1),(2,3,5),(2,3,13),(2,5,3) or (13,3,10).
- Direct consequence of [Sc, Theorems 3 and 4]; no proof supplied here.
- Gives Conjecture 1.2 for a=2 and pairs (3,2),(2,3).
- [p. 5] For Theorem 1.1 restrict to a with at least two distinct prime factors, so a>=6. For Theorems 1.3-1.5 assume a>=6 (justified via §7); proof of Theorem 1.6 does not use this restriction. Henceforth take a,b not perfect powers and c>0 without loss of generality.

### [p. 5] §3. Theorem 1.1

Assume three positive solutions, x1<x2<x3 and y1<y2<y3.
- For i=1,2, A^t-B^t increasing for t>=1 and A>B>1, with A=a^xi, B=b^yi, t=x_(i+1)/xi > 1 => a^x_(i+1)-b^(yi*x_(i+1)/xi)>c=a^x_(i+1)-b^y_(i+1).
(3.1) y_(i+1) xi - x_(i+1) yi > 0.
- If gcd(a,b)>1, choose common prime p with ord_p a=α>=1, ord_p b=β>=1.
(3.a) a^xi (a^(x_(i+1)-xi)-1)=b^yi (b^(y_(i+1)-yi)-1).
- αxi=βyi for i=1,2 <= valuations in (3.a); x1/y1=x2/y2=β/α contradicts (3.1). Hence gcd(a,b)=1 for remainder.
- Λi=xi log a-yi log b>0, exp(Λi)-1=c/b^yi => log|Λi|<log(c/b^yi).
- [p. 6] a^x3 >= a^(x1+2)>a^2 c, a^x2 >= a^(x1+1)>ac; for 2<=i<=3, a^xi/b^yi=a^xi/(a^xi-c)<a^(i-1)/(a^(i-1)-1).
- b^yi<a^xi<(a^(i-1)/(a^(i-1)-1))b^yi.
(3.2) log|Λi| < log(min{a^(i-1)c/((a^(i-1)-1)a^xi), c/b^yi}), 2<=i<=3.
- y_(i+1)Λi-yiΛ_(i+1)=(xi y_(i+1)-x_(i+1)yi)log a>=log a <= (3.1) and integrality.
(3.3) x_(i+1)/log b > y_(i+1)/log a > 1/Λi.
  <= Λ_(i+1)>0.

**Lemma 3.1.** [p. 6] Consider the linear form Λ=b2 log α2 - b1 log α2, where b1,b2 are positive integers and α1,α2 nonzero multiplicatively independent algebraic numbers. [note: both logarithms are printed as log α2; applications below use Λ=b2 log α2-b1 log α1.]
- D=[Q(α1,α2):Q]/[R(α1,α2):R].
- ρ,λ,a1,a2 positive real numbers with ρ>=4, λ=log ρ, ai>=max{1,ρ|log αi|-log|αi|+2D h(αi)} for 1<=i<=2, and a1 a2>=max{20,4λ^2}.
- [p. 7] h real, h>=max{3.5,1.5λ,D(log(b1/a2+b2/a1)+log λ+1.377)+0.023}; χ=h/λ, υ=4χ+4+1/χ.
- Then log|Λ|>=-(C0+0.06)(λ+h)^2 a1 a2, where
  C0=(1/λ^3)*{(2+1/(2χ(χ+1)))*(1/3+sqrt(1/9+4λ/(3υ)*(1/a1+1/a2)+32 sqrt(2)(1+χ)^(3/2)/(3υ^2 sqrt(a1 a2))))}^2.
- Cited as corollary to [Mi, Theorem 2]; no proof supplied here.

Continue proof of Theorem 1.1.
- Apply Lemma 3.1 to Λ3 with D=1, α1=b, α2=a, b1=y3, b2=x3, a1=(ρ+1)log b, a2=(ρ+1)log a; a>=6,b>=2. Choose ρ=4.74 => a1 a2>=max{20,4λ^2}.
- h=max{9.365,log(x3/log b)+0.788} admissible <= x3/log b>y3/log a.
- Case h=log(x3/log b)+0.788:
(3.4) x3/log b>5308.
- If b=2 then a>=15 <= Proposition 2.1; if b>=3 then a>=6. Thus 1/a1+1/a2 and 1/(a1 a2) maximal at (a,b)=(15,2); C0<0.615 <= Lemma 3.1.
- log|Λ3| > -22.24(log(x3/log b)+2.345)^2 log a log b.
- [p. 8] x3/log b < log c/(log a log b)+log(36/35)/(log a log b)+22.24(log(x3/log b)+2.345)^2 <= (3.2), a>=6.
- (x3-x1)/log b < 0.01+22.24(log(x3/log b)+2.345)^2 <= c<a^x1, log a log b>=log 2 log 15.
(3.5) a^(x_(i+1)-xi) ≡ 1 (mod b^yi) and b^(y_(i+1)-yi) ≡ 1 (mod a^xi).
  <= (1.1), gcd(a,b)=1.
- a^(x3-x2)>b^y2>b^y1 a^x1 <= (3.5); x3-x1>x1.
- x3/log b<0.02+44.48(log(x3/log b)+2.345)^2, contradicting (3.4).
- Hence h=9.365:
(3.6) x3/log b<5309.
- x3/log b>1/Λ2>b^y2/c>(a^x2-a^x1)/c>a^(x2-x1)-1 <= (3.2),(3.3), a^x2-a^x1<b^y2<a^x2, a^x1>c.
- a^(x2-x1)<=5309; a>=6, ω(a)>=2 <= Proposition 2.1.
(3.7)
  x2-x1=1: 6<=a<=5308;
  x2-x1=2: 6<=a<=72;
  x2-x1=3: 6<=a<=15;
  x2-x1=4: a=6.
(3.8) |log b/log a - xi/yi| < c/(yi b^yi log a).
  <= (3.2).
- [p. 9] xi/yi is a convergent to log b/log a if c/(yi b^yi log a)<1/(2yi^2), equivalently b^yi log a/(c yi)>2.
- b^(y_(i+1)-yi)>a^xi>b^yi <= (3.5), so y_(i+1)>=2yi+1 and y3>=7.
- b^y3 log a/(c y3)>b^(y3-y2+y1) log a/y3>=b^(y3/2+1/2+y1) log a/y3>2 <= c<a^x1<b^(y2-y1), b>=2.
- Hence x3/y3=p_r/q_r for some r; |log b/log a-p_r/q_r|>1/((a_(r+1)+2)q_r^2) <= [Kh].
(3.9) a_(r+1)>b^y3 log a/(c y3)-2>b^(y3/2+1/2+y1) log a/y3-2.
  <= (3.8), preceding convergent bound.
- For 1<=x2-x1<=4 and a in (3.7), enumerate b|a^(x2-x1)-1 (3.5) and compute continued fractions via Maple V. q19>=5309 log a except (a,b)=(3257,148),(4551,25),(5261,526); 3257,5261 prime and 25=5^2, hence excluded.
- y3/log a<x3/log b<5309 <= (3.6), so 1<=r<=18.
- [p. 10] Only (a,b) with partial quotient a_k>=100000 for k<=19:
(3.10)
  a | b | a_k
  -- | -- | --
  1029 | 257 | a4=146318
  1837 | 204 | a16=1859087
  2105 | 526 | a14=149863
  2179 | 33 | a8=169118
  2194 | 731 | a4=251316
  3741 | 5 | a14=197241
  4348 | 621 | a15=132488
- a_(r+1)>100000 if y3>=38 <= (3.9), b>=2 (a>=15 if b=2); (3.9) much stronger for table (3.10). Therefore y3<=37 in all cases.
- y3/log a>a^(x2-x1)-1 <= (3.3), (3.2), so (a^(x2-x1)-1)log a<37; hence 6<=a<=14 and x2-x1=1. Remaining pairs (a,b) in {(6,5),(10,3),(14,13)}.
- For these, q_k>=5309 log a with k=12,9,9 respectively; largest partial quotient under consideration a3=34 to log 13/log 14.
- Contradiction <= (3.9) and y3>=2y2+1>=4y1+3>=7. Theorem 1.1 follows.

### [p. 10] §4. Effective Pillai

**Lemma 4.1.** Suppose a,b are relatively prime integers with a,b>=2. If N,M>=2 are positive integers, M>=m(a,b), and b^N ≡ 1 (mod a^M), then N is divisible by n(a,b)a^(M-m(a,b)).
- [p. 11] Cited from [Ri, (C6.5), pp. 276-278]; rests on gcd(x-y,(x^n-y^n)/(x-y))=gcd(x-y,n) for nonzero relatively prime integers x,y and n>1. [omitted: proof referred to in [Ri], p. 10-11]

**Lemma 4.2.** If a,b>=2 are relatively prime integers, m(a,b)<φ(a^2) log b/log 2.
- Following [Pi2, erratum p. 215], write a=prod_(i=1..r) p_i^α_i for distinct primes p_i, α_i in N. Choose t1 in N minimal with b^t1 ≡ 1 (mod a^2).
- b^t1=1+M1 prod_(i=1..r) p_i^β_i a^s1 with s1>=2, M1 in N, gcd(M1,a)=1, and β_i<=α_i-1 for at least one i in 1..r.
- If r=1, a>=3: b^(t1 p1^(α1-β1))=1+M2 a^(s1+1), gcd(M2,a)=1; m(a,b)<=s1+1.
- t1<=φ(a^2), a^s1<b^t1 => m(a,b)<φ(a^2)log b/log a+1<φ(a^2)log b/log 2.
- If a=2: β1=0, m(a,b)=s1<φ(a^2)log b/log 2.
- If r>=2, take k in N minimal with β_i<kα_i for all 1<=i<=r; m(a,b)<=s1+k+1 <= [Ri, (C6.5), pp. 275-276].
- WLOG (k-1)α1<=β1<kα1; a^s1<(M1 prod_(i=1..r) p_i^β_i)^(-1)b^t1<p1^(-(k-1)α1)b^t1.
- [p. 12] a^s1<p1^(-(k-1)α1)b^φ(a^2) <= t1<=φ(a^2).
- s1 log a+(k-1)α1 log p1<φ(a^2)log b, so s1 log 6+(k-1)log 2<φ(a^2)log b <= r>=2, a>=6.
- m(a,b)<=s1+k+1<φ(a^2)log b/log 2 <= s1>=2.

**Lemma 4.3.** If a,b,c are positive integers with a,b>=2 and δ(a,b)=0, (1.1) has at most a single solution in positive integers (x,y).
- δ(a,b)=0 => gcd(a,b)>1. Assume distinct positive solutions x2>x1.
- For common prime p with ord_p a=α, ord_p b=β, (3.a) gives
(4.1) x1 α=y1 β.
- x2 α<y2 β <= (3.1).
(4.2) ord_p c=x2 α.
  <= a^x2-b^y2=c.
- Every prime dividing a divides gcd(a,b) <= δ=0; a^x2|c=a^x1-b^y1<a^x1, contradiction.

**Proposition 4.4.** If a,b,c are positive integers with a,b>=2 and δ(a,b)>0, (1.1) has at most a single solution in positive integers (x,y) with x >= (m(a0,b)+5)/δ(a,b).
- [p. 13] 2<=a0<=a. Assume two solutions with x2>x1=(m(a0,b)+k)/δ(a,b), k>=5.
- b^(y2-y1) ≡ 1 (mod a0^x1) <= (3.a), so a0^(x1-m(a0,b)) | y2-y1 <= Lemma 4.1.
(4.3) y2>a0^((m(a0,b)+k)/δ(a,b)-m(a0,b))=(a/a0)^m(a0,b) a^k>=a^5.
- log c<x1 log a=(m(a0,b)+k)(log a)^2/log a0.
- y2 log b/log c > (a/a0)^m(a0,b) a^k log a0 log b/((m(a0,b)+k)(log a)^2) >= a^k log b/((m(a0,b)+k)log a) <= (4.3).
- m(a0,b)<φ(a0^2) log b/log 2<a0^2 log b/log 2<=a^2 log b/log 2 <= Lemma 4.2.
(4.4) y2 log b/log c > a^k/((a^2/log 2+k/log b)log a)>73.
  <= k>=5,a>=6,b>=2.
- Apply Lemma 3.1 to Λ2=x2 log a-y2 log b with D=1, α1=b, α2=a, b1=y2,b2=x2, a1=(ρ+1)log b,a2=(ρ+1)log a.
- [p. 14] ρ=4.1, h=max{9,log(x2/log b)+0.9} admissible as before.
- If h=log(x2/log b)+0.9:
(4.5) x2/log b>3294.
- 1/a1+1/a2 and 1/(a1 a2) maximal at (a,b)=(6,2) <= Proposition 2.1 and a>=6; C0<0.87.
- log|Λ2|>-24.2(log(x2/log b)+2.4)^2 log a log b <= Lemma 3.1.
(4.6) x2/log b<log(6c/5)/(log a log b)+24.2(log(x2/log b)+2.4)^2.
  <= (3.2), a>=6.
- x2/log b>y2/log a>73 log c/(log a log b) <= (4.4).
- x2/log b<0.2+24.6(log(x2/log b)+2.4)^2 <= (4.6), a>=6,b>=2, contradicting (4.5).
- Thus y2/log a<x2/log b<3295.
- a^5/log a<3295 <= (4.3); contradiction for a>=6.

[p. 15] **Theorem 1.3.**
- Cases a=3,5 deferred to §7; assume a>=6 <= Proposition 2.1. δ=0 handled by Lemma 4.3.
- Let δ>0, c>=b^(2a^2 log a) and assume two distinct positive solutions x2>x1. a^x1>c => x1>2a^2 log b.
- m(a0,b)/δ(a,b)=m(a0,b)log a/log a0 < a0^2 log b log a/(log 2 log a0)<=a^2 log b/log 2 <= Lemma 4.2.
- x1-m(a0,b)/δ(a,b)>(2-1/log 2)a^2 log b>5 log a/log a0 <= a>=6,b>=2,a0>=2; contradiction to Proposition 4.4. This covers composite a.
- Now prime a>=7, b>=2, c>=b^a, δ>0 => gcd(a,b)=1. Let n be the smallest positive integer with b^n ≡ 1 (mod a), b^n=1+ja.
- If gcd(j,a)=1: b^(an) ≡ 1+ja^2+binom(a,2)j^2 a^2 (mod a^3) ≡ 1+ja^2 (mod a^3) <= a>2 prime. gcd((b^(an)-1)/a^2,a)=1; m(a,b)=2.
- If gcd(j,a)>1, a|j, write b^n=1+l a^m(a,b). n|φ(a)=a-1, n odd <= Proposition 2.1, so n<=(a-1)/2. a^m(a,b)<b^n<=b^((a-1)/2).
(4.7) m(a,b)<max{2,((a-1)/2)log b/log a}.
  [note: the strict inequality is printed although the first case gives m(a,b)=2.]
- ((a-1)/2)log b/log a>=2 for prime a>=7 except b=2 and 7<=a<=17, or (a,b)=(7,3).
- Via Proposition 2.1, if (a,b)!=(7,2), a^x1>c>=b^a and (4.7) give x1>2m(a,b). Lemma 4.1 gives y2>a^(x1-m(a,b))>=a^((x1+1)/2).
- [p. 16] y2/log a<3295 <= arguments before and after (4.6).
- If a>=47 then x1<=4, contrary to x1>2m(a,b)>=4. Otherwise x1<=9 for a=7, <=7 for 11<=a<=13, <=6 for 17<=a<=19, <=5 for 23<=a<=43.
- a^x1>c>=b^a => b<=12 for a=7, b<=4 for a=11, b<=3 for a=13, b=2 for a=17 or 19, contradiction for larger a.
- Proposition 2.1 leaves (a,b)=(7,11),(11,3),(13,3). Each has m(a,b)=2; a^(x1-m(a,b))<3295 log a, a^x1>c>=b^a, x1>=2m(a,b)+1=5 contradict one another.
- For (a,b)=(7,2): (-1)^y1 ≡ (-1)^y2 (mod 3) <= (1.1), so y1 ≡ y2 (mod 2), contrary to Proposition 2.1.

### [p. 16] §5. Theorem 1.4 (generalizing Terai)

- Assume two positive solutions x1<x2 with b^y2>b^y1>=6000 c^(1/δ*(a,b)).
- (a/a0)^x2 | c <= (4.2) and its proof; c>=a^((1-δ(a,b))x2).
(5.1) a^x1>b^y1>6000 c^(1/δ*(a,b)).
  [note: strict > on b^y1 is printed; the initial hypothesis and theorem have >=.]
- x1>((1-δ(a,b))/δ*(a,b))x2 <= (5.1); x1<x2 forces δ(a,b)>1/2, δ*=δ.
- (a/a0)^x1=(b/b0)^y1 <= (4.1).
- [p. 17] b^y1>6000c, a^x1=b^y1+c, a^(x2-x1) ≡ 1 (mod b0^y1) imply a^(x2-x1)>b0^y1>(6000/6001)a0^x1=(6000/6001)a^(δ(a,b)x1).
(5.2) x2>(1+δ(a,b))x1-log(6001/6000)/log a.
- δ>1/2 => a,b multiplicatively independent. Apply Lemma 3.1 to Λ2 with D=1, α1=b,α2=a,b1=y2,b2=x2,a1=(ρ+1)log b,a2=(ρ+1)log a; choose ρ=4.7, h=max{9.45,log(x2/log b)+0.79}.
- 1/a1+1/a2 and 1/(a1 a2) maximal at (a,b)=(6,2); C0<0.65.
- If h=log(x2/log b)+0.79:
(5.3) x2/log b>5767.
- x2/log b<log(6c/5)/(log a log b)+23.1(log(x2/log b)+2.4)^2 <= as in §3.
- c<6000^δ(a,b) a^(δ(a,b)x1) <= (5.1). [note: the factor 6000^δ is printed, rather than its reciprocal.]
- x2/log b-log(6c/5)/(log a log b) > (1/(1+δ(a,b))) x2/log b <= (5.2), δ>1/2.
- x2/log b<23.1(1+δ(a,b))(log(x2/log b)+2.4)^2, contradicting (5.3) since δ<=1.
- Hence log(x2/log b)+0.79<9.45, or [p. 18] x2/log b<5768.
- x2/log b>1/Λ1>b^y1/c>6000 <= (3.2),(3.3), hypothesis; contradiction.

### [p. 18] §6. Theorem 1.5 (small c)

Assume 1<=c<=100, two positive solutions x1<x2, y1<y2.
- First gcd(a,b)=1. Apply Lemma 3.1 to Λ2 with ρ=5.11, h=max{8.56,log(x2/log b)+0.773}.
- If h=log(x2/log b)+0.773:
(6.1) x2/log b>2409.
- 1/a1+1/a2 and 1/(a1 a2) maximal at (a,b)=(7,2); C0<0.556.
- log|Λ2|>-22.997(log(x2/log b)+2.405)^2 log a log b <= Lemma 3.1.
- x2/log b<log(6c/5)/(log a log b)+22.997(log(x2/log b)+2.405)^2 <= (3.2),a>=6.
- x2/log b<3.715+22.997(log(x2/log b)+2.405)^2 <= c<=100, log a log b>=log 7 log 2, contradicting (6.1).
- [p. 19] Thus
(6.2) b^y1/c<x2/log b<2410.
  <= also (3.3); gives finite bounds on b^y1 and a^x1=b^y1+c.

Case b^y2 log a/(c y2)>2:
- x2/y2=p_r/q_r <= §3. In fact x2=p_r,y2=q_r: otherwise d=gcd(x2,y2)>1, x2=dx,y2=dy, c=(a^x-b^y) sum_(i=0..d-1) a^(ix)b^((d-i-1)y).
(6.3) sum_(i=0..d-1) a^(ix)b^((d-i-1)y)<=c.
- If x1=1, contradiction since a>c=a-b^y1. If x1=2, x2>=3 and a^((d-1)x)>a^2-b^y1. Thus x1>=3,x2>=4.
- d=2,x2=4 => y2>=6, (6.3) => a^2+b^3<=c<=100; Proposition 2.1 and non-perfect-power, coprime assumptions give (a,b)=(7,2), contradicting 0<a^4-b^y2<=100.
- d=2,x2>=6 => y2>=4, a^3+b^2<=100, contrary to a>=6.
- d>=3,x2>=4 => (d-1)x>=3 and a^3<100, contrary to a>=6.
(6.4) a_(r+1)>b^y2 log a/(c y2)-2=b^q_r log a/(c q_r)-2.
  <= continued fraction bound as in (3.9).
- Enumerate pairs (a,b) bounded by (6.2) for 1<=c<=100 (roughly seven million); use Maple V continued fractions to test p_r<2410 log b,p_r>=2,q_r>=3 and (6.4).
- p16>2410 log b except (a,b)=(98,17),(108,53),(165,91); p18>2410 log b for first, p17>2410 log b for second and third.
- Largest partial quotient encountered associated with p_r<2410 log b: a8=15741332 for (1968,1937), fails (6.4).
- [p. 20] After Proposition 2.1, surviving convergents either (p_r,q_r)=(2,3) or:
(6.5)
  a | b | r | a_r | p_r | q_r | c
  -- | -- | -- | -- | -- | -- | --
  23 | 2 | 4 | 10 | 2 | 9 | 15,17,19,21
  45 | 2 | 3 | 30 | 2 | 11 | 29,37,41,43
  91 | 2 | 4 | 31 | 2 | 13 | 87,89
  13 | 3 | 4 | 79 | 3 | 7 | 10,88
  47 | 3 | 4 | 54 | 2 | 7 | 22,38,44
  421 | 3 | 4 | 1034 | 2 | 11 | 94
  56 | 5 | 4 | 228 | 2 | 5 | 11,31,51
  130 | 7 | 4 | 175 | 2 | 5 | 93
  6 | 11 | 3 | 21 | 4 | 3 | 95
  3 | 13 | 3 | 79 | 7 | 3 | 14,68,74
  [note: the last row has a=3 despite the preceding restriction a>=6; column a_r as printed, whereas (6.4) uses a_(r+1).]
- Mordell [Mo]: a-b=a^2-b^3 has precisely (a,b) in {(-14,6),(-2,2),(0,-1),(0,0),(0,1),(1,-1),(1,0),(1,1),(3,2),(15,6)}. Thus restrict to (6.5) after known cases.
- Test positive x1<p_r,y1<q_r for a^p_r-b^q_r=a^x1-b^y1>0: only (a,b,c)=(91,2,89),(13,3,10). [omitted: individual tests not tabulated, p. 20]

Other case:
(6.6) b^y2 log a/(c y2)<=2.
- 2<=b<=7 <= a>=6,y2>=3,c<=100.
- b=7: y2=3,y1=1, a^x1|48 by (3.5); c<=41, contrary to (6.6).
- b=6: y2=3,y1=1, a^x1|35; c<=29, contradiction.
- b=5: y1=1,y2 in {3,4}; a^x1|24 or 124, respectively. If y2=3, a^x1 in {6,12,24}; if y2=4, a^x1 in {31,62,124}; all contradict (6.6).
- b=3: a>=10 <= Proposition 2.1, y2<=5 <= (6.6). a^x1 divides 8 if (y1,y2)=(1,3), 26 if (1,4) or (2,5), 80 if (1,5). First excluded by Proposition 2.1, others by (6.6).
- [p. 21] b=2: a>=7,y2<=10; a^x1|2^(y2-y1)-1, 2<=y2-y1<=9. a^2<=a^x2<=2^y2+100<=1124 => a<=33.
- Thus a^x1=7 with y2-y1 in {3,6,9}; or 15 with difference in {4,8}; or 17 with difference 8; or 21 with difference 6; or 31 with difference 5. 17,21 contradict (6.6); if 7 then (y1,y2)=(1,4), 7^x2=21; if 15 then 15^x2=45; if 31 then 31^x2=93. All impossible.

Case gcd(a,b)>1:
- For common prime p with ord_p a=α, ord_p b=β, (4.1),(4.2) apply. Fixed c bounds α,x2, then x1,y1,β.
(6.7) y2 β>=x2 α+1.
  <= (3.1),(4.1).
(6.8) (b^y1+c)^(x2/x1)-b^y2=c.
  <= (1.1). Together (6.7),(6.8) bound b and hence a.
- Squarefree c excluded by x2>=2 and (4.2).
- c=4: gcd(a,b)=2, x2=2,α=1 <= (4.2); x1=y1=β=1 <= (4.1). (b+4)^2-b^3>=4 <= (6.7),(6.8); b<=3, 2|b => b=2. 2^y2=32 => y2=5, example 6-2=6^2-2^5=4.
- c=8: gcd(a,b)=2, x2 α=3 => x2=3,α=1,x1 in {1,2}. If x1=1, y1=β=1; (b+8)^3-b^4>=8 => b<=7. ord_2 b=1 gives b=2 or 6; 2^y2=992 or 6^y2=2736, impossible.
- If c=8,x1=2, y1 β=2 <= (4.1). If y1=1, y2>=2y1+1; (b+8)^(3/2)-b^3>=8 => b<=3, contrary to β=2.
- [p. 22] If y1=2, y2>=5, (b^2+8)^(3/2)-b^5>=8 => b<=2, hence b=2. a^2=12 impossible. Thus no two solutions for c=8,gcd(a,b)>1.
- c=9: x1=y1=α=β=1,x2=2; (b+9)^2-b^3>=9 => b<=6. 3|b => b=3 or 6; 3^y2=135 impossible, 6^y2=216 gives 15-6=15^2-6^3=9.
- Similarly for remaining 36 non-squarefree c<=100 no other triples with two solutions and gcd(a,b)>1. [omitted: individual cases for these 36 c, not printed, p. 22]
- Together with Proposition 2.1 (a=2), §7 (a=3,5) and the displayed exceptions, completes Theorem 1.5. [note: the initial reduction takes non-perfect-power bases; the theorem explicitly lists the perfect-power variants.]

### [p. 22] §7. Theorem 1.6 and Corollary 1.7 (prime a)

- For prime a, Proposition 2.1 proves Conjecture 1.2 whenever the smallest s>0 with b^s ≡ 1 (mod a) is even (including b≡-1 (mod a)); also covers a=2. It remains to treat s=1.
- Assume prime a>=3, b≡1 (mod a), distinct positive solutions x2>x1.
- By §4 either b=1+ja with gcd(j,a)=1 (n(a,b)=a,m(a,b)=2), or b=1+l a^m(a,b), positive integer l with gcd(l,a)=1.
- First case: a^x1>b^y1>=b>a => x1>=2; a^(x1-1)|y2-y1 <= Lemma 4.1. Second: a^x1>b>a^m(a,b) => x1>=m(a,b)+1, a^(x1-m(a,b))|y2-y1.
- If x2>=2410 log b, as in previous sections:
(7.1) x2/log b<log(ac/(a-1))/(log a log b)+22.997(log(x2/log b)+2.405)^2.
(7.2) log(ac/(a-1))/(log a log b)<log(3/2)/(log 3 log 7)+x1/log b<0.19+x1/log b.
  <= c<a^x1.

[p. 23] First case b=1+ja, gcd(j,a)=1, y2-y1=t a^(x1-1), t positive integer,x1>=2.
- x1=2: b>=7, (7.1),(7.2) contradict x2>=2410 log b.
(7.3) y2/log a<x2/log b<2410 or y2<2410 log a.
- b>a => y1=1,1<=j<=a-1. y2 even (t odd) <= Proposition 2.1.
- x2 odd: otherwise x2=2x,y2=2y, a^2-b=a^(2x)-b^(2y)>=a^x+b^y>a^2, contradiction.
- Restrict to pairs whose smallest s>0 with a^s ≡ 1 (mod b) is odd (s|x2-x1 <= (3.5)).
- 1<j<a-1: a^s ≡ 1 (mod a^2-a+1) implies s ≡ 0 (mod 6); a^s ≡ 1 (mod a+1) implies s ≡ 0 (mod 2).
(7.4) a^2-(1+ja)=a^x2-(1+ja)^y2.
- a !≡ 2 (mod 3), b !≡ 2 (mod 3) and either a-j ≡ 1 (mod 8) or j ≡ -1 (mod 8) <= (7.4) modulo 3,8.
(7.5) ((1+ta)/2)t j^2 a+1+t j ≡ 0 (mod a^2).
  <= (7.4) modulo a^4.
- a|1+t j => t>=3 <= j<a-1 and t odd. t a<2410 log a <= (7.3) => 3<=a<=7121.
- Maple V: for each prime a in [3,7121], search integer j,t, equivalently quadruples (a,b,c,y2), satisfying all preceding elementary constraints. None.
- x1>=3: arguing similarly,
(7.6) a^(x1-1)<y2<2410 log a.
- 3<=x1<=8,3<=a<=103. Search quadruples b=1+ja,y2=y1+t a^(x1-1),c=a^x1-b^y1 with
  ((t a^(x1-1)+2y1-1)/2)t j^2 a+1+t j ≡ 0 (mod a^2)
  <= analogue of (7.5).
- gcd(j,a)=1, t odd, 1<=j<=a^((x1-y1)/y1),1<=t<2410 log a/a^(x1-1).
- For each quadruple derive congruence restrictions on x2 from a^x2=b^y2+c modulo m in {3,4,5,7,11,13}; combine x2≡x1 (mod s) with s the smallest positive integer with a^s≡1 (mod b).
- [p. 24] All eliminated except (a,b,c,y2)=(79,243321,249718,6242); b^y2+c !≡ 0 (mod a^6) eliminates it as stated. [omitted: actual residue calculations not printed, p. 23-24]

Second case b=1+l a^m(a,b), l in N,gcd(l,a)=1:
- x1=m(a,b)+k, y2-y1=t a^k, k,t positive integers; m(a,b)<log b/log a.
- If x2>=2410 log b, (7.1) holds and (7.2) yields
(7.7) log(ac/(a-1))/(log a log b)<0.19+x1/log b<0.19+1/log a+k/log b.
(7.8) x2>m(a,b)a^k.
  <= y2>a^k, b>a^m(a,b), x2/log b>y2/log a.
- (7.1),(7.7),(7.8), a>=3 => x2<2410 log b, contradiction; hence y2<2410 log a.
(7.9) a^(m(a,b)+k)-(1+l a^m(a,b))^y1=a^x2-(1+l a^m(a,b))^y2.
- a^(x2-x1)>b^y1 <= (3.5), so x2>(y1+1)m(a,b)+k>=2m(a,b)+k.
- Binomial expansion of (7.9) yields
  a^(m(a,b)+k)+sum_(r=1..y2) (binom(y2,r)-binom(y1,r))l^r a^(r m(a,b)) ≡ 0 (mod a^(2m(a,b)+k)).
- For r>=3, let α largest nonnegative integer with a^α|r!; since y2-y1=t a^k, a^β divides (binom(y2,r)-binom(y1,r))a^(r m(a,b)), where β>=r m(a,b)+k-α>r m(a,b)+k-r/(a-1)>2m(a,b)+k.
- binom(y2,2)-binom(y1,2)=((y1+y2-1)/2)t a^k, so terms r>=2 vanish mod a^(2m(a,b)+k).
(7.10) 1+t l ≡ 0 (mod a^m(a,b)).
- b=1+l a^m(a,b)<a^x1=a^(m(a,b)+k) => l<a^k, (7.10) gives y2-y1+1>a^m(a,b).
(7.11) a^max{m(a,b),k}<y2<2410 log a.
- [p. 25] 3<=a<=103,1<=k<=7,2<=m(a,b)<=7.
- For 23<=a<=103: 1<=k<=2,m(a,b)=2 <= (7.11); y1=1; y2 even hence x2 odd as before.
- Exactly 69 triples (a,t,l) satisfying (7.10),(7.11) with prime a in this range, t odd: 30 for k=1,39 for k=2.
- k=1: parity of x2 contradicted by a^x2=b^y2+c modulo one of 3,4,5,7 except (a,b,c,y2)=(59,83545,121834,8556),(83,385785,186002,10210), contradicted modulo 13,11 respectively.
- k=2: smallest s>0 with a^s≡1 (mod b) even (contrary to x2 odd) except (a,b,c,y2)=(23,25393,254448,5820), contradiction modulo 3.
- For 3<=a<=19, y1=1 unless (a,m(a,b),k) in {(3,2,3),(3,3,4),(5,2,3),(3,2,4),(3,3,5),(5,2,4),(3,2,5),(3,2,6),(3,2,7)}, where y1=2 possible (also y1=3 if (3,2,5)).
- Reduce quadruples with (7.10),(7.11); modulo 3,4,5,7,8,11,13 eliminates all except (a,b,c,y2)=(5,74376,3749,2626),(17,751401,668456,4914), contradicted modulo 19,16 respectively. [omitted: individual modular tests not tabulated, p. 25]
- Completes Theorem 1.6.

**Corollary 1.7.** [p. 25]
- If a=2^k+1 is prime, k in N, order of b mod a divides a-1=2^k. Proposition 2.1 settles the case b !≡ 1 (mod a) (including non-coprime case), and Theorem 1.6 settles b≡1 (mod a); the known Fermat primes give the stated set.
- (3,2,1) solutions (1,1),(2,3) are (1.2); at most two by Theorem 1.1.

## Computations

[p. 9-10] §3: Maple V simple continued fractions of log b/log a, b divisors of a^(x2-x1)-1 over (3.7). Compute q19 and partial quotients through index 19; three q19 exceptions and seven large partial quotients (3.10), all ruled out. Final three pairs checked through k=12,9,9. See proof for thresholds 5309,100000,37.

[p. 19-22] §6: Maple V, roughly seven million coprime pairs via (6.2) for 1<=c<=100; p16 threshold 2410 log b, three exceptions needing p17 or p18, largest a8=15741332; filter by (6.4), p_r>=2,q_r>=3; residual table (6.5) and (2,3). Direct checks of small b in (6.6); non-coprime cases via (4.1),(4.2),(6.7),(6.8), detailed c=4,8,9 and 36 other non-squarefree c, no further examples.

[p. 23-25] §7: Maple V search for 3<=a<=7121 prime with x1=2, constraints (7.3)-(7.5): none. For 3<=x1<=8 and 3<=a<=103 prime, (7.6) and binomial congruence, modular exclusions as above. Second family via (7.10),(7.11), 69 triples for 23<=a<=103, including 30 with k=1,39 with k=2; small primes 3<=a<=19 remaining cases by modular tests; none survives.

[p. 9-25] No running times, numerical precision, Maple code or full enumeration logs supplied. [omitted: implementation and full intermediate output not printed, p. 9-25] Computations are reported results, not independently rerun in this digest.

## Remarks

[p. 1-2] Pillai's general conjecture [Pi2]: for each fixed nonzero c, (1.1) has only finitely many solutions in integers a,b,x,y all exceeding unity. Conjecture 1.2 is the stronger fixed-base uniqueness question with exceptions (1.2).

[p. 3] Exponents of Theorem 1.3 are artifacts of the proof and may be reduced by more precise lower bounds for linear forms in logarithms. Constant 6000 in Theorem 1.4 may readily be reduced by more careful arguments; Terai [Te, Theorem 3] obtains 1697 with gcd(a,b)=1 and (1,1) a solution.

[p. 4] It appears difficult to prove Conjecture 1.2 for an infinite family of a or even a single fixed b. The minimal solution (1,1) also studied in [MP] following [FA]; [Mo] and [Pin] imply special cases (x1,y1,x2,y2)=(1,1,2,3) and (2,1,3,2), respectively.

[p. 13] The 5 in Proposition 4.4 might be replaceable by 0 with further effort.

[p. 22] For fixed c the methods bound a,b; for fixed a they cannot generally bound c solely in terms of a. Section 7 covers primes a=2^n+1; no further such primes beyond the known Fermat primes are known to the author.

[p. 25] Similar arguments may sharpen [Le],[Sh] for r a^x - s b^y=c with a,b,c,r,s given positive integers and a,b>=2. Finiteness of the exception list to Conjecture 1.2 follows in a somewhat nontrivial fashion from the Masser–Oesterlé abc-conjecture. [omitted: derivation not supplied, p. 25]

## Cites

[p. 4-26] Only sources used in the arguments:
- [Sc] Scott 1993: Theorems 3,4, prime-base uniqueness/exceptions and parity of y2-y1, Proposition 2.1.
- [Mi] Mignotte 1998: corollary to Theorem 2, explicit lower bound in two logarithms (Lemma 3.1).
- [Kh] Khinchin 1963: simple continued-fraction approximation bound (§3).
- [Ri] Ribenboim 1994: (C6.5), pp. 275-278, existence of m,n, Lemma 4.1 and valuation-lifting bound for Lemma 4.2.
- [Pi2] Pillai 1936: erratum p. 215, argument for Lemma 4.2.
- [Mo] Mordell 1963: complete integer solutions of a-b=a^2-b^3 (§6).
- [Te] Terai 1999: gap inequality (3.1) and earlier small-c bound generalized in §5.
