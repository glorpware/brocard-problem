# A8 continuation: Kummer rank, correlated offsets and trace capacity

Date 2026-12-10; branch research/a8-cubic-forced-residue-gap.
Immutable parent 3d921495668d2b293ce255a40a200723ecfc6859;
original main base fbbc55d9492c906d889f8704c818c675826cd9e4.
No change to main intended.

Notation: n>=4, N=n!/4, Delta=1+4N. Signed odd-power equation
t^(2q)-t^q=N covers either normalized adjacent factor being a
qth power for odd q. The written deductions A8.78, .79, .81, .83, .85 and .86 passed independent AI review. A8.84 remains a conjectural hypothesis. Computed claims have two-method
evidence. The conditional deductions explicitly assume A8.84
(Dedekind GRH); none uses abc or any unpublished announcement.
No claim of novelty or full solution.

### A8.78 Exact prime-obstruction density for every odd prime exponent

**Plain statement:** For an odd prime exponent and a positive integer N that is not a power of that exponent, the discriminant and its two roots determine the density of primes obstructing the signed power equation.

**Proof idea:** In the nonsquare case, dependency of the two Kummer classes would make a monic trace polynomial have a rational value with an impossible denominator. In the square case the two integer roots are coprime. Count the resulting Frobenius classes to obtain the densities.

Let N be any positive integer that is not a qth power, q an odd prime.
Let delta(N,q) be the natural density of rational primes p where

    t^(2q)-t^q-N=0 mod p

has no root. If Delta is nonsquare, put E=Q(sqrt(Delta)),
K=E(zeta_q), and k=[K:Q]. Then

    delta(N,q)=1/2+(q-1)^2/(q^2*k).

Here k=2(q-1) unless E is contained in Q(zeta_q), when k=q-1.
Do not assume independence of the quadratic splitting and cyclotomic
conditions if the two fields intersect.

If Delta is square, its two integer roots a,b of Y^2-Y-N are
coprime (a+b=1). If either is a signed integer qth power then
the polynomial has an integer root and delta=0. Otherwise

    delta(N,q)=(q-1)/q^2.

For N=n!/4, Bertrand's postulate supplies an odd prime p in
(n/2,n] (also at n=4); v_p(N)=1, so N is not a qth power for
any q>=2. In particular at q=3, E is real whereas Q(zeta_3)
is imaginary quadratic, and the density is exactly

    11/18 when n!+1 is nonsquare;
    2/9 when n!+1 is square but neither adjacent factor is a cube;
    0 when a normalized adjacent factor is a cube.

Thus for every n>=4 and odd prime q the signed equation has
an integer root iff it has a root modulo every prime. No assertion
about unrestricted Brown solutions follows from a q-power obstruction.

Proof. Let a=(1+sqrt(Delta))/2, b=(1-sqrt(Delta))/2.
Then a+b=1 and ab=-N. First suppose Delta nonsquare. The degree
of K/Q divides 2(q-1) and is prime to q, so a rational non-qth-power
cannot become a qth power in K: taking norms and Bezout gives
the claim. In particular [ab] is nonzero in K^*/K^{*q}, as
q odd makes -1 a qth power. By conjugation neither [a] nor [b]
is zero. If they span rank one over F_q, write [a]=j[b],
j nonzero. A Q-automorphism of K exchanging a,b gives
[b]=j[a], so j^2=1. The possibility j=-1 contradicts [ab]!=0.
It remains to exclude [a]=[b].

Suppose R=a/b is a qth power in K. Since [K:E] divides q-1,
norm and Bezout give R=z^q for some z in E. Norm_{E/Q}(R)=1
and q odd give Norm(z)=1. Thus w=z+z^-1 is rational.
Define the integral monic polynomials P_i of degree i for i>=1 by

    P_0(X)=2, P_1(X)=X, P_(i+1)(X)=X P_i(X)-P_(i-1)(X).

Induction gives P_q(w)=z^q+z^-q. Hence

    P_q(w)=R+R^-1=(a+b)^2/(ab)-2=-1/N-2.

