L151 | pp 1-8 of 8 | done
# Powerful numbers and the ABC-conjecture

## Results

[p. 5] Theorem 4.1. Let k >= 0. Assuming the abc conjecture, there are finitely many x such that x is a powerful number and

(4.a) |x-n!| <= k.

[p. 6] Theorem 5.2. Let (a_n) be a coprime arithmetic progression with common difference d. Assuming the abc conjecture, there are finitely many powerful triples inside (a_n).

[p. 2] Prior results and conjectures:

- For sufficiently large n, abc implies that a^n+b^n=c^n has no solutions [1] (Example 3.2).
- Brocard problem: n!+1=m^2. Erdös conjectured finitely many solutions. Assuming abc, finiteness was shown [2]; the introduction states more generally that for fixed integer k, n!+k=m^2 has finitely many solutions.
- Golomb and Erdös separately conjectured finitely many n for which n, n+1, n+2 are powerful; proved assuming abc [3].
- [p. 6] Erdös, Mollin and Walsh conjectured that the natural numbers contain no powerful triples (no three consecutive powerful numbers); abc implies only finiteness.

## Notation

[p. 1-3]

- x in N, x=p_1^a_1*...*p_n^a_n: rad(x)=p_1*...*p_n (product of distinct prime divisors; Definition 2.1).
- (a,b): gcd(a,b).
- (1.a) x powerful <=> p | x => p^2 | x for every prime p (p. 2).
- p_n: nth prime; π(x): number of primes <= x; x#: primorial (Definition 2.4).
- (1.b) a_n=a+nd with (a,d)=1: coprime arithmetic progression (p. 2).
- [p. 6] Powerful triple: three consecutive terms a_k, a_(k+1), a_(k+2) of an arithmetic progression, each powerful (Definition 5.1).

## Proofs

[p. 1-2] Conjecture 1.1. Let ε > 0. There are finitely many triples a,b,c such that (a,b)=(b,c)=(a,c)=1, a+b=c and rad(abc)^(1+ε)<c.

[p. 2-3] Definition 2.1. Let x in N. The radical rad(x) is the product of the distinct primes dividing x:

(2.a) x=p_(n_1)^a_1*...*p_(n_k)^a_k => rad(x)=p_(n_1)*...*p_(n_k).

[p. 3] Lemma 2.2. Let x,n in N. Then rad(x^n)=rad(x).

- rad(x^n)=rad(p_(n_1)^(n*a_1)*...*p_(n_k)^(n*a_k))=p_(n_1)*...*p_(n_k)=rad(x) <= (2.a).

[p. 3] Lemma 2.3. Let x,y in N. Then

1. rad(x)<=x.
2. rad(xy)<=rad(x)*rad(y).

Proofs left as exercises, by the same prime-factorization method as Lemma 2.2.

[p. 3] Definition 2.4. Let p_n denote the nth prime. Let x in N and π(x) denote the number of primes <= x. The primorial x# is

(2.b) x#=prod_(n=1..π(x)) p_n.

[p. 3] Lemma 2.5. Let n in N. Then rad(n!)=n#.

No proof given.

[p. 3-4] Lemma 2.6. Let x be a powerful number. Then rad(x)<x^(1/2).

- x=p_(n_1)^a_1*...*p_(n_k)^a_k with a_i>=2 for each i <= (1.a).
- rad(x)^2=p_(n_1)^2*...*p_(n_k)^2 <= (2.a).
- rad(x)^2 | x => rad(x)^2<=x.

[note: the statement has a strict inequality, but the proof gives only a non-strict inequality; equality occurs for squares of squarefree integers.]

[p. 4] Conjecture 3.1. Let ε > 0. There are finitely many triples (a,b,c) with (a,b)=1 and a+b=c such that

(3.a) rad(abc)^(1+ε)<c.

