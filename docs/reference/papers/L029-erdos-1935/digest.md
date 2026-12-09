L029 | pp 1-19 of 19 | done

# Über die Primzahlen gewisser arithmetischer Reihen

## Results

[p. 8] **Satz 1 (Theorem 1).** As ξ -> inf, prod_(p<=ξ, p≡a) p <= α(d)^(ξ/(d-1)+o(ξ)).

[p. 9] **Satz 2.** If σ < 1, as ξ -> inf, prod_(p<=ξ, p≡a) p >= α(d)^((1-σ)ξ/d+o(ξ)).

[p. 10] **Satz 3.** If σ < 1 and λ > d/((d-1)(1-σ)), then for all sufficiently large ξ there is at least one prime p ≡ a with ξ < p <= λξ.

[p. 10] **Satz 4.** If σ < (d-2)/(2(d-1)) = 1/2 - 1/(2(d-1)), then for all sufficiently large ξ there is at least one prime of the form a+kd with ξ < p <= 2ξ.

[p. 10] **Satz 5.** If σ < 1/2 - d/((d-1)(2d+1)) = (2d^2-3d-1)/(2(d-1)(2d+1)), then for all sufficiently large ξ there is at least one prime of the form a+kd with ξ < p <= 2ξ.

[p. 12] **Satz 6.** If for some l = 1,2,...,h, p_l | 1+2d and σ < 1/2 - 1/(p_l(d-1)), then for all sufficiently large ξ there is at least one prime p ≡ a with ξ < p <= 2ξ.

[p. 13] **Satz 7.** For ξ >= 1,

(12) prod_(p<=ξ, p≡a) p <= dξ α(d)^(ξ/(d-1)).

[p. 17] **Satz 8.** For ξ >= 2000, (ξ,2ξ] contains a prime of each form 6k+1 and 6k+5.

[p. 19] **Satz 9.** For ξ >= 6000, (ξ,2ξ] contains a prime of each form 4k+1 and 4k+3.

[p. 19] §15 (unnumbered results). Exact lower bounds for ξ such that (ξ,2ξ] always contains a prime of the indicated form: 3.5 for 6k+1; 5.5 for 6k+5; 6.5 for 4k+1; 3.5 for 4k+3. Consequently, 1!, 2! and 6! are the only factorials expressible as a sum of two squares.

## Notation

