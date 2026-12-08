L134 | pp 90-111 of 80 | partial

# The Pseudo Smarandache Function

## Results

[p. 90] Z(n) is the first positive triangular-number index at which n divides the triangular number (Definition 4.1), equivalently determined by the least positive k for which 1+8kn is a perfect square (Definition 4.2).

[p. 91] Z(n)=1 iff n=1; Z(n)=2 iff n=3. For n>=4, 3<=Z(n)<=2n-1 and Z(n)>=(sqrt(1+8n)-1)/2>sqrt(n). For odd n>=3, Z(n)<=n-1. For composite n>=4, Z(n)>=max{Z(d): d | n} (Lemmas 4.2–4.6).

[p. 92] §4.1 supplies elementary divisibility lemmas for the explicit expressions in §4.2. No numbered main theorem occurs in the covered pages; the exact numbered definitions and lemmas follow.

[p. 94] Lemmas 4.2.1–4.2.5 and Corollaries 4.2.1–4.2.2 give triangular-number, prime-power, and selected products with primes and prime squares. Lemmas 4.2.6–4.2.13 give residue-class formulas for Z(p*2^k), p=3,5,7,11,13,17,19,31 and k>=1; Lemmas 4.2.14–4.2.15 treat Z(2p^k), Z(3p^k). Remark 4.2.1 states that Z is neither multiplicative nor additive.

[p. 105] Lemmas 4.2.16–4.2.25 give residue-class formulas for Z(np) with n=4,5,...,13 under the stated prime conditions. Exact statements, including source discrepancies, are in Proofs.

## Notation

[p. 90]
- Z^+: positive integers.
- T(m)=m(m+1)/2, m in Z^+, the m-th triangular number.
- Z(n): pseudo Smarandache function; m_0=Z(n), T(m_0)=kn with k in Z^+.
- S(n): Smarandache function (the chapter contrasts it with Z(n)).
- p: prime where specified; k: integer with the range in each statement.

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

## Computations

[p. 90] No reported numerical computation or search in pp. 90–111; elementary base cases and divisibility calculations are included in Proofs.

## Remarks

[p. 95] Remark 4.2.1 (nonmultiplicativity and nonadditivity) is preserved in Proofs. No open questions are stated in the covered portion. [p. 102] The author observes that the number of cases required for Z(p*2^k) can become large (18 for p=19). Source discrepancies and proof gaps are marked inline.

[p. 111] Coverage stops at the end of Lemma 4.2.25, the end of the author's announced group of formulas for Z(4p) through Z(13p). Continue with Lemma 4.2.26, PDF p. 112, within §4.2.

## Cites

[p. 90]
- [1] Kashihara 1996: introduction of the pseudo Smarandache function, Definition 4.1; elementary properties summarized in Lemmas 4.2–4.6; explicit expressions in Lemmas 4.2.1–4.2.3.
- [2] Ibstedt 1997: equivalent Definition 4.2; elementary properties summarized in Lemmas 4.2–4.6.
- [3] Ashbacher 1998: elementary properties summarized in Lemmas 4.2–4.6; explicit expressions in Lemmas 4.2.1–4.2.3 and 4.2.6–4.2.7.
- [4] Ibstedt 2001: expression for Z(7*2^k) in Lemma 4.2.8; proof here differs from Ibstedt's.

Bibliographic years taken from the chapter references (PDF p. 169).
