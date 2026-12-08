L044 | pp 1-31 of 31 | done
# On the fractional parts of x/n and related sequences. II

## Results

[p. 3] Theorem 1. If 1 <= y <= x, then

(1.8) Θ_(x,y)(α) = F(α,x/y) + O(x^(1/3)*y^(-1)*log x).

[p. 3] Corollary 1.1. As x -> inf,

(1.9) Θ_(x,x)(α) = sum_(k=1..inf) α/(k*(k+α)) + O(x^(-2/3)*log x).

[p. 4] Corollary 1.2. For fixed 0 < t < 1,

(1.10) Θ_(x,tx)(α) = F(α,1/t) + O(x^(-2/3)*log x).

[p. 4] Corollary 1.3. If y/x -> 0 as x -> inf,

(1.11) Θ_(x,y)(α) = α + O(y*x^(-1) + x^(1/3)*y^(-1)*log x).

[p. 4] Theorem 2. Suppose y=y(x) is increasing, y=o(x), y -> inf as x -> inf, 0 < α < 1, and lim_(x->inf) Θ_(x,y)(α) exists. Then that limit is α.

[p. 4-5] Theorem 3. Suppose y(u) is increasing and y(u) -> inf as u -> inf. Let δ=δ(α) be sufficiently small; suppose

(1.12) 0 < X <= x,

(1.13) (y(x+X)-y(x))*(log y(x+X))^4 < δ*y(x),

(1.14) 2 <= y(x) <= (1/2)*X^(1/2).

Then for x > x_0(α),

(1.15) (sin πα)^4*X/y(x) << int_x^(x+X) |Θ_(u,y(u))(α)-α|^2 du << X/y(x).

[p. 5] Corollary 3.1. Suppose 0 < α < 1 and 0 < β < 1/2. There are δ_1(α), x_1(β) such that, whenever x > x_1(β),

(1.16) int_x^(x+δ_1(α)*x*(log x)^(-4)) |Θ_(u,u^β)(α)-α|^2 du ≍_α x^(1-β)*(log x)^(-4).

(1.17) limsup_(x->inf) x^(β/2)*|Θ_(x,x^β)(α)-α| > 0.

[p. 5] Theorem 4. Suppose the continuous G satisfies the differential difference equation

(1.18) u*G(u) = -G(u-1) (u>1), G(u)=1 (0<=u<=1).

[note: the print has G(u), not G'(u), on the left; inconsistent with continuity and (1.22). Retained as printed.]

Then for each u>0,

(1.19) limsup_(x->inf) Θ_(x,y)(α) >= G(u) (0<α<1, y=(log x)^u).

[p. 5] Theorem 5. If 0<α<G(u), then Θ_(x,y)(α), y=(log x)^u, has no limit as x->inf.

[p. 7] Theorem 6. If y<=x, then

(1.25) θ_(x,y)(α) = α + O((log x)^(2/3)*(log y)^(-1)).

[p. 7] Theorem 7. If y=y(x) increases to infinity, y<=x, 0<α<1, then whenever θ_(x,y)(α) tends to a limit as x->inf, that limit is α.

[p. 7] Theorem 8. For each u>0,

(1.26) limsup_(x->inf) θ_(x,y)(α) >= (1/u)*int_0^u G(v) dv (0<α<1, y=(log x)^u),

with G given by (1.18).

[p. 7] Theorem 9. If u>0 and 0<α<(1/u)*int_0^u G(v) dv, then θ_(x,y)(α), y=(log x)^u, has no limit as x->inf.

[p. 8] Theorem 10. Suppose ε>0 and x^(6/11+ε)<y<=x. Then

(1.28) ϑ_(x,y)(α) = F(α,x/y) + O(exp(-C(ε)*(log x/loglog x)^(1/3))),

where C(ε)>0 depends at most on ε.

[p. 9] Theorem 11. There exists an infinite subset D of N* such that, for the Toeplitz transformation A=(a_n(y): y in [1,inf), n=1,2,...), whose a_n(y) are the simple Riesz means (R,λ_n) for λ_n=1_D(n), there are arbitrarily large y such that, whenever x_0>=0 and x>0,

(1.a) max(0,x-y^2) << (sum_(n<=y) λ_n)/(loglog y) * sup_α int_(x_0)^(x_0+x) (Φ_(u,y)(α)-α)^2 dx << x+y^2.

[note: integration differential dx as printed, although u is the integration variable.]

[p. 9-10] §1.6. For h(n)=1/n, k in N*, λ_n=1 for kth powers and 0 otherwise, the hyperbola method gives

(1.b) Φ_(x,y)(α)=F(α,x/y), 1/k) + O(x^(1/(k+1))*y^(-1/k)).

[note: the printed closing parenthesis after x/y is extraneous; the intended third argument appears to be 1/k.]

## Notation

[p. 2-3] §1.1-1.2. Notation inherited from [9]. Implicit constants in O, <<, >> absolute unless specified; U≍V means U<<V and V<<U. p denotes a prime. [z]=floor(z), {z}=fractional part; c_α(t) is the periodic indicator of fractional parts in [0,α) (notation of [9], used by the counts in §2). h(n)=1/n; Θ is the unweighted empirical distribution:

(1.1) Θ_(x,y)(α)=y^(-1)*sum_(n<=y) c_α(x/n).

Simple Riesz means (R,λ_n) with λ_n=1 for n<=y and 0 otherwise; positive Toeplitz weights a_n(y)=1/y for n<=y, 0 for n>y. Φ_(x,y)(α)=sum_n a_n(y)c_α(x/n) for general weights; e(t)=exp(2πit) (notation inherited from [9]).

(1.2) F(α,ξ,σ) = 0 if α<=0; 1 if α>=1; if 0<α<1, σ>0, then θ(α,ξ)*(1-ξ^σ*([ξ]+α)^(-σ)) + ξ^σ*sum_(k>ξ) (k^(-σ)-(k+α)^(-σ)); if 0<α<1, σ=0, then α.

(1.3) θ(α,ξ)=1 if (ξ-α,ξ] intersect N != empty, else 0.

(1.4) F(α,ξ)=F(α,ξ,1).