If w=u/v in lowest terms, v>0, the reduced denominator
of a monic integral polynomial of degree q at u/v is exactly
v^q. Indeed multiplying by v^q yields u^q plus terms divisible
by v, coprime to v. The displayed right-hand side has reduced
denominator N. Therefore N=v^q, contrary to hypothesis.
This proves Kummer rank exactly two. This rational-denominator
argument is the new step; unlike A8.72 the factorial N is integral
and not a qth power. In the cubic case P_3(X)=X^3-3X.

The splitting field F=K(qthroot(a),qthroot(b)) has Galois group
over K isomorphic to C_q^2 by Kummer theory. It is Galois over Q
because all conjugates of its generators occur in F. At primes
inert in E there is no root of the quadratic in Y=t^q, giving
density 1/2. At split primes p not congruent to 1 mod q the
qth-power map is bijective and no obstruction occurs. At primes
splitting completely in K (density 1/k), the two Frobenius
coordinates in Gal(F/K) are uniform by Chebotarev; precisely
(q-1)^2 of q^2 elements have both coordinates nonzero. This
subset is stable under conjugation by Gal(F/Q), which permutes
a,b and raises roots of unity to an invertible power. All
statements disregard only finitely many bad-reduction primes.
Summing gives the nonsquare formula.

If Delta is square, a,b are coprime nonzero integers. If one
is a signed qth power then it gives an integer root immediately.
If neither is a qth power, each has a prime valuation nonzero
modulo q; their supports are disjoint, so their two classes
in Q^*/Q^{*q} are linearly independent. They remain independent
over Q(zeta_q) by the same norm argument. Apply Chebotarev
to the rank-two extension of Q(zeta_q). The only possible
obstructions are p=1 mod q with both coordinates nonzero.
The density is (q-1)^2/(q^2(q-1)). This proves every case,
including both signs. A genuine integral root reduces modulo
all primes; a nonsolution has positive prime-obstruction density,
hence some obstruction. This is a local-global criterion for
this polynomial family, not a local-global principle for all
polynomials. It supplies no all-index exclusion on its own.

Inputs: Kummer theory (Milne, Fields and Galois Theory v5.10,
Theorem 5.30, p.75) and Chebotarev (Sutherland, MIT 18.785,
Lecture 28, Theorem 28.9 and Remark 28.12), as read and recorded
in A8.72. No distribution assumption across different factorial
indices or primes is made.

### A8.79 Parity capacity for the Wilson trace equation; eventual exclusion

**Plain statement:** All sufficiently large factorial offsets avoid the exceptional cubic trace equation. The proof gives no explicit starting index.

**Proof idea:** Factor the trace polynomial as (w−1)²(w+2). Except at 3, each prime block of odd exponent must divide w+2, and the proof treats the prime 3 separately. The known factorial parity-mass estimate eventually forces these blocks to exceed the permitted size of w+2.

Put m=d-1>=1. The exceptional equation in A8.72 is

    w^3-3w=4*(-1)^m*m!-2
    (w-1)^2(w+2)=4*(-1)^m*m!.

For m>=4, write x=w-1, y=w+2=x+3. Then |x|>=3 since for
|x|<=2 the product |x^2(x+3)|<=20<4m!. Thus |y|<=2|x|,
and

    |y|^3 <= 4|x^2 y| =16m!.

Let e_p=v_p(m!). Since gcd(x,y) divides 3, at any prime
p!=3 with odd v_p(4m!), its entire block must divide y.
For p=2 the exponent is e_2+2, of the same parity as e_2.
For p>=5 it is e_p. At p=3 both valuations a=v_3(x),
b=v_3(y) are positive and min(a,b)=1. If e_3 is even,
a cannot be >=2, which would give e_3=2a+1 odd. Therefore
a=1 and b=e_3-2. When e_3 is even and >=4, force that
block into y as well. Let B be the product of these selected
blocks. The exact necessary bound is B^3<=16m!.

There is a separate eventual exclusion by reviewed A11.3
at profile length s=1. It gives

    sum_{p<=m, e_p odd} e_p log p = (1/2+o(1))log(m!).

Omitting p=3 loses O(m), as e_3<=m/2; the extra 2 exponent
can only help. Thus log B >= (1/2+o(1))log(m!), whereas
the necessary bound gives log B <= (log(m!)+log16)/3.
Contradiction for all sufficiently large m. This proves
only finitely many rank-one trace exceptions can exist.
It is non-effective as used here. In particular the finite
scan in A8.80 does not eliminate a possible finite middle
range between 10^8 and the unknown asymptotic threshold.

