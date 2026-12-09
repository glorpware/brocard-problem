L147 | pp 1-16 of 16 | done

# Non-equal neighboring model for factorials (mod p)

## Results

[p. 1] **Conjecture 1 (R. Stauduhar).** For prime p, let h(p) be the number of distinct residue classes of 1!, 2!, ..., (p-1)! (mod p). Then lim_(p->inf) h(p)/p = 1 - 1/e. [22]

[p. 2] **Conjecture 2 (CZ [6]).** For any integer k >= 0, the proportion of y in Z_p for which exactly k positive integers 1 <= x <= p-1 satisfy x! ≡ y (mod p) tends to 1/(ek!) as p -> inf. For k=0 this is Conjecture 1; the proposed multiplicity distribution is Poisson with λ=1.

[p. 2] **Theorem 1.** Let λ in (0,1], γ in [0,1), δ in (0,(1-γ)/2), and integer k >= 0. Suppose integers n,M satisfy k <= n <= M and M = n/λ + O(n^γ), uniformly on λ and k as n -> inf with γ fixed. Then
(Th1.a) (1/|U|) |{x in U : |m_k(x)/n - (λ^k/k!)e^(-λ)| < n^(-δ)}| = 1 - O_(k,λ)(n^(γ+2δ-1)).
The O constant can depend on fixed k,λ.

[p. 9] **Theorem 2.** Let λ in (0,1], γ in [0,1), and integer k >= 0. Suppose integers M,n satisfy k <= n <= M and M = n/λ + O(n^γ), uniformly on λ and k as n -> inf with γ fixed. Then
(19) A(k;M,n) = (λ^k/k!)e^(-λ)(1+O_(k,λ)(n^(γ-1))).

[p. 14] **Theorem 3.** Let λ in (0,1], γ in [0,1), and integer k >= 0. Suppose integers M,n satisfy k <= n <= M and M = n/λ + O(n^γ), uniformly on λ and k as n -> inf with γ fixed. Then
(43) M_2(k;M,n) = O_(k,λ)(n^(γ-1)).

These are results for the average over the non-equal-neighbor model, not results for the single sequence of factorials modulo p. Statements and argument below follow the paper, including its apparent inconsistencies; notes identify them without supplying replacement proofs.

## Notation

[p. 2] Script M: set of M>0 positive integers. Script N: n-element subset of script M, n positive. U: n-tuples in script M^n with unequal adjacent entries.
(1) m_k(x) = |{y in script N : y is represented exactly k times in x}|.
For actual factorials mod p, neighboring x!, (x+1)! differ for 1 <= x <= p-2. The paper describes script M as all residue classes mod p and script N as the actual values attained by x! mod p, 1 <= x <= p, allowing repetitions. [note: this description of N as having repeated values does not match the definition as a fixed n-element subset.]

[p. 3] p_k: kth prime; s_k: kth element of the increasing set
(2) SP = union_(k>=2) {k^2 p : p prime}.
[p. 4] U(M,n) = {x=(x_1,...,x_n) in script M^n : x_j != x_(j+1), 1 <= j <= n-1}, in section 2 with n>=2,M>=3. Abbreviate U(M,n) to U.

[p. 5] For integers h,z>=0,
(5) R(z,h) = |{(s_1,...,s_h) in N^h : s_1,...,s_h>=1; s_1+...+s_h=z}|.
Set R(z,h)=0 for z=0 or h=0. When h=0 the counted set is taken empty; binom(a,b)=0 if either parameter is negative.
For integers h,z>=0,K>=1,
(6) R_K(z,h) = |{(s_1,...,s_h) in N^h : s_1,...,s_h>=K; s_1+...+s_h=z}|.
R_K=0 for z=0 or h=0, R_1=R.

[p. 6] For integers h>=1,z>=0,
(8) U(z,h) = |{(s_0,...,s_h) in N^h : s_0>=0, s_1,...,s_(h-1)>=1, s_h>=0; sum_(j=0..h) s_j=z}|.
[note: printed ambient N^h for an (h+1)-tuple; U also denotes the sequence space.]

