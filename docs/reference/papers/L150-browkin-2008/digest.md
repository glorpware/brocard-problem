L150 | pp 1-9 of 9 | done

# A weak effective abc-conjecture

## Results

[p. 2] **Weak effective abc-conjecture abc(r).** Let r >= 1.5 be a fixed real number. All triples (a,b,c) satisfying L(a,b,c)>r are in the table in Computations. In particular for r>=r_0=log(23^5)/log(2*3*109*23)≈1.629912, no such triple exists.

[p. 3] **Proposition 3.1.** Let (x,y,n,q) solve (3.1), distinct from (3.2), and let p be an odd prime divisor of n. Then:
- (i) q!=2, 4 ∤ n;
- (ii) p=q ∈ {17,19,23} or p>=29;
- (iii) if q=3, then p>=101.

[p. 3] **Theorem 3.1.** Assuming abc(r) with r=145/63≈2.3, the three solutions (3.2) are all solutions of
(3.1) (x^n-1)/(x-1)=y^q, where x>1, y>1, n>2, q>=2.
(3.2) (3^5-1)/(3-1)=11^2, (7^4-1)/(7-1)=20^2, (18^3-1)/(18-1)=7^3.

[p. 4] **Theorem 4.1.** Assuming abc(r) with r=35/12≈2.91, (4.2) is the only solution of
(4.1) x^n-y^m=1, where min(x,y,m,n)>=2.
(4.2) 3^2-2^3=1.

[p. 5] **Theorem 5.1.** Assuming abc(n/3), where n>=5, there are no solutions of
(5.1) x^n+y^n=z^n, where x,y,z ∈ N, n>=3.

[p. 5] **Theorem 6.1.** Assuming abc(r) with r=1.8, there is no solution with n>7 of
(6.1) 1+n!=m^2.
The solutions (m,n)=(5,4),(11,5),(71,7) satisfy (6.1); [1] excluded any other solution with n<=10^9.

[p. 6] **Theorem 7.1.** Assuming abc(r) with r=1.75, for every g ∈ Q, g>1, there are infinitely many primes that are not Wieferich primes to base g.

[p. 7] **Lemma 7.1 (cf. [19, Lemma 3]).** If a prime p satisfies p ∤ rs(r-s) and p | U_q, then g^(p-1) ≢ 1 (mod p^2), i.e. p is not a Wieferich prime to base g=r/s. Here r>s>0 are coprime integers, q is prime and U_q is defined by (7.1).

## Notation

[p. 1–2] (a,b,c) is a triple of relatively prime positive integers with a+b=c; rad(m)=prod_(p|m) p for m ∈ N, over distinct primes.
(2.a) L=L(a,b,c)=log c/log rad(abc).
(2.b) Ordinary abc-conjecture: limsup_(a,b,c) L(a,b,c)=1 over these triples.
There are infinitely many triples with L>1; the maximal value known to the author is Reyssat's
(2.c) r_0=log(23^5)/log(2*3*109*23)≈1.629912, at (2,3^10*109,23^5).
The parameter r of abc(r) is real, r>=1.5. Section 7 also uses r as the numerator of the rational base.

[p. 5–6] ϑ(n)=sum_(p<=n) log p, sum over primes.

[p. 6–7] For rational g>1, a prime p is Wieferich to base g iff g^(p-1) ≡ 1 (mod p^2). Write g=r/s, r>s>0, gcd(r,s)=1, and q prime.
(7.1) (r^q-s^q)/(r-s)=U_q V_q,
where gcd(U_q,V_q)=1, U_q squarefree and V_q powerfull: t prime, t | V_q => t^2 | V_q.

## Proofs

[p. 2] **§2. Weak effective abc-conjecture.**
- By (2.c) and the table, no listed triple has L>r_0; thus abc(r) for r>=r_0 implies L<=r for every admissible triple.
- A new triple with L>1.5 not in the table disproves abc(1.5). To disprove abc(r_0) requires L>r_0.
- Conjecture 2 of [5] was disproved by Dokchitser's new example no. 11 with L>1.5.

[p. 3] **Proposition 3.1.**
- (i)–(iii) are consequences of [7, Theorems 1 and 14]; no independent proof supplied in this paper.

