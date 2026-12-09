L066 | pp 1-12 of 12 | done

# Some observations on the Diophantine equation y^2 = x! + A and related results

## Results
[p. 1] For y^2 = n! + 1, (n,y) = (4,5),(5,11),(7,71) are solutions, with no others for n <= 10^9 [2]; under weak Szpiro there are finitely many solutions [12].

[p. 2] Main equation:

(1.1) y^2 = x! + A, A ∈ N.

[6]: finitely many solutions unconditionally for nonsquare A, and also for square A if Szpiro holds (later described as weak Szpiro). [6, Remark 1]: A ≡ 0,1 (mod 4) is necessary for the three-solution case.

[14,15]: the system
(1.1.a) y^2 = x_1! + 4k + 7, y^2 = x_2! + 4k + 6, y^2 = x_3! + 4k + 2
has exactly one solution in integers x_1,x_2,x_3,y if k+2 = u^2: x_1 = 0 or 1, x_2 = 2, x_3 = 3, y = 2u. [note: “exactly one” is as printed; 0! = 1!, and the sign of y is not restricted in the wording.]

[p. 3] Lemma 2.1. Given a,b,u ∈ N with 4u | a! and a < b, there exist positive integers y,A such that

(2.1) y^2 = a! + A, (y+2u)^2 = b! + A.

Theorem 2.3. Given a,u ∈ N with a >= 4u+2, there exist A,b,c ∈ N with a < b < c such that a!+A, b!+A, c!+A are all squares. In particular 𝒜 is infinite (construction (2.2)).

[p. 4] Corollary 2.5. The system y_1^2 - x_1! = y_2^2 - x_2! = y_3^2 - x_3! has infinitely many solutions in integers x_i,y_i, i = 1,2,3.

[p. 5] Conjecture 2.8. The set 𝒜_0 = {A ∈ Z : y^2 = A - x! has at least three solutions} is infinite.

[p. 7] Conjecture 2.9. The set ℬ = {A ∈ N^2 : y^2 = x! + A has at least two solutions} is infinite.

Related equation:

(3.1) y^2 = x!! + A.

[p. 8] Theorem 3.1. If A ∈ Z is not a square, (3.1) has only finitely many solutions in integers. If A is a square, provided the Hall conjecture is true, (3.1) has only finitely many solutions in integers.

Theorem 3.2. Let a ∈ N_(>=3). There exist A,b,c ∈ N with a < b < c such that (2a)!!+A, (2b)!!+A, (2c)!!+A are squares. Consequently 𝒜' is infinite, as asserted in the text.

[p. 9] Conjecture 3.4. The set ℬ' = {A ∈ N^2 : y^2 = x!! + A has at least two solutions} is infinite.

[p. 10] Primordial equation:

(3.2) y^2 = P_x + A, where P_x = prod_(i=1..x) p_i.

Theorem 3.6. If A ∈ Z is not a square, (3.2) has only finitely many solutions in integers. If A is a square, (3.2) has no solutions in integers.

[p. 11] Conjecture 3.8. There is a constant C independent of A such that y^2 = P_x + A has no more than C solutions in integers.

## Notation
[p. 1] N(m) = prod_(p|m, p prime) p (radical of m). Szpiro conjecture: some constant s > 0 satisfies c <= N(abc)^s for all positive integers a,b,c with a+b=c.

[p. 2] 𝒜 := {A ∈ N : y^2 = x! + A has at least three solutions}. (A|p): Legendre symbol (printed (A/p)).

[p. 5] D(x) := {d ∈ N : d | x!}; P(x) := positive integers of the form (d-x!/d)/2 for d ∈ D(x); P(x)^2 denotes squares of elements of P(x). N^2 denotes square natural numbers.

[p. 7] Double factorial:
(3.1.a) (2x)!! = 2*4*...*(2x-2)*(2x) = 2^x x!, (2x+1)!! = 1*3*...*(2x-1)*(2x+1) = (2x+1)!/(2^x x!).

Hall conjecture: for every ε > 0 there is C(ε) depending only on ε such that for nonzero integers X,Y,k satisfying Y^2 = X^3 + k,

(3.1.b) max(|X|^3,Y^2) <= C(ε)|k|^(6+ε).

[p. 8] 𝒜' := {A ∈ N : y^2 = x!! + A has at least three solutions}.
[p. 10] p_i: i-th prime; P_x: x-th primordial number.
[p. 11] L_x = lcm(1,2,...,x-1,x). Primitive solutions x_1,...,x_k of (3.4) satisfy L_(x_i) != L_(x_j) for i != j; e.g. L_5 = L_6 = 60 illustrates why the distinction is needed.

## Proofs
[p. 3] Bound for nonsquare A (used for Table 1):
- x < smallest prime p with (A|p) = -1 <= [6], as noted in [2]; if x >= p, then y^2 ≡ A (mod p).
- For each nonsquare A in Table 1, x <= 19 <= that bound.

