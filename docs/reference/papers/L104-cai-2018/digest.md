L104 | pp 1-23 of 23 | done

# A local Benford Law for a class of arithmetic sequences

## Results

[p. 9] Theorem 2.8. (Main Theorem). Let b be an integer base >= 2, {a_n} a sequence of positive reals, and {log_b a_n} belong to one of the classes C_(k,i) in Definition 2.4.
- (i) {a_n} has maximal local Benford order k in base b: it is locally Benford distributed of order k, but not of any higher order.
- (ii) For any positive integer h, the iterated product sequence {a_n^(h)} has maximal local Benford order k+h-1 in base b.

[p. 10] Corollary 2.9. Suppose

(2.9) a_n ~ λ n^γ exp(c n^β),

where λ, γ, c, β are constants, λ>0, c>0, β>0, β not an integer. Then {a_n} has maximal local Benford order ceil(β) with respect to any base b>=2.

[p. 10] Corollary 2.10. Let b be an integer base >=2 and suppose

(2.10) a_n ~ λ n^P(n) b^Q(n),

where P,Q are polynomials and λ>0.
- (i) If deg(P)<deg(Q) and Q has irrational leading coefficient, {a_n} has maximal local Benford order k=deg(Q) in base b.
- (ii) If deg(P)>=deg(Q) and P is nonconstant, {a_n} has maximal local Benford order k=deg(P) in base b.

[p. 11] Corollary 2.12. For any positive integer n, the generalized superfactorial sequence (see Definition 2.8), {n!^(h)}, has maximal local Benford order h with respect to any base b>=2.
[note: the source quantifies n rather than h here; "Definition 2.8" is a cross-reference to an item labeled Theorem 2.8, while the iterated product is defined by (2.8) and Example 2.7.]

[p. 11] Theorem 2.13. (Local Benford order of doubly exponential sequences). Let a>1 be real.
- (i) For almost all real θ>1, {a^(θ^n)} has infinite maximal local Benford order with respect to any base b>=2.
- (ii) If θ>1 is algebraic of degree k, then with respect to any base b the maximal local Benford order of {a^(θ^n)} is at most k.

[note: the introductory restatement on p. 5 says the maximal order for algebraic θ is given by the degree over Q; Theorem 2.13(ii) states only an upper bound. Ordinary Benford distribution is not established for every such θ. Definition 2.3 defines maximal order only for sequences already Benford distributed.]

## Notation

[p. 1] Decimal first-digit law:

(1.1) P(leading digit is d) = log_10(1+1/d), d=1,2,...,9.

[p. 6] b integer >=2, a_n>0, n=1,2,...; d_b(x) is the most significant digit of x>0 in base b. log_b x=log x/log b; log natural. floor, ceil are floor and ceiling; {x}=x-floor(x) (also braces for sequences). f~g means f(n)/g(n)->1; f=o(g) means f(n)/g(n)->0; f=O(g) means |f(n)|<=C|g(n)| for all n, C independent of n but possibly depending on other parameters. Vectors are indexed from 0, e.g. f-vector(n)=(f_0(n),...,f_(k-1)(n)), t=(t_0,...,t_(k-1)), 0 zero vector; t is a vector when used as subscript in f_t.

(2.1) P_b(d)=log_b(1+1/d), d=1,2,...,b-1.

(2.a) For d in {1,...,b-1}, d_b(x)=d <=> d*b^k<=x<(d+1)*b^k for some k in Z <=> log_b d<={log_b x}<log_b(d+1).

[p. 8] Difference operator and iterates:

(2.6) Δf(n)=f(n+1)-f(n).

(2.7) Δ^1 f(n)=Δf(n), Δ^(k+1) f(n)=Δ(Δ^k f(n)), k=1,2,...

[p. 9] Iterated product sequences (cf. [13]):

(2.8) a_n^(1)=a_n, a_n^(h+1)=prod_(m=1..n) a_m^(h), h=1,2,...

[p. 12] For a sequence of real numbers f(n), set

(3.5) f_t(n)=sum_(i=0..k-1) t_i f(n+i),

where t=(t_0,t_1,...,t_k) is any k-dimensional vector. [note: p. 13 has final index k rather than k-1 in the vector following (3.5).]

## Proofs

[p. 3] Introductory observations (Sec. 1). The sequences {n}, {n^2}, etc. of polynomial or slower growth fail ordinary natural-density Benford distribution (consider intervals [10^k,2*10^k)). Other densities can give weaker Benford laws. Benford distribution of {2^(2^n)} and {2^F_n} remains open (p. 2).

