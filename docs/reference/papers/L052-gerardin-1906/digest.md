L052 | pp 1-6 of 6 | done

# Contribution à l'étude de l'équation 1.2.3.4...z + 1 = y^2

## Results
[p. 3] Brocard's open question [1–3]: the integer equation

(A.a) z! + 1 = y^2

admits no solutions other than (z,y) = (4,5), (5,11), (7,71) (the listed values of y are positive).

[p. 4] The fundamental hypothesis, stated to have been verified, is that there is no solution between z = 7 and z = 25. Thus any further solution is sought with z >= 25.

[p. 5] For such a solution the author proposes four quadratic forms for h = z!/10^6, with h = 6m and each form required separately to be divisible by 2^16*3^10*7^3*11^2*13*17*19*23 at least (see Proofs; the printed parametrizations are inconsistent).

[p. 6] Preliminary conclusion, not a proved bound: if another solution exists, its y has at least 20 to 30 digits. The underlying further investigation is not given.

## Notation
[p. 3] N! = 1.2.3.4...n (as printed); P! denotes the product of successive primes (p. 2–3).

[p. 4] z, y are the factorial index and square root; h = z!/10^6 for z >= 25. x parametrizes the units digit of y; a parametrizes x in case 1°; l and f parametrize the resulting families (p. 4–5). g, m are integer parameters for residues modulo 6 (p. 5).

## Proofs
[p. 3–4] **Reduction to quadratic equations.** The author links (A.a) to the integral equation ax^2 + bx + c = y^2 and proposes successive restrictions on the factorial.

- Seek z >= 25 <= stated exclusion between z = 7 and z = 25.
- z! + 1 = 10^6*h + 1 = y^2 <= z >= 25; reduce to

(A.b) 10^6*h + 1 = y^2.

- y = 10x + 1 or y = 10x + 9 <= (A.b), units digit of the square.

[p. 4] **1° y = 10x + 1.**

- 100x^2 + 20x + 1 = 10^6*h + 1 <= (A.b).
- 10x^2 + 2x = 10^5*h; hence 2x(5x + 1) = 2^5*5^5*h.
- x = 5^5*a <= 5 does not divide 5x + 1.
- 2*5^5*a(5^6*a + 1) = 2^5*5^5*h; hence a(5^6*a + 1) = 2^4*h.
- a = 16l or a = 16l + 7 <= preceding divisibility.

[p. 5]

- Consequently h has one of the two forms

(A.c) h = 250000*l^2 + l or h = 250000*l^2 + 218751*l + 47852.

- Corresponding y values, as printed: 500000*l + 1, 218751. [note: the second y expression lacks the l-dependent term corresponding to the second h polynomial; retained as printed.]

[p. 5] **2° y = 10x + 9.**

- Applying the same method (intermediate steps not supplied), the author gives

(A.d) y = 1000000*f + 781249,

- hence

(A.e) h = 1000000*f^2 + 1562498*f + 610350.

- And finally

(A.f) y = 1000000*f + 999999,

- hence

(A.g) h = 1000000*f^2 + 217998*f + 854198.

[note: the two printed y progressions do not exhaust the y = 10x + 9 case of (A.b); (A.g) also does not follow by expanding (A.f) in (A.b). Expressions and constants retained as printed.]

[p. 5] **Additional restrictions.**

- An odd square is never of the form 6g + 5; the author states that the general problem would therefore yield sixteen formulas. [note: the sixteen formulas are not enumerated or derived in the paper.]
- For the particular problem y^2 = 10^6*h + 1 = z! + 1, the author retains only the four preceding h formulas (A.c), (A.e), (A.g), with h = 6m.
- Require each formula separately to be divisible by at least

(A.h) 2^16*3^10*7^3*11^2*13*17*19*23.

- The author expects the resulting particular conditions not all to be compatible.

[note: the author expressly does not develop this second part of the investigation (p. 5); no resulting congruence conditions or argument establishing the digit bound are supplied.]

## Computations
[p. 4] The absence of solutions between z = 7 and z = 25 is asserted as verified; no checking method, individual tests or runtime are given. The four h formulas are obtained or asserted on pp. 4–5. No numerical results of the subsequent divisibility tests are supplied.

## Remarks
[p. 2–3] Motivating identity: Wilson's theorem, (p - 1)! + 1 = M*p for p prime. The factorials of natural numbers or of successive primes, increased or decreased by 1, can sometimes be squares or sums of figurate numbers. These observations are not used in the subsequent derivation.

[p. 6] The question remains open. The author invites continuation of the investigations and suggests studying 10^8*h + 1 = y^2. Other methods were tried but not described; the author prefers the method presented here. [note: footnote marker (1) is printed after this statement, but no footnote text is present in the supplied PDF.]

## Cites
[p. 3] [1] Brocard 1876, Nouvelle Correspondance Mathématique, no. 166, p. 287: question (A.a).

[p. 3] [2] Brocard 1885, Nouvelles Annales de Mathématiques, no. 1532, p. 391: same question.

[p. 3] [3] Brocard 1887, Mathesis, no. 597, p. 280: same question.