For fixed H>=3, A8.74's E_H is consequently bounded
independently of H (though its eventual constant is unknown).

## A8.80 Exact exclusion of every trace index m<=100000000

The finite screen implements B^3<=16m! using exact integer
weights l_p=floor(log_2(p^4)), u_p=ceil(log_2(p^4)).
For p<=100000000, p^4<2^128, so a 128-bit product and
integer bit-width compute both weights exactly (only p=2
has p^4 a power of two). If F is the selected-block sum
with lower weights, U the sum of e_p u_p over all primes,
a solution must satisfy 3F<=16+U. No floats are used.

Method A: incremental smallest-prime-factor factorization,
updating e_p and F,U after every m.
Method B: independent Eratosthenes prime list, exact Legendre
valuation on every p-specific plateau, difference arrays
and prefix sums. Both produce the identical complete survivor
list through 10^7 and 10^8: 203 indices, max 174241.

All survivors and m=1,2,3 were rejected by two independent
residual methods. For the absolute target T=|4*(-1)^m*m!-2|,
the only possible absolute root for T>=6 is ceil(cuberoot(T)):
for v>=2, (v-1)^3<v^3-3v<v^3. Compute GMP factorial and
exact integer cube root and substitute with the target sign.
Independently, trial-divide primes p in (m,m+2048], compute
m! mod p by Wilson's complementary factorial, and exhaust
all w mod p to find a no-root certificate. All 206 cases
have a witness, maximum first witness offset 145.
This verifies every d=m+1 in 2..100000001. It is a trace
scan, not a repeat or extension of the original cubic
factorial scan A8.56.

Commands from repo root (g++ 14.2.0, C++20, GMP):

    g++ -std=c++20 -O3 -Wall -Wextra -Wconversion scripts/arithmetic/trace_capacity.cpp -o /tmp/trace_capacity
    /tmp/trace_capacity 10000000 > /tmp/trace10m.txt
    /tmp/trace_capacity 100000000 > /tmp/trace100m.txt
    cmp /tmp/trace10m.txt /tmp/trace100m.txt
    g++ -std=c++20 -O3 -Wall -Wextra -Wconversion scripts/arithmetic/trace_residual.cpp -lgmpxx -lgmp -o /tmp/trace_residual
    (printf '1\n2\n3\n'; cat /tmp/trace100m.txt) | /tmp/trace_residual > /tmp/trace_residual.csv
    sha256sum /tmp/trace100m.txt /tmp/trace_residual.csv

The 10^8 run took 29.96 s and peak RSS 1576120 KiB;
residual replay 0.39 s. Both compiled warning-free. The
first residual invocation rejected m=1 due to an input guard;
the guard was corrected to admit m>=1, recompiled and the
complete 206-row run then passed. No result from the failed
invocation is counted.

Survivor file SHA256 d4552024b1c1ec7cbb7979fa5294c7e9ff2080c358e9dfa8f54131a182cb8a37.
Residual file SHA256 0ccf03469e3a3194dd43d313f181906687a7ba8727b69d1c1b5bc0582c44423e.
Both complete files retained in docs/data/A8-trace-survivors-100m.txt
and docs/data/A8-trace-residual.csv. For all checked d>=2 except
d=3, the A8.72 rank criterion therefore gives density 11/18,
subject to the written proof; d=3 remains rank one with opposite
classes. A8.79 gives eventual rank two separately, not full coverage.

### A8.81 Exact three-offset correlation

**Plain statement:** For primes above three, exactly one failure among the three stated Wilson tests is impossible. The five possible failure patterns have the densities listed in the proof.

**Proof idea:** Write the three modular tests in terms of quadratic splitting and cubic characters. Their character relations determine the possible failure patterns for each splitting type. Count the corresponding conjugacy-invariant sets to obtain the joint densities.

For every prime p>3, test the three Wilson residues -1,1,-1/2
for the polynomial 4(t^6-t^3) mod p. These are the offsets
d=1,2,3; for actual normalized factorials require n=p-d>=4.
Exactly zero, two or three tests fail, never one.

