L028 | pp 1-23 of 23 | done

# On the generalization of Bertrand's postulate that there are always primes between x and 2x

## Results

[p. 2] (Part I; conclusion p. 12) For every x >= 48, there is a prime between x and (9/8)x.

[p. 2] (Part II; conclusion pp. 22-23) For every x >= 7, there is a prime between x and 2x in each of the four progressions 3n+1, 3n+2, 4n+1, 4n+3.

[p. 23] In fact, for 24 <= x < 10^6 there is a prime between x and 2x in each of 12n+1 and 12n-1.

## Notation

[p. 3] p always prime; m a positive integer in sums over p^m. θ(x) = sum_(p<=x) log p; ψ(x) = sum_(p^m<=x) log p. s = σ+it; a_n = ψ(n)-ψ(n-1) (I(2)). ζ(s) = sum_(ν>=1) 1/ν^s for σ > 1. ρ = ρ_1+iρ_2 runs over nontrivial ζ zeros, counted with multiplicity; 0 < ρ_1 < 1.

[p. 4] int_(2) means the upward integral along σ=2; α(x) = sum_(ν<=x) a_ν log^3(x/ν). b_i are constants. y > 0; Δ is the fourth difference in log x, with step log(1+y).

[p. 9] N(T) counts nontrivial zeros with ordinate between 0 and T, with multiplicity; R(T), Q(T) are its smooth and error terms in I(13).

[p. 12] χ a character mod k, k a natural number; L(s,χ) = sum_(ν>=1) χ(ν)/ν^s for σ > 1; h = φ(k); (l,k)=1. In Part II §2 onward χ is the real primitive odd nonprincipal character for k=3 or 4; χ_1 is the principal character. ρ* = ρ_1*+iρ_2* runs over nontrivial L(s,χ) zeros; N(T) there counts these zeros instead; R(z), J(z) mean real and imaginary parts. For χ_1, p=3 if k=3 and p=2 if k=4. A prime on a sum over μ omits μ=0. c_i,d_i constants.

[p. 20] β(x) = β(x;k,l) = sum_(ν<=x, ν≡l mod k) a_ν log^3(x/ν); Δ in Part II uses β instead of α. Numbering restarts in Part II; cross-part references below explicitly identify the part. PDF p. 1 is the library cover, pp. 2-23 are printed pp. 505-526.

## Proofs

### Part I, §1: integral representation

[p. 3]

(1) ψ(x)-2ψ(sqrt(x)) <= θ(x) <= ψ(x).

- ψ(x) = θ(x)+θ(sqrt(x))+θ(x^(1/3))+... <= definition.
- ψ(x)-2ψ(sqrt(x)) = θ(x)-θ(sqrt(x))+θ(x^(1/3))-... <= θ(x) <= ψ(x), by decreasing θ(x^(1/m)) and nonnegativity.

(2) a_n = ψ(n)-ψ(n-1).

(3) ζ'(s)/ζ(s) = -sum_(ν>=1) a_ν/ν^s for σ>1 <= [7].

[p. 4]

(4) (1/(2πi)) int_(2) y^s/s^4 ds = 0 for 0<y<1; = (1/6)log^3 y for y>=1 <= [8] (same proof as the s^2 case).

