L049 | pp 1-13 of 13 | done

# A Note on the Sequence ((p-1)/2)! mod p

## Results
[p. 1] For prime p, Wilson's identity [1,10]:
(I.a) (((p-1)/2)!)^2 ≡ (-1)^((p+1)/2) (mod p).
Q_p(X) = X^2 - (-1)^((p+1)/2) has roots ±1 for p ≡ 3 (mod 4), ±α for p ≡ 1 (mod 4), α positive in S_p, obtainable from p = x^2+y^2 [11,13,15].
[note: p=2 is not covered by the half-factorial notation.]

[p. 2] Definition 1. W_1 = {w_1(p) = α^(-1)((p-1)/2)! mod p : p ≡ 1 (mod 4), p prime}; W_3 = {w_3(p) = ((p-1)/2)! mod p : p ≡ 3 (mod 4), p prime}. Both consist of ±1.

[p. 3] Lemma 1. Every entry of (g_0,...,g_(p-2)) except g_((p-1)/2) is an integer; g_0 = 0, and the numerator of g_((p-1)/2) is ≡ -1 (mod p).
[note: the sign of the numerator conflicts with the minus sign in (1) and the last step of the proof.]

[p. 4] Lemma 2. The entries of g = (g_0,...,g_(p-2)) obey
(3) [(-1|p) - (-1)^n]g_n = sum_(j=0..n-1) binom(n,j)(-1)^j p^(n-j) g_j.
In particular g_1 = h(sqrt(-p)) for p ≡ 3 (mod 4), 0 for p ≡ 1 (mod 4); g_2 = p h(sqrt(-p)) for p ≡ 3 (mod 4), ω(p) for p ≡ 1 (mod 4), with ω(p) an integer for every p > 5, directly computable from (1).
[note: g_1's class-number identification has the p=3 exception to (2); g_2 is outside the defined vector at p=3.]

Proposition 1. g_2 is a multiple of 4 if p ≡ 1 (mod 4).
[note: statement has no p>5 restriction, although the preceding proof gives g_2=-4/5 for p=5.]

[p. 5] Proposition 2. In the representation of a prime as the sum of two squares, the odd component x is a quadratic residue modulo p.

[p. 6] Proposition 3. For p ≡ 1 (mod 4), partition S_p^+ (positive residues < p/2) into quadratic residues S_Q^+ and nonresidues S_NQ^+, with n_Q = |S_Q^+|, n_QN = |S_NQ^+|. Then n_Q = n_QN = (p-1)/4.

[p. 7] Theorem 1. With A,B defined below, p = x^2+y^2, x odd, α the smaller of the roots x/y mod p and y/x mod p of X^2+1 mod p, the quadratic character of even y satisfies:
- p ≡ 5 (mod 8): (y|p)=-1, |A|=1, |B|=α mod p.
- p ≡ 1 (mod 8): (y|p)=1, |B|=1, |A|=α mod p.

Corollary 1. In the representation of a prime as the sum of two squares, the even component y is a quadratic residue iff (p-1)/4 is even: (y|p)=(-1)^((p-1)/4).

Theorem 2. W_1 = {w_1(p): p ≡ 1 (mod 4), p prime} is given by
(T2.a) w_1(p)=(-1)^((p-5-2s_o)/8),
where s_o ∈ S_p is the even value obtained from t_o = (1/2) sum_(u=1..(p-1)/2) (u+ū)^2 mod p by taking s_o=t_o if t_o is even, s_o=t_o-p if t_o is odd, and ū is the absolute value of the inverse of u modulo p, hence in S_p^+.

[p. 9] Proposition 4. For p ≡ 3 (mod 4), partition S_p^+ (positive residues < p/2) into quadratic residues S_Q^+ and nonresidues S_NQ^+, with n_Q=|S_Q^+|, n_QN=|S_NQ^+|. Then
(P4.a) n_Q+n_QN=(p-1)/2 (odd); n_Q-n_QN=Δ (positive odd), where Δ=h(sqrt(-p)) if p ≡ -1 (mod 8), Δ=3h(sqrt(-p)) if p ≡ 3 (mod 8) and p != 3.
(P4.b) n_QN=(p-1-2Δ)/4.

Theorem 3. For every prime p>3, p ≡ 3 (mod 4),
(5) w_3(p)=((p-1)/2)! mod p=(-1)^((1+h(sqrt(-p)))/2).
The case p=3 is not included in (5); w_3(3)=1.

## Notation
[p. 1] p prime; S_p={a integer: -(p-1)/2 <= a <= (p-1)/2}. α positive square root of -1 in S_p for p ≡ 1 (mod 4); W_1,W_3 as Definition 1. P denotes the primes.

[p. 2] S_p^-={a∈S_p:a<0}, S_p^0={0}, S_p^+={a∈S_p:a>0}; S_p^-=-S_p^+.

[p. 3] (k|p) Legendre symbol. For n=0,1,...,p-2,
(1) g_n=(-1/p) sum_(k=1..p-1) (k|p) k^n.
The map from the (p-1)-dimensional Legendre-symbol vector ((1|p),...,(p-1|p)) to the (p-1)-dimensional rational vector (g_0,...,g_(p-2)) is invertible: matrix K=(k^n), k=1,...,p-1, n=0,...,p-2, is Vandermonde with distinct second-row entries.
h(sqrt(-p)) = class number of Q(sqrt(-p)); Dirichlet's formula [4,3]:
(2) h(sqrt(-p))=(-1/p) sum_(k=1..p-1) k(k|p), for all p ≡ 3 (mod 4).
[note: (2) is printed without the exception p=3.]

[p. 5] For p ≡ 1 (mod 4), p=x^2+y^2 uniquely with x,y positive integers, x odd, y even.

[p. 6] S_Q^±, S_NQ^±: quadratic residues and nonresidues in S_p^±; n_Q=|S_Q^+|, n_QN=|S_NQ^+|. Choose u,v with p=u^2+v^2 and ((p-1)/2)! ≡ u/v (mod p).
(3.a) A=prod_(t∈S_Q^+) t; B=prod_(t∈S_NQ^+) t; AB ≡ u/v (mod p).
[p. 7] ū=absolute value of the inverse of u in S_p; t_o,s_o as Theorem 2.
[p. 8] For p ≡ 3 (mod 4), K=Q(sqrt(-p)), d=(p+1)/4, θ a root of X^2-X+d; {1,θ} an integral basis of the order O_K. h(sqrt(-p)) is odd [5, Cor. 2, p.182].
[p. 10] N(m)=number of imaginary quadratic fields of class number m.

## Proofs
[p. 2] **Definition 1.**
- w_1(p),w_3(p) are ±1 <= (I.a), roots of Q_p and the choice of α.

[p. 3] **Lemma 1.**
- g_0=0 <= equal numbers of quadratic residues and nonresidues in S_p.
- S_j=sum_(k=1..p-1) (k|p) k^j ∈ Z; suffice to establish S_j ≡ 0 (mod p) for j != (p-1)/2, and S_((p-1)/2) ≡ -1 (mod p) <= (1), as argued in paper.
- For j != (p-1)/2 and primitive a∈Z_p^*, (a|p)S_j=sum_(k=1..p-1)(ak|p)k^j <= multiplicativity.
- (a|p)S_j ≡ a^(-j) sum_(h=1..p-1)(h|p)h^j = a^(-j)S_j (mod p) <= substitute ak=μp+h.
[p. 4]
- S_j ≡ 0 (mod p) <= a^(-j) != (a|p) for j != 0,(p-1)/2; j=0 already shown.
- S_((p-1)/2) ≡ sum_(k=1..p-1)(k|p)^2 = p-1 ≡ -1 (mod p) <= Euler's criterion.
- [note: this proves the congruence for S_j; the numerator of g_j=-S_j/p has opposite sign to that stated in Lemma 1.]

[p. 4] **Lemma 2.**
- Printed chain: (-1|p)g_n = (-1|p)sum_(k=1..p-1)(k|p)k^n = sum_(k=1..p-1)(p-k|p)k^n = sum_(k=1..p-1)(k|p)(p-k)^n <= multiplicativity and k -> p-k.
- [note: the chain drops the common factor -1/p from (1).]
- (-1|p)g_n=sum_(j=0..n) binom(n,j)(-1)^j p^(n-j)g_j <= binomial expansion, exchange sums, (1).
- (3) <= move j=n term to left.
- p ≡ 1 (mod 4): g_0=0, g_1=0 <= Lemma 1, (3); g_2 by (1), g_2=-4/5 at p=5.
- p ≡ 3 (mod 4): g_0=0, g_1=h(sqrt(-p)) <= Lemma 1, (2); g_2=p g_1 by (3) at n=2 when in range.
- ω(p) integer for p>5 <= Lemma 1.

[p. 5] **Proposition 1.**
- g_2 ≡ sum_(k=1..(p-1)/2)(2k-1|p) (mod 4) <= p ≡ 1 (mod 4), squares 0 or 1 mod 4.
- S=sum_(j=1..(p-1)/2)(2j-1|p), T=sum_(j=1..(p-1)/2)(2j|p), t=sum_(j=1..(p-1)/2)(j|p).
- S+T=0 <= complete nonzero residue set.
- T=(2|p)t; t=(-1|p)t=sum_(j=1..(p-1)/2)(-j|p) <= multiplicativity and (-1|p)=1.
- 2t=t+(-1|p)t=sum_(j=-(p-1)/2..(p-1)/2)(-j|p)=0 <= full residue set, (0|p)=0.
- t=0 => T=S=0 => g_2 ≡ 0 (mod 4).

[p. 5] **Proposition 2.**
- (x|p)=(p|x)=((x^2+y^2)|x)=(y^2|x)=1 <= quadratic reciprocity, p=x^2+y^2.
[note: the paper uses the same symbol with denominator x, not necessarily prime.]

[p. 6] **Proposition 3.**
- -1 quadratic residue and S_p^-=-S_p^+ => number of quadratic residues in S_p^- is n_Q.
- 2n_Q=(p-1)/2 => n_Q=(p-1)/4 <= total quadratic residues.
- n_QN=(p-1)/4 <= n_Q+n_QN=(p-1)/2.

[p. 6] **Auxiliary product argument for Theorem 1.**
- prod_(t∈S_Q^+)t * prod_(t'∈S_Q^-)t' ≡ (-1)^((p-1)/4)A^2 (mod p); prod_(t∈S_NQ^+)t * prod_(t'∈S_NQ^-)t' ≡ (-1)^((p-1)/4)B^2 (mod p) <= -1 quadratic residue, Proposition 3.
- A^2 B^2 (-1)^((p-1)/2) ≡ (p-1)! ≡ -1 (mod p) <= multiply, Wilson.
- For quadratic nonresidue b, b^((p-1)/2)(-1)^((p-1)/4)A^2 ≡ prod_(t∈S_Q^+)(bt) * prod_(t'∈S_Q^-)(bt') ≡ (-1)^((p-1)/4)B^2 (mod p) <= multiplication by b bijects residues onto nonresidues.
- -A^2 ≡ B^2 (mod p) <= b^((p-1)/2) ≡ -1 (mod p).
- A^4 ≡ B^4 ≡ 1 (mod p) <= A^2B^2 ≡ -1 and A^2 ≡ -B^2.
- B^2 ≡ ±1, A^2 ≡ ∓1 (mod p); eight possibilities: A=±1,B=±u/v or A=±u/v,B=±1 modulo p.

[p. 7] **Theorem 1.**
- If p ≡ 5 (mod 8): B product of odd number of nonresidues <= Proposition 3; (B|p)=-1.
- |B|=α mod p, y a nonresidue, A ≡ ±1 (mod p) <= eight possibilities, -1 and x quadratic residues (Proposition 2).
- If p ≡ 1 (mod 8): B product of even number of nonresidues, so product in pairs is either 1 or -1; B ≡ ±1 (mod p) <= paper's pairing argument.
- |A|=α mod p and y quadratic residue <= eight possibilities, A product of residues and Proposition 2.
- A contains an even number of residues including 1 standing alone, hence A cannot be ±1 mod p <= paper's final observation.
- [note: the nonresidue pairing in the second case is asserted without specifying the pairing; the last observation also does not by itself justify the conclusion.]

[p. 7] **Corollary 1.**
- (y|p)=(-1)^((p-1)/4) <= the two cases of Theorem 1.

[p. 8] **Theorem 2.**
- Pair factors by absolute modular inversion, apart from 1 and α:
(4) ((p-1)/2)! ≡ 1·α·(x_1 x_2)...(x_((p-7)/2) x_((p-5)/2)) (mod p).
- There are (p-5)/4 products x_i x_(i+1), each ≡ ±1 (mod p). Let n^+,n^- count the +1 and -1 products.
- (4.a) n^++n^-=(p-5)/4; w_1(p)=(-1)^(n^-) <= (4), Definition 1.
- t_o ≡ (1/2)(sum_(u=1..(p-1)/2) u^2 + sum_(u=1..(p-1)/2) ū^2 + 2 sum_(u=1..(p-1)/2) uū) (mod p) <= expand (T2.a)'s defining sum.
- Both sums of squares are equal (same set S_p^+) and their value is (1/6)((p-1)/2)(((p-1)/2)+1)(2((p-1)/2)+1)=((p^2-1)/2)p ≡ 0 (mod p), as printed.
- [note: the last equality of the displayed sum-of-squares evaluation is incorrect; the congruence used in the proof is retained.]
- t_o ≡ sum_(u=1..(p-1)/2) uū ≡ 2(n^+-n^-) (mod p) <= products ≡ ±1 appear twice per paired factor in (4).
- [note: 1 and α are not paired in (4); their contributions to the sum are not explicitly accounted for in the text.]
- |2(n^+-n^-)| < (p-1)/2; if t_o is even then it is 2(n^+-n^-), if odd then 2(n^+-n^-)=t_o-p <= the paper's choice of representative.
- 2(n^+-n^-)=s_o; n^-=(1/4)((p-5)/2-s_o)=(p-5-2s_o)/8 <= solve with (4.a).
- (T2.a) <= w_1(p)=(-1)^(n^-).

[p. 9] **Proposition 4.**
- Quoted from [5, Theorem 70, p.307], without proof.
- (P4.b) <= subtract the two equations (P4.a).

[p. 9] **Theorem 3.**
- p=3: w_3(3)=1 directly.
- p>3, p ≡ 3 (mod 4): ((p-1)/2)! mod p = ±1 <= (I.a).
- w_3(p)=(((p-1)/2)! | p)=(-1)^n_QN=(-1)^((p-1-2Δ)/4) <= (-1|p)=-1, multiplicativity, (P4.b).
- p=8k-1: (-1)^((p-1-2Δ)/4)=(-1)^((8k-2-2h(sqrt(-p)))/4)=(-1)^((-1-h(sqrt(-p)))/2)=(-1)^((1+h(sqrt(-p)))/2).
- p=8k+3: (-1)^((p-1-2Δ)/4)=(-1)^((8k+2-6h(sqrt(-p)))/4)=(-1)^((1-3h(sqrt(-p)))/2)=(-1)^((1+h(sqrt(-p))-4h(sqrt(-p)))/2)=(-1)^((1+h(sqrt(-p)))/2).
- (5) <= both cases, odd class number.

## Computations
[p. 6] x,y in p=x^2+y^2 can be computed with polynomial complexity by counting points on Y^2=X^3-X and Y^2=X^3-bX, b quadratic nonresidue modulo p [13]. For numerical work b is unnecessary since y=sqrt(p-x^2).

[p. 10] Theorems 2,3 avoid factorial computation but their functions have computational complexity comparable to factorial evaluation; no explicit complexity bounds given. Numerical counts of signs for initial segments of the prime sequence (method, implementation, and runtime not given):

| #p | #p ≡ 1 mod 4 | #-1 | #1 | #p ≡ 3 mod 4 | #-1 | #1 |
|---:|---:|---:|---:|---:|---:|---:|
|50|23|8|15|27|15|12|
|100|47|22|25|53|26|27|
|500|246|114|132|254|123|131|
|1000|495|229|266|505|249|256|
|2000|987|496|491|1013|499|514|
|4000|1988|991|997|2012|1019|993|

Initial primes in the four classes (p mod 4, sign):
- 1, -1: 17 37 101 157 181 197 229 233 269 277 ...
- 1, +1: 5 13 29 41 53 61 73 89 97 109 ...
- 3, -1: 7 11 19 43 47 67 79 103 127 131 ...
- 3, +1: 3 23 31 59 71 83 107 139 151 167 ...
[note: the text introducing these lists says the factorial is ±1, although the first two lists concern the normalized w_1(p).]

[p. 11] Table 1: Watkins' table of odd class numbers of imaginary quadratic fields [16]; values of m, N(m), smallest and largest as printed. Range m=1,3,...,99; computation method and runtime not reported here.

|m|N(m)|smaller|large|m|N(m)|smaller|large|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|9|3|163|3|16|23|907|
|5|25|47|2683|7|31|71|5923|
|9|34|199|10627|11|41|167|15667|
|13|37|191|20563|15|68|239|34483|
|17|45|383|37123|19|47|311|38707|
|21|85|431|61483|23|68|647|90787|
|25|95|599|93307|27|93|983|103387|
|29|83|887|166147|31|73|719|133387|
|33|101|839|222643|35|103|1223|210907|
|37|85|1487|158923|39|115|1439|253507|
|41|109|2551|296587|43|106|1847|300787|
|45|154|1319|308323|47|107|3023|375523|
|49|132|1511|393187|51|159|1559|546067|
|53|114|2711|425107|55|163|4463|452083|
|57|179|2591|615883|59|128|2399|474307|
|61|132|3863|606643|63|216|2351|991027|
|65|164|3527|703123|67|120|3719|652723|
|69|209|3119|888427|71|150|5471|909547|
|73|119|2999|886867|75|237|4703|916507|
|77|216|6263|1242763|79|175|4391|1333963|
|81|228|3671|1030723|83|150|3911|1074907|
|85|221|4079|1285747|87|222|5279|1261747|
|89|192|6311|1429387|91|214|4679|1391083|
|93|262|5351|1475203|95|241|6959|1659067|
|97|185|5519|1842523|99|289|5591|1480627|

## Remarks
[p. 2] Questions: evaluate w_1(p),w_3(p) for every p without factorials; prove that both signs occur infinitely often in each sequence; determine their relative densities. Gauss' class number problem [6,7,14,16]: for given m find all fundamental binary quadratic forms of discriminant -d with class number h(sqrt(-d))=m. The relation to W_3 may help with the latter two questions; the paper offers heuristics only.
[p. 5] Seek arithmetic or algebraic meaning of g_2 for p ≡ 1 (mod 4), analogous to g_1 for p ≡ 3 (mod 4).
[p. 8] Seek a fast computation or closed form for s_o in terms of p.
[p. 10] Signs appear unpredictable; numerical partitions remain approximately balanced as length increases. Guess: equal densities of ±1 in each of W_1,W_3. Infinitely many of each sign would already be an achievement. Ask whether primes in each of the four sign/mod-4 classes have a hidden relation.
- By Theorem 3, infinitude of both signs in W_3 is equivalent to infinitely many class numbers h(sqrt(-p)) congruent to 1 or 3 (mod 4), respectively [8,2], which would follow from a complete solution of Gauss' class number problem according to the paper.
- [note: the word 'respectively' in this discussion reverses the sign correspondence in (5).]
- For every positive m, N(m) is finite (Gauss' conjecture, proved [7,12]); the author says it appears no formal proof of N(m)>0 for every m has been given.
[p. 11] The author argues that N(m)>0 for every m would imply infinitely many of each sign in W_3; Table 1 supports positivity for odd m and the equal-density guess. These are not proofs of infinitude or density.
- No analogous arithmetic function of an algebraic number field was found for W_1. Seek an intuitive arithmetic significance of (1/2)sum_(u=1..(p-1)/2)(u+ū)^2 mod p.

## Cites
[p. 12] [1] Bachmann 1872: Wilson's identity.
[2] Cohen 1993: class numbers and their residue classes (W_3 question).
[3] Davenport 1980: Dirichlet class-number formula (2).
[4] Dirichlet 1999: class-number formula (2).
[5] Fröhlich and Taylor 1994: oddness of h(sqrt(-p)), Cor. 2 p.182; Proposition 4 from Theorem 70 p.307.
[6] Gauss 1801 (English translation 1986): class number problem.
[7] Goldfeld 1985: Gauss class number problem, finiteness of N(m).
[8] Heilbronn 1934: class numbers of imaginary quadratic fields (W_3 question).
[9] Knuth 1969: statistical description of sequences.
[10] Hardy and Wright 1971: Wilson's identity.
[11] Mathews 1892: representation by two squares and square roots.
[12] Oesterlé 1988: finiteness of N(m).
[13] Schoof 1974 (year as printed): modular square roots and polynomial-complexity elliptic-curve point counting.
[14] Serre 1985: class number problem.
[15] Sierpinski 1988: two-square representation and square roots.
[p. 13] [16] Watkins 2003: class number problem; Table 1 of odd class numbers.