Proof: at p=2 mod 3 the cube map is bijective, offset one
passes, and offsets two and three fail together iff 2 is
nonsquare. At p=1 mod 3 and 2 nonsquare, offsets two and
three both fail, and offset one may fail as well.
At p=1 mod 3 and 2 square, choose s^2=2 and set
a=(1+s)/2,b=(1-s)/2 for offset two. The two roots for
offset three are a/s,-b/s. Write x=[a], y=[2] in the
cyclic cubic character group F_p^*/F_p^{*3}, written
additively as F_3. Since ab=-1/4, [b]=y-x;
since s^2=2, [s]=-y. Thus the cubic classes of the offset
three roots are x+y and -(x+y). Offset one fails iff y!=0,
offset two iff x!=0 and y-x!=0, and offset three iff x+y!=0.
For y=0 all pass when x=0, otherwise offsets two and three
fail. For y!=0, x=0 or x=y gives offsets one and three
failing; x=-y gives offsets one and two failing. This covers
every field case and proves the deterministic correlation.

The joint densities follow from the rank-two Kummer field for
offset two in A8.72, using A8.73 at d=2 or direct checking
w^3-3w=-6 has no integer root. It contains cuberoot(2), since
ab=-1/4 differs from 2 by a rational cube. The pair [a],[2]
is a basis since [2]=[a]+[b]. At primes splitting in
Q(sqrt(2),zeta_3), proportion 1/4, the nine (x,y) pairs
are uniform by Chebotarev (as conjugacy-invariant sets).
The contributions there are 1/36 for no failures,
2/36 for {2,3}, 4/36 for {1,3}, 2/36 for {1,2}.
When p=1 mod3 and 2 nonsquare, the pure cubic splitting
field of X^3-2 (degree six) is linearly disjoint from
Q(sqrt(2)): its only quadratic subfield is Q(zeta_3).
Thus within this quarter of primes the noncube proportion
is 2/3, giving 1/6 for all three and 1/12 for {2,3}.
At p=2 mod3 the split/nonsplit square-root cases each
have density 1/4 by the biquadratic field. Total:

    none 5/18; {2,3} 7/18; {1,3} 1/9; {1,2} 1/18;
    {1,2,3} 1/6; single failures zero.

These are simultaneous tests at one prime for three different
factorial indices. They do not imply independence of distinct
prime witnesses for one index.

## A8.82 Nineteen additional large gap indices, exact certificates

Reuse A8.67's 17 selected exponents m of p=3*2^m+1, with
both Proth and full Lucas certificates. Two methods determine
the complete offset patterns. A exponentiates in F_p[s]/(s^2-2)
using the shared field character relations just proved. B
independently computes roots via quotient remainders for each
quadratic Y^2-Y-c_d/4 (including the Frobenius Y^p-Y
condition). Both use exact Python integer arithmetic. The
program additionally exhausts every t mod p for every prime
5<=p<=2000 (301 primes), and all three methods agree on each
complete triple, including the no-single-failure rule.

    python3 scripts/arithmetic/wilson_triples.py --output /tmp/triples.json
    cmp /tmp/triples.json docs/data/A8-wilson-triples.json

The executed run wrote the same complete JSON (SHA256
06bce264dcaa3b649fbbe8eedc3c6a30b08c403271c752e1454a0ea2e50efb0c);
14.27 s on Python 3.13.5. The 17 offset patterns:

    m=30,66,2816: {1,2};
    m=41,209: {2,3};
    m=36,189,201,276,353,408,438,534,2208,3168,3189,3912: {1,3}.

All new offset-two/three indices n=3*2^m+1-d are distinct.
There are 19 of them, 15 beyond 10^15+40000; all exceed 10^8
and are below the reviewed exp(5500)
cutoff. The prior 15 offset-one exclusions are recovered.
These are additional relative to A8.67's selected set; no
claim of novelty relative to every other repository result.
The 17 p are 1 mod8 and 1 mod3. At each p the three ordinary
discriminants 0,2,1/2 are squares. Thus each additional witness
is cubic-specific at that prime; no unrestricted Brown
exclusion is inferred. No full factorial is constructed.

### A8.83 Controlled depth for neighboring large indices

