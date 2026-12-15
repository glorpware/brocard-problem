L153 | pp 1-41 of 41 | done

# On the Brun-Titchmarsh theorem

## Results

[p. 2]

**Proposition (Brun-Titchmarsh Theorem).** Montgomery and Vaughan [17]. For positive coprime integers a,q and real x>q,

(1.a) π(x;q,a) <= (2/(1-log q/log x))*x/(φ(q)log x).

This proposition is unnumbered in the source.

[p. 3]

**Theorem 1.** There exists an effectively computable constant q_1 such that, for q>=q_1 and x>=q^8,

π(x;q,a) < 2Li(x)/φ(q).

**Theorem 2.** There exists an effectively computable constant q_2 such that, for q>=q_2 and x>=q^8,

(log q/q^(1/2))*(x/(φ(q)log x)) << π(x;q,a).

**Theorem 3.** Let ε>0. There exists an ineffective constant q_3(ε) such that, for q>=q_3(ε) and x>=q^8,

q^(-ε)*x/(φ(q)log x) << π(x;q,a).

**Theorem 4.** Assume there exists a constant η>0 such that there are no η-Siegel zeros. There exists an effectively computable constant q_4 such that, for q>=q_4 and x>=q^8,

x/(φ(q)log x) << π(x;q,a) < 2x/(φ(q)log x).

**Proposition 5.** There are fixed constants ε>0 and η>0 such that:

- If there is an η-Siegel zero ρ_1=1-λ_1/log q, there exists an effectively computable constant q_5 such that, for q>=q_5 and x>=q^7,

|ψ(x;q,a)-x/φ(q)| < (1-λ_1)x/φ(q).

[p. 4]

- If there are no η-Siegel zeros, there exists an effectively computable constant q_6 such that, for q>=q_6 and x>=q^7.999,

|ψ(x;q,a)-x/φ(q)| < (1-ε)x/φ(q).

## Notation

[p. 1-2]

- x>0 real; a,q positive integers; (a,q)=1.
- π(x;q,a)=#{p<=x : p prime, p≡a (mod q)}.
- φ(q): Euler totient.
- p: generic prime.
- χ: Dirichlet character modulo q; χ_0: principal character; bar(χ): complex conjugate; χ*: primitive character inducing χ.
- q is assumed sufficiently large throughout, even where not explicitly stated.
- η-Siegel zero: real zero ρ of a Dirichlet L-function satisfying 1-η/log q<=Re(ρ)<=1.
- Li(x): logarithmic integral.
- Λ(n): von Mangoldt function.
- θ(x;q,a): sum of log p over primes p<=x, p≡a (mod q).
- ψ(x;q,a)=sum_(n<=x,n≡a mod q) Λ(n).
- ρ=β+iγ: zero of L(s,χ); λ_ρ=(1-β)log q.
- << and O: implied-constant bounds; o: asymptotically negligible term.

[p. 2]

(1.4) θ=log q/log x.

[p. 10]

(5.1) M=log x/log q.

(5.2) ℒ=log q.

(5.3) φ_χ=1/4 if q is cube-free or ord(χ)<=log q; φ_χ=1/3 otherwise.

(5.4) Z(χ)={ρ : L(ρ,χ)=0}.

[p. 14-15]

(5.43) R-region: 𝓡={z : 1-R/log q<=Re(z)<=1, Im(z)<=R}, where R is constant, independent of x,q.

(6.1) 𝓡_m={z : 1-R/ℒ<=Re(z)<=1, (m-1/2)/ℒ<=|Im(z)|<=(m+1/2)/ℒ}.

- χ^(1),χ^(2),... enumerate nonprincipal characters modulo q.
- For each pair (j,m) with a zero of L(s,χ^(j)) in 𝓡_m, choose ρ^(j,m) with greatest real part.

(6.2) ρ^(j,m)=β^(j,m)+iγ^(j,m), 1-β^(j,m)=λ^(j,m)/log q, γ^(j,m)=ν^(j,m)/log q.

- ρ_1: zero of prod_χ L(s,χ) in 𝓡 with greatest real part.
- χ_1: character corresponding to ρ_1.
- ρ_2: zero of prod_(χ!=χ_1,bar(χ_1)) L(s,χ) in 𝓡 with greatest real part.
- ρ'_1: zero of L(s,χ_1) in 𝓡 with greatest real part other than ρ_1 or bar(ρ_1); if ρ_1 is not simple, set ρ'_1=ρ_1.
- λ_1,λ'_1,λ_2: corresponding scaled real-part deficits.
- Assume all three special zeros exist; otherwise the argument is simpler and stronger.

[note: (5.43) prints Im(z)<=R without an absolute value, although (5.37) bounds the magnitude of the imaginary part. Equation (6.1) uses |Im(z)| with m ranging over Z, whereas the subsequent arguments use rectangles centred at signed heights m/ℒ. Both formulas are retained as printed.]

## Proofs

### 1. Introduction

[p. 1]

- Walfisz [23], based on Siegel: for each fixed N>0, uniformly for q<=(log x)^N and (a,q)=1, as x->inf,

(1.1) π(x;q,a) ~ x/(φ(q)log x).

- GRH gives (1.1) uniformly for q<=x^(1/2-δ), any fixed δ>0.
- Montgomery [16] conjectures (1.1) uniformly for q<=x^(1-δ).
- Without improvements concerning zeros of Dirichlet L-functions, the author describes the limiting attainable bounds for bounded log x/log q as

(1.2) o(x/(φ(q)log x)) <= π(x;q,a) <= 2x/(φ(q)log x).

- Linnik [14,15]: an absolute L>0 exists such that x>q^L and sufficiently large q imply a prime <=x in every reduced residue class modulo q.
- Xylouris [25]: L=5.2 admissible, the best result cited at the time of writing.

[p. 2]

- Titchmarsh [22], by Brun's sieve:

(1.3) π(x;q,a) << x/(φ(q)log(x/q)), q<x.

- Montgomery-Vaughan [17], by the large sieve: Proposition (1.a).
- Earlier improvements, with θ from (1.4):

(1.5) π(x;q,a) <= (C+o(1))*x/(φ(q)log x),

where C is

  (2-((1-θ)/4)^6)/(1-θ),  2/3<=θ;
  8/(6-7θ),               9/20<=θ<=2/3;
  16/(8-3θ),              θ<=9/20.

- These improve C=2/(1-θ), but C>2 for θ>0.
- This paper establishes C=2 for θ<=1/8 and sufficiently large q.

