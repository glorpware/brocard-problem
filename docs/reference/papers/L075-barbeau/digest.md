L075 | pp 1-7 of 7 | done

# Consecutive integer products close to squares

## Results

[p. 1–2] §1. No product of two or three consecutive positive integers is a square. The product of four consecutive positive integers is always one less than a square:
(1.a) f_4(n)=(n^2+n-1)^2-1.

[p. 2] Exercise 6. (n^2+n+1)^2-f_4(n)=(2n+1)^2.

[p. 2–3,5] Exercise 8. Generic solutions of y^2=x^3-x+k^2 for every positive integer k:
(3.a) (x,|y|)=(-1,k),(0,k),(1,k),(k^2,k^3),(4k^2-1,k(8k^2-3)),(4k^2+1,k(8k^2+3)).
For k=1 a secant through two points of distinct integer abscissae yields a third rational point; if the slope is integer, the third point has integer coordinates (§3).

[p. 4,6] Exercise 14. For 3<=n<=14:
(5.a) g_6(n)=(2n^3+3n^2-7n-6)/2.
(5.b) g_6(n)^2-f_6(n)=((n^2-3n-6)/2)^2.
(5.c) (g_6(n)+1)^2-f_6(n)=((n^2+n+4)/2)^2.
(5.d) (g_6(n)+2)^2-f_6(n)=((n^2+5n-2)/2)^2.
The pattern breaks at n=15; the paper reports g_6(15)=3656 and 3656^2-f_6(15)=16^2.

[p. 2,5] Exercise 4. With A=n^4+2n^3-9n^2-10n+6, B=2n^2+2n+6, f_8(n)=(A-B)(A+B) (difference of squares A^2-B^2).

[p. 4,6–7] Exercise 16. Two difference-of-polynomial-squares patterns for f_8, with g_8(n)=n^4+2n^3-9n^2-10n+4 for n>=7; the source's u,v notation is inconsistent (see Exercise 16 below).

[p. 4] §6. Every polynomial f has a difference-of-squares representation:
(6.a) f(x)=((f(x)+1)/2)^2-((f(x)-1)/2)^2.
For an integer-valued f, the squared polynomials need not be integer-valued.

[p. 4,7] Exercise 19. An integer can be expressed as a difference of squares of integers iff it is not twice an odd number.

[p. 4] Conjecture (unnumbered, §6): f_r(x)=u(x)^2-v(x)^2 for polynomials u,v taking integer values at integer x iff r is even. Presented for investigation, not proved.

[p. 5] Exercise 20. The product of two consecutive integers of the same parity is always 1 less than a perfect square; posed for verification.

## Notation

[p. 1–4] f_r is the product of r consecutive integers, indexed around x as below (positive factors in the product problems); g_r(x)=ceil(sqrt(f_r(x))), described as the smallest integer strictly exceeding sqrt(f_r(x)). The paper explicitly introduces g_3,g_5,g_6,g_8.
- f_2(x)=x(x+1) (§1, Exercise 18).
- f_3(x)=(x-1)x(x+1)=x^3-x (§3).
- f_4(x)=(x-1)x(x+1)(x+2) (§2).
- f_5(x)=(x-2)(x-1)x(x+1)(x+2) (§4).
- f_6(x)=(x-2)(x-1)x(x+1)(x+2)(x+3)=x^6+3x^5-5x^4-15x^3+4x^2+12x (§5).
- f_8(x)=(x-3)(x-2)(x-1)x(x+1)(x+2)(x+3)(x+4) (§5).
- k positive integer parameter in y^2=f_r(x)+k^2; m denotes offset from g_r in table exercises.
- [note: ceil(sqrt(f_r(x))) and strict exceedance agree only when f_r(x) is not a square. The paper uses both descriptions; the relevant positive nonsquare cases cause no ambiguity.]

[p. 3] a,b are the slope and intercept of a secant y=ax+b; x,y integer coordinates when seeking Diophantine solutions.

[p. 4,6–7] u,v polynomials used for difference-of-squares representations (and integers in Exercise 19); d(n)=u(n)^2-f_6(n) in the nearest-square argument. The same u,v symbols have conflicting roles in the printed Exercise 16 comments.

## Proofs

[p. 1] **§1. Products of two consecutive integers.**
- (1.b) n^2<n(n+1)<(n+1)^2 for positive n, so n(n+1) lies strictly between consecutive squares.
- Alternative: gcd(n,n+1)=1, so if n(n+1) were square then both factors would be squares (Exercise 1); distinct positive squares cannot differ by 1 (Exercise 2).
- Another alternative: n(n+1) square => 4n(n+1) square. Since 4n(n+1)=(2n+1)^2-1, two positive squares would differ by 1.