(1.7) Δ(x)=sum_(n<=x) d(n)-x*log x-(2γ-1)*x; d is the divisor function, γ Euler's constant.

(1.5) Δ(x)=2*x^(1/2)*int_0^1 (Θ_(x,x^(1/2))(α)-α) dα+O(1).

(1.6) Δ(x)=x*int_0^1 (Θ_(x,x)(α)-F(α,1)) dα+O(1).

[p. 5-6] Dickman's function G (1.18), decreasing; by references in [7],

(1.20) 0<G(u)<=Γ(u+1)^(-1),

(1.21) int_0^inf G(u) du=e^γ.

(1.22) G(u)=1-log u (1<u<=2).

(1.23) G(u)=1-log u+int_2^u log(v-1)*dv/v (2<v<=3).

[note: (1.23) prints v rather than u in the range.]

[p. 6] §1.3. Logarithmic density and divisor-sum error:

(1.24) θ_(x,y)(α)=(log y)^(-1)*sum_(n<=y) c_α(x/n)/n.

(1.c) E(x)=sum_(n<=x) σ(n)-(π^2/12)*x^2, σ(n)=sum of divisors of n.

(1.d) φ_(x,y)(α)=2*y^(-2)*sum_(n<=y) n*c_α(x/n).

(1.e) E(x)=x*(log z)*int_0^1 (θ_(x,z)(α)-α) dα+(1/2)*x^2*z^(-2)*int_0^1 (φ_(x,x/z)(α)-α) dα+O(x)+O(x^2*z^(-3)), z<=x.

For x^(1/2)<=z<=x this reduces to E(x)=x*(log z)*int_0^1 (θ_(x,z)(α)-α) dα+O(x).

(1.f) E(x)=(1/2)*x^2*int_0^1 (φ_(x,x)(α)-F(α,1,2)) dα+O(x).

φ not studied in detail: behavior follows from Θ.

[p. 8] §1.4. Prime distribution:

(1.27) ϑ_(x,y)(α)=y^(-1)*sum_(p<=y) (log p)*c_α(x/p).

N(σ,T) counts zeros ρ=β+iγ of ζ with β>=σ and |γ|<=T. The exponent in Theorem 10 is c/(c+2) when

(1.29) N(σ,T)<<T^(c*(1-σ)+ε).

Density hypothesis would replace 6/11 by 1/2.

[p. 9] §1.5. Quadratic expressions from Theorems 3 and 4 of [9]:

(1.g) sum_n (sum_m a_(mn)(y)/n)^2; sum_n |sum_m (1/m)*a_(mn)(y)*(1-e(αm))|^2.

[note: first expression prints 1/n, while (7.7) uses 1/m.] These need not behave like sum_n a_n(y)^2: replacing the quadratic forms by that sum in [9], Theorem 4, can lose a factor loglog y.

[p. 17-18] Λ von Mangoldt, π(x) prime counting, R(x)=π(x)-li x; ψ(X,Y)=number of positive integers <=X with no prime factor >Y; sum' in §4 restricts to such integers (Y=n). In (4.7) the source uses Ψ for ψ.

[p. 19-20] B(u)={u}-1/2.

[p. 20-21] (6.1) ϑ(X)=sum_(p<x) log p. [note: argument uppercase X, cutoff lowercase x as printed.]

(6.6) Ψ(x)=sum_(n<=x) Λ(n).

In §6, sum over ρ means nontrivial complex zeros of ζ grouped in conjugate pairs, i.e. limit of sums over |γ|<=T as T->inf. RH = Riemann hypothesis. C_i are positive constants as used in the paper.

## Proofs

[p. 10] §2.1. Lemma 1. Define b(z)={z}-1/2 for z not in Z, b(z)=0 for z in Z. Suppose u<w, f(v)>0 and twice differentiable on u<=v<=w, f''(v) nonzero and of constant sign; on this interval 0<λ<=f'(v)<=μ. Let real ρ>1, ρ>λ^(-3) and ρ>=|f''(v)|^(-1)*(1+f'(v)^2)^(3/2) for u<=v<=w. N counts integer pairs u<=m<=w, 0<=n<=f(m), assigning weight 1/2 if m=u, m=w, n=0 or n=f(m). Then

(2.a) N=int_u^w f(u) du-b(w)*f(w)+b(u)*f(u)+O(ρ^(2/3)*μ).

- Lemma follows from [4], Satz 566.

[p. 10-13] §2.2. Theorem 1.
- Define six integer-pair regions:
  - S_1: x/y<m<=x^(1/3), x/(m+α)<n<=x/m.
  - S_2: x^(1/2)<m<=x^(2/3), x/(m+α)<n<=x/m.
  - S'_2: x/y<m<=x^(2/3), x/(m+α)<n<=x/m.
  - S_3: x/(x^(1/2)+α)<m<=x^(2/3), x/m-α<n<=x/m, x^(1/3)<n<=x^(1/2).
  - S'_3: x/(x^(1/2)+α)<m<=x^(2/3), x/m-α<n<=x/m, x/y<n<=x^(1/2).
  - S_4: m<=x^(1/3), x/m-α<n<=x/m, x^(2/3)<n<=x.
- Count by (1.1), with |S| the number of elements of S:

(2.1) Θ_(x,y)(α)=([x/y]-[x/y-α])*([y]-x/([x/y]+α))+sum_(j=1..4) M_j.

[note: (2.1) is printed without factor y on the left and without flooring the second quotient; compare (1.1).]

(2.2) M_1=|S_1| if x^(2/3)<y<=x, 0 if y<=x^(2/3).

(2.3) M_2=|S_2| if x^(1/2)<y<=x; |S'_2| if x^(1/3)<y<=x^(1/2); 0 if y<=x^(1/3).

(2.4) M_3=|S_3| if x^(2/3)<y<=x; |S'_3| if x^(1/2)<y<=x^(2/3); 0 if y<=x^(1/2).

(2.5) M_4=|S_4| if x^(1/3)<y<=x; 0 if y<=x^(1/3).

- First x^(2/3)<y<=x; (2.2),(2.5) give