[note: (1.2) describes the author's target/limitation, not an already established unconditional estimate throughout the range of bounded log x/log q.]

### Theorems 1-4 from Proposition 5

[p. 3-4]

- Analytic approach: replace direct sieve counting by estimates of weighted sums over zeros of Dirichlet L-functions.
- Unlike Linnik's least-prime problem, whose smoothing primarily involves zeros ρ=1+O(1/log q), counting with the characteristic function of [0,x] requires zeros with γ<<1.
- Proposition 5 suffices by partial summation.
- For any constant 7<=A<8:

(3.1) π(x;q,a)=θ(x;q,a)/log x+int_2^x θ(t;q,a)/(t log^2 t) dt
=θ(x;q,a)/log x+int_(q^A)^x θ(t;q,a)/(t log^2 t) dt+int_(q^2)^(q^A) θ(t;q,a)/(t log^2 t) dt+int_2^(q^2) θ(t;q,a)/(t log^2 t) dt.

(3.2) θ(t;q,a)<=(log t)π(t;q,a)<<t/φ(q), q^2<=t<=q^A <= Brun-Titchmarsh.

(3.3) θ(t;q,a)<=t log t, t<=q^2 <= trivial bound.

(3.a) θ(x;q,a)=ψ(x;q,a)+O(x^(1/2)).

- Uniformly for x>=q^8 and 7<=A<=8, combine (3.1)-(3.a):

(3.4) π(x;q,a)=ψ(x;q,a)/log x+int_(q^A)^x ψ(t;q,a)/(t log^2 t) dt+O(x^(1/2)+q^A/φ(q)).

(3.5) |π(x;q,a)-Li(x)/φ(q)| <= |ψ(x;q,a)-x/φ(q)|/log x
+int_(q^A)^x |ψ(t;q,a)-t/φ(q)|/(t log^2 t) dt
+O(x^(1/2)+q^A/φ(q)).

#### Case with an η-Siegel zero

[p. 4]

- Choose A=7.
- Proposition 5 gives, uniformly for q>=q_6 and x>=q^8,

(3.6) |π(x;q,a)-Li(x)/φ(q)|
<= (1-λ_1)x/(φ(q)log x)+int_(q^7)^x (1-λ_1)/(φ(q)log^2 t) dt+O(x^(1/2)+q^7/(φ(q)log x))
<= (1-λ_1)Li(x)/φ(q)+O(x/(qφ(q)log x)).

(3.b) λ_1 >> log q/q^(1/2), effectively computable implied constant <= Pintz [20], Theorem 3.

- Consequently, for sufficiently large q and x>=q^8,

(3.7) x log q/(q^(1/2)φ(q)log x)
<< λ_1 Li(x)/(2φ(q)log x)
<= π(x;q,a)
<= (2-λ_1)Li(x)/φ(q)
<= 2Li(x)/φ(q).

- All constants effectively computable.

[note: (3.6) refers to q_6 although the exceptional-zero clause of Proposition 5 uses q_5. The errors in (3.6) are sharper than those explicitly displayed in (3.5). Equation (3.7) contains an additional log x in the denominator of its middle lower-bound expression; this is inconsistent with (3.b) and Li(x)~x/log x. Its upper bound also does not display the additive error of (3.6). Retained as printed.]

[p. 5]

- By Siegel's theorem [21], for every ε>0 there exists an ineffective C(ε) such that q>=C(ε) implies λ_1>=2q^(-ε).
- Hence

(3.8) xq^(-ε)/(φ(q)log x) <= λ_1 Li(x)/(2φ(q)log x) < π(x;q,a).

[note: (3.8) retains the same additional log x as (3.7).]

#### Case without an η-Siegel zero

[p. 5]

- Choose A=7.999.
- Proposition 5 and (3.5): there exist ε>0 and q_5 such that, uniformly for x>=q^8, q>=q_5,

(3.9) |π(x;q,a)-x/φ(q)|
<= (1-ε)x/(φ(q)log x)+int_(q^7)^x (1-ε)/(φ(q)log^2 t) dt+O(x^(1/2)+q^7.999/(φ(q)log x))
= (1-ε)Li(x)/φ(q)+O(x^(1-1/10,000)/(φ(q)log x)).

- Therefore, for sufficiently large q and x>=q^8,

(3.10) x/(φ(q)log x) << π(x;q,a) < 2x/(φ(q)log x).

- Theorems 1-4 follow from (3.7), (3.8), (3.10).

[note: (3.9) prints x/φ(q), not Li(x)/φ(q), in the absolute value; its integral begins at q^7 despite A=7.999; its threshold is called q_5 rather than q_6. These are source inconsistencies, not substitutions made in this digest.]

### Proposition 6. Zero-free region

[p. 5]

There exists a constant c_1>0 such that, for sufficiently large q, prod_(χ mod q) L(σ+it,χ) has at most one zero in

σ>=1-c_1/log(q(2+|t|)).

If such a zero exists, it is real and simple, and its character is nonprincipal and real.

### Proposition 7. Deuring-Heilbronn phenomenon

[p. 5]

There exists a constant c_2>0 such that, if the exceptional zero ρ_1=1-λ_1/log q from Proposition 6 exists, then, for sufficiently large q, prod_(χ mod q) L(σ+it,χ) has no other zeros in

1-c_2 log(λ_1^(-1))/log(q(2+|t|))<=σ<=1.

### Proposition 8. Log-free zero-density estimate

[p. 6]

For T>=1 there exist constants c_3>0 and C_3>0 such that

(4.a) sum_(χ mod q) N(σ,T,χ)<=C_3(qT)^(c_3(1-σ)),

where N(σ,T,χ)=#{ρ : L(ρ,χ)=0, Re(ρ)>=σ, |Im(ρ)|<=T}.

### Proposition 5: exceptional-zero case (Section 4)

[p. 6]

(4.1) 1-η/log q<=ρ<=1 defines an η-Siegel zero, with η fixed and positive.

- Choose η<=c_1/2 => Proposition 6 gives at most one such zero, real and simple, belonging to a real character χ_1.
- Write ρ_1=1-λ_1/log q, λ_1<=η.
- Dirichlet class-number formula:

(4.b) λ_1 >>_ε q^(-1/2-ε), with effectively computable implied constant.

- For η<=c_4, some sufficiently small absolute constant, Graham [9] and Heath-Brown [10], (1.4), permit

(4.2) c_2=2/3-1/1000; c_3=12/5+1/1000.

- Target:

(4.3) |ψ(x;q,a)-x/φ(q)| <= (1-λ_1)x/φ(q).

- Character orthogonality:

(4.4) ψ(x;q,a)=sum_(n<=x,n≡a mod q) Λ(n)
=φ(q)^(-1) sum_(χ mod q) bar(χ)(a) sum_(n<=x) Λ(n)χ(n).

- Explicit formula:

(4.5) sum_(n<=x) Λ(n)χ(n)=ε_1(χ)x-ε_2(χ)x^ρ_1/ρ_1-sum_ρ x^ρ/ρ+O(x(log x)^2/T).

(4.6) ε_1(χ)=1 for χ=χ_0; 0 otherwise.

(4.7) ε_2(χ)=1 for a character corresponding to the possible exceptional zero ρ_1 of prod_χ L(s,χ); 0 otherwise.

- In (4.5), sum_ρ is over nonexceptional nontrivial zeros with 0<β<1 and |γ|<T.

[p. 7]

- Choose T=q(log x)^3/λ_1 => last error is o(λ_1 x/φ(q)).

(4.8) x^ρ_1/ρ_1=x exp(-λ_1 log x/log q)+o(λ_1 x).

(4.9) |ψ(x;q,a)-x/φ(q)| <= x exp(-λ_1 log x/log q)/φ(q)
+φ(q)^(-1) sum_(χ mod q) sum_ρ |x^ρ/ρ|+o(λ_1 x/φ(q)) <= (4.4),(4.5),(4.8).

- Estimate

(4.10) sum_(χ mod q) sum_ρ |x^ρ/ρ|.

#### Case log x>q^(1/3000)

[p. 7]

- λ_1>>q^(-1/2-1/100) => T<<q^(3/2+1/100)(log x)^3<<(log x)^4600.
- Proposition 6 and |ρ|>>λ_1/log q give, for some c>0,

(4.11) |x^ρ/ρ|<=x exp(-c log x/loglog x).

- Proposition 8 bounds the number of zeros by

(4.12) <<(qT)^(12/5+1/1000)<<(log x)^20000.

- Therefore

(4.13) sum_χ sum_ρ |x^ρ/ρ|
<<x(log x)^20000 exp(-c log x/loglog x)
=o(λ_1 x).

(4.14) RHS of (4.9)=x/φ(q)*(exp(-λ_1 log x/log q)+o(λ_1))<=(1-λ_1)x/φ(q).

#### Case log x<=q^(1/3000)

[p. 7]

- λ_1>>q^(-1/2-1/1000) => T<<q^(3/2+2/1000).
- First consider rectangles

(4.15) 1-(m+1)/log q<=Re(ρ)<=1-m/log q, n<=|Im(ρ)|<=2n,

where 1<=n<=T, m<=0.4log q.

- Proposition 7 with c_2=2/3-1/1000 excludes zeros unless

(4.16) m>=(2/3-1/1000)*(log q/log(q(2+T)))*log(λ_1^(-1))
>=0.266log(λ_1^(-1)).

- Proposition 8 with c_3=12/5+1/1000 and m<=0.4log q gives the number of zeros in each rectangle:

(4.17) <<n^0.97 exp(2.41m).

[note: the zero-free bound applied to the full rectangle (4.15) naturally involves its left edge, hence m+1 rather than m. Equation (4.16) is retained as stated.]

[p. 8]

- If (4.16) holds, each zero contributes

(4.18) |x^ρ/ρ|
<=x/n*exp(-m log x/log q)
<=x/n*exp(-m(log x/log q-1/0.266))*exp(-m/0.266)
<=λ_1 x/n*exp(-m(log x/log q-3.76)).

- Total per rectangle:

(4.19) <<λ_1 x/n^0.03*exp(-m(log x/log q-6.17)) <= (4.17),(4.18).

- Summing the rectangles for x>=q^6.18 bounds all nonexceptional zeros in

(4.20) 0.6<=Re(ρ)<=1, 1<=|Im(ρ)|<=T

by

(4.21) Cλ_1 x exp(-c log(λ_1^(-1)))<=Cλ_1 x exp(c log η),

for constants C,c>0.

- For sufficiently small η depending only on C,c, (4.21)<=λ_1 x.
- Next consider rectangles

(4.22) 1-(m+1)/log q<=Re(ρ)<=1-m/log q, |Im(ρ)|<=1,

with m<=0.4log q.

- Each zero contributes

(4.23) <<λ_1 x exp(-m(log x/log q-3.76)).

- Number of zeros per rectangle:

(4.24) <<exp(2.41m).

- Thus total contribution:

(4.25) <=Cλ_1 x exp(-c log(λ_1^(-1)))<=Cλ_1 x exp(c log η)<=λ_1 x

for sufficiently small η, where C,c>0.

- Remaining rectangles:

(4.26) 0<=Re(ρ)<=0.6, |Im(ρ)|<=sqrt(T).

(4.27) 0<=Re(ρ)<=0.6, sqrt(T)<=|Im(ρ)|<=T.

- Symmetry about Re(s)=1/2 => Re(ρ)>>λ_1/log q.
- λ_1>>q^(-1/2-1/100), x>q => each zero in (4.26) contributes

(4.28) |x^ρ/ρ|<=x^0.6.

[p. 9]

- Each zero in (4.27) contributes

(4.29) |x^ρ/ρ|<=x^0.6/sqrt(T).

- For sufficiently large q, the respective numbers of zeros are

(4.30) <<(q sqrt(T))^(1+1/1000)<=q^1.76.

(4.31) <<(qT)^(1+1/1000)<=q^1.76 sqrt(T).

- Combined contribution of (4.26),(4.27):

(4.32) <<x^0.6 q^1.76 <<λ_1 x*(q^2.27/x^0.4)<=λ_1 x

for x>=q^6 and sufficiently large q.

- All zeros covered by (4.20),(4.22),(4.26),(4.27). For sufficiently small η and x>=q^6.18,

(4.33) sum_χ sum_ρ |x^ρ/ρ|<=3λ_1 x.

- Substitute into (4.9):

(4.34) |ψ(x;q,a)-x/φ(q)|<=x/φ(q)*(exp(-λ_1 x/φ(q))+4λ_1).

- For x>=q^7 and η<1/10,

(4.35) exp(-λ_1 log x/log q)+4λ_1<1-λ_1.

- Reason: 1-exp(-7t)-5t is zero and increasing at t=0, has a unique turning point, and is positive at t=1/10.
- Therefore, for sufficiently small η, x>=q^7 and log x<=q^3000,

(4.36) |ψ(x;q,a)-x/φ(q)|<(1-λ_1)x/φ(q).

- Together with (4.14), this establishes the exceptional-zero clause of Proposition 5.

[note: (4.34) prints x/φ(q) in the exponential, whereas (4.9) and (4.35) use log x/log q. The sentence preceding (4.36) prints log x<=q^3000 rather than the case assumption log x<=q^(1/3000).]

### Proposition 5: no exceptional zero (Section 5)

[p. 9-10]

- Assume no η-Siegel zeros for fixed small η>0.
- Then λ_ρ>=η for all zeros with |Im(ρ)|<=q^2.
- Section 4's method would establish Proposition 5 for sufficiently large log x/log q, but a numerical exponent would require estimating C_3 in Proposition 8.
- Instead follow Heath-Brown [10], Section 13, using smoothed prime sums and sharper weighted density bounds.

#### 5.1. Weighted sum over primes

[p. 10]

- Use notation (5.1)-(5.4).

(5.5) ψ(x;q,a)=sum_(n<=x,n≡a mod q) Λ(n).

- Fix small ε>0 and define

(5.6) f(t)=
  0,                                  t<=1/2;
  (log x/ε)(t-1/2),                    1/2<=t<=1/2+ε/log x;
  1,                                  1/2+ε/log x<=t<=1;
  1-(log x/ε)(t-1),                    1<=t<=1+ε/log x;
  0,                                  1+ε/log x<=t.

- Short-interval Brun-Titchmarsh theorem [17]:

(5.7) π(x;q,a)-π(x-y;q,a)<=2y/(φ(q)log(y/q)).

- Replace

(5.8) sum_(n<=x,n≡a mod q) Λ(n)

by

(5.9) sum_(n<=x,n≡a mod q) Λ(n)f(log n/log x).

- For sufficiently small ε, the error is bounded by

(5.10) <=sum_(x<=n<=x exp(ε),n≡a mod q) Λ(n)+sum_(n<=exp(ε)x^(1/2)) Λ(n)
<=log(x exp(ε))*(π(x exp(ε);q,a)-π(x;q,a))+exp(ε)(log x)x^(1/2)
<=4εx/φ(q) <= (5.7).

[note: (5.7) is printed without an explicit condition y>q. In (5.10), the replacement of the upper-interval von Mangoldt sum by a prime-counting term does not explicitly account for prime powers in that interval.]

[p. 11]

- To prove

(5.11) |ψ(x;q,a)-x/φ(q)|<=(1-ε)x/φ(q),

it suffices to prove

(5.12) |sum_(n<=x,n≡a mod q) Λ(n)f(log n/log x)-x/φ(q)|<(1-5ε)x/φ(q).

- Orthogonality:

(5.13) sum_(n<=x,n≡a mod q) Λ(n)f(log n/log x)
=φ(q)^(-1) sum_(χ mod q) bar(χ)(a) sum_(n<=x) Λ(n)f(log n/log x)χ(n).

- Replace χ by its inducing primitive character χ*. Error:

(5.14) <<φ(q)^(-1) sum_χ sum_(p|q) sum_(x^(1/2)<=p^e<=x) log p
<<sum_(p|q) log x
<<q^ε log x
<=εx,

since x>q.

- Hence sufficient:

(5.15) |sum_χ bar(χ)(a) sum_(n=1..inf) Λ(n)χ*(n)f(log n/log x)-x|<=(1-6ε)x.

[note: (5.14) ends with εx, whereas the transition to the unnormalised sum (5.15) requires control at the corresponding φ(q)-scaled level. Its preceding bound q^ε log x is sharper. Equations (5.9),(5.12)-(5.14) truncate at x, whereas (5.15) sums over all n; f remains positive up to x exp(ε).]

#### 5.2. Sum over zeros

[p. 11]

- Laplace transform:

(5.16) F(s)=int_0^inf exp(-st)f(t) dt
=exp(-s)*((1-exp(s/2))/(-s))*((1-exp(εs/log x))/(-εs/log x))*exp(-εs/log x).

- Laplace inversion:

(5.17) $f(\log n/\log x)=\frac{\log x}{2\pi i}\int_{2-i\infty}^{2+i\infty}n^{-s}F(-s\log x)\thinspace ds$.

- For χ!=χ_0, shift the contour:

(5.18) $\sum_{n=1}^{\infty}\Lambda(n)\chi^\ast(n)f(\log n/\log x)=\frac{\log x}{2\pi i}\int_{2-i\infty}^{2+i\infty}-\frac{L'}{L}(s,\chi^\ast)F(-s\log x)\thinspace ds=-\log x\sum_\rho F(-\rho\log x)+\frac{\log x}{2\pi i}\int_{-1/2-i\infty}^{-1/2+i\infty}-\frac{L'}{L}(s,\chi^\ast)F(-s\log x)\thinspace ds$.

- Sum_ρ denotes nontrivial zeros of L(s,χ).

[p. 12]

- On Re(s)=-1/2,

(5.19) L'/L(s,χ*)<<log(q(1+|s|)); F(-s log x)<<x^(-1/4)|s|^(-2)(log x)^(-1).

- Since q<=x,

(5.20) integral term in (5.18)=O(x^(-1/4)log x).

(5.21) sum_(χ!=χ_0) |sum_(n=1..inf) Λ(n)χ*(n)f(log n/log x)|
<=log x sum_(χ!=χ_0) sum_ρ |F(-ρ log x)|+O(qx^(-1/4)log x)
<=log x sum_(χ!=χ_0) sum_ρ |F(-ρ log x)|+εx.

- χ*_0 identically 1; prime number theorem gives

(5.22) |sum_(n=1..inf) Λ(n)χ*_0(n)f(log n/log x)-x|<=3εx.

- Triangle inequality, (5.21),(5.22):

(5.23) |sum_χ bar(χ)(a) sum_(n=1..inf) Λ(n)χ*(n)f(log n/log x)-x|
<=4εx+log x sum_(χ!=χ_0) sum_ρ |F(-ρ log x)|.

- Sufficient to show

(5.24) log x sum_(χ!=χ_0) sum_ρ |F(-ρ log x)|<=(1-10ε)x.

- For χ!=χ_0 consider rectangles

(5.25) 1-(m+1)/log q<=β<=1-m/log q, n<=|γ|<=2n,

n>=1.

- Standard zero-density estimate:

(5.26) sum_χ N(σ,χ,T)<<q^(3(1-σ))(1+T^(3/2)).

- Number of zeros per rectangle:

(5.27) <<exp(3m)(1+n^(3/2)).

[p. 13]

- Each contributes

(5.28) log x |F(-ρ log x)|<<x exp(-m log x/log q)/(εn^2).

- For M>3 there exists a constant R depending only on ε such that the contribution from rectangles with max(m,n)>=R is

(5.29) <=εx.

- Next consider

(5.30) max(1/2,1-(m+1)/log q)<=β<=1-m/log q, |γ|<=1.

- Number of zeros:

(5.31) <<exp(3m).

- Contribution per zero:

(5.32) <<x exp(-m log x/log q)/ε.

- Again, M>3 => total from m>=R is <=εx.
- Last rectangle:

(5.33) 0<=β<=1/2, |γ|<=1.

- For sufficiently large q, β>=q^(-1/2-1/100) by zero symmetry and absence of Siegel zeros within q^(-1/2-1/100) of 1.
- Number:

(5.34) <<q^(3/2).

- Contribution per zero:

(5.35) <<x^(1/2)q^(2/100)/ε.

- Total:

(5.36) <<x^(1/2)q^(3/2+1/50)/ε<=εx.

- Thus, at cost 3εx, retain only zeros with

(5.37) |1-Re(ρ)|<<_ε 1/log q, Im(ρ)<<_ε 1.

- For these, sufficiently small ε and sufficiently large q imply

(5.38) |((1-x^(-ρ/2))/ρ)exp(ερ)|<=1+3ε.

[p. 14]

- For z∈C with Re(z)>=0,

(5.39) |(1-exp(-z))/z|<=1.

- Put Re(ρ)=1-λ_ρ/log q, recall x>=q^7.999:

(5.40) log x |F(-ρ log x)|
=x exp(-(1-ρ)log x)*|((1-x^(-ρ/2))/ρ)*((1-exp(-ερ))/(ερ))*exp(ερ)|
<=x exp(-λ_ρ log x/log q)(1+3ε)
=x exp(-Mλ_ρ)(1+3ε).

(5.41) M=log x/log q.

- Combining the preceding bounds:

(5.42) |ψ(x;q,a)-x/ψ(q)|<=12εx+(1+3ε)x sum_(χ!=χ_0) sum_ρ^* exp(-Mλ_ρ),

where sum^* is over zeros of L(s,χ) in 𝓡 from (5.43).

- It suffices to establish that the weighted zero sum is bounded strictly below 1 with a fixed positive margin.

[note: (5.40) prints a complex exponential outside the absolute value in its equality. Equation (5.42) prints ψ(q) in the denominator of the main term and lacks the normalising φ(q) on its RHS, unlike the target (5.11) and the preceding unnormalised estimate (5.15). Retained without correction.]

### 6. Zero-density estimates: statements

[p. 14-15]

- Target:

(6.a) sum_(χ!=χ_0) sum_(ρ∈𝓡∩Z(χ)) exp(-Mλ_ρ)<1, M=7.999.

- Proposition 8 gives finiteness of the sum for any real M.
- Extend Heath-Brown's treatment from Im(ρ)<<ℒ^(-1) to Im(ρ)<<1.
- Partition 𝓡 into rectangles of height 1/ℒ using (6.1); choose representatives (6.2).

**Lemma 9.** For any δ>0, any m∈Z, and any constant K>0, for q>q_0(δ),

sum_(ρ∈𝓡_m∩Z(χ^(j))) B_1(λ_ρ)<=C_1(λ^(j,m)),

where

(6.b) B_1(λ)=(1-exp(-Kλ))^2/(λ^2+1/4).

(6.c) C_1(λ)=φ_χ(1-exp(-2Kλ))/(2λ)+(2Kλ-1+exp(-2Kλ))/(2λ^2)+δ.

**Lemma 10.** Let (χ^(i))_(i∈I) be a set of characters modulo q. For any δ>0 and q>q_0(δ),

sum_(m∈Z,i∈I) B_2(λ^(j,m))<=C_2,

where

(6.d) B_2(λ)=((exp(2λx_1)+exp(2λx_0))/(x_1-x_0)+(exp(2λu_1)+exp(2λu_0))/(u_1-u_0))^(-1).

(6.e) C_2=((x_1+x_0-v-u_1)/(2w(v-u_1)))(1+G_2)+δ,

G_2 is defined in (6.53), and x_1,x_0,v,u_1,u_0,w are positive constants satisfying

x_1>x_0;
x_0>v+w+1/3;
v>u_1;
u_1>u_0;
u_0>2w+1/3.

In particular,

(6.f) sum_(j,m) ((exp(3.243...λ^(j,m))+exp(2.823...λ^(j,m)))/0.21
+(exp(1.238...λ^(j,m))+exp(1.126...λ^(j,m)))/0.056)^(-1)<=11.826....

[note: the statement of Lemma 10 sums over i but uses j in λ^(j,m). Its hypotheses and numerical estimate differ from the later proof and (6.76). The stated C_2 includes 1+G_2, whereas (6.57) uses G_2.]

[p. 16]

**Lemma 11.** Let 0<=λ<=2 satisfy

G(λ-λ_11)>g(0)/6,

(G(λ-λ_11)-g(0)/6)^2>G(-λ_11)g(0)/6.

Then, for every δ>0 and q>q_0(δ,g),

sum_(j,m : λ^(j,m)<=λ) 1
<=G(-λ_11)G_3/((G(λ-λ_11)-g(0)/6)^2-G(-λ_11)g(0)/6)+δ,

where g:[0,inf)->R satisfies Conditions 1 and 2, G is its Laplace transform, and G_3 is defined in (6.93).

In particular, the bounds in Table 1, pp. 31-32, hold.

[note: Lemma 16, which proves Lemma 11, explicitly requires λ_1>=λ_11; this condition is absent from the printed statement of Lemma 11.]

- Modify Heath-Brown [10], Lemma 6.1, to ensure R<=L<=ℒ/10 instead of merely L<=ℒ/10.
- Hence results of [10],[25] applicable in

(6.3) 1-loglog ℒ/(3ℒ)<=σ<=1, |t|<=L

also apply to the zeros considered in 𝓡.

### Lemma 9: first zero-density estimate (Section 6.1)

[p. 16]

- Follow [10], Lemma 13.3.
- For constants K∈R and λ∈C, define

(6.4) h_1(t)=sinh(K-t)λ for 0<=t<=K; 0 for t>=K.

(6.5) H_1(z)=int_0^inf exp(-zt)h_1(t) dt
=(1/2)*(exp(Kλ)/(λ+z)+exp(-Kλ)/(λ-z)-2λ exp(-Kz)/(λ^2-z^2)).

(6.6) H_2(z)=((1-exp(-Kz))/z)^2.

(6.7) Re(H_1(it))=(λ exp(Kλ)/2)*|(1-exp(-K(λ+it)))/(λ+it)|^2
=(λ exp(Kλ)/2)|H_2(λ+it)|.

- H_1(z), H_2(λ+z) tend uniformly to zero as |z|->inf in Re(z)>=0.
- Boundary inequality (6.7) and [10], Lemma 4.1:

(6.8) Re(H_1(z)) >= (λ exp(Kλ)/2)|H_2(λ+z)|, Re(z)>=0.

- Fix χ=χ^(j)!=χ_0 and λ=λ^(j,k).
- Thus L(s,χ) has no zeros in {σ>1-λ/ℒ}∩𝓡_m.

[note: (6.4) prints sinh(K-t)λ without enclosing λ in the argument of sinh; (6.5) corresponds to sinh((K-t)λ). The choice λ^(j,k) uses k rather than m, although the proof subsequently uses λ^(j,m).]

[p. 17]

- Set s=1-λ/ℒ+im/ℒ.

(6.9) sum_(ρ∈𝓡_m∩Z(χ)) |H_2((1-ρ+im/ℒ)ℒ)|
<=(2exp(-Kλ)/λ) sum_(ρ∈𝓡_m∩Z(χ)) Re(H_1((s-ρ)ℒ)) <= (6.8).

- Since |m|<<ℒ and |Im(s)|<=ℒ for sufficiently large q, [10], Lemmas 5.2,5.3 give, for each δ>0 and q>q(δ),

(6.10) sum_(ρ∈𝓡_m∩Z(χ)) Re(H_1((s-ρ)ℒ))
<=h_1(0)φ_χ/2+ℒ^(-1)|sum_(n=1..inf) Λ(n)Re(χ(n)/n^s)h_1(ℒ^(-1)log n)|+δ
<=h_1(0)φ_χ/2+ℒ^(-1)sum_(n=1..inf) Λ(n)χ_0(n)n^(-Re(s))h_1(ℒ^(-1)log n)+δ
<=h_1(0)φ_χ/2+|H_1((Re(s)-1)ℒ)|+2δ.

- Substitute (6.5),(6.6):

(6.11) sum_(ρ∈𝓡_m∩Z(χ)) |(1-exp(-Kλ_ρ-iK(m-γ_ρℒ)))/(λ_ρ+i(m-γ_ρℒ))|^2
<=φ_χ(1-exp(-2Kλ))/(2λ)+(2Kλ-1+exp(-2Kλ))/(2λ^2)+2δ.

- Since |m-γ_ρℒ|<=1/2 and λ=λ^(j,m),

(6.12) sum_(ρ∈𝓡_m∩Z(χ^(j))) (1-exp(-Kλ_ρ))^2/(λ_ρ^2+1/4)
<=φ_χ(1-exp(-2Kλ^(j,m)))/(2λ^(j,m))
+(2Kλ^(j,m)-1+exp(-2Kλ^(j,m)))/(2(λ^(j,m))^2)+2δ.

- Arbitrary δ gives Lemma 9.

### Lemma 10: second zero-density estimate (Section 6.2)

[p. 17]

- Extend the weighted character sum of [10], Section 11, based on Graham [8], to a weighted sum over zeros.
- Use integrated exponential weights, following Jutila [13].

(6.13) U_0=q^u_0, U_1=q^u_1, X_0=q^x_0, X_1=q^x_1, V=q^v, W=q^w.

- Constant exponents satisfy 0<w<u_0<u_1<v<x_0<x_1.

(6.14) U=q^u, X=q^x,

where u_0<=u<=u_1, x_0<=x<=x_1 are integration parameters.

- Möbius weights:

(6.15) ψ_d=
  μ(d),                              1<=d<=U_1;
  μ(d)log(V/d)/log(V/U_1),            U_1<=d<=V;
  0,                                 d>=V.

(6.16) θ_d=
  μ(d)log(W/d)/log W,                1<=d<=W;
  0,                                 d>=W.

[p. 18]

(6.17) J(ρ^(j,m),χ)=w_(j,m) sum_(n=1..inf) (sum_(d|n) ψ_d)(sum_(d|n) θ_d)χ(n)n^(-ρ^(j,m))j(n),

with w_(j,m)>=0 and

(6.18) j(n)=int_(x_0)^(x_1) int_(u_0)^(u_1) (exp(-n/X)-exp(nℒ^2/U)) du dx/((u_1-u_0)(x_1-x_0)).

[note: (6.18) prints a positive exponent in its second exponential, inconsistent with the negative exponent in (6.19),(6.25),(6.26),(6.31).]

#### Lemma 12

[p. 18]

**Lemma 12.** For x_0>u_1+v+φ_(χ^(j)),

w_(j,m)^2 <= (1+O(ℒ^(-1)))|J(ρ^(j,m),χ^(j))|^2.

Proof:

- [10], pp. 317-318:

(6.19) 1=(1+O(ℒ^(-1))) sum_(n=1..inf) (sum_(d|n) ψ_d)(sum_(d|n) θ_d)χ^(j)(n)n^(-ρ^(j,m))*(exp(-n/X)-exp(-nℒ^2/U)).

- [10] uses U rather than U_1 in ψ_d; argument unchanged since U_1>=U.
- Multiply by w_(j,m), integrate over x∈[x_0,x_1], u∈[u_0,u_1]:

(6.20) w_(j,m)=(1+O(ℒ^(-1)))J(ρ^(j,m),χ^(j)).

- Square => Lemma 12.
- Summing:

(6.21) sum_(j,m) w_(j,m)^2 <= (1+O(ℒ^(-1))) sum_(j,m) |J(ρ^(j,m),χ^(j))|^2.

#### Lemma 13. Duality principle

[p. 18]

If

sum_n |sum_(j,m) a_(n,j,m) C_(j,m)|^2 <= B sum_(j,m) |C_(j,m)|^2

for every choice of C_(j,m), then

sum_(j,m) |sum_n a_(n,j,m)b_n|^2 <= B sum_n |b_n|^2

for any choice of b_n.

[p. 19]

- Apply with

(6.22) a_(n,j,m)=w_(j,m)χ^(j)(n)n^(1/2-ρ^(j,m))(sum_(d|n) θ_d)j(n)^(1/2).

(6.23) b_n=(sum_(d|n) ψ_d)n^(-1/2)j(n)^(1/2).

(6.24) sum_(n=1..inf) a_(n,j,m)b_n=J(ρ^(j,m),χ^(j)).

#### Lemma 14

[p. 19]

**Lemma 14.** For x_0>v,

sum_(n=1..inf) |b_n|^2=(1+O(ℒ^(-1)log ℒ))*(x_1+x_0-u_1-v)/(2(v-u_1)).

Proof:

- [10], p. 319, (11.14), adapted to ψ_d using U_1, gives for x>v:

(6.25) sum_(n=1..inf) (sum_(d|n) ψ_d)^2 n^(-1)(exp(-n/X)-exp(-nℒ^2/U))
=(1+O(ℒ^(-1)log ℒ))*(2x-u_1-v)/(2(v-u_1)).

- Since x>=x_0>v, integrate over x∈[x_0,x_1], u∈[u_0,u_1] and divide by (x_1-x_0)(u_1-u_0):

(6.26) sum_(n=1..inf) (sum_(d|n) ψ_d)^2 n^(-1)
*int_(x_0)^(x_1) int_(u_0)^(u_1) (exp(-n/X)-exp(-nℒ^2/U)) du dx/((x_1-x_0)(u_1-u_0))
=(1+O(ℒ^(-1)log ℒ))*(x_1+x_0-u_1-v)/(2(v-u_1)).

- Hence Lemma 14.

#### Estimate the dual quadratic form

[p. 19]

- Seek B such that, for all C_(j,m),

(6.27) sum_(n=1..inf) |sum_(j,m) a_(n,j,m)C_(j,m)|^2<=B sum_(j,m)|C_(j,m)|^2.

- Expanded terms:

(6.28) C_(j_1,m_1)bar(C_(j_2,m_2))w_(j_1,m_1)w_(j_2,m_2)
*sum_(n=1..inf) (sum_(d|n) θ_d)^2 χ^(j_1)(n)bar(χ^(j_2))(n)n^(1-ρ^(j_1,m_1)-bar(ρ^(j_2,m_2)))j(n).

[p. 20]

(6.29) ρ_(1)=ρ^(j_1,m_1), ρ_(2)=ρ^(j_2,m_2).

- Correspondingly use χ_(1),χ_(2),β_(1),β_(2),λ_(1),λ_(2),γ_(1),γ_(2).

#### Distinct-character terms

[p. 20]

- Assume χ_(1)!=χ_(2).

(6.30) J_2(s,χ)=sum_(w_1,w_2<=W) θ_(w_1)θ_(w_2)χ([w_1,w_2])[w_1,w_2]^(-s),

where [a,b]=lcm(a,b).

- Inverse Laplace transform; move integration line, with fixed k>10:

(6.31)

$$
\begin{aligned}
&\sum_{n=1}^{\infty}\left(\sum_{d\mid n}\theta_d\right)^2\chi_{(1)}(n)\overline{\chi} _ {(2)}(n)n^{1-\rho_{(1)}-\overline{\rho} _ {(2)}}(e^{-n/X}-e^{-n\mathcal L^2/U})\\
&=\frac1{2\pi i}\int_{1-i\infty}^{1+i\infty}L(s+\rho_{(1)}+\overline{\rho} _ {(2)}-1,\chi_{(1)}\overline{\chi} _ {(2)})(X^s-(U\mathcal L^{-2})^s)\Gamma(s)J_2(s+\rho_{(1)}+\overline{\rho} _ {(2)}-1,\chi_{(1)}\overline{\chi} _ {(2)})\thinspace ds\\
&=\frac1{2\pi i}\int_{2-\beta_{(1)}-\beta_{(2)}-1/k-i\infty}^{2-\beta_{(1)}-\beta_{(2)}-1/k+i\infty}L(s+\rho_{(1)}+\overline{\rho} _ {(2)}-1,\chi_{(1)}\overline{\chi} _ {(2)})(X^s-(U\mathcal L^{-2})^s)\Gamma(s)J_2(s+\rho_{(1)}+\overline{\rho} _ {(2)}-1,\chi_{(1)}\overline{\chi} _ {(2)})\thinspace ds.
\end{aligned}
$$

- On Re(s)=2-β_(1)-β_(2)-1/k and χ!=χ_0:

(6.32) L(s+ρ_(1)+bar(ρ_(2))-1,χ)<<_k q^(φ_χ/k+1/k^2)(1+|t|).

(6.33) Γ(s)<<exp(-|t|).

(6.34) J_2(s+ρ_(1)+bar(ρ_(2))-1,χ)
<<sum_[w_1,w_2] [w_1,w_2]^(-1+1/k)
<<sum_(n<=W^2) n^(-1+1/k)d(n)^2
<<W^(2/k)ℒ^3.

- Put χ=χ_(1)bar(χ_(2)).

(6.35) Integral with integrand from (6.31) on Re(s)=1-β_(1)-β_(2)-1/k
<<(q^φ_χ W^2 U^(-1)ℒ^3)^(1/k) q^(1/k^2)ℒ^2(Uℒ^(-2))^(2-β_(1)-β_(2))
<<(q^φ_χ W^2 U^(-1))^(1/k)q^(2/k^2).

- Used 1-β_(1),1-β_(2)=o(1).
- Since φ_χ<=1/3, choose k sufficiently large; bound is O(ℒ^(-1)) if

(6.36) u_0>2w+1/3.

[note: (6.35) prints a contour with real part 1-β_(1)-β_(2)-1/k, differing from 2-β_(1)-β_(2)-1/k in (6.31).]

[p. 21]

- Thus distinct-character terms contribute

(6.37) <<ℒ^(-1)(sum_(j,m)|C_(j,m)|w_(j,m))^2
<<ℒ^(-1)(sum_(j,m) w_(j,m)^2)(sum_(j,m)|C_(j,m)|^2)

<= Cauchy.

#### Equal-character terms: Lemma 15

[p. 21]

- For χ_(1)=χ_(2), terms have form

(6.38) C_(1)bar(C_(2))w_(1)w_(2)
*sum_(n=1..inf) (sum_(d|n) θ_d)^2 χ_0(n)n^(1-ρ_(1)-bar(ρ_(2)))j(n).

**Lemma 15.** For x>v,

$$
\begin{aligned}
&\left|\sum_{n=1}^{\infty}\left(\sum_{d\mid n}\theta_d\right)^2\chi_0(n)n^{1-\rho_{(1)}-\overline{\rho} _ {(2)}}j(n)\right|\\
&\le \left|\frac{1+O(\mathcal L^{-1}\log\mathcal L)}{w\mathcal L^2(2-\rho_{(1)}-\overline{\rho} _ {(2)})^2}\right|\\
&\qquad\times\left|\frac{X_1^{2-\rho_{(1)}-\overline{\rho} _ {(2)}}-X_0^{2-\rho_{(1)}-\overline{\rho_{(2)}}}}{x_1-x_0}
-\frac{U_1^{2-\rho_{(1)}-\overline{\rho} _ {(2)}}-U_0^{2-\rho_{(1)}-\overline{\rho_{(2)}}}}{u_1-u_0}\right|+O(\mathcal L^{-1}).
\end{aligned}
$$

Proof:

- Expand divisor-square weights:

(6.39) sum_(n=1..inf) (sum_(d|n) θ_d)^2 χ_0(n)n^(1-ρ_(1)-bar(ρ_(2)))*(exp(-k[d_1,d_2]/X)-exp(k[d_1,d_2]ℒ^2/U))
=sum_(d_1,d_2) θ_(d_1)θ_(d_2)χ_0([d_1,d_2])[d_1,d_2]^(1-ρ_(1)-bar(ρ_(2)))
*sum_(k=1..inf) k^(1-ρ_(1)-bar(ρ_2))χ_0(k)*(exp(-k[d_1,d_2]/X)-exp(k[d_1,d_2]ℒ^2/U)).

[note: (6.39) prints free variables k,d_1,d_2 in the LHS exponential, bar(ρ_2) in the inner sum, and positive exponents in the second exponential. The next formula uses negative exponents.]

- Inverse Laplace transform:

(6.40)

$$
\begin{aligned}
&\sum_{k=1}^{\infty}\chi_0(k)k^{1-\rho_{(1)}-\overline{\rho} _ {(2)}}(e^{-k[d_1,d_2]/X}-e^{-k[d_1,d_2]\mathcal L^2/U})\\
&=\frac1{2\pi i}\int_{1-i\infty}^{1+i\infty}L(s+\rho_{(1)}+\overline{\rho} _ {(2)}-1,\chi_0)\Gamma(s)\left[\left(\frac{X}{[d_1,d_2]}\right)^s-\left(\frac{U}{\mathcal L^2[d_1,d_2]}\right)^s\right]\thinspace ds.
\end{aligned}
$$

- Shift to Re(s)=2-β_(1)-β_(2)-1/k.
- Shifted integral negligible for u_0>2w, by the previous argument.
- Pole at s=2-ρ_(1)-bar(ρ_(2)) contributes

(6.41) φ(q)/q*Γ(2-ρ_(1)-bar(ρ_(2)))
*((X/[d_1,d_2])^(2-ρ_(1)-bar(ρ_(2)))-(U/(ℒ^2[d_1,d_2]))^(2-ρ_(1)-bar(ρ_(2)))).

- Substitute into expanded sum:

(6.42) LHS of (6.39)
=φ(q)/q*Γ(2-ρ_(1)-bar(ρ_(2)))
*(X^(2-ρ_(1)-bar(ρ_(2)))-(Uℒ^(-2))^(2-ρ_(1)-bar(ρ_(2))))
*sum_(d_1,d_2) θ_(d_1)θ_(d_2)χ_0([d_1,d_2])/[d_1,d_2]+O(ℒ^(-1)).

[p. 22]

- Integrate with respect to x,u:

(6.43)

$$
\begin{aligned}
&\frac{\int_{x_0}^{x_1}\int_{u_0}^{u_1}(X^{2-\rho_{(1)}-\overline{\rho} _ {(2)}}-(U\mathcal L^{-2})^{2-\rho_{(1)}-\overline{\rho} _ {(2)}})\thinspace du\thinspace dx}{(x_1-x_0)(u_1-u_0)}\\
&=\frac1{\mathcal L(2-\rho_{(1)}-\overline{\rho} _ {(2)})}
\left(\frac{X_1^{2-\rho_{(1)}-\overline{\rho} _ {(2)}}-X_0^{2-\rho_{(1)}-\overline{\rho_{(2)}}}}{x_1-x_0}
-\frac{U_1^{2-\rho_{(1)}-\overline{\rho} _ {(2)}}-U_0^{2-\rho_{(1)}-\overline{\rho_{(2)}}}}{u_1-u_0}\right).
\end{aligned}
$$

[note: the RHS of (6.43) omits the factor arising from ℒ^(-2) in its U-dependent term.]

- Consequently

(6.44) absolute value of the sum in Lemma 15
<=φ(q)/(ℒq)*|Γ(2-ρ_(1)-bar(ρ_(2)))/(2-ρ_(1)-bar(ρ_(2)))|
*|sum_(d_1,d_2) θ_(d_1)θ_(d_2)χ_0([d_1,d_2])/[d_1,d_2]|
*|(X_1^(2-ρ_(1)-bar(ρ_(2)))-X_0^(2-ρ_(1)-bar(ρ_(2))))/(x_1-x_0)
-(U_1^(2-ρ_(1)-bar(ρ_(2)))-U_0^(2-ρ_(1)-bar(ρ_(2))))/(u_1-u_0)|+O(ℒ^(-1)).

- Estimate divisor sum:

(6.45) |sum_(d_1,d_2) θ_(d_1)θ_(d_2)[d_1,d_2]^(-1)χ_0([d_1,d_2])|
=N^(-1)|sum_(d_1,d_2<=W) θ_(d_1)θ_(d_2)*(q/φ(q)*sum_([d_1,d_2]|n,n<=N,(n,q)=1) 1+O(q))|
=q/(φ(q)N)*sum_(n<=N,(n,q)=1)(sum_(d|n) θ_d)^2+O(qW^2/N)
<=q/(φ(q)N)*sum_(n<=N)(sum_(d|n) θ_d)^2+O(qW^2/N).

- Graham [7], for N>q^2W^2:

(6.46) N^(-1)sum_(n<=N)(sum_(d|n) θ_d)^2=(1+O(ℒ^(-1)))/log W.

- Thus for N>q^2W^2,

(6.47) |sum_(d_1,d_2) θ_(d_1)θ_(d_2)[d_1,d_2]^(-1)χ_0([d_1,d_2])|
<=q/(φ(q)N)*sum_(n<=N)(sum_(d|n) θ_d)^2+O(q^(-1))
=(1+O(ℒ^(-1)))q/(φ(q)log W)
=(1+O(ℒ^(-1)))q/(φ(q)wℒ).

[p. 23]

(6.48) Absolute value of the sum in Lemma 15
<=(1+O(ℒ^(-1)))/(ℒ^2 w)*|Γ(2-ρ_(1)-bar(ρ_(2)))/(2-ρ_(1)-bar(ρ_(2)))|
*|(X_1^(2-ρ_(1)-bar(ρ_(2)))-X_0^(2-ρ_(1)-bar(ρ_(2))))/(x_1-x_0)
-(U_1^(2-ρ_(1)-bar(ρ_(2)))-U_0^(2-ρ_(1)-bar(ρ_(2))))/(u_1-u_0)|+O(ℒ^(-1))
<= (6.44),(6.47).

- Weierstrass product:

(6.49) Γ(s)=exp(-γs)/s*prod_(n=1..inf)(1+s/n)^(-1)exp(s/n).

- Here s=2-ρ_(1)-bar(ρ_(2)), Re(s)=O(ℒ^(-1)log ℒ).

(6.50) |Γ(s)|
<=exp(-γRe(s))/|s|*prod_(n=1..inf)|1+s/n|^(-1)exp(Re(s)/n)
<=(1+O(ℒ^(-1)log ℒ))/|s|*prod_(n=1..inf)(1+Re(s)/n)^(-1)exp(Re(s)/n)
<=(1+O(ℒ^(-1)log ℒ))/|2-ρ_(1)-bar(ρ_(2))|*prod_(n=1..inf)(1+O(Re(s)/n^2))
<=(1+O(ℒ^(-1)log ℒ))/|2-ρ_(1)-bar(ρ_(2))|.

- Substitute (6.50) into (6.48) => Lemma 15.

#### Combine distinct and equal characters

[p. 23]

(6.51) j_2(ρ_(1),ρ_(2))=
1/(ℒ^2(2-ρ_(1)-bar(ρ_(2)))^2)
*((X_1^(2-ρ_(1)-bar(ρ_(2)))-X_0^(2-ρ_(1)-bar(ρ_(2))))/(x_1-x_0)
-(U_1^(2-ρ_(1)-bar(ρ_(2)))-U_0^(2-ρ_(1)-bar(ρ_(2))))/(u_1-u_0)).

- By Lemma 15, sum of terms (6.38) with equal characters is

(6.52) <=(1+O(ℒ^(-1)log ℒ))/w
*sum_(ρ_(1),ρ_(2):χ_(1)=χ_(2)) |C_(1)C_(2)w_(1)w_(2)j_2(ρ_(1),ρ_(2))|
+O(ℒ^(-1)sum_(ρ_(1),ρ_(2):χ_(1)=χ_(2)) |C_(1)C_(2)w_(1)w_(2)|).

- Define

(6.53) G_2=max_(ρ_(1)) sum_(ρ_(2):χ_(2)=χ_(1)) |w_(1)w_(2)j_2(ρ_(1),ρ_(2))|.

(6.54) sum_(ρ_(1),ρ_(2):χ_(1)=χ_(2)) |C_(1)C_(2)w_(1)w_(2)j_2(ρ_(1),ρ_(2))|
<=G_2 sum_(ρ_(1)) |C_(1)|^2.

[p. 24]

- Combine (6.37),(6.54), for all C_(j,m):

(6.55) sum_(n=1..inf)|sum_(j,m)a_(n,j,m)C_(j,m)|^2
<=(G_2/w*(1+O(ℒ^(-1)log ℒ))+O(ℒ^(-1)sum_(j,m)w_(j,m)^2))*sum_(j,m)|C_(j,m)|^2.

- Lemmas 12,13,14:

(6.56) sum_(j,m)w_(j,m)^2
<=(1+O(ℒ^(-1)log ℒ))*(G_2/w+O(ℒ^(-1)sum_(j,m)w_(j,m)^2))*(x_1+x_0-u_1-v)/(2(v-u_1)).

- Absorb the O(ℒ^(-1)sum w_(j,m)^2) term:

(6.57) sum_(j,m)w_(j,m)^2
<=(1+O(ℒ^(-1)log ℒ))*((x_1+x_0-u_1-v)/(2w(v-u_1)))*G_2.

#### Choice of weights and estimate of G_2

[p. 24]

- Triangle and Cauchy inequalities:

(6.58) |(X_1^(2-ρ_(1)-bar(ρ_(2)))-X_0^(2-ρ_(1)-bar(ρ_(2))))/(x_1-x_0)
-(U_1^(2-ρ_(1)-bar(ρ_(2)))-U_0^(2-ρ_(1)-bar(ρ_(2))))/(u_1-u_0)|
<=(exp((λ_(1)+λ_(2))x_1)+exp((λ_(1)+λ_(2))x_0))/(x_1-x_0)
+(exp((λ_(1)+λ_(2))u_1)+exp((λ_(1)+λ_(2))u_0))/(u_1-u_0)
<=B_2(λ_(1))^(-1/2)B_2(λ_(2))^(-1/2),

where B_2 is from (6.d).

- Rectangle spacing:

(6.59) sum_(ρ_(2)) |ℒ^(-2)(2-ρ_(1)-ρ_(2))^(-2)|
=sum_(ρ_(2)) 1/((λ_(1)+λ_(2))^2+(v_(1)-v_(2))^2)
<=2sum_(m=0..inf) 1/((λ_(1)+λ_(2))^2+m^2).

- Reason: |Im(ρ^(j,m_1))-Im(ρ^(j,m_2))|>=(|m_1-m_2|-1)/ℒ.
- Choose

(6.60) w_(j,m)=((exp(2λ^(j,m)x_1)+exp(2λ^(j,m)x_0))/(x_1-x_0)
+(exp(2λ^(j,m)u_1)+exp(2λ^(j,m)u_0))/(u_1-u_0))^(-1/2).

- From here, consider only representatives with λ^(j,m)>=λ_min.
- Fix ρ_(1)∈𝓡_(m_1). Let G_(2,c) bound contributions from ρ_(2)∈𝓡_(m_2), |m_1-m_2|=c∈Z. There are at most two such representatives per c, for a fixed character.

[note: (6.59) omits conjugation of ρ_(2) in its LHS and writes v rather than ν for scaled imaginary parts. Its final displayed sum retains λ_(2) despite summing over ρ_(2).]

[p. 25]

- Case c=0: unique representative ρ_(2)=ρ_(1).

(6.61) G_(2,0)<=sup_(ρ_(1)) |j(ρ_(1),ρ_(1))w_(1)^2|
=sup_(λ_(1)>=λ_min) [(exp(2x_1λ_(1))-exp(2x_0λ_(1)))/(x_1-x_0)
-(exp(2u_1λ_(1))-exp(2u_0λ_(1)))/(u_1-u_0)]
*B_2(λ_(1))*(2λ_(1))^(-2).

- [omitted: intermediate expression in X_1,X_0,U_1,U_0 in (6.61), p. 25; direct substitution of (6.13).]
- Case 1<=c<=6: c-1<=|Im(ρ_(1))-Im(ρ_(2))|<=c+1, as printed.

(6.62) G_(2,c)<=2 sup_(λ_(1),λ_(2)>=λ_min,c-1<=t<=c+1)
|(exp(x_1(λ_(1)+λ_(2)+it))-exp(x_0(λ_(1)+λ_(2)+it)))/(x_1-x_0)
-(exp(u_1(λ_(1)+λ_(2)+it))-exp(u_0(λ_(1)+λ_(2)+it)))/(u_1-u_0)|
*B_2(λ_(1))^(1/2)B_2(λ_(2))^(1/2)
*((λ_(1)+λ_(2))^2+t^2)^(-1).

- Cauchy gives

(6.63) exp(2λ_(1)x_1+2λ_(2)x_0)+exp(2λ_(1)x_0+2λ_(2)x_1)
>=2exp((λ_(1)+λ_(2))(x_1+x_0)).

(6.64) (exp(2λ_(1)x_1)+exp(2λ_(1)x_0))*(exp(2λ_(2)x_1)+exp(2λ_(2)x_0))
>=(exp((λ_(1)+λ_(2))x_1)+exp((λ_(1)+λ_(2))x_0))^2.

(6.65) (exp(2λ_(1)u_1)+exp(2λ_(1)u_0))*(exp(2λ_(2)u_1)+exp(2λ_(2)u_0))
>=(exp((λ_(1)+λ_(2))u_1)+exp((λ_(1)+λ_(2))u_0))^2.

(6.66) exp(2λ_(1)x_i)+exp(2λ_(1)u_j)>=2exp((λ_(1)+λ_(2))(x_i+u_j)), i,j∈{0,1}.

- Sum over i,j:

(6.67) (exp(2λ_(1)x_1)+exp(2λ_(1)x_0))*(exp(2λ_(2)u_1)+exp(2λ_(2)u_0))
+(exp(2λ_(2)x_1)+exp(2λ_(2)x_0))*(exp(2λ_(1)u_1)+exp(2λ_(1)u_0))
>=2(exp((λ_(1)+λ_(2))x_1)+exp((λ_(1)+λ_(2))x_0))
*(exp((λ_(1)+λ_(2))u_1)+exp((λ_(1)+λ_(2))u_0)).

- Combining:

(6.68) B_2(λ_(1))^(-1)B_2(λ_(2))^(-1)>=B_2((λ_(1)+λ_(2))/2)^(-2).

[note: (6.66) is false as printed, including for λ_(1)=λ_(2)>0 and positive x_i,u_j. Equation (6.67) is retained independently. The sentence before (6.62) omits the ℒ scaling of the imaginary-part difference. Equation (6.61) calls its kernel j rather than j_2.]

[p. 26]

- Substitute (6.68) into (6.62):

(6.69) G_(2,c)<=2 sup_(λ>=λ_min,c-1<=t<=c+1)
|(exp(x_1(2λ+it))-exp(x_0(2λ+it)))/(x_1-x_0)
-(exp(u_1(2λ+it))-exp(u_0(2λ+it)))/(u_1-u_0)|
*(4λ^2+t^2)^(-1)B_2(λ).

- Case c>=7:

(6.70) G_(2,c)<=2 sup_(λ_(1),λ_(2)>=λ_min,c-1<=t<=c+1)
((λ_(1)+λ_(2))^2+t^2)^(-1)
<=2/(4λ_min^2+(c-1)^2).

- Mathematica NMaximize evaluates bounds for c=0 and 1<=c<=6.
- Evaluate 7<=c<=101 directly.
- For c>=102, integral comparison:

(6.71) sum_(c>=102)G_(2,c)
<=sum_(m>=101) 2/(4λ_min^2+m^2)
<=int_100^inf 2/(4λ_min^2+t^2) dt
<=atan(λ_min/50)/λ_min.

(6.72) G_2<=G_(2,0)+sum_(1<=c<=6) G_(2,c)
+sum_(6<=m<=100)2/(4λ_min^2+m^2)+atan(λ_min/50)/λ_min.

- Author's stated optimal choices: u_0=2w+1/3+δ and x_0=u_1+v+1/3+δ, δ=10^(-10).
- Fix

(6.73) w=0.115, u_0=0.564, u_1=0.620.

(6.74) v=0.964, x_0=1.413, x_1=1.623.

- For λ_min=0.35, numerical calculation gives

(6.75) G_2<=0.650.

- Therefore

(6.76) sum_(j,m:λ^(j,m)>=0.35)
((exp(3.246λ^(j,m))+exp(2.826λ^(j,m)))/0.210
+(exp(1.240λ^(j,m))+exp(1.128λ^(j,m)))/0.056)^(-1)
<=11.9288.

[note: the chosen x_0=1.413 does not satisfy the printed x_0>u_1+v+1/3 condition required by Lemma 12 for general characters. It does satisfy the different x_0>v+w+1/3 condition in Lemma 10. The numerical parameters and constants of (6.76) differ from (6.f); (6.76) additionally restricts λ^(j,m)>=0.35. Neither set has been reconciled.]

### Lemma 11: third zero-density estimate (Section 6.3)

[p. 26-27]

- Extend [10], Section 12, to Im(ρ)<<1.
- Count representatives:

(6.77) N*(λ)=#{ρ^(j,m)∈𝓡 : λ^(j,m)<=λ}.

- For 0<=λ<=2, N*(λ) uniformly bounded in q and λ by Proposition 8.

(6.78) K(s,χ)=sum_(n=1..inf) Λ(n)Re(χ(n)/n^s)g(ℒ^(-1)log n).

**Condition 1.** g:[0,inf)->R is continuous, supported on [0,x_0) for some x_0>0, twice differentiable on (0,x_0), and g'' is bounded on (0,x_0).

**Condition 2.** g is nonnegative, and its Laplace transform G satisfies Re(G(z))>=0 for Re(z)>=0.

#### Lemma 16

[p. 27]

Let g satisfy Conditions 1 and 2, and let δ>0. For q>q_0(δ,g) and λ_1>=λ_11, if

(6.79) G(λ-λ_11)>g(0)/6
and (G(λ-λ_11)-g(0)/6)^2>G(-λ_11)g(0)/6,

then

N*(λ)<=G(-λ_11)G_3/((G(λ-λ_11)-g(0)/6)^2-G(-λ_11)g(0)/6)+δ,

where G_3 is defined in (6.93).

Proof:

- Put β_11=1-λ_11/ℒ.
- [10], Section 12, gives for q>q_0(g,δ_1),

(6.80) ℒ^(-1)K(β_11+iγ^(j,m),χ^(j))
<=g(0)φ_(χ^(j))/2+δ_1-G(λ^(j,m)-λ_11).

- For representatives with G(λ^(j,m)-λ_11)>g(0)φ_(χ^(j))/2,

(6.81) 0<G(λ^(j,m)-λ_11)-g(0)φ_(χ^(j))/2
<=-ℒ^(-1)K(β_11+iγ^(j,m),χ^(j))+δ_1.

- G(λ^(j,m)-λ_11) decreases with λ^(j,m); φ_χ<=1/3.
- If

(6.82) G(λ-λ_11)>g(0)/6,

then for each λ^(j,m)<=λ,

(6.83) 0<=G(λ-λ_11)-g(0)/6
<=G(λ^(j,m)-λ_11)-g(0)φ_(χ^(j))/2
<=-ℒ^(-1)K(β_11+iγ^(j,m),χ^(j))+δ_1.

[p. 28]

- Sum over representatives with λ^(j,m)<=λ; use Cauchy:

(6.84) N*(λ)(G(λ-λ_11)-g(0)/6)
<=sum_(j,m:λ^(j,m)<=λ) G(λ^(j,m)-λ_11)-g(0)/6
<=-ℒ^(-1)sum_(j,m:λ^(j,m)<=λ) K(β_11+iγ^(j,m),χ^(j))+sum_(j,m:λ^(j,m)<=λ) δ_1
=-ℒ^(-1)sum_(n=1..inf) Λ(n)n^(-β_11)g(ℒ^(-1)log n)Re(sum_(j,m:λ^(j,m)<=λ) χ^(j)(n)n^(-iγ^(j,m)))+δ_2
<=ℒ^(-1)sum_(n=1..inf) Λ(n)n^(-β_11)χ_0(n)g(ℒ^(-1)log n)|sum_(j,m:λ^(j,m)<=λ)χ^(j)(n)n^(-iγ^(j,m))|+δ_2
<=Σ_1^(1/2)Σ_2^(1/2)+δ_2,

where

(6.85) δ_2=sum_(j,m:λ^(j,m)<=λ)δ_1.

(6.86) Σ_1=ℒ^(-1)sum_(n=1..inf) Λ(n)n^(-β_11)χ_0(n)g(ℒ^(-1)log n).

(6.87) Σ_2=ℒ^(-1)sum_(n=1..inf) Λ(n)n^(-β_11)g(ℒ^(-1)log n)|sum_(j,m:λ^(j,m)<=λ)χ^(j)(n)n^(-iγ^(j,m))|^2.

- [10], Lemma 5.3, for q>q_0(g,δ_1):

(6.88) Σ_1=ℒ^(-1)K(β_11,χ_0)<=G(-λ_11)+δ_1.

- Expand square in Σ_2:

(6.89) Σ_2=Re(Σ_2)=ℒ^(-1)sum_(j_1,j_2,m_1,m_2:λ^(j_1,m_1),λ^(j_2,m_2)<=λ)
K(β_11+i(γ^(j_1,m_1)-γ^(j_2,m_2)),χ^(j_1)bar(χ^(j_2))).

- Equal-character terms by [10], Lemma 5.3:

(6.90) ℒ^(-1)sum_(j_1,m_1,m_2)K(β_11+i(γ^(j_1,m_1)-γ^(j_1,m_2)),χ_0)
<=sum_(j_1,m_1,m_2)(|Re(G(-λ_11+i(v^(j_1,m_1)-v^(j_1,m_2))))|+δ_1).

- Distinct-character terms by [10], Lemma 5.2:

(6.91) ℒ^(-1)sum_(j_1!=j_2,m_1,m_2)K(β_11+i(γ^(j_1,m_1)-γ^(j_2,m_2)),χ^(j_1)bar(χ^(j_2)))
<=sum_(j_1!=j_2,m_1,m_2)(g(0)/6+δ_1).

[p. 29]

- Combine:

(6.92) Σ_2<=sum_(j_1,m_1,m_2:λ^(j_1,m_1),λ^(j_1,m_2)<=λ)
(|Re(G(-λ_11+i(ν^(j_1,m_1)-ν^(j_1,m_2))))|-g(0)/6)
+N*(λ)^2 g(0)/6+δ_3.

- Define

(6.93) G_3=sup_(j_1,m_1) sum_(m_2)(|Re(G(-λ_11+i(γ^(j_1,m_1)-γ^(j_1,m_2))))|-g(0)/6).

- Then

(6.94) Σ_2<=N*(λ)^2 g(0)/6+N*(λ)G_3+δ_3.

- Combine (6.84),(6.88),(6.94):

(6.95) N*(λ)^2(G(λ-λ_11)-g(0)/6)^2
<=Σ_1Σ_2+δ_2
<=(G(-λ_11)+δ_1)*(N*(λ)^2 g(0)/6+N*(λ)G_3+δ_3)+δ_2.

- Proposition 8 bounds N*(λ) uniformly for 0<=λ<=2, so all sums and terms finite.
- Choose δ_1 suitably for each δ>0 and q>q_0(g,δ):

(6.96) N*(λ)*((G(λ-λ_11)-g(0)/6)^2-G(-λ_11)g(0)/6)^2<=G(-λ_11)G_3+δ.

- Hence Lemma 16, as asserted in the source.

[note: (6.84) places -g(0)/6 outside its first displayed sum. Equation (6.93) uses unscaled γ whereas (6.92) uses scaled ν. Equation (6.96) has an extra square on the denominator factor compared with the statement of Lemma 16 and (6.95).]

#### Choice of g and explicit N*(λ) estimates

[p. 29]

- Following [10],[25], choose for constant γ>0

(6.97) g(t)=
  int_(t-γ)^γ (γ^2-x^2)(γ^2-(t-x)^2) dx
  =-t^5/30+2γ^2 t^3/3-4γ^3 t^2/3+16γ^5/15,  t∈[0,2γ);
  0,                                           t>=2γ.

- g is convolution of max(0,γ^2-x^2) with itself => Condition 2.
- Twice differentiable on (0,2γ), with bounded continuous second derivative => Condition 1.
- Laplace transform:

(6.98) G(z)=int_0^inf exp(-zt)g(t) dt
=16γ^5/(15z)-8γ^3/(3z^3)+4γ^2(1+exp(-2γz))/z^4
+4(-1+exp(-2γz)+2γz exp(-2γz))/z^6, z!=0;
=8γ^6/9, z=0.

- As in Lemma 10, bound the supremum

(6.99) G_3(λ)=sup_(m_1,j_1) sum_(m_2)(|Re(G(-λ_11+i(v^(j_1,m_1)-v^(j_2,m_2))))|-g(0)/6).

- Let G_(3,c) bound the contribution from rectangles at |m_1-m_2|=c.

[p. 30]

- For c=0, the representative, if it exists, is unique:

(6.100) G_(3,0)<=G(-λ_11)-g(0)/6.

- For 1<=c<=5, at most two representatives with c-1<=|v^(j_1,m_1)-v^(j_1,m_2)|<=c+1:

(6.101) G_(3,c)<=2max(sup_(c-1<=t<=c+1)|Re(G(-λ_11+it))|-g(0)/6,0).

- Evaluate using Mathematica NMaximize.
- For c>=6, set z=x+iy:

(6.102) |Re(G(x+iy))|
<=|(16γ^5/15)Re(z^(-1))|+|(8γ^3/3)Re(z^(-3))|
+4γ^2|Re((1+exp(-2γz))z^(-4))|
+4|Re((-1+exp(-2γz)+2γz exp(-2γz))z^(-6))|
<=16γ^5 x/(15(x^2+y^2))
+8γ^3(|x|^3+3|x|y^2)/(3(x^2+y^2)^3)
+4γ^2(1+exp(-2γx))/(x^2+y^2)^2
+4(1+exp(-2γx)+2γ(x^2+y^2)^(1/2)exp(-2γx))/(x^2+y^2)^3
=:G_4(x,y).

- G_4(x,y) decreasing in y, as asserted.

(6.103) G_(3,c)<=2max(sup_(c-1<=|t|<=c+1)|Re(G(-λ_11+it))|-g(0)/6,0)
<=2max(G_4(-λ_11,c-1)-g(0)/6,0).

- If G_4(-λ_11,c_1-1)<=g(0)/6, then G_(3,c)<=0 for every c>=c_1.
- Consider separately λ_1>=0.35,0.40,0.44,0.52,0.60,0.66,6/7.
- For each case choose γ∈{1.00,1.01,1.02,...,1.60} giving best bound while (6.79) holds.
- Evaluate Lemma 16 => Table 1 (reproduced in Computations).
- Bounds approximately four times worse than [10], Table 13, because N*(λ) counts occupied character-rectangle pairs rather than characters only.

[note: (6.99) uses j_2 in a term of a sum only over m_2, and v in place of ν. Equation (6.102) prints x rather than |x| in its first upper-bound term, although it is subsequently evaluated at x=-λ_11<0. The numerical estimates are retained as reported, not independently certified.]

### Proposition 5: completion (Section 7)

[p. 33]

- Estimate sum_(χ!=χ_0)sum_(m∈Z)sum_(ρ∈𝓡_m∩Z(χ)) exp(-Mλ_ρ) via Lemmas 9-11.
- Follow [10], Sections 14,15.
- Cases: η<=λ_1<=0.35, and λ_1>=0.35.

#### 7.1. A zero close to 1

[p. 33]

- Assume η<=λ_1<=0.35.
- [25], Tabelle 11: χ_1 and ρ_1 must both be real; ρ_1 simple.
- Thus φ_(χ_1)=1/4.

- First consider χ^(j)!=χ_1.

(7.1) exp(-Mλ)/B_1(λ)
=(λ/sinh(Kλ/2))^2*(1+1/(4λ^2))*exp(-(M-K)λ).

- First two factors decrease in λ; whole expression decreases for M>=K.
- Hence for ρ∈𝓡_m∩Z(χ^(j)),

(7.2) exp(-Mλ_ρ)<=exp(-Mλ^(j,m))/B_1(λ^(j,m))*B_1(λ_ρ).

- Lemma 9:

(7.3) sum_(ρ∈𝓡_m∩Z(χ^(j)))exp(-Mλ_ρ)
<=exp(-Mλ^(j,m))/B_1(λ^(j,m))*sum_(ρ∈𝓡_m∩Z(χ^(j)))B_1(λ_ρ)
<=exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m)).