[p. 3–4] **Theorem 3.1.**
- Assume a solution of (3.1) distinct from (3.2). Rewrite:
(3.3) 1+(x-1)y^q=x^n.
- (a,b,c)=(1,(x-1)y^q,x^n) is an admissible abc triple.
- (3.a) y^q>x^(n-1) => y>x^((n-1)/q) <= (3.1), geometric sum.
- (3.b) (x-1)y^q<x^n <= (3.3).
- (3.c) x(x-1)y<x^(n+1)/y^(q-1)<x^((n+1)-(q-1)(n-1)/q)=x^((2q+n-1)/q)<x^((2q+n)/q) <= (3.a),(3.b).
- (3.d) rad(abc)=rad((x-1)yx)<=x(x-1)y<x^((2q+n)/q) <= (3.c).
- (3.e) L=log c/log rad(abc)>n log x/(((2q+n)/q)*log x)=qn/(2q+n)=(2/n+1/q)^(-1).
- For q=3, n>=p>=101 <= Proposition 3.1(iii); hence L>(2/101+1/3)^(-1)=303/107≈2.83.
- [p. 4] For q>3, the paper takes q>=5; Proposition 3.1(ii) gives p=q ∈ {17,19,23} or p>=29.
- Case p=q ∈ {17,19,23}: L>(2/17+1/17)^(-1)=17/3≈5.67 <= (3.e).
- Case p>=29: L>(1/5+2/29)^(-1)=145/63≈2.3 <= (3.e), q>=5, n>=p.
- All cases contradict abc(145/63), since 145/63>r_0.
- [note: the passage from q>3 to q>=5 uses the exclusion of the square-exponent case (or reduction to prime exponent); the paper does not spell out this reduction. An odd prime divisor p of n exists since n>2 and 4 ∤ n.]

[p. 4] **Theorem 4.1.**
- For any solution of (4.1) distinct from (4.2), min(m,n)>=5 <= results of Chao Ko and Nagell, [16, A6.2 and A7.3].
- Assume such a solution; the paper takes m,n distinct primes. Then (a,b,c)=(1,y^m,x^n) is admissible.
- y^m<1+y^m=x^n => y<x^(n/m).
- (4.a) rad(abc)=rad(xy)<=xy<x^(1+n/m).
- (4.b) L(a,b,c)>n log x/((1+n/m) log x)=mn/(m+n)=(1/m+1/n)^(-1)>=(1/5+1/7)^(-1)=35/12≈2.91 <= (4.a), distinct primes >=5.
- Contradicts abc(35/12), since 35/12>r_0.
- [note: the reduction to distinct prime exponents is stated without details.]

[p. 5] **Theorem 5.1.**
- The cases n=3,4 have no solutions [17].
- Suppose a solution of (5.1) with x,y,z relatively prime positive integers. Then (a,b,c)=(x^n,y^n,z^n) is admissible.
- (5.a) rad(abc)=rad(xyz)<=xyz<z^3 <= x,y<z.
- (5.b) L(a,b,c)=log c/log rad(abc)>n log z/(3 log z)=n/3.
- n/3>r_0 for n>=5 => contradiction to abc(n/3).

[p. 5–6] **Theorem 6.1.**
- Assume (m,n) solves (6.1), n>7. By [1], no such solution exists for n<=10^9; only n>10^9 remains.
- (a,b,c)=(1,n!,m^2) is admissible.
- (6.a) rad(abc)=rad(m*n!)<=m prod_(p<=n) p<sqrt(2n!) prod_(p<=n) p=sqrt(2n!)*exp(ϑ(n)) <= m^2=1+n!, n>7.
- [p. 6] (6.b) L(a,b,c)>log(n!)/((1/2)log(2n!)+ϑ(n))=2/(log 2/log(n!)+1+2ϑ(n)/log(n!)) <= (6.a), log c>log(n!).
- (6.c) ϑ(n)<1.01624 n <= [18].
- (6.d) log(n!)>log(sqrt(2πn)*(n/e)^n)>n(log n-1) <= Stirling.
- For n>10^9:
- (6.e) log 2/log(n!)<log 2/(n(log n-1))<log 2/(10^9*(log(10^9)-1))<0.36*10^(-10) <= (6.d).
- (6.f) 2ϑ(n)/log(n!)<2*1.01624*n/(n(log n-1))<2*1.01624/(log(10^9)-1)<0.10305 <= (6.c),(6.d).
- (6.g) L(a,b,c)>2/(0.36*10^(-10)+1+0.10305)>2/1.10306>1.8 <= (6.b),(6.e),(6.f).
- Contradiction to abc(1.8), since 1.8>r_0. Together with [1] this excludes all n>7.

