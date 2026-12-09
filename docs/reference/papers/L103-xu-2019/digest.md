L103 | pp 1-13 of 13 | done

# Distributional asymptotics mod 1 of (log_b n)

## Results
[p. 4] Throughout, b ∈ N \\ {1}; ν_N = ν_N(log_b n).

**Theorem 3.1.** Assume b ∈ N \\ {1}.
(3.1) limsup_(N->inf) (N/sqrt(log N)) d_T(ν_N, E_(log b) ∘ R_(-log_b N)^(-1)) < +inf.

[p. 10] **Theorem 3.3.** Assume b ∈ N \\ {1}.
lim_(N->inf) (N/log N) d_I(ν_N ∘ ι^(-1), E_(log b) ∘ R_(-log_b N)^(-1) ∘ ι^(-1)) = 1/(2 log b).

[p. 12] **Corollary 3.4.** Assume b ∈ N \\ {1}.
0 < liminf_(N->inf) (N/log N) d_K(ν_N ∘ ι^(-1), E_(log b) ∘ R_(-log_b N)^(-1) ∘ ι^(-1)) <= limsup_(N->inf) (N/log N) d_K(ν_N ∘ ι^(-1), E_(log b) ∘ R_(-log_b N)^(-1) ∘ ι^(-1)) < +inf.