[p. 1,5] **Exercise 1.** Explain why positive coprime integers with square product must both be squares.
- Common divisor of n and n+1 divides 1. Prime divisors of coprime factors are disjoint.
- A prime dividing a square product occurs to an even exponent, all of which is in exactly one factor => each factor square.

[p. 1,5] **Exercise 2.** Prove that two positive squares cannot differ by 1.
- u^2-v^2=1 => (u-v)(u+v)=1, both integer factors 1 or both -1 => no positive v.

[p. 1] **§1. Products of three consecutive positive integers.**
- (n-1)n(n+1)=n(n^2-1), with gcd(n,n^2-1)=1.
- If square, n=u^2, n^2-1=v^2 for positive integers u,v <= Exercise 1.
- 1=u^4-v^2=(u^2-v)(u^2+v) => (u,v)=(1,0) => product zero, contradiction.

[p. 2] **§1. Products of four consecutive positive integers.**
- f_4(n)=[(n-1)(n+2)][n(n+1)]=(n^2+n-2)(n^2+n).
- =[(n^2+n-1)-1][(n^2+n-1)+1]=(n^2+n-1)^2-1 => (1.a).

[p. 2,5] **Exercise 3.** Can a square be the product of five consecutive positive integers?
- Hint: f_5(n)=(n-2)(n-1)n(n+1)(n+2)=(n^2-4)(n^2-1)n.
- No complete solution in source.

[p. 2,5] **Exercise 4.** Express f_8(n) as a difference of squares of two polynomials in n, one quadratic.
- Regroup f_8(n)=[(n-3)n(n+1)(n+4)][(n-2)(n-1)(n+2)(n+3)].
- (4.a) =(n^4+2n^3-11n^2-12n)(n^4+2n^3-7n^2-8n+12).
- (4.b) =[(n^4+2n^3-9n^2-10n+6)-(2n^2+2n+6)]*[(n^4+2n^3-9n^2-10n+6)+(2n^2+2n+6)].
- Difference of squares by (4.b).

[p. 2] **Exercise 5.** Tabulate n, f_4(n), the next four larger squares (n^2+n-1+m)^2 for 0<=m<=3; note when their differences from f_4(n) are squares. No numerical table supplied.

[p. 2] **Exercise 6.** Verify (n^2+n+1)^2-f_4(n)=(2n+1)^2, observed in Exercise 5. No separate proof supplied.

[p. 2] **Exercise 7.** Tabulate n, f_3(n), g_3(n)^2 and the next few larger squares. How often are the differences squares?
- g_3(n)^2-f_3(n) square, e.g. n=3,4,5,7,8,9,11,13,15,16,17,19,21,25.
- Suggests studying integer solutions y^2=x^3-x+k^2, k positive.

[p. 2–3,5] **Exercise 8.** Use Exercise 7's table to find solutions for varying k and identify generic solutions in terms of k.
- The six generic solutions in (3.a) are supplied, without a separate derivation.

[p. 3] **§3. Secant method, k=1.**
- Small-x solutions of y^2=x^3-x+1 include (-1,±1),(0,±1),(1,±1),(3,±5),(5,±11).
- For a line y=ax+b through two such points, find its intersections by solving (ax+b)^2=x^3-x+1.
- (3.b) 0=x^3-a^2*x^2-(2ab+1)x-(b^2-1).
- Two known abscissae are roots of (3.b); the sum of all three is a^2 <= Viète.
- For rational slope the third root and ordinate are rational. If the known points have integer coordinates and slope is integer, the remaining root is integer, and the intercept b and remaining ordinate are integers.
- [note: the source says each pair determines a line of the form y=ax+b; pairs with the same abscissa and opposite ordinates instead give vertical lines, for which (3.b) is not applicable.]

[p. 3,5] **Exercise 9.** Apply the secant method first to (3,5),(5,11), then to (3,-5),(5,11).
- First line y=3x-4.
- (3.c) 0=x^3-9x^2+23x-15=(x-1)(x-3)(x-5) <= (3.b).
- Points (1,-1),(3,5),(5,11); third point already known.
- Second line y=8x-29.
- (3.d) 0=x^3-64x^2+463x-840=(x-3)(x-5)(x-56) <= (3.b).
- Additional solution (x,y)=(56,419).

[p. 3,6] **Exercise 10.** For k>=2 find as many nongeneric solutions as possible of y^2=x^3-x+k^2.
- The 21 reported triples (k;x,y) are retained in Computations, including an erroneous entry as printed.