(5) -(1/(2πi)) int_(2) (x^s/s^4)(ζ'(s)/ζ(s)) ds = (1/6)sum_(ν<=x) a_ν log^3(x/ν).

- Substitute (3), interchange sum and integral to obtain sum_(ν>=1) a_ν/(2πi) int_(2) (x/ν)^s/s^4 ds <= absolute convergence.
- Apply (4).

### Part I, §2: residues

[p. 4]

(5') α(x)/6 = -(1/(2πi)) int_(2) (x^s/s^4)(ζ'(s)/ζ(s)) ds <= (5).

[p. 5]

(6) α(x)/6 = x - sum_ρ x^ρ/ρ^4 - sum_(n>=1) x^(-2n)/(2n)^4 - b_0-b_1 log x-b_2 log^2 x-b_3 log^3 x.

- Integrate the integrand in (5') round the rectangle with vertices 2-iT, 2+iT, -(2m+1)+iT, -(2m+1)-iT, m a positive integer, T>0 not a zero ordinate. The right integral equals the upward left integral plus the upper integral from left to right minus the lower integral from left to right, plus 2πi times the sum of residues.
- Each horizontal integral has modulus < c x^3 log T/((x-1)T^4) <= [9]; tends to 0 as T->inf for x>1 (c constant).
- On σ=-(2m+1), |ζ'/ζ| < c_1 log|s| < c_1 log(|t|+2m+1) <= [10]. Thus the modulus of the infinite left integral is < c_1 x^(-(2m+1)) int_(-inf)^inf log(|t|+2m+1)/((2m+1)^4+t^4) dt ->0 as m->inf for x>1.
- Residues in σ<2: at s=1, -x <= [11]; at a nontrivial zero ρ of multiplicity k, k x^ρ/ρ^4 (sum over zeros with multiplicity is absolutely convergent); at s=-2n, n>=1, x^(-2n)/(2n)^4 (sum convergent for x>=1).
- At s=0, ζ'/ζ regular: expand ζ'/ζ=a_0+a_1 s+a_2 s^2+... locally and x^s=1+s log x+s^2 log^2 x/2!+...; coefficient of 1/s in the integrand is b_0+b_1 log x+b_2 log^2 x+b_3 log^3 x. (The values of b_i are immaterial.)
- (6) <= (5') and residue theorem. [p. 6]

### Part I, §3: fourth difference

[p. 6]

(6.a) Δ = α((1+y)^4 x)-4α((1+y)^3 x)+6α((1+y)^2 x)-4α((1+y)x)+α(x), y>0.

(7) Λ_μ = log^μ((1+y)^4 x/ν)-4log^μ((1+y)^3 x/ν)+6log^μ((1+y)^2 x/ν)-4log^μ((1+y)x/ν)+log^μ(x/ν) = 0 for μ<=3, =24log^4(1+y) for μ=4 (μ positive integer <=4).

- [p. 7] Expand each power of j log(1+y)+log(x/ν). The successive binomial factors are 1-4+6-4+1=0, 4-4*3+6*2-4=0, 16-4*9+6*4-4=0, 64-4*27+6*8-4=0, 256-4*81+6*16-4=24.
- Hence only binom(μ,4)log^(μ-4)(x/ν)log^4(1+y)*24 survives for μ=4.

[p. 8]

(8) Δ <= 4log^3(1+y) sum_(x<ν<=(1+y)^4 x) a_ν <= 4y^3 sum_(x<ν<=(1+y)^4 x) a_ν.

- [pp. 6-7] Substitute α in (6.a); group by ν. For ν<=x the coefficient is Λ_3=0.
- For x<ν<=(1+y)x the coefficient is Λ_3-log^3(x/ν)=-log^3(x/ν)<=log^3(1+y).
- For (1+y)x<ν<=(1+y)^2 x the coefficient is log^3((1+y)^4 x/ν)-4log^3((1+y)^3 x/ν)+6log^3((1+y)^2 x/ν) = 3log^3((1+y)^2 x/ν)-6log(1+y)log^2((1+y)^2 x/ν)+4log^3(1+y) <= 4log^3(1+y).
- For (1+y)^2 x<ν<=(1+y)^3 x the coefficient is log^3((1+y)^4 x/ν)-4log^3((1+y)^3 x/ν)<=4log^3(1+y).
- For (1+y)^3 x<ν<=(1+y)^4 x the coefficient is log^3((1+y)^4 x/ν)<=log^3(1+y).
- Sum with a_ν>=0; log(1+y)<=y => (8).

(9) (4/6)y^3 sum_(x<ν<=(1+y)^4 x) a_ν >= y^4 x - sum_ρ x^ρ[(1+y)^ρ-1]^4/ρ^4 - sum_(n>=1) x^(-2n)[(1+y)^(-2n)-1]^4/(2n)^4.

- In Δ/6 substitute (6); constants cancel by 1-4+6-4+1=0, log powers 1,2,3 by (7) with ν=1. Each power x^s has fourth difference x^s[(1+y)^s-1]^4; in particular s=1 gives y^4 x.
- Thus Δ/6 is exactly the RHS of (9); apply (8).

### Part I, §4: explicit bounds

[p. 8]

(10) sum_(n>=1) x^(-2n)[(1+y)^(-2n)-1]^4/(2n)^4 < (1/(16x^2))sum_(n>=1) 1/n^4 < 1/(12x^2) for x>1.

(11) |sum_(|ρ_2|>=200) x^ρ[(1+y)^ρ-1]^4/ρ^4| < (2+y)^4 [x sum_(ρ_2>=200) 1/|ρ|^4 + sqrt(x) sum_(ρ_2>=200) 1/|ρ|^4].

- Split ζ zeros into |ρ_2|>=200 and |ρ_2|<200.
- For |ρ_2|<200, ρ_1=1/2 <= [12]. For all remaining zeros ρ_1<=1, at least half have ρ_1<=1/2 by symmetry about σ=1/2; also symmetry about t=0. Use |(1+y)^ρ-1|<2+y => (11).

[p. 9]

(12) sum_(ρ_2>=200) 1/|ρ|^4 <= sum_(n>=200) (N(n+1)-N(n))/n^4 <= split by integer ordinates.

(13) N(T) = T/(2π)(log(T/(2π))-1)+7/8+Q(T) = R(T)+Q(T) <= [12].

(14) |Q(T)| <= 0.137 log T + 0.443 loglog T + 4.350 <= [12].

[p. 10]

(15) sum_(n>=200) (Q(n+1)-Q(n))/n^4 < 0.76*10^(-8).

- [p. 9] By (13), the RHS of (12) splits into the same series with R and with Q in place of N. Split Q-series into n=200..999 and blocks n=κ*1000..κ*1000+999, κ>=1.
- Q(1000)-Q(999)<=M_1=max(0,Q(1000)-Q(999)); since M_1>=0, the sum of the terms n=998,999 is <= (Q(999)-Q(998)+M_1)/998^4 <= M_2/998^4, where M_2=max(0,Q(999)-Q(998)+M_1).
- Continue backwards: sum_(n=997..999)(Q(n+1)-Q(n))/n^4 <= M_3/997^4, M_3=max(0,Q(998)-Q(997)+M_2), etc. Finally sum_(n=200..999)(Q(n+1)-Q(n))/n^4 <= M_800/200^4; M_800=max(0,Q(201)-Q(200),...,Q(1000)-Q(200)).
- [p. 10] By (14), first block <= [0.137(log 200+log 1000)+0.443(loglog 200+loglog 1000)+8.700]/200^4 < 12/200^4.
- Likewise κ>=1 block <= [0.274log((κ+1)1000)+0.886loglog((κ+1)1000)+8.700]/(κ^4*10^12) < [log(κ+1)+14]/(κ^4*10^12) < [log κ+15]/(κ^4*10^12).
- Total < 12/200^4 + (1/10^12)sum_(κ>=1)(log κ+15)/κ^4 < 12/200^4+21/10^12 => (15).

(16) sum_(ρ_2>=200) 1/|ρ|^4 < (2.56+0.76)*10^(-8) = 3.32*10^(-8).

- R(n+1)-R(n) = (1/(2π))(log(n/(2π))-1)+(n+1)/(2π)log(1+1/n) < (1/(2π))log(n/(2π))+1/(2πn) <= (13).
- sum_(n>=200)(R(n+1)-R(n))/n^4 < (1/(2π))sum_(n>=200)(log(n/(2π))+1/n)/n^4 < 2.56*10^(-8).
- Add (15) and use (12).

(17) (2/3)y^3 sum_(x<ν<=(1+y)^4 x) a_ν > x[y^4-(2+y)^4*3.32*10^(-8)] - sqrt(x)[(2+y)^4*3.32*10^(-8)+2sum_(0<ρ_2<200) |(1+y)^ρ-1|^4/|ρ|^4] - 1/(12x^2).

- Apply (10), (11), (16) to (9); low zeros have ρ_1=1/2 and conjugate symmetry.

[p. 11]

(18) Bounds on consecutive positive ζ-zero ordinates <= [13]:
- 14<=ρ_2^(1)<=20<=ρ_2^(2)<=24<=ρ_2^(3)<=30<=ρ_2^(4) and ρ_2^(5)<=34.
- 34<=ρ_2^(6)..ρ_2^(10)<=50<=ρ_2^(11)..ρ_2^(29)<=100<=ρ_2^(30)..ρ_2^(79)<=200. Here ranges of indices include every listed zero.

(19) sum_(0<ρ_2<200) |(1+y)^ρ-1|^4/|ρ|^4 < 11.12*10^(-5) for y=1/34.

- Set y=1/34: (1+y)^4<9/8, (2+y)^4<17.
- For |ρ_2|<200, (1+y)^ρ-1 = (35/34)^(1/2)cos(ρ_2 log(35/34))-1+i(35/34)^(1/2)sin(ρ_2 log(35/34)). Once the real part is negative its absolute value increases with ρ_2; the imaginary modulus increases while ρ_2 log(35/34)<π/2, in particular for ρ_2<=50.
- By (18), the sum in (19) is < |(35/34)^(1/2)cos(34log(35/34))-1+i(35/34)^(1/2)sin(34log(35/34))|^4*(1/14^4+1/20^4+1/24^4+2/30^4) + |(35/34)^(1/2)cos(50log(35/34))-1+i(35/34)^(1/2)sin(50log(35/34))|^4*5/34^4 + [1+(35/34)^(1/2)]^4*(19/50^4+50/100^4).
- This < 1*(1/14^4+1/20^4+1/24^4+2/30^4)+4*5/34^4+16.5*(19/50^4+50/100^4) => (19).

(20) sum_(x<ν<=(9/8)x) a_ν > 7*(3/2)*34^3*10^(-8)x > 40*10^(-4)x for x>4000000.

- (17),(19), y=1/34 => (2/3)(1/34^3)sum_(x<ν<=(9/8)x) a_ν > x(1/34^4-17*3.32*10^(-8))-sqrt(x)(17*3.32*10^(-8)+2*11.12*10^(-5))-1/(12x^2) > 18.38*10^(-8)x-22.3*10^(-5)sqrt(x)-1/(12x^2).
- For x>4000000, this > (18.38-11.16)*10^(-8)x > 7*10^(-8)x; multiply by (3/2)34^3.

[p. 12]

(21) θ((9/8)x)-θ(x) > (40-13.4)*10^(-4)x > 26*10^(-4)x > 0 for x>=4000000.

- By (2),(20), ψ((9/8)x)-ψ(x)>40*10^(-4)x.
- By (1), θ((9/8)x)-θ(x)>ψ((9/8)x)-ψ(x)-2ψ(sqrt((9/8)x))>40*10^(-4)x-2ψ(sqrt((9/8)x)).
- (21.a) ψ(z)<1.106z+3log^2 z+8log z+5 <= [14].
- For x>=4000000, ψ(sqrt((9/8)x))<1.25sqrt((9/8)x)<1.34sqrt(x)<6.7*10^(-4)x. Substitute => (21).
- Therefore primes between x and (9/8)x for x>=4*10^6. [note: (20) assumes x>4000000, while (21) and the conclusion state x>=4000000. The paper's weighted sum includes the upper endpoint.]
- Complete for 48<=x<4*10^6 by the table checks in Computations (p. 12).

### Part II, §1: characters

[p. 12] For any character χ mod k and σ>1, use L(s,χ) as defined in Notation.

[p. 13]

(1) -(1/(2πi)) int_(2) (x^s/s^4)(L'(s,χ)/L(s,χ)) ds = (1/6)sum_(ν<=x) χ(ν)a_ν log^3(x/ν).

- L'/L = -sum_(ν>=1) χ(ν)a_ν/ν^s, absolutely convergent for σ>1 <= [15].
- Substitute and interchange sum and integral (a_1=0, start ν=2); apply I(4), exactly as I §1.

(2) -sum_χ (1/χ(l))(1/(2πi)) int_(2) (x^s/s^4)(L'(s,χ)/L(s,χ)) ds = (h/6)sum_(ν<=x,ν≡l mod k) a_ν log^3(x/ν).

- (2.a) For (l,k)=1, sum_χ χ(n)/χ(l)=0 if n not≡l mod k and =h if n≡l mod k (sum all characters).
- Choose r with rl≡1 mod k; χ(r)χ(l)=1, so sum_χ χ(n)/χ(l)=sum_χ χ(rn), equal to 0 if rn not≡1 and h otherwise <= [16].
- Multiply (1) by 1/χ(l), sum and use (2.a).

### Part II, §2: zero counts

[p. 14] Let χ be real, primitive and χ(-1)=-1.

(3) L'(s,χ)/L(s,χ) = b-(1/2)Γ'((s+1)/2)/Γ((s+1)/2)+sum_(ρ*) [1/(s-ρ*)+1/ρ*].

- L(s,χ) = a exp(bs)/Γ((s+1)/2) prod_(ρ*) (1-s/ρ*)exp(s/ρ*) (a,b constants) <= [17].
- Logarithmic differentiation.

(4) sum_(ρ*) [1/(s-ρ*)+1/ρ*] = L'(s,χ)/L(s,χ)+(1/2)Γ'((s+1)/2)/Γ((s+1)/2)+L'(1,χ)/L(1,χ)+(1/2)Γ'(1)/Γ(1)-log(π/k).

- At s=0, (3) gives b=L'(0,χ)/L(0,χ)+(1/2)Γ'(1/2)/Γ(1/2).
- ξ(s,χ)=(π/k)^(-(s+1)/2)Γ((s+1)/2)L(s,χ); ξ'/ξ(s,χ)=-ξ'/ξ(1-s,χ) for real χ <= [18].
- Expanding this identity: L'(s,χ)/L(s,χ)+(1/2)Γ'((s+1)/2)/Γ((s+1)/2)-(1/2)log(π/k) = -L'(1-s,χ)/L(1-s,χ)-(1/2)Γ'((2-s)/2)/Γ((2-s)/2)+(1/2)log(π/k).
- At s=0, b=-L'(1,χ)/L(1,χ)-(1/2)Γ'(1)/Γ(1)+log(π/k); substitute in (3).

[p. 15]

(5) sum_(|t-ρ_2*|<=1/2) R(1/(s-ρ*)) < R(L'(s,χ)/L(s,χ))+(1/2)R(Γ'((s+1)/2)/Γ((s+1)/2))+L'(1,χ)/L(1,χ)+(1/2)Γ'(1)/Γ(1)-log(π/k).

- [p. 14] Set s=3/2+it. Since 0<ρ_1*<1, R(1/ρ*)=ρ_1*/((ρ_1*)^2+(ρ_2*)^2)>0 and R(1/(s-ρ*))=(3/2-ρ_1*)/((3/2-ρ_1*)^2+(t-ρ_2*)^2)>0.
- Take real parts in (4), discard positive terms.

(6) N(t+1/2)-N(t-1/2) < (5/4)[R(L'(s,χ)/L(s,χ))+(1/2)R(Γ'((s+1)/2)/Γ((s+1)/2))+L'(1,χ)/L(1,χ)+(1/2)Γ'(1)/Γ(1)-log(π/k)].

- For real χ, with ρ*=ρ_1*+iρ_2* there is also ρ**=1-ρ_1*+iρ_2*. The paired real parts R(1/(s-ρ*))+R(1/(s-ρ**)) equal (3/2-ρ_1*)/((3/2-ρ_1*)^2+(t-ρ_2*)^2)+(1/2+ρ_1*)/((1/2+ρ_1*)^2+(t-ρ_2*)^2).
- Write ρ_1*=1/2+α, a^2=(t-ρ_2*)^2<=1/4. The pair is Φ(α)=(1-α)/((1-α)^2+a^2)+(1+α)/((1+α)^2+a^2). For |α|<=1/2, Φ(α)-Φ(0)=2α^2(1-3a^2-α^2)/([ (1-α)^2+a^2 ][ (1+α)^2+a^2 ][1+a^2])>=0, since denominator positive, numerator>=2α^2(1/4-α^2)>=0.
- Thus Φ(α)>=2/(1+a^2)>=2/(1+1/4)=8/5.
- Half of N(t+1/2)-N(t-1/2), times the minimum paired value, is <= sum in (5); insert 8/5 and apply (5).

[p. 16]

(7) R(L'(s,χ)/L(s,χ))+L'(1,χ)/L(1,χ)-log(π/k)<4.3 for k=3.

- k=3: R(L'/L)<=|L'/L|<=sum_(ν>=1) a_ν χ(ν)/ν^(3/2) < log 2/2^(3/2)+log 2/4^(3/2)+log 5/5^(3/2)+int_6^inf (log x)/x^(3/2) dx < 3.6. [note: the printed series has χ(ν), not |χ(ν)|, in this modulus bound; it is signed.]
- L(1,χ)=1-1/2+1/4-1/5+...>1/2; L'(1,χ)=log 2/2-log 4/4+...<log 2/2.
- L'(1,χ)/L(1,χ)<log 2<0.7; -log(π/k)=-log(π/3)<0. Add.

(7) R(L'(s,χ)/L(s,χ))+L'(1,χ)/L(1,χ)-log(π/k)<4.3 for k=4.

- k=4: R(L'/L)<log 3/3^(3/2)+log 5/5^(3/2)+int_6^inf (log x)/x^(3/2) dx<3.55.
- L(1,χ)=1-1/3+1/5-...>0.78; L'(1,χ)=log 3/3-log 5/5+...<log 3/3.
- L'(1,χ)/L(1,χ)<log 3/(3*0.78)<0.5; -log(π/k)=log(4/π)<0.25. Add.

(8) Γ'(1)/Γ(1) = -1.57+sum_(n>=1) 1/(n(n+1)) < 0.

- Γ'(s)/Γ(s)=-1/s-C+s sum_(n>=1)1/(n(s+n)), C=0.57...; set s=1. [note: (8) prints equality with the rounded -1.57.]

[p. 17]

(9) R(Γ'((3/2+it+1)/2)/Γ((3/2+it+1)/2)) = R(Γ'(5/4+it/2)/Γ(5/4+it/2)) < log(t/2)+24/t^2 for t>0.

- [p. 16] -Γ'(z)/Γ(z) = 1/(2z)+int_0^inf [1/(z+u)-1/(1+u)]du+f_1(0)/z^2-2int_0^inf f_1(u)/(u+z)^3 du, |f_1(u)|<1 <= [19].
- For z=z_1+iz_2, rewrite the integral difference as - (1/2)log(z_1^2+z_2^2)+i arctan(z_1/z_2)-iπ/2.
- [p. 17] For z_1>0, 2|int_0^inf f_1(u)/(u+z)^3 du| < 2int_0^inf du/(z_2^2+u^2)^(3/2) = (2/z_2^2)int_0^inf dv/(1+v^2)^(3/2) < π/z_2^2; R(1/(2z))<z_1/(2z_2^2).
- For z_2>0, R(Γ'/Γ)<(1/2)log(z_1^2+z_2^2)+(π+1+z_1/2)/z_2^2 < log z_2+(z_1^2/2+π+1+z_1/2)/z_2^2.
- Substitute z_1=5/4, z_2=t/2.

(10) N(t+1/2)-N(t-1/2) < (5/8)log t+5+15/t^2 for t>0, for the nonprincipal characters mod 3 and mod 4.

- (6),(7),(8),(9) => difference < (5/4)[(1/2)log(t/2)+12/t^2+4.3] < (5/4)[(1/2)log t+4+12/t^2] => (10).
- Both L(s,χ) also have trivial zeros -1,-3,-5,... .
- (10.a) L(s,χ_1)=(1-1/p^s)ζ(s), p=3 for k=3 and p=2 for k=4 <= [20]. Zeros: those of ζ and s=2mπi/log p, m=0,±1,±2,... .

### Part II, §3: explicit formulas

[p. 17] χ again the nonprincipal character.

[p. 18]

(11) (1/(2πi)) int_(2) (x^s/s^4)(L'(s,χ)/L(s,χ)) ds = sum_(ρ*) x^(ρ*)/(ρ*)^4 + sum_(n>=0) x^(-(2n+1))/(2n+1)^4 + c_0+c_1 log x+c_2 log^2 x+c_3 log^3 x.

- For x>1, same residue argument as Part I §2, now vertices 2-iT, 2+iT, -2m+iT, -2m-iT; integrate over all poles in σ<2.
- Poles: nontrivial zeros ρ* in 0<σ<1, trivial zeros -(2n+1), n>=0, and s=0 (residue polynomial of degree <=3). Sum respective residues.

(12) L'(s,χ_1)/L(s,χ_1) = ζ'(s)/ζ(s)+log p/(p^s-1) <= logarithmic derivative of (10.a).

[p. 19]

(13) (1/(2πi)) int_(2) (x^s/s^4)(L'(s,χ_1)/L(s,χ_1)) ds = -x+sum_ρ x^ρ/ρ^4+sum_(n>=1) x^(-2n)/(2n)^4+sum'_(μ=-inf..inf) x^(2μπi/log p)/(2μπi/log p)^4 + b_0+b_1 log x+b_2 log^2 x+b_3 log^3 x+(1/24)log^4 x.

- [p. 18] By (12), I(5),(6), the only extra integral beyond the ζ residues is (1/(2πi)) int_(2) (x^s/s^4)log p/(p^s-1) ds.
- Use vertices 2-iT, 2+iT, -S+iT, -S-iT, S>0, T about (2m+1)π/log p, m positive integer. For x>1 the horizontal integral modulus < x^2 log p*(S+2)/T^4, and similarly for the lower edge; both ->0 as m->inf.
- [p. 19] The modulus of the infinite left integral is bounded by (log p/(1-p^(-S)))x^(-S)|int_(-S-i inf)^(-S+i inf) ds/s^4| ->0 as S->inf. [note: the printed bound puts the absolute value outside the complex integral rather than around its integrand.]
- Nonzero poles of the extra integrand at s=2μπi/log p for μ=±1,±2,... have residue x^(2μπi/log p)/(2μπi/log p)^4; sum them.
- At s=0 expand the extra integrand as [1+s log x+...+s^4 log^4 x/4!+...]*log p/[s^4(s log p+...)]. The paper states the residue is log^4 x/4!=log^4 x/24. [note: the denominator's higher powers also contribute to the residue, in degrees <=3 in log x; the paper does not write those terms. Its subsequent fourth difference cancels such terms.]
- Combine with I(6) => (13).

(14) (1/3)sum_(ν<=x,ν≡l mod k) a_ν log^3(x/ν) = x-sum_ρ x^ρ/ρ^4-sum_(n>=1) x^(-2n)/(2n)^4-sum'_(μ=-inf..inf) x^(2μπi/log p)/(2μπi/log p)^4 ∓ sum_(ρ*) x^(ρ*)/(ρ*)^4 ∓ sum_(n>=0) x^(-(2n+1))/(2n+1)^4-d_0-d_1 log x-d_2 log^2 x-d_3 log^3 x-(1/24)log^4 x.

- k=3 or 4, h=2, l=+1 or -1. In (2), χ_1(l)=1 and χ(l)=±1; use (11),(13) with the corresponding signs (minus for l=+1, plus for l=-1); d_i constants of immaterial value.

[p. 20]

(15) |sum'_(μ=-inf..inf) x^(2μπi/log p)/(2μπi/log p)^4| <= 2(log p/(2π))^4 sum_(μ>=1)1/μ^4 <= 2(log 3/(2π))^4 sum_(μ>=1)1/μ^4 < 0.003.

(16) |sum_(n>=1) x^(-2n)/(2n)^4 ± sum_(n>=0) x^(-(2n+1))/(2n+1)^4| <= sum_(n>=1) x^(-n)/n^4 < 1.1/x for x>1.

### Part II, §4: fourth difference

[p. 20]

(17) Δ <= 4y^3 sum_(x<ν<=(1+y)^4 x,ν≡l mod k) a_ν.

- β(x)=sum_(ν<=x,ν≡l mod k) a_ν log^3(x/ν).
- Δ=β((1+y)^4 x)-4β((1+y)^3 x)+6β((1+y)^2 x)-4β((1+y)x)+β(x), y real positive.
- I(8) applied to the restricted sum gives (17).

(18) (4/3)y^3 sum_(x<ν<=(1+y)^4 x,ν≡l mod k) a_ν > y^4 x-(2+y)^4 sum_ρ |x^ρ|/|ρ|^4-(2+y)^4 sum_(ρ*) |x^(ρ*)|/|ρ*|^4-y^4-0.05-18/x.

- Substitute (14) in Δ/3; all logarithmic terms vanish by I(7) except the last, whose fourth difference in magnitude is (1/24)*24log^4(1+y)<y^4.
- By (15),(16),(17), (4/3)y^3 sum_(x<ν<=(1+y)^4 x,ν≡l mod k) a_ν > y^4 x-|sum_ρ x^ρ[(1+y)^ρ-1]^4/ρ^4|-|sum_(ρ*) x^(ρ*)[(1+y)^(ρ*)-1]^4/(ρ*)^4|-y^4-16*0.003-16*1.1/x.
- Use |(1+y)^ρ-1|, |(1+y)^(ρ*)-1| <= 2+y, and round 16*0.003<0.05, 16*1.1<18 => (18).
- Henceforth y=1/5.5, (1+y)^4<2 and (2+y)^4<23.

### Part II, §5: bounds and conclusion

[p. 20] For both nonprincipal characters, all ρ* with |J(ρ*)|<44 lie on σ=1/2 <= [21].

[p. 21]

(19) (2+y)^4 [sum_ρ |x^ρ|/|ρ|^4+sum_(ρ*) |x^(ρ*)|/|ρ*|^4] <= 23x[sum_(J(ρ)>=200) 1/|ρ|^4+sum_(J(ρ*)>=44) 1/|ρ*|^4] + 23sqrt(x)[sum_(J(ρ)>=200) 1/|ρ|^4+sum_(J(ρ*)>=44) 1/|ρ*|^4+2sum_(0<=J(ρ)<200) 1/|ρ|^4+2sum_(0<=J(ρ*)<44) 1/|ρ*|^4].

- Symmetry about σ=1/2: for remaining zeros the paper states at most half have R(ρ*)=1 and at least half have R(ρ*)<=1/2; symmetry about real axis supplies both conjugates. Low zeros have R=1/2. [note: the printed R(ρ*)=1 is inconsistent with the earlier strip 0<ρ_1*<1; the upper bound uses 1 for the real part.]
- Split into the ζ tails at 200 and L tails at 44, and their complements; (2+y)^4<23.

(20) 23[sum_(J(ρ)>=200) 1/|ρ|^4+sum_(J(ρ*)>=44) 1/|ρ*|^4] < 23*3.3*10^(-5) < 7.6*10^(-4).

- ζ tail <3.32*10^(-8) <= I(16).
- By (10), sum_(J(ρ*)>=44) 1/|ρ*|^4 <= sum_(n>=44)(N(n+1)-N(n))/n^4 < sum_(n>=44)[(5/8)log(n+1/2)+5+15/n^2]/n^4 < sum_(n>=44)[(5/8)log n+5.1]/n^4 < int_43^inf [(5/8)log x+5.1]/x^4 dx < 3.28*10^(-5).
- Add and multiply by 23.

(21) sum_(0<=J(ρ)<200) 1/|ρ|^4 < 1/14^4+2/20^4+7/30^4+19/50^4+50/100^4 < 5.1*10^(-5) <= I(18).

(21.a) Bounds on the initial ordinates for the two L functions <= [22]:
- k=3: 8<=J(ρ*^(1))<=10<=J(ρ*^(2))<=12<=J(ρ*^(3))<=18<=J(ρ*^(4))<=20<=J(ρ*^(5))<=24<=J(ρ*^(6))..J(ρ*^(8))<=30<=J(ρ*^(9))..J(ρ*^(14))<=44.
- k=4: 6<=J(ρ*^(1))<=10<=J(ρ*^(2))<=12<=J(ρ*^(3))<=16<=J(ρ*^(4))<=18<=J(ρ*^(5))<=20<=J(ρ*^(6)) and J(ρ*^(7))<=24<=J(ρ*^(8))..J(ρ*^(10))<=30<=J(ρ*^(11))..J(ρ*^(17))<=45. [note: paper states bounds for 0<=J<44 but gives 45 as this last upper bound.]

[p. 22]

(22) 2*23[sum_(0<=J(ρ)<200) 1/|ρ|^4+sum_(0<=J(ρ*)<44) 1/|ρ*|^4] < 46[5.1*10^(-5)+97.6*10^(-5)] < 0.048 for both k=3,4.

- k=3: sum_(0<=J(ρ*)<44) 1/|ρ*|^4 <= 1/8^4+1/10^4+1/12^4+1/18^4+1/20^4+3/24^4+6/30^4 < 4.3*10^(-4) <= (21.a).
- k=4: sum_(0<=J(ρ*)<44) 1/|ρ*|^4 <= 1/6^4+1/10^4+1/12^4+1/16^4+1/18^4+2/20^4+3/24^4+7/30^4 < 9.76*10^(-4) <= (21.a).
- Combine with (21) and use the larger bound.

(23) sum_(x<ν<=2x,ν≡l mod k) a_ν > (2.8*5.5^3*3/4)*10^(-4)x > 3.4*10^(-2)x for x>=10^6.

- (18),(19),(20),(22), y=1/5.5 => (4/3)(1/5.5^3)sum_(x<ν<=2x,ν≡l mod k) a_ν > x[1/5.5^4-7.6*10^(-4)]-sqrt(x)[7.6*10^(-4)+0.048]-0.05-1/5.5^4-18/x > 3.3*10^(-4)x-0.049sqrt(x)-0.06-18/x.
- For x>=10^6, RHS > (3.3-0.5)*10^(-4)x=2.8*10^(-4)x. Multiply by 3*5.5^3/4.

(24) sum_(x<p<=2x,p≡l mod k) log p > 3.4*10^(-2)x-3.8sqrt(x)>3*10^(-2)x>0 for x>=10^6 and (k,l)=(3,1),(3,2),(4,1),(4,3).

- By definitions, sum_(x<ν<=2x,ν≡l mod k) a_ν - sum_(x<p<=2x,p≡l mod k) log p = sum_(x<p^μ<=2x,p^μ≡l mod k,μ>1) log p <= sum_(p^μ<=2x,μ>1) log p = ψ(2x)-θ(2x)<=2ψ(sqrt(2x)) by I(1).
- For x>=10^6 this difference < 2[1.106sqrt(2x)+3log^2(sqrt(2x))+8log(sqrt(2x))+5]<3.8sqrt(x) <= I(21.a).
- Subtract from (23); conclude the four progressions all contain primes between x and 2x for x>=10^6.
- [p. 23] Complete for 7<=x<10^6 with prime chains below.

## Computations

[p. 3] Inputs: Backlund's zero count and low ζ zeros, Grossmann's low ζ and Dirichlet L zeros, Lehmer's prime tables. The computations are numerical estimates and table comparisons, not a reported machine run; no elapsed computation times are given.

[p. 9-11] ζ zeros: I(12)-(16) split the count at 200, with integer-ordinate sums and blocks 200..999 and κ*1000..κ*1000+999; tail <3.32*10^(-8). I(18)-(19) use the first 79 positive zero ordinates (up to 200) and bound the low-zero weighted sum by 11.12*10^(-5). With y=1/34 this gives I(20)-(21), analytic cutoff 4*10^6.

[p. 12] Complete Part I from Lehmer's tables [6]:
- For 8000<x<4*10^6, the tables reaching 10^7 show all successive prime gaps <1000; thus a prime in the stated interval.
- For 800<x<=8000, successive gaps below 8000 are <100.
- For 160<x<=800, successive gaps below 800 are <20.
- For 48<=x<=160, prime chain: 53, 59, 61, 67, 73, 79, 83, 89, 97, 109, 113, 127, 139, 151, 167. First <(9/8)*48, each subsequent <(9/8) times its predecessor, last >160; hence covers the range.

[p. 20-22] Part II: y=1/5.5; use low ζ zeros below 200, low L zeros below 44 and the tail count II(10). II(20)-(22) yield tail bound 7.6*10^(-4), low-zero bound 0.048 and analytic cutoff 10^6. The explicit ordinates and all numerical estimates are in Proofs.

[p. 23] For 24<=x<10^6, two chains from the prime tables [6] suffice: each first term <2*24, each next term < twice its predecessor, each last term >10^6. The progressions 12n+1 and 12n-1 give respectively 3n+1 and 4n+1, and 3n+2 and 4n+3.
- 12n+1: 37, 73, 109, 193, 373, 733, 1453, 2857, 5701, 11353, 22669, 45289, 90529, 180949, 361873, 723661, 1447309.
- 12n-1: 47, 83, 131, 251, 491, 971, 1823, 3623, 7211, 14411, 28751, 57467, 114827, 229631, 459167, 918263, 1836479.
- For 7<=x<24, four chains by the same comparisons: 3n+1: 13,19,37; 3n+2: 11,17,29; 4n+1: 13,17,29; 4n+3: 11,19,31.

## Remarks

[p. 2] The introduction notes that lim_(x->inf) π(x)log x/x=1 gives primes between x and (1+ε)x for fixed ε>0 and all sufficiently large x, but not a numerical cutoff a for a given ε by itself. The preceding explicit approach works for ε>1/5 with computable a [1]; Schur's ε=1/4 gives a=24 [2]. The paper does not state any further open question or suggested improvement.

## Cites

[p. 2-3] The numbers below are the original footnote numbers, not new reference numbers.

- [1] Landau 1909, Handbuch der Lehre von der Verteilung der Primzahlen, vol. 1, §22: preceding explicit prime-interval result.
- [2] Schur 1929, Einige Sätze über Primzahlen mit Anwendungen auf Irreduzibilitätsfragen I, Sitzungsberichte der preuß. Akad. d. Wissensch., phys.-math. Klasse, p. 128: ε=1/4, x>=24.
- [3] Backlund 1918, Über die Nullstellen der Riemannschen ζ-Funktion, Acta Mathematica 41, p. 355: N(T).
- [4] Backlund 1916, dissertation Helsingfors, same title: verification of critical-line zeros for ordinates between 0 and 200 and their locations.
- [5] J. Grossmann 1913, Über die Nullstellen der Riemannschen ζ-Funktion und der Dirichletschen L-Funktionen, dissertation Göttingen: initial zero locations.
- [6] D. N. Lehmer 1914, List of prime numbers from 1 to 10006721, Washington: finite prime-table checks.
- [7] Landau 1909, Handbuch 1, §33, p. 128: I(3) (paper's a_n corresponds to Landau's a_n log n).
- [8] Landau 1927, Vorlesungen über Zahlentheorie 2, p. 21, Satz 377: contour kernel with s^2 rather than s^4.
- [9] Landau 1927, Vorlesungen 2, pp. 119-120: horizontal integral bound.
- [10] Landau 1927, Vorlesungen 2, p. 111, Satz 448: ζ'/ζ bound on left edge.
- [11] Landau 1909, Handbuch 1, §48, p. 179: residue at s=1.
- [12] Backlund 1918 and 1916 (as cited in introduction): ζ zeros with |ρ_2|<200 on σ=1/2, I(13),(14).
- [13] Backlund 1918/1916 and Grossmann 1913: I(18), low ζ-zero ordinates.
- [14] Landau 1909, Handbuch 1, §22, p. 90: ψ(z)<1.106z+3log^2 z+8log z+5.
- [15] Landau 1909, Handbuch 1, p. 420: logarithmic derivative of L.
- [16] Landau 1909, Handbuch 1, p. 408, Satz 4: character orthogonality.
- [17] Landau 1909, Handbuch 1, p. 507: product for primitive odd L.
- [18] Landau 1909, Handbuch 1, p. 511: functional equation.
- [19] Landau 1927, Vorlesungen 2, p. 81: Γ logarithmic derivative estimate.
- [20] Landau 1909, Handbuch 1, p. 423: principal L factor.
- [21] Grossmann 1913, §§7-8: critical-line verification for |J(ρ*)|<44.
- [22] Grossmann 1913, §§7-8: bounds for the low L-zero ordinates.