[p. 4-5] Example 3.2 (Fermat's Last Theorem for sufficiently large exponents). Let n in N be sufficiently large. Then x^n+y^n=z^n has no solutions over the integers assuming the abc conjecture.

Guided exercise (not a supplied proof):

- Suppose x^n+y^n=z^n for some n>=6 with (x,y)=1; set a=x^n, b=y^n, c=z^n.
- Show rad(abc)^2<c using the radical properties of Section 2.
- Apply abc with ε=1 and deduce the result.

[note: the statement does not explicitly exclude trivial solutions over the integers.]

[p. 5] Theorem 4.1. See Results for the statement (4.a).

- Decompose into n!, n!+k and n!-k, as in Lemmas 4.2, 4.3 and Exercise 4.4.

[p. 5] Lemma 4.2. n! is a powerful number finitely often.

- Let n>3. There exists a prime p with n<p<2n <= Bertrand's postulate.
- p divides precisely one integer less than 2n.
- Hence p | (2n)! and p | (2n-1)! and p does not divide (2n)! and p does not divide (2n-1)! (as printed).
- Thus n! is not powerful for each n>=7; remaining cases can be checked by hand.

[note: the two nondivisibility statements contradict the preceding divisibilities; the source prints p, not p^2, in them. The parenthetical reference for Bertrand's postulate is empty ([]).]

[p. 5-6] Lemma 4.3. n!+k is powerful finitely often.

- Seek solutions n!+k=x with x powerful. Let n>=k; k | n!, so this is equivalent to integer solutions of n!/k+1=x/k.
- Set a=n!/k, b=1, c=x/k.
- rad(n!/k)<=rad(n!)<=n# <= Lemma 2.5.
- rad(x/k)<=rad(x)<=x^(1/2) <= Lemma 2.6 (non-strict bound from its proof).
- rad(abc)=rad((n!/k)*(x/k))<=(n#)*x^(1/2) <= Lemma 2.3.
- Let ε=1/2. For sufficiently large n,

(4.b) rad(abc)^(1+ε)<=(n#)^(3/2)*x^(3/4)<x=c.

[note: the lemma is in the abc-conditional proof of Theorem 4.1; the statement itself does not repeat the abc hypothesis or specify k>0, although the proof divides by k. The last equality x=c contradicts c=x/k unless k=1. The source asserts the sufficiently-large-n inequality without a primorial-growth estimate or a comparison with x/k.]

[p. 6] Exercise 4.4. n!-k is powerful finitely often.

Left to the reader; completes the proof of Theorem 4.1 according to the paper.

[p. 6] Definition 5.1. Let (a_n)_(n in 𝕓) be an arithmetic progression. If there exists k such that a_k, a_(k+1), a_(k+2) are all powerful numbers, then (a_k,a_(k+1),a_(k+2)) is a powerful triple.

[note: the supplied LaTeX source uses the index set \mathbb{b}, rendered blank in the PDF.]

[p. 6-7] Theorem 5.2. See Results for the statement.

- Let N=rad(d). Suppose (a_k,a_(k+1),a_(k+2)) is a powerful triple with a_k>N^5.

(5.a) a_k*a_(k+2)=a_(k+1)^2-d^2<a_(k+1)^2.

- Let a=d^2, b=a_k*a_(k+2), c=a_(k+1)^2; a+b=c <= (5.a).
- Seek ε such that rad(abc)^(1+ε)<c to invoke abc; take ε=1/6.
- rad(abc)^(7/6)=rad(d^2*a_k*a_(k+1)^2*a_(k+2))^(7/6).
- <=N^(7/6)*(rad(a_k)*rad(a_(k+1))*rad(a_(k+2)))^(7/6) <= Lemmas 2.2, 2.3.
- <=N^(7/6)*(a_k*a_(k+1)*a_(k+2))^(7/12) <= Lemma 2.6.
- <N^(7/6)*a_(k+1)^(7/4) <= (5.a).
- <a_(k+1)^((7/6)*(1/5))*a_(k+1)^(7/4) <= a_k>N^5.
- =a_(k+1)^(119/60)<a_(k+1)^2=c.
- Invoke the abc conjecture as indicated above.

[note: the proof does not explicitly check the coprimality required for Conjecture 3.1.]

## Computations

[p. 2] The three known Brocard solutions are listed as (m,n)=(4,5), (5,11), (7,71). [note: the source labels the pairs (m,n), but the entries are in the opposite order relative to n!+1=m^2.] No computation method, search range or runtime reported.

[p. 5] Lemma 4.2 reduces the residual cases to n<7 by its argument and says they can be checked by hand; no results of the checks are reported.

## Remarks

[p. 7] Section 6, Problems (all left to the reader):

1. The natural numbers contain infinitely many powerful pairs. Is this true for all coprime arithmetic progressions?
2. Show that x+y=z, (x,y)=1, with x,y,z all 4-powerful, has finitely many solutions assuming abc. What happens if x,y,z are 3-powerful?
3. When is x^n+y^n a powerful number?
4. Show that 2^n+1 is powerful only finitely often assuming abc.

[p. 8]

5. Show that (n!)^r+k is powerful only finitely often. [note: no ranges or abc hypothesis are specified in this exercise.]
6. Most results apply to the larger set of numbers greater than their radical squared; e.g. 48 is greater than its radical squared but is not powerful. What other properties does this set have?

## Cites

[p. 8] References used in Section 1 (p. 2):

- [1] A. Granville and T. Tucker (2012, as listed), It's As Easy As abc: abc implies Fermat's Last Theorem for sufficiently large exponents.
- [2] M. Overholt (1993), The diophantine equation n!+1=m^2: conditional finiteness of Brocard solutions.
- [3] M. Saul (year not given), The ABC conjecture: conditional finiteness of three consecutive powerful numbers.