[p. 7] For integer k>=0,
(10) P(k) = {L=(l_0,...,l_k) in Z^(k+1) : l_0,...,l_k>=0; l_0+...+l_k=k}.
For integers M>=1,0<=k<=n,
(11) A(k;M,n) = (1/|U(M,n)|) sum_(x in U(M,n)) m_k(x)/n.
S=(s_0,...,s_k): cluster lengths separating k copies of y in x; ε_0, ε_k indicate nonempty end clusters.
[p. 9] M_2: second moment around Poisson main term (not the exact mean), S_2: raw second moment; definitions (20),(22). l(j): number of copies of y' in cluster j, L their tuple; P(k,S) as (24).
[p. 10] t_(i,j): lengths of runs avoiding both selected values y,y', 0<=i<=l(j),0<=j<=k; ε_0(j),ε_(l(j))(j): indicators of nonempty runs at cluster ends. T_h(j), h=1,2,3,4: four endpoint cases in (28).
[p. 12] SSP(k,n,S): combinatorial sum (36); also written SSP(n,k,S) in subsequent formulas. T_k (in section 4.4 only): kth triangular number.

## Proofs

### Conjectures 1 and 2; model context

[p. 1-2] Open, not proved here. Conjecture 1 is Stauduhar [22]; Conjecture 2 is from [6]. The k=0 statement is the missing-value version of Conjecture 1. For the actual factorial sequence, Grebennikov et al. [14] give at least (sqrt(2)-o(1))sqrt(p) distinct classes, much smaller than the conjectured (1-1/e)p. Broughan–Barnett [3] proved the k=0 analogue for the non-equal-neighbor model. [omitted: background Stirling expansion and coefficient examples (p. 1), unrelated to the proof; literature survey of other factorial congruence estimates (p. 2).]

### Section 2. Notations and preliminary results

[p. 4-5] **Lemma 1.** Let n>=2 and M>=3. Then
(3) |U(M,n)| = M(M-1)^(n-1),
and for any y in script N,
(4) |{x in U : x=(x_1,...,x_n) and x_j!=y for 1<=j<=n}| = (M-1)(M-2)^(n-1).
- M choices for x_1, M-1 for each later x_j <= unequal neighbors.
- Exclude y: M-1 initial choices, M-2 for each successor => (4).

[p. 5] **Lemma 2.** For integers h,z>=0 let R(z,h) be (5), with R(z,h)=0 if z=0 or h=0. Then R(z,h)=binom(z-1,h-1), with h=0 counted as empty and binom(a,b)=0 if either parameter is negative.
- Initial table: h=0 column all zero, z=0 row all zero; row z=1: 1 at h=1; z=2: 1,1; z=3: 1,2,1; z=4: 1,3,3,1; z=5: 1,4,6,4,1 (h=1..z); upper-right triangle zero.
- Map (α,β,...,ω) -> (α-1,β,...,ω) if α>1, or -> (β,...,ω) if α=1.
(5.a) R(z,h) = R(z-1,h)+R(z-1,h-1) <= disjoint bijections.
- Pascal recurrence and initial table give binom(z-1,h-1).
[note: recurrence as written needs an initial-value exception at z=h=1 under the stated R(0,0)=0 convention.]

[p. 5-6] **Lemma 3.** Let h,z>=0 and K>=1 be integers. Then
(7) R_K(z,h) = R(z-h(K-1),h) = binom(z-h(K-1)-1,h-1).
Convention: binomial coefficient zero if either parameter negative.
- First column and first K rows of the R_K table zero; second column (h=1) equals 1 from z=K.
- Map (α,β,...,ω) -> (α-1,β,...,ω) for α>K or -> (β,...,ω) for α=K.
(7.a) R_K(z,h)=R_K(z-1,h)+R_K(z-K,h-1).
- Pascal-type lower-left triangle with hK zeros above first nonzero entry in column h <= recurrence, initial table.
- Shift column h down by h(K-1) relative to R; (7) <= Lemma 2.
[note: recurrence again requires initial-value treatment for h=1,z=K; R at negative argument in (7) is outside the stated domain of (5).]