(2.6) M_1=sum_(x/y<m<=x^(1/3)) α*x/(m*(m+α))+O(x^(1/3)), |M_4|<=x^(1/3).

- For x^(1/2)<=m<=x^(2/3), O(1) integers n satisfy x/(m+α)<n<=x/m; the number of pairs with n(m+α)=x or mn=x is <<x^ε. Boundary half-weight denoted by primes on sums; by (2.3),

(2.7) M_2=M'_2+O(x^ε), M'_2=sum'_(x^(1/2)<=m<=x^(2/3)) sum'_(x/(m+α)<=n<=x/m) 1.

- At most one integer n in each of [x/(x^(2/3)+α),x^(1/3)] and [x/(x^(1/2)+α),x^(1/2)]; similarly by (2.4),

(2.8) M_3=M'_3+O(x^ε), M'_3=sum'_(x^(1/2)<=m<=x^(2/3)) sum'_(x/m-α<=n<=x/m) 1.

(2.9) M'_2=N_2(0)-N_2(α), M'_3=N_3(0)-N_3(α).

For 0<=β<=1,

(2.10) N_2(β)=sum'_(-x^(2/3)<=m<=-x^(1/2)) sum'_(0<=n<=x/(β-m)) 1.

(2.11) N_3(β)=sum'_(-x^(2/3)<=m<=-x^(1/2)) sum'_(0<=n<=x/m β) 1.

[note: (2.11) appears to omit signs in its upper limit, whereas the next displayed integral has x/u-β; transcribed as visible.]

- Apply Lemma 1 on intervals -2^(h+1)*x^(1/2)<=m<=-2^h*x^(1/2):

(2.b) N_2(β)=int_(x^(1/2))^(x^(2/3)) x/(u+β) du+b(x^(1/2))*x/(x^(1/2)+β)-b(x^(2/3))*x/(x^(2/3)+β)+O(x^(1/3)*log x).

(2.c) N_3(β)=int_(x^(1/2))^(x^(2/3)) (x/u-β) du+b(x^(1/2))*(x^(1/2)-β)-b(x^(2/3)-β)+O(x^(1/3)*log x).

[note: last boundary term of (2.c) is printed as b(x^(2/3)-β), not a product.]

- M_2=sum_(x^(1/2)<m<=x^(2/3)) α*x/(m*(m+α))+O(x^(1/3)*log x) <= (2.7),(2.9),(2.10),(2.b), replace integral by sum.
- M_3=α*(x^(2/3)-x^(1/2))+O(x^(1/3)*log x)=sum_(x^(1/3)<m<=x^(1/2)) α*x/(m*(m+α))+O(x^(1/3)*log x) <= (2.8),(2.9),(2.11),(2.c).
- sum_(j=1..4) M_j=sum_(m>x/y) α*x/(m*(m+α))+O(x^(1/3)*log x) <= (2.6) and previous two estimates; extend tail beyond x^(2/3) at cost O(x^(1/3)).
- Theorem 1 for x^(2/3)<y<=x follows from (2.1) and (1.2)-(1.4).
- x^(1/2)<y<=x^(2/3) and x^(1/3)<y<=x^(1/2) treated similarly in the paper; no details given. For y<=x^(1/3) the asserted error is trivial.

[p. 3-4] Corollaries 1.1-1.3.
- (1.9) <= (1.8) at y=x, (1.2)-(1.4).
- (1.10) <= (1.8) at y=tx, t fixed.
- (1.11) <= (1.8), F(α,x/y)=α+O(y/x) (cf. [9], Lemma 4).
- Error y/x in (1.11) can occur because of irregularity in ξ of F(α,ξ) at integers 2,3,... .

[p. 13] §3.1. Lemma 2. For nonnegative real x,X, y>=1 and 0<α<1,

(3.a) (sin πα)^4*(X-y^2)*y << int_x^(x+X) |sum_(n<=y)(c_α(u/n)-α)|^2 du << (X+y^2)*y.

- Consequence of [9], Theorems 3 and 4.

[p. 13-14] §3.2. Lemma 3. Suppose x,z,X are nonnegative real, y>=1, Y=max(z,y), 0<α<1. Then

(3.b) int_x^(x+X) |sum_(z<n<=z+y)(c_α(u/n)-α)|^2 du << (X+Y^2)*y*(log 2Y)^2.

- LHS << (X+Y^2)*sum_n (sum_(z<nm<=z+y) 1/m)^2 <= [9], Theorem 3.
- << (X+Y^2)*sum_n (sum_(z<nm<=z+y) 1/m)*log 2Y <= harmonic bound.
- << (X+Y^2)*sum_(z<q<=z+y) sum_(m|q) (1/m)*log 2Y << (X+Y^2)*y*(log 2Y)^2.

[p. 14-15] Lemma 4. Under Lemma 3 hypotheses,

(3.c) int_x^(x+X) sup_(0<=v<=y) |sum_(z<n<=z+v)(c_α(u/n)-α)|^2 du << (X+Y^2)*y*(log 2Y)^4.

- Menchov [5]-Rademacher [8] technique: restrict to v=y*sum_(r=0..k) ε_r*2^(-r), ε_r in {0,1}, k=[log y/log 2].
- m_r=m_r(v)=sum_(j=0..r-1) ε_j*2^(r-j), m_0=0; m_r<2^r, y>=2^r, m_(r+1)*2^(-r-1)=m_r*2^(-r)+ε_r*2^(-r), y*m_(k+1)*2^(-k-1)=v.
- Choose v=v(u) attaining supremum. Supremum of the absolute partial sum <= sum_(r=0..k) |sum_(z+y*m_r*2^(-r)<n<=z+(m_r+ε_r)*y*2^(-r))(c_α(u/n)-α)|.

(3.1) int_x^(x+X) sup_(0<=v<=y) |sum_(z<n<=z+v)(c_α(u/n)-α)|^2 du << (log 2Y)*int_x^(x+X) sum_(r=0..k) |sum_(z+y*m_r*2^(-r)<n<=z+y*(m_r+1)*2^(-r))(c_α(u/n)-α)|^2 du.

- RHS of (3.1) is bounded by the sum over all dyadic intervals:

(3.2) << (log 2Y)*sum_(r=0..k) sum_(m=0..2^r-1) int_x^(x+X) |sum_(z+y*m*2^(-r)<n<=z+y*(m+1)*2^(-r))(c_α(u/n)-α)|^2 du.

- (3.2) << (log 2Y)*sum_(r=0..k) 2^r*(X+Y^2)*y*2^(-r)*(log 2Y)^2 << (X+Y^2)*y*(log 2Y)^4 <= Lemma 3 (constant factors in Y harmless).

[p. 15-16] §3.3. Theorem 2.
- liminf_(x->inf) (y(2x)-y(x))/y(x)<=1; otherwise y(x)>>x, contrary to y=o(x). Thus S unbounded:

(3.3) S={x>1:(y(2x)-y(x))/y(x)<=2}.

(3.4) inf_(x<=u<=2x) |sum_(n<=y(u))(c_α(u/n)-α)/y(u)|^2 <= 1/(x*y(x)^2)*int_x^(2x) |sum_(n<=y(u))(c_α(u/n)-α)|^2 du << (x+y(2x)^2)/(x*y(x)^2)*y(2x)*(log(2*y(2x)))^4.

- If S contains unbounded S* with

(3.5) y(2ξ)<=ξ*(log ξ)^(-5) for ξ in S*,

  then liminf_(x->inf)|sum_(n<=y(x))(c_α(x/n)-α)/y(x)|=0 <= (3.3)-(3.5), y->inf. Thus the assumed limit is α.
- Otherwise there is x_0>1 with

(3.6) y(2x)>x*(log x)^(-5) for x in S, x>x_0.

- lim_(x->inf, x in S) Θ_(2x,y(2x))(α)=α <= Corollary 1.3 and (3.6). Again the assumed limit equals α.

[p. 16] §3.4. Theorem 3.
- (sin πα)^4*X*y(x) << int_x^(x+X) |sum_(n<=y(x))(c_α(u/n)-α)|^2 du << X*y(x) <= Lemma 2, (1.14).
- int_x^(x+X) |sum_(y(x)<n<=y(u))(c_α(u/n)-α)|^2 du << δ*X*y(x) <= Lemma 4 with z=y(x), y=y(x+X)-y(x), (1.12)-(1.14). If the increment is <1, the corresponding possible single term is absorbed for large x.
- For δ sufficiently small in terms of α, by the two bounds and y(u) comparable to y(x),

(3.d) (sin πα)^4*X/y(x) << int_x^(x+X) |Θ_(u,y(u))(α)-α*[y(u)]/y(u)|^2 du << X/y(x).

- (1.15) follows for x>x_0(α) <= floor normalization error O(1/y(u)), y(x)->inf.

[p. 5] Corollary 3.1.
- Apply Theorem 3 with y(u)=u^β, X=δ_1(α)*x*(log x)^(-4), 0<β<1/2; (1.12)-(1.14) hold for x>x_1(β) and δ_1 sufficiently small.
- (1.16) <= (1.15); (1.17) <= a point in the interval attaining at least a constant multiple of the mean square.

[p. 16-17] §3.5. Theorem 7.
- int_x^(2x) |sum_(n<=y(x)) (c_α(u/n)-α)/n|^2 du << x <= [9], Theorem 3.
- Split at y(x), use harmonic bound for y(x)<n<=y(u), then

(3.7) inf_(x<=u<=2x) |sum_(n<=y(u)) (c_α(u/n)-α)/(n*log y(u))|^2 <= 1/(x*(log y(x))^2)*int_x^(2x) |sum_(n<=y(u)) (c_α(u/n)-α)/n|^2 du << (log y(x))^(-2)*(1+log(y(2x)/y(x)))^2.

- If y(2x)/y(x) bounded on unbounded set of x>1, (3.7) gives a subsequence tending to α (harmonic normalization).
- Otherwise

(3.8) y(x)>>x.

- Limit α <= (3.8) and Theorem 6.

[p. 17-18] §4. Theorems 4 and 8.
- Construct x_n,y_n:

(4.1) x_n=exp(sum_(r=1..n) Λ(r)),

(4.2) y_n=(log x_n)^u.

- PNT gives

(4.3) sum_(m<=y_n) c_α(x_n/m)=sum_(m<=n^u)c_α(x_n/m)+O(n^u/log n)>=sum'_(m<=n^u)c_α(x_n/m)+O(n^u/log n).

- For m counted by sum' and not dividing x_n there exists p^k|m with k>=2, p>n^(1/k); number of such m <= sum_(p,k:k>=2,p>n^(1/k)) n^u*p^(-k) << n^(u-1/2).
- c_α(x_n/m)=1 for m|x_n, 0<α<1; hence

(4.4) sum_(m<=y_n)c_α(x_n/m)>=sum'_(m<=n^u)1+O(n^u/log n).

- de Bruijn [1]:

(4.5) ψ(Y^u,Y)=G(u)*Y^u+O(Y^(u-1)*(u+1)^2*max_(2<=x<=Y)|R(x)|), uniformly Y>=2, u>=0.

- Theorem 4 <= (4.4),(4.5),(4.2), y_n~n^u.
- For Theorem 8 similarly sum_(m<=y_n)c_α(x_n/m)/m >= sum'_(m<=n^u)c_α(x_n/m)/m + O(1/log n).
- sum'_(m<=n^u,m not dividing x_n) 1/m << sum_(p,k:k>=2,p>n^(1/k)) sum_(m<=n^u/p^k) 1/(m*p^k) << n^(-1/2)*log n.
- Thus

(4.6) sum_(m<=y_n)c_α(x_n/m)/m>=sum'_(m<=n^u)1/m+O(1/log n).

- Partial integration gives

(4.7) sum'_(m<n^u) 1/m = n^(-u)*Ψ(n^u,n)+(log n)*int_0^u n^(-w)*Ψ(n^w,n) dw.

[note: upper bound m<n^u printed in (4.7), versus <= elsewhere; Ψ here is the smooth-number count ψ in (4.5), not the Mangoldt sum of §6.]
- Theorem 8 <= (4.5),(4.6),(4.7), divide by log y_n~u*log n.