- exp(-2x_1λ)/B_2(λ) and C_1(λ) decreasing.
- Therefore, for M>=2x_1+K,

(7.4) exp(-Mλ)C_1(λ)/(B_1(λ)B_2(λ))

is decreasing.
- χ^(j)!=χ_1 implies λ^(j,m)>=λ_2.
- Thus

(7.5) sum_(j,m:χ^(j)!=χ_1,χ_0)sum_(ρ∈𝓡_m∩Z(χ^(j)))exp(-Mλ_ρ)
<=exp(-Mλ_2)C_1(λ_2)/(B_2(λ_2)B_1(λ_2))
*sum_(j,m:χ^(j)!=χ_1,χ_0)B_2(λ^(j,m)).

[note: (7.1) as printed is missing a factor 1/4 relative to the definition of B_1 in Lemma 9. The asserted monotonicity is unaffected by this constant factor.]

[p. 34]

- Now consider χ_1, treating ρ_1∈𝓡_0 separately.
- Rectangles m!=0:

(7.6) sum_(m!=0)sum_(ρ∈𝓡_m∩Z(χ_1))exp(-Mλ_ρ)
<=exp(-Mλ'_1)C_1(λ'_1)/(B_2(λ'_1)B_1(λ'_1))
*sum_(m!=0:χ^(j)=χ_1)B_2(λ^(j,m)).

