L127 | pp 1-5 of 5 | done

# On the interval containing at least one prime number

## Results

[p. 1] **Lemma 1.** When n > 1,

- (1.a) (1/n)T(x) - T(x/n) >= (1/n)log Γ(x) - log Γ((x+n-1)/n) (x >= 1).
- (1.b) (1/n)T(x) - T(x/n) <= (1/n)log Γ(x+1) - log Γ((x+1)/n) (x >= n).

[note: the lower bound is printed for x >= 1; see the small-x issue in its proof.]

[p. 3] **Lemma 2.** 1.086x > ψ(x) > 0.916x - 2.318 (x > 0).

[p. 4] **Theorem.** There exists at least one prime number p such that a_n <= x < p < (1+1/n)x, where n = 1, 2, 3, 4, 5 and a_n = 2, 8, 9, 24, 25 respectively.

## Notation

[p. 1]

- [x] = floor(x); Γ is the gamma function.
- (N.a) ϑ(x) = sum_(p<=x) log p (p prime); ψ(x) = sum_(m>=1) ϑ(x^(1/m)).
- (N.b) T(x) = sum_(m>=1) ψ(x/m) = log Γ([x]+1) (fundamental formula, following Ramanujan [*]).
- [p. 2] θ is the Stirling remainder parameter, 0 < θ < 1 (not ϑ).

## Proofs

### Lemma 1

[p. 1]

- (1.c) Γ'(s)/Γ(s) = int_0^inf (e^(-t)/t - e^(-st)/(1-e^(-t))) dt (s > 0).
- Γ'(x)/Γ(x) - Γ'((x+n-1)/n)/Γ((x+n-1)/n) = int_0^inf (e^(-((x+n-1)/n)t)-e^(-xt))/(1-e^(-t)) dt > 0 (x > 1) <= (1.c).
- Γ'(x+1)/Γ(x+1) - Γ'((x+1)/n)/Γ((x+1)/n) = int_0^inf (e^(-((x+1)/n)t)-e^(-(x+1)t))/(1-e^(-t)) dt > 0 (x > 0) <= (1.c).
- (1/n)log Γ(x) - log Γ((x+n-1)/n) and (1/n)log Γ(x+1) - log Γ((x+1)/n) increase for x >= 1 and x > 0 respectively <= preceding derivatives.
- (1.d) (1/n)log Γ(x) - log Γ((x+n-1)/n) <= (1/n)log Γ([x]+1) - log Γ(([x]+n)/n) (x >= 1) <= monotonicity.
- (1.e) (1/n)log Γ([x]+1) - log Γ(([x]+n)/n) <= (1/n)log Γ([x]+1) - log Γ([x/n]+1) = (1/n)T(x) - T(x/n) <= printed comparison, (N.b).
- (1.f) (1/n)T(x) - T(x/n) <= (1/n)log Γ([x]+1) - log Γ(([x]+1)/n) ([x] >= n-1) <= printed comparison.
- (1.g) (1/n)log Γ([x]+1) - log Γ(([x]+1)/n) <= (1/n)log Γ(x+1) - log Γ((x+1)/n) (x > 0) <= monotonicity.
- [p. 2] Remove intermediates to obtain Lemma 1.

[note: (1.e) is not valid throughout the printed lower-bound range: at n=2, x=1 it would require Γ(3/2) >= Γ(1). Indeed (1.a) fails at n=2, x=3/2, where the left side is 0 and the right side is positive (approximately 0.03788). The paper uses the estimates below at larger x; no correction to the statement is made here.]

### Estimates following Lemma 1, (1) and (2)

[p. 2]