[p. 5,7] Theorems 5 and 9.
- Theorem 5 <= Theorem 2 forces any limit at y=(log x)^u to be α, contradicted by Theorem 4 when α<G(u).
- Theorem 9 <= Theorems 7 and 8 by the same reasoning.
- For u>1, G(u)<=Γ(1+u)^(-1)<1/u; int_0^u G(v)dv>1 and tends to e^γ <= (1.20),(1.21).

[p. 18-20] §5. Theorem 6.
- Let

(5.1) 0<β<1,

(5.2) M_β=[x/y-β],

(5.3) S(β)=sum_(M_β<m<=x-β) sum_(n<=x/(m+β)) 1/n.

(5.4) θ_(x,y)(α)*log y=S(0)-S(α)+(M_0-M_α)*sum_(n<=y)1/n.

(5.5) N=[x^(1/2)].

- Hyperbola decomposition of (5.3) for N>=M_β:

(5.a) S(β)=sum_(M_β<m<=N)(log(x/(m+β))+γ+O(m/x))+sum_(n<=n/(N+β)) (1/n)*([x/n-β]-N).

[note: the upper limit of the second sum prints n/(N+β), inconsistent with subsequent x/(N+α); retained.]

- Also holds for N<M_β with convention sum_(M_β<m<=N)=-sum_(N<m<=M_β).
- Using B(u)={u}-1/2, subtract to get

(5.b) S(0)-S(α)=sum_(M_0<m<=N)log(1+α/m)-(M_0-M_α)*log(x/(M_0+α))+O(1)+sum_(n<=x/N)x/n^2-sum_(n<=x/(N+α))(x/n^2-α/n)-(1/2)*sum_(x/(N+α)<n<=x/N)1/n-sum_(n<=x/N)B(x/n)/n+sum_(n<=x/(N+α)) B(x/n-α)/n.

- From (5.4), estimate harmonic sums:

(5.6) θ_(x,y)(α)*log y=(M_0-M_α)*log(y*(M_0+α)/x)+α*log(N/M_0)+O(1)+α*log(x/(N+α))-T(0)+T(α),

(5.7) T(β)=sum_(n<=x^(1/2)) B(x/n-β)/n.

- α<=1+(α-1)*y/x<=(y/x)*(M_0+α)<2 and y/2<x*N/(M_0*(N+α))<=x/[x/y]<=2y <= (5.2).
- Hence (5.6) reduces to

(5.8) θ_(x,y)(α)*log y=α*log y+O(1)+T(α)-T(0).

- T(β)<<(log x)^(2/3) <= trivial modification of [11], Satz 3.2.2, p.98; divide (5.8) by log y for (1.25).

[p. 20-21] §6.1. Lemma 5. N(σ,T) counts zeros ρ=β+iγ of ζ with β>=σ, |γ|<=T. Suppose positive B,C, C>=2 satisfy

(6.2) N(σ,T)<<T^(C*(1-σ))*(log T)^B (T>=2).

Then whenever x>=4, x^(ε-2/C)<θ<=1,

(6.3) int_x^(2x)|ϑ(u+uθ)-ϑ(u)-uθ|^2 du << θ^2*x^3*exp(-C_1*(log x/loglog x)^(1/3)),

with suitable C_1>0 depending at most on ε. Under RH instead, x>=4,

(6.4) int_x^(2x)|ϑ(u+uθ)-ϑ(u)-uθ|^2 du << θ*x^2*(log(2/θ))^2, uniformly 0<θ<=1.

- Essentially Selberg [10]; here uniform also near θ=1, whereas Selberg apparently requires θ<=x^(-C_1); slightly weaker when θ<=x^(-C_1), 0<C_1<1, than Selberg's

(6.5) int_0^(θ^(-1/C_1)) |ϑ(u+uθ)-ϑ(u)-uθ|^2*u^(-2) du << θ*(log(2/θ))^2.

- Moreno [6] noted (6.3) for C=5/2 with ϑ replaced by Ψ, giving a weaker result for ϑ.

[p. 21-25] Proof of Lemma 5.
- Average a wider interval:

(6.7) int_x^(2x)(Ψ(u+θu)-Ψ(u)-θu)^2 du <= int_1^2 int_(xv/2)^(2xv)(Ψ(u+θu)-Ψ(u)-θu)^2 du dv.

- Explicit formula [3], Theorem 29, y>=2:

(6.a) sum'_(n<=y) Λ(n)=y-sum_ρ y^ρ/ρ-ζ'(0)/ζ(0)-(1/2)*log(1-y^(-2)),

  with half weight Λ(y)/2 if y in Z; zero sum boundedly convergent ([3], p.80).
- Subtraction and square give

(6.8) int_(xv/2)^(2xv)(Ψ(u+θu)-Ψ(u)-θu)^2 du << int_(xv/2)^(2xv)|sum_ρ (((1+θ)^ρ-1)/ρ)*u^ρ|^2 du+int_(xv/2)^(2xv) (log(1-((1+θ)^2-1)/(u^2*(1+θ)^2-1)))^2 du.

(6.9) int_(xv/2)^(2xv)|sum_ρ (((1+θ)^ρ-1)/ρ)*u^ρ|^2 du = sum_(ρ_1,ρ_2) (((1+θ)^ρ_1-1)/ρ_1)*(((1+θ)^conj(ρ_2)-1)/conj(ρ_2))*((2^(1+ρ_1+conj(ρ_2))-2^(-1-ρ_1-conj(ρ_2)))/(1+ρ_1+conj(ρ_2)))*(xv)^(1+ρ_1+conj(ρ_2)).

(6.10) int_(xv/2)^(2xv) (log(1-((1+θ)^2-1)/(u^2*(1+θ)^2-1)))^2 du << θ^2*x^(-3).

- [3], Theorem 25a:

(6.11) N(0,T+1)-N(0,T)<<log T (T>=1).

- (6.9) double sum absolutely and uniformly convergent on v in [1,2] <= (6.11); integrate termwise. By (6.7)-(6.10),

(6.12) int_x^(2x) (Ψ(u+θu)-Ψ(u)-θu)^2 du << θ^2*x^(-3)+Σ_1,