[p. 3,6] **Exercise 11.** Determine lines through pairs of solutions of y^2=x^3-x+25.
- Reported lines and points:
  - y=2x+5: (-3,-1),(0,5),(7,19).
  - y=4x-9: (1,-5),(7,19),(8,23).
  - y=2x+7: (-3,1),(-1,5),(8,23).
  - y=x+4: (-3,1),(1,5),(3,7).
  - y=4x-5: (0,-5),(3,7),(13,47).

[p. 3] **Exercise 12.** Determine lines through pairs of generic points of y^2=x^3-x+k^2 (Exercise 8). No answer supplied.

[p. 3,6] **Exercise 13.** For y^2=f_5(x)+k^2, f_5(3)=120, g_5(3)=11, f_5(4)=720, g_5(4)=27.
- Tabulate f_5(n), g_5(n), (g_5(n)=m)^2-f_5(n) for 3<=n<=25, 0<=m<=3. Is g_5(n)^2-f_5(n) always square?
- Reported: g_5(n)^2-f(n) square for 3<=n<=19, but not n=20,21.
- [note: p. 3 prints "=" between g_5(n) and m, rather than an arithmetic operation; p. 6 uses f(n) instead of f_5(n). The intended table resembles Exercises 5 and 7.]

[p. 3–4,6] **Exercise 14.** For y^2=f_6(x)+k^2, (g_6(n)+m)^2-f(n) is square for a string of n, 0<=m<=2. Find patterns analogous to Exercise 6; f_6 has degree 6, so seek differences of squares of polynomials of degree <=3.
- For 3<=n<=14 the paper gives (5.a)–(5.d).
- Pattern breaks at n=15. If u(n) gives the smallest square greater than f_6(n), set d(n)=u(n)^2-f_6(n).
- (5.e) (u(n)-1)^2<f_6(n)=u(n)^2-d(n) => d(n)<2u(n)-1.
- For such an inequality to hold at arbitrarily large positive n, the degree of nonnegative polynomial d(n) cannot exceed that of u(n).
- The paper says this fails for d(n)=(n^2-3n-6)^2 (degree 4 versus degree 3 in (5.a)).
- At n=15, g_6(n)=3656 but (2n^3+3n^2-7n-6)/2=1357 (as printed). Nevertheless 3656^2-f_6(15)=16^2.
- [note: d(n) in the degree argument is missing the factor 1/4 relative to (5.b), which does not affect the degree comparison. At n=15 the printed value 1357 disagrees with direct substitution into (5.a).]

[p. 4,6] **Exercise 15.** Find as many positive integer solutions (x,y) as possible of
(5.f) y^2=(x-3)(x-2)(x-1)x(x+1)(x+2)(x+3)+1.
- Numerical search gives (4,71),(11,4159). No exhaustive classification or search range supplied.