**Plain statement:** For n one or two below 3·2^m, with m ≥ 6 and m not congruent to 2 modulo 3, the forced product to the power m+1 exceeds n!/4. This yields the stated decision depth for thirteen certified exclusions.

**Proof idea:** The binary digit formula determines the exponent of two in n!/4 at both neighboring indices. Its residue modulo three puts the full two-power into the forced product. An arithmetic–geometric mean bound and the stated elementary inequality then give the comparison.

For m>=6 and n=3*2^m-1 or 3*2^m-2, Legendre's binary digit
formula gives e_2=v_2(N)=n-m-3 or n-m-2 respectively.
Both are congruent to 2-m mod3. If m!=2 mod3, D includes
2^e_2. By AM-GM,

    N < n! <= ((n+1)/2)^n <= (3*2^(m-1))^n
      < 2^(n*(m+2/3)).

The last inequality is 3^3<2^5. Since n>=3(m+1)(m+3)
for m>=6 (base 190>=189, then exponential doubling
dominates the polynomial), (m+1)e_2 >= n*(m+2/3).
Thus D^(m+1)>N. Any cubic obstruction at p=n+2 or n+3
forces the necessary A8.57 size inequality to fail by
k=m+1. Of the 19 new indices in A8.82, 13 satisfy this
bound (the 13 exponent margins were checked exactly).
The six exceptions occur at m=41,209 (two each),353,2816
(one each); e_2 is divisible by 3. For them use the
prior reviewed A8.57 sufficient depth ceil(5 log n).
Neither assertion controls the first failing digit. No
actual enormous lifted residue was evaluated.

## A8.84 Explicit conditional hypothesis

For every number field L, all nontrivial zeros of the
Dedekind zeta function zeta_L(s) in 0<Re(s)<1 satisfy
Re(s)=1/2 (Dedekind GRH/ERH). This is an ordinary unproved
hypothesis; it is not merely Dirichlet GRH. It implies
B3.15 by factorization of cyclotomic Dedekind zeta functions.
The following deductions use only this hypothesis in
addition to unconditional mathematics, not an announced
result or any claim of an independently proved ERH.

### A8.85 Conditional individual cubic witness for square discriminant

**Plain statement:** Under the Dedekind GRH hypothesis A8.84, a square factorial successor with neither normalized neighbor a cube has a cubic-obstruction prime between n and (370n+600)².

**Proof idea:** Build the splitting field of the two cube roots and adjoin the square root of the primorial so excluded small primes ramify. Bound the extended field’s degree and discriminant using the unconditional primorial inequality. Effective Chebotarev yields a prime with the required Frobenius action.

Assume A8.84. For any n>=4 where n!+1 is square and
neither normalized neighbor is a cube, there is a prime

    n<p<=(370 n+600)^2

at which the cubic polynomial has no root. This is an
O(n^2) search ceiling specifically in the square-discriminant
case, where ordinary quadratic witnesses cannot exist.

Proof. Let a,b as in A8.78, coprime nonzero integers, and
let A,B be the positive cubefree parts of |a|,|b|. Sign is
irrelevant since -1 is a cube. Let R=rad(6N)=product_{p<=n}p.
Then AB<=R^2. The rank-two splitting field L=Q(zeta_3,
cuberoot(A),cuberoot(B)) has degree 18. The two cubic
extensions over Q(zeta_3) have relative discriminants dividing
27A^2,27B^2, respectively (power basis polynomial discriminant).
The tower discriminant and norm formulas give

    |D_L| <= 3^45 (AB)^12 <= 3^45 R^24.

For example, the first degree-three extension has discriminant
at most 3^3 *27^2 A^4; the second has relative discriminant
norm at most 27^6 B^12, giving the displayed bound.

To avoid primes dividing 6N, adjoin sqrt(R), obtaining a
Galois field L' of degree <=36 and

    |D_L'| <= |D_L|^2 (4R)^18 <= 3^90 4^18 R^66.