where Σ_1=sum_(ρ_1,ρ_2) (((1+θ)^ρ_1-1)/ρ_1)*(((1+θ)^conj(ρ_2)-1)/conj(ρ_2))*((2^(1+ρ_1+conj(ρ_2))-2^(-1-ρ_1-conj(ρ_2)))/(1+ρ_1+conj(ρ_2)))*((2^(2+ρ_1+conj(ρ_2))-1)/(2+ρ_1+conj(ρ_2)))*x^(1+ρ_1+conj(ρ_2)).
- |z_1*z_2|<<|z_1|^2+|z_2|^2 gives Σ_1<<sum_(ρ_1,ρ_2) x^(1+2β_1)*min(θ^2,γ_1^(-2))*(1+|γ_1-γ_2|)^(-2).
- Sum over ρ_2 using (6.11) and symmetry:

(6.13) Σ_1<<sum_(ρ:γ>0,β>=1/2) x^(1+2β)*min(θ^2,γ^(-2))*log γ.

- RH gives Σ_1<<x^2*sum_(0<γ<=θ^(-1)) θ^2*log γ+x^2*sum_(γ>θ^(-1)) (log γ)/γ^2<<θ*x^2*(log(2/θ))^2 <= (6.11),(6.13).
- (6.4) for Ψ <= (6.12).
- Transfer to ϑ via prime-power difference: for y>=1, y not in Z,