[p. 4,6–7] **Exercise 16.** Tabulate f_8(n),(g_8(n)+m)^2-f_8(n) and fit distinct polynomials u(x),v(x) such that u(x)^2-f_8(x),v(x)^2-f_8(x) are polynomial squares.
- Reported pattern:
(5.g) u(4)=g_8(4)+3; u(5)=g_8(5)+1; u(6)=g_8(6)+1; u(n)=g_8(n) for n>=7.
(5.h) v(4)=g_8(4)+4; v(5)=g_8(5)+3; v(6)=g_8(6)+3; v(n)=g_8(n)+2 for n>=7.
- [p. 7] The source concludes
(5.i) g_8(n)=n^4+2n^3-9n^2-10n+4;
(5.j) u(n)=8n+4; v(n)=2n^2+2n+6.
- [note: the final u,v formulas (5.j) cannot describe the same quartic functions as (5.g),(5.h); they have the sizes of square roots of the differences, not of the nearby squares' roots. The text retains both uses of u,v. Formula (5.i) is the stated pattern for n>=7, not for n=4,5,6.]

[p. 4] **§6. Difference-of-squares representations.**
- Formula (6.a) follows by difference of squares. But when f is integer-valued the two halves may not be integer-valued.
- The text refers to Exercises 4,6,14 as examples of f_4 and f_6 representations by integer-valued polynomials (Exercise 4 actually concerns f_8).
- A necessary test: if f(x) assumes an integer value not expressible as a difference of integer squares, it has no representation by two integer-valued polynomial squares.

[p. 4,7] **Exercise 17.** Given f(x)=p(x)q(x), construct u,v with f=u^2-v^2.
- Solve u+v=p, u-v=q for u,v (source hint).

[p. 4,7] **Exercise 18.** Show f_2(x)=x(x+1) cannot be written as a difference of squares of two polynomials each taking integer values at integer x.
- The comments give two factorizations/representations (as printed):
(6.b) x(x+1)=((2x+1)/2)^2-1^2=((x^2+x+1)/2)^2-((x^2+x-1)/2)^2.
- [note: the first equality in (6.b) is false as printed; the two squared terms in the second representation have half-integer values at integer x. The text's proposed test of integer values and Exercise 19 give a way to rule out arbitrary integer-valued decompositions, but a full separate proof is not supplied in the comments.]

[p. 4,7] **Exercise 19.** Prove that an integer is a difference of two integer squares iff it is not twice an odd number (e.g. 2,6,10,14,... excluded).
- If n odd or 4|n, write n=uv with integers u,v of same parity (both odd or both even).
- (6.c) n=((u+v)/2)^2-((u-v)/2)^2, integer squares.
- If n is twice an odd number then n ≡ 2 (mod 4). Squares ≡ 0 or 1 (mod 4); their difference cannot ≡ 2 (mod 4).

[p. 4] **§6. Unnumbered conjecture.** The iff statement about integer-valued decompositions of f_r in Results is proposed, not resolved in the paper.

[p. 5] **§8. Same-parity consecutive products.** (Both this section and the following exercise-comments section are numbered 8 in the source.)
- **Exercise 20.** Verify the product of two consecutive integers of the same parity is always 1 less than a perfect square.
- **Exercise 21.** For which integers n does (n-2)n(n+2) differ from the next higher square by a square? Does this always happen when n>=3?
- **Exercise 22.** Investigate the product of four consecutive integers of the same parity.
- No solutions to Exercises 20–22 supplied in the comments.

## Computations

[p. 2–3] Proposed calculator/computer tables: Exercise 5 (four consecutive factors, offsets 0<=m<=3); Exercise 7 (three factors, nearest square and next few squares); Exercise 8 (use the table for cubic Diophantine solutions). Reported examples for Exercise 7: n=3,4,5,7,8,9,11,13,15,16,17,19,21,25. No complete table, precise search range or runtime reported.

[p. 3,5] For k=1 small-x solutions listed in §3; the explicit secant calculations yield (1,-1) and (56,419) (Exercise 9).

[p. 6] Exercise 10, reported nongeneric solutions (k;x,y), grouped by k, no exhaustive range or timing:
- (5;3,7),(5;7,19),(5;8,23),(5;13,47),(5;32,181).
- (7;5,13),(7;11,37),(7;19,83),(7;40,253).
- (8;7,20),(8;9,28).
- (12;55,408).
- (13;21,97),(13;31,73).
- (14;33,190).
- (15;27,141).
- (16;39,244).
- (17;29,157).
- (25;51,365),(25;57,431).
- (31;71,599).
- [note: direct substitution shows (13;31,73) is not a solution of y^2=x^3-x+k^2; retained as printed.]

[p. 3,6] Exercise 13: table proposed for 3<=n<=25, 0<=m<=3. f_5(3)=120, g_5(3)=11; f_5(4)=720, g_5(4)=27. The nearest-square difference is reported square for 3<=n<=19 and nonsquare at n=20,21; no results for n=22–25 reported.

[p. 6] Exercise 14: fitted polynomial patterns (5.a)–(5.d), range 3<=n<=14; breakdown n=15 (see note above), with 3656^2-f_6(15)=16^2.

[p. 6] Exercise 15: numerical search found (x,y)=(4,71),(11,4159) for (5.f). No bound, timing or claim of exhaustiveness.

[p. 6–7] Exercise 16: pattern fitting from numerical tables yields offsets (5.g),(5.h) for n=4,5,6 and n>=7, then polynomials (5.i),(5.j) as printed. No tables or timings supplied.

## Remarks

[p. 2–4] Open-ended exercises ask for more square-difference examples, generic cubic solutions, other secants and fitted polynomial representations. The text gives hints or examples rather than exhaustive classifications. In particular Exercises 3,5,7,12 do not receive complete solutions. The five-factor table is only partially reported.

[p. 4] The conjecture about f_r and parity of r is posed for investigation; it is not an established result. The author does not impose degree restrictions in this conjecture, unlike Exercises 4 and 14.

[p. 5] Exercises 20–22 extend the investigation to products of integers in arithmetic progressions of common difference 2.

## Cites

[p. 1–7] No external references used.
