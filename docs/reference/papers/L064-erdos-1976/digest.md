L064 | pp 1-19 of 19 | done

# On products of factorials

## Results

[p. 2] Theorem 1.

(2) m(n) ≡ |{m(A): A ⊆ [1,n]}| = exp((1+o(1)) n log log n/log n).

[p. 6] Fact 1. D_k = ∅ for k > 6.

[p. 6] Fact 2. D_2 = {n^2: n > 1}.

[p. 6] Theorem 2. D_3(n) = o(n).

[p. 7] Fact 3. The product of k consecutive integers > k is divisible by some prime p > k (Sylvester–Schur [1]).

[p. 7] Fact 4. The number of n <= x such that for some k the largest prime factor of n(n-1)...(n-k+1) occurs to a power > 1 is o(x).

[p. 7] Fact 5. A set of k consecutive integers always contains an integer which is either prime or divisible by a prime exceeding ck log k (Erdős [2]).

[p. 9] Theorem (Ramachandra [5], unnumbered). Let k^(3/2) <= u <= k^(log log k). The largest prime divisor P(u,k) of prod_(i=1..k)(u+i) satisfies P(u,k) > k^(1+2^λ(u,k)), where λ(u,k) = -((log u)/(log k)+8).

[p. 10] Fact 6. lim_(n->inf) D_4(n)/D_3(n) = inf.

[p. 10] Fact 7. If p ∈ {2,3,5,7,11} is a proper divisor of n, then n ∈ F_5.

[p. 11] Theorem 3. For almost all primes p,

(22) 13p ∉ F_5.

[p. 11] Fact 8. In the proof of Theorem 3, with a_1=13q > a_2 > a_3 > a_4 > a_5 and (23),

(25) a_5 < c a_1^(2/3).

[p. 12] Fact 9. For almost all primes p, all of 13p ± 1, 12p ± 1, 11p ± 1, ..., p ± 1 have a prime factor exceeding p^ε. Here "almost all" means all but c_ε π(x) primes <= x, with c_ε -> 0 as ε -> 0.

[p. 13] Fact 10. I_2 contains exactly one multiple of q (notation of Theorem 3).

[p. 14] Fact 11. |I_1|+|I_2| >= 3 (same notation).

[p. 14] Fact 12. For any a <= 13 and any m and almost all primes p, the largest prime factor p' of prod_(k=-m..m)(ap-13k-1) occurs to the first power.

[p. 15] Fact 13. p* divides at most one element of I_1 ∪ I_2 (p* defined in proof of Theorem 3).

[p. 17] Fact 14. n* = 527 = 17·31, where n* is the least element of D_6=F_6-F_5.

## Notation

[p. 2] All integers positive. p_i ith prime; p,q,q_i primes; δ,ε,c (possibly subscripted) suitably chosen positive constants; π(x) number of primes <= x; |X| cardinality; [1,n]={1,2,...,n}.

(1) prod_(k=1..t) a_k! = y^2, with largest a_k=n; seek minimum t for distinct factorial arguments.

For A ⊆ [1,n], m(A)=prod_(a∈A) a!; m(n) defined in (2).

[p. 3]

(3) d_k = p_k-p_(k-1).

[p. 5–6] F_k={n: exists A ⊆ [1,n], max_(a∈A) a=n, |A|<=k, m(A)=y^2 for some integer y}, k>=1; F_0=∅. D_k=F_k-F_(k-1). S(n)=|{s∈S:s<=n}| for any set S; q̄(x) square-free part of x (square class). P(n) greatest prime factor of n; p^α || n means p^α | n but p^(α+1) ∤ n.

[p. 11–16] For Theorem 3, I_1={a_1,...,a_2+1}, I_2={a_3,...,a_4+1} (descending consecutive integers); aq unique multiple of q in I_2 (Fact 10); p',p'',p* defined below.

## Proofs

