L134 | pp 90-169 of 80 | done

# The Pseudo Smarandache Function

## Results

[p. 90] Z(n) is the first positive triangular-number index at which n divides the triangular number (Definition 4.1), equivalently determined by the least positive k for which 1+8kn is a perfect square (Definition 4.2).

[p. 91] Z(n)=1 iff n=1; Z(n)=2 iff n=3. For n>=4, 3<=Z(n)<=2n-1 and Z(n)>=(sqrt(1+8n)-1)/2>sqrt(n). For odd n>=3, Z(n)<=n-1. For composite n>=4, Z(n)>=max{Z(d): d | n} (Lemmas 4.2–4.6).

[p. 92] §4.1 supplies elementary divisibility lemmas for the explicit expressions in §4.2. The exact numbered definitions and lemmas follow.

[p. 94] Lemmas 4.2.1–4.2.5 and Corollaries 4.2.1–4.2.2 give triangular-number, prime-power, and selected products with primes and prime squares. Lemmas 4.2.6–4.2.13 give residue-class formulas for Z(p*2^k), p=3,5,7,11,13,17,19,31 and k>=1; Lemmas 4.2.14–4.2.15 treat Z(2p^k), Z(3p^k). Remark 4.2.1 states that Z is neither multiplicative nor additive.

[p. 105] Lemmas 4.2.16–4.2.25 give residue-class formulas for Z(np) with n=4,5,...,13 under the stated prime conditions. Exact statements, including source discrepancies, are in Proofs.

[p. 112] Lemmas 4.2.26–4.2.30 give the complete printed residue cases for Z(16p), Z(32p), Z(24p), Z(48p), Z(96p), respectively (prime bounds and source discrepancies in Proofs).

[p. 124] **Theorem 4.2.1.** Let p,q be primes with q>p; let g=q-p. Then Z(pq)=min{p(qk+1)/g, q(pk-1)/g}, where both pk+1 and pk-1 are divisible by g. [note: retained as printed; see Proofs for inconsistencies.]

[p. 124] **Theorem 4.2.2.** Let p,q be primes with q>p>=5. Then Z(pq)=min{qy_0-1, px_0-1}, where y_0=min{y: x,y in Z^+, qy-px=1}, x_0=min{x: x,y in Z^+, px-qy=1}.

[p. 126] Corollaries 4.2.3–4.2.18 evaluate Z(pq) when q=kp+ℓ or q=(k+1)p-ℓ for ℓ=1,...,8, with the respective prime and integer bounds. Exact formulas (including the inconsistencies in the source) are in Proofs.

[p. 139] §4.3: the dual Z_*(n)=max{m: m in Z^+, T(m) | n} satisfies 1<=Z_*(n)<=(sqrt(1+8n)-1)/2, Z(n)>=Z_*(n), and Z_*(p^k)=2 for p=3, 1 for odd prime p!=3, k>=1. Every solution of Z(n)=Z_*(n) is n=k(k+1)/2,k>=1; infinitely many exist (Lemmas 4.3.1.1–4.3.1.6, Corollaries 4.3.1.1–4.3.1.2).

[p. 141] Additive analogues Z_S(x)=min{m: m in Z^+, x<=T(m)}, x>0; Z_(S*)(x)=max{m: m in Z^+, T(m)<=x}, x>=1. Z_(S*)(x)=floor((sqrt(8x+1)-1)/2); the interval and asymptotic formulas and triangular-equality claims are in §4.3.2.

[p. 143] §4.4: Lemmas 4.4.1–4.4.8 concern fixed points, unbounded differences and ratios, and infinite families for Z(kn)=n and n=kZ(n); Lemmas 4.4.9–4.4.17 and Corollaries 4.4.1–4.4.2 concern series, limits and zeta-function identities. Statements are preserved as printed, including inconsistencies (e.g. Lemmas 4.4.1, 4.4.17(2)).

[p. 151] **Lemma 4.4.18.** Z(n)>d(n) for every integer n>120. **Corollary 4.4.3.** Z(n)=d(n) only for n=1,3,10; Z(n)<d(n) only for n=6,36,120; Z(n)>d(n) for any integer n!=1,3,6,10,36,120.

[p. 154] **Lemma 4.4.21.** Z(n)+d(n)=n has only solution n=56. Lemmas 4.4.19–4.4.20 assert infinitely many solutions of Z(n)=φ(n) and Z(n)+φ(n)=n. Corollaries 4.4.4–4.4.5 assert Z(n)+φ(n)>d(n) for all integers n>=1 and no equality.

[p. 156] **Lemma 4.4.22.** The only solutions of Z(n)=σ(n) are n=2^k,k>=1 (source explicitly notes an incomplete dependency). Lemmas 4.4.23–4.4.33 concern triangular values, relations with S(n), square products, a claimed limit and irrationality of a concatenation. Exact statements, proofs, numerical cases and source discrepancies are in Proofs.

[p. 161] §4.5 contains the author's remarks, conjectures, questions, and problem; see the numbered blocks and Remarks. Their status is the source's, not a claim about subsequent research.

## Notation

[p. 90]
- Z^+: positive integers.
- T(m)=m(m+1)/2, m in Z^+, the m-th triangular number.
- Z(n): pseudo Smarandache function; m_0=Z(n), T(m_0)=kn with k in Z^+.
- S(n): Smarandache function (the chapter contrasts it with Z(n)).
- p: prime where specified; k: integer with the range in each statement.
- [p. 115] d(n): divisor function; φ(n): Euler's phi function.
- [p. 124] p,q: distinct primes in theorems for Z(pq); g=q-p; x,y: positive integers in qy-px=1 or px-qy=1; x_0,y_0: least values as defined in Theorem 4.2.2.
- [p. 125] q=kp+ℓ, integer k>=1, 1<=ℓ<=p-1 (Remark 4.2.2).

- [p. 139] Z_*(n): dual pseudo Smarandache function; largest positive triangular index whose triangular number divides n.
- [p. 141] Z_S(x), Z_(S*)(x): additive analogues, respectively least positive index with T(m)>=x and greatest positive index with T(m)<=x.
- [p. 142] [y]: integer part in Corollary 4.3.2.1; [x] instead denotes ceiling in Lemma 4.4.7 (p. 145).
- [p. 149] ζ(s): Riemann zeta function; ζ(s,α): Hurwitz zeta function (p. 150); I_k=(T(k-1),T(k)], J_k=[T(k),T(k+1)).
- [p. 151] f(p^α)=p^(α/2)/(α+1); α_i: prime exponents; σ(n): sum-of-divisors function (p. 156).
- [p. 165] Z^(-1)(m_0): inverse image of m_0; R: relation of equal Z-values; C(m_0): cardinality of Z^(-1)(m_0) (p. 166); Z^r(n): r-fold composition, not a power (p. 168).

## Proofs

### Chapter 4: definitions and elementary properties

[p. 90]

**Definition 4.1.** For any integer n>=1, the pseudo Smarandache function Z(n) is the least positive integer m such that 1+2+...+m=m(m+1)/2 is divisible by n:

Z(n)=min{m: m in Z^+, n | m(m+1)/2}; n>=1.

- T(m) strictly increases with m. The author concludes Z(n) is well-defined. [note: the text invokes strict increase here; existence is supplied by the divisibility used in Lemma 4.3.]
- Z(n)=m_0 iff both conditions hold:
(1) n | m_0(m_0+1)/2;
(2) n does not divide m(m+1)/2 for any m with 1<=m<=m_0-1.
- T(m_0)=m_0(m_0+1)/2=kn for some k in Z^+ <= Definition 4.1.
- m_0=(sqrt(1+8kn)-1)/2 <= positive root of the preceding quadratic; 1+8kn must be a perfect square.
- The least admissible k gives the least m_0 <= strict increase of T(m).
- Conversely, if k is the least integer such that 1+8kn is a perfect square, the corresponding positive root m_0 is the least integer satisfying n | m_0(m_0+1)/2; hence Z(n)=m_0.

[p. 91]

**Definition 4.2.** Z(n)=min_k{(sqrt(1+8kn)-1)/2: k in Z^+, 1+8kn is a perfect square}. This equivalent definition was pointed out in [2].

**Lemma 4.1.** Let p be prime. Let an integer m (>p) be divisible by p^k for some integer k>=1. Then p^k does not divide m+1 (and m-1).
- No proof supplied; the author describes the lemma as almost trivial.

**Lemma 4.2.** For any n in Z^+, Z(n)>=1. Moreover, (1) Z(n)=1 iff n=1; (2) Z(n)=2 iff n=3.
- Both "if" directions are immediate.
- (1) Z(n)=1 => n | 1 => n=1 <= Definition 4.1.
- (2) Z(n)=2 => n | 3 => n=3 <= Definition 4.1 and Z(1)=1.

**Lemma 4.3.** 3<=Z(n)<=2n-1 for all n>=4.
- T(m)=m(m+1)/2 strictly increases for m in Z^+, with T(2)=3.
- Z(n)=2 iff n=3 <= Lemma 4.2; thus Z(n)>=T(2)=3 for n>=4.
- n | T(2n-1) => Z(n)<=2n-1.

**Lemma 4.4.** Z(n)<=n-1 for any odd integer n>=3.
- n-1 even => n | T(n-1)=n(n-1)/2 => Z(n)<=n-1.

Unnumbered improvement of the lower bound: T(4)=10 => Z(n)>=5 for all n>=11.

**Lemma 4.5.** For any composite number n>=4, Z(n)>=max{Z(d): d | n}.
- Let Z(n)=m_0 in Z^+, so n | T(m_0)=m_0(m_0+1)/2 and m_0 is minimal.
- d | n => d | T(m_0) => Z(d)<=m_0.

**Lemma 4.6.** For any integer n>=4, Z(n)>=(sqrt(1+8n)-1)/2>sqrt(n).
- Minimum admissible k is >=1 in Definition 4.2; hence Z(n)>=(sqrt(1+8n)-1)/2>sqrt(n).

### 4.1 Some Preliminary Results

[p. 92]

**Lemma 4.1.1.** 6 | m(m+1)(m+2) for any m in Z^+; and 6 | (p^2-1) for any prime p>=5.
- 2 divides the product of two consecutive integers; 3 divides the product of three consecutive integers; (2,3)=1 => first claim.
- For p>=5 prime, 6 | (p-1)p(p+1); p is not divisible by 6, so 6 | (p-1)(p+1). [note: the proof uses the primality of p>=5 for the cancellation; the printed wording is "not divisible by 6".]

**Lemma 4.1.2.** For any integer k>=0, (1) 4 | (3^(2k)-1), (2) 4 | (3^(2k+1)+1).
- k=0 immediate in both cases; let k>=1.
- (1) 3^(2k)-1=(3^k-1)(3^k+1) <= factorization; the factors are even.
- (2) 3^(2k+1)+1=3(3^(2k)-1)+4 <= (1).

**Lemma 4.1.3.** For any integer k>=0, (1) 3 | (2^(2k)-1), (2) 3 | (2^(2k+1)+1).
- k=0 immediate in both cases; let k>=1.
- (1) 3 | (2^k-1)2^k(2^k+1) <= Lemma 4.1.1. Since 3 does not divide 2^k, 3 | (2^k-1)(2^k+1)=2^(2k)-1.
- (2) 2^(2k+1)+1=2(2^(2k)-1)+3 <= (1).

**Lemma 4.1.4.** For any integer k>=0, 5 | (2^(4k)-1).
- Induction for k>=1; k=1 immediate.
- 2^(4(k+1))-1=16(2^(4k)-1)+15 => divisibility at k+1 <= induction hypothesis.

**Lemma 4.1.5.** For any integer k>=0, 7 | (2^(3k)-1).
- k=1 immediate; assume the claim at k.
- 2^(3(k+1))-1=8(2^(3k)-1)+7 => divisibility at k+1 <= induction hypothesis.

[p. 93]

**Lemma 4.1.6.** For any integer k>=0, (1) 11 | (2^(5(2k+1))+1), (2) 11 | (2^(10k)-1).
- k=0 immediate in both cases; let k>=1.
- (1) k=1 can be checked; induction step:
  2^(5(2k+3))+1=2^10[2^(5(2k+1))+1]-(2^5+1)(2^5-1).
  Hence the claim at k+1 <= induction hypothesis.
- (2) 2^(10k)-1=(2^(5k)-1)(2^(5k)+1) => claim, by (1) as cited in the source. [note: no separate argument for even k is given in this factorization step.]

**Lemma 4.1.7.** For any integer k>=0, (1) 13 | (2^(6(2k+1))+1), (2) 13 | (2^(12k)-1).
- k=0 immediate in both cases; let k>=1.
- (1) k=1 immediate; induction step:
  2^(6(2k+3))+1=2^12[2^(6(2k+1))+1]-(2^6+1)(2^6-1).
  Hence the claim at k+1 <= induction hypothesis. [note: the printed equation has an unmatched parenthesis.]
- (2) 2^(12k)-1=(2^(6k)-1)(2^(6k)+1) => claim, by (1) as cited in the source. [note: no separate argument for even k is given.]

**Lemma 4.1.8.** For any integer k>=0, (1) 17 | (2^(4(2k+1))+1), (2) 17 | (2^(8k)-1).
- k=0 immediate in both cases; let k>=1.
- (1) k=1 immediate; induction step:
  2^(4(2k+3))+1=2^8[2^(4(2k+1))+1]-(2^4+1)(2^4-1).
  Hence the claim at k+1 <= induction hypothesis. [note: the printed equation has an unmatched parenthesis.]
- (2) 2^(8k)-1=(2^(4k)-1)(2^(4k)+1) => claim, by (1) as cited in the source. [note: no separate argument for even k is given.]

**Lemma 4.1.9.** For any integer k>=0, (1) 19 | (2^(9(2k+1))+1), (2) 19 | (2^(18k)-1).
- k=0 immediate in both cases; let k>=1.
- (1) k=1 immediate; the printed induction step is:
  2^(4(2k+3))+1=2^8[2^(4(2k+1))+1]-(2^4+1)(2^4-1).
  The author concludes validity at k+1.