[p. 2] Latin letters denote positive integers, p (with any index) a prime, Greek letters positive real numbers; exception: k may be 0 in Hilfssatz 3. Always a < d, d >= 2, gcd(a,d)=1; congruences without modulus are mod d. Floor and ceiling are floor(x) and ceil(x). [note: The paper's prime progressions include a itself when prime, and the proof uses k=0 in other places as well; σ(2)=0.]

(1) P_n(a,d) = (prod_(p|d) p^floor(n/(p-1))) (prod_(k=1..n) (a+kd))/n!.

[p. 3] U_p(n), V_p(n): exact p-exponents of numerator and denominator of (1). W_p(n)=U_p(n)-V_p(n). t_(p^r)(n): number of solutions k of (3) in 1<=k<=n.

(4) P'_n(a,d) = (prod_(p|d) p^floor((n-1)/(p-1))) (prod_(k=1..n) (a+(k-1)d))/n!.

α = α(d) = d prod_(p|d) p^(1/(p-1)).

[p. 5] p_1,...,p_h are all primes < d coprime to d; p_l q_l ≡ a, q_l < d (l=1,...,h).

[p. 6] (4.a) Π_n(a,d) = P_n(a,d)/prod_(l=1..h) P_floor(n/p_l)(q_l,d).

σ = σ(d) = sum_(p<d,p∤d) 1/p = 1/p_1+...+1/p_h.

[p. 7] A rational number is divisible by m if its reduced numerator is divisible by m, exactly by m^r if divisible by m^r but not m^(r+1). If integers A,B are exactly divisible by m^r,m^s, the paper states that A/B is exactly divisible by m^(r-s) if r>s, and is not divisible by m otherwise. [note: For composite m this rule need not hold; only prime exponents are needed here.] If r_p is the exponent of p in the reduced numerator of positive A/B, then A/B <= prod_p p^r_p, the latter being that numerator.

[p. 8] π(ξ;a,d): number of primes p ≡ a, p<=ξ. π(ξ): number of primes <=ξ.

[p. 10] Φ_n(a,d) = Π_(2n)(a,d)/P_n(a,d).

[p. 14] δ = δ(d) = α(d)/d = prod_(p|d) p^(1/(p-1)).

## Proofs

### I. Hilfssätze (Auxiliary lemmas)

[p. 2] **§1. Integrality of P_n(a,d) and P'_n(a,d).**

- P_n(a,d) integral <= U_p(n)>=V_p(n) for every p.

(2) V_p(n)=floor(n/p)+floor(n/p^2)+... <= n/p+n/p^2+...=n/(p-1).

- p|d: V_p(n)<=floor(n/(p-1))=U_p(n) <= (2), gcd(a,d)=1.
- p∤d: one residue class of solutions k modulo p^r to

(3) a+kd ≡ 0 (mod p^r).

- t_(p^r)(n)>=floor(n/p^r) <= 1<=k<=n contains floor(n/p^r) complete residue systems.
- U_p(n)>=floor(n/p)+floor(n/p^2)+...=V_p(n) <= sum of counts.
- [p. 3] P'_n(a,d) integral: (2) is strict because some zero floor terms become positive. Thus (p-1)V_p(n)<n, (p-1)V_p(n)<=n-1, V_p(n)<=floor((n-1)/(p-1)), handling p|d.
- p∤d: same count for 0<=k<=n-1 as for 1<=k<=n.

[p. 3] **§2. Hilfssatz 1 (Lemma 1).** P_n(a,d)=α^(n+o(n)), with α=α(d)=d prod_(p|d) p^(1/(p-1)).

- n/(p-1)-(p-2)/(p-1)<=floor(n/(p-1))<=n/(p-1); kd<=a+kd<=(k+1)d.

[p. 4]

(5) (prod_(p|d) p^(-(p-2)/(p-1))) α^n <= P_n(a,d) <= (n+1)α^n.

- Both bounds have form α^(n+o(n)) <= (1), (5).

[p. 4] **§3. Hilfssatz 2.** Let p^W_p(n) be the highest power of p dividing P_n(a,d). Then p^W_p(n)<=(n+1)d.

- p∤d: W_p(n)=sum_(r>=1)(t_(p^r)(n)-floor(n/p^r)) <= (2), (3).
- Choose r_0 with p^r_0<=a+nd<p^(r_0+1); floor(n/p^r)=t_(p^r)(n)=0 for r>r_0; t_(p^r)(n)<=floor(n/p^r)+1 (at most one extra solution in incomplete residue system).
- W_p(n)<=r_0 for p∤d.
- p|d: W_p(n)=floor(n/(p-1))-V_p(n)<=sum_(r=1..r_0)(n/p^r-floor(n/p^r))+n/p^(r_0+1)+n/p^(r_0+2)+... <= r_0+(n/p^r_0)/(p-1)<r_0+(n/(a+nd))p/(p-1)<=r_0+2/d<=r_0+1.
- W_p(n)<=r_0 (integer); p^W_p(n)<=p^r_0<=a+nd<=(n+1)d.
- In particular p>sqrt((n+1)d) implies W_p(n)=0 or 1.

[p. 4] **Hilfssatz 3.** Let n>=d, p>sqrt((n+1)d), pb≡a, b<d. If p belongs to

(6) (a+nd)/(b+kd)<p<=n/k,

then p∤P_n(a,d). If p belongs to

(7) n/(k+1)<p<(a+(n+1)d)/(b+kd),

then p | P_n(a,d), but p^2 ∤ P_n(a,d).

- [p. 5] Preliminary remarks: k=0 allowed, with (6) read p>(a+nd)/b. (6) may not exist, i.e. (a+nd)/(b+kd)>n/k; (7) exists because

(8) n/(k+1)=nd/(d+kd)<(a+nd)/(b+kd)<(a+(n+1)d)/(b+kd).

- If both intervals exist, they overlap (8); in their indicated common part

(9) (a+nd)/(b+kd)<p<(a+(n+1)d)/(b+kd)

- No integer p with pb≡a satisfies (9) <= a+nd<p(b+kd)<a+(n+1)d contradicts p(b+kd)≡pb≡a. [note: (9) is stated as the common part; (6) also imposes p<=n/k.]
- p^2>(n+1)d>n, hence floor(n/p^2)=floor(n/p^3)=...=t_(p^2)(n)=t_(p^3)(n)=...=0; p>sqrt(nd)>=d so gcd(p,d)=1; W_p(n)=t_p(n)-floor(n/p).
- Case (6): k<=n/p, k<=floor(n/p). Any solution a+xd=py has pb≡py≡a, hence y≡b. Since p(b+kd)>a+nd, y<b+kd, hence t_p(n)<=k; W_p(n)=0 (integrality).
- Case (7): n/p<k+1, floor(n/p)<=k. p(b+kd)<a+(n+1)d and p(b+kd)≡a imply p(b+kd)<=a+nd; pb>=p>d>a, pb≡a imply pb>=a+d.
- All pb,p(b+d),...,p(b+kd) are a+xd with 1<=x<=n and divisible by p; t_p(n)>=k+1; W_p(n)=1 <= W_p(n)<=1 (Hilfssatz 2).

[p. 5] **§4. Hilfssatz 4.** [p. 6] Π_n(a,d)=α^((1-σ)n+o(n)), where σ=σ(d)=sum_(p<d,p∤d) 1/p=1/p_1+...+1/p_h.

- Π_n(a,d)=α^(n-floor(n/p_1)-...-floor(n/p_h)+o(n))=α^(n-n/p_1-...-n/p_h+o(n))=α^((1-σ)n+o(n)) <= (4.a), Hilfssatz 1.
- σ<1 implies Π_n grows without bound with n; this is the case accessible by the method (table in Computations).

[p. 6] **§5. Hilfssatz 5.** If n>d^2, no prime p>sqrt((n+1)d) with p not ≡ a divides Π_n(a,d).

- [p. 7] Rational divisibility as defined above. Let p>sqrt((n+1)d), p not ≡ a, n>d^2. Then p>d, gcd(p,d)=1, and pb≡a has a solution b<d with b!=1 and gcd(b,d)=1.
- b=p_l c for some l=1,...,h, c<d; p_l q_l≡a≡pb≡p p_l c, hence p_l c≡q_l (as printed). [note: the displayed cancellation should concern p c rather than p_l c; the subsequent application uses c as the inverse-residue multiplier for p.]
- Choose k with n/((k+1)p_l)<p<=n/(kp_l) (k=0 interpreted as unbounded upper limit); p>floor(n/p_l)/(k+1).
- Case p<(q_l+(floor(n/p_l)+1)d)/(c+kd): d<=n/d<n/p_l, floor(n/p_l)>=d, p>sqrt((floor(n/p_l)+1)d). Hilfssatz 3, (7), gives p | P_floor(n/p_l)(q_l,d); p^2∤P_n(a,d) by Hilfssatz 2. Thus p∤Π_n.
- Case p>=(q_l+(floor(n/p_l)+1)d)/(c+kd)>(q_l+(n/p_l)d)/(c+kd)=(p_l q_l+nd)/(c p_l+k p_l d): p_l q_l>=a and c p_l=b give (a+nd)/(b+kp_l d)<p<n/(kp_l) (printed strict upper bound). Hence p∤P_n(a,d) by Hilfssatz 3, (6), and p∤Π_n. [note: the initial choice of k gives <= at the upper endpoint, which suffices for (6).]

### II. Sätze über die Primzahlen gewisser arithmetischer Reihen

[p. 7] **§6. Satz 1.** [p. 8]

- Choose n with a+nd<=ξ<a+(n+1)d.
- P_n(a,d) divisible by all p≡a with n<p<a+(n+1)d <= Hilfssatz 3, (7) with b=1,k=0 for large n.
- n<=(ξ-a)/d<ξ/d, hence primes p≡a with ξ/d<p<=ξ included in this set.
- (6.a) prod_(ξ/d<p<=ξ,p≡a) p <= P_n(a,d)=α^(n+o(n))<=α^(ξ/d+o(ξ)) <= Hilfssatz 1.
- For ε>0 and ξ>=ξ_0(ε), prod_(ξ/d<p<=ξ,p≡a) p<=α^((ξ/d)(1+ε)).
- Choose r with ξ/d^(r+1)<ξ_0(ε)<=ξ/d^r. For j=1,...,r, prod_(ξ/d^(j+1)<p<=ξ/d^j,p≡a) p<=α^((ξ/d^(j+1))(1+ε)).
- Multiply: prod_(p<=ξ,p≡a) p <= prod_(p<=ξ_0(ε),p≡a) p * α^((ξ/d+ξ/d^2+...+ξ/d^(r+1))(1+ε)) <= prod_(p<=ξ_0(ε),p≡a) p * α^((ξ/(d-1))(1+ε)).
- For ξ>=ξ_1(ε), latter < α^((ξ/(d-1))(1+2ε)); Satz 1 follows.

- Counting consequence (as printed): (ξ/log^2 ξ)^(π(ξ;a,d)-ξ/log^2 ξ) <= (ξ/log^2 ξ)^(π(ξ;a,d)-π(ξ/log^2 ξ;a,d)) <= prod_(ξ/log^2 ξ<=p<=ξ,p≡a) p <= prod_(p<=ξ,p≡a) p <= α^(ξ/d+o(ξ)).
- [p. 9] π(ξ;a,d)<=ξ/log^2 ξ+((ξ/d)log α+o(ξ))/(log ξ-2loglog ξ)=(log α/d)(ξ/log ξ)+o(ξ/log ξ); hence for β>log α/d and sufficiently large ξ,

(10) π(ξ;a,d)<=β ξ/log ξ.

[note: The last bound of the counting chain and the coefficient in (10) use d, not d-1 as in Satz 1. The proof given for Satz 1 does not establish that stronger bound.]

[p. 9] **§7. Satz 2.**

- Preliminary remark: Dirichlet's theorem in the special case gcd(a,d)=1, σ(d)<1 follows from Satz 2 (infinitely many primes a+kd). By the table on PDF p. 6, this handles all progressions of difference <29: use 2d instead of d for d=7,11,13,25,27, and 6d for d=17,19,23.
- For n>d^2, Π_n(a,d)<=prod_(p<=sqrt((n+1)d)) ((n+1)d) * prod_(sqrt((n+1)d)<=p<=a+nd,p≡a) p <= ((n+1)d)^sqrt((n+1)d) prod_(p<=a+nd,p≡a) p = α^o(n) prod_(p<=a+nd,p≡a) p <= Hilfssätze 2,5 and rational divisibility.
- Thus prod_(p<=a+nd,p≡a) p>=α^((1-σ)n+o(n)) <= Hilfssatz 4.
- Choose n with a+nd<=ξ<a+(n+1)d; σ<1 yields prod_(p<=ξ,p≡a) p>=α^((1-σ)((ξ-a)/d-1)+o(ξ))=α^((1-σ)ξ/d+o(ξ)).
- ξ^π(ξ;a,d)>prod_(p<=ξ,p≡a) p>=α^((1-σ)ξ/d+o(ξ)) for large ξ.
- [p. 10] π(ξ;a,d)>=((1-σ)/d)log α * ξ/log ξ+o(ξ) (printed); for γ<((1-σ)/d)log α and sufficiently large ξ, π(ξ;a,d)>=γ ξ/log ξ. [note: the logarithmic division gives error o(ξ/log ξ); the weaker printed o(ξ) alone would not imply the latter conclusion.]

[p. 10] **§8. Satz 3.**

- For sufficiently large ξ, prod_(p<=ξ,p≡a) p<=α^(ξ/(d-1)+o(ξ))<α^((1-σ)λξ/d+o(ξ))<=prod_(p<=λξ,p≡a) p <= Sätze 1,2 and λ>d/((d-1)(1-σ)).
- Strict increase gives a prime p≡a in (ξ,λξ].

[p. 10] **Satz 4.**

- σ<(d-2)/(2(d-1))<1/2<1 => d/((d-1)(1-σ))<2; choose λ=2 in Satz 3.
- d=6: σ=1/5<2/5=(d-2)/(2(d-1)); d=12: σ=0.433766<5/11=0.454545 (printed decimal approximation). Hence for sufficiently large ξ, (ξ,2ξ] contains primes of each form 6k+1,6k+5,12k+1,12k+5,12k+7,12k+11, and so of forms 4k+1,4k+3.
- For d=6 Satz 3 strengthens to ξ<p<λξ for each form 6k+1,6k+5, for λ>1.5 and sufficiently large ξ (use a slightly smaller λ in Satz 3).

[p. 10] **§9. Satz 5.**

- [p. 11] From definition of Φ_n, Hilfssätze 1,4, as n -> inf,

(11) Φ_n(a,d)=α^((1-2σ)n+o(n)).

- n>d^2: p>sqrt((2n+1)d), p not ≡ a => p∤Φ_n <= Hilfssatz 5.
- p≡a, n<p<a+(n+1)d, p>sqrt((2n+1)d)>sqrt((n+1)d) => p | P_n(a,d) by (7), hence p∤Φ_n (Hilfssatz 2).
- p≡a, (a+2nd)/(1+2d)<p<=n, p>sqrt((2n+1)d) => p∤Π_(2n)(a,d) by (6) with b=1,k=2.
- Consequently Φ_n(a,d) <= prod_(p<=sqrt((2n+1)d)) ((2n+1)d) * prod_(sqrt((2n+1)d)<p<=(a+2nd)/(1+2d),p≡a) p * prod_(a+(n+1)d<=p<=a+2nd,p≡a) p <= Hilfssatz 2 and exclusions.
- This is <= ((2n+1)d)^sqrt((2n+1)d) prod_(p<=(a+2nd)/(1+2d),p≡a) p * prod_(a+(n+1)d<=p<=a+2nd,p≡a) p <= α^((a+2nd)/((1+2d)(d-1))+o(n)) prod_(a+(n+1)d<=p<=a+2nd,p≡a) p = α^(2dn/((d-1)(2d+1))+o(n)) prod_(a+(n+1)d<=p<=a+2nd,p≡a) p <= Satz 1.
- From (11), prod_(a+(n+1)d<=p<=a+2nd,p≡a) p>=α^((1-2σ-2d/((d-1)(2d+1)))n+o(n)).
- Positive coefficient by hypothesis => product nonempty for sufficiently large n; hence prime p≡a with a+(n+1)d<=p<=a+2nd.
- Choose a+nd<=ξ<a+(n+1)d; then ξ<p<=a+2nd<=2a+2nd<=2ξ.
- d=2: 1/2-2/5=1/10>0=σ; d=4: 1/2-4/27=19/54>1/3=σ. Both cases settled directly.
- [p. 12] d=10: 1/2-10/189=169/378<10/21=σ, not settled by Satz 5.

[p. 12] **§10. Satz 6.**

- If 1+2d composite, d>3 and 1+2d<d^2; some p_l divides 1+2d because gcd(1+2d,d)=1.
- Write 1+2d=p_l b; 3d>1+2d=p_l b>=3b => b<d. Since ab p_l≡a≡p_l q_l, q_l≡ab.
- For n>d^2>d, p>sqrt((2n+1)d)>sqrt((floor(2n/p_l)+1)d), p≡a, the primes with floor(2n/p_l)<p<(q_l+(floor(2n/p_l)+1)d)/b divide P_floor(2n/p_l)(q_l,d) (Hilfssatz 3, (7)), hence not Φ_n (Hilfssatz 2).
- (q_l+(floor(2n/p_l)+1)d)/b>(q_l+(2n/p_l)d)/b=(p_l q_l+2nd)/(b p_l)>=(a+2nd)/(1+2d).
- Together with Satz 5 exclusions, the paper says no p≡a with p>2n/p_l, p>sqrt((2n+1)d) divides Φ_n. [note: the stated exclusion lacks the upper endpoint a+(n+1)d; the next product explicitly retains primes >= that endpoint.]
- Φ_n(a,d)<=prod_(p<=sqrt((2n+1)d)) ((2n+1)d) * prod_(sqrt((2n+1)d)<p<=2n/p_l,p≡a) p * prod_(a+(n+1)d<=p<=a+2nd,p≡a) p <= α^(2n/(p_l(d-1))+o(n)) prod_(a+(n+1)d<=p<=a+2nd,p≡a) p <= Hilfssatz 2, Satz 1.
- (11), 1-2σ>2/(p_l(d-1)) => last product nonempty for sufficiently large n; conclude as in Satz 5.
- d=10: 1+2d=21, choose p_l=7 (largest possible p_l is preferable). 1/2-1/(p_l(d-1))=1/2-1/63=61/126>10/21=σ(10).
- [p. 13] For sufficiently large ξ there is a prime of each form 10k+1,10k+3,10k+7,10k+9 with ξ<p<=2ξ.

### III. Über die numerische Bestimmung der Schranken

[p. 13] **§11. Satz 7.**

- Replace o-estimates by explicit (5); Satz 1 proof gives explicit bound of form α^(ξ/(d-1)+o(ξ)), too large for convenient numerical use.
- Integral P'_n(a,d)<= (prod_(p|d) p^((n-1)/(p-1))) (prod_(k=1..n) kd)/n! = d^n δ^(n-1) <= (4), a<d.
- All p≡a with n<p<a+nd divide P'_n (present in numerator but absent from n!).

(7.a) prod_(n<p<a+nd,p≡a) p<=d^n δ^(n-1).

- [p. 14] n_i=ceil(n/d^i), i=1,...,r, n_r=1, d^(r-1)<n<=d^r, n_0=n. The paper gives a+n_(k+1)d>=1+n_(k+1)d>=1+n/d^k>n_k, k=0,1,...,r (the last index is as printed).
- Multiply (7.a) for n,n_1,...,n_r: prod_(p<a+nd,p≡a) p<=d^(n+n_1+...+n_r) δ^(n+n_1+...+n_r-r-1). The intervals cover all such primes since a+n_(k+1)d>n_k and n_r=1.
- n+n_1+...+n_r<=n+(n+d-1)/d+(n+d^2-1)/d^2+...+(n+d^r-1)/d^r=(n-1)(1+1/d+...+1/d^r)+(r+1)<(n-1)d/(d-1)+r+1.
- Thus prod_(p<a+nd,p≡a) p<=d^((n-1)d/(d-1)) d^(r+1) δ^((n-1)d/(d-1))=α^((n-1)d/(d-1)) d^(r-1)d^2<=α^((n-1)d/(d-1))(n-1)d^2.
- ξ>=a: choose n by a+(n-1)d<=ξ<a+nd; (n-1)d<ξ; preceding inequality gives (12). For 1<=ξ<a, product empty, (12) obvious. [note: the geometric estimate and bound with factor n-1 need n>1; the printed treatment does not separately handle a<=ξ<a+d (n=1).]

[p. 14] **§12.** To find ξ_0 for primes in (ξ,2ξ], use the method of Sätze 5–6 even when Satz 4 applies: extend as far as possible the interval of p≡a that do not divide Φ_n.

[p. 15] **§13. Satz 8 (d=6).**

- In this section only, p',p'' denote primes ≡1,5 mod 6; P'_n=P_n(1,6), P''_n=P_n(5,6).
- Φ'_n=P'_(2n)/(P'_n P''_floor(2n/5)), Φ''_n=P''_(2n)/(P''_n P'_floor(2n/5)); α=6*2*3^(1/2)=2^2*3^(3/2).
- Both Φ'_n,Φ''_n >=3^(-1/2)(n+1)^(-1)(floor(2n/5)+1)^(-1)α^(2n-n-floor(2n/5)) >=3^(-1/2)(n+1)^(-1)(2n/5+1)^(-1)α^(3n/5) <= (5) (lower bound obtained by (5)).
- n>36: sqrt(6(2n+1))<sqrt(6*3n)<5sqrt(n)<5n/6<12n/13.
- n<p'<6n+7 => p' | P'_n; (12n+1)/13<p'<=n => p'∤P'_(2n) (Hilfssatz 3). Thus 12(n+1)/13<p'<6n+7 => p'∤Φ'_n. Similarly Φ''_n has no divisors p'' with 12(n+1)/13<p''<6n+11. [note: the latter prime is printed p' in this sentence; the following product uses p''.]
- Φ'_n<=prod_(p<=sqrt(6(2n+1))) 6(2n+1) * prod_(p'<=12(n+1)/13) p' * prod_(6n+7<=p'<=12n+1) p' <= Hilfssätze 2,5.
- Φ''_n<=prod_(p<=sqrt(6(2n+1))) 6(2n+1) * prod_(p''<=12(n+1)/13) p'' * prod_(6n+11<=p''<=12n+5) p'' <= Hilfssätze 2,5.
- [p. 16] Small prime factor product = (12n+6)^π(sqrt(12n+6)).
- Each product prod_(p'<=12(n+1)/13) p', prod_(p''<=12(n+1)/13) p'' <= (72/13)(n+1)α^(12(n+1)/65)<=6(n+1)α^(12(n+1)/65) <= Satz 7.
- Each of prod_(6n+7<=p'<=12n+1) p' and prod_(6n+11<=p''<=12n+5) p'' >= α^((27n-12)/65) 6^(-1)3^(-1/2)(n+1)^(-2)(2n/5+1)^(-1)(12n+6)^(-π(sqrt(12n+6))) = 10α^((27n-77)/65)(n+1)^(-2)(2n+5)^(-1)(12n+6)^(-π(sqrt(12n+6))).
- If either product empty, α^((27n-77)/65)<=(1/10)(n+1)^2(2n+5)(12n+6)^π(sqrt(12n+6))<(12n+6)^(3+π(sqrt(12n+6))).
- n>=90: (27n-77)/65 >= (26n+13)/65=(2n+1)/5, so α^((2n+1)/5)<=(12n+6)^(3+π(sqrt(12n+6))). α=2^2*3^(3/2)>2^4 gives

(13) 2^(8n+4)<(12n+6)^(15+5π(sqrt(12n+6))).

- (13.a) For μ>63, π(μ)<μ/3-3 (footnote 3: verify 63<μ<=69; then use at most two primes among any six consecutive integers >3).
- For sqrt(12n+6)>63, i.e. n>330, use (13.a), 1+x<=2^x: (12n+6)^(15+5π(sqrt(12n+6))) < (12n+6)^((5/3)sqrt(12n+6)) = ((12n+6)^(1/6))^(10sqrt(12n+6)) < (1+floor((12n+6)^(1/6)))^(10sqrt(12n+6)) <= 2^(10sqrt(12n+6) floor((12n+6)^(1/6))) <= 2^(10(12n+6)^(2/3)).
- (13) would give (2/3)(12n+6)<10(12n+6)^(2/3), hence (12n+6)^(1/3)<15, false for n>330.
- Thus n>330 gives primes 6n+7<=p'<=12n+1 and 6n+11<=p''<=12n+5.
- [p. 17] Choose n by 6n+1<=ξ<6n+7 or 6n+5<=ξ<6n+11 respectively; then ξ<p<=2ξ. For ξ>=2000 both n>330; Satz 8 follows.

[p. 17] **§14. Satz 9 (d=4).**

- Here p',p'' primes ≡1,3 mod 4, P'_n=P_n(1,4), P''_n=P_n(3,4).
- Φ'_n=P'_(2n)/(P'_n P''_floor(2n/3)), Φ''_n=P''_2/(P''_n P'_floor(2n/3)) (as printed). [note: the second numerator is printed with index 2, without n; the subsequent estimates use index 2n as for the first fraction.]
- α=4*2=8; (5) yields for both fractions >=(n+1)^(-1)(floor(2n/3)+1)^(-1)8^(2n-n-floor(2n/3)) >=3(n+1)^(-1)(2n+3)^(-1)8^(n/3)=3(n+1)^(-1)(2n+3)^(-1)2^n.
- n>=81: 2sqrt(2n+1)<4sqrt(n)<4n/9<8n/17. [note: strict middle inequality becomes equality at n=81.]
- Hilfssatz 3 gives the following cases:
  - n<p'<4n+5 => p' | P'_n.
  - (8n+1)/9<p'<=n => p'∤P'_(2n).
  - floor(2n/3)<p'<=(8n+1)/9 => p' | P''_floor(2n/3), since (8n+1)/9<(3+4(floor(2n/3)+1))/3.
  - n/2<p'<=floor(2n/3) => p' | P'_n, since floor(2n/3)<=2n/3<(1+4(n+1))/5.
  - (8n+1)/17<p'<=n/2 => p'∤P'_(2n).
- Therefore Φ'_n not divisible by (8n+1)/17<p'<4n+5, and similarly Φ''_n not divisible by (8n+3)/17<p''<4n+7.
- Φ'_n<=prod_(p<=sqrt(4(2n+1))) 4(2n+1) * prod_(p'<=8(n+1)/17) p' * prod_(4n+5<=p'<=8n+1) p'; Φ''_n<=prod_(p<=sqrt(4(2n+1))) 4(2n+1) * prod_(p''<=8(n+1)/17) p'' * prod_(4n+7<=p''<=8n+3) p'' <= Hilfssätze 2,5.
- Small prime factor product = (8n+4)^π(sqrt(8n+4)).
- [p. 18] Each product prod_(p'<=8(n+1)/17) p', prod_(p''<=8(n+1)/17) p'' <= (32/17)(n+1)2^(8(n+1)/17)<(n+1)2^((8n+25)/17) <= Satz 7.
- Hence each product prod_(4n+5<=p'<=8n+1) p', prod_(4n+7<=p''<=8n+3) p'' >=2^((9n-25)/17) 3(n+1)^(-2)(2n+3)^(-1)(8n+4)^(-π(sqrt(8n+4))).
- If either product empty, 2^((9n-25)/17)<=(1/3)(n+1)^2(2n+3)(8n+4)^π(sqrt(8n+4))=(n+1)^2(2n/3+1)(8n+4)^π(sqrt(8n+4))<(n+1)^3(8n+4)^π(sqrt(8n+4))<(2n+1)^3(8n+4)^π(sqrt(8n+4))=2^(-6)(8n+4)^(3+π(sqrt(8n+4))).
- Thus

(14) 2^((9n+77)/17)<(8n+4)^(3+π(sqrt(8n+4))).

- n>=4 => 2^(9n/17)<(9n)^(3+π(sqrt(9n))). For μ>63, π(μ)<μ/3-3 by (13.a); 3sqrt(n)>63, n>441 => 2^(9n/17)<(9n)^sqrt(n).
- From 2^x>2+2x (x>3), 2^(n^(1/6))>=2^floor(n^(1/6))>2+2floor(n^(1/6))>2n^(1/6). The next printed line is 2^(n^(1/6))>64n>9n (n>729). [note: this line is missing a sixth power; the displayed inequality is false as printed, while the subsequent exponent uses the sixth power of the preceding bound.]
- Hence 2^(9n/17)<2^(6n^(2/3)), so 9n<102n^(2/3), false for n>(102/9)^3, in particular n>1460.
- For n>1460 there are primes 4n+5<=p'<=8n+1, 4n+7<=p''<=8n+3.
- For given ξ choose n from 4n+1<=ξ<4n+5 or 4n+3<=ξ<4n+7; then ξ<p<=2ξ. ξ>=6000 implies n>1460 in both cases.
- [p. 19] Satz 9 follows.

[p. 19] **§15. Exact thresholds and factorials (unnumbered).**

- The prime-table check in Computations lowers Sätze 8–9 to the exact thresholds stated in Results.
- 4k+3 case, ξ>=3.5 => 1!,2!,6! are the only factorials representable as a sum of two squares <= a known elementary number-theory theorem (unnamed; paper gives only this inference).

## Computations

[p. 6] Table of σ(d)=sum_(p<d,p∤d) 1/p. Values transcribed to the printed six decimal places, not recomputed:

| d | σ(d) | d | σ(d) | d | σ(d) | d | σ(d) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.000000 | 15 | 0.610689 | 36 | 0.732364 | 90 | 0.759175 |
| 3 | 0.500000 | 16 | 0.844023 | 42 | 0.640924 | 96 | 0.959175 |
| 4 | 0.333333 | 18 | 0.569513 | 48 | 0.828313 | 102 | 0.920561 |
| 5 | 0.833333 | 20 | 0.755478 | 50 | 0.961647 | 108 | 0.998439 |
| 6 | 0.200000 | 21 | 0.979287 | 54 | 0.847181 | 114 | 0.963832 |
| 8 | 0.676190 | 22 | 0.864569 | 60 | 0.664130 | 120 | 0.816463 |
| 9 | 0.842857 | 24 | 0.665623 | 66 | 0.789615 | 126 | 0.873606 |
| 10 | 0.476190 | 26 | 0.922033 | 72 | 0.909534 | 132 | 0.941062 |
| 12 | 0.433766 | 28 | 0.856099 | 78 | 0.846309 | 138 | 0.995792 |
| 14 | 0.701166 | 30 | 0.500105 | 84 | 0.805081 | 210 | 0.772844 |

σ<1 for all d from 2 through 6, all even d through 30, and all multiples of 6 through 138=6*23. Method: direct sums; runtime not reported.

[p. 16] Footnote 3: verify π(μ)<μ/3-3 for 63<μ<=69, then extend to μ>63 by the six-consecutive-integer bound. No individual tabulation or runtime reported.

[p. 19] Prime tables give exact lower cutoffs ξ for existence in (ξ,2ξ] for all larger ξ: 6k+1: 3.5; 6k+5: 5.5; 4k+1: 6.5; 4k+3: 3.5. The analytic cutoffs are 2000 and 6000 respectively (Sätze 8,9). No table edition, explicit enumeration range, list of checked primes, or runtime is supplied; the finite check itself is not printed.

## Remarks

[p. 1–2] Primes 3k+1 coincide with primes 6k+1; primes 3k+2 coincide with primes 6k+5 except 2. The elementary approach replaces the complex-analytic approach with auxiliary products engineered to contain the desired primes and as few others as possible.

[p. 13] If 1+d is composite, Satz 5 may be improved analogously to Satz 6. When p_l | 1+2d, with 1+2d=p_l b, Hilfssatz 3 additionally excludes p≡a with (a+2nd)/(b+p_l d)<p<=2n/p_l and p>sqrt((2n+1)d) from dividing Φ_n; further hypotheses can extend the excluded interval. Such refinements only apply for σ<1/2; for σ>1/2, Φ_n->0 by (11). The author intends a substantial strengthening of the method applicable to some σ(d)>1/2, e.g. d=8.

[p. 14–15] For fixed d, especially d=2,4,6, Satz 7 can be sharpened to remove the factor ξ for sufficiently large ξ (the paper says left-hand side of (12), although ξ is on the right). Further reduction of explicit cutoffs by more careful estimates, improved Satz 7, and equally sharp bounds for small-prime contributions p<=sqrt(6(2n+1)) or p<=sqrt(4(2n+1)) to Φ_n.

[p. 19] Addendum of 1934-08-30: Ricci's 1933 and 1934 papers obtain related results by a similar method requiring more precise information about prime distribution; neither is used in the proofs.

## Cites

[p. 19] Unnamed standard elementary theorem on sums of two squares: used for the factorial consequence in §15. Prime tables (unspecified) are used for the exact cutoffs in §15. No numbered bibliographic reference is used as a premise of the proofs (the introductory references are historical; footnote 3 is an internal elementary verification).