## Notation
[p. 1] R, Z, N: reals, integers, positive integers. T = R/Z; I = [0,1]. P(X): Borel probability measures, weak topology.
- ν_N(x_n) = (1/N) sum_(n=1..N) δ_<x_n>; δ_<x_n> Dirac at projection <x_n>. P(T) identified as a set with P̃(I) = {μ ∈ P(I): μ({1}) = 0}.
- [p. 2] λ_T, λ_I uniform measures. d_K(μ,ν) = sup_(x∈I) |μ([0,x])-ν([0,x])|, for all μ,ν ∈ P(I).
- Ω[x_n] = {μ ∈ P(T): ν_(N_k)(x_n) -> μ weakly for some sequence (N_k) in N}. Nonempty, closed, connected [11].
- Slowly changing: lim_(n->inf) n(x_(n+1)-x_n) = ξ ∈ R. Such sequences are not u.d. mod 1 [5]; their Ω described by asymptotic distribution functions.
- [p. 3] [a,b[ = {y: a <= y < b} (-inf < a < b <= inf); other half-open/open/closed intervals analogously. floor, ceil, <<x>> = x-floor(x). π:R->T, π(x)=<x>=x+Z; ι:T->I, ι(<x>)=<<x>>. R_θ(<x>)=<x+θ> for θ∈R; R_θ^k=R_(kθ)=R_(<<kθ>>) for k∈Z.
- For compact metric (X,ρ_X), P(X) is compact metrizable. d_X(μ,ν) = inf_γ int_(X×X) ρ_X(x,y) dγ(x,y), for all μ,ν∈P(X), over joint Borel probabilities γ with marginals μ,ν. d_X metrizes weak topology. ρ_I(x,y)=|x-y|; ρ_T(x,y)=min{|ι(x)-ι(y)|,1-|ι(x)-ι(y)|}.
- μ -> μ∘π^(-1): continuous onto P(T) from P(I); restriction to dense G_δ P̃(I) continuous bijection, not homeomorphism (P̃(I) not compact). μ -> μ∘ι^(-1): measurable bijection P(T)->P̃(I). μ -> μ∘R_θ^(-1) homeomorphism on P(T).
- F_μ(x)=μ([0,x]) for μ∈P(I).
(2.1) d_I(μ,ν)=int_0^1 |F_μ(x)-F_ν(x)| dx, for all μ,ν∈P(I).
- [p. 4] For every a>0, negative exponential -Exp(a) on R: F_(Exp(a))(x)=e^(ax), for all x<=0. E_a=-Exp(a)∘π^(-1)∈P(T). [note: the displayed CDF subscript in the source lacks the minus.]
(2.a) F_(E_a∘ι^(-1))(x)=(e^(ax)-1)/(e^a-1), for all x∈I.
(2.b) For θ∈R, the source writes F_(E_a∘R_θ^(-1))∘ι^(-1) as the following two cases:
  - e^(<<θ>>(e^(ax)-1))/(e^a-1), x∈[0,1-<<θ>>];
  - 1+e^(<<θ>>(e^(a(x-1))-1))/(e^a-1), x∈[1-<<θ>>,1[.
[note: the exponent and CDF composition are printed thus in both the PDF and Markdown; the cases do not in general define the stated rotated CDF, e.g. at x=0. Preserved, not corrected.]
- In §3 all proofs use b=10; author states they adjust to any b∈N \\ {1}. n=floor(log_10 N)+1, hence 10^(n-1)<=N<=10^n-1.
- [p. 5] η_N: moving target E_(log b)∘R_(-log_b N)^(-1) from (3.1). [note: the proof's opening line actually reads η_N=E_(log_b N)∈P(T)∘R_(-log_b N)^(-1)∈P(T), inconsistent with (3.1); the printed line is retained here.]
- Purely typographical abbreviations for repeated expressions in the proof steps below: D(x)=F_(ν_N∘ι^(-1))(x)-F_(η_N∘ι^(-1))(x); S(i)=sum_(j=0..n-1) (i10^(-j)-floor(i10^(-j)))=sum_(j=0..n-1) <<i10^(-j)>>. These abbreviate expressions, not new mathematical assertions.

## Proofs
[p. 2] Introductory discrepancy facts.
- (x_n) u.d. mod 1 iff ν_N -> λ_T weakly iff lim_(N->inf) d_K(ν_N∘ι^(-1),λ_I)=0 <= [6, Cor.2.1.1].
- d_K(ν_N∘ι^(-1),λ_I)>=1/(2N) for every positive integer N; for every (x_n), some c>0 has d_K(ν_N∘ι^(-1),λ_I)>c log N/N infinitely often <= [6, Cor.2.1.2 & Thm.2.2.2].
- (1.1) d_K(ν_N∘ι^(-1),λ_I)=O(log N/N) for (x_n)=(an), a irrational with bounded partial quotients, and for Van der Corput sequence <= [6, Thms.2.3.4, 2.3.5].

### Proposition 2.1.
[p. 3] Assume μ,ν∈P(T). Then
(2.c) d_T(μ,ν) <= inf_(y∈I) int_0^1 |(F_(μ∘ι^(-1))(x)-F_(ν∘ι^(-1))(x))-(F_(μ∘ι^(-1))(y)-F_(ν∘ι^(-1))(y))| dx <= d_K(μ∘ι^(-1),ν∘ι^(-1).
- Quoted from [1, Cor.3.8]; no proof given.

### Proposition 2.2.
[p. 4] Assume b∈N \\ {1}, N∈N. With L=floor(log_b N):
(2.2) F_(ν_N∘ι^(-1))(x) =
- (L+1+sum_(j=0..L) (floor(i b^(-j))-b^(L-j)))/N if x∈[log_b(i/b^L),log_b((i+1)/b^L)[, i=b^L,...,N-1;
- 1+(L+1+sum_(j=0..L) (floor(floor(Nb^(-1)) b^(-j))-b^(L-j)))/N if x∈[log_b(N/b^L),log_b((b floor(Nb^(-1))+b)/b^L)[;
- 1+(L+1+sum_(j=0..L) (floor(i b^(-j))-b^(L-j)))/N if x∈[log_b(bi/b^L),log_b(b(i+1)/b^L)[, i=floor(Nb^(-1))+1,...,b^L-1.
- Stated as a simple calculation; no proof given. [note: cases are as printed, including half-open upper endpoints; no separate x=1 case.]

### Theorem 3.1.
[p. 5] Proof of (3.1).
- By Proposition 2.1, suffice to bound int_0^1 |D(x)-D(y)| dx for suitable 0<=y<1.
- For y∈[0,log_10 N-n+1[, set i_0=floor(10^(y+n-1)), so 10^(n-1)<=i_0<=N-1 and y∈[log_10 i_0-n+1,log_10(i_0+1)-n+1[.
- (3.2) For 10^(n-1)<=i<=10^n-1 and x∈I, x∈[log_10 i-n+1,log_10(i+1)-n+1[ <=> i=floor(10^(x+n-1)).
- Split int_0^1 |D(x)-D(y)| dx into the following three terms <= Proposition 2.2 and rotated exponential expression used by author:
  - sum_(i=10^(n-1)..N-1) int_(log_10 i-n+1)^(log_10(i+1)-n+1) |sum_(j=0..n-1)(floor(i10^(-j))-floor(i_0 10^(-j)))/N - 10^n(10^x-10^y)/(9N)| dx;
  - int_(log_10(N/10)-n+2)^(log_10(floor(N/10)+1)-n+2) |sum_(j=0..n-1)(floor(floor(N/10)10^(-j))-floor(i_0 10^(-j)))/N - 10^n(10^(x-1)-10^y)/(9N)| dx;
  - sum_(i=floor(N/10)+1..10^(n-1)-1) int_(log_10 i-n+2)^(log_10(i+1)-n+2) |sum_(j=0..n-1)(floor(i10^(-j))-floor(i_0 10^(-j)))/N - 10^n(10^(x-1)-10^y)/(9N)| dx.
- Translate x by -1 in last two integrals and combine full intervals; result equals sum_(i=floor(N/10)+1..N-1) int_(log_10 i-n+1)^(log_10(i+1)-n+1) |sum_(j=0..n-1)(floor(i10^(-j))-floor(i_0 10^(-j)))/N - 10^n(10^x-10^y)/(9N)| dx plus the partial integral from log_10(N/10)-n+1 to log_10(floor(N/10)+1)-n+1 with i=floor(N/10).
- Partial integral = O(N^(-1)) <= |D(x)|<=1 for all x∈I, interval length O(N^(-1)).
- By (3.2) and i_0=floor(10^(y+n-1)), the expression inside the absolute value on each full interval is (S(i_0)-S(i))/N - 10^(1-n)(floor(10^(x+n-1))-floor(10^(y+n-1)))/(9N) + 10((floor(10^(x+n-1))-10^(x+n-1))-(floor(10^(y+n-1))-10^(y+n-1)))/(9N).
- Absolute value of the last two terms together = O(N^(-1)) for y∈[0,log_10 N-n+1[.
- [p. 6] (3.3) int_0^1 |D(x)-D(y)| dx = (1/N) sum_(i=floor(N/10)+1..N-1) log_10(1+1/i)|S(i_0)-S(i)| + O(N^(-1)) <= previous three steps.
- x-x^2/2<=log(x+1)<=x, for all x>=0; hence 1/(i log 10)-1/(2i^2 log 10)<=log_10(1+1/i)<=1/(i log 10).
- (1/N) sum_(i=floor(N/10)+1..N-1) |S(i_0)-S(i)|/(2i^2 log 10)=O(N^(-2) log N).
- Thus int_0^1 |D(x)-D(y)| dx = (1/(N log 10)) sum_(i=floor(N/10)+1..N-1) |S(i_0)-S(i)|/i + O(N^(-1)).
- |S(i_0)-S(i)|/(N i log 10)<=2n/(N floor(N/10) log 10) for i=floor(N/10) and i=N.
- (3.4) int_0^1 |D(x)-D(y)| dx = (1/(N log 10)) sum_(i=floor(N/10)..N) |S(i_0)-S(i)|/i + O(N^(-1)) <= preceding endpoint estimate.
- Analogously (3.4) holds for y∈[log_10 N-n+1,1[ with i_0=floor(10^(y+n-2)); suffice to estimate weighted absolute sum.
- [p. 7] (3.5) (sum_(i=floor(N/10)..N) |S(i_0)-S(i)|/i)^2 <= (sum_(i=floor(N/10)..N) 1/i^2)(sum_(i=floor(N/10)..N) (S(i_0)-S(i))^2) <= Cauchy-Schwarz.
- (3.6) sum_(i=floor(N/10)..N) 1/i^2 = 9N^(-1)+O(N^(-2)).
- Bound the second factor by sum_(i=0..N)(S(i_0)-S(i))^2.
- (3.7) sum_(i=0..N)(S(i_0)-S(i))^2 = (N+1) S(i_0)^2 + sum_(i=0..N) S(i)^2 - 2 S(i_0) sum_(i=0..N) S(i).
- First moment: for i=0,...,N, j=0,...,n-1 write i=k10^j+l, k,l nonnegative integers, l<=10^j-1; <<i10^(-j)>>=l10^(-j). Partition 0<=i<=N into complete blocks 0<=k<=floor(N10^(-j))-1, 0<=l<=10^j-1, and last block k=floor(N10^(-j)), 0<=l<=N-floor(N10^(-j))10^j.
- Write N=overline(a_(n-1)...a_0)=sum_(j=0..n-1) a_j 10^j, 0<=a_j<=9 for all j=0,...,n-1.
- (3.8) floor(N10^(-j))=N10^(-j)-sum_(r=0..j-1) a_r 10^(r-j), for all j=1,...,n-1.
- sum_(j=0..n-1)(1-10^(-j))=n+O(1); sum_(j=1..n-1)10^(-j) sum_(r=0..j-1) a_r10^r=O(n).
- (3.9) sum_(i=0..N) S(i) = (1/2)(n-10/9)N - (1/2)sum_(j=1..n-1) sum_(r=0..j-1) a_r10^r + (1/2)sum_(j=1..n-1)10^(-j)(sum_(r=0..j-1) a_r10^r)^2 + O(n) <= complete/last blocks, (3.8), preceding observations. [note: the source's introductory expression for the first moment on p. 7 has i floor(10^(-j)) instead of floor(i10^(-j)); (3.9) uses the latter.]
- [p. 8] (3.10) sum_(i=0..N) S(i)^2 = 2 sum_(i=0..N) sum_(j=1..n-1) <<i10^(-j)>> sum_(r=0..j-1) <<i10^(-r)>> + sum_(i=0..N) sum_(j=0..n-1) <<i10^(-j)>>^2.
- For every 1<=j<=n-1 set K_j=N-floor(N10^(-j))10^j. For r=0,...,j-1 partition 0<=i<=N into:
  - i=k10^j+p10^r+l, 0<=k<=floor(N10^(-j))-1, 0<=p<=10^(j-r)-1, 0<=l<=10^r-1;
  - i=floor(N10^(-j))10^j+p10^r+l, 0<=p<=floor(K_j10^(-r))-1, 0<=l<=10^r-1;
  - i=floor(N10^(-j))10^j+floor(K_j10^(-r))10^r+l, 0<=l<=K_j-floor(K_j10^(-r))10^r.
- (3.11) sum_(i=0..N) sum_(j=1..n-1) <<i10^(-j)>> sum_(r=0..j-1) <<i10^(-r)>> = sum_(j=1..n-1) sum_(r=0..j-1) (sum_(k=0..floor(N10^(-j))-1) sum_(p=0..10^(j-r)-1) sum_(l=0..10^r-1) (p10^r+l)10^(-j) l10^(-r) + sum_(p=0..floor(K_j10^(-r))-1) sum_(l=0..10^r-1) (p10^r+l)10^(-j) l10^(-r) + sum_(l=0..K_j-floor(K_j10^(-r))10^r) (floor(K_j10^(-r))10^r+l)10^(-j) l10^(-r)).
- (3.a) sum_(i=0..N) sum_(j=0..n-1) <<i10^(-j)>> sum_(r=0..j-1) <<i10^(-r)>> = (n^2/8-85n/216)N - (1/4)sum_(j=1..n-1) j sum_(l=0..j-1) a_l10^l + (1/4)sum_(j=1..n-1) j10^(-j)(sum_(l=0..j-1) a_l10^l)^2+O(N) <= (3.8),(3.11), elementary finite-sum calculation (details not supplied).
- (3.b) sum_(i=0..N) sum_(j=0..n-1) <<i10^(-j)>>^2=nN/3+O(N) <= analogous calculation.
- (3.12) sum_(i=0..N) S(i)^2 = (n^2/4-(49/108)n)N - (1/2)sum_(j=0..n-1) j sum_(l=0..j-1) a_l10^l + (1/2)sum_(j=0..n-1) j10^(-j)(sum_(l=0..j-1) a_l10^l)^2+O(N) <= (3.10), (3.a), (3.b). [note: Markdown cites (3.1), PDF cites (3.10); PDF cross-reference recorded.]
- [pp. 8-9] Choose i_0=10^(n-1)-10^(floor(n/2)-1)+1 if 10^(n-1)<=N<=10^n-10^floor(n/2); i_0=10^n-10^floor(n/2) if 10^n-10^floor(n/2)<N<=10^n-1. Then floor(N/10)+1<=i_0<=N-1.
- (3.13) S(i_0)=n/2+c+O(N^(-1/2)) for some finite constant c <= chosen i_0, direct digit calculation. [note: stated asymptotically; small n may not satisfy the asserted range/integrality.]
- (3.c) sum_(i=0..N)(S(i)-S(i_0))^2 = (11/108)nN + (1/2)sum_(j=0..n-1)(n-j)(sum_(l=0..j-1) a_l10^l)(1-sum_(l=0..j-1) a_l10^(l-j))+O(N) <= (3.7),(3.9),(3.12),(3.13). [note: Markdown cites (3.1) instead of (3.12); PDF cites (3.12).]
- (1/2)sum_(j=0..n-1)(n-j)(sum_(l=0..j-1) a_l10^l)(1-sum_(l=0..j-1) a_l10^(l-j))=O(N).
- sum_(i=0..N)(S(i)-S(i_0))^2=(11/108)nN+O(N) <= (3.c), previous estimate.
- (3.14) sum_(i=floor(N/10)..N)(S(i)-S(i_0))^2 <= (11 log N/(108 log 10))N+O(N).
- Let y=<<log_10 i_0>>. int_0^1 |D(x)-D(y)| dx <= (1/(6 log 10)) sqrt(33/log 10) sqrt(log N)/N+O(N^(-1)) <= (3.4),(3.5),(3.6),(3.14).
- limsup_(N->inf) (N/sqrt(log N)) d_T(ν_N,η_N) <= (1/(6 log 10)) sqrt(33/log 10) <= Proposition 2.1; (3.1). Theorem identifies the moving exponential rotation approached by ν_N.

### Remark 3.2.
[p. 9-10]
- (i) For every b∈N \\ {1}, limsup_(N->inf) (N/log N) d_T(ν_N,E_(log b)∘R_(-log_b N)^(-1)) < +inf <= general result [14]; weaker than (3.1).
- (ii) liminf_(N->inf) N d_T(ν_N,E_(log b)∘R_(-log_b N)^(-1)) > 0 <= Zador asymptotic quantization theorem in P(T) [4, Thm.1.4]. No faster than N^(-1); [1, Cor.3.8] suggests improving lower bound is challenging.
- (iii) Replace (3.5) by Hölder: sum_(i=floor(N/10)..N) |S(i_0)-S(i)|/i <= (sum_(i=floor(N/10)..N) 1/i^(4/3))^(3/4) (sum_(i=floor(N/10)..N)(S(i_0)-S(i))^4)^(1/4).
- (3.15) limsup_(N->inf) (N/sqrt(log N)) d_T(ν_N,E_(log b)∘R_(-log_b N)^(-1)) <= c, with c possibly smaller than (1/(6 log 10)) sqrt(33/log 10) but positive <= tedious computation analogous to Theorem 3.1 (details not supplied).
- Thus order of upper bound unchanged. Author conjectures optimistically for all b>1 (not necessarily integers) that (N/sqrt(log N) d_T(ν_N,E_(log b)∘R_(-log_b N)^(-1)) )_(N>=2) is bounded above and below by positive constants. Especially for noninteger b this is speculation only; many calculations/estimates leading to (3.1) do not apply directly.

### Theorem 3.3.
[p. 10] Proof; b=10, 10^(n-1)<=N<=10^n-1.
- (3.16) d_I(ν_N∘ι^(-1),E_(log b)∘R_(-log_b N)^(-1)∘ι^(-1)) = (1/(N log 10)) sum_(i=floor(N/10)..N) S(i)/i + O(N^(-1)) <= (2.1), analogous to Theorem 3.1.
- [p. 11] Split the sum into incomplete first block, complete interior blocks, incomplete last block for each j (same method as first-moment computation; source calls it proof of Theorem 3.3 [note: self-reference]):
sum_(i=floor(N/10)..N) S(i)/i =
sum_(j=0..n-1) (
sum_(l=floor(N/10)-floor(floor(N/10)10^(-j))10^j..10^j-1) l10^(-j)/(floor(floor(N/10)10^(-j))10^j+l)
+ sum_(k=floor(floor(N/10)10^(-j))+1..floor(N10^(-j))-1) sum_(l=0..10^j-1) l10^(-j)/(k10^j+l)
+ sum_(l=0..N-floor(N10^(-j))10^j) l10^(-j)/(floor(N10^(-j))10^j+l)).
- (3.17) sum_(i=floor(N/10)..N) S(i)/i >= sum_(j=0..n-1) (
sum_(l=floor(N/10)-floor(floor(N/10)10^(-j))10^j..10^j-1) l10^(-j)/(floor(floor(N/10)10^(-j))10^j+10^j)
+ sum_(k=floor(floor(N/10)10^(-j))+1..floor(N10^(-j))-1) sum_(l=0..10^j-1) l10^(-j)/(k10^j+10^j)
+ sum_(l=0..N-floor(N10^(-j))10^j) l10^(-j)/N)
= (1/2)sum_(j=0..n-1) (
(1-10^(-j)+<<floor(N/10)10^(-j)>>)/(floor(floor(N/10)10^(-j))+1) * (1-<<floor(N/10)10^(-j)>>)
+ <<N10^(-j)>>/N * (<<N10^(-j)>>+1)10^j
+ (1-10^(-j))sum_(k=floor(floor(N/10)10^(-j))+1..floor(N10^(-j))-1) 1/(k+1)).
[note: final-block factor +1 is printed thus; not the factor obtained directly by summing l over the preceding range.]
- (1/2)sum_(j=0..n-1) ((1-10^(-j)+<<floor(N/10)10^(-j)>>)/(floor(floor(N/10)10^(-j))+1) * (1-<<floor(N/10)10^(-j)>>) + <<N10^(-j)>>/N * (<<N10^(-j)>>+1)10^j)=O(1).
- (1/2)sum_(j=0..n-1)(1-10^(-j))sum_(k=floor(floor(N/10)10^(-j))+1..floor(N10^(-j))-1) 1/(k+1) = (1/2)log N+O(1) <= elementary calculation (details not supplied).
- (3.18) sum_(i=floor(N/10)..N) S(i)/i >= (1/2)log N+O(1) <= (3.17), preceding estimates.
- Analogously (3.18) with >= replaced by <=; hence sum_(i=floor(N/10)..N) S(i)/i = (1/2)log N+O(1).
- [p. 12] Conclusion <= (3.16).

### Corollary 3.4.
[p. 12]
- d_I<=d_K; Theorem 3.3 supplies strictly positive liminf under N/log N scaling.
- [9, Thm.5] supplies finite limsup; gives Corollary 3.4.
- d_T(ν_N,E_(log b)∘R_(-log_b N)^(-1)) decays faster than d_I and d_K distances of their inclusions <= Theorems 3.1,3.3, Corollary 3.4.
- Ratio d_I(ν_N∘ι^(-1),E_(log b)∘R_(-log_b N)^(-1)∘ι^(-1))/d_K(ν_N∘ι^(-1),E_(log b)∘R_(-log_b N)^(-1)∘ι^(-1)) bounded above and below by positive constants, despite inf_(μ!=ν, μ,ν∈P(T)) d_I(μ∘ι^(-1),ν∘ι^(-1))/d_K(μ∘ι^(-1),ν∘ι^(-1))=0.

## Computations
[p. 7] No numerical experiments, code, execution ranges or timings reported. Analytic finite decimal-digit sums (3.7)-(3.14), (3.16)-(3.18) are recorded in the proofs; all general-base results are stated, but detailed proofs use b=10.

## Remarks
[p. 9] Remark 3.2 recorded in paper order above: positive lower bound of order N^(-1); improving it is challenging; matching order sqrt(log N)/N conjectural, including noninteger b; replacing Cauchy-Schwarz by Hölder with fourth moment gives at most a constant improvement (3.15). No proof of the conjecture is given. [note: the lower bound is a positive liminf as stated in Remark 3.2(ii), not a claim of sharp order.]

## Cites
[p. 12-13] Only references used for mathematical facts or arguments:
- [1] Cabrelli & Molter 1995: Cor.3.8, circle Kantorovich bound (Proposition 2.1); difficulty of improving lower bound in Remark 3.2(ii).
- [4] Iacobelli 2016: Thm.1.4, asymptotic quantization lower bound (Zador) on P(T), Remark 3.2(ii).
- [5] Kemperman 1973: slowly changing sequences not u.d. mod 1; asymptotic distribution functions.
- [6] Kuipers & Niederreiter 1974: Ch.1, uniform distribution; Cor.2.1.1, discrepancy criterion; Cor.2.1.2 & Thm.2.2.2, discrepancy lower bounds; Thms.2.3.4,2.3.5, (1.1) for bounded partial quotients and Van der Corput.
- [9] Ohkubo & Strauch 2016: Thm.5, O(log N/N) discrepancy upper bound, Corollary 3.4; asymptotic distribution functions.
- [11] Winkler 1997: Ω[x_n] nonempty, closed and connected.
- [14] Xu, in preparation (no year given): general O(log N/N) circle Kantorovich estimate, Remark 3.2(i).