(6.b) Ψ(y)-ϑ(y)-y^(1/2)+1 = (1/(2πi))*lim_(T->inf) int_(1/2-iT)^(1/2+iT) (-ζ'(2s)/ζ(2s)-1/(2s-1)+sum_p (log p)/(p^s*(p^(2s)-1)))*y^s/s ds.

- Define

(6.c) Δ(v,θ)=(Ψ(e^v*(1+θ))-Ψ(e^v)-ϑ(e^v*(1+θ))-ϑ(e^v)-e^(v/2)*(1+θ)^(1/2)+e^(v/2))*e^(-v/2),

(6.d) F(t)=-ζ'(1+2it)/ζ(1+2it)-1/(2iT)+sum_p (log p)/(p^(1/2+it)*(p^(1+2it)-1)).

[note: source prints minus before ϑ(e^v), and T rather than t in 1/(2iT); kept.]
- Plancherel and F bound:

(6.e) int_0^inf |Δ(v,θ)|^2 dv << int_(-inf)^inf |F(t)|^2/(1+|t|)^2 * |(1+θ)^(1/2+it)-1|^2 dt << int_(-inf)^inf (log(1+|t|))^2*min(θ^2,(1+|t|)) dt << θ*(log(2/θ))^2.

[note: print has (1+|t|) without negative exponent in min; incompatible with last bound.]
- int_x^(2x) (u^(1/2)*(1+θ)^(1/2)-u^(1/2)) du << θ^2*x^2 (printed without square) gives the transfer of (6.4) to ϑ together with (6.e). [note: square appears missing in integral.]
- Alternative: ϑ(x)=sum_k μ(k)*Ψ(x^(1/k)), μ Möbius, but complications for (6.3).
- For (6.3), by (6.11), sum_(ρ:γ>x^4) x^(1+2β)*(log γ)/γ^2<<1. Hence

(6.14) Σ_1<<1+x*(θ^2*log(2/θ)*Σ_2+Σ_3),

where Σ_2=sum_(ρ:0<γ<=θ^(-1),β>=1/2) x^(2β),

(6.15) Σ_3=sum_(ρ:θ^(-1)<γ<=x^4,β>=1/2) x^(2β)*γ^(-2)*log γ.

(6.16) Σ_2=x*N(1/2,θ^(-1))+2*int_(1/2)^1 x^(2u)*(log x)*N(u,θ^(-1)) du.

- [11], p.226, (2):

(6.17) N(σ,x^4)=0 whenever σ>=1-C_3*(log x)^(-2/3)*(loglog x)^(-1/3).

- Split (6.16) at 1-1/C using (6.2),(6.11),(6.17):
  Σ_2<<x*θ^(-1)*log(2/θ)+2*int_(1/2)^(1-1/C) x^(2u)*(log x)*θ^(-1)*log(2/θ) du+2*int_(1-1/C)^(1-C_2*(log x)^(-2/3)*(loglog x)^(-1/3)) x^(2u)*(log x)*θ^(-C*(1-u))*(log(2/θ))^B du.
- x^2*θ^C>=x^(Cε)>1 by hypothesis, giving

(6.18) Σ_2<<x^(2-2/C)*θ^(-1)*log(2/θ)+x^2*(log x)^(B+1)*exp(C_2*(C*log(1/θ)-2*log x)/((log x)^(2/3)*(loglog x)^(1/3)).

- Likewise using (6.16),(6.11),(6.17),(6.2),
  Σ_3<<sum_(ρ:θ^(-1)<γ<x^4,β>1/2)(x^(2β)-x)*((log γ)/γ^2-4*log x/x^8)+(log x)^2/x^2+θ*x*(log(2/θ))^2
  <<θ*x*(log(2/θ))^2+int_(1/2)^1 int_(θ^(-1))^(x^4) x^(2u)*(2*log x)*N(u,t)*(log t)/t^3 dt du
  <<θ*x^(2-2/C)*(log(2/θ))^2+x^2*(log x)^(B+2)*exp(C_2*(C*log(1/θ)-2*log x)/((log x)^(2/3)*(loglog x)^(1/3)).
- (6.3) for Ψ <= (6.12),(6.14),(6.18) and this Σ_3 estimate; transfer to ϑ as for (6.4).

[p. 25] §6.2. Lemma 6. Let real 0<=h<=x. If (6.2) holds,

(6.19) int_x^(2x)(ϑ(u+h)-ϑ(u)-h)^2 du << h^2*x*exp(-C_1*(log x/loglog x)^(1/3))

whenever x^(ε-2/C+1)<h<=x and x>=3. On RH,

(6.20) int_x^(2x)(ϑ(u+h)-ϑ(u)-h)^2 du << h^2*x*(log(2x/h))^2, uniformly in h.

[note: h^2 is printed in (6.20); (6.4) and (6.21) in fact lead to an h factor, as is used for (6.23).]

[p. 25-26] Proof of Lemma 6.
- Suffices h<=x/6; take 2h<=v<=3h, x<=u<=2x, hence h<=v-h<=2h and x<=u+h<=3x.
- (ϑ(u+h)-ϑ(u)-h)^2 << (ϑ(u+v)-ϑ(u)-v)^2+((ϑ(u+v)-ϑ(u+h))-(v-h))^2.
- Substitute w=θu for h<=w<=3h; h/(3x)<=h/u<=θ<=3h/u<=3h/x<=1/2.
- h*int_x^(2x)(ϑ(u+h)-ϑ(u)-h)^2 du << int_x^(3x) int_h^(3h)(ϑ(u+w)-ϑ(u)-w)^2 dw du << x*int_x^(3x) int_(h/(3x))^(3h/x)(ϑ(u+uθ)-ϑ(u)-θu)^2 dθ du.
- Integrand continuous except on set of zero content on [x,3x] times [h/(3x),3h/x]; interchange integrations:

(6.21) int_x^(2x)(ϑ(u+h)-ϑ(u)-h)^2 du << (x/h)*int_(h/(3x))^(3h/x) int_x^(3x)(ϑ(u+θu)-ϑ(u)-θu)^2 du dθ.

- (6.20) follows from (6.4) as stated.
- (6.19) trivial if x<=3^(2/ε); otherwise h>=3*x^(ε/2+1-2/C), so (6.3) applies in (6.21) (with ε/2), giving (6.19).

[p. 26-27] Lemma 7. Suppose (6.2). Then

(6.22) int_x^(2x) max_(0<=v<=h)|ϑ(u+v)-ϑ(u)-v|^2 du <<_ε h^2*x*exp(-C_4*(log x/loglog x)^(1/3))

whenever x^(ε-2/C+1)<h<=x and x>=3. Moreover on RH,

(6.23) int_x^(2x) max_(0<=v<=h)|ϑ(u+v)-ϑ(u)-v|^2 du << h*x*(log x)^4

whenever 0<=h<=x.
- Follows from Lemma 6 by the same maximal dyadic decomposition as Lemma 4 from Lemma 3. [omitted: details not supplied in the source, p.27.]

[p. 27-29] §6.3. Theorem 10.
- Here sum' omits m<[x/y]; m=[x/y] counted only if x<y*([x/y]+α), with x/[x/y] replaced by y where appropriate.
- From (1.27),

(6.24) y*ϑ_(x,y)(α)=sum'_(m<=x^(1/2)) sum_(x/(m+α)<p<=x/m) log p+sum_(p<=x^(1/2)) sum_(x-αp<mp<=x) log p-sum_(m<=x^(1/2)) sum_(x/(m+α)<p<=x^(1/2)) log p.

- Second double sum O(x^(1/2)), third O(log x); hence y*ϑ_(x,y)(α)=sum'_(m<=x^(1/2))(ϑ(x/m)-ϑ(x/(m+α)))+O(x^(1/2)).
- By (1.2),

(6.25) y*(ϑ_(x,y)(α)-F(α,x/y))=sum'_(m<=x^(1/2))(ϑ(x/m)-ϑ(x/(m+α))-α*x/(m*(m+α)))+O(x^(1/2)).

- Suppose

(6.26) 0<δ<1, 0<=u-x/(m+α)<=δ*x*α/(m*(m+α)).

- Then

(6.27) ϑ(x/m)-ϑ(x/(m+α))-α*x/(m*(m+α))=ϑ(x/m)-ϑ(u)-(x/m-u)+O((δ*x/m^2+1)*log x).

- Let

(6.28) X=(1+δ)^k for nonnegative integer k,

(6.29) X^2<=x.

- Average (6.27) on the small u intervals, then sum m:

(6.30) sum'_(X<m<=X+δX)|ϑ(x/m)-ϑ(x/(m+α))-α*x/(m*(m+α))| << X^2/(δ*x)*int_(x/(X+δX+1))^(x/X) sup_(v<=x*X^(-2))|ϑ(u+v)-ϑ(u)-v| du+sum'_(X<m<=X+δX)(δ*x/m^2+1)*log x.

- On RH, by (6.23),(6.30) and Schwarz, LHS of (6.30) << X^2/(δ*X)*((δ*x/X)*(x/X^2)*(x/X)*(log x)^4)^(1/2)+sum'_(X<m<X+δX)(δ*x/m^2+1)*log x. [note: denominator δX rather than δx as printed in this bound; compare (6.30).]
- Sum over X as in (6.28),(6.29): sum'_(m<=x^(1/2))|ϑ(x/m)-ϑ(x/(m+α))-α*x/(m*(m+α))| << x^(1/2)*δ^(-3/2)*(log x)^3+δ*y*log x+x^(1/2)*log x.
- Choose δ=y^(-2/5)*x^(1/5)*(log x)^(4/5), consistent with (6.26); (6.25) gives

(6.f) ϑ_(x,y)(α)=F(α,x/y)+O(y^(3/5)*x^(1/5)*(log x)^(9/5)), whenever y>x^(1/2)*(log x)^2.

[note: error printed with y^(3/5) rather than y^(-2/5), despite normalization by y in (6.25).]
- Return to (6.2). For X<=x^(2/(C+2)-ε), by (6.30), Schwarz and Lemma 7, LHS of (6.30) << X^2/(δ*x)*((δ*x/X)*(x^2/X^4)*(x/X)*exp(-C_5*(log x/loglog x)^(1/3)))^(1/2)+sum_(X<m<=X+δX)(δ*x/m^2+1)*log x.
- Sum over X in (6.28),(6.29) (trivial bound above the X threshold):

(6.g) sum'_(m<x^(1/2)) |ϑ(x/m)-ϑ(x/(m+α))-α*x/(m*(m+α))| << sum_(x^(2/(C+2)-ε)<m<=x^(1/2)) (x/m^2+1)*log x + y*δ^(-3/2)*exp(-C_6*(log x/loglog x)^(1/3))+(δ*y+x^(1/2))*log x.

- Choose δ=exp(-(1/2)*C_6*(log x/loglog x)^(1/3)); Huxley [2] gives (6.2) with C=12/5, so C/(C+2)=6/11; (6.25),(6.g) give Theorem 10.

[p. 8-9] Consequences of Theorem 10 and [9].
- Partial summation under Theorem 10 hypotheses gives

(1.30) sum_(p<=y)c_α(x/p)=(y/log y)*F(α,x/y)+int_2^y F(α,x/v)/(log v)^2 dv+O(y*exp(-C(ε)*(log x/loglog x)^(1/3))).

[note: numerator of integral printed without v; compare partial summation using y*ϑ_(x,y).]
- Main terms in (1.30) combine as int_(x/y)^inf α*x/((u-(1-α)*{u})^2*log(x/(u-(1-α)*{u}))) du (as stated).
- ϑ_(x,y)(α) has no asymptotic distribution when y=(log x)^u, 0<u<=1 (stated trivial, even for all choices of λ_n).
- If 0<θ<1, y=x^θ, and ϑ_(x,y)(α) has a limit as x->inf, that limit is α <= Theorem 5 of [9]; can sharpen along lines of Theorem 2.

[p. 29-30] §7. Theorem 11.
- Define recursively

(7.1) N_1=3, N_(j+1)=prod_p p,

where primes satisfy

(7.2) p<=e^(N_j).

(7.3) D_j={n:n|N_j, log N_j<n<=N_j}.

(7.4) D=union_(j=1..inf) D_j.

- Take large j,

(7.5) y=N_j,

λ_n characteristic of D and

(7.6) a_n(y)=λ_n/(sum_(m<=y) λ_m) for n<=y, 0 for n>y.

- All elements of D are odd, by (7.1)-(7.4), according to source. [note: (7.2) includes p=2, so the oddness claim does not follow as printed.]
- Take α=1/2; Theorems 3 and 4 of [9] give

(7.7) max(0,x-y^2)*sum_(n=1..inf)(sum_(m=1..inf) a_(mn)(y)/m)^2 << int_(x_0)^(x_0+x) (Φ_(u,y)(α)-α)^2 dx << (x+y^2)*sum_(n=1..inf)(sum_(m=1..inf) a_(mn)(y)/m)^2.

- y squarefree; D intersect (log N_j,N_j] consists exactly of divisors of y in that interval by (7.1)-(7.5). Thus

(7.8) sum_(m<=y)λ_m=2^P+O(log y),

where P is the number of prime divisors of y.
- sum_(n<=y)(sum_(m<=y/n) λ_(mn)/m)^2=sum_(log y<n<=y)(sum_(mn|y) 1/m)^2+O((log y)^3)=sum_(n|y)(sum_(mn|y)1/m)^2+O((log y)^3)=2^P*prod_(p|y)(1+1/p+1/(2p^2))+O((log y)^3) <= squarefree factorization.
- (7.1),(7.2),(7.6),(7.8) give

(7.9) sum_(n=1..inf)(sum_(m=1..inf) a_(mn)(y)/m)^2 ≍ prod_(p|y)(1+p^(-1)+(1/2)*p^(-2))/(sum_(n<=y)λ_n).

- Theorem 11 follows from (7.1),(7.2),(7.5),(7.7),(7.9); product comparable to loglog y by the prime product up to e^(N_(j-1)).

## Computations

[p. 2-30] No numerical experiments, code, timings or finite computational checks reported. The lattice counting, smooth-number construction, zero-density estimates and divisor-product calculation are analytic.

## Remarks

[p. 3-4] Van der Corput trigonometric sums could improve (1.8) like the divisor problem; no detailed calculations made, and small improvements unlikely sharp. Theorem 2 suggests Θ_(x,x^ε)(α)->α for every fixed 0<ε<1. The error of size y/x in (1.11) can occur near the integers ξ=2,3,... due to F (Lemma 4 of [9]).

[p. 7] Conjecture θ_(x,y)(α)->α when loglog x=o(log y). Both Theorems 5 and 9 likely hold for every fixed u>0 with 0<α<1 in place of their respective upper bounds.

[p. 8-9] The density hypothesis would reduce 6/11 to 1/2; ε in Theorem 10 could be an explicit function of x but little point. The unweighted prime count has the same asymptotic distribution with a second-order term. The authors cannot extend the prime nonconvergence assertion from 0<u<=1 to u>1.

[p. 9-10] Theorem 11 shows possible loglog y loss in [9], Theorem 4, if quadratic forms replaced by sum_n a_n(y)^2. Deeper methods likely improve the range of y for the kth-power example (1.b).

[p. 17] In (4.3) discarded nonsmooth integers very probably contribute infinitely often as much as (α-ε)*(1-G(u)); then Theorem 5 extends to G(u)<=α<1.

[p. 25] Theorem 10 could follow directly from Lemma 5, even its Ψ version, but with more complicated argument; Lemmas 6 and 7 also of independent interest.

## Cites

[p. 18] [1] de Bruijn 1951: uniform smooth-number estimate (4.5).
[p. 29] [2] Huxley 1972: zero-density bound (6.2) with C=12/5.
[p. 21-22] [3] Ingham 1932: Theorem 29 explicit formula, p.80 bounded convergence, Theorem 25a (6.11).
[p. 10] [4] Landau 1969: Satz 566, lattice-point Lemma 1.
[p. 14] [5] Menchov 1923: maximal dyadic technique.
[p. 21] [6] Moreno 1974: (6.3) for Ψ and C=5/2; weaker bound for ϑ.
[p. 5] [7] Norton 1971: references on Dickman function properties.
[p. 14] [8] Rademacher 1922: maximal dyadic technique.
[p. 2-30] [9] Saffari and Vaughan 1976: notation and F, (2.4)-(2.5); Lemma 4 irregularity and error for F; Theorems 3-4 mean-square and maximal bounds in §3 and §7; Theorem 5 necessity of uniform prime limit.
[p. 21] [10] Selberg 1943: RH prime interval mean-square estimates, comparison (6.5).
[p. 20,24] [11] Walfisz 1963: Satz 3.2.2 p.98, sawtooth sum T(β); p.226 (2), zero-free region (6.17).