- Rectangle 𝓡_0:

(7.7) sum_(ρ∈𝓡_0∩Z(χ_1))exp(-Mλ_ρ)
<=exp(-Mλ_1)+exp(-Mλ'_1)/B_1(λ'_1)*sum_(ρ∈𝓡_0∩Z(χ),ρ!=ρ_1) B_1(λ_ρ)
<=exp(-Mλ_1)+exp(-Mλ'_1)/B_1(λ'_1)*sum_(ρ∈𝓡_0∩Z(χ)) B_1(λ_ρ)
<=exp(-Mλ_1)+exp(-Mλ'_1)C_1(λ_1)/B_1(λ'_1).

- B_2,C_1 decreasing:

(7.8) sum_(ρ∈𝓡_0∩Z(χ_1))exp(-Mλ_ρ)
<=exp(-Mλ_1)+(exp(-Mλ'_1)C_1(0)/(B_1(λ'_1)B_2(λ'_1)))*B_2(λ_1).

- Combine (7.6),(7.8):

(7.9) sum_(j,m:χ^(j)=χ_1)sum_(ρ∈𝓡_m∩Z(χ_1))exp(-Mλ_ρ)
<=exp(-Mλ_1)+exp(-Mλ'_1)C_1(0)/(B_1(λ'_1)B_2(λ'_1))
*sum_(j,m:χ^(j)=χ_1)B_2(λ^(j,m)).

- Combine (7.5),(7.9), use Lemma 10:

(7.10) sum_(χ!=χ_0)sum_(ρ∈𝓡∩Z(χ))exp(-Mλ_ρ)
<=exp(-Mλ_1)+C_4(λ'_1,λ_2)sum_(j,m)B_2(λ^(j,m))
<=exp(-Mλ_1)+C_4(λ'_1,λ_2)C_2,

where

(7.11) C_4(λ'_1,λ_2)=max(
exp(-Mλ_2)C_1(λ_2)/(B_1(λ_2)B_2(λ_2)),
exp(-Mλ'_1)C_1(0)/(B_1(λ'_1)B_2(λ'_1))).

- [10], Lemmas 8.4,8.8: for any δ>0 and all q>=q_0(δ),

(7.12) λ'_1,λ_2>=(12/11-δ)log(λ_1^(-1)).

- [10], Tables 4,7: for λ_1<=0.35,

(7.13) λ'_1>=2.19, λ_2>=1.42.

- C_4 decreasing in λ'_1,λ_2.
- For any constant B satisfying 0<=B<=M-K-2x_1,

(7.14) C_4(λ'_1,λ_2)
<=exp(-(12/11-δ)B log(λ_1^(-1)))
*max(
exp(-(M-B)*1.42)C_1(1.42)/(B_1(1.42)B_2(1.42)),
exp(-(M-B)*2.19)C_1(0)/(B_1(2.19)B_2(2.19))).

- Choose

(7.15) B=1, δ=0.01, K=0.66.

[p. 35]

(7.16) w=0.115, u_0=0.564, u_1=0.620.

(7.17) v=0.964, x_0=1.413, x_1=1.623.

- For M=7.5, calculate

(7.18) sum_(χ!=χ_0)sum_(ρ∈𝓡∩Z(χ))exp(7.5λ_ρ)
<=exp(-7.5λ_1)+2.38λ_1^1.08.

- RHS equals 1 at λ_1=0, decreases there, and is strictly convex for λ_1>0.
- Therefore at most one turning point, a minimum if it exists.
- At λ_1=0.35, RHS=0.8628....
- Consequently RHS<1 on [η,0.35] for M>=7.5.

[note: (7.18) prints exp(+7.5λ_ρ) on the LHS, inconsistent with the negative exponent in the target weighted zero sum. Equation (7.10) uses the full B_2 sum although the numerical estimate proved in (6.76) is restricted to λ^(j,m)>=0.35; the representative belonging to ρ_1 may lie below that cutoff. This application is not reconciled in the source passage.]

#### 7.2. No zeros close to 1

[p. 35]

- Assume λ_1>=0.35.
- For χ^(j)!=χ_1,bar(χ_1), Lemma 9 gives

(7.19) sum_(ρ∈𝓡∩Z(χ^(j)))exp(-Mλ_ρ)
<=sum_m exp(-Mλ^(j,m))/B_1(λ^(j,m))*sum_(ρ∈𝓡_m∩Z(χ^(j)))B_1(λ_ρ)
<=sum_m exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m)).

- Separate ρ_1 and possible conjugate zero, and χ_1 and possible conjugate character.

(7.20) n_1(χ_1)=2 if χ_1 complex; 1 otherwise.

(7.21) n_2(χ_1)=2 if χ_1 real and ρ_1 complex; 1 otherwise.

(7.22) n_3(χ_1)=2 if χ_1 real, ρ_1 complex and ρ_1∉𝓡_0; 1 otherwise.

(7.23) sum_(ρ∈𝓡∩Z(χ_1))exp(-Mλ_1)
=n_2(χ_1)exp(-Mλ_ρ)
+sum_m sum_(ρ∈𝓡_m∩Z(χ_1):ρ!=ρ_1,bar(ρ_1))exp(-Mλ_ρ).

- Separate rectangle 𝓡_(m_1) containing ρ_1.
- If χ_1 real and ρ_1 complex, also separate rectangle 𝓡_(m_2) containing bar(ρ_1), if distinct.
- In these rectangles λ_ρ=λ_1 or λ_ρ>=λ'_1.
- Other rectangles have λ_ρ>=λ^(j,m).

[note: (7.23) interchanges λ_1 and λ_ρ in its first two exponential terms.]

[p. 36]

- Apply Lemma 9 to ordinary and distinguished rectangles separately:

(7.24) sum_(ρ∈𝓡∩Z(χ_1))exp(-Mλ_ρ)
=n_2(χ_1)exp(-Mλ_1)
+sum_(ρ∈(𝓡_(m_1)∪𝓡_(m_2))∩Z(χ_1):ρ!=ρ_1,bar(ρ_1))exp(-Mλ_ρ)
+sum_(m!=m_1,m_2)sum_(ρ∈𝓡_m∩Z(χ_1))exp(-Mλ_ρ)
<=sum_(m!=m_1,m_2) exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))
+exp(-Mλ'_1)/B_1(λ'_1)*sum_(ρ∈(𝓡_(m_1)∪𝓡_(m_2))∩Z(χ_1))B_1(λ_ρ)
+n_2(χ_1)*(exp(-Mλ_1)-exp(-Mλ'_1)B_1(λ_1)/B_1(λ'_1))
<=sum_(m!=m_1,m_2)exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))
+n_3(χ_1)*exp(-Mλ'_1)C_1(λ_1)/B_1(λ'_1)
+n_2(χ_1)*(exp(-Mλ_1)-exp(-Mλ'_1)B_1(λ_1)/B_1(λ'_1))
<=(n_2(χ_1)B_1(λ_1)-n_3(χ_1)C_1(λ_1))
*(exp(-Mλ_1)/B_1(λ_1)-exp(-Mλ'_1)/B_1(λ'_1))
+sum_m exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m)).