- (2) The printed factorization is 2^(8k)-1=(2^(4k)-1)(2^(4k)+1); the author invokes (1).
- [note: both displayed equations repeat Lemma 4.1.8's exponents 4 and 8, not the 9 and 18 of Lemma 4.1.9. The source proof therefore does not establish the stated result as written.]

**Lemma 4.1.10.** For any integer k>=0, 31 | (2^(5k)-1).
- Induction for k>=1; k=1 immediate.
- The printed induction step is 2^(5(k+1))-1=32(2^(4k)-1)+31; the author concludes validity at k+1.
- [note: the source prints 4k on the right, whereas the statement uses 5k. The displayed equality is not valid as written.]

### 4.2 Some Explicit Expressions for Z(n)

[p. 94] Lemmas 4.2.1–4.2.3 give Z(k(k+1)/2), Z(2^k), Z(p^k); 4.2.4–4.2.5 give Z(np), Z(np^2) for particular n. Lemmas 4.2.6–4.2.15 treat Z(p*2^k), Z(2p^k), Z(3p^k). The following formulas are recorded as printed, including inconsistent cases. The proofs repeatedly establish divisibility of a proposed minimizer and assert minimality; where no comparison with smaller candidates is given, that argument is not supplied in the source.

**Lemma 4.2.1.** Z(k(k+1)/2)=k for any k in Z^+.
- k(k+1)=m(m+1) iff k=m (positive indices) => result.

**Lemma 4.2.2.** For any k in Z^+, Z(2^k)=2^(k+1)-1.
(1) Z(2^k)=min{m: 2^k | m(m+1)/2}=min{m: 2^(k+1) | m(m+1)}.
- Exactly one of m,m+1 is even; 2^(k+1) divides that one.
- The printed proof concludes the minimum in (1) is 2^(k+1). [note: missing -1 in proof, present in statement.]

**Lemma 4.2.3.** For any prime p>=3 and any k in Z^+, Z(p^k)=p^k-1.
(2) Z(p^k)=min{m: p^k | m(m+1)/2}=min{m: 2*p^k | m(m+1)}.
- p^k divides exactly one of m,m+1 <= Lemma 4.1.
- The source says 2 divides the other, so the minimum in (2) is p^k-1. [note: a multiple of an odd prime power can also be even; the asserted parity implication is not general.]

**Lemma 4.2.4.** If p>=3 is prime and n>=2 is an integer not divisible by p, then:
- Z(np)=p-1 if 2n | (p-1);
- Z(np)=p if 2n | (p+1).

(3) Z(np)=min{m: np | m(m+1)/2}=min{m: 2np | m(m+1)}.
- p divides exactly one of m,m+1 <= Lemma 4.1. Minimum p-1 or p according as 2n divides p-1 or p+1.

[p. 95]

**Corollary 4.2.1.** Let p be an odd prime.
(1) For p>=3, Z(2p)=p-1 if 4 | (p-1), p if 4 | (p+1).
(2) For p>=5, Z(3p)=p-1 if 3 | (p-1), p if 3 | (p+1).
- (1) p=4a+1 or 4a+3, integer a>=1 (as printed) => Lemma 4.2.4. [note: a>=1 excludes p=3.]
- (2) p=3a+1 or 3a+2, integer a>=1; 2 divides both p-1 and p+1 => Lemma 4.2.4.

**Lemma 4.2.5.** If p>=3 is prime and n is an integer not divisible by p, then:
- Z(np^2)=p^2-1 if 2n | (p^2-1);
- Z(np^2)=p^2 if 2n | (p^2+1).

(4) Z(np^2)=min{m: np^2 | m(m+1)/2}=min{m: 2np^2 | m(m+1)}.
- p^2 divides exactly one of m,m+1 <= Lemma 4.1; the source says 2n must divide the other.
- If 2n | (p^2-1), minimum p^2-1; if 2n | (p^2+1), the printed proof concludes minimum p^2+1. [note: the second conclusion differs from the stated p^2; the assertion about 2n need not hold for general candidates.]

**Corollary 4.2.2.** Let p be an odd prime.
(1) Z(2p^2)=p^2-1, for p>=3;
(2) Z(3p^2)=p^2-1, for p>=5.
- (1) 4 | (p-1)(p+1)=p^2-1 => Lemma 4.2.5.
- (2) 6 | (p^2-1) <= Lemma 4.1.1 => Lemma 4.2.5.

**Remark 4.2.1.** Z(2p)!=3(p-1)=Z(2)Z(p) for any odd prime p; Z(3p^2)=p^2-1!=Z(2p^2)+Z(p^2) for any prime p>=5. Hence Z(n) is neither multiplicative nor additive.

Z(p*2^k), fixed prime p>=3, depends on the form of k. Lemmas 4.2.6–4.2.7 are due to Ashbacher [3]; Lemma 4.2.8 also appears in Ibstedt [4], with a different proof.

[p. 96]

**Lemma 4.2.6.** For any integer k>=1, Z(3*2^k)=2^(k+1)-1 if k odd, 2^(k+1) if k even.
(5) Z(3*2^k)=min{m: 3*2^k | m(m+1)/2}=min{m: 3*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 3 divides the other in the candidates considered.
- Case (1), k=2a+1, integer a>=0: 3 | (2^(2a+1)+1)=(2^k+1) <= Lemma 4.1.3(2); 3 | (2^(k+1)-1) <= Lemma 4.1.3(1); hence 3*2^(k+1) | 2^(k+1)(2^(k+1)-1) => minimum 2^(k+1)-1.
- Case (2), k=2a, integer a>=1: 3 | (2^(2a)-1)=(2^k-1) <= Lemma 4.1.3(1); 3 | (2^(k+1)+1) => 3*2^(k+1) | 2^(k+1)(2^(k+1)+1) => minimum 2^(k+1).

**Lemma 4.2.7.** For any integer k>=1, Z(5*2^k) equals 2^(k+2) if 4 | k; 2^(k+1) if 4 | (k-1); 2^(k+2)-1 if 4 | (k-2); 2^(k+1)-1 if 4 | (k-3).
(6) Z(5*2^k)=min{m: 5*2^k | m(m+1)/2}=min{m: 5*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 5 divides the other.
- Case (1), k=4a, integer a>=1: 5 | (2^(4a)-1)=(2^k-1) <= Lemma 4.1.4; 2^(k+2)+1=4(2^k-1)+5 => 5 | (2^(k+2)+1) => 5*2^(k+1) | 2^(k+2)(2^(k+2)+1) => minimum 2^(k+2).
- Case (2), k=4a+1, integer a>=0: 5 | (2^(4a)-1)=(2^(k-1)-1); 2^(k+1)+1=4(2^(k-1)-1)+5=4(2^(4a)-1)+5 => 5*2^(k+1) | 2^(k+1)(2^(k+1)+1) => minimum 2^(k+1).
[p. 97]
- Case (3), k=4a+2, integer a>=0: 2^(k+2)-1=16(2^(k-2)-1)+15, 5 | (2^(4a)-1)=(2^(k-2)-1) <= Lemma 4.1.4 => 5 | (2^(k+2)-1) => 5*2^(k+1) | 2^(k+2)(2^(k+2)-1) => minimum 2^(k+2)-1.
- Case (4), k=4a+3, integer a>=0: 2^(k+1)-1=16(2^(k-3)-1)+15, 5 | (2^(4a)-1)=(2^(k-3)-1) <= Lemma 4.1.4 => 5 | (2^(k+1)-1) => 5*2^(k+1) | 2^(k+1)(2^(k+1)-1) => minimum 2^(k+1)-1.

**Lemma 4.2.8.** For any integer k>=1, Z(7*2^k) equals 3*2^(k+1) if 3 | k; 2^(k+2)-1 if 3 | (k-1); 2^(k+1)-1 if 3 | (k-2).
(7) Z(7*2^k)=min{m: 7*2^k | m(m+1)/2}=min{m: 7*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 7 divides the other.
- Case (1), k=3a, integer a>=1: 7 | (2^(3a)-1)=(2^k-1) <= Lemma 4.1.5; 3*2^(k+1)+1=6(2^k-1)+7 => 7*2^(k+1) | 3*2^(k+1)(3*2^(k+1)+1) => minimum 3*2^(k+1).
- Case (2), k=3a+1, integer a>=0: 7 | (2^(k+2)-1)=8(2^(k-1)-1)+7=8(2^(3a)-1)+7 <= Lemma 4.1.5 => 7*2^(k+1) | 2^(k+2)(2^(k+2)-1) => minimum 2^(k+2)-1.
- Case (3), k=3a+2, integer a>=0: 7 | (2^(k+1)-1)=8(2^(k-2)-1)+7=8(2^(3a)-1)+7 <= Lemma 4.1.5 => 7*2^(k+1) | 2^(k+1)(2^(k+1)-1) => minimum 2^(k+1)-1.

[p. 98]

**Lemma 4.2.9.** For any integer k>=1, Z(11*2^k) equals the respective entry in the following list, for 10 | (k-r), r=0,1,...,9 in order:
- 5*2^(k+1), 3*2^(k+1)-1, 2^(k+3), 2^(k+2), 2^(k+1), 5*2^(k+1)-1, 3*2^(k+1), 2^(k+3)-1, 2^(k+2)-1, 2^(k+1)-1.

(8) Z(11*2^k)=min{m: 11*2^k | m(m+1)/2}=min{m: 11*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 11 divides the other. Cases below give divisibility by 11 of the indicated neighbor, hence the claimed minimum in (8) (source's inference). k=10a+r, a integer >=1 for r=0, >=0 otherwise.
- Case (1), r=0: 11 | (2^(10a)-1)=(2^k-1) <= Lemma 4.1.6(2); 11 | (5*2^(k+1)+1)=10(2^k-1)+11.
- Case (2), r=1: 11 | (3*2^(k+1)-1)=12(2^(k-1)-1)+11 <= Lemma 4.1.6(2).
- Case (3), r=2: 2^(k+3)=2^(10a+5)=(2^(10a)-1)(2^5+1)+(2^5+1)-(2^(10a)-1)-1 => 11 | (2^(k+3)+1) <= Lemma 4.1.6.
- Case (4), r=3: 2^(k+2)=2^(10a+5) => 11 | (2^(k+2)+1).
- Case (5), r=4: 2^(k+1)=2^(10a+5) => 11 | (2^(k+1)+1).
[p. 99]
- Case (6), r=5: 5*2^(k+1)-1=10(2^(10a+5)+1)-11 => 11 | (5*2^(k+1)-1).
- Case (7), r=6: 3*2^(k+1)+1=12(2^(10a+5)+1)-11 => 11 | (3*2^(k+1)+1).
- Case (8), r=7: 2^(k+3)=2^(10(a+1)) => 11 | (2^(k+3)-1).
- Case (9), r=8: 2^(k+2)=2^(10(a+1)) => 11 | (2^(k+2)-1).
- Case (10), r=9: 2^(k+1)=2^(10(a+1)) => 11 | (2^(k+1)-1).

**Lemma 4.2.10.** For any integer k>=1, Z(13*2^k) equals the respective entry for 12 | (k-r), r=0,1,...,11 in order:
- 3*2^(k+2), 3*2^(k+1), 5*2^(k+1)-1, 2^(k+3), 2^(k+2), 2^(k+1), 3*2^(k+2)-1, 3*2^(k+1)-1, 5*2^(k+1), 2^(k+3)-1, 2^(k+2)-1, 2^(k+1)-1.

(9) Z(13*2^k)=min{m: 13*2^k | m(m+1)/2}=min{m: 13*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 13 divides the other. The 12 cases k=12a+r (a integer >=1 for r=0,5 as printed, >=0 otherwise) assert minimality after checking divisibility as follows.
- Case (1), r=0: 13 | (2^(12a)-1)=(2^k-1) <= Lemma 4.1.7(2); 3*2^(k+2)+1=12(2^k-1)+13 => 13 | (3*2^(k+2)+1).
[p. 100]
- Case (2), r=1: 13 | (3*2^(k+1)+1)=12(2^(k-1)-1)+13 <= Lemma 4.1.7(2).
- Case (3), r=2: 5*2^(k+1)-1=40(2^(k-2)-1)+39 => 13*2^(k+1) | (5*2^(k+1))(5*2^(k+1)-1).
- Case (4), r=3: 2^(k+3)=2^(12a+6)=(2^(12a)-1)(2^6+1)+(2^6+1)-(2^(12a)-1)-1 => 13 | (2^(k+3)+1) <= Lemma 4.1.7.
- Case (5), r=4: 2^(k+2)=2^(12a+6) => 13 | (2^(k+2)+1).
- Case (6), r=5: 2^(k+1)+1=2^(12a+6)+1 => 13 | (2^(k+1)+1). [note: proof's a>=1 excludes k=5.]
- Case (7), r=6: 3*2^(k+2)-1=12(2^(12a+6)+1)-13 => 13 | (3*2^(k+2)-1).
- Case (8), r=7: 3*2^(k+1)-1=12(2^(12a+6)+1)-13 => 13 | (3*2^(k+1)-1).
- Case (9), r=8: 5*2^(k+1)+1=40(2^(12a+6)+1)-39 => 13 | (5*2^(k+1)+1).
- Case (10), r=9: 2^(k+3)-1=2^(12(a+1))-1 => 13 | (2^(k+3)-1) <= Lemma 4.1.7(2).
- Case (11), r=10: 2^(k+2)-1=2^(12(a+1))-1 => 13 | (2^(k+2)-1) => printed conclusion Z(11*2^k)=2^(k+2)-1. [note: 11 printed in proof instead of 13.]
- Case (12), r=11: 13 | (2^(k+1)-1) => result.

[p. 101]

**Lemma 4.2.11.** For any integer k>=1, Z(17*2^k) equals the respective entry for 8 | (k-r), r=0,1,...,7 in order:
- 2^(k+4), 2^(k+3), 2^(k+2), 2^(k+1), 2^(k+4)-1, 2^(k+3)-1, 2^(k+2)-1, 2^(k+1)-1.

(10) Z(17*2^k)=min{m: 17*2^k | m(m+1)/2}=min{m: 17*2^(k+1) | m(m+1)}.
- 2^(k+1) divides one of m,m+1; 17 divides the other. The 8 cases k=8a+r (integer a>=1 for r=0, >=0 otherwise):
- Case (1), r=0: 17 | (2^(8a)-1)=(2^k-1) <= Lemma 4.1.8(2); 2^(k+4)+1=16(2^k-1)+17 => 17 | (2^(k+4)+1) => 17*2^(k+4) | 2^(k+4)(2^(k+4)+1) => minimum 2^(k+4).
- Case (2), r=1: 17 | (2^(k+3)+1)=16(2^(8a)-1)+17=16(2^(k-1)-1)+17 <= Lemma 4.1.8(2).
- Case (3), r=2: 2^(k+1)=2^(8a+3); 2^(k+2)=2^(8a+4)=(2^(8a)-1)(2^4+1)+(2^4+1)-(2^(8a)-1)-1 => 17 | (2^(k+2)+1) <= Lemma 4.1.8 => result.
- Case (4), r=3: 2^(k+1)=2^(8a+4) => 17 | (2^(k+1)+1).
- Case (5), r=4: 2^(k+1)=2^(8a+5); 2^(k+4)-1=16(2^(8a+4)+1)-17 => 17 divides it.
- Case (6), r=5: 17 | (2^(k+3)-1)=16(2^(8a+4)+1)-17.
- Case (7), r=6: 2^(k+2)-1=2^(8(a+1))-1 => 17 divides it.
- Case (8), r=7: 17 | (2^(k+1)-1)=2^(8(a+1))-1.

[p. 102] For arbitrary odd prime p the number of cases may be large; Z(19*2^k) needs 18 cases. The following two proofs are outlines in the paper.

**Lemma 4.2.12.** For any integer k>=1, Z(19*2^k) equals the respective entry for 19 | (k-r), r=0,1,...,17 in order (19 is printed in every condition):
- 9*2^(k+1), 5*2^(k+1)-1, 3*2^(k+3)-1, 3*2^(k+2)-1, 3*2^(k+1)-1, 2^(k+4), 2^(k+3), 2^(k+2), 2^(k+1), 9*2^(k+1)-1, 5*2^(k+1), 3*2^(k+3), 3*2^(k+2), 3*2^(k+1), 2^(k+4)-1, 2^(k+3)-1, 2^(k+2)-1, 2^(k+1)-1.

- Z(19*2^k)=min{m: 19*2^k | m(m+1)/2}=min{m: 19*2^(k+1) | m(m+1)}.
- [note: proof splits k=18a+r, not 19a+r; printed statement leaves residue 18 uncovered. Preserve the discrepancy.]
- Cases k=18a+r (integer a>=1 for r=0, >=0 otherwise), deriving the claimed values from the following divisibilities:
- Case (1), r=0: 19 | (9*2^(k+1)+1)=18(2^(18a)-1)+19 <= Lemma 4.1.9(2).
- Case (2), r=1: 19 | (5*2^(k+1)-1)=20(2^(18a)-1)+19.
- Case (3), r=2: 19 | (12*2^(k+1)-1)=96(2^(18a)-1)+95.
- Case (4), r=3: 19 | (6*2^(k+1)-1)=96(2^(18a)-1)+95.
- Case (5), r=4: 19 | (3*2^(k+1)-1)=96(2^(18a)-1)+95.
- Case (6), r=5: 19 | (8*2^(k+1)+1)=512(2^(18a)-1)+513.
[p. 103]
- Case (7), r=6: 19 | (4*2^(k+1)+1)=512(2^(18a)-1)+513.
- Case (8), r=7: 19 | (2*2^(k+1)+1)=512(2^(18a)-1)+513.
- Case (9), r=8: 2^(k+1)=2^(18a+9)=(2^(18a)-1)(2^9+1)+(2^9+1)-(2^(18a)-1)-1 => 19 | (2^(k+1)+1) <= Lemma 4.1.9(1).
- Case (10), r=9: 19 | (9*2^(k+1)-1)=18(2^(18a+9)+1)-19.
- Case (11), r=10: 19 | (5*2^(k+1)+1)=20(2^(18a+9)+1)-19.
- Case (12), r=11: 19 | (12*2^(k+1)+1)=96(2^(18a+9)+1)-95.
- Case (13), r=12: 19 | (6*2^(k+1)+1)=96(2^(18a+9)+1)-95.
- Case (14), r=13: 19 | (3*2^(k+1)+1)=96(2^(18a+9)+1)-95.
- Case (15), r=14: 19 | (2^(k+4)-1)=2^(18(a+1))-1.
- Case (16), r=15: 19 | (2^(k+3)-1)=2^(18(a+1))-1.
- Case (17), r=16: 19 | (2^(k+2)-1)=2^(18(a+1))-1.
- Case (18), r=17: 19 | (2^(k+1)-1)=2^(18(a+1))-1.

**Lemma 4.2.13.** For any integer k>=1, Z(31*2^k) is printed as:
- 15*2^(k+1) if 5 | k;
- 2^(k+4)-1 if 5 | (k-1);
- 2^(k+3)-1 if 5 | (k-2);
- 2^(k+2)-1 if 5 | (k-3);
- 2^(k+2)-1 if 5 | (k-3).

[note: duplicate fourth and fifth rows, no case 5 | (k-4). The proof gives the latter separately.]
- Z(31*2^k)=min{m: 31*2^k | m(m+1)/2}=min{m: 31*2^(k+1) | m(m+1)}.
- Five cases k=5a+r (integer a>=1 for r=0, >=0 otherwise):
- Case (1), r=0: 31 | (15*2^(k+1)+1)=30(2^(5a)-1)+31 <= Lemma 4.1.10 => Z(31*2^k)=15*2^(k+1).
- Case (2), r=1: 31 | (8*2^(k+1)-1)=32(2^(5a)-1)+31 => Z(31*2^k)=2^(k+4)-1.
[p. 104]
- Case (3), r=2: 2^(k+1)=8(2^(5a)-1)+8 => 31 | (4*2^(k+1)-1) => Z(31*2^k)=2^(k+3)-1.
- Case (4), r=3: 31 | (2*2^(k+1)-1)=32(2^(5a)-1)+31 => Z(31*2^k)=2^(k+2)-1.
- Case (5), r=4: 31 | (2^(k+1)-1)=2^(5(a+1))-1 => Z(31*2^k)=2^(k+1)-1.

**Lemma 4.2.14.** If p>=3 is prime and k>=3 an integer, then Z(2p^k)=p^k if 4 | (p+1) and k odd, p^k-1 otherwise.
- Z(2p^k)=min{m: 2p^k | m(m+1)/2}=min{m: 4p^k | m(m+1)}.
- Case 1: p=4a+1 for integer a>=1. p^k=(4a+1)^k=(4a)^k+binom(k,1)(4a)^(k-1)+...+binom(k,k-1)(4a)+1 => 4 | (p^k-1) => Z(2p^k)=p^k-1.
- Case 2: p=4a+3 for integer a>=1. p^k=(4a+3)^k=(4a)^k+binom(k,1)(4a)^(k-1)*3+...+binom(k,k-1)(4a)*3^(k-1)+3^k.
  - (1) k>=2 even: 4 | (3^k-1) <= Lemma 4.1.2 => 4 | (p^k-1) => Z(2p^k)=p^k-1.
  - (2) k>=3 odd: 4 | (3^k+1) <= Lemma 4.1.2 => 4 | (p^k+1) => Z(2p^k)=p^k.
- [note: proof's a>=1 in Case 2 excludes p=3.]

**Lemma 4.2.15.** If p>=5 is prime and k>=3 an integer, then Z(3p^k)=p^k if 3 | (p+1) and k odd, p^k-1 otherwise.
- Z(3p^k)=min{m: 3p^k | m(m+1)/2}=min{m: 6p^k | m(m+1)}.
- Case 1: p=3a+1 for integer a>=1. p^k=(3a+1)^k=(3a)^k+binom(k,1)(3a)^(k-1)+...+binom(k,k-1)(3a)+1 => 3 | (p^k-1) => Z(3p^k)=p^k-1.
- Case 2: p=3a+2 for integer a>=1. p^k=(3a+2)^k=(3a)^k+binom(k,1)(3a)^(k-1)*2+...+binom(k,k-1)(3a)*2^(k-1)+2^k.
  - (1) k>=2 even: 3 | (2^k-1) <= Lemma 4.1.3 => 3 | (p^k-1) => Z(3p^k)=p^k-1.
  - (2) k>=3 odd: 3 | (2^k+1) <= Lemma 4.1.3 => 3 | (p^k+1) => Z(3p^k)=p^k.

[p. 105] Lemmas 4.2.16–4.2.25 give expressions for Z(4p), Z(5p), Z(6p), Z(7p), Z(8p), Z(9p), Z(10p), Z(11p), Z(12p), Z(13p), respectively.

**Lemma 4.2.16.** If p>=3 is prime, Z(4p) is:
- p-1 if 8 | (p-1);
- p if 8 | (p+1);
- 3p-1 if 8 | (3p-1);
- 3p if 8 | (3p+1).

- Z(4p)=min{m: 4p | m(m+1)/2}=min{m: 8p | m(m+1)}; p divides exactly one of m,m+1.
- Case (1): p=8a+1, integer a>=1; 8 | (p-1) => Z(4p)=p-1 <= Lemma 4.2.4.
- Case (2): p=8a+7, integer a>=0; 8 | (p+1) => Z(4p)=p <= Lemma 4.2.4.
- Case (3): p=8a+3, integer a>=0; 8 | (3p-1)=8(3a+1) => Z(4p)=3p-1.
- Case (4): p=8a+5, integer a>=0; 8 | (3p+1)=8(3a+2) => Z(4p)=3p.

**Lemma 4.2.17.** If p=3 or p>=7 is prime, Z(5p) is:
- p-1 if 10 | (p-1);
- p if 10 | (p+1);
- 2p-1 if 5 | (2p-1);
- 2p if 5 | (2p+1).

(11) Z(5p)=min{m: 5p | m(m+1)/2}=min{m: 10p | m(m+1)}.
- p divides one of m,m+1, 5 the other. Lemma 4.2.4 gives minima p-1 and p if 10 divides p-1 and p+1 respectively.
- Case (1): last digit of prime p is 1 => 10 | (p-1) => Z(5p)=p-1.
- Case (2): last digit 9 => 10 | (p+1) => Z(5p)=p.
- Case (3): last digit 3 => 5 | (2p-1) => 10p | 2p(2p-1) => minimum in (11) is 2p-1.
- Case (4): last digit 7 => 5 | (2p+1) => Z(5p)=2p.

[p. 106]

**Lemma 4.2.18.** If p>=5 is prime, Z(6p) is:
- p-1 if 12 | (p-1);
- p if 12 | (p+1);
- 3p if 12 | (p-5);
- 3p-1 if 12 | (p-7).

- Z(6p)=min{m: 6p | m(m+1)/2}=min{m: 12p | m(m+1)}; p divides exactly one of m,m+1.
- Case (1): p=12a+1, integer a>=1; 12 | (p-1) => Z(6p)=p-1 <= Lemma 4.2.4.
- Case (2): p=12a+11, integer a>=0; 12 | (p+1) => Z(6p)=p <= Lemma 4.2.4.
- Case (3): p=12a+5, integer a>=0; 4 | (3p+1)=4(9a+4) => 12p | 3p(3p+1) => Z(6p)=3p.
- Case (4): p=12a+7, integer a>=0; 4 | (3p-1)=4(9a+5) => Z(6p)=3p-1.

**Lemma 4.2.19.** If p>=3 with p!=7 is prime, Z(7p) is:
- p-1 if 7 | (p-1);
- p if 7 | (p+1);
- 3p if 7 | (3p+1);
- 3p-1 if 7 | (3p-1);
- 2p if 7 | (2p+1);
- 2p-1 if 7 | (2p-1).

- Z(7p)=min{m: 7p | m(m+1)/2}=min{m: 14p | m(m+1)}; p divides exactly one of m,m+1, 7 divides the other.
- Case (1): p=7a+1, integer a>=1; 7 | (p-1) => Z(7p)=p-1 <= Lemma 4.2.4.
- Case (2): p=7a+6, integer a>=1; 7 | (p+1) => Z(7p)=p <= Lemma 4.2.4.
- Case (3): p=7a+2, integer a>=1; 7 | (3p+1)=7(3a+1) => 7p | 3p(3p+1) => Z(7p)=3p.
[p. 107]
- Case (4): p=7a+5, integer a>=0; 7 | (3p-1), 2 | (3p-1) => 14p | 3p(3p-1) => Z(7p)=3p-1.
- Case (5): p=7a+3, integer a>=0; 7 | (2p+1)=7(2a+1) => Z(7p)=2p.
- Case (6): p=7a+4, integer a>=1; 7 | (2p-1)=7(2a+1) => Z(7p)=2p-1.

**Lemma 4.2.20.** For any prime p>=3, Z(8p) is:
- p-1 if 16 | (p-1);
- p if 16 | (p+1);
- 5p if 16 | (5p+1);
- 5p-1 if 16 | (5p-1);
- 3p if 16 | (3p+1);
- 3p-1 if 16 | (3p-1);
- 7p-1 if 16 | (7p-1);
- 7p if 16 | (7p+1).

- Z(8p)=min{m: 8p | m(m+1)/2}=min{m: 16p | m(m+1)}; p divides exactly one of m,m+1.
- Case (1): p=16a+1, integer a>=1; 16 | (p-1) => Z(8p)=p-1 <= Lemma 4.2.4.
- Case (2): p=16a+15, integer a>=1; 16 | (p+1) => Z(8p)=p <= Lemma 4.2.4.
- Case (3): p=16a+3, integer a>=0; 16 | (5p+1) => 16p | 5p(5p+1) => Z(8p)=5p.
- Case (4): p=16a+13, integer a>=0; 16 | (5p-1)=16(5a+4) => Z(8p)=5p-1.
- Case (5): p=16a+5, integer a>=0; 16 | (3p+1)=16(3a+1) => Z(8p)=3p.
- Case (6): p=16a+11, integer a>=0; 16 | (3p-1)=16(3a+2) => Z(8p)=3p-1.
- Case (7): p=16a+7, integer a>=0; 16 | (7p-1)=16(7a+3) => Z(8p)=7p-1.
- Case (8): p=16a+9, integer a>=1; 16 | (7p+1)=16(7a+4) => Z(8p)=7p.

[p. 108]

**Lemma 4.2.21.** For any prime p>=5, Z(9p) is:
- p-1 if 18 | (p-1);
- p if 18 | (p+1);
- 2p-1 if 9 | (2p-1);
- 2p if 9 | (2p+1);
- 4p-1 if 9 | (4p-1);
- 4p if 9 | (4p+1).

- Z(9p)=min{m: 9p | m(m+1)/2}=min{m: 18p | m(m+1)}.
- Case (1): p=18a+1, integer a>=1; 18 | (p-1) => Z(9p)=p-1 <= Lemma 4.2.4.
- Case (2): p=18a+17, integer a>=0; 18 | (p+1) => Z(9p)=p <= Lemma 4.2.4.
- Case (3): p=18a+5, integer a>=0; 2p-1=9(4a+1) => 18p | 2p(2p-1) => Z(9p)=2p-1.
- Case (4): p=18a+13, integer a>=0; 9 | (2p+1)=9(4a+3) => Z(9p)=2p.
- Case (5): p=18a+7, integer a>=0; 9 | (4p-1)=9(8a+3) => 18p | 4p(4p-1) => Z(9p)=4p-1.
- Case (6): p=18a+11, integer a>=0; 9 | (4p+1)=9(8a+5) => Z(9p)=4p.

**Lemma 4.2.22.** For any prime p>=3 with p!=5, Z(10p) is:
- p-1 if 20 | (p-1);
- p if 20 | (p+1);
- 5p if 20 | (p-3);
- 5p-1 if 20 | (p+3);
- 3p-1 if 20 | (p-7);
- 3p if 20 | (p+7);
- 4p-1 if 20 | (p-9);
- 4p if 20 | (p+9).

- Z(10p)=min{m: 10p | m(m+1)/2}=min{m: 20p | m(m+1)}.
- Case (1): p=20a+1, integer a>=1; 20 | (p-1) => Z(10p)=p-1 <= Lemma 4.2.4.
- Case (2): p=20a+19, integer a>=0; 20 | (p+1) => Z(10p)=p <= Lemma 4.2.4.
[p. 109]
- Case (3): p=20a+3, integer a>=0; 4 | (5p+1)=4(25a+4) => 20p | 5p(5p+1) => Z(10p)=5p.
- Case (4): p=20a+17, integer a>=0; 4 | (5p-1)=4(25a+21) => Z(10p)=5p-1.
- Case (5): p=20a+7, integer a>=0; 20 | (3p-1)=20(3a+1) => Z(10p)=3p-1.
- Case (6): p=20a+13, integer a>=0; 20 | (3p+1)=20(3a+2) => Z(10p)=3p.
- Case (7): p=20a+9, integer a>=1; 5 | (4p-1)=5(16a+7) => 20p | 4p(4p-1) => Z(10p)=4p-1.
- Case (8): p=20a+11, integer a>=0; 5 | (4p+1)=5(16a+9) => Z(10p)=4p.

**Lemma 4.2.23.** For any prime p>=3 with p!=11, Z(11p) is:
- p-1 if 11 | (p-1);
- p if 11 | (p+1);
- 5p if 11 | (5p+1);
- 5p-1 if 11 | (5p-1);
- 4p-1 if 11 | (4p-1);
- 4p if 11 | (4p+1);
- 3p-1 if 11 | (3p-1);
- 3p if 11 | (3p+1);
- 2p if 11 | (2p+1);
- 2p-1 if 11 | (2p-1).

- Z(11p)=min{m: 11p | m(m+1)/2}=min{m: 22p | m(m+1)}; p divides exactly one of m,m+1, 11 divides the other.
- Case (1): p=11a+1, integer a>=1; 11 | (p-1) => Z(11p)=p-1 <= Lemma 4.2.4.
- Case (2): p=11a+10, integer a>=1; 11 | (p+1) => Z(11p)=p <= Lemma 4.2.4.
- Case (3): p=11a+2, integer a>=1; 11 | (5p+1)=11(5a+1) => Z(11p)=5p.
- Case (4): p=11a+9, integer a>=1; 11 | (5p-1)=11(5a+4) => Z(11p)=5p-1.
- Case (5): p=11a+3, integer a>=0; 11 | (4p-1)=11(4a+1) => Z(11p)=4p-1.
[p. 110]
- Case (6): p=11a+8, integer a>=1; 11 | (4p+1)=11(4a+3) => Z(11p)=4p.
- Case (7): p=11a+4, integer a>=1; 11 | (3p-1)=11(3a+1) => Z(11p)=3p-1.
- Case (8): p=11a+7, integer a>=0; 11 | (3p+1)=11(3a+2) => Z(11p)=3p.
- Case (9): p=11a+5, integer a>=0; 11 | (2p+1)=11(2a+1) => Z(11p)=2p.
- Case (10): p=11a+6, integer a>=1; 11 | (2p-1)=11(2a+1) => Z(11p)=2p-1.

**Lemma 4.2.24.** If p>=3 is prime, Z(12p) is:
- p-1 if 24 | (p-1);
- p if 24 | (p+1);
- 3p if 8 | (3p+1);
- 3p-1 if 8 | (3p-1);
- 7p-1 if 24 | (7p-1);
- 7p if 24 | (7p+1).

- Z(12p)=min{m: 12p | m(m+1)/2}=min{m: 24p | m(m+1)}; p divides exactly one of m,m+1.
- Case (1): p=24a+1, integer a>=1; 24 | (p-1) => Z(12p)=p-1 <= Lemma 4.2.4.
- Case (2): p=24a+23, integer a>=0; 24 | (p+1) => Z(12p)=p <= Lemma 4.2.4.
- Case (3): p=24a+5, integer a>=0; 8 | (3p+1)=8(9a+2) => 24p | 3p(3p+1) => Z(12p)=3p.
- Case (4): p=24a+19, integer a>=0; 8 | (3p-1)=8(9a+7) => Z(12p)=3p-1.
- Case (5): p=24a+7, integer a>=0; 24 | (7p-1)=24(7a+2) => Z(12p)=7p-1.
- Case (6): p=24a+17, integer a>=0; 24 | (7p+1)=24(7a+5) => Z(12p)=7p.
- Case (7): p=24a+11, integer a>=0; 8 | (3p-1)=8(9a+4) => Z(12p)=3p-1.
- Case (8): p=24a+13, integer a>=0; 8 | (3p+1)=8(9a+5) => Z(12p)=3p.
- Remaining p=3: Z(36)=8 (source states this value).

[p. 111]

**Lemma 4.2.25.** For any prime p>=2, Z(13p) is:
- p-1 if 13 | (p-1);
- p if 13 | (p+1);
- 6p if 13 | (6p+1);
- 6p-1 if 13 | (6p-1);
- 4p if 13 | (4p+1);
- 4p-1 if 13 | (4p-1);
- 3p if 13 | (3p+1);
- 3p-1 if 13 | (3p-1);
- 5p if 13 | (5p+1);
- 5p-1 if 13 | (5p-1);
- 2p if 13 | (2p+1);
- 2p-1 if 13 | (2p-1).

- Z(13p)=min{m: 13p | m(m+1)/2}=min{m: 26p | m(m+1)}; p divides exactly one of m,m+1; 13 divides the other (source's assertion).
- Case (1): p=13a+1, integer a>=1; 13 | (p-1) => Z(13p)=p-1 <= Lemma 4.2.4.
- Case (2): p=13a+12, integer a>=1; 13 | (p+1) => Z(13p)=p <= Lemma 4.2.4.
- Case (3): p=13a+2, integer a>=0; 13 | (6p+1)=13(6a+1) => Z(13p)=6p.
- Case (4): p=13a+11, integer a>=0; 13 | (6p-1)=13(6a+5) => Z(13p)=6p-1.
- Case (5): p=13a+3, integer a>=0; 13 | (4p+1)=13(4a+1) => Z(13p)=4p.
- Case (6): p=13a+10, integer a>=1; 13 | (4p-1)=13(4a+3) => Z(13p)=4p-1.
- Case (7): p=13a+4, integer a>=1; 13 | (3p+1)=13(3a+1) => Z(13p)=3p.
- Case (8): p=13a+9, integer a>=1; 13 | (3p-1)=13(3a+2) => Z(13p)=3p-1.
- Case (9): p=13a+5, integer a>=0; 13 | (5p+1)=13(5a+2) => Z(13p)=5p.
- Case (10): p=13a+8, integer a>=1 => Z(13p)=5p-1 (no displayed divisibility calculation).
- Case (11): p=13a+6, integer a>=1; 13 | (2p+1)=13(2a+1) => Z(13p)=2p.
- Case (12): p=13a+7, integer a>=0 => Z(13p)=2p-1 (no displayed divisibility calculation).
- [note: p=13 is allowed by the statement, but none of the conditions covers it; the proof assumes the two prime factors are distinct.]

[p. 112] Expressions for Z(16p) and Z(32p).

**Lemma 4.2.26.** For any prime p>=3, Z(16p) has the following values. Each pair (r,z) denotes z if 32 | (p-r), except r=31 is printed as 32 | (p+1). Pairs in statement order:
(1,p-1), (31,p), (3,11p-1), (29,11p), (5,13p-1), (27,13p), (7,9p), (25,9p-1), (9,7p), (23,7p-1), (11,3p-1), (21,3p), (13,5p-1), (19,5p), (15,15p-1), (17,15p).

- Z(16p)=min{m: 16p | m(m+1)/2}=min{m: 32p | m(m+1)}; p divides exactly one of m,m+1.
- The 16 cases below use p=32a+r with integer a>=A (r,A given); each gives the corresponding value in the statement. Where no divisibility argument is written the result is asserted directly.
- Case (1): r=1,A=1; 32 | (p-1) <= Lemma 4.2.4.
- Case (2): r=31,A=0; 32 | (p+1) <= Lemma 4.2.4.
- Case (3): r=3,A=0; 32 | (11p-1)=32(11a+1).
- Case (4): r=29,A=0; Z(16p)=11p.
- Case (5): r=5,A=0; 32 | (13p-1)=32(13a+2).
- Case (6): r=27,A=1; Z(16p)=13p.
- Case (7): r=7,A=0; 32 | (9p+1)=32(9a+2).
- Case (8): r=25,A=1; Z(16p)=9p-1.
- Case (9): r=9,A=1; 32 | (7p+1)=32(7a+2).
- Case (10): r=23,A=0; Z(16p)=7p-1.
[p. 113]
- Case (11): r=11,A=0; 32 | (3p-1)=32(3a+1).
- Case (12): r=21,A=1; Z(16p)=3p.
- Case (13): r=13,A=0; 32 | (5p-1)=32(5a+2).
- Case (14): r=19,A=0; Z(16p)=5p.
- Case (15): r=15,A=1; 32 | (15p-1)=32(15a+7).
- Case (16): r=17,A=0; Z(16p)=15p.

**Lemma 4.2.27.** For any prime p>=3, Z(32p) has the following values. Each pair (r,z) denotes z if 64 | (p-r), except r=63 is printed as 64 | (p+1). Pairs in statement order:
(1,p-1), (63,p), (3,21p), (61,21p-1), (5,13p-1), (59,13p), (7,9p), (57,9p-1), (9,7p), (55,7p-1), (11,29p), (53,29p-1), (13,5p-1), (51,5p), (15,17p), (49,17p-1), (17,15p), (47,15p-1), (19,27p-1), (45,27p), (21,3p), (43,3p-1), (23,25p), (41,25p-1), (25,23p), (39,23p-1), (27,19p-1), (37,19p), (29,11p), (35,11p-1), (31,31p-1), (33,31p).

[p. 114]
- Z(32p)=min{m: 32p | m(m+1)/2}=min{m: 64p | m(m+1)}; p divides exactly one of m,m+1.
- The 32 cases use p=64a+r with integer a>=A; each concludes the corresponding value in the statement.
- Case (1): r=1,A=1; 64 | (p-1) <= Lemma 4.2.4.
- Case (2): r=63,A=1; 64 | (p+1) <= Lemma 4.2.4.
- Case (3): r=3,A=0; 64 | (21p+1)=64(21a+1).
- Case (4): r=61,A=0; 21p-1=64(21a+20); printed inference 32 | (11p+1) => Z(32p)=21p-1. [note: the displayed divisibility uses 32 and 11p+1, unlike the preceding equality.]
- Case (5): r=5,A=0; 64 | (13p-1)=64(13a+1).
- Case (6): r=59,A=0; 64 | (13p+1)=64(13a+12).
- Case (7): r=7,A=0; 64 | (9p+1)=64(9a+1).
- Case (8): r=57,A=1; 64 | (9p-1)=64(9a+8).
- Case (9): r=9,A=1; 64 | (7p+1)=64(7a+1).
- Case (10): r=55,A=1; 64 | (7p-1)=64(7a+6).
- Case (11): r=11,A=0; 64 | (29p+1)=64(29a+5).
- Case (12): r=53,A=0; 64 | (29p-1)=64(29a+24).
- Case (13): r=13,A=0; 64 | (5p-1)=64(5a+1).
- Case (14): r=51,A=1; 64 | (5p+1)=64(5a+4).
- Case (15): r=15,A=1; 64 | (17p+1)=64(17a+4).
- Case (16): r=49,A=1; 64 | (17p-1)=64(17a+13).
- Case (17): r=17,A=0; 64 | (15p+1)=64(15a+4).
[p. 115]
- Case (18): r=47,A=0; 64 | (15p-1)=64(15a+11).
- Case (19): r=19,A=0; 64 | (27p-1)=64(27a+8).
- Case (20): r=45,A=1; 64 | (27p+1)=64(27a+19).
- Case (21): r=21,A=1; 3p+1=64(a+1) (printed) => 64p | 3p(3p+1). [note: coefficient of a in the printed equality is inconsistent with p=64a+21.]
- Case (22): r=43,A=0; 3p-1=64(3a+2) => 64p | 3p(3p-1).
- Case (23): r=23,A=0; 64 | (25p+1)=64(25a+9).
- Case (24): r=41,A=0; 64 | (25p-1)=64(25a+16).
- Case (25): r=25,A=1; 64 | (23p+1)=64(23a+9).
- Case (26): r=39,A=1; 64 | (23p-1)=64(23a+14).
- Case (27): r=27,A=1; 64 | (19p-1)=64(19a+8).
- Case (28): r=37,A=0; 64 | (19p+1)=64(19a+11).
- Case (29): r=29,A=0; 11p+1=64(11a+5) => 64p | 11p(11p+1).
- Case (30): r=35,A=1; 64 | (11p-1)=64(11a+6) => 64p | 11p(11p-1).
- Case (31): r=31,A=0; 64 | (31p-1)=64(31a+15).
- Case (32): r=33,A=1; 64 | (31p+1)=64(31a+16).

Next formulas Z(24p), Z(48p), Z(96p) will be used in Lemmas 4.4.18 and 4.4.21 in §4.4, for equations involving Z(n), d(n) (divisor function) and φ(n) (Euler's phi function).

[p. 116]

**Lemma 4.2.28.** For any prime p>=5, Z(24p) has the following values (z,d,e means z if d | e), in printed order:
(p-1,48,p-1); (p,48,p+1); (3p,16,3p+1); (3p-1,16,3p-1); (7p-1,48,7p-1); (7p,48,7p+1); (11p,48,11p+1); (11p-1,48,11p-1); (15p,48,15p+1); (15p-1,48,15p-1); (5p,8,5p+1); (5p-1,8,5p-1); (9p,16,9p+1); (9p-1,16,9p-1).

- Z(24p)=min{m: 24p | m(m+1)/2}=min{m: 48p | m(m+1)}; p divides exactly one of m,m+1.
- 16 cases p=48a+r, a integer >=A:
- Case (1): r=1,A=1; 48 | (p-1) => p-1 <= Lemma 4.2.4.
- Case (2): r=47,A=0; 48 | (p+1) => p <= Lemma 4.2.4.
- Case (3): r=5,A=0; 3p+1=16(9a+1) => 48p | 3p(3p+1) => 3p.
- Case (4): r=43,A=0; 3p-1=16(9a+8) => 48p | 3p(3p-1) => 3p-1.
- Case (5): r=7,A=0; 48 | (7p-1)=48(7a+1) => 7p-1.
- Case (6): r=41,A=0; 48 | (7p+1)=48(7a+6) => 7p.
- Case (7): r=11,A=0; 3p-1=16(9a+2) => 48p | 3p(3p-1) => 3p-1.
- Case (8): r=37,A=0; 16 | (3p+1)=16(9a+7) => 48p | 3p(3p+1) => 3p.
- Case (9): r=13,A=0; 48 | (11p+1)=48(11a+3) => 11p.
- Case (10): r=35,A=1;
[p. 117]
  48 | (11p-1)=48(11a+8) => 11p-1.
- Case (11): r=17,A=0; 15p+1=16(45a+16) => 48p | 15p(15p+1) => 15p.
- Case (12): r=31,A=0; 15p-1=16(45a+25) => 48p | 15p(15p-1) => 15p-1.
- Case (13): r=19,A=0; 48 | (5p+1)=48(5a+2) => 5p.
- Case (14): r=29,A=0; 48 | (5p-1)=48(5a+3) => 5p-1.
- Case (15): r=23,A=0; 9p+1=16(27a+13) => 48p | 9p(9p+1) => 9p.
- Case (16): r=25,A=1; 9p-1=16(27a+14) => 48p | 9p(9p-1) => 9p-1.
- [note: the statement's modulus 48 in the 15p rows differs from the modulus 16 in their proof; 8 in the 5p rows differs from 48 in their proof. Conditions can overlap.]

**Lemma 4.2.29.** For any prime p>=5, Z(48p) has the following values (z,d,e means z if d | e), in printed order:
(p-1,96,p-1); (p,96,p+1); (19p,96,19p+1); (19p-1,96,19p-1); (9p,32,9p+1); (9p-1,32,9p-1); (3p-1,32,3p+1); (3p,32,3p-1); (27p,32,27p+1); (27p-1,32,27p-1); (15p,32,15p+1); (15p-1,32,15p-1); (5p-1,96,5p+1); (5p,96,5p-1); (25p,96,25p+1); (25p-1,96,25p-1); (21p-1,32,21p-1); (21p,32,21p+1); (31p-1,96,31p-1); (31p,96,31p+1); (11p-1,96,11p-1); (11p,96,11p+1); (13p-1,96,13p-1); (13p,96,13p+1); (7p,32,7p+1); (7p-1,32,7p-1).

[p. 118]
- Z(48p)=min{m: 96p | m(m+1)}; p divides exactly one of m,m+1.
- 32 cases p=96a+r, a integer >=A; arrows give printed values of Z(48p).
- Case (1): r=1,A=1 => p-1.
- Case (2): r=95,A=1 => p.
- Case (3): r=5,A=0; 19p+1=96(19a+1); printed 96p | (19p+1) => 19p. [note: extra factor p in divisibility.]
- Case (4): r=91,A=1 => 19p-1.
- Case (5): r=7,A=0; 9p+1=32(27a+2) => 96p | 9p(9p+1) => 9p.
- Case (6): r=89,A=0 => 9p-1.
- Case (7): r=11,A=0; 32 | (3p-1)=32(9a+1) => 96p | 3p(3p-1) => 3p-1.
- Case (8): r=85,A=1 => 3p.
- Case (9): r=13,A=0; 32 | (27p+1)=32(81a+11) => 27p.
- Case (10): r=83,A=0 => 27p-1.
- Case (11): r=17,A=0; 32 | (15p+1)=32(45a+8) => 96p | 15p(15p+1) => 15p.
- Case (12): r=79,A=0 => 15p-1.
- Case (13): r=19,A=0; 96 | (5p+1)=96(5a+1) => 5p.
- Case (14): r=77,A=1 => 5p-1.
- Case (15): r=23,A=0; 25p+1=96(25a+6) => 96 | (25p+1) => 25p.
- Case (16): r=73,A=0; 25p-1=96(25a+19) => 96 | (25p-1) => 25p-1.
- Case (17): r=25,A=1 => 9p-1.
- Case (18): r=71,A=0 => 9p.
- Case (19): r=29,A=0; 32 | (21p-1)=32(63a+19) => 96p | 21p(21p-1) => 21p-1.
- Case (20): r=67,A=0 => 21p.
- Case (21): r=31,A=0; 96 | (31p-1)=96(31a+10) => 31p-1.
- Case (22): r=65,A=1 => 31p.
- Case (23): r=35,A=1; 96 | (11p-1)=96(11a+4) => 11p-1.
[p. 119]
- Case (24): r=61,A=0 => 11p.
- Case (25): r=37,A=0; 96 | (13p-1)=96(13a+5) => 13p-1.
- Case (26): r=59,A=0 => 13p.
- Case (27): r=41,A=0; 96 | (7p+1)=96(7a+3) => 7p.
- Case (28): r=55,A=1 => 7p-1.
- Case (29): r=43,A=0; 32 | (3p-1)=32(9a+4) => 96p | 3p(3p-1) => 3p-1.
- Case (30): r=53,A=0 => 3p.
- Case (31): r=47,A=0; 32 | (15p-1)=32(45a+22) => 96p | 15p(15p-1) => 15p-1.
- Case (32): r=49,A=0 => 15p.
- [note: the printed statement reverses the signs in the divisibility conditions of the 3p and 5p rows relative to the proof; for 7p it uses 32 instead of the proof's 96. Overlap of conditions is not addressed.]

**Lemma 4.2.30.** For any prime p>=5, the values of Z(96p) are as follows. Table entries (r,z) mean form of p=192a+r, Z(96p)=z; original column order:
(1,p-1), (191,p), (5,51p), (187,51p-1), (7,9p), (185,9p-1), (11,35p-1), (181,35p), (13,59p), (179,59p-1), (17,15p), (175,15p-1), (19,27p-1), (173,27p), (23,25p), (169,25p-1), (25,23p), (167,23p-1), (29,53p-1), (163,53p), (31,31p-1), (161,31p);
(35,11p-1), (157,11p), (37,45p-1), (155,45p), (41,39p), (151,39p-1), (43,3p-1), (149,3p), (47,15p-1), (145,15p), (49,47p), (143,47p-1), (53,29p-1), (139,29p), (55,7p-1), (137,7p), (59,13p), (133,13p-1), (61,21p-1), (131,21p), (65,63p), (127,63p-1);
(67,21p), (125,21p-1), (71,9p), (121,9p-1), (73,57p-1), (119,57p), (77,5p-1), (115,5p), (79,17p), (113,17p-1), (83,27p-1), (109,27p), (85,3p), (107,3p-1), (89,41p-1), (103,41p), (91,19p-1), (101,19p), (95,33p), (97,33p-1).

[p. 120]
- Z(96p)=min{m: 192p | m(m+1)}; p divides exactly one of m,m+1.
- 64 cases p=192a+r, integer a>=A; each yields its statement-table value unless indicated. The source asserts minimality from the indicated divisibility, or simply states the value.
- Case (1): r=1,A=1 => p-1.
- Case (2): r=191,A=0 => p.
- Case (3): r=5,A=0; 51p+1=64(153a+4) => 192p | 51p(51p+1).
- Case (4): r=187,A=1; 192p | 51p(51p-1)=192(17p)(153a+149).
- Case (5): r=7,A=0; 9p+1=64(27a+1) => 192p | 9p(9p+1).
- Case (6): r=185,A=1; 192p | 9p(9p-1)=192(3p)(27a+26).
- Case (7): r=11,A=0; 192 | (35p-1)=192(35a+2).
- Case (8): r=181,A=0; 192 | (35p+1)=192(35a+33).
- Case (9): r=13,A=0; 192 | (59p+1)=192(59a+4).
- Case (10): r=179,A=0; 192 | (59p-1)=192(59a+55).
- Case (11): r=17,A=0; 64 | (15p+1)=64(45a+4) => 192p | 15p(15p+1).
- Case (12): r=175,A=1; 192p | 15p(15p-1)=192(5p)(45a+41).
- Case (13): r=19,A=0; 64 | (27p-1)=64(81a+8), 3p | 27p.
- Case (14): r=173,A=0; 64 | (27p+1)=64(81a+73).
- Case (15): r=23,A=0; 25p+1=192(25a+3) => 192 | (25p+1).
- Case (16): r=169,A=1; 25p-1=192(25a+22) => 192 | (25p-1).
- Case (17): r=25,A=1; 23p+1=192(23a+3) => 192 | (23p+1).
- Case (18): r=167,A=0; 23p-1=192(23a+20) => 192 | (23p-1).
[p. 121]
- Case (19): r=29,A=0; 192 | (53p-1)=192(53a+8).
- Case (20): r=163,A=0; 192 | (53p+1)=192(53a+45).
- Case (21): r=31,A=0; 192 | (31p-1)=192(31a+5).
- Case (22): r=161,A=1; 192 | (31p+1)=192(31a+26).
- Case (23): r=35,A=1; 192 | (11p-1)=192(11a+2).
- Case (24): r=157,A=0; 192 | (11p+1)=192(11a+9).
- Case (25): r=37,A=0; 64 | (45p-1)=64(135a+26).
- Case (26): r=155,A=1; 64 | (45p+1)=64(13a+109) (printed). [note: coefficient 13 is inconsistent with p=192a+155.]
- Case (27): r=41,A=0; 64 | (39p+1)=64(117a+25).
- Case (28): r=151,A=1; 64 | (39p-1)=64(117a+92).
- Case (29): r=43,A=0; 64 | (3p-1)=64(9a+2) => 192p | 3p(3p-1).
- Case (30): r=149,A=0 => 3p.
- Case (31): r=47,A=0; 64 | (15p-1)=64(45a+11) => 192p | 15p(15p-1).
- Case (32): r=145,A=1; 64 | (15p+1)=64(45a+34).
- Case (33): r=49,A=1; 192 | (47p+1)=192(47a+12).
- Case (34): r=143,A=1 => 47p-1.
- Case (35): r=53,A=0; 192 | (29p-1)=192(29a+8).
- Case (36): r=139,A=0 => 29p.
- Case (37): r=55,A=1; 192 | (7p-1)=192(7a+2).
- Case (38): r=137,A=0; 192 | (7p+1)=192(7a+5).
[p. 122]
- Case (39): r=59,A=0; 192 | (13p+1)=192(13a+4).
- Case (40): r=133,A=1; 192 | (13p-1)=192(13a+9).
- Case (41): r=61,A=0; 64 | (21p-1)=64(63a+20).
- Case (42): r=131,A=0; 64 | (21p+1)=64(63a+43).
- Case (43): r=65,A=1; 64 | (63p+1)=64(189a+64) => 192p | 63p(63p+1).
- Case (44): r=127,A=0; 192p | 63p(63p-1) => Z(63p)=63p-1 (printed). [note: Z(63p) rather than Z(96p).]
- Case (45): r=67,A=0; 64 | (21p+1)=64(63a+22).
- Case (46): r=125,A=1; 64 | (21p-1)=64(63a+41).
- Case (47): r=71,A=0; 9p+1=64(27a+10) => 192p | 9p(9p+1).
- Case (48): r=121,A=1; 9p-1=64(27a+17) => 192p | 9p(9p-1).
- Case (49): r=73,A=0; 57p-1=64(171a+65), 3p | 57p.
- Case (50): r=119,A=1; 57p+1=64(171a+106).
- Case (51): r=77,A=1; 192 | (5p-1)=192(5a+2).
- Case (52): r=115,A=1 => 5p.
- Case (53): r=79,A=0; 192 | (17p+1)=192(17a+7).
- Case (54): r=113,A=0; 192 | (17p-1)=192(17a+10).
- Case (55): r=83,A=0; 64 | (27p-1)=64(81a+35) => 192p | 27p(27p-1).
- Case (56): r=109,A=0 => 27p.
- Case (57): r=85,A=1; 64 | (3p+1)=64(9a+4) => 192p | 3p(3p+1).
- Case (58): r=107,A=0 => 3p-1.
[p. 123]
- Case (59): r=89,A=0; 192 | (41p-1)=192(41a+19).
- Case (60): r=103,A=0 => 41p.
- Case (61): r=91,A=1; 192 | (19p-1)=192(19a+9).
- Case (62): r=101,A=0 => 19p.
- Case (63): r=95,A=1; 64 | (33p+1)=64(99a+49) => 192p | 33p(33p+1).
- Case (64): r=97,A=0 => 33p-1.

Unnumbered observation for composite n: let Z(n)=m_0, integer m_0>=1, so n | m_0(m_0+1)/2.
- Case 1: m_0 even (m_0+1 odd); n | m_0/2 => n | m_0(m_0-1)/2 => Z(n)<=m_0-1, impossible. Hence n does not divide m_0/2.
- Case 2: m_0 odd (m_0+1 even); if n even, n does not divide m_0; if n odd, n | m_0 => n | m_0(m_0-1)/2 => Z(n)<=m_0-1, impossible.
- The source concludes n does not divide m_0 for composite n. [note: Case 1 excluded divisibility of m_0/2, not m_0; the stated inference is not established by Case 1.]
- Write n=2^α p_1^α_1 p_2^α_2 ... p_i^α_i p_(i+1)^α_(i+1) ... p_s^α_s (distinct prime factors 2,p_1,...,p_s not necessarily ordered; α>=0, α_i>=0 for all 1<=i<=s).
- Then one of m_0,m_0+1 is divisible by 2^(α+1) p_1^α_1 ... p_i^α_i for some 1<=i<s, and the other by p_j^α_j p_(j+1)^α_(j+1) ... p_s^α_s for i+1<=j<=s (as printed). [note: source ranges exclude empty prime blocks and do not require j=i+1.]
- Next result for Z(pq), p,q distinct primes, is due to Ibstedt [2].

[p. 124]

**Theorem 4.2.1.** Let p,q be primes with q>p; let g=q-p. Then Z(pq)=min{p(qk+1)/g, q(pk-1)/g}, where both pk+1 and pk-1 are divisible by g.
- Z(pq)=min{m: pq | m(m+1)/2}.
- Case (1), p | m and q | (m+1): m=px, m+1=qy, integers x>=1,y>=1 => p(x-y)=gy-1 => p | (gy-1).
- gy-1=pk => y=(pk+1)/g, x=(qk+1)/g, m=p(qk+1)/g.
- Case (2), p | (m+1) and q | m: m+1=px, m=qy, integers x>=1,y>=1 => p(x-y)=gy+1 => p | (gy+1).
- gy+1=pk => y=(pk-1)/g, m=p(qk+1)/g (printed).
- Case (3), pq | (m+1): cannot occur at the minimum <= Case 3 of Theorem 4.2.2.
- [note: statement requires both pk+1 and pk-1 divisible by g, which need not be possible for the same k (g>2); no separate k or minimization over k is specified. Case (2) prints p(qk+1)/g for m, inconsistent with m=qy and the second term of the stated minimum. The proof does not explicitly discuss p=2.]

**Lemma 4.2.31.** Let p,q be distinct primes. The Diophantine equation qy-px=1 has infinitely many solutions. Moreover if (x_0,y_0) is a solution, then any solution is of the form x=x_0+qt, y=y_0+pt, where t>=0 is an integer.
- Cited as Theorem 2.12.2 of Gioia [5], no proof.
- [note: t>=0 as printed for any particular solution, without requiring the starting solution to be minimal.]

**Theorem 4.2.2.** Let p,q be primes with q>p>=5. Then Z(pq)=min{qy_0-1, px_0-1}, where
y_0=min{y: x,y in Z^+, qy-px=1},
x_0=min{x: x,y in Z^+, px-qy=1}.

(A) Z(pq)=min{m: pq | m(m+1)/2}.

- Case 1: p | m, q | (m+1).
[p. 125]
- m=px, m+1=qy (integers x>=1,y>=1) => qy-px=1; infinitely many solutions <= Lemma 4.2.31.
- y_0=min{y: x,y in Z^+, qy-px=1}; for this y_0 the corresponding x_0 is given by the printed equation q_0 y-p_0 x=1. [note: q_0 and p_0 are not defined; preceding equation is qy-px=1.]
- y_0,x_0 cannot both be odd or both even. Minimum in (A) in this case: m+1=qy_0 => m=qy_0-1.
- Case 2: p | (m+1), q | m: m+1=px, m=qy (integers x>=1,y>=1) => px-qy=1.
- x_0=min{x: x,y in Z^+, px-qy=1}; corresponding y_0=(px_0-1)/q; x_0,y_0 cannot both be odd or both even.
- Minimum in (A) in this case: m+1=px_0 => m=px_0-1.
- Case 3: pq | (m+1) => m=pq-1, which does not minimize m <= Cases 1 and 2 (as asserted).
- Taking minimum of Cases 1,2 proves statement.

**Remark 4.2.2.** Let p,q be primes with q>p>=5. Let q=kp+ℓ, integers k>=1, 1<=ℓ<=p-1. Two cases of Theorem 4.2.2:
- Case 1: p | m, q | (m+1); m=px, m+1=qy=(kp+ℓ)y, integers x>=1,y>=1 =>
(4.2.1) ℓy-(x-ky)p=1.
- Case 2: p | (m+1), q | m; m+1=px, m=(kp+ℓ)y, integers x>=1,y>=1 =>
(4.2.2) (x-ky)p-ℓy=1.

[p. 126] Particular cases of Remark 4.2.2 follow (Corollaries 4.2.3–4.2.18). Each equation (i), (ii), etc., belongs to its own corollary; repeated labels retained.

**Corollary 4.2.3.** Let p,q be primes with q>p>=5, q=kp+1 for integer k>=2. Then Z(pq)=q-1.
- ℓ=1 in (4.2.1): y-(x-ky)p=1 => minimum y=1, x=ky=k => m+1=qy=q => m=q-1 in (A).
- ℓ=1 in (4.2.2): (x-ky)p-y=1 => least possible y=p-1, x-ky=1.

**Corollary 4.2.4.** Let p,q be primes with q>p>=5, q=(k+1)p-1 for integer k>=1. Then Z(pq)=q.
- ℓ=p-1 in (4.2.2): y-[(k+1)y-x]p=1 => minimum y=1, x=(k+1)y=k+1 => m=qy=q in (A).
- ℓ=p-1 in (4.2.1): [(k+1)y-x]p-y=1 => least possible y=p-1, (k+1)y-x=1.

**Corollary 4.2.5.** Let p,q be primes with q>p>=5, q=kp+2 for integer k>=1. Then Z(pq)=q(p-1)/2.
- ℓ=2 in (4.2.2): (x-ky)p-2y=1 => minimum y=(p-1)/2, x-ky=1 => m=qy=q(p-1)/2 in (A).
- ℓ=2 in (4.2.1): 2y-(x-ky)p=1 =>
[p. 127]
  minimum y=(p+1)/2, x=ky+1 => m=qy-1=q(p+1)/2-1 in (A).
- q(p+1)/2-1>q(p-1)/2 => statement.

**Corollary 4.2.6.** Let p,q be primes with q>p>=5, q=(k+1)p-2 for integer k>=1. Then Z(pq)=q(p-1)/2-1.
- ℓ=p-2 in (4.2.1): [(k+1)y-x]p-2y=1 => minimum y=(p-1)/2, x=(k+1)y-1 => m=qy-1=q(p-1)/2-1 in (A).
- ℓ=p-2 in (4.2.2): 2y-[(k+1)y-x]p=1 => minimum y=(p+1)/2, x=(k+1)y-1 => m=qy=q(p+1)/2.
- q(p+1)/2>q(p-1)/2-1 => statement.

[p. 128]

**Corollary 4.2.7.** Let p,q be primes with q>p>=7, q=kp+3 for integer k>=1. Then Z(pq)=q(p-1)/3 if 3 | (p-1), q(p+1)/3-1 if 3 | (p+1).
- (4.2.1), (4.2.2) with ℓ=3 give respectively:
(i) 3y-(x-ky)p=1.
(ii) (x-ky)p-3y=1.
- Case 1, 3 | (p-1): minimum from (ii), y=(p-1)/3, x-ky=1; 2 | (p-1) as well => minimum in (A) m=qy=q(p-1)/3.
- Case 2, 3 | (p+1): minimum from (i), y=(p+1)/3, x-ky=1; 2 | (p+1) => minimum m=qy-1=q(p+1)/3-1.

**Corollary 4.2.8.** Let p,q be primes with q>p>=7, q=(k+1)p-3 for integer k>=1. Then Z(pq)=q(p+1)/3 if 3 | (p+1), q(p-1)/3-1 if 3 | (p-1).
- (4.2.1), (4.2.2) with ℓ=p-3 give respectively:
(i) [(k+1)y-x]p-3y=1.
(ii) 3y-[(k+1)y-x]p=1.
- Case 1, 3 | (p+1): minimum from (ii) =>
[p. 129]
  y=(p+1)/3, x=(k+1)y-1; 2 | (p+1) => minimum in (A) m=qy=q(p+1)/3.
- Case 2, 3 | (p-1): minimum from (i), y=(p-1)/3, x=(k+1)y-1; 2 | (p-1) => printed m=qy=q(p-1)/3-1. [note: the equality m=qy omits -1; statement retains it.]

**Corollary 4.2.9.** Let p,q be primes with q>p>=7, q=kp+4 for integer k>=1. Then Z(pq)=q(p-1)/4 if 4 | (p-1), q(p+1)/4-1 if 4 | (p+1).
- (4.2.1), (4.2.2) with ℓ=4 give respectively:
(i) 4y-(x-ky)p=1.
(ii) (x-ky)p-4y=1.
- For p>=7 prime exactly one of 4 | (p-1), 4 | (p+1).
- Case 1, 4 | (p-1): minimum from (ii), y=(p-1)/4, x=ky+1 => minimum in (A) m=qy=q(p-1)/4.
- Case 2, 4 | (p+1): minimum from (i), y=(p+1)/4, x=ky+1 => m=qy-1=q(p+1)/4-1.

[p. 130]

**Corollary 4.2.10.** Let p,q be primes with q>p>=7, q=(k+1)p-4 for integer k>=1. Then Z(pq)=q(p+1)/4 if 4 | (p+1), q(p-1)/4-1 if 4 | (p+1) (both conditions as printed).
- (4.2.1), (4.2.2) with ℓ=p-4 give respectively:
(i) [(k+1)y-x]p-4y=1.
(ii) 4y-[(k+1)y-x]p=1.
- Exactly two possible cases <= Corollary 4.2.9.
- Case 1, 4 | (p+1): minimum from (ii), y=(p+1)/4, x=(k+1)y-1 => minimum in (A) m=qy=q(p+1)/4.
- Case 2, 4 | (p-1): minimum from (i), y=(p-1)/4, x=(k+1)y-1 => printed m=qy=q(p-1)/4-1.
- [note: statement repeats 4 | (p+1) rather than the Case 2 condition 4 | (p-1); Case 2 also prints m=qy without -1.]

**Corollary 4.2.11.** Let p,q be primes with q>p>=11, q=kp+5 for integer k>=1. Then Z(pq) has two equivalent expressions as printed:
- q(p-1)/5 if 5 | (p-1);
- q(2a+1)-1 if p=5a+2, equivalently q(2p+1)/5-1 if 5 | (p-2);
- q(2a+1) if p=5a+3, equivalently q(2p-1)/5 if 5 | (p-3);
- q(p+1)/5-1 if 5 | (p+1).

- (4.2.1), (4.2.2) with ℓ=5 give respectively:
(i) 5y-(x-ky)p=1.
(ii) (x-ky)p-5y=1.
- For p>=7 prime exactly one of four cases (as stated in proof).
[p. 131]
- Case 1, p=5a+1, integer a>=2: 5 | (p-1); minimum from (ii), y=(p-1)/5, x-ky=1 => m=qy=q(p-1)/5.
- Case 2, p=5a+2, integer a>=2: (i),(ii) give respectively:
(iii) 1=5y-(x-ky)(5a+2)=5[y-(x-ky)a]-2(x-ky).
(iv) 1=(x-ky)(5a+2)-5y=2(x-ky)-5[y-(x-ky)a].
- Minimum from (iii): y-(x-ky)a=1, x-ky=2 => y=2a+1, x=k(2a+1)+2 => m=qy-1=q(2a+1)-1.
- Case 3, p=5a+3, integer a>=2: (i),(ii) give respectively:
(v) 1=5y-(x-ky)(5a+3)=5[y-(x-ky)a]-3(x-ky).
(vi) 1=(x-ky)(5a+3)-5y=3(x-ky)-5[y-(x-ky)a].
- Minimum from (vi): y-(x-ky)a=1, x-ky=2 => y=2a+1, x=k(2a+1)+2 => m=qy=q(2a+1).
- Case 4, p=5a+4, integer a>=2: 5 | (p+1); minimum from (i), y=(p+1)/5, x-ky=1 => m=qy-1=q(p+1)/5-1.

**Corollary 4.2.12.** Let p,q be primes with q>p>=11, q=(k+1)p-5 for integer k>=1. Then Z(pq) has two equivalent expressions as printed:
- q(p-1)/5-1 if 5 | (p-1);
- q(2a+1) if p=5a+2, equivalently q(2p+1)/5 if 5 | (p-2);
- q(2a+1)-1 if p=5a+3, equivalently q(2p-1)/5-1 if 5 | (p-3);
- q(p+1)/5 if 5 | (p+1).

- (4.2.1), (4.2.2) with ℓ=p-5 give respectively:
(i) [(k+1)y-x]p-5y=1.
(ii) 5y-[(k+1)y-x]p=1.
[p. 132]
- Four cases as in Corollary 4.2.11.
- Case 1, p=5a+1, integer a>=2: 5 | (p-1); minimum from (i), y=(p-1)/5, x=(k+1)y-1 => m=qy-1=q(p-1)/5-1.
- Case 2, p=5a+2, integer a>=2: (i),(ii) give respectively:
(iii) 1=[(k+1)y-x](5a+2)-5y=2[(k+1)y-x]-5[y-a{(k+1)y-x}].
(iv) 1=5y-[(k+1)y-x](5a+2)=5[y-a{(k+1)y-x}]-2[(k+1)y-x].
- Minimum from (iv): y-a{(k+1)y-x}=1, (k+1)y-x=2 => y=2a+1, x=(k+1)(2a+1)-2 => m=qy=q(2a+1).
- Case 3, p=5a+3, integer a>=2: (i),(ii) give respectively:
(v) 1=[(k+1)y-x](5a+3)-5y=3[(k+1)y-x]-5[y-a{(k+1)y-x}].
(vi) 1=5y-[(k+1)y-x](5a+3)=5[y-a{(k+1)y-x}]-3[(k+1)y-x].
- Minimum from (v): y-a{(k+1)y-x}=1, (k+1)y-x=2 => y=2a+1, x=(k+1)(2a+1)-2 => m=qy-1=q(2a+1)-1.
- Case 4, p=5a+4, integer a>=2: 5 | (p+1); minimum from (ii), y=(p+1)/5, x=(k+1)y-1 => m=qy=q(p+1)/5.

**Corollary 4.2.13.** Let p,q be primes with q>p>=13, q=kp+6 for integer k>=1. Then Z(pq)=q(p-1)/6 if 6 | (p-1), q(p+1)/6-1 if 6 | (p+1).
- (4.2.1), (4.2.2) with ℓ=6 give respectively:
(i) 6y-(x-ky)p=1.
(ii) (x-ky)p-6y=1.
- For p>=13 prime exactly one of 6 | (p-1), 6 | (p+1).
[p. 133]
- Case 1, 6 | (p-1): minimum from (ii), y=(p-1)/6, x=ky+1 => minimum in (A) m=qy=q(p-1)/6.
- Case 2, 6 | (p+1): minimum from (i), y=(p+1)/6, x=ky+1 => m=qy-1=q(p+1)/6-1.

**Corollary 4.2.14.** Let p,q be primes with q>p>=13, q=(k+1)p-6 for integer k>=1. Then Z(pq)=q(p+1)/6 if 6 | (p+1), q(p-1)/6-1 if 6 | (p-1).
- (4.2.1), (4.2.2) with ℓ=p-6 give respectively:
(i) [(k+1)y-x]p-6y=1.
(ii) 6y-[(k+1)y-x]p=1.
- Exactly two cases <= Corollary 4.2.13.
- Case 1, 6 | (p+1): minimum from (ii), y=(p+1)/6, x=(k+1)y-1 => m=qy=q(p+1)/6.
- Case 2, 6 | (p-1): minimum from (i), y=(p-1)/6, x=(k+1)y-1 => printed m=qy=q(p-1)/6-1. [note: m=qy lacks -1 in this equality.]

[p. 134]

**Corollary 4.2.15.** Let p,q be primes with q>p>=13, q=kp+7 for integer k>=1. Then Z(pq) has two expressions as printed:
- q(p-1)/7 if 7 | (p-1);
- q(3a+1)-1 if p=7a+2, equivalently q(3p+1)/7-1 if 7 | (p-2);
- q(2a+1)-1 if p=7a+3, equivalently q(2p+1)/7-1 if 7 | (p-3);
- q(2a+1) if p=7a+4, equivalently q(2p-1)/7 if 7 | (p-4);
- q(3a+1) if p=7a+5, equivalently q(3p-1)/7 if 7 | (p-5);
- q(p+1)/7-1 if 7 | (p+1).
[note: for p=7a+5 the first printed expression q(3a+1) differs from its alleged equivalent q(3p-1)/7 and the proof's q(3a+2).]

- (4.2.1), (4.2.2) with ℓ=7 give respectively:
(i) 7y-(x-ky)p=1.
(ii) (x-ky)p-7y=1.
- For any prime p>=11 exactly one of six cases (as stated in proof).
- Case 1, p=7a+1, integer a>=2: 7 | (p-1); minimum from (ii), y=(p-1)/7, x-ky=1 => m=qy=q(p-1)/7.
- Case 2, p=7a+2, integer a>=2: (i),(ii) give:
(iii) 1=7y-(x-ky)(7a+2)=7[y-(x-ky)a]-2(x-ky).
(iv) 1=(x-ky)(7a+2)-7y=2(x-ky)-7[y-(x-ky)a].
- Minimum from (iii): y-(x-ky)a=1, x-ky=3 => y=3a+1, x=k(3a+1)+3 => m=qy-1=q(3a+1)-1.
- Case 3, p=7a+3, integer a>=2: (i),(ii) give:
(v) 1=7y-(x-ky)(7a+3)=7[y-(x-ky)a]-3(x-ky).
(vi) 1=(x-ky)(7a+3)-7y=3(x-ky)-7[y-(x-ky)a].
- Minimum from (v): y-(x-ky)a=1, x-ky=2 => y=2a+1, x=k(2a+1)+2 => m=qy-1=q(2a+1)-1.
- Case 4, p=7a+4, integer a>=2: (i),(ii) give:
(vii) 1=7y-(x-ky)(7a+4)=7[y-(x-ky)a]-4(x-ky).
(viii) 1=(x-ky)(7a+4)-7y=4(x-ky)-7[y-(x-ky)a].
[p. 135]
- Minimum from (viii): y-(x-ky)a=1, x-ky=2 => y=2a+1, x=k(2a+1)+2 => m=qy=q(2a+1).
- Case 5, p=7a+5, integer a>=2: (i),(ii) give:
(ix) 1=7y-(x-ky)(7a+5)=7[y-(x-ky)a]-5(x-ky).
(x) 1=(x-ky)(7a+3)-7y=5(x-ky)-7[y-(x-ky)a].
- Minimum from (x): y-(x-ky)a=2, x-ky=3 => y=3a+2, x=k(3a+2)+3 => m=qy=q(3a+2).
- Case 6, p=7a+6, integer a>=2: 7 | (p+1); minimum from (i), y=(p+1)/7, x-ky=1 => printed m=qy=q(p+1)/7-1.
- [note: (x) prints 7a+3 rather than 7a+5; Case 6 prints m=qy instead of qy-1; a>=2 in Case 6 excludes p=13, allowed by the statement.]

**Corollary 4.2.16.** Let p,q be primes with q>p>=13, q=(k+1)p-7 for integer k>=1. Then Z(pq) has two expressions as printed:
- q(p-1)/7-1 if 7 | (p-1);
- q(3a+1) if p=7a+2, equivalently q(3p+1)/7 if 7 | (p-2);
- q(2a+1) if p=7a+3, equivalently q(2p+1)/7 if 7 | (p-3);
- q(2a+1)-1 if p=7a+4, equivalently q(2p-1)/7-1 if 7 | (p-4);
- q(3a+2)-1 if p=7a+5, equivalently q(3p-1)/7-1 if 7 | (p-5);
- q(p+1)/7 if 7 | (p+1).

- (4.2.1), (4.2.2) with ℓ=p-7 give respectively:
(i) [(k+1)y-x]p-7y=1.
(ii) 7y-[(k+1)y-x]p=1.
- Case 1, p=7a+1, integer a>=2: 7 | (p-1); minimum from (i), y=(p-1)/7, x=(k+1)y-1 =>
[p. 136]
  m=qy-1=q(p-1)/7-1.
- Case 2, p=7a+2, integer a>=2: (i),(ii) give:
(iii) 1=[(k+1)y-x](7a+2)-7y=2[(k+1)y-x]-7[y-a{(k+1)y-x}].
(iv) 1=7y-[(k+1)y-x](7a+2)=7[y-a{(k+1)y-x}]-2[(k+1)y-x].
- Minimum from (iv): y-a{(k+1)y-x}=1, (k+1)y-x=3 => y=3a+1, x=(k+1)(3a+1)-3 => m=qy=q(3a+1).
- Case 3, p=7a+3, integer a>=2: (i),(ii) give:
(v) 1=[(k+1)y-x](7a+3)-7y=3[(k+1)y-x]-7[y-a{(k+1)y-x}].
(vi) 1=7y-[(k+1)y-x](7a+3)=7[y-a{(k+1)y-x}]-3[(k+1)y-x].
- Minimum from (vi): y-a{(k+1)y-x}=1, (k+1)y-x=2 => y=2a+1, x=(k+1)(2a+1)-2 => m=qy=q(2a+1).
- Case 4, p=7a+4, integer a>=2: (i),(ii) give:
(vii) 1=[(k+1)y-x](7a+4)-7y=4[(k+1)y-x]-7[y-a{(k+1)y-x}].
(viii) 1=7y-[(k+1)y-x](7a+4)=7[y-a{(k+1)y-x}]-4[(k+1)y-x].
- Minimum from (vii): y-a{(k+1)y-x}=1, (k+1)y-x=2 => y=2a+1, x=(k+1)(2a+1)-2 => m=qy-1=q(2a+1)-1.
- Case 5, p=7a+5, integer a>=2: (i),(ii) give:
(ix) 1=[(k+1)y-x](7a+5)-7y=5[(k+1)y-x]-7[y-a{(k+1)y-x}].
(x) 1=7y-[(k+1)y-x](7a+5)=7[y-a{(k+1)y-x}]-5[(k+1)y-x].
- Minimum from (ix): y-a{(k+1)y-x}=2, (k+1)y-x=3 => y=3a+2, x=(k+1)(3a+2)-3 => m=qy-1=q(3a+2)-1.
- Case 6, p=7a+6, integer a>=2: 7 | (p+1); minimum from (ii), y=(p+1)/7, x=(k+1)y-1 => m=qy=q(p+1)/7.
- [note: Case 6's a>=2 excludes p=13.]

[p. 137]

**Corollary 4.2.17.** Let p,q be primes with q>p>=13, q=kp+8 for integer k>=1. Then Z(pq) has two equivalent expressions as printed:
- q(p-1)/8 if 8 | (p-1);
- q(3a+1) if p=8a+3, equivalently q(3p-1)/8 if 8 | (p-3);
- q(3a+2)-1 if p=8a+5, equivalently q(3p+1)/8-1 if 8 | (p-5);
- q(p+1)/8-1 if 8 | (p+1).

- (4.2.1), (4.2.2) with ℓ=8 give:
(i) 8y-(x-ky)p=1.
(ii) (x-ky)p-8y=1.
- For prime p>=13 exactly one of four cases.
- Case 1, p=8a+1, integer a>=2: 8 | (p-1); minimum from (ii), y=(p-1)/8, x-ky=1 => m=qy=q(p-1)/8.
- Case 2, p=8a+3, integer a>=2: (i),(ii) give:
(iii) 1=8y-(x-ky)(8a+3)=8[y-(x-ky)a]-3(x-ky).
(iv) 1=(x-ky)(8a+3)-8y=3(x-ky)-8[y-(x-ky)a].
- Minimum from (iv): y-(x-ky)a=1, x-ky=3 => y=3a+1, x=k(3a+1)+3 => m=qy=q(3a+1).
- Case 3, p=8a+5, integer a>=1: (i),(ii) give:
(iv) 1=8y-(x-ky)(8a+5)=8[y-(x-ky)a]-5(x-ky).
(v) 1=(x-ky)(8a+5)-8y=5(x-ky)-8[y-(x-ky)a].
- Minimum from (iv): y-(x-ky)a=2, x-ky=3 => y=3a+2, x=k(3a+2)+3 => m=qy-1=q(3a+2)-1.
- Case 4, p=8a+7, integer a>=1: 8 | (p+1); minimum from (i), y=(p+1)/8, x-ky=1 => m=qy-1=q(p+1)/8-1.
- [note: equation label (iv) occurs twice in the source; retained.]

[p. 138]

**Corollary 4.2.18.** Let p,q be primes with q>p>=13, q=(k+1)p-8 for integer k>=1. Then Z(pq) has two equivalent expressions as printed:
- q(p-1)/8-1 if 8 | (p-1);
- q(3a+1)-1 if p=8a+3, equivalently q(3p-1)/8-1 if 8 | (p-3);
- q(3a+2) if p=8a+5, equivalently q(3p+1)/8 if 8 | (p-5);
- q(p+1)/8 if 8 | (p+1).

- (4.2.1), (4.2.2) with ℓ=p-8 give:
(i) [(k+1)y-x]p-8y=1.
(ii) 8y-[(k+1)y-x]p=1.
- Case 1, p=8a+1, integer a>=2: 8 | (p-1); minimum from (i), y=(p-1)/8, x=(k+1)y-1 => m=qy-1=q(p-1)/8-1.
- Case 2, p=8a+3, integer a>=2: (i),(ii) give:
(iii) 1=[(k+1)y-x](8a+3)-8y=3[(k+1)y-x]-8[y-a{(k+1)y-x}].
(iv) 1=8y-[(k+1)y-x](8a+3)=8[y-a{(k+1)y-x}]-3[(k+1)y-x].
- Minimum from (iii): y-a{(k+1)y-x}=1, (k+1)y-x=3 => y=3a+1, x=(k+1)(3a+1)-3 => m=qy-1=q(3a+1)-1.
- Case 3, p=8a+5, integer a>=1: (i),(ii) give:
(v) 1=[(k+1)y-x](8a+5)-8y=5[(k+1)y-x]-8[y-a{(k+1)y-x}].
(vi) 1=8y-[(k+1)y-x](8a+5)=8[y-a{(k+1)y-x}]-5[(k+1)y-x].
- Minimum from (vi): y-a{(k+1)y-x}=2, (k+1)y-x=3 => y=3a+2, x=(k+1)(3a+2)-3 => m=qy=q(3a+2).
- Case 4, p=8a+7, integer a>=2: 8 | (p+1); minimum from (ii), y=(p+1)/8, x=(k+1)y-1 => m=qy=q(p+1)/8.

End of §4.2.

### 4.3 Some Generalizations

#### 4.3.1 The Pseudo Smarandache Dual Function Z_*(n)

[p. 139] Introduced by Sandor [6].

**Definition 4.3.1.1.** For any integer n>=1, Z_*(n)=max{m: m in Z^+, m(m+1)/2 | n}.
- If Z_*(n)=m_0, integer m_0>=1, then:
(1) m_0(m_0+1)/2 | n;
(2) m(m+1)/2 does not divide n for any m>m_0.

**Lemma 4.3.1.1.** For any integer n>=1, 1<=Z_*(n)<=(sqrt(1+8n)-1)/2.
- Z_*(n)=m_0>=1, n=k*m_0(m_0+1)/2, integer k>=1 => n>=m_0(m_0+1)/2 => upper bound. Lower bound obvious.

**Lemma 4.3.1.2.** Z_*(k(k+1)/2)=k for any integer k>=1.
(1) Z_*(k(k+1)/2)=max{m: m(m+1)/2 | k(k+1)/2}.
- m(m+1)=k(k+1) iff m=k (positive integers) => maximum in (1) is k.

[p. 140]

**Corollary 4.3.1.1.** Let p and q=2p-1 be two primes. Then Z_*(pq)=q.
- pq=q(q+1)/2 => Lemma 4.3.1.2.

**Lemma 4.3.1.3.** For any integers a,b>=1, Z_*(ab)>=max{Z_*(a),Z_*(b)}.
- Let Z_*(a)=m_0, integer m_0>=1. m_0(m_0+1)/2 | a => m_0(m_0+1)/2 | ab => Z_*(ab)>=m_0=Z_*(a). Symmetric in a,b.

**Lemma 4.3.1.4.** Let p>=3 be prime. For any integer k>=1, Z_*(p^k)=2 if p=3, 1 if p!=3.
- Z_*(p^k)=max{m: m in Z^+, m(m+1)/2 | p^k}.
- If one of m,m+1 is p, other must be 2; m+1=p,m=2 => p=3; m+1=2,m=p => p=1. Hence m=1 in second case p!=3. [note: proof only discusses a factor equal to p, not arbitrary p^k.]

**Lemma 4.3.1.5.** For any integer n>=1, Z(n)>=Z_*(n).
- Let Z(n)=m_0,Z_*(n)=m, integers m_0,m>=1. m(m+1)/2 | n and n | m_0(m_0+1)/2 => m(m+1)/2 | m_0(m_0+1)/2 => m_0>=m.

**Lemma 4.3.1.6.** Any solution of Z(n)=Z_*(n) is n=k(k+1)/2, k>=1.
- Z(n)=k=Z_*(n), integer k>=1 => k(k+1)/2 | n and n | k(k+1)/2 => equality.

**Corollary 4.3.1.2.** Infinitely many n satisfy Z(n)=Z_*(n).
- No separate proof supplied (triangular values in preceding lemmas).

#### 4.3.2 The Additive Analogues of Z(n) and Z_*(n)

[p. 141] Both analogues from Sandor [7].

**Definition 4.3.2.1.** For any real x in (0,inf), Z_S(x)=min{m: m in Z^+, x<=m(m+1)/2}.

**Definition 4.3.2.2.** For any real x in [1,inf), Z_(S*)(x)=max{m: m in Z^+, m(m+1)/2<=x}.

- For any integer k>=1: Z_S(x)=k iff x in ((k-1)k/2,k(k+1)/2]; Z_(S*)(x)=k iff x in [k(k+1)/2,(k+1)(k+2)/2).

**Lemma 4.3.2.1.** For any real x>=1 and any integer k>=1, Z_S(x)=Z_(S*)(x)+1 if x in (k(k+1)/2,(k+1)(k+2)/2), and Z_S(x)=Z_(S*)(x) if x=k(k+1)/2.
- Immediate from preceding intervals; no separate proof.

**Lemma 4.3.2.2.** For any fixed real x>=1:
(4.3.2.1) (sqrt(8x+1)-3)/2 < Z_(S*)(x) <= (sqrt(8x+1)-1)/2.
- Let Z_(S*)(x)=k for integer k>=1.
(1) k(k+1)/2 <= x < (k+1)(k+2)/2.
- k largest integer satisfying (1). (1) iff k^2+k-2x<=0<k^2+3k-2(x-1) iff (sqrt(8x+1)-3)/2<k<=(sqrt(8x+1)-1)/2.

**Corollary 4.3.2.1.** For any fixed real x>=1, Z_(S*)(x)=[(sqrt(8x+1)-1)/2] ([y] denotes integer part of y).
[p. 142]
- Lemma 4.3.2.2; (sqrt(8x+1)-3)/2-(sqrt(8x+1)-1)/2=1 (printed); k maximum integer satisfying (4.3.2.1). [note: difference as printed is -1.]

**Corollary 4.3.2.2.** Z_(S*)(x) ~ (sqrt(8x+1)-1)/2 as x->inf.
- Corollary 4.3.2.1.

Restricted to n in Z^+:
- Z_S(n)=1,2,2,3,3,3,4,4,4,4,5,...; each k>=1 repeated k(k+1)/2-(k-1)k/2=k times.
- Z_(S*)(n)=1,1,2,2,2,3,3,3,3,4,4,4,4,4,5,...; each k>=1 repeated (k+1)(k+2)/2-k(k+1)/2=k+1 times.

**Lemma 4.3.2.3.** For any integer n>=1, Z(n)>=Z_(S*)(n).
- Let Z(n)=m_0,Z_(S*)(n)=m, integers m_0,m>=1. n | m_0(m_0+1)/2 and n>=m(m+1)/2 => m_0(m_0+1)/2>=n>=m(m+1)/2 => m_0>=m.

**Lemma 4.3.2.4.** Any solution of Z(n)=Z_(S*)(n) is n=k(k+1)/2, k>=1.
- Z(n)=k=Z_(S*)(n), integer k>=1 => n | k(k+1)/2 and n>=k(k+1)/2 => equality.

**Corollary 4.3.2.3.** Any solution of Z(n)=Z_S(n) is n=k(k+1)/2, k>=1.
- Source cites Lemmas 4.3.2.4 and 4.3.2.1. [note: the cited equality for Z_(S*) does not cover the case Z_S=Z_(S*)+1, in which the stated result need not hold.]

End of §4.3.

### 4.4 Miscellaneous Topics

[p. 143] In contrast to the infinitely many solutions of S(n)=n, the author claims that Z(n)=n has none.

**Lemma 4.4.1.** The equation Z(n)=n has no solution.
- Suppose Z(n)=n for integer n>=1. n | n(n+1)/2 => n | (n-1)n/2 => Z(n)<=n-1, contradiction.
- [note: n=1 is a solution by Lemma 4.2; the proof uses the inadmissible index 0 when n=1.]

**Lemma 4.4.2.** |Z(n+1)-Z(n)| is unbounded (Ashbacher [3]).
- Let n+1=2^k, integer k>=1. Z(n+1)=Z(2^k)=2^(k+1)-1, Z(n)<=n-1=2^k-2 <= Lemmas 4.2.2, 4.4.
- |Z(n+1)-Z(n)|=Z(n+1)-Z(n)>=(2^(k+1)-1)-(2^k-2)=2^k+1, arbitrarily large.
- [note: Lemma 4.4's bound is for odd n>=3, not n=1 (k=1).]

**Lemma 4.4.3.** Let p=4a+1 be prime, integer a>=1; q=2p-1=8a+1 also prime. Then Z(2p) divides Z(q)=Z(2p-1).
- Z(2p)=p-1 <= Corollary 4.2.1(1). Z(q)=Z(2p-1)=2(p-1) <= Lemma 4.2.3.

**Lemma 4.4.4.** For any integer k>=2, Z(kn)=n has infinitely many solutions.
- Choose prime p with 2k | (p+1). Z(kp)=p <= Lemma 4.2.4.
- Infinitely many primes of the desired form.

**Lemma 4.4.5.** For any fixed integer k>=2, n=kZ(n) has infinitely many solutions.
- Equivalent (by change of variable) to Z(kn)=n <= Lemma 4.4.4.
- Lemmas 4.4.5–4.4.7 due to Pinch [8], proofs modified here.

[p. 144]

**Lemma 4.4.6.** Z(2n)/Z(n) is unbounded above.
- For given integer k>=1 choose prime p with 2^k | (p+1). Let n=p(p+1)/2=T(p), Z(n)=p; Z(2n)=m.
- 2^k*p | p(p+1)=2n, 2n | m(m+1)/2 => 2^(k+1)*p | m(m+1).
- Case (1): p | m and 2^(k+1) | (m+1). Then m=pt, integer t>1; t=1 => m=p => T(m)=T(p)=n => n=T(m)>=2n, contradiction.
- 2^k | (p+1) => 2^k | (m+t); also 2^k | (m+1) => 2^k | (t-1) => t>=2^k+1.
- Z(2n)/Z(n)=m/p=t>2^k, arbitrarily large.
- Case (2): 2^(k+1) | m and p | (m+1). Then m=pt-1, integer t>1; t=1 => m=p-1 => T(m)=T(p-1) => n=T(p)>T(p-1)>=2n, contradiction.
- 2^k | (p+1) => 2^k | (m+t+1); also 2^k | m => 2^k | (t+1) => t>=2^k-1.
- Z(2n)/Z(n)=m/p=t-1/p>=2^k-1/p-1, arbitrarily large.
- [note: proof does not explicitly exclude the case where p and 2^(k+1) divide the same neighbor.]

**Example 4.4.1.** To get Z(2n)/Z(n)>30 choose prime p with 32=2^k | (p+1). p=31 => n=31*32/2=496, Z(992)/Z(496)=960/31=30.97>30.

[p. 145]

**Lemma 4.4.7.** For any real L>0, each inequality Z(n+1)/Z(n)>L and Z(n-1)/Z(n)>L has infinitely many solutions.
- Choose k=max{4,[2L]}, where [x] is least integer not less than x (ceiling here).
- n=k(k+1)(1+kt)/2=T(k)(1+kt), integer t>=1 such that
(1) n+1=T(k)(1+kt)+1
is prime.
- Let m=k[1+(k+1)t]. m(m+1)=k(k+1)(1+kt)[1+(k+1)t]=2n[1+(k+1)t] => n | m(m+1)/2 => Z(n)<=m.
- Z(n+1)/Z(n)>=n/m=T(k)(1+kt)/(k+2tT(k)).
- f(t)=T(k)(1+kt)/(k+2tT(k)) > T(k)[1+k(t+1)]/[k+2T(k)(t+1)]=f(t+1) iff (1+kt)[k+2T(k)(t+1)]>[1+k(t+1)][k+2tT(k)] iff 2T(k)>k^2, true.
- f(t) strictly decreasing, lim_(t->inf) f(t)=k/2 => Z(n+1)/Z(n)>k/2>=L.
- Next k>=4, n=T(k)(1+kt), integer t>=1 such that
(2) n-1=T(k)(1+kt)-1
is prime.
[p. 146]
- Z(n-1)/Z(n)>=(n-2)/m=[T(k)(1+kt)-2]/[k+2tT(k)].
- g(t)=[T(k)(1+kt)-2]/[k+2tT(k)] > [T(k)[1+k(t+1)]-2]/[k+2T(k)(t+1)]=g(t+1) iff [T(k)(1+kt)-2][k+2T(k)(t+1)]>[T(k){1+k(t+1)}-2][k+2tT(k)] iff 2T(k)^2-4T(k)>k^2*T(k) iff k(k+1)-4>k^2, asserted true.
- g(t) strictly decreasing, lim_(t->inf) g(t)=k/2 => 
(3) Z(n-1)/Z(n)>k/2>=L.
- Infinitely many primes of forms (1) or (2) => statement.
- [note: k=4 gives equality rather than strict inequality in the g(t) comparison, so the strict bound (3) does not follow as written.]

**Remark 4.4.1.** In Lemma 4.4.7 k can be any integer >1; k>=4 is chosen for convenience in proving (3).

**Example 4.4.2.** For sequences of ratios Z(n+1)/Z(n) and Z(n-1)/Z(n) all >L=2, choose k=4, T(k)=10.
- (1) t>=0 integer with n+1=10(1+4t)+1=11+40t prime. Successive primes 11,131,211,251,331,491,...; ratios as printed:
  Z(11)/Z(10)=10/4=2.5;
  Z(131)/Z(130)=130/39=3.33;
  Z(211)/Z(210)=210/20=10.5;
  Z(251)/Z(250)=250/124=2.016;
  Z(331)/Z(330)=330/44=7.5;
  Z(491)/Z(490)=490/195=2.51.
[p. 147]
- (2) t>=0 with n-1=10(1+4t)-1=9+40t prime. Successive primes 89,409,449,769,...; ratios as printed:
  Z(89)/Z(90)=88/35=2.51;
  Z(409)/Z(410)=408/40=10.2;
  Z(449)/Z(450)=448/99=4.52;
  Z(769)/Z(770)=768/55=13.96.

**Lemma 4.4.8.** For any even integer k>=2, the equation Z(n+1)/Z(n)=k has solutions.
- Choose prime p with 2k | (p+1), another prime q=kp+1. Let n=kp, n+1=q. Z(kp)=p <= Lemma 4.2.4.
- Z(n+1)/Z(n)=Z(q)/Z(kp)=Z(kp+1)/Z(kp)=kp/p=k.
- [note: existence of a pair of primes satisfying both restrictions for every even k is assumed, not established.]

**Example 4.4.3.** For k=2, pairs (p,q)=(3,7),(11,23),(23,47); Z(7)/Z(6)=6/3=2, Z(23)/Z(22)=22/11=2, Z(47)/Z(46)=46/23=2. For k=4, pairs (7,29),(79,317),(127,509); Z(29)/Z(28)=28/7=4, Z(317)/Z(316)=316/79=2 (printed), Z(509)/Z(508)=508/127=4. [note: 316/79=4, not the printed 2.]

**Remark 4.4.2.** Z(n)/n<=(2n-1)/n<2 => Z(n)/n=k has no solution if k>=2; k=1 forbidden by Lemma 4.4.1. [note: n=1 exception as above.]

[p. 148] The next two lemmas are due to Kashihara [1].

**Lemma 4.4.9.** sum_(n=1..inf) 1/Z(n) diverges.
- sum_(n=1..inf) 1/Z(n) > sum_(n=1,3,...) 1/Z(n) >= sum_(n=1..inf) 1/(2n-1) > (1/2)sum_(n=1..inf) 1/n > inf (source notation); harmonic series divergent.

**Lemma 4.4.10.** sum_(n=1..inf) Z(n)/n diverges.
- sum_(k=1..inf) (2^(k+1)-1)/2^k diverges since lim_(k->inf) (2^(k+1)-1)/2^k!=0.
- sum_(n=1..inf) Z(n)/n > sum_(k=1..inf) (2^(k+1)-1)/2^k > inf (source notation).

**Lemma 4.4.11.** sum_(n=1..inf) 1/[Z(n)]^s converges iff s>1.
- Cited as result of Pinch [8]; no proof given.

The following results due to Sandor [9].

**Lemma 4.4.12.** liminf_(n->inf) Z_*(n)/Z(n)=0; limsup_(n->inf) Z_*(n)/Z(n)=1.
- n=p prime; Z_*(n)/Z(n)=Z_*(p)/Z(p)=2/(p-1) if p=3, 1/(p-1) if p!=3 <= Lemmas 4.2.3,4.3.1.4 => first limit.
- n=k(k+1)/2 for integer k>=1: Z(k(k+1)/2)=k=Z_*(k(k+1)/2) <= Lemmas 4.2.1,4.3.1.2 => second limit.

**Corollary 4.4.1.** sum_(n=1..inf) Z_*(n)/Z(n) diverges.

[p. 149] No separate proof of Corollary 4.4.1 is given.

**Lemma 4.4.13.** liminf_(n->inf) Z_*(n)/sqrt(n)=0; limsup_(n->inf) Z_*(n)/sqrt(n)=sqrt(2).
- n=p prime, Lemmas 4.2.3,4.3.1.4 as in Lemma 4.4.12 => first limit.
- For integer k>=1, lim_(k->inf) Z_*(k(k+1)/2)/sqrt(k(k+1)/2)=lim_(k->inf) k/sqrt(k(k+1)/2)=sqrt(2) lim_(k->inf) sqrt(k/(k+1))=sqrt(2).
- Z_*(n)/sqrt(n)<=sqrt(2)(sqrt(1+1/(8n))-sqrt(1/(8n)))<=sqrt(2) <= Lemma 4.3.1.1.

**Corollary 4.4.2.** sum_(n=1..inf) Z_*(n)/sqrt(n) diverges.

**Lemma 4.4.14.** Each of sum_(n=1..inf) Z_*(n)/n! and sum_(n=1..inf) (-1)^(n+1) Z_*(n)/n! converges to an irrational number.
- No proof supplied (results attributed to Sandor [9]).

**Lemma 4.4.15.** sum_(n=1..inf) 1/(n[Z_(S*)(n)]^s) converges for s>0.
- Due to Sandor [7]; no proof supplied.

**Lemma 4.4.16.** For any s>2 (ζ(s) Riemann zeta function):
(1) sum_(n=1..inf) 1/[Z_S(n)]^s=ζ(s-1).
(2) sum_(n=1..inf) 1/[Z_(S*)(n)]^s=ζ(s-1)+ζ(s).
- I_k=((k-1)k/2,k(k+1)/2], J_k=[k(k+1)/2,(k+1)(k+2)/2).
- (1) Z_S(n)=k for n in I_k => sum_(n=1..inf) 1/[Z_S(n)]^s=sum_(k=1..inf) sum_(n in I_k) 1/[Z_S(n)]^s=sum_(k=1..inf) k/k^s=ζ(s-1).
- (2) Z_(S*)(n)=k for n in J_k => sum_(n=1..inf) 1/[Z_(S*)(n)]^s=sum_(k=1..inf) sum_(n in J_k) 1/[Z_(S*)(n)]^s=sum_(k=1..inf) (k+1)/k^s=ζ(s-1)+ζ(s).

[p. 150]

**Lemma 4.4.17.** For any s>1 (ζ(s,α) Hurwitz zeta function):
(1) sum_(n=1..inf) (-1)^n/[Z_S(n)]^s=(1-1/2^s)ζ(s)-(2/4^s)ζ(s,1/4).
(2) sum_(n=1..inf) (-1)^n/[Z_(S*)(n)]^s=-(1-1/2^(s-1))ζ(s).
- I_k,J_k as in Lemma 4.4.16. Both lemmas attributed to Jiangli Gao [10].
- (1) sum_(n in I_k) (-1)^n/[Z_S(n)]^s = -1/k^s for k=1,5,9,...; 0 for even k; +1/k^s for k=3,7,11,.... First sign (-1)^[1+2+...+(k-1)+1].
- Thus full series = -sum_(k=1,5,...) 1/k^s+sum_(k=3,7,...) 1/k^s=sum_(k=1,3,5,...) 1/k^s-2sum_(k=1,5,...) 1/k^s.
- sum_(k=1,3,5,...) 1/k^s=(1-1/2^s)ζ(s); sum_(k=1,5,...) 1/k^s=sum_(k=0..inf) 1/(4k+1)^s=(1/4^s)ζ(s,1/4) => (1).
- (2) sum_(n in J_k) (-1)^n/[Z_(S*)(n)]^s = -1/k^s for k=2,6,10,...; 0 for odd k; +1/k^s for k=4,8,12,.... First sign (-1)^(1+2+...+k).
- Full series=-sum_(k=2,6,...) 1/k^s+sum_(k=4,8,...) 1/k^s=-(1/2^s)sum_(k=1,3,5,...) 1/k^s+(1/4^s)sum_(k=1,2,3,...) 1/k^s=-(1/2^s)(1-1/2^s)sum_(k=1..inf) 1/k^s+(1/4^s)sum_(k=1..inf) 1/k^s.
- [note: the source claims simplification gives (2), but the last displayed expression has an additional factor 1/2^s relative to the stated (2).]

[p. 151] Z(n)=d(n) studied by Zhong Li [11] and Maohua Le [12]. Author follows Le's approach with gaps filled in.

**Lemma 4.4.18.** Z(n)>d(n) for every integer n>120.
- n=p prime>=5 => Z(p)=p-1>2=d(n). Consider composite n.
(1) Z(n)<=d(n) (assumption).
(4.4.1) n=p_1^α_1 p_2^α_2 ... p_i^α_i p_(i+1)^α_(i+1) ... p_s^α_s.
- d(n)=(α_1+1)(α_2+1)...(α_k+1) <= Theorem 0.1, Chapter 0 (k/s discrepancy in source).
(2) f(p^α)=p^(α/2)/(α+1).
(3) f(p_1^α_1)...f(p_k^α_k)=prod_(i=1..k) p_i^(α_i/2)/(α_i+1)=sqrt(n)/d(n)<=sqrt(n)/Z(n)<1 <= (1), Lemma 4.6.
(4.4.2) f(p^α)>1 if p=2,α>=6; >=1 if p=3,α>=2; >=sqrt(5)/2 if p=5,α>=1; >sqrt(5)/2 if p>=7,α>=1.

[p. 152]
(4.4.3) f(p^α)=p^(α/2)/(α+1)>=1 iff p^α>=(α+1)^2; >=sqrt(5)/2 iff p^α>=(5/4)(α+1)^2.
- Last two inequalities of (4.4.2) immediate from (4.4.3). First two from 2^5<6^2, 2^6>7^2, 3<2^2, 3^2>=3^2.
- (4.4.2) contradicts (3) except the following five cases:
(4.4.4) (1) n=2^α,1<=α<=5; (2) n=3p, prime p>=5; (3) n=2^α*p,1<=α<=5, prime p>=3; (4) n=2^α*3p,1<=α<=5, prime p>=5; (5) n=2^α*5^2,1<=α<=5.
- [note: list of exceptions is the printed one, not independently exhaustive by the displayed bounds alone.]
- Case (1): Z(n)=Z(2^α)=2^(α+1)-1>α+1=d(2^α)=d(n) for 1<=α<=5 <= Lemma 4.2.2.
- Case (2): Z(n)=Z(3p)>=p-1>=4=d(3p)=d(n), prime p>=5 <= Corollary 4.2.1(2).
- Case (3): d(n)=2(α+1). Corollary 4.2.1(1): Z(2p)>=p-1>=4=d(2p) for p>=5, with Z(2*3)=3<4=d(6), Z(2*5)=4=d(10).
- Lemma 4.2.16: Z(2^2*p)>=p-1>=6=d(2^2*p) for p>=7 (strict when p=7); Z(2^2*p)>=3p-1>6=d(2^2*p) for p=3,5.
- Lemma 4.2.20: Z(2^3*p)>=p-1>8=d(2^3*p) for p>=11; Z(2^3*p)>=3p>8=d(2^3*p) for p=3,5,7.
- Lemma 4.2.26: Z(2^4*p)>=p-1>=10=d(2^4*p) for p>=11 (strict when p=11); printed Z(2^4*p)>=9p>=10=d(2^4*p) for p=3,5,7.
- Lemma 4.2.27: Z(2^5*p)>=p-1>=12=d(2^5*p) for p>=13 (strict for p=13); Z(2^5*p)>=9p>12=d(2^5*p) for p=3,5,7,11.
[p. 153]
- Case (4): d(n)=4(α+1). Lemma 4.2.18: Z(6p)>=p-1>8=d(6p) for p>=11; Z(6p)>=3p-1>8=d(6p) for p=5,7; printed Z(6*3)=8>6=d(18).
- Lemma 4.2.24: Z(12p)>=p-1>=12=d(12p) for p>=13 (strict when p=13); Z(12p)>=3p-1>12=d(12p) for p=5,7,11; Z(12*3)=8<9=d(36).
- Lemma 4.2.28: Z(24p)>=p-1>=16=d(24p) for p>=17 (strict when p=17); Z(24p)>=3p-1>16=d(24p) for p=7,11,13; Z(24*3)=63>12=d(72).
- Lemma 4.2.29: Z(48p)>=p-1>=20=d(48p) for p>=23 (strict when p=23); Z(48p)>=3p-1>=20=d(48p) for p=7,11,13,17,19 (strict for p=7); Z(48*3)=63>15=d(144), Z(48*5)=95>15=d(240) (printed).
- Lemmas 4.2.29,4.5: Z(96p)>=Z(48p); Z(96p)>=p-1>24=d(96p) for p>=29; Z(96p)>=3p-1>24=d(96p) for p=11,13,17,19,23; Z(96*3)=63>18=d(288), Z(96*5)=255>24=d(480), Z(96*7)=63>24=d(672).
- Case (5): d(2^α*5^2)=d(2^α*5^2)=3(α+1) (printed repeated equality). Z(2^α*5^2)>=Z(5^2)=24>3(α+1)=d(2^α*5^2) for 1<=α<=5 <= Lemma 4.5.
- [note: several intermediate bounds/values as printed are inconsistent (e.g. Lemma 4.2.28's p=11 case, d(240)=15 as printed); p=5 for Z(24p) is not addressed in this case list. Preserve source, not a repaired proof.]

**Corollary 4.4.3.** Let d(n) be divisor function. Then
(4) Z(n)=d(n) has only n=1,3,10;
(5) Z(n)<d(n) has only n=6,36,120;
(6) Z(n)>d(n) for any integer n!=1,3,6,10,36,120.
- From the proof of Lemma 4.4.18. All six exceptional numbers 1,3,6,10,36,120 are triangular.

[p. 154]

**Corollary 4.4.4.** Z(n)+φ(n)>d(n) for any integer n>=1.
- Corollary 4.4.3 except possibly n=6,36,120. φ(6)=φ(2*3)=2, φ(36)=φ(2^2*3^2)=12, φ(120)=φ(2^3*3*5)=32 <= Theorem 0.2 (Chapter 0); direct checks.

**Corollary 4.4.5.** Z(n)+φ(n)=d(n) has no solution.
- Immediate from Corollary 4.4.4; also treated by Zhong Li and Maohua Le [13].

**Lemma 4.4.19.** Z(n)=φ(n) has infinitely many solutions.
- Any prime p>=3: Z(p)=p-1=φ(p). Due to Ashbacher [3].

**Lemma 4.4.20.** Z(n)+φ(n)=n has infinitely many solutions.
- n=3*2^(2k), integer k>=1. Z(n)=Z(3*2^(2k))=2^(2k+1), φ(n)=φ(3*2^(2k))=(3*2^(2k))(1-1/3)(1-1/2)=2^(2k) <= Lemma 4.2.6, Theorem 0.2 (Chapter 0).
- Z(n)+φ(n)=2^(2k+1)+2^(2k)=3*2^(2k)=n. Due to Ashbacher [3].

[p. 154]

**Lemma 4.4.21.** Z(n)+d(n)=n has only solution n=56 (Zhong Li [11]).
- Assume for integer n>=1:
(1) Z(n)+d(n)=n.
(2) n | Z(n)[Z(n)+1]/2=[n-d(n)][n-{d(n)-1}]/2=[n(n+1)+d(n)[d(n)-1]]/2-nd(n).
- n odd => n | d(n)[d(n)-1]/2 => n | d(n)[d(n)-1].
- n even => d(n)[d(n)-1]=(2k-1)n for integer k>=1.
[p. 155]
(3) d(n)[d(n)-1]>=n => [d(n)]^2>n => sqrt(n)/d(n)<1.
- Contradicts (4.4.2) except five cases (4.4.4); consider separately.
- Case (1), n=2^α: Z(n)+d(n)=Z(2^α)+d(2^α)=2^(α+1)+α>2^α=n for α>=1 <= Lemma 4.2.2.
- Case (2), n=3p, prime p>=5: Z(3p)+d(3p)<=p+3<3p=n <= Corollary 4.2.1(2).
- Case (3), n=2^α*p,1<=α<=5: d(n)=2(α+1). Corollary 4.2.1(1): Z(2p)+d(2p)<=p+3<2p for p>=5, Z(2*3)+d(2*3)=3+4>6.
- Lemma 4.2.16: Z(2^2*p)+d(2^2*p)<=3p+5<4p for p>=7; Z(2^2*3)+d(2^2*3)=8+6>12; Z(2^2*5)+d(2^2*5)=15+6>20.
- Lemma 4.2.20: Z(2^3*p)+d(2^3*p)<=7p+7<8p for p>=11; Z(24)+d(24)=15+8<24; Z(40)+d(40)=15+8<40; Z(56)+d(56)=48+8=56.
- Lemma 4.2.26: Z(2^4*p)+d(2^4*p)<=15p+9<16p for p>=11; Z(48)+d(48)=32+10<48; Z(80)+d(80)=64+10<80; Z(112)+d(112)=63+10<112.
- Lemma 4.2.27: Z(2^5*p)+d(2^5*p)<=31p+11<32p for p>=11 (strict inequality for p=11 as printed); Z(96)+d(96)=63+12<96; Z(160)+d(160)=64+12<160; Z(224)+d(224)=63+12<224.
- Case (4), n=2^α*3p,1<=α<=5,p>=5 prime: d(n)=4(α+1). Lemma 4.2.18: Z(6p)+d(6p)<=3p+7<6p for p>=5; Z(6*3)+d(6*3)=8+6=14<18.
- Lemma 4.2.24: Z(12p)+d(12p)<=7p+11<12p for p>=5; Z(12*3)+d(12*3)=8+9=17<36.
[p. 156]
- Lemma 4.2.28: Z(24p)+d(24p)<=15p+15<24p for p>=5; Z(24*3)+d(24*3)=63+12=75>72.
- Lemma 4.2.29: Z(48p)+d(48p)<=31p+19<48p for p>=3; Z(48*3)+d(48*3)=63+15=78<144.
- Lemma 4.2.30: Z(96p)+d(96p)<=59p+23<96p for p>=3; Z(96*3)+d(96*3)=63+18=81<288.
- Case (5), n=2^α*5^2,1<=α<=5, check directly: Z(50)+d(50)=24+6<50; Z(100)+d(100)=24+9<100; Z(200)+d(200)=175+12<200; Z(400)+d(400)=224+15<400; Z(800)+d(800)=575+18<800.
- [note: proof inherits the exceptions-list gap from Lemma 4.4.18, has upper bounds smaller than some values allowed by cited lemmas (e.g. p+3 vs Z(2p)=p and d(2p)=4), and several printed explicit Z values are inconsistent with the source's earlier formulas. No corrections made.]

**Lemma 4.4.22.** The only solutions of Z(n)=σ(n) are n=2^k,k>=1.
- Due to Maohua Le [12], whose proof uses an incomplete result of Ibstedt [4]. See Conjecture 4.5.2 in §4.5.
- Directly Z(2^k)=2^(k+1)-1=σ(2^k); no proof of converse supplied.

**Definition 4.4.1.** Integer n>=1 is pseudo Smarandache perfect iff n=sum_(i=1..k) Z(d_i), where d_1=1,d_2,...,d_k are the proper divisors of n.
- Ashbacher [14] reports only n=4,6,471544 below 10^6. But 471544=8p with prime p=58943, proper divisors 1,2,4,8,p,2p,4p. 8 | (p+1)=58944 => Z(p)=p-1, Z(2p)=p, Z(4p)=p <= Lemma 4.2.4 => n=471544>sum_(i=1..k) Z(d_i).
- Therefore 471544 not pseudo Smarandache perfect; 6 also perfect in ordinary sense.

[p. 157]

**Lemma 4.4.23.** Any solution of
(1) [Z(n)]^2+Z(n)=2n
is of form n=k(k+1)/2,k>=1.
- Positive root of [Z(n)]^2+Z(n)-2n=0: Z(n)=(sqrt(8n+1)-1)/2.
- Integer solution only if 8n+1=x^2, integer x>=3.
(2) 8n=(x-1)(x+1).
- x-1,x+1 same parity, both even <= (2). Let x-1=2k,k>=1 integer => 8n=2k(2k+2) => n=k(k+1)/2.

**Lemma 4.4.24.** The solution of S(n)=Z(n) is n=tp, with t | (p-1)! and Z(tp)=p.
- Let S(n)=Z(n)=m for integers n,m>=1, n=q_1^α_1 q_2^α_2 ... q_j^α_j q_(j+1)^α_(j+1) ... q_k^α_k, primes p_1,...,p_k (printed names differ, not necessarily ordered).
- If m even, n | m(m+1)/2 => for some 1<=j<=k, q_1^α_1...q_j^α_j | m/2 and q_(j+1)^α_(j+1)...q_k^α_k | (m+1).
- n | m! => q_1^α_1...q_j^α_j | (m/2)!, q_(j+1)^α_(j+1)...q_k^α_k | (m-1)! => n | (m-1)! => S(n)<=m-1, contradiction.
[p. 158]
- m odd: q_1^α_1...q_j^α_j | m; q_(j+1)^α_(j+1)...q_k^α_k | (m+1)/2 and | (m-1)!.
- If m composite, m=p^β p_1^β_1 ... p_r^β_r with p^β=max{p^β,p_1^β_1,...,p_r^β_r}. For some 1<=j<=k, q_1^α_1...q_j^α_j | (p^β)! and q_(j+1)^α_(j+1)...q_k^α_k | (m-1)! => n | (m-1)!, contradiction.
- If m=p^β, β>=2: n does not divide (m-1)! but n | (p^β)!=1*2*...*(2p)*...*p^2*...*(2p^2)*...*p^(β-1)*...*(2p^(β-1))*...*p^β. Hence power of p in n is more than β(β-1); then n does not divide p^β(p^β+1)/2, contradiction.
- Hence m prime, m=p; solve S(n)=p,Z(n)=p. Lemma 3.3.4 (Chapter 3) gives result.
- [note: source's argument does not handle empty factor blocks or the n=1 convention; the stated power bound and factorial-divisibility implications are preserved, not repaired.]

**Example 4.4.4.** For prime p with 4 | (p+1), Z(2p)=p=S(2p); n=2p gives infinitely many solutions of S(n)=Z(n).

**Example 4.4.5.** Prime p>=5 with 3 | (p+1): S(3p)=p=Z(3p).

**Example 4.4.6.** An even perfect number n=2^k(2^(k+1)-1) solves S(n)=Z(n):
- Z(2^k*p)=Z(2^(k+1)(2^(k+1)-1)/2)=2^(k+1)-1=S(2^k*p) <= Lemma 4.2.1, Remark 3.3.2 (Chapter 3).
- Unnumbered: Z(p)=p-1<p=S(p) => Z(n)<S(n) infinitely often; Z(2^k)=2^(k+1)-1>2^k>=S(2^k) => Z(n)>S(n) infinitely often.

[p. 159]

**Lemma 4.4.25.** Z(S(n))=Z(n) has infinitely many solutions.
- Any solution S(n)=n works, e.g. n=p prime>=3. Another set n=(p-1)p/2, prime p>=3. (p-1)/2<p; Z((p-1)p/2)=p-1, S((p-1)p/2)=p <= Lemma 4.2.1 and factorization.
- Printed chain Z(S(n))=Z(S((p-1)p/2))=Z(p)=p-1=S((p-1)p/2)=S(n).
- [note: final two terms S instead of Z conflict with the preceding S((p-1)p/2)=p.]

**Lemma 4.4.26.** S(Z(n))=S(n) has infinitely many solutions.
- n=2p, prime p>=3 with 4 | (p+1): S(Z(n))=S(Z(2p))=S(p)=p=S(2p)=S(n).

**Lemma 4.4.27.** S(Z(n))=Z(n) has infinitely many solutions.
- n=2p, prime p>=3 with 4 | (p+1): S(Z(n))=S(p)=p=Z(2p)=Z(n).

**Lemma 4.4.28.** Z(S(n))=S(n) has no solution.
- Lemma 4.4.1; inherits its n=1 exception if S(1)=1.

**Lemma 4.4.29.** Infinitely many n satisfy S(Z(n))>Z(S(n)).
- n=2p, prime p>=3 with 4 | (p+1). Printed chain S(Z(n))=S(p)=p>p-1=Z(p)=Z(S(p)). [note: S(p) appears instead of S(n) in last term; S(n)=p for the chosen n.]
- Due to Maohua Le [15].

**Lemma 4.4.30.** Infinitely many n satisfy S(Z(n))<Z(S(n)).
- n=p, prime p>=3; S(Z(n))=S(Z(p))=S(p-1)<p-1=Z(p)=Z(S(p)).
- Due to Maohua Le [15]. [note: strict inequality not valid for p=3; infinite family asserted.]

Ashbacher [3] conjectures infinitely many integers n with Z(n)!=S(n) and Z(n)S(n) square; author states next lemma confirms it.

**Lemma 4.4.31.** Let p be prime of form
(1) p=8a+3
for integer a>=1 with 3a+1=x^2 for integer x>=2. Let q be another prime of form
(2) q=kp+8
for integer k>=1. Then Z(pq)S(pq) is a perfect square.
[p. 160]
- Corollary 4.2.17 => Z(pq)=qx^2; S(pq)=q => Z(pq)S(pq)=(qx^2)q=(qx)^2.

**Corollary 4.4.6.** Infinitely many n have Z(n)!=S(n) but Z(n)S(n) a perfect square.
- Let q prime of form
(*) q=11a+8, integer a>=1.
- Corollary 4.2.17 => Z(11q)=4q => Z(11q)S(11q)=(4q)q=(2q)^2.
- Infinitely many primes of form (*).
- [note: Corollary 4.2.17 as printed requires p>=13, but here p=11.]

**Example 4.4.7.** Successive primes q=19,41,107,151,173,239,283,349,... from Corollary 4.4.6; for each of those eight q the source gives Z(11*q)S(11*q)=(2*q)^2.

**Lemma 4.4.32.** liminf_(n->inf) n/Z(n)=0.
- Primes p,q with q=kp-1, integer k>=1, n=pq. Printed n/Z(n)=pq/Z(pq)=pq/q=1/p <= Corollary 4.2.4; claimed arbitrarily small for infinitely many primes q.
- [note: pq/q=p, not 1/p, and the claim contradicts Z(n)<=2n-1 for n>=4 (Lemma 4.3).]

**Lemma 4.4.33.** Given successive values Z(1)=1,Z(2)=3,Z(3)=2,Z(4)=7,Z(5)=4,..., concatenate to r=0.13274.... Then r is irrational.
- Assume rational => a group of consecutive digits recurs infinitely often. Let N=t_1 t_2 ... t_i in recurring group correspond to n, Z(n)=N.
- Z(k)!=N for any integer k>N(N+1)/2 <= Lemma 4.2.1, as cited.
- Hence N cannot recur infinitely often, contradiction.
- [note: proof assumes a recurring group of decimal digits aligns with an entire Z(n) value, not established by periodicity.]

End of §4.4.

### 4.5 Some Observations and Remarks

[p. 161]

**Remark 4.5.1.** Kashihara [1] asks:
(1) Is there any integer n with Z(n)>Z(n+1)>Z(n+2)>Z(n+3)?
(2) Is there any integer n with Z(n)<Z(n+1)<Z(n+2)<Z(n+3)?
- Affirmative examples (longer runs than requested):
  (1) Z(256)=511>256=Z(257)>Z(258)=128>111=Z(259)>Z(260)=39.
  (2) Z(159)=53<64=Z(160)<Z(161)=69<80=Z(162)<Z(163)=162.
- Ashbacher [3] provides seven consecutive increasing and decreasing terms starting at n=18886 and n=7561 respectively.

**Remark 4.5.2.** Proof of Lemma 4.4.2 shows Z(n+1)-Z(n) unbounded above and below (as asserted). Minimum |Z(n+1)-Z(n)| is 1; from the values of Z(n) the author conjectures |Z(n+1)-Z(n)|=1 iff n=2,5.
- [note: Lemma 4.4.2's displayed construction proves unboundedness above; the minimum claim presumes the later Conjecture 4.5.4.]

**Remark 4.5.3.** Ashbacher [3] asks whether a value of k exists for which Z(kn)=n has only finitely many solutions. Author says Lemma 4.4.4 answers negatively. [note: lemma has k>=2, not k=1.]

**Remark 4.5.4.** Z(n)=φ(n) has infinitely many solutions n=p, prime p>=3 <= Lemma 4.4.19; Ashbacher [3] gives second family n=2p with p prime, 4 | (p-1), and asks whether other infinite families exist.
- Z(kp)=p-1 for prime p with 2k | (p-1) <= Lemma 4.2.4.
- φ(kp)=φ(k)φ(p) (multiplicativity) => Z(kp)=φ(kp) iff φ(k)=1 iff k=1,2.
- Author concludes any solution of form n=kp must have k=1,2. [note: derivation restricted to 2k | (p-1), not arbitrary kp.]
- For prime p with 4 | (p-1), Z(2p)=p-1 <= Corollary 4.2.1(1); φ(2p)=2p(1-1/2)(1-1/p)=p-1=Z(2p) <= Theorem 0.2 (Chapter 0).

[p. 162]

**Remark 4.5.5.** Z(2n)/Z(n) can be arbitrarily large <= Lemma 4.4.6, and Z(2n)/Z(n)=1 has infinitely many solutions.
- Prime p=4a+1, integer a>=1; n=p^k, integer k>=1. Z(2n)/Z(n)=Z(2p^k)/Z(p^k)=(p^k-1)/(p^k-1)=1 <= Lemmas 4.2.3,4.2.14.
- p=5,n=5^2,5^3,5^4: ratios 24/24=1,124/124=1,624/624=1.
- p=13,n=13^2,13^3: ratios 168/168=1,2196/2196=1.
- Keeping k=1 (printed), n=5^2,13^2,17^2,29^2,37^2,41^2; further ratios Z(2*17^2)/Z(17^2)=288/288=1, Z(2*29^2)/Z(29^2)=840/840=1, Z(2*37^2)/Z(37^2)=1368/1368=1, Z(2*41^2)/Z(41^2)=1680/1680=1. [note: examples use k=2, not printed k=1.]
- Second infinite family: prime p=4a-1, integer a>=1; n=p^k, any even integer k>=2. Same ratio (p^k-1)/(p^k-1)=1 <= Lemmas 4.2.3,4.2.14.
- p=3: ratios for n=3^2,3^4,3^6 are 8/8=1,80/80=1,728/728=1. p=7: ratios for n=7^2,7^4 are 48/48=1,2400/2400=1.
- [note: Lemma 4.2.14's stated k>=3 does not directly cover all k used here.]

**Remark 4.5.6.** Z(3n)/Z(n)=1 has infinitely many solutions.
- n=p^2, prime p>=3. Z(3n)/Z(n)=Z(3p^2)/Z(p^2)=(p^2-1)/(p^2-1)=1 <= Lemma 4.2.3, Corollary 4.2.2(2).
- [note: cited corollary requires p>=5, not p>=3.]

[p. 163]

**Conjecture 4.5.1.** Z(n)=2n-1 iff n=2^k for some integer k>=0.
- Let Z(n)=m_0=2n-1 for integer n>=1, n | m_0(m_0+1)/2. True for n=1 (k=0); author says n must be composite.
- Let Z(2n)=m_1; aim m_1=2m_0+1. n | (m_0+1)/2 => 2n | 2(m_0+1)/2=((2m_0+1)+1)/2.
- Source asserts 2n does not divide 2(m+1)/2=((2m+1)+1)/2 for all 1<=m<=m_0-1.
- Hence (claimed) m_1=2m_0+1=2(2n-1)+1=2^2*n-1.
- Z(n)=2n-1 => Z(2n)=2^2*n-1 => iteratively Z(2^k*n)=2^(k+1)*n-1 for any integer k>=1.
- Z(1)=1 => Z(2^k)=2^(k+1)-1.
- [note: the displayed divisibilities are not a full minimality proof for Z(2n); only the power-of-2 direction is concluded here, not the converse.]

**Conjecture 4.5.2.** If n is not of the form 2^k for some integer k>=0, then Z(n)<n.
- Z(n)=n excluded by Lemma 4.4.1 (as cited). Suppose Z(n)=m_0>n. n composite, not p^k (prime p>=3,k>=0).
- Let m_0=an+b, integers a>=1,1<=b<=n-1.
- m_0(m_0+1)=(an+b)(an+b+1)=n(a^2*n+2ab+a)+b(b+1).
- Source infers n | m_0(m_0+1) iff b+1=n; Conjecture 4.5.1 then gives n=2^k, claimed contradiction.
- [note: inference about b+1 is not generally valid for composite n; depends on unproved Conjecture 4.5.1 as well.]

[p. 164]

**Conjecture 4.5.3.** Z(n)=n-1 iff n=p^k for some prime p>=3,k>=1.
- Let Z(n)=m_0=n-1 for integer n>=2. 2 | m_0 and n | (m_0+1); n does not divide m+1 for any 1<=m<=m_0-1.
- Let Z(n^2)=m_1. n | (m_0+1) => n^2 | (m_0+1)^2=(m_0^2+2m_0)+1; n^2 does not divide (m+1)^2=(m^2+2m)+1 for all 1<=m<=m_0-1.
- Author infers m_1=m_0^2+2m_0=(n-1)^2+2(n-1)=n^2-1; 2 | m_0 => 2 | m_1.
- Z(n)=n-1 => Z(n^2)=n^2-1 => Z(n^(2k))=n^(2k)-1 for any integer k>=1 (printed).
- Let Z(n^(2k+1))=m_2, integer k>=1. n | (m_0+1) => n^(2k+1) | (m_0+1)^(2k+1)=[(m_0+1)^(2k+1)-1]+1; n^(2k+1) does not divide (m+1)^(2k+1)=[(m+1)^(2k+1)-1]+1 for all 1<=m<=m_0-1.
- Author infers m_2=(m_0+1)^(2k+1)-1=n^(2k+1)-1; 2 | m_0 => 2 | m_2.
- Z(n)=n-1 => Z(n^(2k+1))=n^(2k+1)-1 for any integer k>=1; hence Z(n)=n-1 => Z(n^k)=n^k-1 for any integer k>=1.
- Since Z(p)=p-1 for prime p>=3, Z(p^k)=p^k-1.
- [note: arguments test only perfect-power candidates, not all smaller indices; converse not established.]

**Remark 4.5.7.** Kashihara [1] proposes finding all n with Z(n+1)=Z(n). Leads to Conjecture 4.5.4.

[p. 165]

**Conjecture 4.5.4.** For any integer n>=1, Z(n+1)!=Z(n).
- Suppose Z(n+1)=Z(n)=m_0 for n in Z^+,m_0>=1. n | m_0(m_0+1)/2 and (n+1) | m_0(m_0+1)/2 => n(n+1) | m_0(m_0+1)/2 since (n,n+1)=1.
- Z(n(n+1))<=m_0; also Z(n(n+1))>=Z(n)>=m_0 <= Lemma 4.5 => Z(n(n+1))=m_0.
- n(n+1) | m_0(m_0+1)/2 => n(n+1)/2 | m_0(m_0+1)/2 => Z(n(n+1)/2)<=m_0.
- Z(n(n+1)/2)=n<=m_0=Z(n) <= Lemma 4.2.1, asserted contradiction to Conjecture 4.5.2.
- [note: this argument invokes an unproved conjecture and does not separately treat n a power of 2.]

**Remark 4.5.8.** Kashihara [1] asks: Given integer m_0>=1, how many n have Z(n)=m_0?
(4.5.1) Z^(-1)(m_0)={n: n in Z^+, Z(n)=m_0}.
- Defined for all m_0 in Z^+ <= Lemma 4.2.1; n_max=m_0(m_0+1)/2 in Z^(-1)(m_0), the largest element, so nonempty.
- n in Z^(-1)(m_0) iff (1) n | m_0(m_0+1)/2; (2) n does not divide m(m+1)/2 for any m with 3<=m<=m_0-1 (printed lower bound 3).
- Examples Z^(-1)(1)={1}, Z^(-1)(2)={3}, Z^(-1)(8)={8,12,18,36}.
(4.5.2) For any n_1,n_2 in Z^+, n_1 R n_2 iff Z(n_1)=Z(n_2).
[p. 166]
- R equivalence relation on Z^+ (easy verification); equivalence classes Z^(-1)(m), m in Z^+, with:
(1) sum_(m=1..inf) Z^(-1)(m)=Z^+ (printed summation sign);
(2) Z^(-1)(m_1) intersect Z^(-1)(m_2)=empty set if m_1!=m_2.
- Thus each n in Z^+ belongs to exactly one class.
- Let C(m_0) be number of elements of Z^(-1)(m_0) for integer m_0>=1. Then
  1<=C(m_0)<=d(m_0)[d((m_0+1)/2)-1] if m_0 odd;
  1<=C(m_0)<=d(m_0/2)[d(m_0+1)-1] if m_0 even.
- d(n) counts divisors including 1,n. Upper bound not tight.
- For prime p>=3, Z(p)=p-1 <= Lemma 4.2.3 => p in Z^(-1)(p-1).
- If n in Z^(-1)(p-1), n | p(p-1)/2. Author says n must divide p, else n | (p-1)/2 => n | (p-1)(p-2)/2 => Z(n)<=p-2, contradiction. Concludes every element of Z^(-1)(p-1) is a multiple of p, with minimum p; for prime p>=5 at least two elements p,p(p-1)/2.
- If p prime factor of m_0(m_0+1)/2, source asserts p in Z^(-1)(m_0) iff p-1>=m_0, i.e. p>=m_0+1, using Z(p)=p-1.
- [note: (2) omits m=1,2 from the nondivisibility criterion; the displayed C bound fails at m_0=1 (and the printed inequalities are retained); "n must divide p" conflicts with "multiple of p"; final equivalence uses >= rather than the equality in (4.5.1).]

- By Lemma 4.4.3, Z(n)/Z(n+1)=2 has solutions. Limited search n<=5000 reports exactly 21: n=73,193,673,1153,1201,1321,1657,1753,2017,2137,2401,2473,2593,3217,3313,3361,3481,3697,3721,4057,4177.

[p. 167]

**Question 4.5.1.** Does Z(n)/Z(n+1)=k (k>=2) (1) have infinitely many solutions when k=2? (2) have solutions for k!=2?

- Lemma 4.4.5 gives infinitely many solutions n/Z(n)=k (k>=2).
- For k=2 further family n=2p^a, prime p with 4 | (p+1), odd integer a: n/Z(n)=2p^a/Z(2p^a)=2p^a/p^a=2 <= Lemma 4.2.14.
- For k=3 family n=3p^a, prime p with 3 | (p+1), odd integer a: n/Z(n)=3p^a/Z(3p^a)=3p^a/p^a=3 <= Lemma 4.2.15.

**Question 4.5.2.** Does n/Z(n)=k (k>=2) have other solutions? Does it have solutions for 0<k<1?

**Question 4.5.3.** Does Z(n+1)/Z(n)=k (1) have solutions when k>=3 is odd? (2) have infinitely many solutions when k is even? when k is odd? Related to Lemma 4.4.8.

**Question 4.5.4.** (Ashbacher [3]) What is the minimum s_0 such that sum_(n=1..inf) 1/[S(n)+Z(n)]^s converges for all s>s_0?
- Ashbacher proves divergence for s=1: let p_n be n-th prime.
- sum_(n=1..inf) 1/(S(n)+Z(n)) > sum_(n=1..inf) 1/(S(p_n)+Z(p_n))=sum_(n=1..inf) 1/[p_n+(p_n-1)] > (1/2)sum_(n=1..inf) 1/p_n > inf (source notation).

[p. 168] Chapter closes with questions described as old but still open.

**Question 4.5.5.** Are there solutions to:
(1) Z(n+2)=Z(n+1)+Z(n)?
(2) Z(n)=Z(n+1)+Z(n+2)?
(3) Z(n+2)=Z(n+1)Z(n)?
(4) Z(n)=Z(n+1)Z(n+2)?
(5) Z(n+2)+Z(n)=2Z(n+1)?
(6) Z(n+2)Z(n)=[Z(n+1)]^2?

**Question 4.5.6.** Are there infinitely many instances of 3 consecutive increasing or decreasing terms in {Z(n)}_(n=1..inf)?

**Problem 4.5.1.** Find all solutions of Z(n)+1=S(n).
- For prime p>=3, Z(p)=p-1, S(p)=p => n=p solves equation. Are there other solutions?

**Question 4.5.7.** Given a palindromic number n, what is largest k such that Z^r(n) palindromic for all 1<=r<=k, with Z^r(n) the r-fold composition of Z with itself?
- Palindromic: reads same forwards and backwards. Starting with palindromic prime 101 and using Lemma 4.2.4 in some cases, n=303,404,606,707,808,909,1111 give palindromic values: Z(303)=101, Z(404)=303=Z(606)=Z(808), Z(707)=202, Z(909)=404, Z(1111)=505.
- Ashbacher [3]: Z^3(909)=Z^2(404)=Z(303)=101.
- Prime 131 gives Z(262)=131=Z(1441)=Z(2882).
- These palindromes also palindromic with respect to S, e.g. S(101n)=101 for 1<=n<=9.
- Other examples: Z(444)=111=Z(777)=Z(888) (111 not prime); Z(1001)=77=Z(3003), Z(2002)=363 (1001 not prime).

End of chapter's mathematical text. [p. 169] References only; used references in Cites, full bibliography omitted per protocol.

## Computations

[p. 90] Elementary divisibility calculations and explicit residue tables are retained in Proofs. [p. 119] The table of 64 values by residue for Z(96p) is reproduced in Lemma 4.2.30; the derivation is the 64-case calculation in its proof.

[p. 144–147] Examples 4.4.1–4.4.3: explicit ratios for chosen primes, using the preceding lemmas and prime progressions 11+40t and 9+40t; all printed ratios in Proofs.

[p. 153–156] Explicit checks in the divisor-function inequalities/equations are retained under Lemmas 4.4.18, 4.4.21 and their corollaries. [p. 156] Ashbacher [14] reports three pseudo Smarandache perfect numbers below 10^6 (4,6,471544); author rejects 471544 using its factorization and Lemma 4.2.4. Search algorithm and runtime not given.

[p. 160–162] Example 4.4.7 and Remarks 4.5.1, 4.5.5 retain prime and prime-power examples, monotone consecutive values, and the reported seven-term runs.

[p. 166] Limited search for Z(n)/Z(n+1)=2 with n<=5000 reports 21 solutions: 73,193,673,1153,1201,1321,1657,1753,2017,2137,2401,2473,2593,3217,3313,3361,3481,3697,3721,4057,4177. Search method and runtime unspecified; the list is as printed, not a new computation.

[p. 168] Palindromic inputs/iterates in Question 4.5.7 reproduced in Proofs.

## Remarks

[p. 95] Remark 4.2.1 (nonmultiplicativity and nonadditivity) and [p. 125] Remark 4.2.2 (Diophantine equations for Z(pq)) retained in Proofs. [p. 102] The author observes many cases may be necessary for Z(p*2^k) (18 for p=19). [p. 146–147] Remarks 4.4.1–4.4.2 retain the choice of k and the claimed restriction on Z(n)/n.

[p. 161–166] Remarks 4.5.1–4.5.8 preserved in full mathematical detail in Proofs: monotone consecutive terms; unbounded differences and conjectured unit gaps only at n=2,5; Z(kn)=n; Z(n)=φ(n); families with Z(2n)=Z(n) and Z(3n)=Z(n); equal consecutive values; cardinalities of inverse images. Four numbered conjectures as stated by the author:
- Conjecture 4.5.1 (p. 163): Z(n)=2n-1 iff n=2^k, integer k>=0.
- Conjecture 4.5.2 (p. 163): if n is not 2^k for some integer k>=0 then Z(n)<n.
- Conjecture 4.5.3 (p. 164): Z(n)=n-1 iff n=p^k, prime p>=3,k>=1.
- Conjecture 4.5.4 (p. 165): for any integer n>=1, Z(n+1)!=Z(n).
The author's attempted arguments, incomplete implications, and discrepancies are recorded with the numbered statements.

[p. 167–168] Questions 4.5.1–4.5.7 and Problem 4.5.1 as stated in the source: existence/infinitude for Z(n)/Z(n+1)=k, n/Z(n)=k, Z(n+1)/Z(n)=k; convergence threshold s_0 for sum 1/[S(n)+Z(n)]^s; the six additive, multiplicative and progression equations of Question 4.5.5; infinitely many increasing/decreasing triples; classification of Z(n)+1=S(n); maximum palindromic iteration depth. Exact ranges, equations and examples in Proofs. No updated solutions or external corrections are supplied.

[p. 169] Coverage complete: all PDF pages 90–169 of the requested chapter. Reference-list page included for attribution only. Source errors and proof gaps marked inline, not repaired. Independent check remains outstanding.

## Cites

[p. 90]
- [1] Kashihara 1996: introduction of the pseudo Smarandache function, Definition 4.1; elementary properties in Lemmas 4.2–4.6; explicit expressions in Lemmas 4.2.1–4.2.3; series Lemmas 4.4.9–4.4.10; questions in Remarks 4.5.1, 4.5.7, 4.5.8.
- [2] Ibstedt 1997: equivalent Definition 4.2; elementary properties summarized in Lemmas 4.2–4.6; expression for Z(pq), Theorem 4.2.1 (p. 123–124).
- [3] Ashbacher 1998: elementary properties in Lemmas 4.2–4.6; explicit expressions in Lemmas 4.2.1–4.2.3,4.2.6–4.2.7; Lemmas 4.4.2,4.4.19–4.4.20,4.4.33; conjecture preceding Lemma 4.4.31; examples/questions in Remarks 4.5.1,4.5.3–4.5.4, Questions 4.5.4,4.5.7.
- [4] Ibstedt 2001: expression for Z(7*2^k) in Lemma 4.2.8; different proof here; incomplete result used by [12] for Lemma 4.4.22.

- [5] Gioia 2001: Theorem 2.12.2, linear Diophantine equation qy-px=1, cited for Lemma 4.2.31 (p. 124).

- [6] Sandor 2002: definition of Z_*(n), Definition 4.3.1.1.
- [7] Sandor 2004: additive analogues, Definitions 4.3.2.1–4.3.2.2; series Lemma 4.4.15.
- [8] Pinch 2005: Lemmas 4.4.5–4.4.7 (modified proofs here), convergence criterion Lemma 4.4.11.
- [9] Sandor 2002: limits and series involving dual, Lemmas 4.4.12–4.4.14 and Corollaries 4.4.1–4.4.2.
- [10] Jiangli Gao 2006: zeta identities Lemmas 4.4.16–4.4.17.
- [11] Zhong Li 2001: Z(n)=d(n) and Z(n)+d(n)=n, Lemmas 4.4.18,4.4.21.
- [12] Maohua Le 2004: approach to Lemma 4.4.18; Lemma 4.4.22 (uses incomplete result [4]).
- [13] Zhong Li and Maohua Le 2000: equation Z(n)+φ(n)=d(n), Corollary 4.4.5.
- [14] Ashbacher 2004: reported search for pseudo Smarandache perfect numbers, discussed after Definition 4.4.1.
- [15] Maohua Le 2000: inequalities between S(Z(n)) and Z(S(n)), Lemmas 4.4.29–4.4.30.

[p. 169] Bibliographic years from chapter references; unused full bibliography omitted per protocol.