Lemma 2.1.
- (2.1) <=> 4uy + 4u^2 = b! - a!, y^2 = a! + A <= subtract equations.
- Solve for y,A:

(2.1.a) y = (b!-a!)/(4u) - u, A = (b!-a!)^2/(16u^2) - (b!+a!)/2 + u^2.

- y,A integers <= 4u | a!, a < b.
- Author concludes the lemma.
[note: integrality does not suffice for positivity; e.g. a=4,b=5,u=6 satisfies 4u|a! and a<b but the unique y=-2 and A=-20. Statement and derivation retained as printed.]
- Infinitely many positive A with at least two solutions <= Lemma 2.1 as asserted (related result [11]).

[p. 4] Theorem 2.3.
- Fix u positive, a >= 4u; for the theorem require a >= 4u+2. Take

(2.2) b = a!/(4u^2) - 1, c = b+1 = a!/(4u^2), A = (b!-a!)^2/(16u^2) - (b!+a!)/2 + u^2.

- a!+A = ((b!-a!)/(4u)-u)^2, b!+A = ((b!-a!)/(4u)+u)^2 <= Lemma 2.1 and (2.2), for all u,a,b ∈ N with 4u <= a < b.
- To establish c!+A = ((b!-a!)/(4u)+(2b+1)u)^2 for a >= 4u+2, set D = (b+1)!+A - ((b!-a!)/(4u)+(2b+1)u)^2.
- D = b(a! - 4u^2(b+1)) <= expand and simplify.
- a! - 4u^2(b+1) = 0 <= (2.2).
- D = 0 => third square equality.
[note: the proof begins with the weaker a >= 4u; it invokes a >= 4u+2 for the theorem's construction. Positivity and a<b are not explicitly checked in the text.]

Corollary 2.5.
- Infinitely many integer triples of pairs with common y_i^2 - x_i! <= Theorem 2.3; no separate proof printed.

[p. 5] For A square, write A = a^2, a positive. Divisor method:
- (y-a)(y+a) = x! => y-a=d, y+a=x!/d for some d ∈ D(x).
- Paper gives y = (d+x!/d)/2, a = (d-x!/d)/2 (positive).
[note: sign of a here is reversed relative to the preceding assignment y-a=d, y+a=x!/d; the divisor set is invariant under d -> x!/d.]
- If d ∈ D(x), (d-x!/d)/2 is a positive integer => y^2 = x! + a^2 for y = (d+x!/d)/2.
- P(x)^2 contains all possible positive square A at fixed x <= factorization.
- To find all such A with at least one x <= C, compute D(x), P(x) for x <= C.

[p. 8] Theorem 3.1.
- A nonsquare => smallest prime p with (A|p) = -1 exists.
- x > 2p => (3.1) insoluble mod p; hence finitely many solutions.
- A square: split x even and odd. Paper gives only even case, says odd case essentially identical [omitted by author: odd-case details, p. 8].
- x = 2n, x!! = 2^n n! = dz^3, d cube-free.
- d <= (prod_(p<n, p prime) p)^2 < 4^(2n) <= Chebyshev bound (as printed).
- y^2 = dz^3 + A => Y^2 = X^3 + d^2 A where X = dz, Y = dy.
- d^2 2^n n! = d^3 z^3 = X^3 <= C(1)|d^2 A|^7 <= Hall conjecture (3.1.b), ε = 1.
- (n/2)^(n/2) < n! =>
  (n/2)^(n/2) 2^n < 2^n n! <= C(1)|d|^12 |A|^7 <= C(1)4^(24n)|A|^7.
- (n/2^95)^(n/2) <= C(1)|A|^7 => n bounded.
[note: printed p<n in the product excludes the prime n itself when n is prime; the stated inequality for d can fail then. Hall's k=d^2 A is required nonzero, but the square-A statement does not explicitly exclude A=0. No correction or new proof supplied.]

[p. 9] Theorem 3.2.
- Consider y^2 = 2^x x! + A <= (3.1.a).
- For 3 <= a < b take
  A = (2^b b! - 2^a a!)^2/16 - (2^b b! + 2^a a!)/2 + 1.
- Author states y^2 = 2^a a! + A, (y+2)^2 = 2^b b! + A, with y = (2^b b! - 2^a a!)/4.
- Take b = 2^(a-3) a! - 1, c = b+1 = 2^(a-3) a!.
- To prove 2^(b+1)(b+1)! + A = (y+4b+3)^2, let D = 2^(b+1)(b+1)! + A - ((2^b b! - 2^a a!)/4 + 4b+3)^2.
- D = 8(2b+1)(2^(a-3)a! - b - 1) <= expand and simplify.
- 2^(a-3)a! - b - 1 = 0 <= b choice.
- D=0 => theorem (author's conclusion).
[note: as printed the first two square identities fail for the stated y; its expression lacks a -1 relative to the preceding A. D's definition and claimed expansion are retained, not repaired.]

[p. 10] Theorem 3.6.
- A nonsquare => smallest prime p with (A|p) = -1 exists.
- p_x > p => p | P_x => (3.2) insoluble modulo p, hence finitely many solutions.
- A = a^2 => (y-a)(y+a) = P_x.
- 2 || P_x for each x ∈ N+; y-a,y+a same parity, hence both even => 4 | P_x, contradiction.

## Computations
[p. 2] §2: Magma [3], simple search A ∈ N, A <= 10^10, 1 <= x <= 40; 11 A in 𝒜. For nonsquares (A != 1,11664), all x in Table 1 are exhaustive by x <= 19 bound above; no completeness claim for square A beyond range.

[p. 3] Table 1. y^2 = x! + A, A <= 10^10, x <= 40. Entries A: x (column groups flattened).

```text
1: 4,5,7
505: 4,5,6
2529: 6,7,8
11664: 8,9,10
29905: 4,6,8
172201: 4,7,8
399249: 8,9,10
1608336: 8,9,11
10806084: 9,11,14
119145744: 9,11,15
226621476: 9,10,11
```

[p. 5] Square A = a^2 search: enumerate D(x), P(x) for x <= 35; search further solutions up to x <= 50 using Magma. Table 2 gives a with at least two positive solutions, one with 1 <= x <= 35.

[p. 6] Table 2. y^2 = x! + a^2, smaller x <= 35. Entries a: x.

```text
1: 4,5,7
108: 8,9,10
179: 6,8
204: 7,9
288: 12,13
508: 9,12
828: 8,11
996: 9,11
1140: 10,11
2934: 11,13
3060: 11,15
11040: 11,13
22640: 10,15
27360: 11,13
35280: 14,15
36576: 12,13
48024: 12,13
81720: 12,14
267120: 14,15
851040: 16,18
1060920: 14,15
1068480: 16,17
2152080: 14,16
4800160: 16,17
25744320: 16,17
29306592: 16,17
88361280: 18,19
239499435: 15,18
271106640: 17,19
4409475840: 22,23
7935621120: 19,21
18641145600: 22,23
561589459200: 24,27
1143137318400: 25,27
2094434496000: 24,25
4693095288000: 21,24
11579564304000: 25,27
52250931532800: 27,29
148245349824000: 27,30
868006971127296000: 32,33
144169160495044608000: 35,37
507404900179457280000: 35,38
```

- For each a of Table 2 search for third (fourth for a=1 or 108) solution, x <= 10^4, using method of [2].
- S = first 15 primes greater than square of last a in Table 2. For each x,A=a^2 compute ((x!+A)|p) modulo each p ∈ S; retain x with all symbols ∈ {0,1}; test survivors with next 15 primes.
- No additional solution for any Table 2 a with x <= 10^4.

[p. 7] Negative A with -A <= 10^10, x <= 50: 204 A with at least two solutions; none with three. For these A search for third solution up to x <= 10^4; no additional solution.

[p. 8] Search (3.1), 0 < A <= 10^10, x <= 50, for at least three integer solutions.

[p. 9] Table 3. y^2 = x!! + A, A <= 10^10, x <= 50. Entries A: x.

```text
1: 3,4,5,6
16: 6,7,8,9
241: 5,6,8
736: 6,7,9
9616: 8,10,12
20736: 14,15,16
53776: 6,12,14
55224: 1,9,15
72256: 7,12,16
896761: 6,10,12
1738816: 9,12,14
2968681: 6,11,14
3102976: 14,16,18
3322944: 14,15,18
6194176: 9,16,18
25049641: 8,11,14
47195136: 16,18,20
84584704: 7,14,20
290492416: 16,18,20
313102336: 12,16,18
450553104: 16,17,20
604265104: 15,17,18
2120510016: 14,15,18
```

For square A=a^2, same divisor-search approach as for (1.1); paper says looked for x <= 58.

[p. 10] Table 4. y^2 = x!! + a^2, at least two solutions, smaller x <= 58. Entries a: x.

```text
4: 6,7,8,9
16: 7,10
24: 9,12
29: 8,11
64: 9,12
88: 12,14
144: 14,15,16
192: 12,18
2592: 16,17
3264: 15,18
5704: 15,18
5724: 16,17
9600: 15,22
13248: 16,18
22500: 15,25
25968: 15,18
34560: 17,22
40316: 14,20
75648: 20,24
92132: 15,16
114432: 22,26
238080: 20,24
910080: 24,26
1363200: 23,24
1898496: 24,28
3048000: 25,26
4113216: 25,26
82122240: 28,30
882155520: 30,32
905354240: 28,32
977577984: 30,33
1130250240: 34,36
1659248640: 32,34
8072904960: 31,36
32799621120: 36,40
46800875520: 34,36
70258089825: 35,37
2355255705600: 40,42
4609934622720: 42,44
2453155268788224000: 56,60
47793515557552128000: 58,60
```

[note: prose says x <= 58; table caption limits the smaller x to 58, and last two entries include x=60.]

[p. 11] Search (3.2) with -10^9 < A <= 10^9 and x <= 50: only one positive A with >=3 solutions, A=190 at x=2,4,5; for negative A, A=-2141 at x=5,6,7. Infinitely many positive and negative A with >=2 solutions asserted (no construction printed).

Remark 3.9 (computational portion). Search for A admitting at least three positive integer solutions of

(3.3) y^2 = binom(2x,x) + A,

(3.4) y^2 = L_x + A.

For (3.3), -10^9 < A <= 10^9, x <= 50: exactly three A:
A=1192, x=5,6,7; A=50605, x=3,6,9; A=3456168, x=7,11,12.

For (3.4) only primitive solutions, as defined in Notation, with -10^9 <= A <= 10^9, x <= 100.

Table 5. Primitive solutions of (3.4), A: x.

```text
109: 4,5,7
184: 4,8,9
841: 8,11,13
3256: 8,9,11
42424: 4,8,9
300609: 11,13,17
5539284: 16,17,19
14850196: 16,17,23
126044689: 8,13,19
639937204: 17,19,23
```

[p. 12] Only one negative A in the range with >=3 primitive solutions: A=-164, x=7,8,11. There are 36 distinct L_x for x <= 100. No timings reported for any computations.

## Remarks
[p. 3] Remark 2.2. Given u ∈ N+, a >= 4u suffices for 4u | a!.

[p. 4] Remark 2.4. For u=1 it suffices to assume a >= 4. With a=4, b=5, A=505, x=4,5,6. With a=5, b=29,
A=4886047197121241831575642137408516548543712516920573952000841 (61 digits), x=5,29,30.

Question 2.6. Does any integer A yield at least four solutions of y^2 = x! + A in positive integers?

[p. 5] Remark 2.7. y^2 = A - x! clearly has finitely many integer solutions. Infinitely many A with >=2 integer solutions can easily be proved (no proof printed). Instances of A <= 10^10 with >=3 solutions:
- A=145, x=1,4,5;
- A=46249, x=4,7,8;
- A=63121, x=5,7,8;
- A=4291662, x=8,10,11.
[note: last example as printed fails: A ≡ 2 (mod 4), x! ≡ 0 (mod 4) for all listed x, and A<11!.]
Conjecture 2.8 in Results.

[p. 6] The square-A divisor method consumes time and memory computing D(x),P(x); improve it or devise a faster method. Table 2 suggests larger a are needed when one x is relatively large.

[p. 7] Question 2.10. Is there an integer a > 108 such that (1.1) with A=a^2 has at least three solutions?

Question 2.11. Does a negative integer A exist such that y^2 = x! + A has at least three solutions in integers?

[p. 9] Remark 3.3. Can analogous results hold for y^2 = B t^x x! + A, given A ∈ Z and B,t ∈ N? Author announces forthcoming work “Variations on the Brocard–Ramanujan equation” with new results on this and more general equations.

[p. 10] Question 3.5. Is there an integer a > 4 such that (3.1) has at least four integer solutions? Is there an integer a > 144 such that (3.1) has at least three integer solutions? [note: A=a^2 is the context, not repeated in the question.]

[p. 11] Question 3.7. Is there an integer A > 190 such that (3.2) has at least three integer solutions? Is there an integer A < -2141 such that (3.2) has at least three integer solutions?

Remark 3.9 (continued; equations and data in Computations). Construct infinitely many A such that (3.3) has >=3 integer solutions; author thinks relatively easy. [p. 12] Author expects infinitely many A with >=3 primitive solutions of (3.4), but proof may be difficult.

## Cites
[p. 12]
- [2] Berndt, Galway 2000: exhaustive Brocard–Ramanujan search to n <= 10^9, nonsquare bound as noted by author, modular Legendre-symbol search method.
- [3] Bosma, Cannon, Playoust 1997: Magma, computer searches.
- [6] Dąbrowski 1996: finiteness for nonsquare A and conditional finiteness for square A, congruence A ≡ 0,1 (mod 4) (Remark 1), nonsquare bound.
- [11] Luca, Togbe 2007: related result on two solutions.
- [12] Overholt 1993: weak Szpiro implies finiteness of Brocard–Ramanujan solutions.
- [14] Togbé 2006: systems with k+2 square, three-solution example A=505 and question about further A.
- [15] Togbé 2006: discussion of (1.1), cited jointly with [14] for the system and examples.
