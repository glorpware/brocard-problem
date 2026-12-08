L043 | pp 1-16 of 16 | done

# Gaps between consecutive divisors of factorials

## Results

[p. 3]

**Theorem 1.** For n >= 2^16,

M_n <= 10^8 (lg n/n)^((lg n-lg(lg n)+1)/2+lg e) <= (1/n)^((lg n)/2-lg(lg n)).

[p. 4]

**Theorem 2.** For n >= 2^16 and sqrt((n-1)!) <= D <= sqrt(n!), there exists a divisor x of n! with

|x/D-1| <= 5*10^7 (lg n/n)^((lg n-lg(lg n)+1)/2+lg e) <= (1/n)^((lg n)/2-lg(lg n)).

[p. 5]

**Theorem 3.** For any a ∈ N, {n ∈ N : h_n-l_n=a} has zero asymptotic density; equivalently h_n-l_n -> inf in density.

**Theorem 4.** h_n-l_n >= sqrt(n) for infinitely many positive integers n; hence h_n-l_n = Ω(sqrt(n)).

Theorems 1-2 concern relative gaps; Theorems 3-4 concern absolute gaps. The divisors constructed for Theorems 1-2 are special divisors (products of distinct integers in [1,n]).

## Notation

[p. 2]

For N ∈ N, τ=τ(N), 1=d_1<d_2<...<d_τ=N are its positive divisors.

(1) F_ε(N)=sum_(i=1..τ-1) (d_(i+1)/d_i-1)^(1+ε), ε>0.

Erdős's conjecture: liminf_(N->inf) F_ε(N)<inf, ε>0. Vose [9] proved it by constructing a divisor sequence (N_n), i.e. N_n | N_(n+1), such that

(2) F_ε(N_n)=O_ε(1).

(3) F=(n!).

[p. 3]

(4) L=([1,2,...,n]), where brackets denote lcm.

(5) R=(prod_(i=1..n-1) p_i), where p_1<p_2<... are all primes.

(6) F(N;h)=sum_(i=1..τ-1) h(d_(i+1)/d_i-1), where h:[0,inf)->[0,inf) is in Tenenbaum's class including x -> x^(1+ε).

A factorization ratio for l ∈ N is y/x with x,y positive integers, l=xy. M_n=min{α-1 : α is a factorization ratio for n!, α>1}. lg t=log_2(t)=ln t/ln 2, in particular lg e=1/ln 2.

[p. 5]

n!=l_n h_n, l_n<=sqrt(n!)<=h_n, h_n-l_n minimal. Convergence in density: x_n -> x except on a subsequence of zero asymptotic density.

[p. 6]

(2.a) A=n!/D^2; M_(n,A)=min{|ln(α/A)| : α is a factorization ratio for n!}.

(2.b) a_(1,t)=t/(t-1), t>1; a_(k+1,t)=a_(k,t-2^k)/a_(k,t), k ∈ N, t>2^(k+1).

[p. 7]

(2.c) c_k=2^((k^2-k)/2)(k-1)!, k ∈ N; c_(k+1)=2^k k c_k.

[p. 10]

n_k=2^(k+5) k.

## Proofs

[p. 6]

### 2. Upper bounds: greedy preliminaries