- If χ_1 complex, same argument for bar(χ_1).
- Combine (7.19),(7.24):

(7.25) sum_(χ!=χ_0)sum_(ρ∈𝓡∩Z(χ))exp(-Mλ_ρ)
<=sum_(m,j)exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))+A_1,

where

(7.26) A_1=n_1(χ_1)*(n_2(χ_1)B_1(λ_1)-n_3(χ_1)C_1(λ_1))
*(exp(-Mλ_1)/B_1(λ_1)-exp(-Mλ'_1)/B_1(λ'_1)).

- Fix constant Λ to be chosen later.
- Use Lemma 10 for λ^(j,m)>Λ, Lemma 11 for λ^(j,m)<=Λ.

(7.27) sum_(j,m:λ^(j,m)>Λ) exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))
=sum_(j,m) (exp(-Mλ^(j,m))C_1(λ^(j,m))/(B_1(λ^(j,m))B_2(λ^(j,m))))*B_2(λ^(j,m)).

[note: the restriction λ^(j,m)>Λ disappears in the printed RHS of (7.27).]

[p. 37]

- exp(-Kλ)/B_1(λ), exp(-2x_1λ)/B_2(λ), C_1(λ) decreasing.
- Thus for M>=K+2x_1,

(7.28) sum_(j,m:λ^(j,m)>Λ)exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))
<=exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ))*sum_(j,m:λ^(j,m)>Λ)B_2(λ^(j,m))
=exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ))
*(sum_(j,m)B_2(λ^(j,m))-sum_(j,m:λ^(j,m)<=Λ)B_2(λ^(j,m)))
<=exp(-MΛ)C_1(Λ)C_2/(B_1(Λ)B_2(Λ))
-exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ))*sum_(j,m:λ^(j,m)<=Λ)B_2(λ^(j,m)).

