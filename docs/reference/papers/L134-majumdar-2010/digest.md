L134 | pp 90-93 of 80 | partial

# The Pseudo Smarandache Function

## Results

[p. 90] Z(n) is the first positive triangular-number index at which n divides the triangular number (Definition 4.1), equivalently determined by the least positive k for which 1+8kn is a perfect square (Definition 4.2).

[p. 91] Z(n)=1 iff n=1; Z(n)=2 iff n=3. For n>=4, 3<=Z(n)<=2n-1 and Z(n)>=(sqrt(1+8n)-1)/2>sqrt(n). For odd n>=3, Z(n)<=n-1. For composite n>=4, Z(n)>=max{Z(d): d | n} (Lemmas 4.2–4.6).

[p. 92] §4.1 supplies elementary divisibility lemmas for the explicit expressions in §4.2. No numbered main theorem occurs in the covered pages; the exact numbered definitions and lemmas follow.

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

## Computations

[p. 90] No reported numerical computation or search in pp. 90–93; elementary base cases and divisibility calculations are included in Proofs.

## Remarks

[p. 93] No numbered remarks, conjectures, or open questions in the covered portion. Source inconsistencies are marked inline. Coverage stops at the end of §4.1; continue with §4.2 (PDF p. 94).

## Cites

[p. 90]
- [1] Kashihara 1996: introduction of the pseudo Smarandache function, Definition 4.1; elementary properties summarized in Lemmas 4.2–4.6.
- [2] Ibstedt 1997: equivalent Definition 4.2; elementary properties summarized in Lemmas 4.2–4.6.
- [3] Ashbacher 1998: elementary properties summarized in Lemmas 4.2–4.6.

Bibliographic years taken from the chapter references (PDF p. 169).
