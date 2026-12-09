L097 | pp 1-10 of 10 | done

# The distribution of leading digits and uniform distribution mod 1

## Results

[p. 1] Proposed first-digit proportions:
(1.1) log_10(1+1/i), i=1,2,...,9.

[p. 3] Theorem 1. A sequence {a_i} is strong Benford iff {log_10 a_i} is uniformly distributed mod 1.

[p. 3] Corollary 2. If a sequence of real numbers {a_i} is strong Benford, limsup_(n->inf) n log(a_(n+1)/a_n)=inf.

[p. 3] Theorem 3. The sequence n! is strong Benford.

[p. 5] Theorem 4. The triangular array log binom(n,i) is uniformly distributed mod 1 (the binomial-coefficient array has the strong Benford property).

[p. 6] Theorem 5. For 0<=k<=9, D_k(x)/D(x)=1/10+O(1/log x) as x->inf.

[p. 6] Lemma 6. With X uniform on the integers in [0,n] and Y,Q,m as below:
(4.3) E(Y)=(m-E(Q))/2.
(4.4) Var(Y)=(m/4)*(1-(E(Q)+2 Cov(Y,Q))/m).

[p. 7] Theorem 7. With the same notation:
(4.9) sum_(i<=n) Y(i)=n log_2 n/2+O(n).
(4.10) sum_(i<=n) (Y(i)-(log_2 n)/2)^2=n log_2 n/4+O(n*(log n)^(1/2)).

[p. 7-8] Theorem 8. X uniform on the integers in [0,n]; Y the number of ones in its binary expansion; m=floor(log_2 n)+1. Then
sup_(-inf<x<inf) |P((Y-m/2)/sqrt(m/4)<=x)-Φ(x)|<=c/sqrt(m),
where Φ(x)=(1/sqrt(2π))*int_(-inf)^x exp(-t^2/2) dt and c is constant.

## Notation

[p. 2] [x]=floor(x); <x>=x-[x]. u.d. means uniformly distributed mod 1. Left digits are those of a decimal expansion after ignoring sign and leading zeros (e.g. .008 has first digit 8); only positive numbers considered for leading digits. D_1={1,...,9}, D_i={0,...,9} for i>=2; s_k=prod_(i=1..k) D_i (Cartesian product). For a>0, x in s_k, a(x)=1 if the jth digit from the left of a is x_j for each j=1,...,k, and 0 otherwise.

[p. 2] Definition (strong Benford sequence). For every x in s_k and every integer k (digit length k>=1),
(2.a) lim_(n->inf) (1/n)*sum_(i=1..n) a_i(x)=l(x),
where
(2.b) l(x)=log_10(sum_(i=1..k-1) x_i/10^(i-1)+(x_k+1)/10^(k-1))-log_10(sum_(i=1..k) x_i/10^(i-1)).
k=1 gives (1.1).

[p. 4] Triangular array {a_ij} of positive real numbers: i=1,2,...; j=1,...,f(i). χ_[a,b) is the interval indicator for 0<=a<=b<=1.

[p. 4] Definition (u.d. triangular array). For every 0<=a<b<1,
(3.a) lim_(i->inf) (1/f(i))*sum_(j=1..f(i)) χ_[a,b)(<a_ij>)=b-a.

[p. 5] Decimal expansion n=sum_(k>=0) ε_k(n)*10^k, 0<=ε_k(n)<=9; finitely many ε_k(n) nonzero. Y(k)=number of decimal digits of integer k; D(x)=sum_(k<=x) Y(k) counts all digits of integers <=x. For 0<=k<=9, D_k(x)=number of occurrences of digit k in all integers <=x. (Positive integers in the decimal count.)