[p. 6] Definition 2.1. (Local Benford distribution). Let b be an integer base >=2 and {a_n} a sequence of positive reals.
(i) {a_n} is Benford distributed in base b if

(2.2) lim_(N->inf) (1/N) #{n<=N: {log_b a_n}<=α}=α (0<=α<=1).

(ii) Let k be a positive integer. {a_n} is locally Benford distributed of order k in base b if

(2.3) lim_(N->inf) (1/N) #{n<=N: {log_b a_(n+i)}<=α_i (i=0,1,...,k-1)}=α_0 α_1 ... α_(k-1) (0<=α_0,α_1,...,α_(k-1)<=1).

- (2.1) follows from (2.2) <= (2.a): log_b(d+1)-log_b d=log_b(1+1/d).

[p. 7] Remarks 2.2.
(1) A weaker definition of Benford distribution would require

(2.4) lim_(N->inf) (1/N) #{n<=N: d_b(a_n)=d}=log_b(1+1/d) (d=1,...,b-1).

- (2.4) amounts to restricting α in (2.2) to α=log_b(d+1), d=1,...,b-1.
- (2.2) <=> for any positive integer D, the asymptotic frequency of a_n with leading digit block equal to the base-b expansion of D is log_b(1+1/D) <= [7].
- A weaker alternative local definition is

(2.5) lim_(N->inf) (1/N) #{n<=N: d_b(a_(n+i))=d_i (i=0,1,...,k-1)}=prod_(i=0..b-1) log_b(1+1/d_i) (d_i=1,...,b-1).

[note: product upper limit b-1 is as printed; the left side uses k-1.]
(2) For k=1, (2.3) reduces to (2.2).
(3) Local Benford distribution of order k implies that of every smaller order k'<k, in particular Benford distribution (2.2). More generally if {a_n} is locally Benford of order k, for any integers 0<=i_1<i_2<...<i_h<=k the tuple (a_(n+i_1),...,a_(n+i_h)) behaves like independent Benford-distributed random variables. [note: endpoint i_h<=k as printed, whereas (2.3) runs through k-1.]

[p. 7] Definition 2.3. (Maximal local Benford order). Let b be an integer base >=2 and {a_n} a positive real sequence Benford distributed in base b (hence locally Benford of order at least 1).
- (i) If a maximal integer k* exists such that {a_n} is locally Benford of order k*, it is the maximal local Benford order in base b.
- (ii) If no such k* exists (i.e. {a_n} is locally Benford of any order), the sequence has infinite maximal local Benford order in base b.

[p. 8] Definition 2.4. (Classes C_(k,i)). Let {f(n)} be real and k a positive integer.
- (i) class C_(k,0) if for some θ not in Q, lim_(n->inf) Δ^k f(n)=θ.
- (ii) class C_(k,α), 0<α<1, if for some λ!=0, lim_(n->inf) n^α Δ^k f(n)=λ.
- (iii) class C_(k,1) if for some λ!=0, lim_(n->inf) n Δ^(k+1) f(n)=λ.
C_(k,i) denotes any of these three classes.