[p. 6] **§7. Wieferich primes: prior results.**
- [20] If p is an odd prime and 2^(p-1) ≢ 1 (mod p^2), then x^p+y^p=z^p has no solutions with p ∤ xyz.
- At publication only two Wieferich primes to base 2 were known, p=1093,3511 [17, p. 361].
- [19] Under ordinary abc, every base g has infinitely many non-Wieferich primes; their number below X is at least c_g log X, c_g>0 depending on g.

[p. 7] **Lemma 7.1.**
- p | U_q, U_q squarefree => p^2 ∤ U_q. Together with gcd(U_q,V_q)=1 and p ∤ rs(r-s), (7.1) gives
- (7.a) g^q-1=((r-s)/s^q)*U_q V_q, hence p | g^q-1 and p^2 ∤ g^q-1.
- Thus g^q=1+up with p ∤ u (congruences with denominators prime to p).
- (7.b) (g^q)^(p-1)=(1+up)^(p-1) ≡ 1+(p-1)up ≡ 1-up ≢ 1 (mod p^2) <= binomial expansion.
- Hence g^(p-1) ≢ 1 (mod p^2), since otherwise its qth power would be 1 modulo p^2.

[p. 7–8] **Theorem 7.1.**
- With notation (7.1), (a,b,c)=((r-s)U_q V_q,s^q,r^q) is admissible since gcd(r,s)=1.
- (7.c) rad(abc)=rad(rs(r-s)U_q V_q)<=rs(r-s)U_q sqrt(V_q)=rs(r^q-s^q)/sqrt(V_q)<r^(q+2)/sqrt(V_q) <= V_q powerfull, (7.1), r>s.
- (7.d) L=log c/log rad(abc)>q log r/((q+2)log r-(1/2)log V_q) <= (7.c).
- Case V_q>r^(8q/9): log V_q>(8q/9)log r, so
- (7.e) L>q/((q+2)-4q/9)=9q/(5q+18)>1.75 for q>126 <= (7.d).
- Contradicts abc(1.75) for q>126 (assume this from the start, 1.75>r_0).
- [p. 8] Remaining case V_q<=r^(8q/9):
- (7.f) U_q=((r^q-s^q)/(r-s))*(1/V_q)>=r^(q-1)/r^(8q/9)=r^(q/9-1) <= (7.1), geometric sum.
- Hence U_q unbounded as q->inf.
- Given any fixed set of primes q_1,...,q_k, choose a prime q satisfying
- (7.g) r^(q/9-1)>rs(r-s)*q_1*...*q_k.
- U_q>q_1*...*q_k; since U_q squarefree there is a prime factor p of U_q with p ∤ rs(r-s)q_1*...*q_k <= (7.f),(7.g).
- p!=q_j (j=1,...,k); p non-Wieferich to base g=r/s <= Lemma 7.1.
- Arbitrary finite excluded set => infinitely many such primes.
- [note: the printed final inference quotes U_q>q_1*...*q_k; the stronger bound against rs(r-s)*q_1*...*q_k used to exclude the additional prime factors follows from the immediately preceding inequalities (7.f),(7.g).]

## Computations

[p. 2] Kanapka [10] enumerated all triples with L>1.2 and c<2^30, extending to c<2^36. Dokchitser [9] found new triples with L>1.4 and c>2^36, including one with L>1.5. No runtimes reported.

[p. 2] Table of all triples with L(a,b,c)>1.5 known to the author in April 2007; this exact table is part of the abc(r) hypothesis. All constants as printed.