[p. 6] **Lemma 4.** For integers h>=1,z>=0, with U(z,h) defined by (8),
U(z,h) = binom(z+1,h) = z^h/h! + O_h(z^(h-1)), as z->inf with h fixed; O constant depends on h.
- Split endpoints: both positive; s_0=0 only; s_h=0 only; both zero.
(8.a) U(z,h)=R(z,h+1)+2R(z,h)+R(z,h-1)
= binom(z-1,h)+2binom(z-1,h-1)+binom(z-1,h-2) <= Lemma 2.
- U(z,h)=binom(z,h)+binom(z,h-1)=binom(z+1,h) <= Pascal twice.
- (z+1)z(z-1)...(z-h+2)/h! = z^h/h! + O_h(z^(h-1)).
[note: the split as written misses the all-zero tuple for z=0,h=1 because R(0,0)=0, though the statement's binomial gives 1.]

[p. 6] **Lemma 5.** Let h>=1,K>=1 be integers. Then
(9) R_K(z,h)=z^(h-1)/(h-1)! + O_(h,K)(z^(h-2)).
As z->inf with h,K fixed, the O constant depends on h,K.
- Expand the binomial in (7).

[p. 7] **Lemma 6.** The elements of P(k) are the tuples of exponents of monomials z_0^(l_0)...z_k^(l_k) in (z_0+...+z_k)^k. Their coefficients are the multinomial coefficients binom(k;l_0,...,l_k)=k!/(l_0!...l_k!).
- Exponent tuples <= definition (10); coefficients <= induction using binomial theorem.

### Section 3. An average on tuples with no-equal-neighbor components (Theorem 2)

[p. 7] 3.1. Limit as n/M->λ.
- Suppose k>=1, fix y in script N; write x=(*,y,*,y,...,y,*), k copies of y.
(12) s_0>=0, s_1,...,s_(k-1)>=1, s_k>=0; s_0+...+s_k=n-k.
- A nonempty run of length s_j avoiding y has (M-1)(M-2)^(s_j-1) fillings <= first entry excludes y, remaining exclude y and previous entry. Internal runs nonempty. For j=0,k let ε_j=1 if s_j>=1, 0 if s_j=0.
(12.a) sum_(x in U) m_k(x) = n sum_(S satisfying (12)) [(M-1)(M-2)^(s_0-1)]^ε_0 [(M-1)(M-2)^(s_k-1)]^ε_k prod_(j=1..k-1)[(M-1)(M-2)^(s_j-1)]
= n sum_S (M-1)^(k-1+ε_0+ε_k)(M-2)^(n-k-(k-1)-ε_0-ε_k).

[p. 8]
(13) sum_(x in U) m_k(x) = n(M-1)^(k-1)(M-2)^(n-2k+1) sum_S (1+1/(M-2))^(ε_0+ε_k)
= n(M-1)^(k-1)(M-2)^(n-2k+1)(Σ_1+Σ_2+Σ_3+Σ_4).
- Split by (s_0,s_k) positive/zero, using Lemma 2:
(13.a) Σ_1 = R(n-k,k+1)(1+1/(M-2))^2 = binom(n-k-1,k)(1+1/(M-2))^2.
(13.b) Σ_2=Σ_3=R(n-k,k)(1+1/(M-2))=binom(n-k-1,k-1)(1+1/(M-2)).
(13.c) Σ_4=R(n-k,k-1)=binom(n-k-1,k-2).
- Substitute in (11), (3):
(14) A(k;M,n) = [(M-1)^(k-1)(M-2)^(n-2k+1)/(M(M-1)^(n-1))] binom(n-k-1,k-2)
 * [(n-2k+1)(n-2k)/(k(k-1))*(1+1/(M-2))^2 + 2(n-2k+1)/k*(1+1/(M-2)) + 1].
[note: as factored, (14) is undefined at k=0,1; 3.1 started at k>=1. The endpoint count also has an empty-gap exception at n=k=1 under the convention of Lemma 2.]
- For fixed k and n,M->inf with n/M->λ in (0,1], the first term in the bracket is largest; regroup it with the outside factors:
(15) (1-1/(M-1))^(n-k) * (M-2)/M * (1/k!) * [(n-k-1)...(n-k-k)/(M-2)^k] * (1+1/(M-2))^2 -> e^(-λ) λ^k/k!.

[p. 8] 3.2. Error term.
- Fix γ in [0,1), k>=0; k<=n<=M, M=n/λ+O(n^γ), λ in (0,1]; the constant here does not depend on λ,γ,k.
- n/M=1/(λ^(-1)+O(n^(γ-1))); 1/M=λ(n^(-1)+O(λ n^(γ-2))) <= reciprocal.
(16) n/M = λ(1+O(λ n^(γ-1))).
(17) (n/M)^k=λ^k(1+O(λ n^(γ-1)))^k=λ^k(1+O(λ k n^(γ-1)))=λ^k(1+O_(k,λ)(n^(γ-1))).
(18) (1-a/M)^(n-k)=exp((n-k)log(1-a/M))=exp(-an/M+O(k/M))=e^(-aλ)(1+O_(k,λ)(n^(γ-1))), a=1 or 2.
[p. 9]
- A(k;M,n)=(1/k!)λ^k(1+O_(k,λ)(n^(γ-1)))e^(-λ)(1+O_(k,λ)(n^(γ-1))) <= (17),(18) in (15); other two terms in (14) no larger than resulting errors.
- (19), Theorem 2, <= multiply. [note: no separate k=0 or k=1 derivation at this step despite the theorem's range; Lemma 1 supplies a count for k=0, but the paper does not explicitly use it here. The intermediate O(k/M) in (18) also needs care when k=0.]

### Section 4. The second moment (Theorem 3)

[p. 9] 4.1. Definition and first transformation. For integers 0<=n<=M,
(20) M_2(k;M,n)=(1/|U|) sum_(x in U) (m_k(x)/n - (λ^k/k!)e^(-λ))^2.
[note: n=0 in the stated definition would divide by zero.]
- Expand square:
(21) M_2(k;M,n)=(λ^(2k)/(k!)^2)e^(-2λ) - (2λ^k/k!)e^(-λ) A(k;M,n) + S_2(k;M,n),
(22) S_2(k;M,n)=(1/|U|) sum_(x in U)(m_k(x)/n)^2 = [1/(M(M-1)^(n-1)n^2)] sum_(x in U) m_k(x)^2 <= (3).

[p. 9] 4.2. Ground state notations.
- Mark k occurrences of y, giving S as in (12); within cluster j there are l(j) copies of y'.
(23) 0<=l(0),...,l(k)<=k; l(0)+...+l(k)=k.
(24) P(k,S)={(l(0),...,l(k)) in P(k): l(0)<=s_0,...,l(k)<=s_k}.
[p. 10]
- Separate y' copies by runs of lengths t_(i,j), 0<=i<=l(j), 0<=j<=k:
(25) t_(0,j)>=0, t_(1,j),...,t_(l(j)-1,j)>=1, t_(l(j),j)>=0; t_(0,j)+...+t_(l(j),j)=s_j-l(j).
- ε_0(j)=0 for t_(0,j)=0, 1 for t_(0,j)>0; ε_(l(j))(j)=0 for t_(l(j),j)=0, 1 for t_(l(j),j)>0.
- A nonempty run of length t avoiding y,y' has (M-2)(M-3)^(t-1) fillings: first M-2, successors M-3 (exclude y,y' and preceding value).

[p. 10] 4.3. Disjunction, amalgamation and partial estimation.
(26) sum_(x in U) m_k(x)^2 = n^2 sum_(S satisfying (12)) sum_(L in P(k,S)) prod_(j=0..k) sum_(t satisfying (25)) [(M-2)(M-3)^(t_(0,j)-1)]^ε_0(j) [(M-2)(M-3)^(t_(l(j),j)-1)]^ε_(l(j))(j) prod_(i=1..l(j)-1)[(M-2)(M-3)^(t_(i,j)-1)].
[note: (26) uses n^2 choices for the ordered pair, but its run count excludes two distinct values; the y=y' contribution to m_k^2 is not separately treated. Also when l(j)=0 the two endpoint indices coincide. The equality as printed is not justified for these cases.]
- Since t_(i,j)ε_i(j)=t_(i,j) for i=0,...,l(j) as used for endpoints, collect factors:
(27) sum_(x in U) m_k(x)^2 = n^2 sum_S sum_(L in P(k,S)) prod_(j=0..k) sum_(t satisfying (25)) (M-2)^(l(j)-1+ε_0(j)+ε_(l(j))(j)) (M-3)^(s_j-2l(j)+1-ε_0(j)-ε_(l(j))(j))
= n^2 sum_S sum_(L in P(k,S)) prod_(j=0..k)(T_1+T_2+T_3+T_4).
- Split the pairs (ε_0(j),ε_(l(j))(j))=(0,0),(0,1),(1,0),(1,1), respectively. Count with R:
(28) T_1=R(s_j-l(j),l(j)-1)(M-2)^(l(j)-1)(M-3)^(s_j-2l(j)+1);
     T_2=T_3=R(s_j-l(j),l(j))(M-2)^l(j)(M-3)^(s_j-2l(j));
     T_4=R(s_j-l(j),l(j)+1)(M-2)^(l(j)+1)(M-3)^(s_j-2l(j)-1).
[note: (28) calls R with a negative second argument when l(j)=0, outside its defined domain. With the printed convention it also loses cases with all t equal to zero; negative exponents can occur at small clusters.]

[p. 11]
- Factor powers of M and apply Lemma 2:
(29) T_1=M^(s_j-l(j)) binom(s_j-l(j)-1,l(j)-2)(1-2/M)^(l(j)-1)(1-3/M)^(s_j-2l(j)+1);
     T_2=T_3=M^(s_j-l(j)) binom(s_j-l(j)-1,l(j)-1)(1-2/M)^l(j)(1-3/M)^(s_j-2l(j));
     T_4=M^(s_j-l(j)) binom(s_j-l(j)-1,l(j))(1-2/M)^(l(j)+1)(1-3/M)^(s_j-2l(j)-1).
- Binomial coefficients zero if either parameter negative. For M->inf and constant a the paper uses
(30) (1-a/M)^s=exp(s log(1-a/M))=exp(-s(a/M+(a/M)^2/2+(a/M)^3/3+...))=e^(-sa/M)(1+O(a/M)).
[note: the error estimate as stated for unspecified s requires a bound on s; the cluster lengths in the application are bounded in terms of n<=M.]
- Insert (30) into (29):
(31) T_1+T_2=M^(s_j-l(j))[binom(s_j-l(j)-1,l(j)-2)e^((-3s_j+4l(j)-1)/M)+binom(s_j-l(j)-1,l(j)-1)e^((-3s_j+4l(j))/M)] e^(O(1/M))
= M^(s_j-l(j))e^((-3s_j+4l(j))/M)[binom(s_j-l(j)-1,l(j)-2)+binom(s_j-l(j)-1,l(j)-1)](1+O(1/M)).
(32) T_3+T_4=M^(s_j-l(j))[binom(s_j-l(j)-1,l(j)-1)e^((-3s_j+4l(j))/M)+binom(s_j-l(j)-1,l(j))e^((-3s_j+4l(j)+1)/M)] e^(O(1/M))
= M^(s_j-l(j))e^((-3s_j+4l(j))/M)[binom(s_j-l(j)-1,l(j)-1)+binom(s_j-l(j)-1,l(j))](1+O(1/M)).
- Pascal recurrence:
(33) T_1+T_2=M^(s_j-l(j))e^((-3s_j+4l(j))/M) binom(s_j-l(j),l(j)-1)(1+O(1/M));
     T_3+T_4=M^(s_j-l(j))e^((-3s_j+4l(j))/M) binom(s_j-l(j),l(j))(1+O(1/M)).
- Pascal again:
(34) T_1+T_2+T_3+T_4=M^(s_j-l(j))e^((-3s_j+4l(j))/M) binom(s_j-l(j)+1,l(j))(1+O(1/M)).
- Substitute (34) into (27), as printed:
(34.a) sum_(x in U) m_k(x)^2 = n^2 sum_S sum_(L in P(k,S)) prod_(j=0..k)[M^(s_j-l(j))e^((-3s_j+4l(j))/M) binom(s_j-l(j),l(j))(1+O(1/M))].
[note: (34) has upper binomial index s_j-l(j)+1, while (34.a), (35), (36) drop the +1 without explanation; the two formulas are not the same. The zero convention also needs endpoint exceptions in Pascal when the upper index is negative.]
[p. 12]
(35) sum_(x in U) m_k(x)^2 = n^2 M^(n-2k)e^((-3n+7k)/M) sum_S sum_(L in P(k,S))[prod_(j=0..k) binom(s_j-l(j),l(j))](1+O(k/M)) <= (34.a), sum_j s_j=n-k, sum_j l(j)=k from (12),(23).
- Factoring 1+O(1/M) through sums is asserted valid because summands positive, avoiding cancellation.

[p. 12] 4.4. The combinatorial sum.
- For integers k,n and S satisfying (12), define
(36) SSP(k,n,S)=sum_(L in P(k,S)) prod_(j=0..k) binom(s_j-l(j),l(j)).
- By the zero convention, sum may be over all P(k), with s_j>=l(j) needed for contributing terms. Call S admissible when s_j>=l(j) for all 0<=j<=k, so that all binomials in (36) are nonzero.
[note: s_j>=l(j) is not sufficient for binom(s_j-l(j),l(j)) to be nonzero if l(j)>0; the paper later uses the stronger all s_j>=2k condition. The definition also does not specify the quantifier over L explicitly.]
- k=0: s_0=n, P(0)={(0)}; SSP(n,0,S)=binom(n,0)=1.
- k=1: P(1)={(0,1),(1,0)}. SSP(n,1,S)=binom(s_0,0)binom(s_1-1,1)+binom(s_0-1,1)binom(s_1,0)=(s_1-1)+(s_0-1)=n+O(1).
- k=2: P(2)={(0,0,2),(0,2,0),(2,0,0),(0,1,1),(1,0,1),(1,1,0)}.
(36.a) SSP(n,2,S)=binom(s_0,0)binom(s_1,0)binom(s_2-2,2)+binom(s_0,0)binom(s_1-2,2)binom(s_2,0)+binom(s_0-2,2)binom(s_1,0)binom(s_2,0)
+binom(s_0,0)binom(s_1-1,1)binom(s_2-1,1)+binom(s_0-1,1)binom(s_1,0)binom(s_2-1,1)+binom(s_0-1,1)binom(s_1-1,1)binom(s_2,0)
=(s_2-2)(s_2-3)/2+(s_1-2)(s_1-3)/2+(s_0-2)(s_0-3)/2+(s_1-1)(s_2-1)+(s_0-1)(s_2-1)+(s_0-1)(s_1-1)
=(s_0+s_1+s_2)^2/2+O(s_0+s_1+s_2)=n^2/2+O(n).

[p. 13]
- For k=2 the O constant is asserted <= T_(k+1)|P(k,S)|. T_(k+1) counts coefficients of degree-two terms in first sum, and |P(k,S)| all terms; regroup into powers (s_0+s_1+s_2+s_3)^r for r=0,1,2, with at most |P(k,S)| such expressions. [note: s_3 appears in the paper in this k=2 explanation.]
- k=3: P(3) has 4+12+4=20 quadruples: four of type (3,0,0,0), twelve of type (2,1,0,0), four of type (1,1,1,0), permuting positions.
(36.b) SSP(n,3,S)=sum_h (s_h-3)(s_h-4)(s_h-5)/3! + sum_(h,i) [(s_h-2)(s_h-3)/2!]*(s_i-1)/1! + sum_(h,i,j) [(s_h-1)/1!]*[(s_i-1)/1!]*[(s_j-1)/1!].
Indices distinct, covering all quadruples in P(3), with each distinct monomial type counted once.
- Highest degree terms: (1/6)sum_h s_h^3 + (1/2)sum_(h,i) s_h^2 s_i + sum_(h,i,j) s_h s_i s_j = (s_0+s_1+s_2+s_3)^3/6=(n-3)^3/3!. Lower degrees r=2,1,0 combine into (s_0+...+s_3)^r=(n-3)^r, total O(n^2) with constant <= T_(k+1)|P(k,S)|.
- General k: expand sum (36), beginning with
(36.c) sum_h (s_h-k)(s_h-(k+1))...(s_h-(2k-1))/k!
+ sum_(h,i) [(s_h-(k-1))(s_h-k)...(s_h-(2k-3))/(k-1)!]*(s_i-1)/1! + ... + sum_(h,i,j,...) [(s_h-1)/1!]*[(s_i-1)/1!]*[(s_j-1)/1!]*....
- Generic highest degree monomial s_0^(l_0)...s_k^(l_k), sum_j l_j=k, coefficient 1/(l_0!...l_k!).
- Highest-degree sum=(s_0+...+s_k)^k/k! <= Lemma 6.
- Lower degree terms grouped into powers (s_0+...+s_k)^r, r<k (complete missing terms to bound); total number of terms depends only on k.
(37) SSP(n,k,S)=n^k/k!+O_k(n^(k-1)) for any admissible S <= sum_j s_j=n-k. Constant asserted <= k^(k+2) by small-k reasoning and Lemma 6.
- Non-admissible S may lack some terms of largest degree; main term can be smaller:
(38) SSP(n,k,S)=O_k(n^k) for any non-admissible S.

[p. 14] 4.5. Estimate of sum_(x in U) m_k(x)^2.
(39) sum_S SSP(n,k,S)=sum_(S admissible)(n^k/k!+O_k(n^(k-1))) + sum_(S non-admissible) O_k(n^k) <= (37),(38).
- Number of S satisfying (12) = (n-k)^k/k!+O_k(n^(k-1)) = n^k/k!+O_k(n^(k-1)) <= Lemma 4.
- All S with components sufficiently large, say larger than 2k, are admissible. Their number also n^k/k!+O_k(n^(k-1)) <= Lemma 5 with h=k+1,z=n-k,K=2k.
- Thus S with a component <2k number O_k(n^(k-1)). Move any admissible but small clusters to the error term, without changing estimate.
(39.a) sum_S SSP(n,k,S)=sum_(s_0,...,s_k>=2k; sum_j s_j=n-k)(n^k/k!+O_k(n^(k-1))) + O_k(n^(2k-1)) = n^(2k)/(k!)^2+O_k(n^(2k-1)).
[note: the argument invokes Lemmas 4 and 5 at k=0 where h=k=0 for Lemma 4 and K=2k=0 for Lemma 5 violate their hypotheses; section 4.4 did separately evaluate SSP for k=0.]
- Insert (39.a) into (35):
(40) sum_(x in U) m_k(x)^2=n^2 M^(n-2k)e^((-3n+7k)/M)[n^(2k)/(k!)^2+O_k(n^(2k-1))](1+O(k/M))
= n^2 M^(n-2k)e^(-3n/M)[n^(2k)/(k!)^2+O_k(n^(2k-1))].

[p. 14] 4.6. Completion.
(41) S_2(k;M,n)=[M^(n-2k-1)/(M-1)^(n-1)]e^(-3n/M)[n^(2k)/(k!)^2+O_k(n^(2k-1))]
= (1/(k!)^2)(n/M)^(2k)(1+1/(M-1))^(n-1)e^(-3n/M)(1+O_k(n^(-1))) <= (22),(40).
- Fix integer k>=0, λ in (0,1], γ in [0,1); n<=M both tend to inf, M=n/λ+O(n^γ) uniformly on λ,k.
(42) S_2(k;M,n)=(λ^k/k!)^2 e^λ e^(-3λ)(1+O_(k,λ)(n^(γ-1))) = (λ^k e^(-λ)/k!)^2(1+O_(k,λ)(n^(γ-1))) <= analogues of (17),(18) in (41).
- Insert (42) and Theorem 2 into (21):
(43.a) M_2(k;M,n)=(λ^(2k)/(k!)^2)e^(-2λ) - (2λ^k/k!)e^(-λ)*(λ^k/k!)e^(-λ)(1+O_(k,λ)(n^(γ-1))) + (λ^k e^(-λ)/k!)^2(1+O_(k,λ)(n^(γ-1))).
- Main terms cancel => (43), Theorem 3. [note: the displayed argument depends on the equalities in section 4.3 flagged above; this digest does not repair or independently validate them.]

### Section 5. Proof of Theorem 1

[p. 15]
- Fix η>0; partition U into disjoint sets
(44.a) U_L(η)={x in U : |m_k(x)/n-(λ^k/k!)e^(-λ)|<η}, U_R(η)={x in U : |m_k(x)/n-(λ^k/k!)e^(-λ)|>=η}.
- Split the sum defining M_2 in (20) over U_L and U_R. Drop nonnegative U_L sum; on U_R squared deviation >=η^2:
(44.b) M_2(k;M,n)>=(1/|U|) sum_(x in U_R(η)) η^2 = η^2 (|U|-|U_L(η)|)/|U|.
(44) |U_L(η)|/|U| >= 1-η^(-2) M_2(k;M,n).
- Choose η=n^(-δ). By (43), exists C>0 with C n^(γ-1)>=-M_2(k;M,n)>=-C n^(γ-1) for sufficiently large n (as printed).
- |U_L(n^(-δ))|/|U| >= 1-O_(k,λ)(n^(γ+2δ-1)) <= (44),(43). Upper bound 1 by inclusion, γ+2δ-1<0 by δ range; gives Theorem 1.

## Computations

[p. 3] Figure 1: 300 rows (primes p in [p_300,p_600)=[1987,4397)), columns x in [1000,1300). Left: color of x! mod p. Right: colors of 300 randomly selected residue classes mod p with non-equal neighbors for each p. Slightly different colormaps used so textures can be distinguished; average brightness and hues change with increasing p as the number of classes increases. Textures otherwise nearly indistinguishable by eye. [omitted: individual colored pixels of Figure 1, p. 3.]

[p. 3-4] Figure 2: two 300-by-300 representations for x in [1000,1300). Left: for p in [p_2000,p_2300)=[17389,20357), residue of prod_(k=1..x) p_k mod p. Right: for p in [p_1500,p_1800)=[12553,15401), residue of prod_(k=1..x) s_k mod p, with increasing square-primes s_k from (2). First 26 SP numbers: 8,12,18,20,27,28,32,44,45,48,50,52,63,68,72,75,76,80,92,98,99,108,112,116,117,124. Both factorial-like sequences satisfy non-equal-neighbor condition in these plots; their distributions appear visually no different from Figure 1. [omitted: individual colored pixels of Figure 2, p. 4.] No algorithm details for random sampling, seed, timing or quantitative goodness-of-fit statistic are supplied for these figures.

## Remarks

[p. 2-3] Actual factorial sequences have more arithmetic structure than the model. Need supplementary conditions on the sequences included in the averaging, and studies of thinner families resembling factorials to approach Conjecture 2. The model's asymptotic statement does not establish either conjecture for actual factorials. Related short-interval distribution questions remain of interest.

## Cites

[p. 1-4, 15-16] References used for statements/model context retained here; the combinatorial proof itself uses its internal lemmas.
- [22] Stauduhar 1963: Problem 7, Conjecture 1.
- [6] Cobeli–Zaharescu 2020: Conjecture 2 and prior statistical model/numerical evidence, arXiv:2011.07582v1.
- [3] Broughan–Barnett 2009: non-equal-neighbor model, k=0 missing-value result.
- [14] Grebennikov–Sagdeev–Semchankau–Vasilevskii 2024: (sqrt(2)-o(1))sqrt(p) distinct residue lower bound.
- [2] Bhat 2022: square-prime numbers (2) used in Figure 2.