- Therefore

(7.29) sum_(m,j)exp(-Mλ^(j,m))C_1(λ^(j,m))/B_1(λ^(j,m))
<=exp(-MΛ)C_1(Λ)C_2/(B_1(Λ)B_2(Λ))
+sum_(j,m:λ^(j,m)<=Λ)
(exp(-Mλ^(j,m))C_1(λ^(j,m))/(B_1(λ^(j,m))B_2(λ^(j,m)))
-exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ)))*B_2(λ^(j,m)).

- Remaining sum to evaluate:

(7.30) sum_(j,m:λ^(j,m)<=Λ)
(exp(-Mλ^(j,m))C_1(λ^(j,m))/(B_1(λ^(j,m))B_2(λ^(j,m)))
-exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ)))*B_2(λ^(j,m)).

- Define

(7.31) D(λ)=(exp(-Mλ)C_1(λ)/(B_1(λ)B_2(λ))
-exp(-MΛ)C_1(Λ)/(B_1(Λ)B_2(Λ)))*B_2(λ).

- D decreasing and nonnegative for λ<=Λ.
- Put λ*=min(λ'_1,λ_2). Separate the representatives corresponding to λ_1:

(7.32) sum_(j,m:λ^(j,m)<=Λ)D(λ^(j,m))
=n_3(χ_1)n_1(χ_1)D(λ_1)+sum_(j,m:λ*<=λ^(j,m)<=Λ)D(λ^(j,m)).

- Set Λ_r=Λ-0.01r.
- Choose s such that Λ_(s+1)<=λ*<Λ_s.
- Split into intervals Λ_(r+1)<=λ^(j,m)<Λ_r.
- By monotonicity,

(7.33) sum_(j,m:λ*<=λ^(j,m)<=Λ)D(λ^(j,m))
<=sum_(r=0..s-1)sum_(j,m:Λ_(r+1)<=λ^(j,m)<=Λ_r)D(λ^(j,m))
+sum_(j,m:λ*<=λ^(j,m)<=Λ_s)D(λ^(j,m))
<=(N*(Λ_s)-n_1(χ_1)n_3(χ_1))D(λ*)
+sum_(r=0..s-1)(N*(Λ_r)-N*(Λ_(r+1)))D(Λ_(r+1)).

[p. 38]

- Abel's identity; D(Λ)=0:

(7.34) sum_(j,m:λ*<=λ^(j,m)<=Λ)D(λ^(j,m))
<=-n_1(χ_1)n_3(χ_1)D(λ*)
+N*(Λ_s)(D(λ*)-D(Λ_s))
+sum_(r=0..s-1)N*(Λ_r)(D(Λ_(r+1))-D(Λ_r)).

- Since D(Λ_(r+1))>=D(Λ_r) and D(λ*)>=D(Λ_s), replace N* by an upper bound N*_0:

(7.35) sum_(j,m:λ*<=λ^(j,m)<=Λ)D(λ^(j,m))
<=-n_1(χ_1)n_3(χ_1)D(λ*)+N*_0(Λ_s)D(λ*)
+sum_(r=0..s-1)(N*_0(Λ_r)-N*_0(Λ_(r+1)))D(Λ_(r+1)).

- Hence

(7.36) sum_(j,m:λ^(j,m)<=Λ)D(λ^(j,m))
<=n_1(χ_1)n_3(χ_1)(D(λ_1)-D(λ*))+N*_0(Λ_s)D(λ*)
+sum_(r=0..s-1)(N*_0(Λ_r)-N*_0(Λ_(r+1)))D(Λ_(r+1)).

- Combine (7.25),(7.29),(7.36):

(7.37) sum_(χ!=χ_0)sum_(ρ∈𝓡∩Z(χ))exp(-Mλ_ρ)
<=exp(-MΛ)C_1(Λ)C_2/(B_1(Λ)B_2(Λ))
+sum_(r=0..s-1)(N*_0(Λ_r)-N*_0(Λ_(r+1)))D(Λ_(r+1))
+N*_0(Λ_s)D(λ*)+A'_1,

where

(7.38) A'_1=
n_1(χ_1)n_2(χ_1)B_1(λ_1)
*(exp(-Mλ_1)/B_1(λ_1)-exp(-Mλ'_1)/B_1(λ'_1))
+n_1(χ_1)n_3(χ_1)
*(D(λ_1)-D(λ*)-C_1(λ_1)*(exp(-Mλ_1)/B_1(λ_1)-exp(-Mλ'_1)/B_1(λ'_1))).

- Consider λ_1∈[λ_11,λ_12], λ_2>=λ_21, λ'_1>=λ'_11.
- By definition N*_0(Λ_s)>=n_1(χ_1)n_3(χ_1).
- Coefficient of D(λ*) positive, as stated.
- D decreasing => RHS of (7.37) decreases as λ_2 increases.
- B_1(λ_1) occurs n_2(χ_1)/n_3(χ_1) times in sum_(ρ∈𝓡_0∩Z(χ_1)) B_1(λ_ρ).
- Sum <=C_1(λ_1), all terms positive; hence

(7.39) n_2(χ_1)B_1(λ_1)<=n_3(χ_1)C_1(χ_1).

[note: (7.39) prints C_1(χ_1) instead of C_1 evaluated at a real-part deficit. The coefficient argument establishes nonnegativity from the stated non-strict inequality, not strict positivity.]

[p. 39]

- Expand A'_1; RHS of (7.37) also decreases with λ'_1.
- Replace λ'_1 by λ'_11 and λ_2 by λ_21.
- Dependence on λ_1 becomes

(7.40) n_1(χ_1)n_2(χ_1)B_1(λ_1)
*(exp(-Mλ_1)/B_1(λ_1)-exp(-Mλ'_11)/B_1(λ'_11))
+n_1(χ_1)n_3(χ_1)
*(exp(-Mλ'_11)C_1(λ_1)/B_1(λ'_11)
-exp(-MΛ)C_1(Λ)B_2(λ_1)/(B_1(Λ)B_2(Λ)))+C,

where C independent of λ_1.

- Bound by

(7.41) <=2B_1(λ_11)
*(exp(-Mλ_11)/B_1(λ_11)-exp(-Mλ'_11)/B_1(λ'_11))
+n_1(χ_1)n_3(χ_1)
*(exp(-Mλ'_11)C_1(λ_11)/B_1(λ'_11)
-exp(-MΛ)C_1(Λ)B_2(λ_12)/(B_1(Λ)B_2(Λ)))+C.

- Therefore

(7.42) sum_(χ!=χ_0)sum_(ρ∈𝓡∩Z(χ))exp(-Mλ_ρ)
<=exp(-MΛ)C_1(Λ)C_2/(B_1(Λ)B_2(Λ))
+sum_(r=0..s-1)(N*_0(Λ_r)-N*_0(Λ_(r+1)))D(Λ_(r+1))
+N*_0(Λ_s)D(λ*)+A''_1,

where

(7.43) A''_1=
2B_1(λ_11)*(exp(-Mλ_11)/B_1(λ_11)-exp(-Mλ'_11)/B_1(λ'_11))
+n_4*(exp(-Mλ'_11)C_1(λ_11)/B_1(λ'_11)
-exp(-MΛ)C_1(Λ)B_2(λ_12)/(B_1(Λ)B_2(Λ))-D(λ*)).

- Choose n_4∈{1,2} to maximise A''_1.

(7.44) M=7.999.

- Cover λ_1>=0.35 by the ranges of Table 2, p. 40.
- For each range, use lower bounds for λ'_1,λ_2 from [25], Tabellen 2,3,7, and [10], Tables 4,7.
- Use N*_0 from Table 1, pp. 31-32.
- Choose Λ and evaluate RHS of (7.42), obtaining Table 2.
- Every computed bound <0.99.
- Expression decreasing in M; source claims the bound holds for every M>=7.8.
- Proposition 5 established by taking ε=10^(-3), according to the source.

[note: (7.44) evaluates M=7.999. Monotonicity alone extends this evaluation to M>=7.999, not M>=7.8 as claimed in the next sentence. Theorem 1 and Proposition 5 use the respective exponents 8 and 7.999. The final choice ε=10^(-3) also needs to be read together with the small-ε requirements of Section 5 and the margin in Section 7.1. No independent proof certification or numerical optimisation has been performed here.]

## Computations

### Second zero-density estimate

[p. 26]

Method: Mathematica NMaximize, direct summation, and integral comparison.

- Parameters: (6.73),(6.74).
- λ_min=0.35.
- Optimise (6.61) for λ_(1)>=λ_min.
- Optimise (6.69) for λ>=λ_min, c-1<=t<=c+1, separately for c=1,...,6.
- Evaluate (6.70) directly for 7<=c<=101.
- Bound c>=102 by (6.71).
- Combine via (6.72).
- Result: G_2<=0.650.
- Resulting B_2 weighted-sum bound: 11.9288 in (6.76).
- Claimed parameter slack δ=10^(-10).
- Time, precision, optimisation tolerances and certification method: not reported.
- Individual values of G_(2,c): not reported.

### Third zero-density estimate

[p. 29-30]

Method: Mathematica NMaximize for (6.101), direct evaluation of (6.103), and finite parameter search.

- For each λ_11∈{0.35,0.40,0.44,0.52,0.60,0.66,6/7}, assume λ_1>=λ_11.
- Test γ∈{1.00,1.01,...,1.60}.
- Use g,G from (6.97),(6.98).
- Evaluate G_(3,0) via (6.100).
- Numerically maximise over c-1<=t<=c+1 for c=1,...,5.
- For c>=6, use (6.102),(6.103).
- Stop accumulating positive upper bounds when G_4(-λ_11,c-1)<=g(0)/6.
- Choose γ giving best bound subject to (6.79).
- Evaluate Lemma 16 for the tabulated λ.
- Individual optimal γ, optimisation tolerances, running time and precision: not reported.

[p. 31]

Table 1. Third zero-density estimate.

Columns after λ give upper bounds for N*(λ) under the indicated lower bound on λ_1. A dash or empty field is retained from the source; inf denotes its printed infinite bound.

| λ | >=0.35 | >=0.40 | >=0.44 | >=0.52 | >=0.60 | >=0.66 | >=6/7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.74 | 30 | 29 | 28 | 27 | 26 | 26 | - |
| 0.75 | 31 | 30 | 29 | 28 | 27 | 26 | - |
| 0.76 | 32 | 31 | 30 | 29 | 28 | 27 | - |
| 0.77 | 33 | 32 | 31 | 30 | 29 | 28 | - |
| 0.78 | 34 | 33 | 32 | 31 | 29 | 29 | - |
| 0.79 | 35 | 34 | 33 | 32 | 30 | 29 | - |
| 0.80 | 36 | 35 | 34 | 32 | 31 | 30 | - |
| 0.81 | 37 | 36 | 35 | 33 | 32 | 31 | - |
| 0.82 | 38 | 37 | 36 | 34 | 33 | 32 | - |
| 0.83 | 40 | 38 | 37 | 35 | 34 | 33 | - |
| 0.84 | 41 | 39 | 38 | 37 | 35 | 34 | - |
| 0.85 | 42 | 41 | 40 | 38 | 36 | 35 | - |
| 0.86 | 44 | 42 | 41 | 39 | 37 | 36 | - |
| 0.87 | 45 | 44 | 42 | 40 | 38 | 37 | 34 |
| 0.88 | 47 | 45 | 44 | 41 | 39 | 38 | 35 |
| 0.89 | 49 | 47 | 45 | 43 | 41 | 39 | 36 |
| 0.90 | 51 | 49 | 47 | 44 | 42 | 40 | 37 |
| 0.91 | 53 | 50 | 49 | 46 | 43 | 42 | 38 |
| 0.92 | 55 | 52 | 51 | 47 | 45 | 43 | 39 |
| 0.93 | 57 | 54 | 52 | 49 | 46 | 44 | 40 |
| 0.94 | 59 | 57 | 55 | 51 | 48 | 46 | 41 |
| 0.95 | 62 | 59 | 57 | 53 | 49 | 47 | 43 |
| 0.96 | 65 | 61 | 59 | 55 | 51 | 49 | 44 |
| 0.97 | 68 | 64 | 61 | 57 | 53 | 51 | 45 |
| 0.98 | 71 | 67 | 64 | 59 | 55 | 52 | 47 |
| 0.99 | 74 | 70 | 67 | 61 | 57 | 54 | 48 |
| 1.00 | 78 | 73 | 70 | 64 | 59 | 56 | 50 |
| 1.01 | 82 | 77 | 73 | 67 | 62 | 58 | 51 |
| 1.02 | 86 | 80 | 76 | 70 | 64 | 61 | 53 |
| 1.03 | 91 | 84 | 80 | 73 | 67 | 63 | 55 |
| 1.04 | 96 | 89 | 84 | 76 | 70 | 66 | 57 |
| 1.05 | 101 | 94 | 88 | 80 | 73 | 68 | 59 |
| 1.06 | 108 | 99 | 93 | 83 | 76 | 71 | 61 |
| 1.07 | 114 | 105 | 98 | 88 | 79 | 74 | 63 |
| 1.08 | 122 | 111 | 104 | 92 | 83 | 78 | 65 |
| 1.09 | 131 | 118 | 110 | 97 | 87 | 81 | 68 |
| 1.10 | 141 | 127 | 117 | 103 | 91 | 85 | 71 |
| 1.11 | 152 | 136 | 125 | 109 | 96 | 89 | 73 |
| 1.12 | 164 | 146 | 134 | 115 | 101 | 94 | 76 |
| 1.13 | 179 | 157 | 143 | 122 | 107 | 98 | 80 |
| 1.14 | 197 | 171 | 155 | 130 | 113 | 104 | 83 |
| 1.15 | 218 | 186 | 167 | 139 | 120 | 110 | 87 |
| 1.16 | 243 | 205 | 182 | 150 | 128 | 116 | 91 |

[p. 32]

Table 1 continued.

| λ | >=0.35 | >=0.40 | >=0.44 | >=0.52 | >=0.60 | >=0.66 | >=6/7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.17 | 274 | 226 | 199 | 161 | 136 | 123 | 95 |
| 1.18 | 313 | 253 | 220 | 175 | 146 | 131 | 100 |
| 1.19 | 365 | 286 | 244 | 190 | 156 | 140 | 105 |
| 1.20 | 435 | 328 | 274 | 208 | 169 | 149 | 110 |
| 1.21 | 536 | 383 | 312 | 229 | 183 | 160 | 116 |
| 1.22 | 695 | 458 | 361 | 255 | 199 | 173 | 123 |
| 1.23 | 981 | 568 | 426 | 286 | 218 | 187 | 130 |
| 1.24 | 1642 | 742 | 518 | 326 | 241 | 203 | 138 |
| 1.25 | 4835 | 1063 | 658 | 377 | 268 | 222 | 146 |
| 1.26 | inf | 1844 | 895 | 446 | 301 | 245 | 156 |
| 1.27 | | 6602 | 1382 | 543 | 343 | 272 | 167 |
| 1.28 | | inf | 2967 | 690 | 397 | 305 | 179 |
| 1.29 | | | inf | 940 | 470 | 347 | 193 |
| 1.30 | | | | 1457 | 573 | 400 | 208 |
| 1.31 | | | | 3156 | 729 | 471 | 226 |
| 1.32 | | | | inf | 995 | 569 | 247 |
| 1.33 | | | | | 1549 | 716 | 272 |
| 1.34 | | | | | 3398 | 958 | 302 |
| 1.35 | | | | | inf | 1433 | 338 |
| 1.36 | | | | | | 2782 | 382 |
| 1.37 | | | | | | 35205 | 438 |
| 1.38 | | | | | | inf | 513 |
| 1.39 | | | | | | | 614 |
| 1.40 | | | | | | | 763 |
| 1.41 | | | | | | | 998 |
| 1.42 | | | | | | | 1430 |
| 1.43 | | | | | | | 2480 |
| 1.44 | | | | | | | 8791 |
| 1.45 | | | | | | | inf |

### Evaluation of the close-zero case

[p. 34-35]

- Range η<=λ_1<=0.35.
- Inputs: (7.12),(7.13).
- Parameters: B=1, δ=0.01, K=0.66; remaining parameters (7.16),(7.17).
- Set M=7.5.
- Evaluate (7.14) and substitute in (7.10).
- Obtained coefficient 2.38, exponent 1.08 in (7.18).
- At λ_1=0.35, exp(-7.5λ_1)+2.38λ_1^1.08=0.8628..., as reported.
- Convexity establishes the bound below 1 over the indicated interval.
- Running time and numerical precision: not reported.

### Final weighted-zero-sum calculation

[p. 39-40]

- M=7.999.
- Cover λ_1>=0.35 by intervals [λ_11,λ_12].
- Input lower bounds λ_21,λ'_11 from [10],[25].
- Use Table 1 for N*_0.
- Choose cutoff Λ; mesh spacing 0.01.
- Evaluate (7.42),(7.43), taking the larger choice for n_4∈{1,2}.
- Table 2 gives the source's calculations.

[p. 40]

Table 2. Calculation of the RHS of (7.42) for different ranges of λ_1.

| λ_11 | λ_12 | λ_21 | λ'_11 | Λ | Total RHS of (7.42) |
|---:|---:|---:|---:|---:|---:|
| 0.35 | 0.40 | 1.29 | 2.10 | 1.29 | 0.8579... |
| 0.40 | 0.44 | 1.18 | 2.03 | 1.27 | 0.9821... |
| 0.44 | 0.46 | 1.08 | 1.66 | 1.28 | 0.9213... |
| 0.46 | 0.48 | 1.08 | 1.53 | 1.28 | 0.9120... |
| 0.48 | 0.50 | 1.08 | 1.47 | 1.28 | 0.9041... |
| 0.50 | 0.52 | 1.00 | 1.40 | 1.28 | 0.9304... |
| 0.52 | 0.54 | 1.00 | 1.34 | 1.31 | 0.8049... |
| 0.54 | 0.56 | 0.92 | 1.28 | 1.31 | 0.8427... |
| 0.56 | 0.58 | 0.92 | 1.23 | 1.31 | 0.8385... |
| 0.58 | 0.60 | 0.92 | 1.18 | 1.31 | 0.8349... |
| 0.60 | 0.62 | 0.85 | 1.13 | 1.34 | 0.7782... |
| 0.62 | 0.64 | 0.85 | 1.09 | 1.34 | 0.7756... |
| 0.64 | 0.66 | 0.79 | 1.04 | 1.34 | 0.8363... |
| 0.66 | 0.68 | 0.79 | 1.00 | 1.36 | 0.7652... |
| 0.68 | 0.70 | 0.79 | 0.96 | 1.36 | 0.7636... |
| 0.70 | 0.72 | 0.745 | 0.93 | 1.36 | 0.8241... |
| 0.72 | 0.74 | 0.745 | 0.91 | 1.36 | 0.8229... |
| 0.74 | 0.76 | 0.745 | 0.89 | 1.36 | 0.8219... |
| 0.76 | 0.78 | 0.76 | 0.86 | 1.36 | 0.7988... |
| 0.78 | 0.80 | 0.78 | 0.84 | 1.36 | 0.7708.. |
| 0.80 | 0.82 | 0.80 | 0.83 | 1.36 | 0.7463... |
| 0.82 | 0.86 | 0.82 | 0.827 | 1.36 | 0.7243... |
| 0.86 | inf | 0.86 | 0.86 | 1.44 | 0.5110... |

- Largest reported RHS: 0.9821..., for 0.40<=λ_1<=0.44.
- All reported values below 0.99.
- Final ε chosen by the author: 10^(-3).
- Running time, working precision, code and certified rounding procedure: not reported.
- No numerical value for q_1,q_2,q_3(ε),q_4,q_5,q_6 is supplied.

[note: table numbering follows the PDF. The LaTeX-derived Markdown calls the final table Table 1 and uses unresolved section-based references for the earlier density table. The PDF labels them Table 1 and Table 2 respectively.]

## Remarks

[p. 1-3]

- Montgomery's conjecture concerns extending the asymptotic π(x;q,a)~x/(φ(q)log x) uniformly to q<=x^(1-δ).
- Improvement of the range of the asymptotic would exclude zeros of Dirichlet L-functions in corresponding regions.
- For bounded log x/log q, the constant 2 in the upper bound is essentially the strongest attainable without excluding η-Siegel zeros for some η>0.
- The effective lower bound in Theorem 2 and the ineffective bound in Theorem 3 are likewise described as essentially best possible without improvements concerning Siegel zeros.
- Theorem 4 shows that excluding exceptionally close zeros gives prime counts of the expected order, rather than proving the full expected asymptotic.
- The main technical requirement beyond the methods for Linnik's constant is controlling zeros with imaginary parts of order 1, rather than order 1/log q.

[p. 9-10]

- The author notes that a direct approach using the log-free density estimate would require an explicit estimate of C_3 and would likely yield a very large threshold for log x/log q.
- Weighted density estimates permit a substantially more quantitative exponent.

[p. 30]

- The third density estimate has bounds approximately four times larger than Heath-Brown's Table 13, but counts occupied character-rectangle pairs rather than characters.

[p. 39-41]

- No separate open-problem list or concluding improvement programme is given.
- Acknowledgments and bibliography omitted according to protocol.
- This digest covers the supplied arXiv v2, not a separately verified copy of the published journal article.
- Apparent mathematical and typographical inconsistencies have been marked where identified. They have not been repaired.
- All numerical tables and optimisation results are source-reported. Their correctness, the global validity of numerical maxima, and the mathematical sufficiency of the inconsistent intermediate formulas have not been independently established.
- Consequently, completion of this digest is not equivalent to checked status or independent validation of the paper's proofs.

## Cites

[p. 40-41]

[7] Graham 1978: asymptotic for the Selberg-sieve divisor-square sum, used in (6.46) and hence Lemma 15.

[8] Graham 1981: weighted zero-density method underlying the second density estimate.

[9] Graham 1977: constants for the exceptional-zero analysis, used with [10] in (4.2).

[10] Heath-Brown 1992: zero-free regions and least prime in an arithmetic progression. Principal analytic dependency:
- Equation (1.4): zero-density constant used in (4.2).
- Lemma 4.1: extension of the boundary transform inequality in (6.8).
- Lemmas 5.2,5.3: estimates of weighted prime and zero sums in (6.10),(6.80),(6.88),(6.90),(6.91).
- Lemma 6.1: enlarged applicability region (6.3).
- Lemmas 8.4,8.8: logarithmic lower bounds for λ'_1,λ_2 in (7.12).
- Section 11, pp. 317-319: zero-detecting weighted sum, divisor-weight estimates, and duality method in Lemmas 12-15.
- Equation (11.14): input to (6.25), Lemma 14.
- Section 12: third zero-density estimate, Lemma 16.
- Section 13 and Lemma 13.3: smoothing and first density estimate.
- Sections 14,15: final weighted-zero-sum argument.
- Tables 4,7: numerical lower bounds for λ'_1,λ_2.
- Table 13: comparison with earlier character-counting density estimates.

[13] Jutila 1977: integrated exponential weights used in extending the second density estimate from characters to zeros.

[17] Montgomery and Vaughan 1973: classical Brun-Titchmarsh theorem (1.a); partial summation bound (3.2); short-interval Brun-Titchmarsh inequality (5.7), used in smoothing error (5.10).

[20] Pintz 1976: Theorem 3, effective lower bound λ_1>>log q/q^(1/2), used for Theorem 2.

[21] Siegel 1936: ineffective lower bound λ_1>=2q^(-ε) for q>=C(ε), used for Theorem 3.

[25] Xylouris 2011: estimates for zeros of Dirichlet L-functions.
- Tabelle 11: reality and simplicity of the zero when η<=λ_1<=0.35, used in Section 7.1.
- Tabellen 2,3,7: lower bounds for λ'_1 and λ_2, used in the interval calculations of Section 7.2.
- Zero estimates applicable after the modification leading to (6.3).
- Choice of positive-transform weight used in (6.97).