[p. 6] Binary notation (Lemma 6, Theorems 7,8): X uniformly distributed over integers [0,n]; Y=Y(X)=number of ones in its binary expansion; write x<=n using m=floor(log_2 n)+1 digits including initial zeros. Q=Q(x,n)=number of zeros that cannot be changed to ones without exceeding n (the paper's example: Q(10,5)=1 [note: notation in this example is unclear; binary 10 has value 2]). When random, Q=Q(X,n); E, Var and Cov denote expectation, variance and covariance.

## Proofs

[p. 3] Theorem 1.
- Fix k and x in s_k. a_i(x)=1 iff for some integer j, sum_(r=1..k) x_r*10^(j-r+1)<=a_i<sum_(r=1..k-1) x_r*10^(j-r+1)+(x_k+1)*10^(j-k+1).
- Equivalent to log_10(x_1+...+x_k/10^(k-1))<=<log_10 a_i><log_10(x_1+...+(x_k+1)/10^(k-1)).
- Interval length=l(x) <= (2.b); u.d. implies (2.a).
- Conversely, each interval [a,b), 0<=a<b<=1, can be approximated arbitrarily closely by finite unions of intervals with endpoints log_10(x_1+x_2/10+...+x_k/10^(k-1)) (with rightmost endpoint 1).
- (2.a) gives the length as the limiting relative frequency for these unions; squeeze gives u.d. for all [a,b).

[p. 3] Corollary 2.
- Apply [7], Ch. 1 Thm 2.6, to log_10 a_i via Theorem 1.
- Consequences stated: {n^b} for fixed real b, {an} for a>0, {log_b n} for any base b are not strong Benford. Bounds from the prime number theorem also exclude {P_i} and {log P_i} where P_i is the ith prime.
- If a is irrational, {an} is u.d. mod 1; Theorem 1 implies {2^n} is strong Benford.
- [note: Corollary 2 as printed has no monotonicity hypothesis and no absolute value; the decreasing sequence 2^(-n) has u.d. logarithms by the irrational-multiple criterion, incompatible with the printed limsup.]

[p. 3-4] Theorem 3 (Sarkar's conjecture [12]).
- Suffices to show log_10 n! u.d. <= Theorem 1.
- Stirling and [7], Ch. 1 Thm 1.2 reduce to u.d. of f(n), f(x)=a*(x+1/2)*log x+b*x for constants a,b.
- Differentiation and van der Corput basic estimate [7], Ch. 1 Thm 2.7: for any integer h,
(2.c) (1/n)*|sum_(j=1..n) exp(2πih f(j))|=O(log n/n^(1/2)) as n->inf.
- Weyl criterion [7], Ch. 1 Thm 2.1 gives u.d.
- [note: (2.c) is stated for any integer h; h=0 cannot satisfy it, and Weyl's criterion uses h!=0. The constants a,b are those arising from Stirling.]

[p. 4-5] Section 3, Remarks (on triangular arrays).
1. Main application f(k)=k. [9], p. 93, implies u.d. of the Farey-sequence array and of j/n with j running through the φ(n) numbers coprime to n (φ Euler's function).
2. The left-digit distribution can be defined for 2D arrays by row proportions; Theorem 1 extends to the triangular array setting, so only u.d. versions are stated.
3. Flattening a u.d. triangular array row by row produces a u.d. sequence, but the converse is asserted false even for bounded sequences. The printed example is a_i=1 for i even, 1<=j<=i, and a_i=0 for i odd, 1<=j<=i; analogous claim for leading digits. [note: the array is indexed a_i in the print, not a_ij; its entries are all integers, so its flattened sequence cannot be u.d. mod 1. The displayed example does not establish the asserted converse failure.]

[p. 5] Theorem 4 (Sarkar's conjecture [12]).
- For integer h, symmetry of binomial coefficients gives:
(3.1) |sum_(j=0..n) exp(2πih log binom(n,j))|<=3+2*|sum_(1<=j<n/2) exp(-2πih*(log j!+log (n-j)!))|.
- Stirling and the triangular-array version of [7], Ch. 1 Thm 1.2 reduce to bounding
(3.2) sum_(1<=j<n/2) exp(2πi f(j)).
- As printed: f(x)=-x log x+(n-x) log(n-x), f'(x)=log(n-x)-log x, f''(x)=1/(n-x)-1/x>c/n for some constant c.
- Standard van der Corput argument used in Theorem 3: (3.2)=O(n^(1/2) log n).
- Divide by n; triangular-array Weyl criterion => u.d.
- [note: the printed f, f', f'' are mutually inconsistent (the sign of the second term of f and of a term in f'' do not agree with the displayed derivative); the reduction to (3.2) also suppresses the factor h and logarithmic terms from Stirling. These steps are retained as printed, not repaired. h must be nonzero in the Weyl criterion. The theorem's "log" has no printed base, although its leading-digit application uses base 10.]

[p. 5] Section 4, second and later digits.
- Among integers the proportion with second digit 1 does not converge, but the proposed second-digit law for 1 is log_10((12*22*...*92)/(11*21*...*91))≈.1139.
- Proposed probabilities for digits 0,...,9 in the second position are closer to equal than first-digit probabilities; further positions approach 1/10. Benford's conjecture [2]: pooling all positions of a large multi-digit tabulation should give nearly uniform digit proportions.

[p. 6] Theorem 5. Proof given for k=1.
(4.1) D(x)=sum_(j<=x) Y(j)=sum_(j<=x) ([log_10 j]+1)=x log_10 x+O(x).
- Let ε'_k(j)=1 iff coefficient of 10^k in j is 1, else 0.
(4.2) D_1(x)=sum_(j<=x) sum_(k>=0) ε'_k(j)=sum_(k=0..[log_10 x]) sum_(j<=x) ε'_k(j)=sum_(k=0..[log_10 x]) sum_(i=8*10^k+1..9*10^k) [(x+i)/10^(k+1)]=(x/10) log_10 x+O(x).
- Divide (4.2) by (4.1) to obtain the theorem.
- [note: the source supplies the detailed proof only for digit 1; no separate count for 0 is given.]

[p. 6-7] Lemma 6 (Stein's exchangeable pair).
- Pick I uniformly in [1,m]; x_i is ith digit of x (counting from right for the bit flip), 0<=x<=n, 1<=i<=m.
(4.a) Y'=Y+1-2X_I if X+(1-2X_I)*2^(I-1)<=n; Y'=Y otherwise.
- X' obtained by flipping bit I only if result <=n; symmetry of the flip gives exchangeability of Y,Y'. Thus for any f for which expectations exist:
(4.5) 0=E[(Y'-Y)*(f(Y)+f(Y'))]=E[2*(Y'-Y)*f(Y)+(Y'-Y)*(f(Y')-f(Y))].
- Given X, a 1 flips down with probability Y/m, an allowed 0 flips up with probability 1-Y/m-Q/m, blocked with probability Q/m.
(4.6) E[Y'-Y|X]=-Y/m+(1-Y/m)-Q/m.
- Expectation of (4.6) and (4.5) with f(Y)=1 gives (4.3).
(4.7) E[(Y-Y')^2|X]=1-Q/m.
- Set f(Y)=Y in (4.5), use (4.6), (4.7), (4.3):
(4.8) E(1-Q/m)=2E[Y*(2Y/m-1+Q/m)]=4 Var(Y)/m+2 Cov(Y,Q/m).
- Solve (4.8) for Var(Y) => (4.4).

[p. 7] Theorem 7.
- Q(x)>=k implies x and n coincide in their leftmost k-1 digits. Printed bound for number of x<=n with this prefix: 2^([log_2 n]-(k-1)).
(4.11) P(Q>k)<=1/2^k.
- [note: the displayed prefix-count bound appears to miss a factor of 2 for m=[log_2 n]+1 digits; (4.11) is retained as stated.]
- E(Q)=sum_(k>=0) P(Q>k)=O(1) <= (4.11); (4.3) => (4.9).
- Cov(Y,Q)<=sqrt(Var Y)*sqrt(Var Q); Var Q=O(1) <= (4.11).
- Var(Y)=(log_2 n)/4+O(sqrt(Var Y)) <= Lemma 6.
- Rearrange and use mean from (4.9) => (4.10).

[p. 8-9] Theorem 8.
- S=(Y-m/2)/sqrt(m/4); S'=(Y'-m/2)/sqrt(m/4). For fixed real b, real continuous g is
(4.b) g(x)=sqrt(2π)*exp(x^2/2)*Φ(x)*(1-Φ(b)) if x<=b;
g(x)=sqrt(2π)*exp(x^2/2)*Φ(b)*(1-Φ(x)) if x>=b.
- [13], p. 594: g'(x)=xg(x)+χ_b(x)-Φ(b), χ_b indicator of (-inf,b]; equality in sense of integrals over any interval. Also [13]:
(4.12) |g(x)|<=1, |xg(x)|<=1, |g'(x)|<=1.
- Apply (4.5) with f(Y)=g(S)*sqrt(m)/2:
(4.13) 0=E[sqrt(m)*g(S)*E(Y-Y'|X)-(sqrt(m)/2)*(Y-Y')*(g(S)-g(S'))].
- sqrt(m)*E[Y-Y'|X]=S+Q/sqrt(m) <= (4.6).
- With E(Q)=O(1) and |g|<=1, (4.13) gives
(4.14) 0=E[Sg(S)-(sqrt(m)/2)*(Y-Y')*(g(S)-g(S'))]+O(1/sqrt(m)).
- Define random step function h(t)=Y/(2sqrt(m)) if S-2/sqrt(m)<t<=S; h(t)=(m-Y)/(2sqrt(m)) if S<t<=S+2/sqrt(m); 0 elsewhere. Integral over R is 1.
- Conditional on X: (sqrt(m)/2)*(Y-Y')=0 and S'=S with probability Q/m; =sqrt(m)/2 and S'=S-2/sqrt(m) with probability Y/m; =-sqrt(m)/2 and S'=S+2/sqrt(m) with probability (m-Y-Q)/m.
(4.15) E[(sqrt(m)/2)*(Y-Y')*(g(S)-g(S'))]=E[int_(-inf)^inf g'(t)h(t) dt-(Q/(2sqrt(m)))*(g(S+2/sqrt(m))-g(S))]=E[int_(-inf)^inf (tg(t)+χ_b(t)-Φ(b))*h(t) dt]+O(1/sqrt(m)).
- (4.14), (4.15), int h=1:
(4.16) 0=E[Sg(S)-int_(-inf)^inf (tg(t)+χ_b(t))*h(t) dt]+Φ(b)+O(1/sqrt(m)).
- Support of h gives:
(4.17) P(S<b-2/sqrt(m))<=E[int_(-inf)^inf χ_b(t)h(t) dt]<=P(S<b+2/sqrt(m)).
- Temporarily assume:
(4.18) E[Sg(S)-int tg(t)h(t) dt]=O(1/sqrt(m)).
- Uniformly in b, (4.16), (4.18) yield positive constants e_1,e_2 such that
-e_1/sqrt(m)<=E[int_(-inf)^inf χ_b(t)h(t) dt]-Φ(b)<=e_2/sqrt(m).
- By (4.17), P(S<b)<=E[int_(-inf)^inf χ_(b+2/sqrt(m))(t)h(t) dt]<=Φ(b+2/sqrt(m))+e_2/sqrt(m)<=Φ(b)+e_3/sqrt(m).
- Last bound uses Φ(c)-Φ(c±2/sqrt(m))=O(1/sqrt(m)) uniformly in c; corresponding inequalities lower-bound P(S<b). Continuity of Φ permits the theorem's <= version.
- To prove (4.18): |g(x)-g(y)|<=|x-y| <= (4.12); hence |sg(s)-tg(t)|<=(|s|+1)*|s-t|.
- |E[Sg(S)-int tg(t)h(t) dt]|<=E[(|S|+1)*int_(-inf)^inf |S-t|h(t) dt]=(1/sqrt(m))*E[|S|+1]=O(1/sqrt(m)).
- E[|S|+1]=O(sqrt(E(S^2)))=O(1) by the printed reference to Theorem 9. [note: the paper has no Theorem 9; the preceding variance and mean estimates are in Theorem 7.]
- (4.18) established, completing the proof.

## Computations

[p. 1] Benford [2] collected 20,229 observations grouped into 20 data types; nearly 30% from arithmetic sequences. For the arithmetic sequences, χ^2 goodness-of-fit statistic against (1.1) >440 on 8 degrees of freedom. Listed sequences include 1/n, n^k, a^n for fixed a, n!. No computational method or timing given.

[p. 2] Table 1 ([1], §1): n^b (fixed real b), a^n (fixed a>0), nπ, log_b n (various bases b), n!, p (prime), log p (prime). Section 2 gives the digit-distribution framework for these examples.

[p. 3,5] Sarkar [12] analyzed first digits of 1! through 10000!, and binomial coefficients binom(n,k), 0<=k<=n, n=1,...,500. These numerical results prompted the strong Benford conjectures proved in Theorems 3 and 4. No algorithm, run time, or detailed counts reported here.

## Remarks

[p. 4] The paper states that sequences without the strong Benford property do not have converging first-digit frequencies. [note: lack of the strong property (all prefix lengths) does not by itself establish failure of convergence of first-digit frequencies; this statement is retained, not used as a proof.]

[p. 6] Theorem 5's counting method also applies to subsets such as square-free integers. The probabilistic proof via exchangeable pairs is presented for binary expansions and extends to variance and a central limit theorem. No further explicit conjecture stated.

[p. 9] [4] gives related number-theoretic functions associated with D_1(x).

## Cites

[p. 10] References used above (numbers as in source):
- [1] Abramowitz and Stegun 1964: §1 numerical sequences (Table 1).
- [2] Benford 1938: empirical data, leading-digit law and pooled-digit conjecture.
- [4] Delange 1975: pointer to related digit-sum functions.
- [7] Kuipers and Niederreiter 1974: Ch. 1 Thm 2.6 (Corollary 2), Thm 1.2 (perturbation of u.d. sequences, analog for arrays), Thm 2.7 (van der Corput estimate), Thm 2.1 (Weyl criterion).
- [9] Pólya and Szegő 1972: p. 93, u.d. results underlying Remark 1 in §3.
- [12] Sarkar 1973: numerical studies and conjectures for factorials and binomial coefficients.
- [13] Stein 1970: exchangeable-variable method and p. 594 Stein equation and bounds in Theorem 8.

[p. 10] Acknowledgments and unused bibliography omitted per protocol.