[p. 2–5] **Theorem 1.**
- Upper bound: write prod_(a∈A) a! = B prod_k A_k = 2^α_1 3^α_2 ... p_t^α_t, t=π(n); A_k comprises prime powers with primes in (n/2^(k+1), n/2^k], 0<=k<=(2 log log n)/log 2; remaining primes (<n/log^2 n) divide B.
- [p. 3] n^2>α_1>=α_2>=...>=α_t. Hence at most (n^2)^(n/log^2 n)=exp(2n/log n) choices for B.
- (2.a) Number of primes in kth interval = (1+o(1)) n/(2^(k+1) log n), since 2^k<=log^2 n; their exponents α_j<2^(k+1)n.
- (2.b) Number of A_k choices <= binom(2^(k+1)n+(1+o(1))n/(2^(k+1) log n), 2^(k+1)n) < (c·2^(2k) log n)^((1+o(1))n/(2^(k+1) log n)) <= nonincreasing exponent sequences.
- (2.c) Number of prod_k A_k choices at most (c log n)^((1+o(1))sum_k n/(2^(k+1) log n)) prod_k (2^k)^(n/(2^k log n)), giving exp((1+o(1))n log log n/log n). [note: scan has a dot-like mark before exp on the continuation line, and lacks (1+o(1)) in the second product's exponent; the asymptotic upper bound is the one stated in the paper.]
- Combine with B estimate => upper bound (2).
- Lower bound: define d_k by (3), r=π(n); first show
- (4) m(n) >= prod_(k=2..r) d_k.
- For A⊆[1,n], U(A)=(u_2(A),u_3(A),...,u_r(A)), u_k(A)=|{a∈A:p_(k-1)<=a<p_k}| <= d_k.
- For w=(w_2,...,w_r), w_k<=d_k, choose A_w=union_k {v:p_(k-1)<=v<p_(k-1)+w_k} => u_k(A_w)=w_k.
- (5) m(A_w)=m(A_w') => w=w'.
- [p. 4] Proof of (5): w_r=w'_r by equality of the powers of p_(r-1) in m(A_w), m(A_w'); induct downward: if w_i=w'_i for i>k, equality of powers of p_(k-1) forces w_k=w'_k.
- There are prod_(k=2..r) d_k choices of positive w_k<=d_k => (4).
- To finish lower bound suffice to show
- (6) prod_(p_k<=n) d_k = exp((1+o(1)) n log log n/log n).
- PNT gives (1+o(1))n/log n factors; sum_(p_k<=n) d_k=p_r (as written); product maximized with equal factors.
- (7) prod_(p_k<=n) d_k <= (n/π(n))^π(n) = (log n)^((1+o(1))n/log n) = exp((1+o(1))n log log n/log n) <= AM–GM, PNT.
- [note: products indexed by p_k<=n in (6)–(8) and displayed sum include k=1, while (3) and (4) only use defined prime gaps k>=2; p_0 is not specified. Source indices retained.]
- Split prod_(p_k<=n)d_k=Π_1 Π_2 with d_k<=log n/log log n in Π_1 and d_k>log n/log log n in Π_2.
- By Brun's method the number of d_k<=n satisfying d_k=t is < (cn/log^2 n)prod_(p|t)(1+1/p) < (c_1 n/log^2 n)log log t. [note: paper writes d_k<=n here, rather than restricting p_k<=n as needed in the following count.]
- Hence number of k with p_k<=n, d_k<=log n/log log n is < c_2 n log log log n/(log n log log n)=o(n/log n).
- prod_(p_k<=n)d_k >= Π_2 >= (log n/log log n)^((1+o(1))n/log n) >= exp((1+o(1))n log log n/log n) => (6).
- (4),(6) and upper bound prove (2).
- [p. 5] For all sufficiently large n the authors say a slightly more complicated argument gives
- (8) prod_(p_k<=n) d_k < exp(n log log n/log n).
- They also assert m(n)/prod_(k=1..π(n))d_k -> inf, but no proof is given for either assertion.

[p. 5–6] **Fact 1.**
- (9) p ∉ D_k for any prime p and any k <= p occurs only in p! and to exponent 1 when largest argument p.
- Every composite n belongs to union_k D_k: (i) n=a^2 => n!(n-1)!=y^2, n∈F_2; (ii) n=a^2 b, a>1,b>1 => n!(n-1)!b!(b-1)!=y^2, n∈F_4; (iii) n=ab, a>1,b>1,a!=b => n!(n-1)!a!(a-1)!b!(b-1)!=y^2, n∈F_6 (if |a-b|=1, n∈F_4 by cancellation of repeated factorial).
- Thus F_6 contains every composite; D_1={1}, primes excluded => Fact 1.

[p. 6] **Fact 2.**
- For n>1, n! is not square; two distinct factorials give a square iff corresponding consecutive product is a square.
- No nontrivial product (more than one term) of consecutive integers can be a square <= Erdős–Selfridge [3].
- Thus only adjacent factorials can give n∈D_2, precisely squares n>1; all nonprime nonsquare integers partitioned into D_3,D_4,D_5,D_6.

[p. 6–9] **Theorem 2.**
- First two constructions of D_3: for a>1, n=b^2 q̄(a!) ∈ D_3 for b sufficiently large:
- (10) n!(n-1)!a! = y^2.
- Also write a!=uv, gcd(u,v)=1, and take any solution of Pell equation ux^2-vy^2=1; put a_1=ux^2, a_2=vy^2-1=a_1-2.
- (11) q̄(a_1!a_2!a!)=q̄(a_1(a_1-1)uv)=q̄(ux^2·vy^2 uv)=1.
- When u is nonsquare, a_1∈D_3 as stated. [note: distinct positive factorial arguments with a<a_2 are required by the definition; for small Pell solutions this is not stipulated in the source.]
- Suppose a_1∈D_3. Then a_1>a_2>a_3 with a_1!a_2!a_3!=y^2. Write a_1=a_2+k.
- (12) a_1(a_1-1)...(a_1-k+1)a_3! = z^2.
- [p. 7] Product of primes in (a_3/2,a_3) exceeds c_1 exp((1/2+o(1))a_3); each occurs to exponent 1 in a_3!, hence divides the block in (12).
- (13) a_1^k > c_1 exp(a_3/2), i.e. a_3<c_2 k log a_1. [note: preceding estimate with o(1) in exponent alone does not give displayed fixed-constant lower bound; weaker log-size bound is what proof uses.]
- [p. 8] Except for o(x) integers a_1<=x, assume largest prime p of block occurs to exponent 1 (paper cites Fact 2 here; [note: Fact 4 is stated density estimate]). Also assume a_1 has a prime factor >a_1^ε; exceptions have density <=c(ε) with c(ε)->0 as ε->0.
- (17) p>a_1^ε.
- p>k <= Fact 3 as invoked in source; p divides exactly one block integer. Since p occurs to exponent 1, (12) forces p|a_3!.
- (18) a_3>=p.
- (19) k>c_4 a_3/log a_1 > c_4 a_1^ε/log a_1 > c_5 a_1^(ε/2) <= (13),(17),(18).
- a_1>k^(3/2) <= Huxley [4] (otherwise [a_1,a_1-k] contains prime).
- [p. 9] Apply Ramachandra's theorem stated in Results. For some δ=δ(ε)>0 there is prime q>k^(1+δ) dividing block.
- (20) a_3>=p>=q>k^(1+δ) <= (18).
- (21) a_3<c_2 k log a_1<c_1(ε) k log k <= (13),(19).
- (19),(20),(21) inconsistent for large x, taking a_1>x^(1/2) as permitted. Thus (12) impossible except for o(x) integers a_1<=x (let ε->0 after x->inf) => Theorem 2.

[p. 7] **Fact 3.** Invoked from Sylvester–Schur [1]; no proof in paper.

[p. 7–8] **Fact 4.**
- Call integer bad if in interval [a,a-1,...,a-k+1] whose product has largest prime divisor with exponent >=2. Suffices to show o(x) bad integers n<=x.
- Fix prime p and interval I_k of length k with bad integer because p is largest prime factor and some term divisible by p^α, α>=2. No term in I_k can be prime (as argued in paper).
- p>ck log k <= Fact 5.
- (14) k<c_3 p/log p.
- Up to x at most x/p^2 multiples of p^2, giving bound on bad integers <=x due to p:
- (15) (x/p^2)(c_3 p/log p)=c_3 x/(p log p).
- [p. 8] For fixed large integer D,
- (16) |{a<=x: all prime factors of a <=D}|<c_4 log^D x.
- Any interval I'_k containing such an a and with all terms D-smooth has length <=2D; otherwise prime D<q<2D (Chebyshev) divides term => contradiction.
- Sum of lengths of these I'_k at most c(D) log^D x=o(x).
- Hence count of bad integers <=x at most sum_(D<p<=x) c_3 x/(p log p)+o(x) <= ε(D)x, ε(D)->0 as D->inf => Fact 4.
- [note: argument for stronger "bad" definition counts p^2 multiples only up to x although intervals containing n<=x may extend above x; it also asserts a repeated largest prime occurs squared in one term. Steps given as in source.]

[p. 7] **Fact 5.** Invoked from [2]; no proof in paper.

[p. 10] **Fact 6.**
- If n=m^2 r, m>1, then q̄(n!(n-1)!r!(r-1)!)=q̄(nr)=1 => n∈F_4. Squares already in F_2.
- All multiples of 4 belong to F_4; D_4 has positive density as stated, hence D_4(n)/D_3(n)->inf <= Fact 2, Theorem 2 (D_1 finite).
- Squarefree members of F_4: if a and a+1 both squarefree, take a_1=a(a+1), a_2=a(a+1)-1, a_3=a+1, a_4=a-1.
- q̄(a_1!a_2!a_3!a_4!)=q̄(a(a+1)·(a+1)a)=1 => a_1∈F_4.
- For any fixed prime q, almost all n=pq, p prime, do not belong to F_4; authors say proof uses Ramachandra [5], not given here.

[p. 10–11] **Fact 7.**
- E. G. Straus (oral communication): integers with very small prime factor belong to F_5.
- The following five expressions are squares (n=pm):
  - (2m)!(2m-1)!m!(m-1)!2!
  - (3m)!(3m-1)!(2m)!(2m-1)!3!
  - (5m)!(5m-1)!m!(m-1)!6!
  - (7m)!(7m-1)!(5m)!(5m-1)!7!
  - (11m)!(11m-1)!(7m)!(7m-1)!11!
- Cancel repeated factorials in pairs and omit 1! if needed; Fact 7.

[p. 11–16] **Theorem 3.**
- Suppose 13q∈F_5 for large prime q. Assume 13q∈D_5 since 13p∉F_4 for almost all primes p (claim at end of four-factor section, p. 10).
- There exist a_1=13q>a_2>a_3>a_4>a_5 with
- (23) a_1!a_2!a_3!a_4!a_5! = y^2.
- (24) a_1(a_1-1)...(a_2+1) a_3(a_3-1)...(a_4+1) a_5! = z^2.
- I_1,I_2 as in Notation. No prime can occur in I_1, so only multiple of q in I_1 is a_1=13q (Huxley bound (26) for large q). q>a_5 <= Fact 8. Therefore I_2 contains at least one multiple aq of q <= (24).
- I_2 contains exactly one multiple aq (Fact 10), a<13; |I_1|+|I_2|>=3 (Fact 11).
- [p. 15] By Fact 12 and extensions, assume largest prime p' dividing any element ≡-1 (mod 13) in I_1∪I_2 occurs to exponent 1, and largest prime p'' dividing any element in I_2-{aq} occurs to exponent 1.
- (24.a) Define p*=p'' if |I_1|=1, p*=p' if |I_1|>1. Assume p*>q^ε <= Fact 9.
- [p. 16] Fact 13 and first-power assumption imply a_5>=p* <= (24).
- All primes in (a_5/2,a_5) must divide elements of I_1∪I_2; hence
- (34) (13q)^(|I_1|+|I_2|) >= prod_(x∈I_1∪I_2)x >= prod_(a_5/2<p<a_5)p > exp((1/2+o(1))a_5) >= c exp(p*/2).
- Hence |I_1|+|I_2| > c_1 p*/log q > c_1 ε p*/log p*.
- By Ramachandra [5], either I_2-{aq} has an element with prime divisor > (c_2 ε p*/log p*)^(1+η) or I_1∪I_2 has an element ≡-1 (mod 13) with prime divisor > (c_2 ε p*/log p*)^(1+η). Contradiction for large q by definition of p* (using respective case of (24.a)).
- Thus (23) impossible for almost all primes q => (22).
- [note: (34) uses fixed-factor bound from asymptotic exponential estimate, as in (13). Choice between two alternatives in last invocation of Ramachandra is compressed in paper.]
- [p. 17] Authors state same proof works for all primes >=13; for 2,3,5,7,11 Fact 11 fails, i.e. (24) has solutions with 13 replaced by smaller prime.

[p. 11–12] **Fact 8.**
- No prime in I_1 <= (24).
- (26) a_1-a_2<a_1^(3/5) <= Huxley [4].
- Assume a_4>a_1^(2/3), otherwise (25) already holds.
- Case (i), large a_1, a_3-a_4>=a_4^(3/5): a_1^(a_1^(3/5)) >= prod_(a_4<p<=a_3)p > c_1 exp((1+o(1))(a_4-a_3)) <= Huxley [4] and each prime p∈I_2 divides some term in I_1 for (24).
- [note: displayed exponential on p. 11 has a_4-a_3, a negative gap, despite positive gap used in deduction below; retained as printed.]
- [p. 12] Therefore a_3-a_4<c_2 a_1^(3/5) log a_1.
- Case (ii), a_3-a_4<a_4^(3/5) => a_3-a_4<a_1^(3/5).
- In either case prod_(a_4<x<=a_3)x < a_3^(c_2 a_1^(3/5)) log a_1. [note: log a_1 outside exponent in this line as printed, inside exponent in next estimate.]
- prod_(a_5/2<p<=a_5)p > c_3 exp((1/2+o(1))a_5), each such p must divide some integer in I_1∪I_2 <= (24).
- Therefore c_3 exp(a_5/2)<a_3^(c_2 a_1^(3/5) log a_1)·a_1^(a_1^(3/5)); a_5<c_4 a_1^(3/5) log^2 a_1<c a_1^(2/3) => (25).
- Same argument applies to a_1!a_2!...a_(2r+1)! for any fixed r, with c depending on r.

[p. 12–13] **Fact 9.**
- Treat p-1 only; other expressions similar. π_ε(x)=# primes p<=x all of whose p-1 prime factors <=x^ε.
- A_ε(n)=prod_(p^α||n, p<=x^ε)p^α.
- prod_(p<=x) A_ε(p-1) <= prod_(q<=x^ε) q^(α_q+α_(q^2)+...), α_(q^r)=# primes p<=x with p≡1 (mod q^r).
- [p. 13] α_(q^r)<cx/(q^r log x) for q^r<=x^(1/2) <= Brun–Titchmarsh [6]; α_(q^r)<=x/q^r for q^r<x.
- (27) prod_(p<=x) A_ε(p-1) < (prod_(q<=x^ε)q^(1/q))^(cx/log x) prod_(q<=x^ε, q^r>=x^(1/2)) q^(x/q^r).
- prod_(q<=x^ε) q^(1/q)=exp(sum_(q<=x^ε)(log q)/q)<x^(c_1 ε).
- prod_(q<=x^ε,q^r>=x^(1/2)) q^(x/q^r)<x^(x sum' 1/q^r)<x^(x^(1/2+ε)), where sum' over q<=x^ε, q^r>=x^(1/2), and sum' 1/q^r<=x^(ε-1/2) (as printed).
- Thus prod_(p<=x)A_ε(p-1)<(x^(c_1 ε))^(cx/log x) x^(x^(1/2+ε))<exp(c_2 ε x).
- (28) π_ε(x)<c_3 ε x/log x <= for counted p, A_ε(p-1)=p-1.
- Similar inequalities for 13p±1,12p±1,...,p±1; PNT and union of finitely many exceptions => Fact 9 in footnote sense.

[p. 14] **Fact 10.**
- I_2 already contains aq by (24), Fact 8. If at least two multiples of q in I_2, then |I_2|>q => prod_(p∈I_2)p>c exp(q/2).
- Each prime in I_2 divides an element of I_1 <= (24).
- (13q)^|I_1|>c exp(q/2) => |I_1|>c_1 q/log q.
- By Huxley [4], I_1 then contains prime, impossible => exactly one multiple.

[p. 14] **Fact 11.**
- Suppose |I_1|=|I_2|=1, so I_1={13q}, I_2={aq}, a<13.
- (29) 13a a_5! = x^2 <= (24).
- Forces a_5<=16; check all cases gives impossibility (no check details in paper) => |I_1|+|I_2|>=3.

[p. 14–15] **Fact 12.**
- By Fact 9 and PNT enough to bound by <x^(1-δ) number of primes p<=x for which largest prime divisor p' of prod_(k=-m..m)(ap-13k-1) has (i) p'>x^ε and (ii) (p')^2 | prod_(k=-m..m)(ap-13k-1).
- Set I={ap-13k-1:-m<=k<=m}. For fixed p'>x^ε, (ii) implies (p')^2 divides term, say u(p')^2; let d=|ap-u(p')^2|.
- [p. 15] Ramachandra [5] modified for APs (Ramachandra communicated that his proof extends without essential change) gives
- (30) d<(p')^(1-η) for η=η(ε)>0.
- At most x/(p')^2 multiples of (p')^2 below x as counted in paper; for fixed p' at most 2d·x/(p')^2 < cx/(p')^(1+η) values of p satisfying (ii).
- Total satisfying (i),(ii) <= sum_(p'>x^ε) cx/(p')^(1+η) <= x sum_(m>x^ε)c/m^(1+η) < cx/x^(εη) < x^(1-δ) => Fact 12.
- Same conclusion for prod_(k=-m_1..m_2)(ap-13k-1) and prod_(k=-m_1..m_2, k!=0)(ap-k), latter m_1+m_2>=1.
- [note: count uses x rather than ax as upper bound on progression elements, and proof compresses why repeated largest prime must occur squared within single term. Claimed uniformity in interval endpoints and AP extension used as stated.]

[p. 15–16] **Fact 13.**
- Suppose p* divides at least two elements in I_1∪I_2; cases:
- (a) |I_1|=1, p*=p''. Then |I_2|>p*>q^ε, so Ramachandra [5] yields prime divisor of prod_(x∈I_2, x!=aq)x exceeding |I_2|^(1+δ)>(p*)^(1+δ), contrary to p* definition.
- (b) |I_1|>1, p*=p'. If p* divides two elements of same I_k, k=1 or 2, analogous contradiction; hence one term in each.
- [p. 16] Write u_1 p*=13(q-d_1)-1∈I_1, u_2 p*=aq±d_2∈I_2, d_2!=0.
- (31) p*(13u_2-au_1)=13ad_1±13d_2-a.
- [note: substituting preceding displayed expressions gives a sign discrepancy in constant term of (31); source equation retained. Source also does not spell out why a multiple in I_1 can always be chosen ≡-1 (mod 13).]
- If 13u_2-au_1=0 then 13|a, contradiction since a<13; hence
- (32) 13u_2-au_1!=0.
- (33) d_1+d_2>cp*, i.e. |I_1|+|I_2|>c_1 p* <= (31),(32).
- By Ramachandra [5] there is prime divisor of terms ≡-1 (mod 13) in some I_k exceeding |I_k|^(1+δ)>(c_2 p*)^(1+δ), impossible by p* definition. Thus Fact 13.

[p. 17] **Fact 14.**
- By Fact 7 no D_6 element divisible by 2,3,5,7,11. Remaining nonsquare composites <527 covered by Table 1 (Computations); squares already in F_2.
- 527=17·31 lacks representation with <=5 factors by direct lengthy computation; n* in D_6 since composite (Fact 1).
- [note: paper calls entries of Table 1 all remaining composites less than 527; squares not listed, but Fact 2 excludes them from D_6.]

[p. 18] **Miscellaneous unnumbered results.**
- A={a:a squarefree, abk!=y^2 for some y,b,k with a>b>k}. A⊆F_5 since a!(a-1)!b!(b-1)!k! is square for a∈A.
- Paper asserts a∈A => ta∈A since (ta)(tb)k! square if abk! square. [note: ta need not be squarefree; asserted closure conflicts with definition unless additional restriction imposed.]
- Authors assert sum_(a∈A)1/a<inf (proof not given) => density of nonmultiples of a's exists and is positive.
- For almost all n, eight nearly equal factorials with largest n! have square product: write n=n_1 n_2, a_1=n, a_2=a_1-1, a_3=(n_1-1)n_2, a_4=a_3-1, a_5=n_1(n_2-1), a_6=a_5-1, a_7=(n_1-1)(n_2-1), a_8=a_7-1.
- prod_(k=1..8) a_k!=y^2 by pairing successive factorials; a_8/a_1 essentially (1-1/n_1)(1-1/n_2); for almost all n can choose n_1>n^ε and n_2>n^ε (as stated).
- For any k, exists m(k) such that prod_(i=1..m)a_i!=y^k has infinitely many solutions for some m<=m(k); proof not supplied, left for later paper.

## Computations

[p. 14] Fact 11: finite check a<13, a_5<=16 of (29), no solutions; method/time not reported.

[p. 17] Table 1. Square products of <=5 distinct factorials for remaining nonsquare composites <527 after excluding prime divisors 2,3,5,7,11.

| n | Factorization | Square product of factorials |
|---|---|---|
| 221 | 13·17 | 221! 220! 18! 11! 7! |
| 247 | 13·19 | 247! 246! 187! 186! 20! |
| 299 | 13·23 | 299! 298! 27! 22! |
| 323 | 17·19 | 323! 322! 20! 14! 6! |
| 377 | 13·29 | 377! 376! 29! 23! 10! |
| 391 | 17·23 | 391! 389! 24! 21! 17! |
| 403 | 13·31 | 403! 402! 33! 30! 14! |
| 437 | 19·23 | 437! 436! 51! 49! 28! |
| 481 | 13·37 | 481! 479! 38! 33! 22! |
| 493 | 17·29 | 493! 491! 205! 202! 7! |

527=17·31: direct lengthy computation reportedly excludes all representations with <=5 factorials; algorithm, runtime and full enumeration not reported. No new computation is claimed in this digest.

## Remarks

[p. 1] For disjoint intervals A_1,...,A_n each of at least 3 integers, perhaps prod_(k=1..n)prod_(a_k∈A_k) a_k is a square in only finitely many cases (abstract specifies nonzero square).

[p. 5] Does (8) hold for all n? No asymptotic equivalent for m(n) is known to authors beyond (2). For fixed n, which B, |B|=n, minimizes |{m(A):A⊆B}|? Presumably B=[1,n]. Set b(n)=max{|B|:B⊆[1,n], all m(A) distinct for all A⊆B}; is b(n)/π(n)->inf?

[p. 6] Perhaps only finitely many D_3 elements outside two classes (10),(11).

[p. 9–10] An integer n is bad' if greatest prime factor P(n) occurs to exponent >1. Old result of one author: number of bad' n<x is x exp(-(1+o(1))(log x log log x)^(1/2)). Authors expect almost all bad' n have P(n)^2 || n.
- n bad'' if it occurs in some [a-k,a] such that all prime factors >k of prod_(i=0..k)(a-i) occur to exponent >1. Conjectured count B(x) for n<=x satisfies B(x)/sqrt(x)->c, more specifically asymptotic to count of powerful integers <=x (all prime factors of exponent >1).
- Both D_3 constructions have a_2>=a_1-2. Examples with a_2=a_1-3: 10!7!6!, 50!47!3!, 50!47!4! are squares. Are there others? Can a_1!a_2!a_3! be square for a_3<a_2<a_1-3?
- If a_1∈D_3 and a_1=2p for odd prime p, authors assert a_1=6 (6!5!3!=y^2) or 10 (10!7!6!=y^2); proof not given.
- Conjecture D_3(x)=(c+o(1))x^(1/2).
- Squarefree n of form a(a+1) relatively rare; conjecture almost all squarefree integers not in F_4.

[p. 17–18] Authors expect almost all products of two primes not in F_5.
- Two-variable sieve: omit n≡i (mod p^2) for some i with |i|<cp and p>p_k. For which k,c are infinitely many integers not omitted?
- For every k, do there exist k consecutive integers each with greatest prime factor occurring to exponent >1?
- Conjectured D_6(n)>cn.
- Analogues of all preceding questions for cubes and higher powers remain to be studied.

## Cites

[p. 19]
- [1] P. Erdős 1934: A theorem of Sylvester and Schur; Fact 3.
- [2] P. Erdős 1955: On consecutive integers; Fact 5.
- [3] P. Erdős and J. L. Selfridge 1975: The product of consecutive integers is never a power; Fact 2.
- [4] M. N. Huxley 1972: On the difference between consecutive primes; short-interval prime bounds in Theorem 2, Facts 8 and 10.
- [5] K. Ramachandra 1970: A note on numbers with a large prime factor; theorem on largest prime divisors of consecutive products in Theorem 2, extensions to APs in Theorem 3 and Facts 12–13, unproved F_4 assertion.
- [6] E. C. Titchmarsh 1930: A divisor problem; Brun–Titchmarsh estimate in Fact 9.