If the quadratic extension is trivial the same bound holds.
R is even squarefree, so Q(sqrt(R)) ramifies at every prime
dividing R. Any prime unramified in L' is therefore >n.
Choose an element of Gal(L/Q) lying in the rank-two subgroup
with both cubic coordinates nonzero; its conjugacy class
consists of elements with no fixed root of either cubic.
Lift it to Gal(L'/Q) by surjectivity. For an unramified
prime with that Frobenius class, the two cubics separately
have distinct roots mod p since p does not divide 3AB;
neither has an F_p root. This remains true even if their
reductions share a root over an algebraic closure, so no
extra avoidance of prime divisors of Delta is required.
The original a,b are obtained by multiplying A,B by
signed cubes of p-units and hence have the same cube status.

Use Bach-Sorenson explicit Chebotarev in the form
p <= (4 log|D_L'| + (5/2)[L':Q]+5)^2, conditional on
Dedekind GRH. Source read: Mayle-Wang (2024), On the effective
version of Serre's open image theorem, Theorem 5 and Corollary 6,
https://doi.org/10.1112/blms.13002, quoting Bach-Sorenson Theorem 5.1.
The original AMS PDF was unavailable in the web reader this turn;
the later published theorem statement was read directly.
The unconditional primorial bound $R\le4^n$ gives the next inequality. [Pinned Mathlib, `Nat.primorial_le_4_pow`](https://github.com/leanprover-community/mathlib4/blob/f897ebcf72cd16f89ab4577d0c826cd14afaafc7/Mathlib/NumberTheory/Primorial.lean#L63)

log 3<1.1 and log 4<1.4, the linear expression is at most
264 log R+360 log3+72 log4+95 <370n+600.

For nonsquare Delta, B3.11 already supplies under Dirichlet
GRH an ordinary witness p<=3(log Delta)^2=O(n^2 log^2 n).
Combining the two cases under A8.84 gives a conditional
polynomial search ceiling for every cubic nonsolution.
This presupposes nonsolution to guarantee a witness; it
does not exclude the possibility of actual cubic solutions.

### A8.86 Conditional polynomial-window density

**Plain statement:** Assume A8.84 and take H equal to the integer part of X to the one-third power. The limiting lower proportions of indices with a cubic witness and with a cubic witness passing the square test at that same prime are at least 11/18 and 2/9.

**Proof idea:** Bound the field degree and discriminant uniformly in the offset. Effective Chebotarev then counts the witnesses across the window with an error smaller than the main term. A short-interval prime estimate bounds the multiplicity at each index on average and gives the lower proportions.

Assume A8.84. Let X run through positive integers to infinity,
H=floor(X^(1/3)), and C_H(X) count n in [X,2X) with some
cubic Wilson obstruction at prime n<p<=n+H. Let J_H(X)
count those n with at least one such prime at which ordinary
squarehood passes (possibly other primes also give ordinary
obstructions). Then

    liminf C_H(X)/X >= 11/18,
    liminf J_H(X)/X >= 2/9.

The mean number of all cubic witnesses is asymptotic to
(11/18) H/log X; the mean number of purely cubic witnesses
is asymptotic to (1/9) H/log X. The claim concerns a growing
window and is conditional, unlike A8.74's fixed-window law.
No prime-pair independence or density-one claim is made.

Proof of uniformity: at d>=2 put A=(d-1)!, sigma=(-1)^d,
B=2A. Multiplying the sextic roots by B gives the monic
integral polynomial Z^6-B^3 Z^3-16 sigma A^5.
Its splitting field F_d has degree D<=36 by A8.72.
All six integral roots have absolute value <=4A under all
embeddings, because the two original Y-roots have abs<=2.
The field is spanned by monomials in six roots with each
exponent 0..5, using the monic sextic relations. Select D
linearly independent such integral monomials. Each conjugate
has absolute value <=(4A)^30. Hadamard on the embedding
matrix gives field discriminant bounded by
D^D (4A)^(60D) (the basis lattice discriminant is a nonzero
integer square times the field discriminant). Thus
log|D_Fd|=O(d log(2d)) uniformly. The polynomial discriminant
and scaling denominator have log magnitude O(log(2A)):
for Z^6-B^3 Z^3-C, the discriminant up to sign is
3^6 C^2 (B^6+4C)^3, where C=16 sigma A^5.
So at most O(d log(2d)/log X) bad primes near X are lost.
Handle d=1 separately with X^3-2, a fixed field.

Under A8.84, effective Chebotarev (Lagarias-Odlyzko/Serre)
for a conjugacy class C has counting error bounded by
absolute constant times (|C|/|G|) sqrt(x)
log(|D_F| x^[F:Q]); see Pierce, Turnage-Butterbaugh, Wood,
Invent. Math. 219 (2020), Theorem A p.703,
https://doi.org/10.1007/s00222-019-00915-z. Statement read
from NSF PDF text; screenshot request returned inaccessible.
Sum over the finitely many classes in each witness subset.
At d<=H this gives a uniform O(X^(5/6) log X)
error in counts over [X+d,2X+d), o(X/log X).
By A8.72 and A8.79 only finitely many d fail the generic
density 11/18. The purely cubic witness subset (quadratic
discriminant split, both cubic classes nonzero) has generic
density 1/9 and lies in p=1 mod3. The finitely many exceptional
offsets have negligible contribution to the growing mean.
Summing gives the two asserted mean incidence laws.

For each n, total available prime opportunities T(n) bound
all cubic witness counts. Koukoulopoulos, Primes in short
arithmetic progressions, IJNT 11 (2015), Theorem 1.1,
https://dms.umontreal.ca/~koukoulo/documents/publications/shortaps.pdf,
rendered p.2 read, gives the L1 mean prime-weight approximation
for fixed q=1 or 3, H=X^(1/3), from unconditional zero-density
exponent c=12/5+epsilon. For an integer window, the prime
sums are constant between integer endpoints, so transfer to
sum over n and divide by log X (uniform relative error O(1/log X)).
In particular sum |T(n)-H/log X|=o(XH/log X);
the same statement for p=1 mod3 has H/(2 log X) instead.
If W(n) counts witnesses and E={n:W(n)>0}, then
sum W <= |E| H/log X + sum |T-H/log X|.
The first incidence law gives the lower bound 11/18.
Apply the same inequality to the purely cubic witnesses
and the p=1 mod3 opportunities to obtain 2/9.
The latter counts having a cubic-only witness at a particular
prime, not absence of ordinary witnesses throughout the window.

## Scope, checks and review limitations

- Read AGENTS.md, the exact preceding branch note and claims, A11
  parity results, B3 and U3.5. Parent workspace rule files were
  unavailable, as in previous continuation. No claim of reading them.
- Rechecked the rational denominator proof, parity valuation at 3,
  all signed trace boundaries, prime correlations and the two
  explicit depth margins. Reopened Bennett et al. (2018) equation
  (1.14) and Arias de Reyna Theorem 11 (15)-(16) for A8.71/.76.
  The previous scalar cutoff script reran with exact margins
  116664 and 116704 as before. The earlier leading-frequency
  derivative bounds and dyadic count were author-rechecked,
  but the complete analytic assembly still lacks a fresh
  independent hostile referee; no prior status promotion and
  no new cutoff in that run. Two independent integration reviews subsequently accepted the 5500 cutoff in A8.76.
- C++ warning-free compiles; exact 10^7 and 10^8 trace comparisons,
  206 residual checks, 301 exhaustive small-prime triples,
  17 large-prime triple checks with two primality certificates,
  13 exact neighboring exponent inequalities, Python byte
  compilation, and prior scalar rerun all completed.
- At the source tip the standalone Lean source CubicRankDraft.lean was unbuilt
  auxiliary algebra only. The pinned Lean toolchain and the
  full project validation environment are unavailable; no
  full Python suite/Ruff/mypy/project check/Lean audit claimed.
  Direct Git transport was not used; the connector reads the
  immutable parent and creates a single commit with expected-head
  protection. All script/data Git blob identities are matched
  against locally executed bytes; registry and index preservation
  checked separately. No fresh independent AI or human reviewer.
- The new 19 explicit exclusions are cubic only. A8.80 is
  a trace equation scan, not 100 million new cubic exclusions.
  A8.79 establishes a non-effective eventual trace cutoff but
  no complete all-offset classification. No all-index cubic
  classification, no closure of the finite gap, no new unrestricted
  Brown exclusion, and no numerical upper bound on an abc constant.

Next: independently referee A8.78/79/81/83 and conditional
A8.85/86; use a quantitatively explicit parity-mass estimate
to close the trace middle range; look for two-prime correlations
needed for a density-one window theorem; keep the distinction
between modular certificate completeness and all-index
coverage. The original shallow forced-residue repulsion question
remains open.