- Given D, approximate A=(n!/D)/D by a factorization ratio α=x/y of n!, so y is a divisor near D <= (2.a).
- If α is a factorization ratio for (n-2^k)!, n,k ∈ N, n>=2^k, then α a_(k,n) and α/a_(k,n) are factorization ratios for n! <= (2.b), disjoint blocks of consecutive factors. [note: recursion's strict domain t>2^(k+1) does not explicitly include the endpoint n=2^k.]
- (2.d) 1/n<=ln a_(1,n)<=1/(n-1); sum 1/n diverges. Greedily choose the sign reducing |ln(α/A)|, using pairs of consecutive integers => M_(n,A)=O(1/n) as n->inf for each fixed A>0; in particular M_(n,1)<=1/(n-1) for n>=7 (paper states without details).
- [p. 7] Nonuniformity: A can be as large as n in Theorem 2; already for A≈sqrt(n), sum_(2<=m<=n, m≡n mod 2) ln a_(1,m)≈(ln n)/2, not necessarily >=ln A.

### Lemma 1.

[p. 7] If n>=4 and 1<=A<=n+1, then

(7) M_(n,A)<=2/n.

- Base n ∈ {4,5}: list divisors and ratios of 4!,5!; result fails for n=A=3.
- For n>5 assume M_(m,A)<=2/m for m ∈ {n-2,n-1}, 1<=A<=m+1.
- If A<=n-1 choose ratio α of (n-2)! with |ln(α/A)|<=2/(n-2); for some β ∈ {α a_(1,n),α/a_(1,n)}, |ln(β/A)|=|ln(α/A)±ln a_(1,n)|<=max{1/(n-1),2/(n-2)-1/n}<=2/n <= (2.d), choose sign.
- If n-1<A<=n+1 choose ratio α for n-1 with |ln α|=M_(n-1,1); nα and n/α are ratios for n (as printed). For some β ∈ {nα,n/α}, |ln(β/A)|=|ln(n/A)±ln α|<=max{|ln(n/A)|,|ln α|}. [note: paper drops factorial signs in these two ratio descriptions; M_(n-1,1) and the surrounding argument refer to (n-1)! and n!.]
- |ln(n/A)|<=2/n; M_(n-1,1)<=1/(n-2)<=2/n for n>=8 <= (2.d).
- M_(5,1)=ln(12/10)<1/5<2/6; M_(6,1)=ln(30/24)<1/4<2/7 => (7).

### Lemma 2.

[p. 7] For k ∈ N and t>=2^(k+1) k:

(8) 0<=ln a_(k,t)-c_k t^(-k)<=c_(k+1) t^(-k-1).

The first two Laurent terms are c_k t^(-k)+(2^(k-1)-1/2)k c_k t^(-k-1)+O(t^(-k-2)); c_(k+1)=2^k k c_k => essentially sharp.

- [p. 8] F_k(t)=ln a_(k,t)=(-1)^(k-1) sum_(m=0..2^k-1) (-1)^σ(m) ln(t-m), k>=1, t>2^k <= (2.b), induction; σ(m)=binary digit sum (mod 2 gives Thue-Morse, [7]).
- λ_k(n)=sum_(m=0..2^k-1) (-1)^σ(m) m^n, n>=0.
- F_k(t)=(-1)^(k-1) λ_k(0) ln t+(-1)^k sum_(n>=1) (λ_k(n)/n)t^(-n) <= expand ln(t-m)=ln t+ln(1-m/t).
- sum_(n>=0) λ_k(n)x^n/n! = sum_(m=0..2^k-1) (-1)^σ(m)e^(mx) = prod_(j=0..k-1)(1-e^(2^j x)) = (-1)^k prod_(j=0..k-1) sum_(h>=1)(2^j x)^h/h! <= binary expansion.
- λ_k(n)=0 for n<k; F_k(t)=sum_(n>=k) γ_k(n)t^(-n) <= coefficient comparison.
- [p. 9] (2.e) γ_k(n)=(n-1)! sum_(h_0+...+h_(k-1)=n, min h_j>=1) prod_(j=0..k-1) 2^(j h_j)/h_j!; γ_k(k)=c_k, γ_k(n)>=0.
- Substitute h_j=u_j+1: γ_k(n)=(n-1)!/(n-k)! * 2^(k(k-1)/2) * sum_(u_0+...+u_(k-1)=n-k, min u_j>=0) multinomial(n-k;u_0,...,u_(k-1)) prod_(j=0..k-1) 2^(j u_j)/(u_j+1).
- γ_k(n)<=(n-1)!/(n-k+1)! * 2^(k(k-1)/2) (1+2+...+2^(k-1))^(n-k) = (n-1)!/(n-k+1)! * 2^(k(k-1)/2)(2^k-1)^(n-k) <= prod_j(u_j+1)>=1+sum_j u_j, multinomial theorem.
- z=(2^k-1)/t; sum_(n>=k+1) γ_k(n)t^(-n)<=2^(k(k-1)/2)(2^k-1)^(-k) sum_(n>=k+1) (n-1)! z^n/(n-k+1)!.
- sum_(n>=k+1) (n-1)! z^n/(n-k+1)! = (k-1)! z^(k-1) int_0^z sum_(n>=k+1) binom(n-1,k-1)x^(n-k) dx = (k-1)! z^(k-1) G_k(z), where G_k(y)=int_0^y ((1-x)^(-k)-1) dx <= binomial series.
- [p. 10] G_k(z)=G_k(0)+z G'_k(0)+(z^2/2)G''_k(x)=(z^2/2)k(1-x)^(-k-1), 0<x<z <= Taylor; (1-x)^(-k-1)<(1-z)^(-k-1)<2 <= t>=2^(k+1)k.
- sum_(n>=k+1) γ_k(n)t^(-n)<2^(k(k-1)/2)(2^k-1)^(-k)(k-1)! z^(k-1) k z^2 =2^(k(k-1)/2)(2^k-1)^(-k) k! z^(k+1) =2^(k(k-1)/2)(2^k-1) k! t^(-k-1)<c_(k+1)t^(-k-1) <= (2.c).
- (8) <= (2.e), nonnegative coefficients.

### Proposition 1.

[p. 10] Suppose k,n ∈ N, n>=n_k=2^(k+5)k, 1<=A<=n+1. Then M_(n,A)<=2c_k n^(-k).

- Induct on k. Lemma 1 gives stronger base k=1. First do induction step k>=3, assuming the proposition at k; cases k=1,2 below.
- (2.f) Extend to n>=n_k+1, n<=A<=n^2: ratio α for (n-1)! with |ln(α/(A/n))|<=2c_k(n-1)^(-k) <= induction; nα is ratio for n!, |ln(nα/A)|=|ln(α/(A/n))|<=2c_k(n-1)^(-k)<=3c_k n^(-k).
- Take n>=n_(k+1), 1<=A<=n+1; m least integer >=n/2 with m≡n (mod 2^k). m>=n_k+1, A<=m^2 => ratio α_0 of m! with |ln(α_0/A)|<=3c_k m^(-k) <= induction, (2.f).
- α_l=α_(l-1) a_(k,m+2^k l) if α_(l-1)<A; α_l=α_(l-1)/a_(k,m+2^k l) otherwise; l ∈ N. Each is a ratio for (m+2^k l)! <= greedy block extension.
- [p. 11] l_0=(n-m)2^(-k), β_0=α_(l_0) is a ratio for n!. Reverse an adjacent pair of opposite signs, multiplying/dividing by a_(k,m')^2 (as printed). [note: (2.b) and the subsequent construction use a_(k+1,m')^2, not a_(k,m')^2.]
- (2.g) ln a_(k,t)>=c_k t^(-k) => |ln(α_l/A)|<=ln a_(k,m+2^k l) for l>=3; paper's estimate: sum_(i=1..3) ln a_(k,m+2^k i)>=3 ln a_(k,m+3*2^k)>=3c_k(m+3*2^k)^(-k)>=3e^(-1/10)c_k m^(-k)>2c_k m^(-k). [note: the initial error bound above is 3c_k m^(-k), not 2c_k m^(-k); this displayed comparison does not alone give (2.g).]
- For l>=1, ln α_l, ln α_(l+1), ln α_(l+2) cannot all be on the same side of ln A <= greedy alternation.
- S_+={l ∈ {2,3,...,l_0} : α_l=α_(l-2) a_(k,m+2^k(l-1))^(-1) a_(k,m+2^k l)}; S_-={l ∈ {2,3,...,l_0} : α_l=α_(l-2) a_(k,m+2^k(l-1)) a_(k,m+2^k l)^(-1)}.
- β_J=β_0 prod_(j=1..J) a_(k+1,m+2^k l_j)^(2σ(l_j)), σ(l)=1 on S_+, -1 on S_-; l_(j+1)>=l_j+2.
- If β_J>A and some l ∈ S_- ∩ {l_J+2,l_J+3,...} satisfies a_(k+1,m+2^k l)<β_J/A, choose least such l_(J+1) and β_(J+1)=β_J a_(k+1,m+2^k l_(J+1))^(-2).
- If β_J<A and some l ∈ S_+ ∩ {l_J+2,l_J+3,...} satisfies a_(k+1,m+2^k l)<A/β_J, choose least such l_(J+1) and β_(J+1)=β_J a_(k+1,m+2^k l_(J+1))^2.
- J_0=largest J for which l_J found. Claim β_(J_0) ratio for n! with |ln(β_(J_0)/A)|<2c_k n^(-k) (as printed).
- Each β_J is a ratio for n!: induction gives β_J=α̃_(l_J) α_(l_0)/α_(l_J) with α̃_(l_J) a ratio for (m+2^k l_J)!, J ∈ {1,...,J_0}; modifications reverse disjoint adjacent pairs.
- (2.h) Each S_+,S_- intersects {2,3,4,5,6}; for l ∈ S_+ ∪ S_-, l<=l_0-5, both intersect {l+2,l+3,l+4,l+5} <= approximate sign alternation.
- If J_0=0, A/β_0<=a_(k+1,m+2^k l) for every l ∈ S_+ and β_0/A<=a_(k+1,m+2^k l) for every l ∈ S_-. Paper says this yields the claimed estimate by inequalities below; assume J_0>0.
- [p. 12] Suppose for every J ∈ {1,...,J_0}, |ln(β_J/A)|>a_(k+1,m+2^k l_J) (as printed). All ln(β_J/A) then have same sign; suppose positive. As a_(k+1,t) decreases with t, |ln(β_J/A)|>a_(k+1,m+2^k l) for l>=l_J => {l_1,...,l_(J_0)}=S_- ∩ {l_1,...,l_0}.
- If S_- ∩ {2,...,l_1-1} nonempty, its greatest element l gives ln(β_0/A)<=ln a_(k+1,m+2^k l)<3 ln a_(k+1,m+2^k l_1) since l_1<=l+5, contradiction. Thus {l_1,...,l_(J_0)}=S_-.
- ln(β_0/A)>=sum_(J=1..J_0) ln(a_(k+1,m+2^k l_J)^2)=2 sum_(l ∈ S_-) ln a_(k+1,m+2^k l)>=2 sum_(l ∈ S_-) c_(k+1)(m+2^k l)^(-k-1) <= positivity of final error, (8).
- This lower bound >=2 sum_(6<=l<=l_0, l≡1 mod 5) c_(k+1)(m+2^k l)^(-k-1) >=(2/5) int_6^(l_0) c_(k+1)(m+2^k t)^(-k-1) dt = (2c_k/5)((m+6*2^k)^(-k)-n^(-k)) >= (2c_k/5)((n/2+7*2^k)^(-k)-n^(-k)) >2c_k n^(-k)>ln a_(k,n) <= (2.h), monotonicity, (2.c), m<n/2+2^k, k>=3, (8). Contradicts (2.g) at l=l_0.
- All-negative case gives analogous contradiction (paper leaves details implicit).
- k=1,2: choose m substantially below n/2, using stronger small-k results. For k=1 choose m≈sqrt(n+1), m≡n (mod 4), yielding M_(n,A)<=4n^(-2)=2c_2 n^(-2) for n>=160, 1<=A<=n+1. For k=2 choose m≈n/3. [note: these are sketches in the paper, not fully quantified proofs of the two steps.]
- [p. 13] For large k, m may be substantially greater than n/2 while (m+7*2^k)^(-k)-n^(-k)>4n^(-k); reader left to verify M_(n,A)<=2c_k n^(-k) for large k, n>=2^(k+3)k, 1<=A<=n+1.
- By preceding contradiction some J ∈ {1,...,J_0} has |ln(β_J/A)|<=a_(k+1,m+2^k l_J); if J<J_0 the least-index argument gives |ln(β_(J+1)/A)|<=a_(k+1,m+2^k l_(J+1)).
- Induction => |ln(β_(J_0)/A)|<=a_(k+1,m+2^k l_(J_0))<=a_(k+1,n-5*2^k)<2c_(k+1)n^(k+1) (printed). Proposition 1 follows, according to paper.
- [note: pp. 11-13: the comparison with a_(k+1,...) in log-error inequalities is printed without ln; the concluding power n^(k+1) is positive, whereas induction needs n^(-k-1). The claim at p. 11 uses 2c_k n^(-k), not 2c_(k+1)n^(-k-1). Also the displayed penultimate bound on p. 12 needs ((n/2+7*2^k)/n)^(-k)-1>5, while p. 13 mentions >4. These are retained, not repaired.]

### Theorems 1 and 2 (joint proof)

[p. 13]

- Let n>=2^16, sqrt((n-1)!)<=D<=sqrt(n!); A=n!/D^2 ∈ [1,n]. Choose ratio α with |ln(α/A)|=M_(n,A).
- Define k̃>=8 by 2^(k̃+5) k̃=n, k=floor(k̃), t=k̃-k; 2^(k+5)k<=2^(k+t+5)k<=n<2^(k+6)(k+1).
- M_(n,A)<=2c_k n^(-k)=2*2^((k^2-k)/2)(k-1)!n^(-k) <= Proposition 1.
- <=2(2^k)^((k-1)/2) sqrt(2π)(k-1)^(k-1/2)e^(1-k+1/(12(k-1))) n^(-k) <= Stirling.
- <=2(k-1)^(-1/2)(n/(2^(t+5)k))^((k-1)/2) sqrt(2π)e^(1-k+1/84)(k-1)^k n^(-k) <= k>=8.
- <=2^(1+(5+t)/2) 7^(-1/2) sqrt(2π)e^(1/84) 2^(-(t+5)k/2)e^(-k)(k/n)^((1-k)/2) k^k n^(-k).
- <2^(7/2+t/2) sqrt(2π/7)e^(1/84)(2^(-k))^(lg e+(t+5)/2)(k/n)^((k+1)/2).
- <=2^4 2^(t/2) sqrt(π/7)e^(1/84)(2^6(k+1)/n)^(lg e+(t+5)/2)e^(-1/2)((k+1)/n)^((k+1)/2).
- <2^22 2^(t/2) sqrt(π/7)e^(6-41/84)((k+1)/n)^((k+t+6)/2+lg e).
- [p. 14] <=2^22 sqrt(π/7) 2^(t/2)e^(4-t/2-41/84)((k+t+5)/n)^((k+t+6)/2+lg e).
- <=2^22 sqrt(π/7)e^(4-41/84)((k+t+5)/n)^((k+t+6)/2+lg e).
- <9.5*10^7 ((k+t+5)/n)^((k+t+6)/2+lg e).
- k+t+6=k̃+6>=lg n-lg(lg n)+1; k+t+5=k̃+5<=lg n <= definition of k̃.
- (2.i) M_(n,A)<=9.5*10^7 (lg n/n)^((lg n-lg(lg n)+1)/2+lg e).
- n>=2^16>2*2^7 => M_(n,A)<=4n^(-2)<=2^(-30), e^M_(n,A)<1.01 <= Proposition 1.
- x=sqrt(n!/α) is a divisor of n!; |x/D-1|<=exp(|ln(x/D)|)-1=exp((1/2)|ln(α/A)|)-1=e^(M_(n,A)/2)-1<(M_(n,A)/2)e^M_(n,A)<5*10^7 (lg n/n)^((lg n-lg(lg n)+1)/2+lg e) <= (2.a), (2.i). Theorem 2.
- For Theorem 1 set A=1. Choose α with ln|α|=M_(n,1) (as printed), β=α or α^(-1), whichever >1.
- M_n=β-1<=e^M_(n,1)-1<=e^M_(n,1) M_(n,1)<10^8 (lg n/n)^((lg n-lg(lg n)+1)/2+lg e) <= (2.i).
- [note: ln|α| is printed for a positive ratio; (2.a) defines |ln α|. The paper does not spell out verification of the second inequalities in Theorems 1-2.]

### Theorem 3.

[p. 14]

- [1]: For any integer-coefficient polynomial P of degree >=2, the n for which P(x)=n! has an integer solution form a set of density zero.
- [p. 15] Apply to P(x)=x(x+a), each fixed a ∈ N:

(9) x(x+a)=n!.

- Each fixed a has a density-zero set of solutions n. For each fixed bound on a, finite union still has density zero => minimal a admitting a solution tends to inf in density.

### Proposition 2.

[p. 15] If n>=4 is a perfect square, either h_(n-1)-l_(n-1)>sqrt(n-1) or h_n-l_n>=sqrt(n).

- n=m^2; a=h_(n-1)-l_(n-1), b=h_n-l_n.
- n>=4 => exists prime p ∈ ((n-1)/2,n-1] (Bertrand); p | (n-1)! but p^2 ∤ (n-1)! => (n-1)! not square, a>=1.
- 4l_n(l_n+b)=4n!=4m^2(n-1)!=4m^2 l_(n-1)(l_(n-1)+a).
- (3.a) b^2-m^2 a^2=(2l_n+b-m(2l_(n-1)+a))(2l_n+b+m(2l_(n-1)+a)) <= difference of squares.
- If 2l_n+b!=m(2l_(n-1)+a), then |b^2-m^2 a^2|>=2l_n+b+m(2l_(n-1)+a)=2(h_n+l_n)/2+2m(h_(n-1)+l_(n-1))/2>=2sqrt(h_n l_n)+2m sqrt(h_(n-1)l_(n-1))=4sqrt(n!) <= (3.a), nonzero integer factor, AM-GM.
- Hence either b>=2(n!)^(1/4)>sqrt(n) or ma>=2(n!)^(1/4)>sqrt(n), so that a>sqrt(n-1) (as printed). [note: the displayed weaker comparison ma>sqrt(n) alone yields only a>1; the inference uses the stronger factorial bound.]
- If 2l_n+b=m(2l_(n-1)+a), then b^2-m^2a^2=0 => b>=ma>=m=sqrt(n).

### Theorem 4.

[p. 15]

- Apply Proposition 2 at every perfect square n>=4: at least one of n-1,n satisfies the asserted lower bound, hence infinitely many indices.

## Computations

[p. 7] Finite checks by listing ratios of 4! and 5! for Lemma 1, failure at n=A=3, and M_(5,1), M_(6,1) computed explicitly above. No computational experiment, code, runtime or search range reported.

## Remarks

[p. 2] Erdős [2,3] suggested (3)-(5) as candidates for (2); Tenenbaum [8] proved (2) for all three and bounded (6) for a wider class of divisor sequences and h. Symmetry reduces divisor gaps to d<=sqrt(N_n); for a divisor sequence it suffices to handle [sqrt(N_(n-1)),sqrt(N_n)]. For each sequence (3)-(5), any β<1/2, all sufficiently large n and sqrt(N_(n-1))<=z<=sqrt(N_n), Tenenbaum finds many divisors d of N_n with z<=d<=(1+n^(-(ln n)^β))z.

[p. 4] **Remark 1.** First inequality in each of Theorems 1 and 2 holds with a slightly larger constant for n>=2^8; only Lemma 1 and Proposition 1 give formal small-n statements.

**Remark 2.** Up to a bounded power of lg n, Theorems 1 and 2 are the best obtainable by this method without radical modification: bounds of form 2^((k^2-k)/2)(k-1)! n^(-k) minimized at 2^k k≈n for fixed n, approximately the stated value. Large constants reflect inability to attain optimum k.

Vose [11], following [10], finds limiting distribution of normalized logarithms of all divisors of n! with error estimate. Error too large to imply even existence of constant c with a divisor in [sqrt(n!)/c,c sqrt(n!)] (text here cites [9]); conversely present results do not imply [11].

[p. 5] Method improves interval width for F, not divisor count; applies to other regular products but not L or R, where Tenenbaum's method works more easily. Special divisors have form a_1...a_i, 1<=a_1<a_2<...<a_i<=n. Possible extension of Tenenbaum's class of h for boundedness of (6) along F not pursued. Upper and lower bounds far apart; almost exponential growth in divisor count suggests neither optimal.

[p. 6] Further sharpening Proposition 1 possible at cost of more complicated statement and proof.

[p. 12-13] For large k, possible threshold n>=2^(k+3)k for Proposition 1 (verification left to reader).

## Cites

[p. 16]
- [1] Berend and Osgood 1992: density-zero solvability of P(x)=n!, deg P>=2 (Theorem 3).
- [2] Erdős 1985: divisor-sequence candidates for (2).
- [3] Erdős 1981: definition (1), conjecture and divisor sequences.
- [5] Erdős, personal communication: questions on divisor density and lower bounds near sqrt(n!).
- [6] Hall and Tenenbaum 1988: general approach to divisor gaps.
- [7] Queffélec 1987, p. 73: Thue-Morse sequence in Lemma 2.
- [8] Tenenbaum 1987: boundedness of (6) and earlier divisor-ratio bounds.
- [9] Vose 1984: proof of Erdős's conjecture (2); also cited in distribution discussion on p. 4.
- [10] Vose 1985: limit theorems for general divisor distributions.
- [11] Vose 1988: limiting distribution for divisors of n! and error estimate.