[p. 8] Remarks 2.5.
(1) C_(k,1) uses the (k+1)st difference, the other two the kth.
(2) A sequence belongs to at most one class C_(k,i), i.e. both k and i are unique.
- If f in C_(k,0), Δ^(k+1) f(n)=Δ^k f(n+1)-Δ^k f(n)->θ-θ=0 <= Definition 2.4.
- Δ^(k+i) f(n)->0 for all i>=1 <= induction.
- Cannot belong to C_(k',0) for k'>k; swap k,k' to exclude k'<k.
- Analogous reasoning gives uniqueness for the other classes and mutual exclusivity. [note: source does not detail these other cases.]
(3) {Δf(n)} belongs to C_(k,i) iff {f(n)} belongs to C_(k+1,i); for any positive integer h, {Δ^h f(n)} belongs to C_(k,i) iff {f(n)} belongs to C_(k+h,i) <= Definition 2.4.
(4) A sufficient condition for f to belong to C_(k,i) is that f on [1,inf) satisfy the continuous analogue of the given condition (ordinary derivative in place of discrete derivative). If f has continuous derivatives through order k, then [p. 9]

(*) Δ^k f(n)=int_0^k f^(k)(n+t) φ_k(t) dt,

where φ_k>=0 is supported on [0,k] and integrates to 1; (*) follows by induction.

[p. 9] Example 2.6. (Using Remarks 2.5(4).)
- (1) For any nonconstant polynomial P(x) with irrational leading coefficient, {P(n)} belongs to C_(k,0) with k=deg(P); in particular {θ n^k} belongs to C_(k,0) when θ is irrational.
- (2) For any nonconstant polynomial P(x), {P(n) log n} belongs to C_(k,1) with k=deg(P); in particular {n^k log n} belongs to C_(k,1).
- (3) For any positive noninteger real β, {n^β} belongs to C_(k,α) with k=ceil(β), α=k-β.

[p. 9] Example 2.7.
- (1) If a_n=n!, then n!^(2)=prod_(m=1..n) m! (superfactorials) and n!^(h) are generalized superfactorials (iterated product).
- (2) If a_n=a^P(n) with P a polynomial of degree d, then a_n^(h)=a^P_h(n) where P_h(n) is a polynomial of degree d+h-1, P_1(n)=P(n), P_(h+1)(n)=sum_(m=1..n) P_h(m).

[p. 13-14] Theorem 2.8. Proof (statement p. 9, Results).
- Set f(n)=log_b a_n in C_(k,i).
- f_t(n) is uniformly distributed modulo 1 for every t in Z^k other than 0 but not for every t in Z^(k+1) other than 0 <= Proposition 3.5.
- Local order k but not k+1, hence maximal order k <= Lemma 3.4, Remarks 2.2(3).
- For (ii), f^(h)(n)=log_b a_n^(h), f^(1)=f; for h>=2, f^(h)(n)=log_b prod_(m=1..n) a_m^(h-1)=sum_(m=1..n) f^(h-1)(m) <= (2.8).
- Δf^(h)(n)=f^(h-1)(n+1); iterating gives Δ^(h-1) f^(h)(n)=f(n+h-1).

(3.6) Δ^(h+k-1) f^(h)(n)=Δ^k f(n+h-1).

- Shifted f(n+h-1) satisfies same asymptotic condition as f; (3.6) gives f^(h) in C_(k+h-1,i) (same class subscript).
- Local order k+h-1 and no higher <= Proposition 3.5 and Lemma 3.4.

[p. 20] Corollary 2.9. Proof (statement p. 10, Results).
- By Lemma 5.2 assume a_n=λ n^γ exp(c n^β), λ>0, γ in R, c>0, β>0 noninteger.
- log a_n=log λ+γ log n+c n^β; f(x)=c_0+c_1 log x+c_2 x^β, c_2!=0, with f(n)=log_b a_n.
- Set k=ceil(β), α=k-β. f^(k)(x)=c_1' x^(-k)+c_2' x^(β-k)=c_1' x^(-k)+c_2' x^(-α), c_2'!=0.
- x^α f^(k)(x)->c_2'; hence n^α Δ^k f(n)->c_2' <= Remarks 2.5(4).
- f in C_(k,α); maximal local order k <= Theorem 2.8.
- Application (p. 10): partition function p(n) satisfies (2.9) with β=1/2, so maximal local order ceil(1/2)=1 for every base b>=2. Its single leading digits are Benford ([1]), but pairs of consecutive terms are not independent Benford in the sense of Definition 2.1.

[p. 20] Corollary 2.10. Proof (statement p. 10, Results).
- By Lemma 5.2 assume a_n=λ n^P(n) b^Q(n), P,Q polynomials, λ>0. f(n)=log_b a_n, with f(x) of form c P(x) log x+Q(x), c=1/log b. [note: source drops the additive constant log_b λ.]
- Put k_P=deg(P), k_Q=deg(Q).
- Case k_P<k_Q: k=k_Q. (P(x) log x)^(k)->0; Q^(k)(x)=k!θ with θ the leading coefficient of Q.
- f^(k)(x)->k!θ, hence Δ^k f(n)->k!θ <= Remarks 2.5(4).
- If θ irrational, k!θ irrational, so f in C_(k,0); maximal local order k <= Theorem 2.8.
- Case k_P>=k_Q: k=k_P. Q^(k+1)(x)=0; (P(x) log x)^(k+1)~c/x for some nonzero c.
- x f^(k+1)(x)->c, hence n Δ^(k+1) f(n)->c <= Remarks 2.5(4); f in C_(k,1); maximal local order k <= Theorem 2.8. [note: source reuses c for nonzero derivative and limit constants.]

[p. 10] Example 2.11.
- (1) {n^n}: (2.10) with λ=1, P(n)=n, Q(n)=0; maximal local order 1 <= Corollary 2.10(ii).
- (2) n! ~ sqrt(2π) n^(n+1/2) exp(-n) <= Stirling; (2.10) with P(n)=n+1/2, Q(n)=-(1/log b)n. Maximal local order 1 <= Corollary 2.10(ii).
- (3) F_n~(1/sqrt(5)) Φ^n, Φ=(sqrt(5)+1)/2 <= Binet's formula. P(n)=0, Q(n)=(log_b Φ)n in (2.10). The leading coefficient of Q, log_b (sqrt(5)+1)/2, is irrational for every integer b>=2; hence {F_n} has maximal local order 1 in every base b>=2 <= Corollary 2.10(i). [note: printed coefficient without brackets, compare Q(n) above; no proof of irrationality supplied.]
- (4) For d a positive integer, {2^(n^d)} satisfies (2.9) with P(n)=0, Q(n)=(log_b 2)n^d. By part (i) of the corollary, maximal local order d for every base b with log_b 2 irrational, i.e. b not a power of 2. [note: reference to (2.9) as printed; P,Q occur in (2.10).]

[p. 20] Corollary 2.12. Proof (statement p. 11, Results).
- {n!} has maximal local Benford order 1 <= Corollary 2.10, Example 2.11(2).
- Iterated products {n!^(h)} have maximal order h <= Theorem 2.8(ii).
[note: the source invokes Theorem 2.8(ii) on the basis of maximal order 1, but that theorem's hypothesis is membership of the logarithm sequence in a class C_(k,i); the proof as printed does not separately verify this.]

[p. 21] Theorem 2.13. Proof (statement p. 11, Results).
- Set f(n)=log_b(a^(θ^n))=α θ^n, α=log_b a>0.
- (i) Infinite maximal local order in base b <= Proposition 6.3(i) and Lemma 6.2.
- (ii) Failure of order k+1 <= Proposition 6.3(ii), Lemma 3.4; hence no higher order.

[p. 11] Example 2.14.
- (1) {2^(2^n)}, θ=2 algebraic of degree 1, is not locally Benford of order 2 or greater <= Theorem 2.13(ii); whether it is of order 1 remains open.
- (2) By Binet's formula

(2.11) 2^F_n ~ 2^((1/sqrt(5)) Φ^n),

where F_n is the nth Fibonacci number, Φ=(sqrt(5)+1)/2. Since Φ algebraic of degree 2, the RHS is not locally Benford of order 3 or greater <= Theorem 2.13(ii); same for {2^F_n} <= (2.11), Lemma 5.2.

[p. 12] Definition 3.1. (Uniform distribution modulo 1 in R^k).
(i) A real sequence {f(n)} is uniformly distributed modulo 1 iff

(3.1) lim_(N->inf) (1/N) #{n<=N: {f(n)}<=α}=α (0<=α<=1).

(ii) A sequence {(f_0(n),...,f_(k-1)(n))} in R^k is uniformly distributed modulo 1 in R^k iff

(3.2) lim_(N->inf) (1/N) #{n<=N: {f_i(n)}<=α_i (i=0,1,...,k-1)}=α_0 α_1 ... α_(k-1), ((α_0,α_1,...,α_(k-1)) in [0,1]^k).

- Equivalent to [11, Ch. 1, Defs. 1.1, 6.1] using β_i<={f_i(n)}<γ_i, 0<=β_i<γ_i<=1 <= linear combinations of (3.2) with α_i in {β_i,γ_i}.
Uniform distribution modulo 1 is abbreviated UD below.

[p. 12] Lemma 3.2. (Weyl's Criterion in R^k; [11, Ch. 1, Thms. 2.1, 6.2, 6.3].)
(i) A real sequence {f(n)} is UD iff

(3.3) lim_(N->inf) (1/N) sum_(n=1..N) exp(2πit f(n))=0 (t in Z other than 0).

(ii) A sequence {(f_0(n),...,f_(k-1)(n))} in R^k is UD in R^k iff

(3.4) lim_(N->inf) (1/N) sum_(n=1..N) exp(2πi(t_0 f_0(n)+...+t_(k-1) f_(k-1)(n)))=0 ((t_0,...,t_(k-1)) in Z^k other than 0).

(iii) A sequence {(f_0(n),...,f_(k-1)(n))} in R^k is UD in R^k iff for any vector (t_0,...,t_(k-1)) in Z^k other than 0, {t_0 f_0(n)+...+t_(k-1) f_(k-1)(n)} is UD.
- (iii) <= (ii) and (i) applied to the linear combination.

[p. 13] Corollary 3.3. (Weyl's Criterion for {(f(n),f(n+1),...,f(n+k-1))}). Let {f(n)} be real and k a positive real number. Then {(f(n),f(n+1),...,f(n+k-1))} is UD in R^k iff, for each t in Z^k other than 0, {f_t(n)} is UD.
- Apply Lemma 3.2(iii) to the consecutive vector and use (3.5).
[note: "positive real number" is as printed, although the dimension and indexing require integer k.]

[p. 13] Lemma 3.4. (Local Benford distribution and uniform distribution modulo 1). Let b be an integer base >=2, {a_n} a sequence of positive reals and f(n)=log_b a_n.
- (i) {a_n} is Benford distributed in base b iff {f(n)} is UD.
- (ii) Let k be a positive integer. {a_n} is locally Benford distributed of order k in base b iff for each t in Z^k other than 0, {f_t(n)} is UD.

Proof.
- (i) <= (2.2), (3.1).
- (ii) (2.3) <=> consecutive k-vector of f is UD in R^k <= (3.2); <=> every nonzero integer projection f_t is UD <= Corollary 3.3.

[p. 13] Proposition 3.5. Let k be a positive integer and {f(n)} a sequence belonging to one of the classes C_(k,i) of Definition 2.4.
- (i) For each k-dimensional t in Z^k other than 0, {f_t(n)} is UD.
- (ii) There exists a (k+1)-dimensional t in Z^(k+1) other than 0 such that {f_t(n)} is not UD.
For polynomial f with irrational leading coefficient a_k, Δ^k f(n)=k!a_k where k=deg f, so f belongs to C_(k,0); this special case was established in [8].

Proof of (i) [p. 17-18].
- Induct on k. For k=1, t=(t_0), f_t(n)=t_0 f(n); tf in C_(1,i) iff f in C_(1,i) for any nonzero integer t, so UD <= Lemma 4.3.
- Assume (i) at k>=1 for every f in C_(k,i) and nonzero k-vector; take f in C_(k+1,i), t=(t_0,...,t_k) in Z^(k+1) other than 0.
- Case sum_(i=0..k) t_i!=0. Identities:
(4.a) Δ^(k+1) f_t(n)=sum_(i=0..k) t_i Δ^(k+1) f(n+i), Δ^(k+2) f_t(n)=sum_(i=0..k) t_i Δ^(k+2) f(n+i).
- f_t satisfies the same one of (4.13)-(4.15), with θ or λ multiplied by sum_(i=0..k) t_i, a nonzero integer.
- Hence f_t belongs to C_(k,i) as stated in the source; UD <= Lemma 4.4. [note: the displayed limits (4.13)-(4.15) characterize C_(k+1,i), not C_(k,i).]
- Case sum_(i=0..k) t_i=0. Telescope:

(4.18) f_t(n)=sum_(i=0..k) t_i f(n+i)=f(n) sum_(i=0..k) t_i + sum_(i=1..k) t_i sum_(j=0..i-1) Δf(n+j)=sum_(j=0..k-1) (sum_(i=j+1..k) t_i) Δf(n+j).

(4.19) s_j=sum_(i=j+1..k) t_i (j=0,1,...,k-1), s=(s_0,...,s_(k-1)).

(4.20) g(n)=Δf(n)=f(n+1)-f(n).

(4.21) f_t(n)=g_s(n).

- Linear transformation (t_1,...,t_k)->s from (4.19) invertible on Z^k; s!=0 iff (t_1,...,t_k)!=0. The latter follows from t!=0 and sum t_i=0, so s is a nonzero integer k-vector.
- g belongs to C_(k,i) <= f in C_(k+1,i), Remarks 2.5(3).
- g_s=f_t is UD <= induction at k.

Proof of (ii) [p. 18-19].
- Routine induction gives

(4.22) Δ^k f(n)=sum_(i=0..k) (-1)^(k-i) binom(k,i) f(n+i).

- Take t_i=(-1)^(k-i) binom(k,i), i=0,1,...,k, so t is a nonzero (k+1)-dimensional integer vector and f_t=Δ^k f.
- If C_(k,0), Δ^k f(n)->θ; if C_(k,α), Δ^k f(n)->0; in both cases not UD.
- If C_(k,1), for any integers N>=1 and 0<=m<=N,

(4.b) Δ^k f(N+m)-Δ^k f(N)=sum_(h=0..m-1) Δ^(k+1) f(N+h)=(1+o(1)) sum_(h=0..m-1) λ/(N+h),

as N->inf, uniformly for 0<=m<=N.
- δ=min(1,1/(4|λ|)); for sufficiently large N and 0<=m<=δN,

(4.c) |Δ^k f(N+m)-Δ^k f(N)|<=1/3

<= (4.b).
- For N<=n<=(1+δ)N, Δ^k f(n) reduced modulo 1 covers an interval of length at most 2/3 (on the circle) <= (4.c); thus not UD.

[p. 14] Lemma 4.1. (van der Corput's Difference Theorem, [11, Ch. 1, Thm. 3.1]). Let {f(n)} be a sequence of real numbers such that for each positive integer h, {f(n+h)-f(n)} is UD. Then {f(n)} is UD.

[p. 14] Lemma 4.2. (Discrete van der Corput Lemma). Let {f(n)} be real, a<b positive integers, and suppose for some real Λ>0, α>1,

(4.1) Λ<=|Δ^2 f(n)|<=αΛ (a<=n<b).

Then

(4.2) |sum_(n=a..b-1) exp(2πi f(n))|<=C(α(b-a)Λ^(1/2)+Λ^(-1/2)),

C absolute.
- Proof indicated: follow [9, Thm. 2.2], replacing the continuous Kusmin-Landau inequality [9, Thm. 2.1] by its discrete version [15]. [note: source gives no detailed proof.]

[p. 15] Lemma 4.3. (Uniform distribution of sequences in C_(1,i)). Let {f(n)} be a sequence of real numbers belonging to one of the classes C_(1,i), i.e. satisfying one of:

(4.3) lim_(n->inf) Δf(n)=θ for some θ not in Q.

(4.4) lim_(n->inf) n^α Δf(n)=λ for some α in (0,1) and λ!=0.

(4.5) lim_(n->inf) n Δ^2 f(n)=λ for some λ!=0.

Then {f(n)} is UD.

Proof.
- Case (4.3): [11, Ch. 1, Thm. 3.3].
- Case (4.4): fix α in (0,1), t in Z other than 0, λ!=0. WLOG t>0, λ>0. K large but fixed; consider [N,N+KN^α). By (4.4),

(4.6) f(N+m)-f(N)=sum_(h=0..m-1) Δf(N+h)=(1+o(1)) sum_(h=0..m-1) λ(N+h)^(-α)=(1+o(1))mλN^(-α)=mλN^(-α)+o(1) (0<=m<KN^α),

with o(1) uniform in this range as N->inf.
- Factor out the constant phase and apply (4.6):

(4.7) |sum_(N<=n<N+KN^α) exp(2πit f(n))|=|sum_(0<=m<KN^α) exp(2πit(f(N+m)-f(N)))|=|sum_(0<=m<KN^α) (exp(2πit mλN^(-α))+o(1))|.

- Geometric sum:

(4.8) |sum_(m=0..M) exp(2πiθm)|<=2/|exp(2πiθ)-1|<=1/|θ| (0<|θ|<=1/2).

- Apply (4.8) with θ=tλN^(-α) and take N large; for some N_0,

(4.9) |sum_(N<=n<N+KN^α) exp(2πit f(n))|<=2/(tλN^(-α)) (N>=N_0).

- [p. 16] Saving factor 2/(Ktλ) over trivial bound. Split [N_0,N] into intervals [N',N'+K(N')^α), initial interval possibly shorter; apply (4.9):

(4.10) limsup_(N->inf) (1/N)|sum_(n=1..N) exp(2πit f(n))|<=2/(Ktλ).

- K arbitrarily large => limit 0 => UD <= (3.3).
- Case (4.5): for each t in Z other than 0, WLOG t>0, λ>0. For some positive integer N_0,

(4.d) λ/(2n)<Δ^2 f(n)<2λ/n (n>=N_0)

<= (4.5). Thus

(4.11) tλ/(4N)<Δ^2(tf(n))<2tλ/N (N_0<=N<=n<2N).

- On [N,M), N_0<=N<M<=2N, apply Lemma 4.2 with Λ=tλ/(4N), α=8:

(4.12) |sum_(n=N..M-1) exp(2πit f(n))|<=C(8(M-N)(tλ/(4N))^(1/2)+(tλ/(4N))^(-1/2))<=C_(t,λ) N^(1/2) (N_0<=N<M<=2N),

C_(t,λ) depending only on t,λ.
- Split into dyadic intervals [N',2N') and an interval [N',N] with N<2N' => (3.3), hence UD.

[p. 16-17] Lemma 4.4. (Uniform distribution of sequences in C_(k,i)). Let {f(n)} be a sequence of real numbers belonging to one of the classes C_(k,i). Then {f(n)} is UD.

Proof.
- Induct on k; k=1 <= Lemma 4.3.
- Suppose true for k in N; f in C_(k+1,i) satisfies one of

(4.13) lim_(n->inf) Δ^(k+1) f(n)=θ for some θ not in Q.

(4.14) lim_(n->inf) n^α Δ^(k+1) f(n)=λ for some α in (0,1), λ!=0.

(4.15) lim_(n->inf) n Δ^(k+2) f(n)=λ for some λ!=0.

- [p. 17] For each positive integer h, set

(4.16) Δ_h f(n)=f(n+h)-f(n).

- UD of every Δ_h f suffices <= Lemma 4.1.
- Telescope and commute differences:

(4.17) Δ^k(Δ_h f(n))=Δ^k(sum_(i=0..h-1) Δf(n+i))=sum_(i=0..h-1) Δ^(k+1) f(n+i).

- Δ_h f satisfies the same relation (4.13)-(4.15) with k+1 replaced by k and θ or λ replaced by hθ or hλ; hence in C_(k,i).
- Δ_h f UD <= induction; f UD <= Lemma 4.1.

[p. 19] Lemma 5.1. Let {u_n}, {u_n*} be sequences of real numbers satisfying u_n-u_n*->0 (n->inf). Then {u_n} is UD iff {u_n*} is UD. [11, Ch. 1, Thm. 1.2].

[p. 19] Lemma 5.2. Let {a_n}, {a_n*} be sequences of positive real numbers satisfying

(5.1) a_n~a_n* (n->inf).

Then {a_n} is locally Benford distributed of order k with respect to some base b iff {a_n*} is locally Benford distributed of order k with respect to the same base b.

Proof.
- Set f(n)=log_b a_n, f*(n)=log_b a_n*. (5.1) is equivalent to

(5.2) f(n)-f*(n)->0 (n->inf).

- Local order k of each sequence <=> UD of the corresponding projections f_t or f*_t for every t=(t_0,...,t_(k-1)) in Z^k other than 0 <= Lemma 3.4.
- For every such t, f_t(n)-f*_t(n)=sum_(i=0..k-1) t_i(f(n+i)-f*(n+i))->0 <= (5.2).
- f_t UD iff f*_t UD <= Lemma 5.1; hence the claimed equivalence.

[p. 20] Definition 6.1. (Complete uniform distribution modulo 1; cf. [17]). A sequence {f(n)} of reals is completely UD modulo 1 if for any positive integer k the k-dimensional sequence {(f(n),f(n+1),...,f(n+k-1))} is UD modulo 1 in R^k.

[p. 20-21] Lemma 6.2. (Infinite maximal local Benford order and complete uniform distribution modulo 1). Let b be an integer base >=2, {a_n} a positive real sequence and f(n)=log_b a_n. Then {a_n} has infinite maximal local Benford order in base b iff {f(n)} is completely UD.
- Immediate <= Definitions 2.1, 2.3, 6.1 and 3.1.

[p. 21] Proposition 6.3. Let α>0 be real.
- (i) For almost all irrational θ>1, {α θ^n} is completely UD modulo 1.
- (ii) If θ is an algebraic number of degree k, there exists a (k+1)-dimensional vector t=(t_0,...,t_k) in Z^(k+1) other than 0 for which {sum_(i=0..k) t_i α θ^(n+i)} is not UD.

Proof.
- (i) Special case of Franklin [8, Thm. 15].
- (ii) Implicit in [8, proof of Thm. 16]; since θ algebraic of degree k, exists polynomial p(x)=sum_(i=0..k) a_i x^i, a_i in Z, a_k!=0, p(θ)=0.
- Choose t=(a_0,...,a_k) in Z^(k+1) other than 0.

(6.a) sum_(i=0..k) t_i α θ^(n+i)=sum_(i=0..k) a_i α θ^(n+i)=α θ^n P(θ)=0, for every n in N.

- Constant zero sequence not UD. [note: p is denoted P in the final displayed identity in the paper.]

## Computations

[p. 1-4] Some experimental results were generated using the Illinois Campus Computing Cluster; paper specifies no algorithms, precision, hardware timings or run times.
- Figure 1 (p. 2): frequencies of first digits 1,...,9 in base 10 among the first 10^5 terms of {2^n}, {2^(n^2)}, {n!}, {p(n)}, versus (1.1). All in excellent agreement. [omitted: plotted bar heights, not tabulated, p. 2]
- Table 1 (p. 3): concatenated base-10 leading digits of the first 50 terms:

| Sequence | Leading digits |
| --- | --- |
| 2^n | 2481361251 2481361251 2481361251 2481361251 2481371251 |
| 2^(n^2) | 2156365121 2271519342 5412132118 1169511474 1146399353 |
| n! | 1262175433 3468123612 5126141382 8282131528 3162152163 |
| p(n) | 1235711234 5711122346 7111123345 6811112233 4567811112 |

Digit 1 counts respectively 15,15,14,18, vs 50 log_10 2≈15.05... . Digits of 2^n nearly periodic/correlated; p(n) tends to repeat digits; 2^(n^2) and n! appear more random.
- Figure 2 (p. 4): frequencies of selected consecutive first-digit pairs (1,1), (1,2), (2,1), (2,2) among first 10^5 terms of the same four sequences in base 10, vs P(d_1)P(d_2)=log_10(1+1/d_1) log_10(1+1/d_2). Some bars zero. Only 2^(n^2) agrees closely. [omitted: plotted bar heights, not tabulated for all sequences, p. 4]
- Table 2 (p. 4): same selected pairs for 2^(n^2) among first N terms, N=10^k, k=4,5,...,9:

| N | (1,1) | (1,2) | (2,1) | (2,2) |
| --- | --- | --- | --- | --- |
| 10^4 | 0.0888777 | 0.054454 | 0.0552592 | 0.0312028 |
| 10^5 | 0.0894678 | 0.0528286 | 0.053985 | 0.0306747 |
| 10^6 | 0.0906688 | 0.0527907 | 0.0528264 | 0.0308901 |
| 10^7 | 0.0906353 | 0.052968 | 0.0529541 | 0.0309502 |
| 10^8 | 0.0906542 | 0.0529921 | 0.0529683 | 0.0310264 |
| 10^9 | 0.0906257 | 0.0530009 | 0.0530023 | 0.0310054 |
| Benford | 0.0906191 | 0.0530088 | 0.0530088 | 0.0310081 |

The data support pairwise Benford behavior for consecutive terms of {2^(n^2)}. Theorem 2.8 and its corollaries give maximal order 2 for this sequence, 1 for {2^n}, {n!}, {p(n)} in base 10. The formal results use Definition 2.1, not merely first-digit frequencies.

## Remarks

[p. 21-22] Sec. 7 (concluding remarks).
- Possible generalization of C_(k,α): for f(n)=log_b a_n, n^α(log n)^β Δ^k f(n)->λ with λ!=0, 0<α<1, β constant.
- Can asymptotic conditions on Δ^k f(n) be replaced by Fejer monotonicity conditions of [11, Ch. 1, Thm. 3.4], i.e. Δ^k f(n) monotone, Δ^k f(n)->0 and n Δ^k f(n)->inf? Induction for Proposition 3.5 depends essentially on asymptotic formulas and breaks down without them; whether that proposition holds under these conditions is unclear.
- Global Benford quality (rate at which digit frequencies converge) largely independent of local quality. Any geometric sequence {a^n} with log_10 a not in Q has maximal order 1 in base 10; convergence rates depend strongly on irrationality exponent of log_10 a and vary widely.
- Growth of a_n appears related to maximal local order when f(n)=log_b a_n is sufficiently smooth; smooth f of polynomial or slower growth not expected to give infinite local order. Mersenne numbers 2^p_n-1 (p_n nth prime) have random-like local f even though p_n grows at smooth rate n log n; numerical evidence [6] suggests infinite maximal local order for {2^p_n-1}, unlike {2^(n log n)-1}, maximal order 1 by Theorem 2.8.
- [17] shows for any sequence {k_n} of distinct positive integers and almost all θ>1, {θ^k_n} is UD modulo 1; argument equally applies to {α θ^k_n}, α>0. Following proof of Theorem 2.13 translates the latter to a statement on maximal local order of {a^(θ^k_n)}.
- Metric results such as Theorem 2.13 are nonconstructive, cannot decide the property for a specified sequence. Theorem 2.8 constructs arbitrarily large finite local orders (e.g. {2^(n^d)}); no single "natural" sequence with infinite maximal local order known to authors.

## Cites

[p. 22-23]
[1] Anderson, Rolen & Stoehr 2011: Benford law of partition function and modular-form coefficients.
[6] Cai, Faust, Hildebrand, Li & Zhang 2018: numerical evidence on local leading digits of Mersenne numbers.
[7] Diaconis 1977: equivalence of (2.2) with all leading-block frequencies; classical Benford examples.
[8] Franklin 1963: polynomial case of Proposition 3.5; Theorem 15 (metric complete uniform distribution), proof of Theorem 16 (algebraic obstruction).
[9] Graham & Kolesnik 1991: Theorem 2.2, continuous van der Corput estimate and argument adapted in Lemma 4.2; Theorem 2.1, continuous Kusmin-Landau inequality.
[11] Kuipers & Niederreiter 1974: Chapter 1 Definitions 1.1, 6.1 (UD), Theorems 2.1, 6.2, 6.3 (Weyl), 3.1 (difference theorem), 3.3 (irrational limit of first difference), 1.2 (asymptotically equal sequences), 3.4 (Fejer conditions).
[13] Massé & Schneider 2015: iterated product sequences (2.8).
[15] Mordell 1958: discrete Kusmin-Landau inequality used in Lemma 4.2.
[17] Niederreiter & Tichy 1985: complete uniform distribution; metric result for distinct positive integer exponents.