| No. | a | b | c | log_10 c | L(a,b,c) |
| --- | --- | --- | --- | ---: | ---: |
| 1 | 2 | 3^10*109 | 23^5 | 6.8 | 1.629912 |
| 2 | 11^2 | 3^2*5^6*7^3 | 2^21*23 | 7.7 | 1.625991 |
| 3 | 19*1307 | 7*29^2*31^8 | 2^8*3^22*5^4 | 15.7 | 1.623490 |
| 4 | 283 | 5^11*13^2 | 2^8*3^8*17^3 | 9.9 | 1.580756 |
| 5 | 1 | 2*3^7 | 5^4*7 | 3.6 | 1.567887 |
| 6 | 7^3 | 3^10 | 2^11*29 | 4.8 | 1.547075 |
| 7 | 7^2*41^2*311^3 | 11^16*13^2*79 | 2*3^3*5^23*953 | 20.8 | 1.544434 |
| 8 | 5^3 | 2^9*3^17*13^2 | 11^5*17*31^3*137 | 13.0 | 1.536714 |
| 9 | 13*19^6 | 2^30*5 | 3^13*11^2*31 | 9.8 | 1.526999 |
| 10 | 3^18*23*2269 | 17^3*29*31^8 | 2^10*5^2*7^15 | 17.1 | 1.522160 |
| 11 | 13^10*37^2 | 3^7*19^5*71^4*233 | 2^26*5^12*1873 | 19.5 | 1.509433 |
| 12 | 239 | 5^8*17^3 | 2^10*37^4 | 9.3 | 1.502839 |

[p. 5] [1] excluded additional solutions of (6.1) through n<=10^9. No method details or time reported in this paper; this finite verification is used as the base range of Theorem 6.1.

[p. 8] Effective procedure implicit in Theorem 7.1 under abc(1.75): for a given finite list q_1,...,q_k, choose prime q>126 satisfying (7.g); factor (r^q-s^q)/(r-s), obtain U_q from the factors of exponent 1 and choose p | U_q with p ∤ rs(r-s)q_1*...*q_k; append p to the excluded list and iterate. No timings or computed sequence reported.

## Remarks

[p. 2] The conjecture abc(1.5) can be falsified by any new unlisted triple with L>1.5; for abc(r_0) a triple exceeding Reyssat's value is necessary.

[p. 4] **Remark.** Mihăilescu [11] proved unconditionally that (4.2) is the only solution of (4.1).

[p. 5] **Remark.** Wiles [21] proved unconditionally that (5.1) has no solution.

[p. 6] **Remark.** The proof methods of Theorem 6.1 can be applied to an analogous result for n!+A=m^2, considered in [8] and [1]. No specific r or threshold for A supplied.

[p. 7] **Remark.** The constant r=1.75 was chosen for simplicity; the paper says it can be replaced by any number less than 2. [note: abc(r) as defined on p. 2 has domain r>=1.5; the fixed bound (7.e) tends to 9/5, and the general parameter adjustment is not given explicitly.]

[p. 8] **Remark.** Theorem 7.1 provides an effective algorithm to determine infinitely many non-Wieferich primes to base g under abc(1.75).

## Cites

[p. 8–9]
- [1] B. C. Berndt, W. F. Galway 2000: exclusion of further Brown numbers for n<=10^9, used in Theorem 6.1; also generalized equation.
- [5] J. Browkin 1999: earlier effective abc, Conjecture 2 falsified by table row 11.
- [7] Y. Bugeaud, M. Mignotte 2002: Theorems 1 and 14, source of Proposition 3.1.
- [8] A. Dąbrowski 1996: n!+A=m^2, extension suggested in remark to Theorem 6.1.
- [9] T. Dokchitser 2004: new abc triples including row 11.
- [10] J. Kanapka, private communication: enumeration for L>1.2 and c<2^30, extended to c<2^36.
- [11] P. Mihăilescu 2004: unconditional Catalan theorem.
- [16] P. Ribenboim 1994: A6.2 and A7.3, Chao Ko and Nagell results giving min(m,n)>=5 outside (4.2).
- [17] P. Ribenboim 1999: Fermat cases n=3,4; p. 361, Wieferich primes to base 2.
- [18] J. B. Rosser, L. Schoenfeld 1962: ϑ(n)<1.01624 n in (6.c).
- [19] J. H. Silverman 1988: non-Wieferich primes under ordinary abc, lower bound c_g log X, Lemma 3 and ideas used in Lemma 7.1 and Theorem 7.1.
- [20] A. Wieferich 1909: criterion for absence of Fermat solutions with p ∤ xyz.
- [21] A. Wiles 1995: unconditional Fermat theorem.