- T(x)-T(x/2)-T(x/3)-T(x/7)-T(x/43)-T(x/1806) = ((1/2)T(x)-T(x/2))+((1/3)T(x)-T(x/3))+((1/7)T(x)-T(x/7))+((1/43)T(x)-T(x/43))+((1/1806)T(x)-T(x/1806)) <= 1/2+1/3+1/7+1/43+1/1806=1.
- The last sum <= log Γ(x+1)-log Γ((x+1)/2)-log Γ((x+1)/3)-log Γ((x+1)/7)-log Γ((x+1)/43)-log Γ((x+1)/1806) (x >= 1806) <= Lemma 1, upper bounds.
- (1.h) log Γ(x) = (x-1/2)log x - x + log sqrt(2π) + θ/(12x), 0 < θ < 1 (Stirling's formula).
- The preceding gamma expression < (x+1)log(x+1) - sum_(m in {2,3,7,43,1806}) ((x+1)/m)log((x+1)/m) - (1/2)(log(x+1)-sum_(m in {2,3,7,43,1806}) log((x+1)/m)) - (x+1) + sum_(m in {2,3,7,43,1806}) (x+1)/m - 4log sqrt(2π) + 1/(12(x+1)) <= (1.h), upper remainder for positive term and lower remainders for negative terms.
- This equals (x+1)((1/2)log 2+(1/3)log 3+(1/7)log 7+(1/43)log 43+(1/1806)log 1806)+2log(x+1)-log 1806-4log sqrt(2π)+1/(12(x+1)).
- (1) T(x)-T(x/2)-T(x/3)-T(x/7)-T(x/43)-T(x/1806) < 1.0824x+2log(x+1)-10+1/(12x) < 1.0851x (x >= 2000) <= preceding estimate.

- T(x)-T(x/2)-T(x/3)-T(x/5)+T(x/30) >= log Γ(x)-log Γ((x+1)/2)-log Γ((x+2)/3)-log Γ((x+4)/5)+log Γ((x+1)/30)-(1/30)(log Γ(x+1)-log Γ(x)) (x >= 30) <= Lemma 1, three lower and one negated upper bound.
- The gamma expression > x log x-((x+1)/2)log((x+1)/2)-((x+2)/3)log((x+2)/3)-((x+4)/5)log((x+4)/5)+((x+1)/30)log((x+1)/30)-x+(x+1)/2+(x+2)/3+(x+4)/5-(x+1)/30
  [p. 3] - (1/2)(log x-log((x+1)/2)-log((x+2)/3)-log((x+4)/5)+log((x+1)/30))-log sqrt(2π)-10/(12(x+1))-(1/30)log x <= (1.h), Γ(x+1)=xΓ(x).
- The last expression equals
  {- (x/2)log(1+1/x) - (x/3)log(1+2/x) - (x/5)log(1+4/x) + (x/30)log(1+1/x) + 1/2+2/3+4/5-1/30-5/(6(x+1))}
  + (x-1)((1/2)log 2+(1/3)log 3+(1/5)log 5-(1/30)log 30)
  - (8/15)log x-(7/15)log(x+1)-(1/6)log(x+2)-(3/10)log(x+4)+(14/15)log 30-log sqrt(2π).
- The expression inside braces > (1/(2x))(1/2-1/(3x))+(4/(3x))(1/2-2/(3x))+(16/(5x))(1/2-4/(3x))-1/(60x)-5/(6x) = (1/(60x))(100-958/(3x)) > 0 (x >= 4) <= logarithmic bounds.
- Thus the lower estimate > (x-1)((1/2)log 2+(1/3)log 3+(1/5)log 5-(1/30)log 30)-log(x+1/2)-(7/15)log(x+8/3)+(14/15)log 30-log sqrt(2π) <= positive brace and log concavity, grouping the log coefficients.
- (2) T(x)-T(x/2)-T(x/3)-T(x/5)+T(x/30) > 0.9212x-(22/15)log(x+2)+1.3 > 0.916x (x >= 2000) <= preceding estimate.

### Lemma 2

[p. 3] Upper bound:

- T(x)-T(x/2)-T(x/3)-T(x/6) = ψ(x)+sum_(m>=1) (ψ(x/(6m-1))-2ψ(x/(6m))+ψ(x/(6m+1))) <= expansion by (N.b), denominators modulo 6.
- This is >= ψ(x)-sum_(m>=1) (ψ(x/(6m))-ψ(x/(6m+1))) <= ψ nondecreasing.
- T(x)-T(x/2)-T(x/3)-T(x/7)-T(x/42) >= ψ(x)+sum_(m>=1) (ψ(x/(6m+1))-ψ(x/(7m))-ψ(x/(42m))) <= preceding bound and (N.b).
- [p. 4] This is >= ψ(x)-sum_(m>=1) (ψ(x/(42m))-ψ(x/(42m+1))) <= monotonicity, pairing the denominators 6m+1 with 7m except the terms with denominator 42m+1.
- T(x)-T(x/2)-T(x/3)-T(x/7)-T(x/43)-T(x/1806) >= ψ(x)+sum_(m>=1) (ψ(x/(42m+1))-ψ(x/(43m))-ψ(x/(1806m))) <= preceding bound and (N.b).
- This is >= ψ(x)-sum_(m>=1) (ψ(x/(1806m))-ψ(x/(1806m+1))) >= ψ(x)-ψ(x/1806) <= monotonicity, pairing denominators as before, then telescoping bound.
- (2.a) ψ(x)-ψ(x/1806) < 1.0851x (x >= 2000) <= (1) and preceding inequality.
- (2.a) also holds when 0 < x < 2000 <= finite verification stated by the author.
- ψ(x) < 1.0851(x+x/1806+x/1806^2+x/1806^3+...) < 1.086x (x > 0) <= add (2.a) for x, x/1806, x/1806^2, x/1806^3, ... .

[p. 4] Lower bound:

- T(x)-T(x/2)-T(x/3)-T(x/5)+T(x/30) = ψ(x)+ψ(x/7)+ψ(x/11)+ψ(x/13)+ψ(x/17)+ψ(x/19)+ψ(x/23)+ψ(x/29)+... -ψ(x/6)-ψ(x/10)-ψ(x/12)-ψ(x/15)-ψ(x/18)-ψ(x/20)-ψ(x/24)-ψ(x/30)-... <= expansion by (N.b).
- The denominators continue periodically modulo 30 after 29 and 30 respectively (footnote; the next positive denominator is 31).
- The preceding expression <= ψ(x) <= monotonicity: pair positive denominators 7,11,13,17,19,23,29,31,... with smaller negative denominators 6,10,12,15,18,20,24,30,... .
- ψ(x) > 0.916x (x >= 2000) <= (2).
- ψ(x) > 0.916x-2.318 when 0 < x < 2000 <= finite verification stated by the author.
- ψ(x) > 0.916x-2.318 (x > 0) <= combine both ranges.

### Theorem

[p. 4] Seek ϑ(((n+1)/n)x)-ϑ(x) > 0 for x as small as possible.

- [p. 5] (T.a) ψ(x)-ψ(sqrt(x))-ψ(x^(1/3)) >= ϑ(x) >= ψ(x)-ψ(sqrt(x))-ψ(x^(1/3))-ψ(x^(1/5)) <= (N.a), Chebyshev prime-power sums; stated without further derivation.
- ϑ(((n+1)/n)x)-ϑ(x) >= ψ(((n+1)/n)x)-ψ(sqrt(((n+1)/n)x))-ψ((((n+1)/n)x)^(1/3))-ψ((((n+1)/n)x)^(1/5))-ψ(x)+ψ(sqrt(x))+ψ(x^(1/3)) <= (T.a).
- (T.b) ϑ(((n+1)/n)x)-ϑ(x) > 0.916(((n+1)/n)x+sqrt(x)+x^(1/3))-6.954-1.086(x+sqrt(((n+1)/n)x)+(((n+1)/n)x)^(1/3)+(((n+1)/n)x)^(1/5)) <= Lemma 2; 6.954=3*2.318.
- The right side of (T.b) becomes positive for n <= 5 and sufficiently large x; the paper gives:
  - ϑ(2x)-ϑ(x) > 0 (x >= 18).
  - ϑ((3/2)x)-ϑ(x) > 0 (x >= 48).
  - ϑ((4/3)x)-ϑ(x) > 0 (x >= 109).
  - ϑ((5/4)x)-ϑ(x) > 0 (x >= 293).
  - ϑ((6/5)x)-ϑ(x) > 0 (x >= 2103).
- [note: the printed threshold 109 is retained, but the right side of (T.b) at n=3, x=109 is approximately -0.005404, not positive.]
- There is at least one prime between x and ((n+1)/n)x when 2 <= x < 18, 8 <= x < 48, 9 <= x < 109, 24 <= x < 293 and 25 <= x < 2103 for n = 1, 2, 3, 4, 5 respectively <= finite checks stated by the author.
- Theorem <= combine the large-x inequalities and finite ranges.
- [note: as defined, positive ϑ(((n+1)/n)x)-ϑ(x) guarantees x < p <= ((n+1)/n)x. The theorem has a strict upper endpoint; the printed proof does not explicitly discuss the equality case.]

## Computations

[p. 2-3] Stirling estimates (1), (2) use explicit numerical constants and x >= 2000; for the lower estimate the expression inside braces is positive at x >= 4, while the initial gamma comparison uses x >= 30. The numerical estimates are printed; no computation method beyond the formula and displayed inequalities, precision or runtime is specified.

[p. 4] The two finite checks for Lemma 2 over 0 < x < 2000 are asserted to be verifiable: ψ(x)-ψ(x/1806) < 1.0851x and ψ(x) > 0.916x-2.318. The paper gives no table, algorithm, or runtime.

[p. 5] The five large-x thresholds are derived from (T.b) as stated above; no threshold calculation details are given. Prime existence over the five remaining ranges is asserted, without a prime list, algorithm or runtime.

## Remarks

[p. 5] No open question or suggested improvement is stated.

## Cites

[p. 1] [*] S. Ramanujan, *A Proof of Bertrand's postulate* (Collected papers, pp. 208-209): the fundamental formula (N.b) and proof approach; no year given in the paper.
