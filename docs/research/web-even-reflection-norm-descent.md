# Even factorial polynomials: reflection, local squares, and norm descent

**AI-authored mathematical deductions, pending review.** Author/model:
gpt-6-pro-web. Date: 13 December 2026. Written proofs and independent AI
audits; no human review or formal verification. No Lean, research code,
experiments, numerical enumeration, or counterexample searches were used.

**The Brocard--Ramanujan conjecture remains open.** This manuscript gives
structural restrictions and a sufficient exclusion criterion for a specified
family of even indices. It does not exclude a new individual index or
extend a certified numerical range. The local, global, and class-group
hypotheses are separated explicitly.

**Continuation notice (Sections 13--20):** the residual square-element case is now resolved for every even n>=6; the old odd-order class-group premise is shown vacuous for n=6 mod 8, n>=14. Read the stronger prime-half unit and class-group criteria below. The original Brocard conjecture remains open.

**Final continuation notice (Sections 21--28):** the manuscript now includes simultaneous residue ranks, explicit dyadically split representatives for all even residue classes, a quadratic-node order-index bound, exact local square-ideal tests, and an extended Artin evaluation. The reserved research is complete; the Brocard conjecture is not solved. Read Section 28 for the final proof audit and remaining gaps.

## 0. Reservation and scope

- Key: **even-reflection-norm-descent**, extending the model V5.64--65.
- Branch: research/web-even-reflection-norm-descent.
- Sole edited file: docs/research/web-even-reflection-norm-descent.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation: [c867aaaf14a3b532758b6e8e632fcaffb00a6784](https://github.com/glorpware/brocard-problem/commit/c867aaaf14a3b532758b6e8e632fcaffb00a6784).
- Question: determine the squareclass, relative ramification, and
  ideal-class restrictions obtained from the reflection of the factorial
  polynomial at **even** n, retaining its exact norm n!+1.
- Method: the quadratic reflection tower, local squareclasses, Hensel
  lifting, discriminants, and explicit unramified quadratic descent.

All 17 pre-existing live research branches and their topic notes were
inspected: the eight PRO branches; web-A6.109, web-E2.12, web-R3.83,
web-character-template-distance, web-factorial-order-exponent,
web-gap-three-cubic-collision, web-higher-intersection-determinants,
web-odd-kummer-rigidity; and wilson-smooth-density-2026-12-13. The open
PR and issue lists were empty. Reservations were rechecked after pushing.
The final pre-write check again found no competing reservation or open PR;
main retained the stated base. The updated mixed-prefix, distance-three,
and higher-intersection manuscripts were re-read and retained distinct
scopes, including at their latest development and handoff commits.

The closest reservation is
[the odd-index manuscript at 85c0a8f](https://github.com/glorpware/brocard-problem/blob/85c0a8f375b8dc2983d483407f83a3327fd5b9d7/docs/research/web-odd-kummer-rigidity.md).
Its Sections 8.3 and 13.7 explicitly exclude even indices because reflection
pairs change the model. This work treats that excluded quadratic tower.
It does not claim the odd-index Kummer module or its permutation-group
hypotheses. The present fields have degrees n/2 and n, and are distinct
from the quadratic squarefree-factorial fields in the order-exponent work.

Existing irreducibility and local-factor results in
[V5.65--79](../../branches/V-factorial-field.md) are background. The new
dyadic theorem concerns the **quotient root** beta in the degree-n/2 field.
The needed background is reproved below; no novelty is claimed for it.
No claim is promoted in the shared database.

The requested AGENTS.md, README.md, ai/DIGEST.md, and ai/P.md were read.
The external workspace AGENTS.md and rules/mathematics.md referenced by
the repository were absent at the documented local locations. The user's
pure-mathematics and manuscript-only instructions govern this work.

Ordinary integer abc is a standing project hypothesis but **is not used**.
Neither an announced statement, GRH, a numerical search, nor a uniform
Galois-group hypothesis is used.

## 1. Definitions and principal results

Let n=2k>=6, c=2k+1, and

$$
a_j=j(c-j)\ (1\le j\le k),\quad
 G(X)=\prod_{j=1}^{2k}(X-j)+1,\quad
 H(Y)=\prod_{j=1}^k(Y-a_j)+(-1)^k.
 \tag{1.1}
$$

Put N=n!+1. For a root alpha of G define

$$
\beta=\alpha(c-\alpha),\quad L=\mathbb Q(\beta),\quad
 K=\mathbb Q(\alpha),\quad d=c^2-4\beta.
 \tag{1.2}
$$

The fields are totally real, [L:Q]=k, [K:L]=2, and K=L(sqrt(d)).
All ideal valuations are normalized at a local uniformizer and concern
maximal orders unless explicitly stated otherwise. Define

$$
A_k=(2k-1)!!,\quad T_k=A_k^2+(-4)^k,\quad
 D_n=\frac{n!}{n+1}\sum_{j=1}^n\frac1j=|H'(0)|\in\mathbb Z.
 \tag{1.3}
$$

Let C(L;2) be the ordinary ideal class group modulo the subgroup generated
by the classes of primes above 2, and let
r_2(L;2)=dim over F_2 of C(L;2)/2C(L;2).

### Theorem A: the reflection discriminant

One has

$$
G(X)=(-1)^kH(X(c-X)),\quad
 N_{K/L}(\alpha)=\beta,\quad N_{L/\mathbb Q}(\beta)=N,
 \tag{1.4}
$$

$$
N_{L/\mathbb Q}(d)=T_k,\qquad
 \operatorname{disc}(G)=T_k\operatorname{disc}(H)^2.
 \tag{1.5}
$$

For every k>=3, T_k is a positive nonsquare integer and every prime divisor
exceeds n. The extension K/L is unramified above rational primes at most n
and ramifies above at least one rational prime greater than n.

### Theorem B: the quotient squareclass

| n modulo 8 | beta in completions of L above 2 |
| --- | --- |
| 0 | Nonsquare in every completion. |
| 2 | Nonsquare in every completion. |
| 4, n>=12 | Nonsquare in at least one completion. |
| 6 | Square in every completion. |

In particular H(Y^2) is irreducible over Q whenever n is not 6 modulo 8.
There is also a global obstruction: if n>=160 and n+1 has a prime divisor
congruent to 1 modulo 4, then beta is nonsquare in L and H(Y^2) is
irreducible, including when n is 6 modulo 8.

Thus a global square beta at n>=160 requires both n=6 modulo 8 and
every prime divisor of n+1 congruent to 3 modulo 4. This is a restriction
on a square **element**, not on every Brown index.

### Theorem C: the quartic closure

The quartic P(Z)=Z^4-cZ^2+beta is irreducible over L. If N=m^2, its
splitting field over L has group D_4 of order eight or V_4 of order four,
never C_4. It is V_4 exactly when beta is square in L. Consequently it
is D_4 in every case in which Theorem B proves beta nonsquare.
This describes the quartic over L, not the full Galois group of G over Q.

### Theorem D: an explicit sufficient exclusion criterion

Let n>=160 be 6 modulo 8, and suppose n+1 has a prime divisor 1 modulo 4.
Then

$$
\boxed{\gcd(N,D_n)=1,\quad r_2(L;2)=0
 \quad\Longrightarrow\quad n!+1\text{ is not a square}.}
 \tag{1.6}
$$

More generally, for every n>=6 congruent to 6 modulo 8, the conclusion
follows from gcd(N,D_n)=1, r_2(L;2)=0, and beta nonsquare in L.

For n=2 modulo 8 put U_j=beta-a_j and

$$
\gamma_r=\beta U_{2r}U_{2r+1},\qquad
 1\le r\le(k-1)/2.
 \tag{1.7}
$$

Each gamma_r is totally positive, has norm N, and is square in every
dyadic completion. The same sufficient criterion applies if at least
one gamma_r is globally nonsquare. Its nonsquareness is an extra premise;
the nonsquareness of beta does not prove it.

No coprimality or class-group premise above is established uniformly.

## 2. The reflection tower and real roots

### 2.1 Irreducibility and degrees

If G=UV with monic positive-degree integer polynomials, then at each
integer node j=1,...,2k the values U(j),V(j) are equal and are 1 or -1.
Thus U-V has 2k roots and degree below 2k, so U=V. The polynomials U-1
and U+1 partition the nodes and both have degree k. At node 1, the
nonvanishing one has absolute value 2, a product of k distinct positive
integer differences. Hence k!<=2, impossible for k>=3. This classical
integer-node proof is background [JL, Section 1; R1].

Pairing j with c-j gives
(X-j)(X-(c-j))=a_j-X(c-X), proving (1.4).
Now [K:L]<=2 and [L:Q]<=k, while irreducibility gives [K:Q]=2k.
Equality follows throughout, proving that H is irreducible and reflection
sigma(alpha)=c-alpha is the nontrivial automorphism of K/L.
The norm of alpha is beta, and H(0)=(-1)^kN gives the absolute norm.

The elements U_j are units of norm one, since

$$
N_{L/\mathbb Q}(\beta-a_j)=(-1)^kH(a_j)=1.
 \tag{2.1}
$$

### 2.2 Real root positions

Put B_s=prod_{i=1}^s(i-1/2), B_0=1. At j+1/2 the absolute unshifted
factorial product is B_j B_{2k-j}. Its consecutive ratio is
(j+1/2)/(2k-j-1/2), so the minimum is B_k^2>=B_3^2=225/64>1.
Adding one preserves the alternating half-integer signs. Hence G has
one root alpha_j in each (j-1/2,j+1/2), and

$$
\alpha_j>j\quad(j\text{ odd}),\qquad
 \alpha_j<j\quad(j\text{ even}).
 \tag{2.2}
$$

Uniqueness follows from the degree; the product sign next to j gives the
indicated side. For j<=k the map x -> x(c-x) is strictly increasing on
these intervals. The roots beta_j of H are positive and increasing;
beta_j-a_j has the same sign as alpha_j-j. The elements d are positive
under every embedding. Thus K and L are totally real.

For each 2r+1<=k, the units U_{2r},U_{2r+1} have the same real signs:
negative at beta_i for i<=2r, positive thereafter. Their product is
totally positive.

## 3. Discriminant, ramification, and support

Over a splitting field of H, write G as the product of
Q_i(X)=X^2-cX+beta_i. Their discriminants are c^2-4beta_i, and
Res(Q_i,Q_j)=(beta_i-beta_j)^2. Thus

$$
\operatorname{disc}(G)
 =N_{L/\mathbb Q}(d)\operatorname{disc}(H)^2.
$$

Moreover

$$
N_{L/\mathbb Q}(d)=4^kH(c^2/4)
 =\prod_{j=1}^k(c-2j)^2+(-4)^k=T_k.
 \tag{3.1}
$$

These are polynomial discriminants; field discriminants require order
indices.

For k=3,4, respectively,

$$
12^2<15^2-4^3<13^2,\qquad
 106^2<105^2+4^4<107^2.
$$

For k=5, 4^5<2(9!!)-1. Induction using A_{k+1}=(2k+1)A_k gives
4^k<2A_k-1 for every k>=5. Hence T_k lies between (A_k-1)^2 and A_k^2
if k is odd, and between A_k^2 and (A_k+1)^2 if k is even.
This proves it is positive and nonsquare. Every odd p<=n divides A_k,
so T_k is nonzero modulo p; T_k is also odd.

The order O_L[alpha] has relative discriminant d. At a dyadic prime,
2alpha-c is a unit and the quadratic algebra is étale. At an odd prime
p of L, removing square factors from d shows that K/L is ramified
exactly when v_p(d) is odd; the ramification is tame quadratic and has
discriminant exponent one. Therefore

$$
\mathfrak d_{K/L}
 =\prod_{v_{\mathfrak p}(d)\ {\rm odd}}\mathfrak p.
 \tag{3.2}
$$

Its rational support exceeds n. If it were empty the norm T_k would be
a square, so it is nonempty. This proves Theorem A.

A prime p of L dividing beta lies above a rational p>n. If p does not
divide c, then d=c^2 modulo p is a nonzero square, so K/L splits there.
The two roots of X^2-cX+beta reduce to 0,c; one reflected factor carries
the full valuation v_p(beta) at each prime upstairs and the other is
a unit. If c is composite, this holds on beta's entire support.

The ideal identity (beta,d)=(beta,c^2) does not imply a corresponding
rational norm coprimality: distinct prime ideals above one rational prime
may carry beta and d. The valid rational identity is

$$
\gcd(N,T_k)=
 \gcd\bigl(N,\ 1+(-1)^k(4^k k!)^2\bigr),
 \tag{3.3}
$$

obtained by multiplying T_k by (2^k k!)^2 and using N-1=2^k k!A_k.

If a prime of L above p<=n has residue degree one, it is inert in K/L.
Otherwise alpha would reduce to t in F_p, but G(t)=1 because the nodes
1,...,n include all residues modulo p. This again is independent of
Brownness.


## 4. The quotient squareclass at two

Each a_j is even. Set e_1=sum a_j and e_2=sum_{i<j}a_i a_j. Then

$$
e_1=k(k+1)(2k+1)/3,\qquad 4\mid e_2,
$$

$$
H(Y)\equiv Y^k-e_1Y^{k-1}+e_2Y^{k-2}+(-1)^k\pmod8.
 \tag{4.1}
$$

The omitted elementary symmetric coefficients are divisible by eight.

### 4.1 Local square criterion

In an unramified extension E/Q_2 with residue field F_{2^f}, every
odd-order root of unity zeta is a square. A unit 1+4t is square exactly
when Tr(bar(t))=0 in F_2. Indeed (1+2x)^2=1+4t is equivalent to
x^2+x=t. The residue map has kernel {0,1} and trace-zero image of
size 2^{f-1}, hence exactly the trace-zero subspace; Hensel lifts
every root because the derivative is a unit. Conversely every square
root of 1+4t reduces to 1. In particular 1+8O_E consists of squares.

A square unit with residue bar(zeta) must be zeta modulo four: choose
an odd-order square root of zeta; any other possible lift of the unique
residue square root differs by 2O_E.

### 4.2 Odd k

Here H modulo two is Y^k-1, squarefree, so every dyadic completion of L
is unramified. In one of them let zeta be the odd-order lift of beta's
residue; zeta^k=1.

Since c=3 modulo four, a_j/2 is odd exactly for j=1,2 modulo four.
The parity of e_2/4 is the parity of the number of pairs of such j.
Together with the e_1 formula this gives

$$
\begin{array}{c|cc}
k&e_1\bmod8&e_2\bmod8\cr \hline
4s+1&2+4s&4s\\
4s+3&4(s+1)&4(s+1).
\end{array}
$$

Expansion at zeta gives

$$
\beta\equiv
 \begin{cases}
 \zeta+2+4s(1+\zeta^{-1}) &(k=4s+1),\\
 \zeta+4(s+1)(1+\zeta^{-1}) &(k=4s+3)
 \end{cases}\pmod8.
 \tag{4.2}
$$

To check the first line put beta=zeta+2+4t. Multiplying H(beta)=0
by zeta gives, modulo eight,

$$
4kt+(2k-e_1)+(4\binom{k}{2}+e_2)\zeta^{-1}=0.
$$

After division by four this says t=s(1+zeta^{-1}) modulo two.
For the second line put beta=zeta+4t; the corresponding equation is
4kt-e_1+e_2 zeta^{-1}=0. The unit derivative gives the unique root lifts.

For k=4s+1, beta=zeta+2 modulo four is nonsquare in every completion,
but beta-2 is square: after division by zeta, its trace obstruction is
s Tr(bar(zeta)^{-1}+bar(zeta)^{-2})=0. For k=4s+3 the same trace
calculation makes beta itself square. This proves the n=2,6 rows.

### 4.3 Even k

Write k=D s with D=2^{v_2(k)} and s odd. Modulo two,
H(Y)=(Y^s+1)^D. Choose a residue root b of Y^s+1 and its odd-order
lift zeta in the associated unramified extension E/Q_2. The
degree-D Hensel block above b reduces to (Y-b)^D; the complementary
block is a unit at zeta. Modulo four,

$$
H(\zeta)\equiv2-e_1\zeta^{-1}.
 \tag{4.3}
$$

If 4|k, e_1=0 modulo four, so H(zeta) has valuation one for every b.
If k=2 modulo four, e_1=2 modulo four, and the valuation is one for
b!=1. In these cases the degree-D block translated by Y=zeta+Z
is Eisenstein: its nonleading coefficients are even and its constant
term has valuation one.

The field Q_2(beta) contains E: its residue field contains b, and
Hensel lifting the odd-order root b within Q_2(beta) gives the same
zeta, which generates E. Thus the Eisenstein block describes that
completion, and beta-zeta is a uniformizer there.
If beta/zeta=t^2, then t reduces to 1, so t-1 and t+1 both have
positive valuation. Their product would have valuation at least two,
although beta/zeta-1 has valuation one. Since zeta is a square,
beta is nonsquare.

This covers every completion if 4|k. If k=2 modulo four and k>=6,
then s=k/2>=3 and a residue root b!=1 exists. The omitted k=2 is
the exceptional n=4. Since H is irreducible, beta nonsquare in L is
equivalent to irreducibility of H(Y^2), completing the local theorem.

### 4.4 Twists for n=2 modulo eight

For j=2r,

$$
a_j+a_{j+1}=2k+8r(k-r)\equiv2\pmod8,\qquad 8\mid a_j a_{j+1}.
$$

Hence gamma_r=beta(beta-a_j)(beta-a_{j+1}) is congruent to
beta^2(beta-2) modulo eight. The latter is a square unit by 4.2;
their quotient belongs to 1+8O_E. Thus gamma_r is a square in every
dyadic completion. Section 2 gives positivity and norm N.

### 4.5 Nonsquareness of alpha

The existing V5.65 gives irreducibility of G(Z^2). A short
reflection-specific proof of the needed fact is as follows.
If beta is nonsquare in L, the relative norm excludes alpha square
in K. This covers n=0,2,4 modulo eight.

For n=6 modulo eight, k>=3 is odd. Choose a nontrivial residue root
b!=1 of Y^k-1. The corresponding completion L_v is unramified,
beta=t^2 in L_v, and bar(t)!=1. Each completion K_w above v is
unramified over L_v or equal to it, by Section 3. The identity

$$
(\alpha+t)^2=\alpha(c+2t)
$$

identifies alpha's squareclass with c+2t. Since c=3 modulo four,
c+2t=1+2(1+t) modulo four, with nonzero second term. In an unramified
dyadic extension a square of residue one is one modulo four.
Thus alpha is nonsquare in K_w, hence in K. The identity's factors
are nonzero since d!=0.

Therefore [K(sqrt(alpha)):L]=4 and Z^4-cZ^2+beta is irreducible
over L. It also follows that G(Z^2) is irreducible over Q.
No new assumption on the original polynomial is introduced.


## 5. A global obstruction from a square node

### 5.1 Exactly when a square node exists

For odd c=2k+1, some a_j=j(c-j), 1<=j<=k, is an integer square
if and only if c has a prime divisor congruent to 1 modulo four.

Here is a self-contained proof of the needed two-squares fact. If
p=1 modulo four is prime, Wilson's inverse-pair proof gives
(p-1)!=-1 modulo p. Splitting the factorial into its two halves gives
t^2=-1 modulo p with t=((p-1)/2)!. Let q=floor(sqrt p).
The (q+1)^2>p pairs (x,y) in {0,...,q}^2 cannot have distinct residues
x+ty modulo p. The difference (u,v) of two pairs is nonzero,
|u|,|v|<=q<sqrt p, and p divides u^2+v^2. Since
0<u^2+v^2<2p, it equals p. Both coordinates are nonzero.

Write c=ep. Then j=e min(u^2,v^2) lies between 1 and k, and

$$
j(c-j)=(euv)^2.
 \tag{5.1}
$$

Conversely, if j(c-j) is square, divide j and c-j by their gcd.
The resulting positive coprime factors are r^2 and s^2. The odd
integer r^2+s^2>1 divides c. Every prime q dividing it is odd and
does not divide rs, so -1 is a square modulo q. A square root of
-1 has multiplicative order four; hence q=1 modulo four.
This proves the equivalence.

### 5.2 A square node prevents beta from being square when n>=160

Suppose beta is square in L. Its integral square root generates L,
so its monic minimal polynomial V has degree k and

$$
H(Z^2)=(-1)^k V(Z)V(-Z).
 \tag{5.2}
$$

The roots of V are epsilon_i sqrt(beta_i), with one sign epsilon_i
for each conjugate. If a_j=t^2, with t a positive integer, then
H(t^2)=(-1)^k, and (5.2) forces

$$
|V(t)|=|V(-t)|=1.
 \tag{5.3}
$$

We show that one of these absolute values is larger than one.

At alpha_j the unshifted product has absolute value one. From its
half-integer window,

$$
|\alpha_j-j|
 <\frac1{B_{j-1}B_{2k-j}}
 \le\frac1{B_{k-1}B_k}.
$$

The last inequality follows by consecutive ratios; the smallest product
with total index 2k-1 is the central one. Since j<=k and alpha_j lies
in its window,

$$
|\beta_j-a_j|
 =|\alpha_j-j|\thinspace|c-\alpha_j-j|
 <\frac{2k}{B_{k-1}B_k}.
 \tag{5.4}
$$

All beta_i and a_j lie strictly between 0 and c^2/4 by Section 2.
For i!=j,

$$
|-\epsilon_jt-\epsilon_i\sqrt{\beta_i}|
 \ge |t-\sqrt{\beta_i}|
 =\frac{|a_j-\beta_i|}{t+\sqrt{\beta_i}}
 \gt\frac{|a_j-\beta_i|}{c}.
$$

The jth factor is t+sqrt(beta_j)>sqrt n because a_j>=a_1=n.
Moreover H(a_j)=(-1)^k implies
prod_{i!=j}|a_j-beta_i|=1/|a_j-beta_j|. Hence

$$
|V(-\epsilon_jt)|
 \gt\frac{\sqrt n}{c^{k-1}|\beta_j-a_j|}
 \gt\frac{\sqrt n\thinspace B_{k-1}B_k}{2k\thinspace c^{k-1}}.
 \tag{5.5}
$$

Using B_r>=r!/2^r gives

$$
|V(-\epsilon_jt)|
 \gt\frac{\sqrt n\thinspace((k-1)!)^2}{4^k c^{k-1}}
 \gt\frac{\sqrt n}{4}
   \left(\frac{(k-1)^2}{36c}\right)^{k-1}.
 \tag{5.6}
$$

The elementary integral estimate for log(r!) gives r!>(r/3)^r,
which justifies the second inequality. For k>=80,
(k-1)^2-36(2k+1)=k^2-74k-35>0, and sqrt(2k)/4>1.
Thus (5.6) exceeds one, contradicting (5.3).

This proves the global part of Theorem B with the conservative threshold
n>=160. No claim that the threshold is optimal is made. The proof is a
uniform root-product estimate; it contains no enumeration of indices.

## 6. The quartic closure and the Brown norm obstruction

We prove the elementary classification used here; it agrees with
[C-Q, Corollary 4.5]. Write alpha'=c-alpha and
u=sqrt(alpha), v=sqrt(alpha'). The splitting field of P over L is

$$
E=L(u,v)=K(u,\sqrt\beta).
 \tag{6.1}
$$

Section 4.5 gives [K(u):L]=4. An element b in L* becomes square
in K=L(sqrt d) exactly when b or b/d is square in L: expand
(x+y sqrt d)^2=b and use characteristic zero to obtain xy=0.

If beta=t^2 in L, then v=t/u, E=K(u), and the reflection lift
u -> v, v -> u has order two. Along with simultaneous negation
it gives V_4. If beta/d is square in L but beta is not, then
sqrt(beta) lies in K and is negated by reflection. The lift
u -> v, v -> -u has order four, giving C_4. If neither beta nor
beta/d is square, beta remains nonsquare in K. Its squareclass is
independent of that of alpha: otherwise beta/alpha=alpha' would be
square in K, and applying reflection would make alpha square, contrary
to Section 4.5. Thus [E:K]=4 and [E:L]=8; independent sign changes
and reflection give D_4.

At a Brown index N=m^2, a square beta/d would have rational norm

$$
N_{L/\mathbb Q}(\beta/d)=m^2/T_k
$$

equal to a rational square, contrary to Theorem A. Thus C_4 is
impossible. The nonsquare alternatives in Theorem B force D_4,
proving Theorem C. Also,

$$
N=m^2\quad\Longrightarrow\quad
 \bigl(\beta\in K^{\times2}\iff\beta\in L^{\times2}\bigr).
 \tag{6.2}
$$

The Brown norm hypothesis is essential to this last statement and
to the exclusion of C_4; neither has been asserted for arbitrary n.

## 7. The derivative gate and the class-group criterion

Differentiating the reflection identity at zero gives

$$
H'(0)=(-1)^{k-1}\frac{n!}{c}\sum_{j=1}^n\frac1j.
 \tag{7.1}
$$

This proves the integrality of D_n. Suppose gcd(N,D_n)=1.
Every p|N exceeds n, and zero is a simple root of H modulo p.
Coprime Hensel factorization gives exactly one local factor on which
beta is nonunit: a linear factor over Q_p. The other factors have
unit beta. If b is this root, expansion at zero gives

$$
H(0)=-b\bigl(H'(0)+bQ(b)\bigr),
$$

with Q p-integral and the parenthesis a unit. Hence v_p(b)=v_p(N).
If N=m^2, every prime-ideal valuation of beta is even, and

$$
(\beta)=J^2,\qquad N_{L/\mathbb Q}(J)=m.
 \tag{7.2}
$$

This is where square norm is legitimately strengthened to square ideal.
Without the derivative condition the step is unjustified; Section 9
describes explicit local alternatives.

For n=6 modulo eight, beta is totally positive and square at every
dyadic completion. If it is globally nonsquare, L(sqrt beta)/L is a
nontrivial quadratic extension, unramified at every odd prime by (7.2),
split at the dyadic primes, and split at every real place. The ordinary
ideal class group therefore surjects onto C_2 by the Artin map, and
the classes above 2 lie in its kernel. Thus r_2(L;2)>=1.
This is the standard Hilbert class field consequence, with the
splitting condition retained [M-CFT, Theorem 0.4 and Exercise 3.15].

Section 5 proves global nonsquareness for the explicit family in
Theorem D. This establishes (1.6), without assuming an unproved
number-theoretic conjecture.

For n=2 modulo eight, (gamma_r)=(beta), since the U_j are units.
The positivity and dyadic squares from Section 4.4 allow the same
argument for any globally nonsquare gamma_r.

Under gcd(N,D_n)=1 and r_2(L;2)=0 there are exact reformulations:

- for n=6 modulo eight, N is square if and only if beta is square in L;
- for n=2 modulo eight, N is square if and only if every gamma_r is
  square in L, equivalently if at least one gamma_r is square.

The reverse directions follow by taking norms, because beta and gamma_r
are integral and each has norm N. These reformulations keep both
arithmetic gates explicit and do not prove either side false.

If n+1 is prime, the derivative gate never holds for n>=6: Section 9
gives H(Y)=Y^k modulo p=n+1, so p divides both N and H'(0).
This exceptional case is not silently included in Theorem D.


## 8. The residual square case as simultaneous polynomial Pell identities

Beta is square in L if and only if there are polynomials A,B in Z[Y]
such that

$$
H(Y)=(-1)^k(A(Y)^2-YB(Y)^2),
 \tag{8.1}
$$

with these degree conditions:

- for k=2s+1, B is monic of degree s and deg A<=s;
- for k=2s, A is monic of degree s and deg B<=s-1.

For necessity take the monic minimal polynomial V of an integral
square root of beta. It has degree k and
H(Z^2)=(-1)^kV(Z)V(-Z). Writing V(Z)=A(Z^2)+ZB(Z^2)
gives (8.1) and the degree conditions. Conversely (8.1) evaluated at
beta gives A(beta)^2=beta B(beta)^2. The polynomial B is nonzero
(otherwise irreducible H would be a square), and deg B<k, so
B(beta)!=0. This gives a square root of beta in L.

Evaluation at zero and at the nodes gives

$$
A(0)^2=N,\qquad
 A(a_j)^2-a_jB(a_j)^2=1\quad(1\le j\le k).
 \tag{8.2}
$$

At a square node a_j=t^2, the two integer factors
A(a_j)-tB(a_j) and A(a_j)+tB(a_j) multiply to one.
Hence B(a_j)=0 and A(a_j)=1 or -1.

The residual square case therefore requires k Pell identities tied to
the same two low-degree integer polynomials. Solving the k Pell
equations separately would discard this constraint. Sections 4 and 5
exclude (8.1) outside the stated residual family. Exclusion in that
remaining family is open here.

## 9. Exact local defects at the boundary prime n+1

This section explains quantitatively why the square-ideal gate cannot
be omitted. It is a conditional local theorem, not a construction of
an actual new Brown solution.

### Theorem 9.1

Let p=2k+1 be prime, k>=3, n=p-1, and write
mathcal H_n=sum_{j=1}^n 1/j. Suppose

$$
v_p(N)=2a,\qquad v_p(\mathcal H_n)=2,\qquad a\ge1.
 \tag{9.1}
$$

Then L tensor Q_p is Q_p times a totally ramified field of degree k-1.
The valuations of beta in these components, normalized separately,
are 2a-1 and 1. In particular (beta) is not an ideal square.
For every a,

$$
v_p(\operatorname{Disc}L)=k-2,\quad
 v_p(\operatorname{disc}H)=k,\quad
 v_p[\mathcal O_L:\mathbb Z[\beta]]=1.
 \tag{9.2}
$$

The upper field has the following exact local invariants. Every
nontrivial field factor is totally ramified.

| Quantity | a=1 | a>=2 |
| --- | --- | --- |
| Factor degrees of K tensor Q_p | 2, n-2 | 1, 1, n-2 |
| Corresponding valuations of alpha | 1, 1 | 1, 2a-2, 1 |
| v_p of the norm of the relative discriminant | 2 | 1 |
| v_p(T_k) | 2 | 3 |
| v_p(Disc K) | n-2 | n-3 |
| v_p(disc G) | n+2 | n+3 |
| v_p[O_K:Z[alpha]] | 2 | 3 |

In particular (alpha) is not an ideal square either. Both beta and alpha
are nonsquare elements under (9.1), even if N is assumed globally square.

### Proof

Modulo p the nodes are a_j=-j^2, and j^2 for 1<=j<=k run through
the nonzero quadratic residues once. Thus

$$
\prod_{j=1}^k(Y+j^2)=Y^k-(-1)^k,\qquad H(Y)=Y^k\pmod p.
 \tag{9.3}
$$

Equation (7.1) gives v_p H'(0)=1. Set r=2a-1. The polynomial

$$
J(Z)=H(p^r Z)/p^{2a}
$$

is p-integral. Its constant and linear coefficients are units; its
ith coefficient for 2<=i<k is divisible by p^{(i-1)r}, and its
leading coefficient by p^{(k-1)r-1}, with positive exponent.
Its reduction is therefore affine with nonzero constant and linear
terms. Hensel gives a unit z and a root b=p^{2a-1}z of H.

Write H(Y)=(Y-b)Q(Y). Synthetic division gives Q in Z_p[Y],
Q(Y)=Y^{k-1} modulo p, and Q(0) has valuation one. Thus Q is
Eisenstein of degree k-1. This proves the local decomposition of L
and the two valuations of beta. All these ramification degrees are
less than p, so the ramification is tame.

Also v_p H'(b)=1: H'(0) has that valuation and every higher
contribution has valuation at least two. The Eisenstein factor is
p-maximal, so its polynomial discriminant has the tame field exponent
k-2. Therefore

$$
\operatorname{disc}H=\operatorname{disc}Q\cdot Q(b)^2,\qquad
 Q(b)=H'(b)
$$

give exponent k. Comparing field and polynomial discriminants gives
the index exponent one in (9.2). The local Eisenstein and tame
discriminant inputs are [C-E, Theorems 2.3 and 3.1; C-D, Theorem 4.13
and Corollary 4.16].

In the Eisenstein component, normalized valuations satisfy
v(beta)=1 and v(p)=k-1, so d=p^2-4beta has valuation one.
Adjoining its square root gives a totally ramified quadratic extension,
hence a field of degree 2(k-1)=n-2 over Q_p. There alpha=(p+sqrt d)/2
has valuation one and the absolute discriminant exponent is n-3.

In the rational component, if a=1 then b has valuation one, as does d.
This gives a ramified quadratic factor, alpha valuation one, and
discriminant exponent one. If a>=2, then

$$
d=p^2(1-4b/p^2)
$$

is a square in Q_p because the parenthesized unit is one modulo p.
Writing its square root as p s with s=1 modulo p, the two roots
p(1+s)/2 and p(1-s)/2 have valuations 1 and 2a-2.
Thus the factor splits into two linear factors. This proves the
field discriminants and relative discriminant entries of the table.

Finally T_k=4^k H(p^2/4). If a=1, the constant term has valuation
two and the other contributions have larger valuation. If a>=2,
the linear contribution has valuation exactly three, the constant
has valuation at least four, and the remaining terms have valuation
at least five (the leading term has valuation at least six).
Hence the T_k exponents are two and three. Formula (1.5) gives
the polynomial discriminants, and the index-discriminant identity
gives the final row. QED.

### What this does and does not exclude

At a Brown index with p=n+1, the first condition in (9.1) holds with
a=v_p(m). If the harmonic valuation is two, beta is nonsquare and
the quartic closure is D_4. The local configuration still permits
N to be a rational square; it does not contradict Brownness.

For completeness v_p(mathcal H_{p-1})>=2 for p>=5 follows without
a search. Pair j with p-j to obtain

$$
\mathcal H_{p-1}\equiv
 -p\sum_{j=1}^{(p-1)/2}j^{-2}\pmod{p^2}.
$$

The full sum of inverse squares is zero modulo p, by multiplication
by an element whose square is not one. It is twice the half sum,
so the displayed expression vanishes. Thus a Brown index with
prime n+1 and a V_4 quartic closure must satisfy the additional
exceptional condition v_p(mathcal H_{p-1})>=3. No uniform exclusion
of that condition is proved.

Theorem 9.1 illustrates a possible local pattern under explicit
valuation hypotheses. It is not evidence that an unknown global
Brown solution exists, and it is not a numerical counterexample
search. Its role is to retain the ideal and order defects that a
square-norm argument would otherwise overlook.

## 10. A relative Pell unit already present at every index

Let U=prod_{j=1}^k(alpha-j). Each factor is a unit and

$$
N_{K/L}(U)=\prod_{j=1}^k(\beta-a_j)=(-1)^{k+1}.
 \tag{10.1}
$$

The elements

$$
b=U+\sigma(U),\qquad
 w=(U-\sigma(U))/(2\alpha-c)
$$

belong to Z[beta]. An invariant integer polynomial under X -> c-X
is an integer polynomial in X(c-X), by removing its highest even
term successively. The difference of a polynomial at X and c-X
is divisible by 2X-c over Z[X], and the quotient is invariant.
These facts prove the membership assertions. They give

$$
b^2-dw^2=4(-1)^{k+1}.
 \tag{10.2}
$$

For even k there is a unit of relative norm -1. At each odd
ramified prime the residue of -1 must then be a square. At the
rational level, every prime dividing T_k=A_k^2+4^k is 1 modulo
four, directly by reducing this sum of two coprime squares.
All these norm and unit properties hold independently of Brownness.
Their existence alone cannot distinguish N square from nonsquare.

## 11. First gap, next lemma, and proof audit

### What has been proved

The reflection quotient gives a degree-n/2 field retaining exact norm
n!+1, a nonsquare discriminant norm supported entirely above n, and
a precise dyadic squareclass distinction. The square-node argument adds
an explicit global nonsquareness family. Together they force the
quartic alternative and the class-group criterion in Theorems C and D.
The boundary theorem retains exact local defects that the criterion
deliberately excludes.

### The first gap toward Brocard classification

Theorem D does not prove that gcd(N,D_n)=1 and r_2(L;2)=0 hold
together at every index of its stated family, or even that they hold
through any new numerical interval. The localized class group can
have even order. A nontrivial unramified quadratic extension is then
allowed. Inferring odd class number from a generic heuristic, or
inferring ideal-square valuations from rational square norm, would
be an unjustified step.

Thus the result is an unconditional implication with explicit
arithmetic premises, not an unconditional classification of the
congruence class n=6 modulo eight. It also does not assert that the
globally square quotient case occurs at a new Brown index.

### A concrete next lemma

A precise continuation target is the following assertion, **not
proved or assumed here**:

For every n=2k>=160 with n=6 modulo eight and every prime divisor
of n+1 congruent to 3 modulo four, there are no A,B in Z[Y] with

$$
\deg A\le(k-1)/2,\quad B\text{ monic of degree }(k-1)/2,
$$

$$
A(Y)^2-YB(Y)^2
 =1-\prod_{j=1}^k(Y-j(n+1-j)).
 \tag{11.1}
$$

This is exactly the residual beta-square case, with its degree and
factorial-node conditions retained. Proving it would establish global
nonsquareness of beta for all even n>=160, and would eliminate V_4
from every even Brown solution with n>=160. It would still leave the
class-group and derivative gates needed for a Brocard exclusion.
The scope of this proposed lemma is therefore not overstated.

A separate useful direction is to prove nontriviality of one explicit
twist gamma_r for n=2 modulo eight, while keeping its proved dyadic
splitting. Section 4 does not supply that global nontriviality.

### Independent AI checks and corrections retained

Three independent agents audited branch overlap and developed or
checked the arguments. The dyadic coefficient expansion and twists
were independently derived; the square-node estimate was independently
checked with the conservative n>=160 threshold; the boundary theorem
was checked in both a=1 and a>=2 cases.
The final review added the local-field identification needed for the
Eisenstein block in Section 4.3, the squareclass-independence step in
Section 6, and the explicit n>=160 range in the consequence of the
proposed next lemma. These corrections are incorporated above.

The audit explicitly distinguishes:

- the rational square norm N from square ideals and square elements;
- beta in L from alpha in K and from their conjugates in a splitting field;
- polynomial discriminants from field discriminants and order indices;
- a square in every dyadic completion from a global square;
- a nonsquare beta from a possibly square unit twist gamma_r;
- an ideal gcd from the gcd of rational norms;
- the relative quartic Galois group from the full group over Q;
- a conditional local pattern from an actual new Brown solution.

All new statements remain **AI deductions pending review**. No human
referee, Lean verification, or formal proof status is claimed. No
literature-priority assertion is made for the general algebraic
mechanisms or for the resulting specialization.

## 12. Sources and exact uses

The external sources below were opened and the stated portions checked
on 13 December 2026. The new factorial-specific deductions are proved
in this manuscript; the citations support only the specified background.

- **[JL]** Lenny Jones and Alicia Lamarche, *The irreducibility of
  polynomials related to a question of Schur*, Involve 9 (2016), 453--464,
  [publisher PDF](https://msp.org/involve/2016/9-3/involve-v9-n3-p09-p.pdf),
  [DOI](https://doi.org/10.2140/involve.2016.9.453).
  Section 1, printed p. 453, records the Westlund--Fluegel result on
  a product of distinct integer linear factors plus or minus one.
  The needed consecutive-node proof is supplied in Section 2 above.

- **[C-Q]** Keith Conrad, *Galois Groups of Cubics and Quartics
  (Not in Characteristic 2)*,
  [author PDF](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf).
  Corollary 4.5, printed pp. 13--14: the V_4/C_4/D_4 classification
  for an irreducible even quartic, with both squareclass tests retained.
  Section 6 above proves the special case directly.

- **[M-ANT]** J. S. Milne, *Algebraic Number Theory*, version 3.08
  (19 July 2020),
  [author PDF](https://www.jmilne.org/math/CourseNotes/ANT.pdf).
  Theorem 3.35 gives the discriminant criterion for ramification;
  Proposition 7.31 and Theorem 7.33 give simple-root and coprime-factor
  Hensel lifting; Chapter 7 gives the unramified local-field framework.

- **[M-CFT]** J. S. Milne, *Class Field Theory*, version 4.03
  (6 August 2020),
  [author PDF](https://www.jmilne.org/math/CourseNotes/CFT.pdf).
  Theorem 0.4 identifies finite everywhere-unramified abelian
  extensions with quotients of the ordinary class group, including
  the real-place convention. Exercise 3.15 records the additional
  splitting condition at a specified set of primes. Section 7 above
  uses only its elementary Artin-map quotient consequence.

- **[C-E]** Keith Conrad, *Totally Ramified Primes and Eisenstein
  Polynomials*,
  [author PDF](https://kconrad.math.uconn.edu/blurbs/gradnumthy/totram.pdf).
  Theorem 2.3: maximality at an Eisenstein prime; Theorem 3.1 and
  Corollary 3.5: total ramification and normalized root valuation.

- **[C-D]** Keith Conrad, *The Different Ideal*,
  [author PDF](https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf).
  Theorem 4.13 and Corollary 4.16 give the tame different exponent
  e-1 and the resulting discriminant exponent; the relative version
  is discussed on printed p. 18.

- **[R1]** Repository background, pinned to the base
  [field-squares manuscript](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-squares.md)
  and
  [field supplement](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-supplement.md).
  These contain the existing all-index results summarized by V5.65--79.
  This manuscript's new assertions concern the even reflection quotient
  and do not replace the status or scope of those earlier results.



---

## 13. Continuation: the squareclass problem is closed, but not Brocard

**13 December 2026; continuation model tag gpt-6.2-sol-web. AI mathematical
deductions pending independent review.** The previous sections and their
provenance are retained. This continuation uses only written mathematics,
including a same-author symbolic audit. The earlier independent AI reviews
do not extend automatically to these new statements. No Lean, research code,
experiment, numerical enumeration, or counterexample search is used.

The start-of-turn live audit confirmed main at
5cd33a380926705e083a3addbebe7515b05ac389 and this branch at
4d1aea0f96dbb74619e0f8900e5541cc4abb6c69. The advanced mixed-prefix manuscript
web-R3.83 at 3490fbfec73ff29a1e25cd335715486c1426b535, and its later revision
2bb8077173bdd3632d940066120ec9694bc27c92, were inspected. Its terminal
Euclidean digits, prefix fibers, and factorial-block phase estimates
remain separate from this variable-degree number-field descent.
The other previously inspected branches retained their last verified
tips. Open PR and issue lists were empty. Main and the reserved branch
were unchanged at the pre-write recheck. No new branch is created.
The previous absence of the two external workspace instruction files
remains disclosed in Section 0.

The principal results of this continuation are as follows.

* **ERN.1.** For every even n>=6, beta is nonsquare in L. In particular
  H(Y^2) is irreducible over Q, and the proposed polynomial Pell obstruction
  (11.1) is completely resolved (without the n>=160 cutoff or a hypothesis
  on the prime divisors of n+1). At every even Brown index n>=6 the
  quartic of Section 6 has group D_4, not V_4 or C_4.
* **ERN.2.** For odd k, every prime p=3 mod 4 dividing k gives an explicit
  finite-field matrix of quadratic characters of beta and the paired
  units. Its rank is a positive multiple of the order of 2 modulo p
  up to sign. This supplies unconditional lower bounds on localized
  class-group rank from the units alone.
* **ERN.3.** The odd-order class-group hypothesis in the earlier
  exclusion theorem is actually impossible for n=6 mod 8, n>=14,
  independently of Brownness. Thus the earlier sufficient implication
  remains valid but is vacuous there. One must distinguish the Brown
  squareclass from the already-existing unit squareclasses.
* **ERN.4.** For k=p prime, p=3 mod 4, under an explicit nonvanishing
  condition on the character matrix (in particular if 2 generates
  (Z/pZ)^*/{+1,-1}), the shifted units give a full basis modulo squares,
  and beta is not a unit times a square. With the derivative gate, a
  Brown solution would force a nonprincipal square-root ideal, localized
  class-group rank at least (p-1)/2, and independence of all the specified
  degree-two prime classes above p. This is stronger than merely
  requiring even class number.
* **ERN.5.** Global nonsquareness of at least one dyadically split twist
  gamma_r for n=2 mod 8 is proved in additional explicit families.
  In the families detected through the units, the earlier odd-order
  gate is again vacuous; a stronger class-group test is needed.
* **ERN.6.** At every boundary prime p=n+1>=7, without a harmonic
  valuation hypothesis or a Brown assumption, beta has a prime-ideal
  valuation exactly one, at a uniquely determined large-degree
  Eisenstein factor. In the case v_p(N)=2 all quotient and upper-field
  local indices and discriminants are obtained in terms of one
  coefficient index. This generalizes Section 9 and makes explicit
  the square-ideal obstruction in the quotient field.
* **ERN.7.** The Artin evaluations of beta and the twists on the
  distinguished square-root ideal are exact rational Jacobi symbols.
  A negative sign detects a direct order-two factor, and the unit
  characters give a separate ideal-class test.

The local labels ERN.1--7 are not registry entries. All results are
unconditional implications under their stated arithmetic hypotheses;
no abc, GRH, or unproved Galois-group assumption is used. No new
individual Brown index or finite range is excluded, and no finiteness
theorem is asserted. In particular ERN.1 resolves the square-*element*
question, not the square-*norm* question.

## 14. Close the residual polynomial Pell case (ERN.1)

Keep n=2k, c=2k+1, H, G, beta, L, K and N as in Sections 1--2.
The following argument works whenever k is odd and has a prime
divisor p congruent to 3 modulo 4, not just when k=3 mod 4.

### 14.1. A finite-field construction

Write k=p^a h, where a>=1 and p does not divide h; h is odd.
Because p divides n, the nodes 1,...,n contain every residue class
exactly n/p times. Therefore over F_p,

$$
\bar G(X)=(X^p-X)^{2k/p}+1
          =\big((X^p-X)^{2h}+1\big)^{p^{a-1}}. \tag{14.1}
$$

The inner polynomial is squarefree: its derivative is
-2h (X^p-X)^{2h-1}, and its roots have X^p-X nonzero.
Every root of bar G thus has odd multiplicity p^{a-1}.

Choose i in F_{p^2} with i^2=-1. Since p=3 mod 4,
i does not lie in F_p and i^p=-i. For x in F_p put

$$
A_x=\frac{1+x+i}{2},\qquad b_x=A_x(1-A_x)
             =\frac{2-x^2-2ix}{4}. \tag{14.2}
$$

Here A_x^p-A_x=-i and k/p is odd. Hence bar G(A_x)=0.
As c=1 in F_p, the exact reflection identity (1.4) gives
bar H(b_x)=0. The derivative of the substitution X(1-X)
at A_x is -x-i, which is nonzero. The multiplicity of b_x
as a root of bar H is therefore exactly p^{a-1}.
For nonzero x, b_x lies outside F_p, and b_x^p=b_{-x}.
These are distinct quadratic orbits, indexed by the unordered
pairs {x,-x} of nonzero residues.

The field norm of b_x down to F_p is

$$
N_{\mathbb F_{p^2}/\mathbb F_p}(b_x)
       =\frac{x^4+4}{16}. \tag{14.3}
$$

In a finite extension of finite fields an element is square if
and only if its norm is square: raising the norm to half the
order of the smaller multiplicative group is the quadratic
character in the larger field. In (14.3) the denominator is a
square, so the character is the Legendre symbol of x^4+4.

There exists nonzero x for which this symbol is -1.
Indeed, let S be the set of all squares in F_p, including zero.
Because p=3 mod 4, the nonzero fourth powers are precisely
the nonzero squares, so x^4/4 runs through S. Also -1 is
not in S. If 1+s were square for every s in S, translation
would give S+1 contained in S and hence equal to S by their
equal cardinalities. Repeating the translation by 1 would
force S=F_p, impossible. Thus some x^4+4 is a nonsquare.
It is nonzero for every x (as -4 is nonsquare), and x=0
has square value. The required x is nonzero.

### 14.2. Why an odd-multiplicity residue factor gives a field obstruction

Let q_x(Y) be the irreducible quadratic of b_x over F_p.
By Section 14.1 its exact multiplicity in bar H is p^{a-1},
which is odd. Coprime-factor Hensel lifting isolates the
monic local block of H of degree 2p^{a-1} reducing to
q_x^{p^{a-1}}. Factor this block over Q_p. Every irreducible
factor corresponds to a completion L_v whose residue field
contains the residue field F_{p^2} of b_x (up to the two
conjugate choices). In particular its residue degree is even.

The sum of the degrees of these completions is 2p^{a-1}.
After division by two the sum is odd. Consequently at least
one completion has degree 2 times an odd integer. Since its
degree is the product of ramification and residue degrees,
its residue degree divided by two is odd. Choose one such
prime ideal, denoted P_x. A nonsquare of F_{p^2} stays a
nonsquare in this residue field, because its relative degree
over F_{p^2} is odd. The same choice of P_x will be used for
all the unit characters below.

All b_x are nonzero, and beta is a local unit at P_x.
Thus if the Legendre symbol in (14.3) is -1, beta is a
nonsquare in L_v and in L itself.

This step does not assume that H modulo p is squarefree,
that Z[beta] is p-maximal, or that the entire Hensel block
is irreducible. Odd multiplicity, together with the sum of
local degrees, supplies the requisite odd relative residue
degree. If beta were a square in L, its local square root
would be a unit, and its residue would be a square.

### 14.3. Consequences

If n=6 mod 8, then k=3 mod 4 is odd. Some prime divisor
of k is 3 mod 4, since otherwise their product, with
multiplicities, would be 1 mod 4. Sections 14.1--14.2
therefore settle exactly the residue class left open in
Section 4. By that section, the other even residue classes
were already settled. We obtain

$$
\boxed{\quad
 n=2k\ge6\ \Longrightarrow\ \beta\notin L^{\times2}
 \quad\text{and}\quad H(Y^2)\text{ is irreducible over }\mathbb Q.
 \quad} \tag{14.4}
$$

For the latter equivalence, a root sqrt(beta) generates a
field containing L, of degree 2 over L when beta is nonsquare.
The resulting degree is 2k, the degree of H(Y^2).

Section 8 now rules out (8.1) with its degree conditions at
every even n>=6. In particular (11.1) is false as an existence
statement for A,B throughout its proposed domain. This is a
complete solution to the first algebraic question of Section 11.
The earlier square-node method remains correct but is not
needed for (14.4).

At a Brown index the norm argument of Section 6 already
excludes the cyclic group C_4. By (14.4) the Klein group
V_4 is also impossible. Thus the splitting field of
Z^4-cZ^2+beta over L always has Galois group D_4 at any
hypothetical even Brown index n>=6.

None of these arguments uses that N is square, until the
last deduction about C_4. In particular nonsquareness of
beta alone does not contradict N=m^2.

## 15. The residue matrix and its rank (ERN.2--3)

In this section k is odd, k>=3, p=3 mod 4 divides k, and
P_x is chosen as in Section 14.2 for each nonzero pair
{x,-x}. Write

$$
U_j=\beta-a_j,\qquad V_r=U_{2r}U_{2r+1},\qquad
 1\le r\le (k-1)/2.
$$

Each V_r is a totally positive unit by Section 2. Let chi
be the Legendre symbol of F_p. Set, for x in F_p,

$$
h_0(x)=\chi(x^2+1),\qquad
 g(x)=h_0(x-1)h_0(x+1)=\chi(x^4+4),\qquad
 (-1)^{f(x)}=g(x),\quad f(x)\in\mathbb F_2.
 \tag{15.1}
$$

Here h_0 takes only the values +/-1 because -1 is nonsquare.
The function f is even, f(0)=0, and f is nonzero by
Section 14.1. All the symbols below can be computed by
reduction in F_{p^2}, because the chosen residue fields have
odd degree over it.

### 15.1. Exact local character formulas

For j between 1 and k, put t=2j-1 modulo p. We have

$$
b_x-a_j=(A_x-j)(1-A_x-j)
       =-(A_x-j)(A_x-(1-j)).
$$

The two factors on the right, apart from -1, are
(x-t+i)/2 and (x+t+i)/2. Taking norms and then Legendre
symbols yields

$$
\chi_{\mathbb F_{p^2}}(b_x-a_j)
       =h_0(x-t)h_0(x+t).
$$

These are nonzero units: b_x is outside F_p when x is nonzero.
For beta the formula is g(x), by (14.3). For the two indices
2r and 2r+1, multiplication gives the character

$$
g(x-4r)g(x+4r).
$$

Equivalently, in additive squareclass notation the joint
evaluation at the chosen P_x maps

$$
[\beta]\longmapsto f,\qquad
 [V_r]\longmapsto (T_{4r} f)(x)=f(x-4r)+f(x+4r).
 \tag{15.2}
$$

Both sides are understood as even binary functions of x
with value zero at x=0. Only the nonzero pairs correspond
to chosen P_x; setting their functions to zero at zero is
a useful algebraic convention, not a claim about the
degree-one prime above p. Every globally square product
of beta and the V_r maps to zero, because it is a local
unit at all these primes. Thus (15.2) is a well-defined
linear map on their subspace of L^*/L^{*2}.

### 15.2. A semisimple binary algebra

Write d_p=(p-1)/2 and

$$
o_p=\min\lbrace e\ge1:2^e\equiv 1\text{ or }-1\pmod p\rbrace.
$$

Identify even binary functions with their coefficient
polynomials in R_p=F_2[X]/(X^p-1). Define the subalgebra

$$
{\cal A} _ p=\lbrace F\in R_p:F(X^{-1})=F(X),\ F(1)=0\rbrace.
$$

It has basis T_a=X^a+X^{-a}, one for each nonzero pair
{a,-a}. Indeed inversion fixes the constant coefficient
and pairs all other coefficients; the augmentation condition
F(1)=0 sets the constant coefficient to zero. The identity
of this subalgebra is

$$
e_p=\sum_{a=1}^{p-1}X^a=\sum_{\lbrace a,-a\rbrace}T_a.
$$

To verify the identity property, write e_p=1+sum_{a=0}^{p-1}X^a.
Multiplication of the full sum by a polynomial of augmentation
zero gives zero. The convention T_0=0 will be useful.

With f now denoting its coefficient polynomial, f belongs
to A_p and is nonzero. The operators in (15.2) are exactly
multiplication by T_{4r}. Over the algebraic closure of F_2,
the polynomial X^p-1 has distinct roots, and evaluating at
its roots identifies R_p with a product of fields. The
subalgebra A_p is the product indexed by inverse pairs
of the nontrivial pth roots. Frobenius acts on these pairs
by squaring, and each orbit has length o_p. By descending
the evaluations fixed by Frobenius,

$$
{\cal A} _ p\simeq
       \prod_{j=1}^{d_p/o_p}\mathbb F_{2^{o_p}}.
 \tag{15.3}
$$

This also proves o_p divides d_p. Define

$$
R(p)=\dim_{\mathbb F_2}({\cal A} _ p f).
$$

By (15.3), this rank is exactly o_p times the number of
nonzero components of f. In particular

$$
\boxed{R(p)\ge o_p\ge\log_2(p-1),\qquad R(p)\le d_p.}
 \tag{15.4}
$$

The second inequality on the left follows because p divides
2^{o_p}-1 or 2^{o_p}+1, so 2^{o_p}>=p-1.
This is a symbolic rank statement; no matrix enumeration,
finite search or assertion about the distribution of o_p
has been made.

The first d_p values r=1,...,d_p represent every nonzero
pair after multiplication by 4 modulo p. Hence the images
of all V_r span the ideal A_p f. If k>p, then k>=3p
because k/p is odd, so the index r=p is available and
V_p has zero image (T_0 f=0).

### 15.3. Unit ratios: an exact detected rank

Let W be the subspace of L^*/L^{*2} generated by all
[V_r V_s], with r,s in their stated range.
These elements are all totally positive. Furthermore

$$
a_{2r}+a_{2r+1}=2k+8r(k-r),\qquad
 8\mid a_{2r}a_{2r+1},
$$

so every V_r is congruent to beta^2-2k beta modulo eight.
Since k is odd, the dyadic completions are unramified
(Section 4.2), and every 1+8 times a local integer is square.
Thus the V_r all have the same dyadic squareclass, and
every product V_r V_s is square at every dyadic completion.
Their common class is nonsquare: V_r/beta^2 is congruent
to 1-2k/beta modulo four, not to 1 modulo four, and it has
residue one in an unramified dyadic field.

At odd primes the V_r V_s are units and adjoining their
square roots is unramified (including the possibility of
splitting). At real places the square roots are real.
By class field theory the subspace W therefore injects into
the vector space of quadratic characters of C(L;2). More
explicitly, let S_L be the subgroup of L^*/L^{*2}
consisting of squareclasses defining everywhere-unramified
quadratic extensions, split above 2 and at real places,
including the trivial squareclass. The Hilbert class field
identifies S_L with the quadratic character group of C(L;2):
quadratic extensions correspond to the nonzero characters,
and multiplication of squareclasses corresponds to
multiplication of their characters (via the sign of
Frobenius acting on their square roots).
Thus dim S_L=r_2(L;2) and W is a subspace. This uses
[M-CFT, Theorem 0.4], not a narrow class group.

For k>p, the products V_r V_p have images T_{4r} f,
so the image of W is exactly A_p f, of dimension R(p).

For k=p, the V_r images have one basis-indexed column
for every pair. Their pair products generate the image
of the codimension-one subspace

$$
{\cal A} _ p^0=\lbrace\sum_a c_a T_a:\ \sum_a c_a=0\rbrace.
$$

The parity functional P(z)=sum c_a equals the algebra
trace Tr_{A_p/F_2}(z) (the trace of multiplication by z).
For each T_a, this trace is the sum of its evaluations at
the inverse pairs, which is the sum of zeta^a over all
nontrivial pth roots zeta, hence 1 in F_2. This proves
the equality of the functionals on a basis.

If f is a unit of A_p, multiplication by f is invertible;
the image of W has dimension d_p-1. If f is not a unit,
the kernel of multiplication by f contains at least
one entire factor field in (15.3). The field trace on
any F_{2^{o_p}} is surjective: the trace polynomial
sum_{i=0}^{o_p-1} Z^{2^i} is nonzero and has degree less
than 2^{o_p}, so it cannot vanish on the whole field.
Thus this kernel contains an element of parity one,
and the even-parity subspace maps onto A_p f. In this
case the detected dimension is R(p). We have proved

$$
\boxed{
 \dim(\operatorname{image} W)=
 \begin{cases}
 R(p),&k>p,\\
 R(p),&k=p,\ R(p)<d_p,\\
 d_p-1,&k=p,\ R(p)=d_p .
 \end{cases}}
 \tag{15.5}
$$

These are exact ranks of the **specified residue map**,
not assertions that W itself has precisely these dimensions
in all cases.

If n=6 mod 8 and (beta) is an ideal square, then [beta]
belongs to S_L as well: Section 14 proves it is globally
nonsquare, Section 4 proves its dyadic splitting, and
positivity and even ideal valuations ensure all other
places are unramified. The image of W+< [beta] > is the
whole A_p f. Indeed f=e_p f; when k=p and f is a unit,
e_p has odd parity d_p, so it lies outside A_p^0.
Consequently

$$
\boxed{n=6\bmod8,\ (\beta)=J^2
       \quad\Longrightarrow\quad r_2(L;2)\ge R(p)
       \quad(p=3\bmod4,\ p\mid k).} \tag{15.6}
$$

In particular (15.6) applies to a Brown index with the
derivative coprimality condition of Section 7. For k>p
or R(p)<d_p this lower bound is already forced by the
units without any Brown assumption. Only the indicated
additional information at k=p, f invertible, distinguishes
beta from those units through this one prime.

### 15.4. A limitation of the original class-group criterion

For n=6 mod 8, n>=14, we have k>=7 and a prime p=3 mod 4
dividing k. If k>p, (15.5) gives dim W>=o_p>=1.
If k=p, then p>=7 and o_p>=2, since 2=+/-1 mod p is
impossible. The rank of the unit-ratio image is at least
o_p-1>=1. Thus in every case

$$
\boxed{n\ge14,\ n=6\bmod8
       \ \Longrightarrow\ r_2(L;2)\ge1,
       \quad\text{independently of }N\text{ being square}.}
 \tag{15.7}
$$

This is an unconditional theorem about the actual
quotient field, not a heuristic class-number estimate.
It makes the r_2(L;2)=0 premise of (1.6) impossible
throughout its original range. The older implication
is logically valid but vacuous. Simply replacing its
square-node hypothesis by (14.4) would not give a
useful new exclusion unless one also replaces the
class-group premise. The unit characters themselves
cause the obstruction.

## 16. Prime half-degree: full unit basis and a sharper test (ERN.4)

Suppose k=p is prime with p=3 mod 4, and suppose
R(p)=d_p, equivalently f is a unit in A_p. A simple
sufficient condition is

$$
o_p=d_p. \tag{16.1}
$$

Indeed (15.3) is then a single field, in which the
nonzero f is invertible. In general the condition
R(p)=d_p is also equivalent to gcd(f(X),Phi_p(X))=1
over F_2, where Phi_p=1+X+...+X^{p-1}. The polynomial
f is defined by (15.1) and is not an experimental
input. No claim is made about the distribution or
infinitude of primes satisfying (16.1).

### 16.1. All shifted units modulo squares

Under this condition the d_p classes [V_r] are
linearly independent in L^*/L^{*2}: their images
T_{4r} f are a basis of A_p. Consider the following
p units:

$$
-1,\quad U_{2r}\ (1\le r\le d_p),\quad
             V_r\ (1\le r\le d_p). \tag{16.2}
$$

The signatures of the U_{2r} in the ordered real
embeddings beta_i are negative at i<=2r and
positive thereafter, by (2.2). They are independent
over F_2 (successive differences give disjoint
two-coordinate blocks). The signature of -1 is
independent of them, because its last coordinate
is negative whereas theirs are positive.
Every V_r is totally positive. A square relation
among (16.2) must therefore have zero coefficients
on -1 and the U_{2r}; the finite-field independence
then forces all V_r coefficients to vanish.

Dirichlet's unit theorem gives dimension p of
O_L^*/O_L^{*2}, since L is totally real of degree p,
rank p-1, with torsion {+1,-1}. A unit that is square
in the field has a unit square root in the maximal
order, since the root and its inverse are integral.
Thus (16.2) is a basis of the full maximal-order
unit squareclass group, not merely of the power
order. In particular the totally positive unit
classes are exactly the span of the V_r.

Their common dyadic class was proved nonsquare
in Section 15.3. Hence the unit part of S_L is
exactly the span of the even products of the V_r,
namely W. Its dimension is d_p-1. This identifies
the full unit contribution, without bounding an
order index or assuming that the displayed units
are a fundamental system of units over Z.

### 16.2. The square-root ideal is nonprincipal

For k=p=3 mod 4, n=6 mod 8 and beta is square at
all dyadic places. Its residue image is f=e_p f;
the image of W is the image of the parity-even
subspace under multiplication by f. Since d_p
is odd and f is invertible, f does not belong
to that hyperplane. If beta=epsilon t^2 in L
with epsilon a maximal-order unit, then epsilon
is totally positive and dyadically square.
It would belong to W, contradicting the
residue images. Therefore

$$
\boxed{\ \beta\notin O_L^\times L^{\times2}
       \quad\text{when }k=p=3\bmod4,\ R(p)=d_p.\ }
 \tag{16.3}
$$

This does not require a Brown assumption. If
(beta)=J^2, then [J] has exact order two in the
ordinary ideal class group: it is 2-torsion, and
if J were principal beta would be a unit times
a square, contrary to (16.3).

If N is square and gcd(N,D_n)=1, the ideal-square
condition follows from Section 7. In this case
S_L contains W and the independent class [beta],
so

$$
r_2(L;2)\ge d_p. \tag{16.4}
$$

The earlier unconditional unit contribution is
exactly d_p-1, and no other unramified squareclasses
have been classified. Thus the correct replacement
for the old odd-order test is, in this prime-half family,

$$
\boxed{\gcd(N,D_n)=1,\ r_2(L;2)=d_p-1
              \ \Longrightarrow\ N\text{ nonsquare}.} \tag{16.5}
$$

No field in this family has been shown here to
satisfy both hypotheses of (16.5). In particular
the theorem is an exact implication, not an
assertion that the minimal rank occurs.

If a Brown index satisfies the derivative gate,
then c=n+1 cannot be prime (Section 7); all
prime divisors of beta lie over rational primes
greater than n, hence do not divide c. At every
such place K/L splits and alpha carries the full
beta valuation at one of the two reflected
primes, by Section 3. Thus (alpha)=I^2 and the
ideal norm N_{K/L}(I)=J, by uniqueness of square
roots of integral ideals. In the case (16.3),
nonprincipality of J also implies nonprincipality
of I, with [I] and its norm both of exact order
two in their ordinary class groups.

### 16.3. A test on specified prime classes, not just total rank

For k=p, (14.1) is squarefree because a=1 and h=1.
The p roots b_x, x in F_p, are distinct and exhaust
bar H. There is one linear root b_0=1/2 and d_p
quadratic irreducible factors from the nonzero
pairs. In particular all chosen P_x are the
unique degree-two primes for these factors, p
is unramified, and the residue character maps
are unambiguous. This follows directly by
coprime Hensel lifting (each degree-two block
has residue degree two) and does not require
a factorization in a nonmaximal order.

Consider the vector space C(L;2)/2C(L;2).
The classes of those d_p degree-two primes
span a subspace of dimension at least d_p-1
by the unit-character matrix in Section 15.3.
If N is square and the derivative gate holds,
the beta-character together with those unit
characters supplies the full dual matrix.
Therefore

$$
\boxed{\text{Under the hypotheses of (16.3) and the
 derivative gate, a Brown index requires all }d_p
 \text{ specified prime classes to be independent in }
 C(L;2)/2C(L;2).} \tag{16.6}
$$

In particular any nonempty product of distinct
P_x having square class in C(L;2) excludes
Brownness. This is stronger than (16.4), which
only constrains the rank of the full group.

There is a single possible nonzero relation
consistent with all the explicit unit-character
tests. It can be specified exactly. In A_p let

$$
\ell(z)=\operatorname{Tr} _ {A_p/\mathbb F_2}(z f^{-1}).
$$

Its value on every T_{4r} f is one, and its
value on f is the trace of e_p, equal to
d_p mod 2 = 1. Its kernel is the residue
image of W, a hyperplane. Since T_x is the
coordinate vector for the nonzero pair {x,-x},
the ideal

$$
{\mathfrak B}=\prod_{\lbrace x,-x\rbrace}\mathfrak P_x^{\ell(T_x)}
 \tag{16.7}
$$

annihilates all unit characters in W and
has beta-character -1 whenever that
character is unramified. The functional ell
is nonzero, so the subset in (16.7) is nonempty.
Any binary relation among the specified
prime classes must have its coefficient
vector in this one-dimensional annihilator.
It follows that the following targeted test
is equivalent to failure of their independence:

$$
[\mathfrak B]\in 2C(L;2).
$$

Together with the derivative gate, this
condition suffices to exclude N square. This
uses only specified prime classes, not an
assumption that the entire class number is
small. No reason is known here that the
displayed class must be square. In the
composite k>p case the chosen local matrix
cannot make this separation: f is already
in the image of W. That is a limitation of
these local characters, not a proof that
beta belongs to W globally.

## 17. Further dyadically split twists for n=2 modulo 8 (ERN.5)

Let n=2k>=10 be 2 mod 8. Then k=1 mod 4 and
d_0=(k-1)/2 is even. The elements gamma_r=beta V_r
are totally positive, have norm N, and are square
at every dyadic place by Section 4.4. The identity
prod_{j=1}^k U_j=1 (since k is odd) gives

$$
\prod_{r=1}^{d_0}\gamma_r
      =\beta^{d_0}/U_1. \tag{17.1}
$$

Thus nonsquareness of U_1 implies nonsquareness of
at least one gamma_r. Also U_1=beta-a_1=beta-n is
itself totally positive by the root positions; it
is a unit. At all dyadic places it is square,
since (17.1) expresses its squareclass as the
product of the dyadically square gamma_r.

Here are three global obstructions, proved without
assuming Brownness.

**(i) A prime p=3 mod 4 divides k.** In this case
k/p=3 mod 4, so k>=3p and r=p is in range.
The character formula (15.2) maps gamma_p to
f+T_0 f=f, nonzero. Thus gamma_p is nonsquare.
At the same chosen place U_1 has the same residue
as beta, since p divides n; U_1 too is nonsquare.

**(ii) n>=160 and n-1 has a prime divisor 1 mod 4.**
Use the shifted quotient polynomial H(Y+n).
Its nodes are 0 and

$$
b_j=a_j-a_1=(j-1)(n-j),\quad 2\le j\le k.
$$

As in Section 5.1 applied to the odd integer
n-1, at least one nonzero b_j is an integer
square. All conjugates of U_1 are beta_i-n>0,
and if U_1 were square its integral square
root would have a monic minimal polynomial
V of degree k, with
H(Z^2+n)=(-1)^k V(Z)V(-Z).
At b_j=t^2>0, the integer evaluations V(t)
and V(-t) have absolute value one.

The argument in (5.4)--(5.6) applies unchanged
to the distances of the shifted roots:
the differences b_j-(beta_i-n) equal
a_j-beta_i. Each shifted root and b_j lies
between zero and c^2/4, and the jth factor
in the opposite-sign evaluation exceeds
t>=sqrt(n-2). Consequently

$$
|V(-\epsilon_jt)|>
 \frac{\sqrt{n-2}}4
       \left(\frac{(k-1)^2}{36c}\right)^{k-1}>1
 \qquad(k\ge80).
$$

The last inequality follows from the same
factorial lower bound and base comparison
as in Section 5; sqrt(n-2)/4>1. This is a
contradiction. Hence U_1 is nonsquare and
(17.1) applies.

**(iii) n=10 mod 48.** Write k=24s+5. Modulo
3, c=2 and the nodes a_j equal 1 exactly
when j=1 mod 3, and are zero otherwise.
Set B=(k+1)/3=8s+2 and A=k-B. Then

$$
\bar H(Y)=Y^A(Y-1)^B-1.
$$

In F_9 choose i^2=-1. We have
(i-1)^2=i, i^4=1, A=3 mod 4 and B=2 mod 8.
Hence i^A(i-1)^B=(-i)i=1, so i is a root.
It is simple: at such a root the derivative
is [ki-A]/[i(i-1)], and k=2 mod 3 makes
the numerator nonzero (i is not rational).
The quadratic factor therefore lifts to
a degree-two unramified local completion,
whose residue field is F_9. At this place
U_1 reduces to i-1, because n=1 mod 3.
The element i-1 has order eight (its square
has order four), so it is not a square
in F_9. Thus U_1 is nonsquare.

For each of (i)--(iii), U_1 is a globally
nonsquare positive dyadically split unit.
It defines an everywhere-unramified quadratic
extension with splitting at the dyadic primes.
Consequently r_2(L;2)>=1 unconditionally
in these families. This clarifies that using
these proofs with the original r_2=0
criterion gives a vacuous implication, not
a new index exclusion. The right question
is whether the twists supply a class beyond
the unit part of S_L when their common ideal
is square. This has not been shown uniformly.

Section 18 below supplies another case of
nonsquare gamma_r, when n+1 is prime; there
the derivative gate fails. The results do
not settle every n=2 mod 8 (in particular
the residual family with all prime divisors
of k congruent to 1 mod 4, n-1 with no prime
divisor 1 mod 4, n not 10 mod 48, and
composite n+1 remains untreated by these
twist tests).

## 18. The boundary prime without the harmonic hypothesis (ERN.6)

Let p=n+1=2k+1>=7 be prime. We sharpen Section 9
by removing the hypothesis on v_p of the harmonic
sum in the basic square-ideal obstruction.
This is a quotient-field refinement of [R1,
field-squares, Section 10, equation (20)].
The coefficient argument there for G is
recalled for completeness; it is not a new
claim about G.

### 18.1. At least one low coefficient has valuation one

Write P(X)=prod_{j=1}^{p-1}(X-j), G=P+1, and
T(X)=X P(X). Modulo p, T=X^p-X, so

$$
C(X)=\frac{T'(X)+1}{p}=\frac{(XG(X))'}p
$$

is an integral monic polynomial of degree 2k.
If every coefficient of G below degree k were
divisible by p^2, then X^k would divide bar C.
The identity

$$
T(X+1)-T(X)=pP(X+1)
$$

follows by factoring their common consecutive
product. Differentiate and reduce modulo p
to obtain C(Y)-C(Y-1)=-Y^{p-2} in F_p.
Writing bar C=Y^k V(Y), reduction modulo
(Y-1)^k gives V=-Y^{k-1} modulo that power;
Y is a unit in the quotient ring. By degree
and monicity, V=(Y-1)^k-Y^{k-1}.
Hence the coefficient of Y^{2k-2} in bar C
would be binom(k,2)=3/8 modulo p. Directly
from the coefficient of X^{p-2} in T, the
same coefficient is

$$
\frac{p-2}{p}\sum_{1\le i<j<p}ij
 =\frac{(p-1)(p-2)^2(3p-1)}{24}
 \equiv\frac16\pmod p.
$$

The symmetric sum formula follows by
subtracting the sum of squares from the
square of the sum and dividing by two.
The difference 5/24 is nonzero at every
p>=7. This contradiction proves the
claimed low-coefficient assertion for G.

Write H(Y)=sum_{j=0}^k h_j Y^j. Modulo p,
H(Y)=Y^k as proved in (9.3). Since
G(X)=(-1)^k H(X(p-X)), if all h_j with
2j<k were divisible by p^2, every coefficient
of G below degree k would be divisible
by p^2: for 2j>=k, j<k the coefficient h_j
is divisible by p, and a monomial of
degree l<k in (pX-X^2)^j has a coefficient
divisible by p^{2j-l}, at least one extra
power. The leading j=k term has no degree
below k. Therefore some h_j with j<k/2
has v_p(h_j)=1.

### 18.2. The large factor in L

Normalize rational p-adic valuation by v_p(p)=1.
All roots of H have positive valuation because
bar H=Y^k. If all roots had valuation at least
2/k, then every coefficient of degree j<k/2
would have valuation greater than one by
the elementary symmetric sums. Section 18.1
rules this out. Thus a root has valuation
t/e with 0<t/e<2/k, where t is its normalized
integral prime valuation and e the ramification
index of its completion in L. Because e<=k,
we must have t=1 and e>k/2. The residue
degree is one because ef<=k. In particular

$$
\boxed{v_{\mathfrak p}(\beta)=1,\quad
       e_{\mathfrak p}>k/2,\quad f_{\mathfrak p}=1.}
 \tag{18.1}
$$

The corresponding irreducible local factor
Q has degree e, reduces to Y^e, and constant
term of valuation one, hence is Eisenstein.
It is unique with a root of valuation <2/k:
any other such factor would have degree
>k/2, which is impossible. All the other
roots have valuation at least 2/k>1/e.

Define j_0 to be the least index j with
h_j not divisible by p^2, starting with
j=0. It exists with j_0<k/2 by Section
18.1. The product of the e distinguished
roots is the unique least-valuation term
in the coefficient of degree k-e, up to
sign, and has valuation one. All terms
in lower degrees contain more than e
roots of positive valuation, hence have
valuation greater than one. Thus

$$
e=k-j_0,\qquad 0\le j_0<k/2. \tag{18.2}
$$

In K/L at this distinguished place,
d=p^2-4beta has normalized valuation
one (v(beta)=1 and v(p)=e).
It gives a ramified quadratic factor
over that completion of L, and alpha
has normalized valuation one upstairs.

This proves, for every prime n+1>=7,
that neither (beta) nor (alpha) is an
ideal square, independently of the
harmonic valuations and Brownness. In
particular beta and every unit multiple
of beta, including gamma_r where defined,
are nonsquare elements. The restriction
in Section 9 that a prime boundary with
V_4 would need a higher harmonic
valuation is superseded: V_4 is impossible
at every such boundary (indeed ERN.1
eliminates it at every even Brown index).

If N is square, its p-valuation is even.
The distinguished factor contributes one
to this valuation, so the remaining
prime factors of (beta) over p must
contribute an odd total, and at least
one has odd exponent and odd residue
degree. The square-norm condition is
thus compatible with at least two odd
ideal valuations, but never a square
ideal at this boundary. The derivative
gate cannot be omitted there.

### 18.3. Exact invariants when v_p(N)=2

Assume v_p(N)=2, without requiring that N
be globally square. Then 1<=j_0<k/2.
Factor H=Q R over Z_p, where Q is the
distinguished factor of degree e=k-j_0.
The remaining factor R reduces to Y^{j_0}
and has constant term of valuation one,
since Q(0) has valuation one. Thus R is
Eisenstein of degree j_0 (including the
degree-one case). Both factors are
totally ramified and tame, their degrees
being less than p. The two normalized
valuations of beta are both one.

In each factor of degree u=e or j_0,
d=p^2-4beta has valuation one, and the
upper quadratic field is totally
ramified of degree two, with alpha a
uniformizer. Thus K tensor Q_p has
two factors of degrees 2e and 2j_0,
both totally ramified and tame.

For a tame totally ramified field of
degree u its field discriminant exponent
is u-1. Eisenstein generators give the
maximal local orders. These are exactly
the classical inputs cited in Section 9.
The cross resultant of Q and R has
valuation j_0: every root of Q has
valuation 1/e and every root of R has
valuation 1/j_0>1/e, hence each of
their e*j_0 differences has valuation
1/e. Consequently

$$
\begin{aligned}
 v_p(\operatorname{Disc}L)&=k-2,\\
 v_p(\operatorname{disc}H)&=k-2+2j_0,\\
 v_p[O_L:\mathbb Z[\beta]]&=j_0.
 \end{aligned} \tag{18.3}
$$

Also T_k=4^k H(p^2/4) has valuation two:
its constant term has that valuation,
and all nonconstant nonleading terms
have valuation at least three while
the leading term has valuation 2k>=6.
Using (1.5) and the two upper field
degrees, we obtain

$$
\begin{aligned}
 v_p(\operatorname{Disc}K)&=n-2,\\
 v_p(\operatorname{disc}G)&=n-2+4j_0,\\
 v_p[O_K:\mathbb Z[\alpha]]&=2j_0 .
 \end{aligned} \tag{18.4}
$$

The norm of the relative discriminant
of K/L has p-valuation two, one from
each degree-one residue field and its
tame quadratic ramification. When the
harmonic hypothesis of Section 9 gives
v_p(H'(0))=1, j_0=1 and (18.3)--(18.4)
recover its a=1 column. The new formula
retains the arbitrary first low
coefficient and no harmonic hypothesis.
When v_p(N)>2, the smaller factor
need not be Eisenstein; no analogous
complete two-factor classification is
asserted without further assumptions.

## 19. Artin evaluation at the square-root ideal (ERN.7)

Let k be odd and suppose N=m^2 and gcd(N,D_n)=1.
Section 7 gives (beta)=J^2. In fact J has norm
m, and for each rational prime q dividing m
there is exactly one prime Q over q dividing
beta, with local field Q_q and exponent
v_q(beta)=2v_q(m). The condition q>n follows
from gcd(n!,N)=1.

Put

$$
A_r=a_{2r}a_{2r+1}
 =2r(2r+1)\thinspace2(k-r)(2(k-r)+1),\qquad
 \chi(z)=\left(\frac{z}{m}\right),
 \tag{19.1}
$$

the ordinary Jacobi symbol on integers prime to m.
We use the quadratic character theta_u of C(L;2)
attached to any class u in S_L, as in Section 15.3.
All A_r and D_n are coprime to m by the
factorial support and derivative gate.

For the unit ratios V_r V_s, the local residue
at Q is A_r A_s, since beta reduces to zero.
At q the Frobenius sign on the square root is
the Legendre symbol of the unit, even if the
extension splits. Multiply these signs with
exponents v_q(m) in J to obtain

$$
\boxed{\theta_{V_r V_s}([J])=\chi(A_r A_s).}
 \tag{19.2}
$$

For beta itself one must divide away its
even valuation before applying this rule.
In the local component write beta=b in Q_q.
As k is odd, H(0)=-m^2 and H'(0)=D_n>0.
Expansion at zero gives
b(D_n+bQ_0(b))=m^2 for an integral polynomial
Q_0. Hence the unit b/m^2 reduces to 1/D_n
modulo q. This is the correct leading unit,
not the zero residue of beta. If n=6 mod 8,
beta belongs to S_L by Section 15, so

$$
\boxed{\theta_\beta([J])=\chi(D_n)\qquad(n=6\bmod8).}
 \tag{19.3}
$$

If n=2 mod 8, the same argument with beta V_r
and the unit residue A_r yields

$$
\boxed{\theta_{\gamma_r}([J])=\chi(D_n A_r)
                  \qquad(n=2\bmod8).} \tag{19.4}
$$

Here every gamma_r belongs to S_L under the
ideal-square hypothesis by its proved local
and real properties, even if its global
class happens to be trivial.

Any negative sign among the applicable
formulas (19.2)--(19.4) detects [J] as
a nonzero class of order two in C(L;2)
that is not a square in that finite group.
Indeed J^2=(beta), and a homomorphism
to {+1,-1} takes value +1 on squares.
If the value on [J] is -1, the group
splits as the product of <[J]> with the
kernel of that homomorphism. This proves
a direct order-two factor in the localized
class group, and also in the ordinary
class group by pullback. No such claim
follows merely from [J] having order
two in the ordinary group, as in (16.3):
its image in C may vanish.

For n=2 mod 8, (k-1)/2 is even and

$$
\prod_r A_r=\prod_{j=2}^k a_j=(n-1)! .
$$

Since n!=m^2-1 is -1 modulo m, multiplying
(19.4) over r gives

$$
\prod_r\theta_{\gamma_r}([J])
       =\chi((n-1)!)=\chi(-n).
$$

Thus if chi(-n)=-1, one of the twist
characters is negative and detects
the direct factor. Equivalently, a
square class [J] in C would require
chi(-n)=1. This is a necessary test
on the actual Brown root, not a
proved uniform sign. For n=6 mod 8,
[J] square in C would require
chi(D_n)=1 and all the chi(A_r)
equal (by (19.2)--(19.3)). No assertion
that either set of equalities forces
a contradiction at all indices is
made. If all displayed signs are
positive, additional class-group
characters may still detect J.

The general Artin/Jacobi evaluation
method is already present for the
degree-n field in [R1, Section 5].
The new deductions here use the
reflection quotient, its paired
units, the leading unit D_n at the
square-norm primes, and the actual
dyadic splitting of beta or the
twists. This is not a new claim
about the full-field character
template classification.

## 20. Audit, first remaining gap, and next lemma

### 20.1. What has changed since Section 11

The original polynomial Pell target is solved by
(14.4). The earlier sufficient class-group
criterion using odd order is shown vacuous in
the n=6 mod 8 range (15.7), not promoted as a
new exclusion. The unit matrix explains why:
there are already nontrivial unramified
extensions independently of Brownness.

In the explicit prime-half family of Section
16, the relevant distinction is now exact:
the maximal-order unit contribution to the
dyadically split unramified squareclass
space has dimension d_p-1, while a Brown
index satisfying the derivative gate forces
another class independent of all units,
the full rank d_p on the specified degree-two
primes, and a nonprincipal square-root
ideal. This gives real additional restrictions,
not just the existence of a class already
forced by the units. The test (16.6)--(16.7)
isolates an actual ideal relation whose
failure or success matters, but no uniform
theorem proving it is a relation has been
established.

The derivative coprimality gate itself is
not settled in general, and the strengthened
boundary theorem proves that a Brown index
with prime n+1 must genuinely be outside
the square-ideal case. Nothing here excludes
all derivative-exceptional cases.

### 20.2. Same-author proof challenges

* In (14.1) k/p is odd and the multiplicity
  of each residue root is a power of the
  odd prime p, hence odd. The derivative
  of the reflection substitution is nonzero
  at A_x. A residue degree divisible by two
  is not by itself sufficient: the sum
  of the Hensel-block degrees supplies an
  odd quotient by two for a chosen factor.
  The squareclass obstruction survives
  only because the residue extension
  over F_{p^2} then has odd degree.
* The translation proof for a nonsquare
  x^4+4 uses p=3 mod 4 essentially:
  fourth powers exhaust the squares and
  -1 is nonsquare. It does not infer an
  arbitrary character distribution.
* All evaluations in the matrix use the
  same P_x for every unit and beta.
  The degree-one root x=0 is excluded
  from the local matrix; the assigned
  zero coefficient there is only an
  algebraic convention. At k=p the
  reduction is squarefree and the chosen
  degree-two primes exhaust that part of
  the factorization; for general k no
  maximality of the power order is assumed.
* The subalgebra A_p has its own identity
  e_p, not the identity 1 of the full
  group algebra. Its trace functional is
  the coefficient parity on the paired
  basis. The distinction between a unit
  f and a zero divisor is needed in the
  rank of the even-parity image. Rank
  R(p) is the rank of the detected local
  image, not automatically the dimension
  of the global unit squareclass space.
* The rank lower bounds from the unit
  ratios hold without Brownness. Treating
  them as independent new Brown obstructions
  would overstate the result. Full unit
  basis in Section 16 uses real signatures
  and the finite-field independence
  under R(p)=d_p; no general basis or
  full unit index is assumed.
* Positive unit classes square at two
  are exactly even products in Section
  16, because the common dyadic class
  is nonsquare. For beta to be a unit
  times square, its unit would have both
  positivity and dyadic splitting; it
  cannot merely be any positive unit.
* Nonprincipality of J in the ordinary
  class group does not force its image
  in C nonzero; the Artin signs or the
  explicit prime-class test give different
  information. The direct-factor result
  uses a negative character, not just
  2-torsion.
* For the shifted square-node proof the
  node zero is not used; there must be a
  nonzero square node. The shifted roots
  remain positive because beta_1>a_1.
  The n>=160 estimate uses sqrt(n-2)
  rather than the earlier sqrt(n).
* At the boundary, the valuation-one
  coefficient of H follows from the
  low coefficient of G and the p powers
  in the composition. The distinguished
  factor gives a genuine odd valuation,
  not just an odd p-adic order index.
  The two-factor formulas require
  v_p(N)=2, not merely an even valuation.
* In (19.3) and (19.4) the leading unit
  is beta/m^2, not the zero residue of
  beta. The derivative coprimality gate
  identifies the unique degree-one prime
  above every q dividing m. The product
  of Artin symbols uses the full ideal
  exponents v_q(m), exactly as the Jacobi
  denominator m requires.

The new statements are written proof candidates,
pending independent mathematical review. No
new independent AI referee, human referee,
formal verification or computational check
is claimed in this continuation.

### 20.3. Precise next targets (unproved)

A substantive next lemma within this reservation
is the following targeted implication for
k=p=3 mod 4 with R(p)=d_p:

> If gcd(N,D_n)=1, the class of the specific
> ideal B in (16.7) is a square in C(L;2).

A proof would exclude Brownness in this family
by (16.6). This is a sufficient target, not a
claimed fact or a conjecture known to hold.
It is narrower than controlling the entire
class number. Equivalently a uniform proof
of r_2(L;2)=d_p-1 would suffice, but no such
upper bound is known here. A more general
target is to distinguish [beta] (for n=6
mod 8) or one [gamma_r] (for n=2 mod 8) from
the entire unit part of S_L when its ideal
is square. The composite-k residue map at a
single p dividing k cannot alone distinguish
beta from the explicit unit ratios; Section
15.3 proves that its image already lies in
their image. New information at other places
or on ideal classes is needed.

The derivative-exceptional cases require
a separate analysis of the odd valuations
over rational primes q dividing gcd(N,D_n);
the boundary theorem shows why ignoring
them is not legitimate. Even proving the
above targeted lemma would leave many even
indices and all odd indices unresolved.
The Brocard--Ramanujan conjecture remains
open.

### 20.4. References and provenance

The classical background already cited in
Sections 9 and 12 remains sufficient for
Hensel lifting, local degree/valuation
identities and tame discriminants. In this
continuation the following source passages
were reopened and visually checked:

* J. S. Milne, *Algebraic Number Theory*,
  version 3.08 (19 July 2020),
  [author PDF](https://www.jmilne.org/math/CourseNotes/ANT.pdf),
  Chapter 5, Theorem 5.1, printed p.85:
  Dirichlet's unit rank theorem and torsion
  as the roots of unity. The application to
  the totally real degree-p maximal order
  is in Section 16. No assertion about a
  fundamental system over Z is imported.
* J. S. Milne, *Class Field Theory*, version
  4.03 (6 August 2020),
  [author PDF](https://www.jmilne.org/math/CourseNotes/CFT.pdf),
  Introduction, Theorem 0.4, printed p.4:
  the ordinary class group and everywhere
  unramified abelian extensions, including
  splitting at real places, and residue
  degrees from prime classes. Sections
  15--16 and 19 take the additional quotient
  by classes above 2 because all the relevant
  extensions split at those primes.

The finite-field construction, group-algebra
rank proof and trace functional, unit signatures,
and quotient-field ideal calculations are
proved above. The boundary coefficient
argument from [R1, field-squares, Section 10,
equation (20)] is explicitly rederived;
only its descent and sharpened quotient
invariants are new claims here. No literature
priority is asserted for the classical methods.

No shared claims database, index, other
manuscript or branch has been edited.
Only the existing reserved manuscript is
continued. The remote tip, changed path,
required commit trailers and branch
reservation list are verified at handoff.


---

## 21. Final continuation: simultaneous residue maps, all dyadic classes,
## and the exact local square-ideal problem

**13 December 2026; GPT-6.2, commit identifier gpt-6.2-sol-web.
AI mathematical deductions pending independent review.** This is
the final research handoff for the reserved even-reflection direction.
The earlier author and review provenance is retained. These final
sections have received a same-author written proof audit, not a new
independent AI or human referee review. No formal verification,
Lean, research code, experiment, enumeration, or counterexample
search was used.

The live start-of-turn and pre-write checks confirmed main at
5cd33a380926705e083a3addbebe7515b05ac389 and this branch at
fb7cfb6985dd6c091fdfebf01cf087460568ebdd. Every competing branch
tip was unchanged from the preceding handoff. The open PR and
issue lists were empty. The requested repository AGENTS.md,
README.md, ai/DIGEST.md and ai/P.md were reread, as were the
relevant parts of the field-squares and field-supplement notes.
The existing full-degree order interpolation argument is
explicitly credited in Section 24. The odd-Kummer branch
retains its odd-index scope; neither that branch's natural
permutation-group assumptions nor its Kummer module are used.
The present work stays in the degree-k reflection quotient
and its degree-two relative extension. No competing reservation
was found. The two external workspace instruction files remain
unavailable as disclosed in Section 0. Only this manuscript
is edited; no new branch is created.

All the conclusions below are unconditional implications,
with explicit arithmetic premises where needed. Ordinary abc,
the announcement hypotheses, GRH, and unproved statements
about Galois groups are not used. No new individual Brown
index or finite interval is excluded, and no unconditional
finiteness or classification theorem is claimed.

### 21.1. Principal new results

* **ERN.8 (simultaneous residue characters).** For composite odd k,
  the local images at all primes p=3 mod 4 dividing k have joint
  rank exactly the sum of the individual ranks R(p), even for
  the even products of the explicit paired units. This gives
  an additive lower bound on the localized class-group rank
  without Brownness. It also proves that the joint specified
  residue tests cannot separate beta from the unit ratios at
  composite k. This is a limitation of these particular tests,
  not a global squareclass relation.
* **ERN.9 (all dyadic classes).** For every even n>=6 there is
  an explicit totally positive element eta, a unit multiple
  of beta, of norm N=n!+1, square at every dyadic completion.
  For n divisible by four, the positive paired units' local
  squareclasses are governed by one trace functional; the
  positive unit U_1 supplies a second, independent ramified
  obstruction. This complements the odd-k dyadic formulas.
* **ERN.10 (quotient order interpolation).** The quadratic spacing
  of the reflection nodes gives an explicit lower bound B_k
  on the order index necessary for any square relation among
  the shifted units and beta. For every order T of index <B_k
  over Z[beta], the shifted units form a full basis of T-unit
  squareclasses and beta is not a T-unit times the square of
  an element of T. The result applies to the quotient power
  order at k>=1024 and to the canonical ideal's multiplier
  order at any Brown index with k>=131072. These thresholds
  are conservative symbolic bounds, not search cutoffs.
* **ERN.11 (class-group refinement).** The exact dimension
  w(k) of dyadically split totally positive unit classes
  under the index hypothesis is given for all even n. A
  square ideal (beta)=J^2 forces an extra class, independent
  of the units, when the maximal-order index is <B_k.
  Without such a bound, the loss of unit classes is retained
  explicitly. There is also an unconditional nonprincipality
  statement in the small multiplier order, independent of
  the maximal-order index.
* **ERN.12 (Newton-polygon square-ideal tests).** At every
  exterior prime q dividing N, even numerators of all
  reduced negative slopes suffice for even ideal valuations.
  An odd numerator requires every factor of its associated
  residual polynomial to occur to even multiplicity if
  the ideal is square. For v_q(N)=2, the local possibilities
  are classified up to one explicitly described double-root
  residual case. In that case the square-ideal condition
  is equivalent to an exact tame field-discriminant exponent.
  This replaces the unnecessarily restrictive simple-root
  gate by more general local criteria.
* **ERN.13 (extended Artin evaluation).** Unit-character
  evaluations on J are exact Jacobi symbols even without
  the derivative condition whenever (beta)=J^2. The
  character of eta is given by explicit signs in all
  four even residue classes under the derivative gate.
  At q with v_q(N)=2, an odd-degree one-slope local block
  satisfying the square-ideal test admits a replacement
  of the derivative in the leading-unit Artin sign.

These local labels ERN.8--13 are not shared registry
entries. The rest of this manuscript gives proofs and
the precise remaining limitations.

## 22. Combine all half-degree prime tests (ERN.8)

Throughout this section k is odd, and

$$
{\cal P} _ k=\lbrace p:p\mid k,\ p\equiv3\pmod4\rbrace.
$$

For each p in this set use the chosen primes P_x, the
binary function f_p, and the semisimple paired algebra A_p
of Sections 14--15. We distinguish the binary function
f_p from a residue degree in local number fields.

Set d_k=(k-1)/2 and V_r=U_{2r}U_{2r+1} for
1<=r<=d_k. Section 15 proves that every V_r V_s
is totally positive and square at every dyadic completion,
and that the resulting quadratic extensions are unramified
at every odd prime. Let W be the span of these unit-ratio
classes in L^*/L^{*2}.

Define the joint residue evaluation map

$$
E: W+\langle[\beta]\rangle
        \longrightarrow \bigoplus_{p\in{\cal P} _ k}{\cal A} _ p
$$

by the same local characters as (15.2) in every component.
These are well-defined on the indicated squareclasses:
beta and the U_j are units at each selected place, and
we use one fixed selected prime for all evaluations at
each pair x,-x. Write R(p)=dim(A_p f_p) as in (15.4).

### 22.1. A single paired algebra for composite k

For any odd k define

$$
{\cal A} _ k=\lbrace F\in\mathbb F_2[X]/(X^k-1):
                 F(X^{-1})=F(X),\ F(1)=0\rbrace.
$$

Its basis consists of T_a=X^a+X^{-a} for the d_k
nonzero inverse pairs modulo k. The element
e_k=sum_{a=1}^{k-1}X^a is the identity on this
subalgebra. As before, reduction modulo X^k-1 and
evaluation at all kth roots in the algebraic closure
of F_2 identify A_k with the product of finite fields
obtained by grouping the nontrivial inverse pairs
into Frobenius orbits. This argument does not require
k to be prime: k odd implies that X^k-1 is separable.
Each orbit gives a field F_{2^o}, with o its length.

For every p dividing k there is a natural algebra map

$$
\pi_p:{\cal A} _ k\longrightarrow {\cal A} _ p,\qquad
 F(X)\longmapsto F(X)\bmod (X^p-1).
$$

The target coordinates are exactly the evaluations
at inverse pairs of nontrivial pth roots; hence the
maps for distinct primes are projections onto disjoint
sets of field factors in the above decomposition.
The joint map onto their direct product is surjective.
The coefficient indexed by r in the V_r list is
identified with T_{4r} in A_k (multiplication by 4
permutes the nonzero inverse pairs since k is odd).
By (15.2) the map on all V_r is precisely the map

$$
M:{\cal A} _ k\longrightarrow
             \bigoplus_{p\in{\cal P} _ k}{\cal A} _ p f_p,
 \qquad z\longmapsto(\pi_p(z) f_p) _ p.
 \tag{22.1}
$$

It is surjective, regardless of zero divisors among
the f_p.

Let P(z) be the parity of the sum of the coefficients
in the paired basis of A_k. It equals the algebra
trace Tr_{A_k/F_2}(z). To see this, for any nonzero
a modulo k sum the evaluations of T_a over one
representative of each inverse pair. This is the
sum of zeta^a over all nontrivial kth roots zeta,
equal to -1=1 in F_2. Thus every basis element
has trace one, proving the assertion.

Now suppose k is composite. The field factors
corresponding to primitive kth roots occur in the
kernel of every pi_p, because a primitive kth root
is not a pth root for any prime p dividing k.
Consequently ker M contains an entire field factor
of A_k. The field trace of that factor onto F_2
is surjective, as shown in Section 15.3 using the
trace polynomial. In particular there is an element
of ker M having P=1.

Adding this element if necessary adjusts the parity
of a preimage of any vector without altering its
image. Therefore the even-parity subspace of A_k
also maps onto the full target of (22.1).
Even products of the V_r generate precisely its
image. We have proved the exact joint rank formula

$$
\boxed{\quad
 k\ \text{odd composite}\quad\Longrightarrow\quad
 \dim E(W)=\sum_{p\in{\cal P} _ k}R(p).
 \quad} \tag{22.2}
$$

When the set of primes is empty, the right side
and image are zero. For k prime with k=3 mod 4,
Section 15.3 instead gives the rank R(k) or
d_k-1, depending on the invertibility of f_k.
The correction at prime k is essential: the
primitive kth factors are then not absent from
the target.

As W injects into the character space of
C(L;2) in the sense of Section 15.3, its
dimension is at least the dimension of its
joint residue image. Hence

$$
\boxed{
 r_2(L;2)\ \ge\space
 \sum_{p\in{\cal P} _ k} R(p)\space
 \ge\sum_{p\in{\cal P} _ k}\log_2(p-1)
 \qquad(k\ \text{odd composite}).
 }\tag{22.3}
$$

The second bound is (15.4) applied separately.
The local rank is exact; the class-group rank
is only bounded from below. No independence
of class groups of different number fields
is being presumed: all the tests are on the
same field L.

### 22.2. Exact limitation of the specified joint tests

For composite odd k the image of beta is
(f_p)_p, which belongs to the target in
(22.1). By (22.2) it is already the image
of an element of W. Thus some even product
of the V_r has exactly the same specified
residue characters as beta at every selected
place for every p in P_k.

In particular, if n=6 mod 8 and (beta) is
an ideal square, the additional everywhere-
unramified class of beta cannot be shown
independent of W using **only these joint
residue evaluations**. This strengthens the
single-prime limitation of Section 16.3.
It does not assert that beta is a unit
times a square globally. At other places
the difference of the classes may be
nontrivial, and the unramified class may
be independent globally.

### 22.3. Additional nonsquareness of the twists

For n=2 mod 8 we have gamma_r=beta V_r.
At p in P_k its image is

$$
(e_p+T_{4r})f_p .
 \tag{22.4}
$$

For p>=7, e_p+T_a is a unit of A_p for
every a modulo p. If a=0, this is e_p.
Otherwise a zero evaluation at a nontrivial
pth root zeta would give

$$
1+\zeta^a+\zeta^{-a}=0
 \quad\Longrightarrow\quad
 (\zeta^a)^2+\zeta^a+1=0
$$

in characteristic two. This would make
zeta^a a nontrivial cube root of unity,
impossible since its order is p>3.
Every factor-field evaluation is therefore
nonzero, as asserted.

It follows that **every** gamma_r is globally
nonsquare whenever some p>=7 with p=3 mod 4
divides k. For p=3 the same conclusion
from (22.4) holds for r divisible by 3;
the other evaluations at that one prime
vanish, and no global squareness conclusion
is inferred from their vanishing. This
refines the previous existence result of
Section 17(i).

For composite k and n=2 mod 8, even
products of the gamma_r have exactly the
unit-ratio squareclasses W. Thus the joint
image of the gamma_r span has dimension
sum R(p), by (22.2). If (beta) is a square
ideal all these twists define classes in
S_L, but this particular lower bound
on their image is already forced by
units alone. Again it is not an additional
Brown exclusion.

## 23. A dyadically split norm representative for every even n
## (ERN.9)

Retain the notation a_j=j(c-j), U_j=beta-a_j,
c=2k+1, n=2k. The dyadic splitting of beta for
n=6 mod 8 and of gamma_r for n=2 mod 8 was
proved in Section 4. We now treat k even.
All assertions about local squareness in this
section concern the actual completions of the
maximal-order field, not just square residues
in the power order.

For k even put h=k/2 and

$$
V_r=U_{2r}U_{2r+1},\qquad 1\le r\le h-1.
$$

These units are totally positive by (2.2),
as is U_1=beta-n. They all have rational
norm one. At every dyadic completion beta
is a unit because its norm N is odd.

### 23.1. Exact trace criterion, allowing ramification

In any finite extension E of Q_2, write
v(2)=1 (rational normalization). For t
in its valuation ring, 1+4t is a square
if and only if the residue trace of t
to F_2 is zero. If y^2=1+4t and v(y-1)<1,
then v(y+1)=v(y-1)<1 and the product of
these two factors has valuation less
than two, contrary to (y-1)(y+1)=4t.
Thus y=1+2z with z integral. The equation
is z^2+z=t, whose residue equation has a
solution exactly at trace zero. At such
a root Hensel's lemma applies because
2z+1 is a unit. If the trace is one the
residue quadratic is irreducible, giving
an unramified quadratic extension, and
if it is zero the quadratic algebra
splits. This also proves that 1+8 times
any integral element is square, in every
finite extension E of Q_2. The trace
criterion in Section 4.1 was stated
for an unramified field; the present
proof includes arbitrary ramification.

### 23.2. The paired units at even k

The exact identities

$$
a_{2r}+a_{2r+1}=2k+8r(k-r),\qquad
 a_{2r}a_{2r+1}=4r(k-r)(2r+1)(2(k-r)+1)
 \tag{23.1}
$$

give, because k is even,

$$
\frac{V_r}{\beta^2}
 \equiv1+4\left(-\frac{n}{4\beta}
                    +\frac{r}{\beta^2}\right)\pmod{8\mathcal O_E}.
 \tag{23.2}
$$

Let b be the residue of beta in E, and
write tau_E=Tr_{k_E/F_2}(b^{-1}), where
k_E is the residue field. Trace is unchanged
by squaring, so Section 23.1 gives the
exact local squareclass test

$$
\boxed{
 V_r\text{ is square in }E
 \quad\Longleftrightarrow\quad
 (n/4+r)\tau_E=0\text{ in }\mathbb F_2.
 }\tag{23.3}
$$

Every V_r defines a split or unramified
quadratic algebra at two, and the
nonsplit signs on a product of the V_r
are added modulo two.

At least one completion has tau_E=1:
if k is divisible by four, the b=1
Eisenstein block of Section 4.3 has
residue field F_2. If k=2 mod 4 and
k>=6, write k=2s, s>=3 odd. Each
Frobenius orbit
of roots b!=1 of Y^s-1 gives an
Eisenstein block of degree two over
its associated unramified field by
Section 4.3. In particular its residue
field is exactly F_2(b). The sum of
the traces of b^{-1}, one trace per
Frobenius orbit of nontrivial roots,
is the sum of all nontrivial inverse
roots, equal to one in F_2. This follows
from the vanishing sum of all roots
of Y^s-1 and removal of b=1.
Hence at least one such orbit has
trace one. This argument needs no
assumption about the exceptional
b=1 block at k=2 mod 4.

It follows that a product of the
V_r is square at every dyadic
completion if and only if

$$
\sum_r (n/4+r)e_r=0\pmod2
 \tag{23.4}
$$

for the exponents e_r in {0,1}.
This is a nontrivial parity constraint:
r=1 works as a bad index for n=0 mod 8
(k>=4), and r=2 for n=4 mod 8 (k>=6).

### 23.3. The separate obstruction of U_1

Use a trace-one completion from the
preceding proof. In that completion,
by Section 4.3 there is an odd-order
root of unity zeta such that beta-zeta
is a uniformizer. Here use the normalized
integral valuation with v_E(uniformizer)=1.
The element zeta is square and

$$
v_E(U_1/\zeta-1)=1.
$$

Indeed U_1=beta-n, v_E(beta-zeta)=1,
and n is divisible by four, so
v_E(n)>=2v_E(2)>=2. At this completion
every V_r is a square beta^2 times
a unit congruent to one modulo 4.
Multiplying U_1 by any product of the
V_r and dividing by the corresponding
square beta^{2 sum e_r} and zeta
leaves a unit with residue one and
difference from one of valuation one.
Such a unit cannot be square: for a
square root z with residue one the
product (z-1)(z+1) would have valuation
at least two.

Thus no product U_1 times a selection
of the V_r is square at every dyadic
completion. For the explicitly generated
positive unit subgroup, the necessary
and sufficient dyadic conditions are
the parity condition (23.4) and exponent
zero on U_1. These statements concern
the displayed products, so they do not
need independence of their global unit
squareclasses.

### 23.4. A uniform representative of norm N

Define the following single element eta
in each even congruence class:

$$
\boxed{
 \eta=
 \begin{cases}
   \beta U_1,&n=0\bmod8,\\
   \beta V_1,&n=2\bmod8,\\
   \beta U_1 V_2,&n=4\bmod8,\\
   \beta,&n=6\bmod8 .
 \end{cases}
 }\tag{23.5}
$$

All the indicated indices exist for
n>=6: the n=4 mod 8 case starts at
n=12, when k=6 and r=2<=h-1.
For odd k the relevant V_r are those
of Section 4.4. For n divisible by four,
beta U_1/beta^2=1-n/beta has trace
obstruction (n/4)tau_E. At n=0 mod 8
this vanishes. At n=4 mod 8 multiplication
by V_2 cancels it by (23.3) (and
removing beta^2, a square, has no
effect). The remaining two cases follow
from Sections 4.2 and 4.4.

We have proved for every even n>=6

$$
\eta\ \text{totally positive},\qquad
 N_{L/\mathbb Q}(\eta)=N,\qquad
 (\eta)=(\beta),\qquad
 \eta\in L_v^{\times2}\quad(v\mid2).
 \tag{23.6}
$$

The equality of principal ideals
uses only that the U_j are units.
This gives a uniform candidate for
unramified descent. If (beta) is a
square ideal, eta belongs to S_L
of Section 15.3. It need not follow
from (23.6) alone that eta is globally
nonsquare or that it is independent
of the unit classes. The order bound
in the next section supplies a separate
sufficient hypothesis for both claims.

## 24. A denominator obstruction adapted to the quadratic nodes
## (ERN.10)

Let R=Z[beta] in L and let T be any
order R contained in T contained in O_L.
For k>=4 put

$$
r_0=\lceil k/2\rceil,\qquad C_k=c/2=k+1/2,\qquad
 B_k=\frac{(r_0!)^2}
     {(32/9)^{r_0} C_k^{\lfloor k/2\rfloor+1}} .
 \tag{24.1}
$$

We prove:

$$
\boxed{
 [T:R]<B_k\quad\Longrightarrow\quad
 \begin{array}{l}
 -1,U_1,\ldots,U_{k-1}\text{ form a basis of }
                        T^\times/T^{\times2},\\
 \beta\ne\epsilon z^2
              \quad(\epsilon\in T^\times,\ z\in T).
 \end{array}
 }\tag{24.2}
$$

The corresponding basis omitting any
one of the U_j holds as well.

This is the reflection-quotient
specialization of the interpolation
method in [R1, field-squares, Section 6]
and its refined thresholds in the field
supplement. No novelty is claimed for
the general interpolation or multiplier
order mechanism. The new denominator
estimate uses the *quadratic* node
spacing (24.3), the degree-k quotient
rather than the full field, and its
all-residue-class dyadic descent in
Section 25.

### 24.1. The quadratic separation

For k>=4, (5.4) before applying reflection
gives |alpha_i-i|<1/(b_{k-1} b_k),
where b_s denotes the product of
half-integers from Section 5, to
distinguish it from B_k in (24.1).
At k=4, b_3 b_4=(15/8)(105/16)>8,
and the product increases thereafter.
Thus |alpha_i-i|<1/8 for every i.

For 1<=i<j<=k,

$$
\begin{aligned}
 \beta_j-\beta_i
   &=(\alpha_j-\alpha_i)(c-\alpha_i-\alpha_j)\\
   &>\frac9{16}(j-i)(c-i-j).
 \end{aligned}\tag{24.3}
$$

Indeed the two integer factors on the
right before the factor 9/16 are positive,
and each changes in passing to the roots
by less than 1/4. Thus each is larger
than three quarters of its integer
value. All beta_i and a_j are in
(0,C_k^2) by the real-root argument.

### 24.2. Integral polynomial interpolation

Suppose there is a square relation
of the following form, in the order T:

$$
z^2=f(\beta),\qquad
 f(Y)=\pm Y^e\prod_{j\in S}(Y-a_j),
 \quad e\in\lbrace0,1\rbrace,\quad S\subseteq\lbrace1,\ldots,k\rbrace.
 \tag{24.4}
$$

Since prod_j U_j=(-1)^{k+1}, replace
S by its complement if necessary:
this changes the square relation
only by a sign and a unit square,
and gives |S|<=floor(k/2). In
particular a nontrivial relation
can be assumed to have degree between
one and floor(k/2)+1<k. The only
constant squareclass at issue is -1,
excluded by the real embeddings.
There is no empty/full-set ambiguity
when considering any k-1 of the U_j.

Let D be any positive integer such
that Dz belongs to R. Then

$$
Dz=P(\beta),\qquad P\in\mathbb Z[Y],
 \quad \deg P=r<k.
$$

If 2r<k, the polynomial P^2-D^2 f
would have degree <k and vanish at
beta. It would be identically zero,
impossible because the nonconstant
f is squarefree. Thus r>=r_0.
The leading coefficient of P is a
nonzero integer. Interpolating at
the first r+1 ordered conjugates
and using |P(beta_i)|=D sqrt(|f(beta_i)|)
gives

$$
\begin{aligned}
 1
 &\le D C_k^{\lfloor k/2\rfloor+1}
     \sum_{i=1}^{r+1}\frac{1}{
               \prod_{j\ne i,\ j\le r+1}|\beta_i-\beta_j|}\\
 &<D C_k^{\lfloor k/2\rfloor+1}
     \left(\frac{16}{9}\right)^r
     \sum_{i=1}^{r+1}
       \frac{1}{(i-1)!(r+1-i)!\thinspace r!}\\
 &=D C_k^{\lfloor k/2\rfloor+1}
                 \frac{(32/9)^r}{(r!)^2}.
 \end{aligned}\tag{24.5}
$$

The new factorial in the denominator
comes from the r distinct positive
integers c-i-j for j!=i. Their
product is at least r!, in addition
to the product of the distances
|i-j| in (24.3). The binomial identity
for the sum gives the last equality.
The bound on the numerator follows
from |beta_i-a_j|<C_k^2 and
|beta_i|<C_k^2. These are absolute
values, so no assumption on the signs
of the conjugates of z is needed.

The ratio (r!)^2/(32/9)^r is increasing
for integer r>=r_0>=2, since the
successive ratio is (r+1)^2/(32/9)>1.
Consequently D>B_k. But [T:R] is
always an admissible D (the additive
finite quotient T/R is killed by its
order). Therefore no nontrivial
(24.4) can have z in T if [T:R]<B_k.

The first assertion of (24.2) follows
from independence of the k units and
Dirichlet's unit theorem. The unit
group of any order has finite index
in O_L^*: if a positive integer M
satisfies M O_L contained in T, every
maximal-order unit congruent to one
modulo M O_L belongs to T with its
inverse. The reduction has finite
image. Since L is totally real of
degree k, the rank of T^\times is
k-1 and its torsion consists of +/-1,
so its squareclass dimension is k.
Hence the displayed classes span.
The same proof applies after omitting
any one U_j. Finally, expressing a
hypothetical epsilon in (24.2) in
this basis and absorbing its T-unit
square into z gives (24.4) with e=1,
a contradiction. This proves (24.2).

For T=O_L, the last assertion can
be strengthened to beta not in
O_L^\times L^{\times2}: the square
root of an integral element in L
is integral, so a putative z lies
in O_L. This strengthening is
**not** automatic for a nonmaximal
order T, and is not asserted for it.

### 24.3. Symbolic thresholds

Integrating log x gives
r!>(r/3)^r for positive r (using
exp(1)<3). Since r_0>=k/2 and
floor(k/2)+1<=r_0+1, (24.1) implies

$$
\boxed{
 B_k>\frac{1}{C_k}
       \left(\frac{k^2}{64(2k+1)}\right)^{r_0}.
 }\tag{24.6}
$$

The base is greater than k/192,
because 2k+1<3k for k>1.
For k>=1024 this base exceeds two;
and 2^{r_0}>C_k follows, for example,
from the binomial lower bound
2^{floor(k/2)}>=binom(floor(k/2),3).
Indeed floor(k/2)-2>=k/3 in this
range, giving a lower bound k^3/162,
which exceeds k(2k+1) and hence C_k.
Thus B_k>1 and (24.2) applies to R
for k>=1024.

A stronger comparison, used below,
is

$$
\boxed{ B_k>2k\thinspace16^k\qquad(k\ge131072=2^{17}).}
 \tag{24.7}
$$

Here k/192>512, so the lower bound
in (24.6) exceeds 2^{9k/2}/C_k.
The same binomial estimate gives
2^{floor(k/2)}>k(2k+1)=2k C_k;
hence the claimed inequality.
These explicit cutoffs are conservative.
They come entirely from symbolic
factorial and spacing inequalities,
with no examination of factorial-square
candidates.

### 24.4. The canonical ideal in its multiplier order

Suppose now that N=m^2 at an even
index. Let x=-beta, and put

$$
Q(X)=(-1)^k H(-X)=m^2+Xg(X),\qquad
 g(X)=D_n+Xw(X).
$$

This is monic, and Q'(0)=D_n by
(7.1). In particular R=Z[x].
Define

$$
I=(m,x) _ R,\quad d=\gcd(m,D_n),\quad
 S=(I:I),\quad \mathfrak f=(R:S).
$$

The generic multiplier-order identities
are those of [R1, field-squares,
Section 3]. We give the needed
proof, retaining the nonmaximal
order, so there is no hidden use
of ideal unique factorization in R.

Write b=m/d, a=D_n/d, u=g(x)/d.
Then

$$
xu=-bm,\qquad d(u-a)=xw(x),\qquad
 u^2=au-b^2 w(x).
$$

In particular uI is contained in I.
The power basis gives I=m Z+
sum_{j=1}^{k-1} Z x^j. If zI is
contained in I, write
mz=m z_0+sum_{j=1}^{k-1}z_j x^j
with integer coefficients. With
Q(X)=sum q_j X^j, comparing
the coefficients of xz in I gives

$$
m\mid D_n z_{k-1},\qquad
 z_{j-1}\equiv q_j z_{k-1}\pmod m
                       \quad(2\le j<k).
$$

Thus z_{k-1}=bt for an integer t,
and z-tu belongs to R. Conversely
u stabilizes I. Because g is monic
of degree k-1, u+R has exact
additive order d, and we obtain

$$
S=R+\mathbb Z u,\qquad [S:R]=d .
 \tag{24.8}
$$

This multiplier ring is an order:
its elements stabilize a full
lattice, hence are integral,
and it contains R. The action of x
on S/R is zero; a polynomial in x
carries S into R if and only if
its constant term is divisible
by d. Hence the conductor is
(d,x)_R, also equal to (d,x)_S.

The S-ideal I is invertible: a
candidate inverse generated by
u/m and (u-a)/x has product
with I generated by u,-b,bw(x),u-a,
all in S. This contains b and a
which are coprime, so the product
is S. Finally

$$
I^2=x(g(x),m,x) _ S=x(d,x) _ S=x\mathfrak f .
 \tag{24.9}
$$

In particular the conductor is
invertible over S. These statements
use neither the derivative coprimality
condition nor an assumption of
maximality.

Every prime dividing m exceeds n.
Since D_n=n! (sum_{j<=n}1/j)/(n+1),
the integer d divides the numerator
of the harmonic sum in lowest terms:
at any of its primes the factorial
is a unit and multiplication by
n+1 can only increase the valuation
of the sum. Thus

$$
d\le n\thinspace\operatorname{lcm}(1,\ldots,n)
      \le n4^n=2k16^k .
 \tag{24.10}
$$

For the elementary second inequality,
write L_N=lcm(1,...,N). Every prime
power between ceil(N/2) and N adds
at most one prime factor to
L_N/L_{ceil(N/2)}, supplied by the
central binomial coefficient through
its factorial valuation formula.
Thus L_N divides L_{ceil(N/2)}
binom(N,floor(N/2)); induction
using binom(N,N/2)<=2^N for even N
and binom(N,floor(N/2))<=2^{N-1}
for odd N gives L_N<=4^N.
This is the same bound as [R1,
field-squares, equation (5)].

Combining (24.7)--(24.10) proves
(24.2) for S at every hypothetical
Brown index k>=131072, irrespective
of the maximal-order index.

If an integral S-ideal J has
J^2=beta S, it is invertible
(with inverse beta^{-1}J).
It cannot be principal under
(24.2), because a principal
generator z would be in S and
beta=epsilon z^2 for an S-unit.
Hence [J] has exact order two
in Pic(S). In particular:

* If d=1 then S=R, I^2=xR=beta R;
  already k>=1024 suffices for
  [I] to have exact order two
  in Pic(R).
* If d>1, k>=131072, and the
  conductor has an integral
  ideal square root J_0, then
  J_0 is invertible, and I J_0^{-1}
  is integral (I is contained in
  the conductor which is contained
  in J_0). Its square is beta S
  by (24.9), and its class has
  exact order two in Pic(S).

Neither principality nor existence
of a conductor square root is
asserted in general. A nonprincipal
ideal in a nonmaximal order may
become principal after extension
to the maximal order. Thus these
order-class restrictions do not
imply a maximal-order class-group
lower bound without additional
information. They do not exclude
Brownness by themselves.

## 25. Unit signatures, exact dyadic dimensions, and the refined
## class-group alternative (ERN.11)

For k>=4 satisfying the index
hypothesis of (24.2), consider the
positive unit classes of T, with
the local square tests in the
actual field L.

If k is odd, put h=(k-1)/2.
The unit basis

$$
-1,\ U_{2r},\ V_r\quad(1\le r\le h)
$$

is obtained from (24.2) by omitting
U_1 and changing pairs. The signs
of U_{2r} are negative at precisely
the first 2r real embeddings, and
the sign of -1 is independent of
all these sign columns (its last
entry is negative). The V_r are
positive everywhere. Thus the
positive unit classes of T have
basis the V_r, of dimension h.
Section 15.3 proves that all V_r
have the same nonsquare dyadic
class (locally in every dyadic
completion). Exactly the even
products are dyadically split,
of dimension h-1.

If k is even, put h=k/2. A unit
basis from (24.2) is

$$
-1,\ U_{2r}\ (1\le r\le h-1),\ U_1,\space
                            V_r\ (1\le r\le h-1).
$$

Here the omitted unit is U_k,
and the signs of -1 and the even
U_{2r} are independent by the
same argument. The positive unit
classes have basis U_1 and the
V_r. By Sections 23.2--23.3 the
classes square in every dyadic
completion are exactly the
products with U_1 exponent zero
and the single nontrivial parity
constraint (23.4). Thus their
dimension is h-2.

We have established the following
exact dimension in the order
unit squareclass group:

$$
\boxed{
 w(k)=
 \begin{cases}
 (k-3)/2,& k\text{ odd},\\
 k/2-2,& k\text{ even}.
 \end{cases}
 }\tag{25.1}
$$

This assertion is conditional
on the basis hypothesis (24.2)
for T (or on another established
basis such as Section 16.1);
the local tests themselves are
unconditional. In particular it
applies to R for k>=1024 and to
S in the large Brown range
(24.7).

### 25.1. Maximal order, and the extra class of eta

If [O_L:R]<B_k, take T=O_L.
The unit part of S_L is exactly
the w(k)-dimensional space in
(25.1). Indeed every unit is
unramified at odd places; being
positive at real places and
square at dyadic places is
precisely the remaining defining
condition. An integral unit which
is square in the field has its
square root and inverse integral,
so this unit space injects into
L^*/L^{*2}.

By (24.2), eta of (23.5) is not
even a unit times a square in
L, since beta is not. If (beta)
is a square ideal, eta lies in
S_L and is independent of the
entire unit part. Hence

$$
\boxed{
 [O_L:R]<B_k,\quad(\beta)=J^2
 \quad\Longrightarrow\quad
 r_2(L;2)\ge w(k)+1,\quad
 [J]\ne1\text{ in }\operatorname{Cl}(L).
 }\tag{25.2}
$$

Here [J] has exact order two in
the ordinary class group. It
need not survive in the quotient
C(L;2). That further question is
treated through Artin characters
in Section 27.

In particular an explicit sufficient
exclusion criterion for any even
n=2k with k>=4 is

$$
[O_L:R]<B_k,\qquad r_2(L;2)=w(k),\qquad
                         \gcd(N,D_n)=1
 \quad\Longrightarrow\quad N\text{ nonsquare}.
 \tag{25.3}
$$

Indeed if N=m^2 then Section 7
gives the square ideal, contradicting
(25.2). Other local gates that
imply a square ideal under Brownness,
such as those of Section 26,
can replace the derivative
condition in (25.3).

No uniform maximal-order index
bound or class-rank equality in
(25.3) is known here. The earlier
prime-half theorem (16.3) avoids
the index hypothesis under its
different residue-character rank
condition. These are separate
sufficient criteria, not assumptions
that can be silently combined.

### 25.2. A lower bound with loss retained

If only [T:R]<B_k is known for
a nonmaximal order, let

$$
\delta_T=\dim_{\mathbb F_2}\ker
   (T^\times/T^{\times2}
         \longrightarrow O_L^\times/O_L^{\times2}).
$$

Equivalently this is the dimension
lost in passage to field squareclasses.
The w(k)-dimensional space of
positive dyadically split unit
classes in T loses at most
delta_T dimensions on passage
to the field. Its image lies
in S_L. Therefore

$$
\boxed{ r_2(L;2)+\delta_T\ge w(k). }\tag{25.4}
$$

For T=R this holds at all k>=1024,
independently of Brownness. For
T=S it applies under the large
Brown-index assumption of (24.7).
If, separately, beta is not in
O_L^\times L^{\times2} and (beta)
is an ideal square, then the
class of eta is independent of
this image and the right side
of (25.4) increases to w(k)+1.

The loss dimension cannot simply
be set equal to zero for a
nonmaximal order. A square root
of a T-unit can be integral in
O_L without belonging to T.
In particular low r_2(L;2) may
force loss of unit classes
or a large maximal-order index;
neither outcome is itself an
arithmetic contradiction.

## 26. Newton polygons and the square-ideal condition (ERN.12)

Let q be a rational prime dividing
N. Necessarily q>n, because N=1
modulo every prime at most n.
Write

$$
H(Y)=\sum_{i=0}^k h_iY^i,\quad h_k=1,\quad
 t=v_q(N)>0,\quad
 r=\min\lbrace i\ge1:q\nmid h_i\rbrace.
 \tag{26.1}
$$

Thus r is the exact multiplicity
of zero in bar H. Coprime Hensel
lifting gives

$$
H=F_q U_q\quad\text{over }\mathbb Z_q,\qquad
 \deg F_q=r,\quad\overline F_q=Y^r,\quad
 U_q(0)\in\mathbb Z_q^\times,
 \tag{26.2}
$$

with both factors monic. Here U_q
is a polynomial, not one of the
shifted units. The roots of F_q
give precisely the completions
where beta is nonunit, and
v_q(F_q(0))=t. No assumption
of a simple zero or of maximality
of Z[beta] at q is made.

The Newton polygon theorem is
used with v_q(q)=1 and the
ordinary lower convex hull
of coefficient valuations:
each segment of slope -u
of horizontal length l gives
exactly l roots of valuation u,
and irreducible local factors
have just one slope. See [S-NP],
Theorem 3.6 and Lemmas 3.7--3.8.
The local degrees used below
are ef, with v_P(beta)=e v_q(beta)
the normalized integral prime
valuation. Since q>n>k, every
such ramification index is
strictly less than q, hence
ramification is tame. The
standard tame discriminant
formula for a local field
factor is f(e-1).

### 26.1. General parity test

For a negative slope -a/b
of the Newton polygon of F_q,
take positive coprime a,b,
and horizontal length l.
The slope block consists of
all roots of that valuation;
it is a monic polynomial
over Q_q by Galois invariance.
Its coefficients are integral
since its roots are integral.
We have b|l; each irreducible
local factor in this block
has ramification index e
divisible by b, because its
root valuation is a/b.
At such a factor

$$
v_{\mathfrak P}(\beta)=a(e/b).
 \tag{26.3}
$$

Thus if a is even, every ideal
valuation in that block is
even. If a is odd and l/b
is odd, the sum of (e/b)f
over its factors is odd,
and one factor has e/b and
f both odd. Its ideal
valuation is odd.

There is a stronger residual
condition, including the
case l/b even. For this
slope block write its
polynomial as F(Y).
Choose a bth root pi
of q in an algebraic
closure. Scale it to the
monic polynomial
pi^{-al}F(pi^a Z).
All its coefficients are
integral because every
root has valuation a/b.
The residue polynomial is
of the form

$$
R_0(Z^b),\qquad
 R_0\in\mathbb F_q[Z],\quad
 \deg R_0=l/b,\quad R_0(0)\ne0,
 \tag{26.4}
$$

and is monic. To see this,
the coefficient at Y^i has
valuation at least a(l-i)/b
from the root-product bound.
Equality, needed for a nonzero
scaled residue coefficient,
requires b|(l-i), equivalently
b|i. For those terms the
scale divides the coefficient
by an integer power of q.
This proves (26.4), including
the unit constant term.

If an irreducible factor of
R_0 has degree f_0 and
multiplicity M, exactly
b f_0 M roots of the slope
block have residue of
beta^b/q^a in that factor's
root orbit. In fact the
scaled reduction is R_0(Z^b);
each root of the given
factor produces b distinct
nonzero bth roots (since
q>b), with multiplicity M.
Reducing the product of
monic linear factors over
the algebraic closure
counts those multiplicities.
The specified grouping
is invariant under the
local Galois action because
beta^b/q^a is a rational
function of beta over Q_q.
For each resulting irreducible
local factor, the residue
degree is divisible by f_0,
and e is divisible by b.
Summing degrees gives

$$
\sum_{\mathfrak P\text{ in this group}}
                (e_{\mathfrak P}/b)(f_{\mathfrak P}/f_0)=M .
 \tag{26.5}
$$

If a and M are odd, some
e/b is odd, so (26.3)
precludes a square ideal.
If M=1, (26.5) determines
one factor with e=b,f=f_0.
This proves the following
finite necessary and sufficient
tests of different strengths:

$$
\boxed{
 \begin{array}{l}
 \text{All reduced slope numerators even}
       \ \Longrightarrow\ \text{all ideal valuations even};\\
 \text{All ideal valuations even}
       \ \Longrightarrow\ R_0
         \text{ is a square for every odd-numerator slope}.
 \end{array}
 }\tag{26.6}
$$

The second condition means a
square as a polynomial over
F_q, equivalently all its
irreducible multiplicities
even (R_0 is monic).
It is necessary, not sufficient:
repeated residual factors
may have further splitting
at greater precision. We
make no assertion that
ordinary Newton polygons
alone decide every local
square-ideal question.
If the norm is a rational
square, t is even at each
exterior prime, but this
does not force (26.6).

### 26.2. The exponent-two classification

Now suppose t=2. This is
the case q divides a
hypothetical Brown root m
to exponent one, but
Brownness is not needed
for the local theorem.

Put

$$
s=\min\lbrace1\le i<r:v_q(h_i)=1\rbrace,
 \tag{26.7}
$$

with s=infinity if the set
is empty. The first valuation-
one nonconstant coefficient
of F_q below degree r occurs
at precisely the same index.
Indeed, coefficients of degree
<r of F_q have positive
valuation; its constant has
valuation two. Comparing
the product F_q U_q
coefficient by coefficient,
using the unit constant of
U_q, shows successively that
the coefficients of F_q
before s have valuation
at least two and that the
one at s has valuation one.
This also covers s=infinity.

The polygon of F_q begins
at (0,2) and ends at
(r,0), with the intermediate
points having integral
positive heights. The
following cases exhaust
the possibilities.

**Case A: s<r/2.** The polygon
has two segments of slopes
-1/s and -1/(r-s), with
lengths s and r-s. Since
each denominator equals
its segment length, both
slope factors are irreducible
totally ramified fields of
their respective degrees,
each with beta valuation
one. Equivalently their
polynomials are Eisenstein.
The principal ideal is not
square above q. With q-adic
discriminants of the degree-r
local block, the exact
exponents are

$$
\begin{aligned}
 v_q(\operatorname{Disc}\text{ of its field algebra})&=r-2,\\
 v_q(\operatorname{disc}F_q)&=r-2+2s.
 \end{aligned}
 \tag{26.8}
$$

Indeed the two field factors
are tame, with discriminant
exponents s-1 and r-s-1,
and each is generated by
its Eisenstein root over
Z_q. The resultant between
the two factors has
valuation s: every cross
difference has valuation
1/(r-s), the smaller
of the two distinct root
valuations, and there
are s(r-s) such differences.
The discriminant formula
for a product gives (26.8).
No claim about the other
unit-valued local factors
of H is made by this
block formula.

**Case B: s>=r/2 and r odd.**
There is one segment of
slope -2/r, which is already
in lowest terms. The
ramification index is a
multiple of r, so there
is one factor of degree r,
e=r,f=1, and beta has
integral valuation two.
Thus the ideal is square
above q. In this case

$$
\begin{aligned}
 v_q(\operatorname{Disc}\text{ of its field algebra})&=r-1,\\
 v_q(\operatorname{disc}F_q)&=2(r-1).
 \end{aligned}\tag{26.9}
$$

For the second equality,
scale Y=pi^2 Z with
pi^r=q and divide the
polynomial by q^2. The
interior coefficient
valuations are strictly
above the slope line
because r is odd (the
case r=1 has no interior
coefficients). The
reduction is Z^r+B
with B a nonzero residue.
It is separable since
q>r. Every difference
of distinct roots of F_q
therefore has valuation
2/r; the discriminant
has the claimed exponent.
The local power-order
index is (r-1)/2,
which can be positive
even though the ideal
is square. This is an
important example of
why the derivative
gate is stronger than
necessary.

**Case C: s>=r/2 and r=2b even.**
The single slope is -1/b
of length 2b. Write F_q
as sum f_i Y^i (so f_0
denotes its constant term,
not a residue degree).
The residual polynomial
of (26.4) is

$$
R_0(Z)=Z^2+AZ+B,\qquad
 A=\overline{f_b/q},\quad
 B=\overline{f_0/q^2}\ne0.
 \tag{26.10}
$$

The divisions are integral
and use the known coefficient
bounds. If s>b then A=0.
If A^2-4B is nonzero,
R_0 is squarefree and the
exact classification
following (26.5) applies.
When it splits into two
distinct linear factors,
there are two totally
ramified degree-b factors;
when irreducible there is
one degree-2b field with
e=b,f=2. In both cases
all nonunit ideal
valuations of beta
are one. In particular
the ideal is nonsquare.
The field discriminant
exponent of the block
is r-2. Its polynomial
discriminant exponent
is 2(r-1), since scaling
by a bth root of q gives
the separable reduction
R_0(Z^b) and all root
differences have valuation
1/b.

The sole unresolved
residual case at this
level of precision is

$$
A^2=4B.
 \tag{26.11}
$$

Then there are exactly
three possible local
degree/ramification
patterns: one e=2b,f=1;
one e=b,f=2; or two
e=b,f=1. This list is
forced by e divisible
by b and total degree
2b. The first pattern
has beta valuation two
and gives the square
ideal, whereas each of
the latter two has
valuation one at each
nonunit prime. The
tame discriminant
distinguishes them:

$$
\boxed{
 \begin{aligned}
 \text{ideal square above }q
 &\ \Longleftrightarrow\space
 v_q(\operatorname{Disc}\text{ of its field algebra})=r-1\\
 &\text{in Case C under (26.11).}
 \end{aligned}
 }\tag{26.12}
$$

In the other two patterns
the exponent is r-2.
Equation (26.12) uses
the **field** discriminant
of the F_q block, not
the polynomial discriminant
or the entire discriminant
of L. The polynomial may
have a larger index defect.
The condition (26.11)
alone does not establish
which pattern occurs.
More precision is needed;
we make no uniform
assertion on this exceptional
case.

In particular if v_q(N)=2
and the ideal is square
above q, either Case B
holds or the repeated-root
Case C has its totally
ramified degree-r
factor. Case A and
the squarefree Case C
are genuine obstructions
to square ideal, not
contradictions to a
square norm.

### 26.3. Translate the coefficients into harmonic sums

All a_j are products of
integers at most n, so they
are q-adic units at q>n.
Let E_j denote the jth
elementary symmetric
function of their inverses,
and write

$$
P_j=\sum_{i=1}^k a_i^{-j}
 \qquad(1\le j\le k).
$$

The exact polynomial identity

$$
H(Y)=(-1)^k\left(n!\prod_{i=1}^k
                          (1-Y/a_i)+1\right)
$$

gives h_j=(-1)^{k+j}n! E_j
for 1<=j<=k. Since q>k,
Newton's identities
j E_j=sum_{i=1}^j
(-1)^{i-1}E_{j-i}P_i
have invertible j.
They show inductively that
the first nonzero coefficient
modulo q occurs at the
first P_j nonzero modulo q,
namely r. More precisely,
if the first j-1 power
sums vanish modulo q,
then E_1,...,E_{j-1}
also vanish and
j E_j=(-1)^{j-1}P_j
modulo q, and conversely
by triangularity. The
same argument modulo q^2
shows that when j<r
and all previous E_i
are divisible by q^2,
the first valuation-one
coefficient corresponds
to the first P_j of
valuation one. In
particular s of (26.7)
can equivalently be
defined from the P_j
for j<r. This provides
a hierarchy of exact
harmonic gates rather
than just the first
derivative.

For q!=n+1 there is
also a complementary
description of r in
terms of the original
factorial polynomial:
the reflection map
X(c-X) has nonzero
derivative c at zero.
The multiplicity of
zero in bar G equals
that in bar H. If
q>n+1 and l=q-1-n,
put C(X)=prod_{i=1}^l(X+i)
over F_q. Then

$$
\overline G(X)\thinspace C(X)
       =X^{q-1}-1+C(X).
$$

This follows by multiplying
the products over the
two complementary sets
of nonzero residues.
Since q|N, C(0)=1,
and the multiplicity
of zero of the right
side is the first
nonconstant coefficient
of C that is nonzero
(the degree l<q-1).
In particular r<=l.
Equivalently r is the
first index j<=l for
which sum_{i=1}^l i^{-j}
is nonzero modulo q,
by the same Newton
identities. This use
of the complementary
factorial is solely
to identify the local
multiplicity in the
reflection quotient;
it is not an assertion
about Wilson-prime
distribution or about
a general factorial-row
rank. When q=n+1,
the boundary-prime
theorem of Section 18
instead applies, and
shows an odd ideal
valuation for every
norm exponent.

The combined square-ideal
gate is therefore local:
for every q|N one may use
the simple derivative
test, the even-numerator
test in (26.6), or the
more precise classification
of Cases A--C when
v_q(N)=2. If all local
valuations pass, then
(beta) is an ideal
square, by unique
factorization of ideals
in O_L. If any fails,
the square norm can
still be present
through different
prime factors or even
residue degrees. This
logical distinction
is maintained throughout.

## 27. Extended Artin signs and the final arithmetic gap (ERN.13)

Assume in this section
that (beta)=J^2 in
O_L. Taking ideal
norms gives N=m^2
and NJ=m, with m>0.
We do not start by
assuming the derivative
coprimality condition.

### 27.1. Unit characters require no simple-root gate

For any product u of
the U_j and -1 which
is totally positive
and dyadically split,
the unit character
theta_u on C(L;2)
is defined by class
field theory. Write

$$
u=\epsilon\prod_j U_j^{e_j},\qquad
 u(0)=\epsilon\prod_j(-a_j)^{e_j},
 \quad \epsilon=\pm1,\quad e_j\in\mathbb Z.
$$

Negative exponents
are allowed; the
displayed rational
u(0) is a unit at
every q|m since all
a_j have prime
factors at most n.
At each prime P
of J, beta reduces
to zero and the
unit residue is
the rational u(0)
in its residue
field. The
quadratic character
at a residue field
of size q^f is
the Legendre symbol
of that rational
residue at q
raised to the
fth power.
Multiply these
signs with the
exponents in J.
Using
sum_{P|q} f_P v_P(J)=v_q(m)
gives the exact formula

$$
\boxed{\theta_u([J])
               =\left(\frac{u(0)}{m}\right).}
 \tag{27.1}
$$

The symbol for rational
u(0) is defined
multiplicatively on
numerators and denominators
coprime to m. This is
the quotient-field
version of the
general method in
[R1, field-supplement,
Section 3]. In particular
(19.2) extends to
every square ideal
(beta), with no
derivative condition.
The same formula applies
to the products of
V_r satisfying (23.4)
when k is even.
It does not require
the selected primes
above q to have degree
one, nor the local
power order to be
maximal.

### 27.2. The character of eta under the simple-root gate

If gcd(N,D_n)=1,
the unique nonunit
local component above
each q|m is Q_q as
in Section 7.
For both parities
of k, expansion at
zero gives

$$
\frac{\beta}{m^2}\equiv\frac1{D_n}\pmod q
$$

in that component:
use h_0=(-1)^k m^2
and h_1=(-1)^{k-1}D_n.
The quotient is
a unit, and the
factor m^2 is square.
Taking the Artin
sign and multiplying
over all q with
the exponents in J
gives, for eta=beta u
as in (23.5),

$$
\theta_\eta([J])
      =\left(\frac{D_n u(0)}m\right).
$$

With A_r=a_{2r}a_{2r+1}
as in (19.1), this yields
the following complete table:

| n mod 8 | eta | Artin sign on J |
| --- | --- | --- |
| 0 | beta U_1 | Jacobi(-n D_n / m) |
| 2 | beta V_1 | Jacobi(D_n A_1 / m) |
| 4 | beta U_1 V_2 | Jacobi(-n D_n A_2 / m) |
| 6 | beta | Jacobi(D_n / m) |

Each character is
defined even if its
global squareclass is
trivial, in which
case it necessarily
takes only the sign
+1. A negative
value in this table
or in (27.1) proves
that [J] survives
as a nonsquare class
of exact order two
in C(L;2), and splits
off a direct factor
of order two both
there and in the
ordinary class group,
as in Section 19.
No uniform negative
sign is asserted.

### 27.3. Leading units at an odd-degree one-slope prime

There is a useful
replacement for the
derivative in Section 27.2
at certain primes
where it is not
a unit. The general
formula is first
as follows. For
a prime P dividing
beta, suppose its
ramification index
e over q is odd.
Since the ideal is
square, write in
L_P

$$
\beta=\varpi^{2b}v,\quad b\ge1,\quad
 v\in\mathcal O_{L_P}^\times
$$

for a uniformizer
varpi. Denote by
M_P the local
element norm of beta
from L_P to Q_q.
The quadratic character
of the residue of v
is

$$
\boxed{
 \chi_{k_P}(\bar v)
  =\left(\frac{\thinspace\overline{M_P/q^{2bf}}\thinspace}{q}\right).
 }\tag{27.2}
$$

Here f is the
residue degree,
and the numerator
is a nonzero
residue in F_q.
Indeed the norm of
varpi^{2b}, divided
by q^{2bf}, is a
square unit in Q_q.
The norm of v reduces
to N_{k_P/F_q}(\bar v)^e,
as follows by taking
the determinant of
multiplication by v
on the integral
ring modulo q,
using its filtration
by the e powers
of the maximal ideal.
Each successive
quotient is a
copy of k_P, on
which multiplication
acts by the residue
of v. Since e is
odd, the Legendre
symbol of that
norm is exactly
the residue
quadratic character.
This proves (27.2).
At even e the
norm loses this
information; one
cannot replace
it by a rational
norm sign.

In particular, let
q|m, v_q(N)=2,
and suppose Case B
of Section 26.2
holds (r odd, a
single slope).
There is one
nonunit local
factor with e=r,
f=1 and beta
valuation two,
and it contributes
exactly one prime
P to J. Its
element norm is
(-1)^r F_q(0).
Since U_q(0)
reduces to h_r
in (26.2),

$$
\frac{N_{L_P/\mathbb Q_q}(\beta)}{q^2}
  \equiv\frac{(-1)^{k+r}(m/q)^2}{h_r}\pmod q .
$$

The integer m/q is
a q-adic unit.
By (27.2), multiplying
by the unit u in
eta=beta u adds
the residue factor
u(0), since f=1.
The Artin sign of
eta at this prime
of J is therefore

$$
\boxed{\displaystyle
 \theta_\eta(\mathfrak P)
     =\left(\frac{(-1)^{k+r}h_r u(0)}q\right)
 \quad\text{in Case B with }v_q(N)=2.}
 \tag{27.3}
$$

This is the
replacement for
D_n at an odd-
degree multiple
root. At r=1,
(-1)^{k+1}h_1=D_n,
so it agrees
with the earlier
leading-unit
formula. The
inverse of h_r
has the same
Legendre symbol
as h_r.

For example, if
every exterior
prime dividing
m is either a
simple-root prime
or of the form
treated in (27.3),
these formulas
give the complete
Artin sign of eta
on J by taking
the product (with
the full v_q(m)
exponent in the
simple-root cases).
The square-ideal
condition in this
example follows
from the local
analysis itself.
This avoids the
stronger derivative
gate. More
generally (27.2)
supplies the
correct sign at
all odd-ramification
square-ideal
factors. The
even-ramification
case requires
the actual leading
unit, not just
the rational norm.

Neither (27.1)
nor (27.3) gives
a uniform
contradiction:
a nontrivial
Artin sign is
compatible with
a class group
of even order.
These are
additional exact
necessary
arithmetic data,
not independence
or randomness
assumptions.

## 28. Final synthesis, proof audit, and integration handoff

### 28.1. Scope completed

The reflection quotient for even n>=6
is now understood at the following
levels. This table distinguishes
proved facts from the implications
whose premises still need to be
controlled.

| Sections | Result | Evidence status and limits |
| --- | --- | --- |
| 2--6, 14 | Degree-halving reflection, discriminant norm, universal nonsquareness of beta, irreducible H(Y^2) | Written proofs; polynomial Pell question closed for every even n>=6 |
| 6, 14 | Relative quartic splitting group D_4 at an even Brown index | Necessary under the square-norm hypothesis; not an exclusion |
| 15--17, 22 | Single and simultaneous residue rank tests; explicit unit squareclasses | Unconditional rank lower bounds; exact limitation of the joint specified tests for composite k |
| 16 | Prime-half maximal-order unit basis, beta not unit times square under R(p)=d_p | Explicit arithmetic hypothesis; one specific prime-class relation would exclude the indicated family under the derivative gate |
| 4, 23 | Dyadically split totally positive representative eta of norm N for every even n>=6 | Explicit local proof, no global squareclass independence inferred from local splitting alone |
| 24 | Quotient order squareclass basis and denominator bound; multiplier-order nonprincipality | Exact bound on index, unconditional application to R at k>=1024 and to S in large Brown range; nonmaximal orders kept distinct |
| 25 | Positive dyadic unit dimension, class-group rank and loss alternatives | Under the stated index or basis premises; no general upper bound on the localized rank |
| 9, 18, 26 | Boundary prime, general slope/residual square-ideal tests, exponent-two classification | Necessary/sufficient distinctions retained; double-root residual case needs additional local data |
| 19, 27 | Exact Artin evaluations at the square-root ideal | Unit formula no longer needs derivative gate; explicit leading-unit replacements at odd-degree primes; no uniform sign contradiction |

The central mathematical advance of
this research direction is **not**
an implication from square norm
to square element. That implication
is false in general and unavailable
here. Instead, (14.4) proves
universal nonsquareness of the
actual reflection quotient root,
(23.6) gives the all-even local
descent representative, and the
derivative, Newton, unit, and
class-group theorems identify
the exact extra arithmetic
conditions needed for this
strategy.

The first proposed exclusion using
odd localized class number was
logically correct but was shown
vacuous in its original range
by (15.7). It must not be
integrated as a substantive
new index exclusion. The
stronger prime-half result and
the order-index criterion
(25.3) replace that test,
without claiming their class
rank premises occur uniformly.

### 28.2. First remaining gap and precise next targets

At a hypothetical even Brown
index N=m^2, there are two
separate possibilities:

1. Some nonunit prime valuation
   of beta is odd. This includes
   every prime boundary n+1.
   The local information in
   Section 26 describes possible
   odd valuations even when the
   rational norm exponent is even.
   No general contradiction between
   such local configurations and
   the square integer N has been
   proved.
2. The ideal of beta is square.
   Then eta is in the everywhere-
   unramified, dyadically split
   squareclass space. To obtain
   an exclusion one must force a
   contradiction in its class-group
   or ideal structure, not just
   prove existence of the extension.
   In the prime-half family the
   exact necessary extra rank and
   nonprincipal class follow from
   Section 16. Under the small
   maximal-index hypothesis the
   stronger condition (25.2) holds
   in all even residue classes.
   In either case the class group
   is allowed to have the required
   rank.

The original polynomial Pell target
(11.1) is solved. The next specific
unproved target in the prime-half
case remains (16.7):

> For k=p=3 mod 4 with R(p)=d_p,
> and gcd(N,D_n)=1, establish
> that the class of the specified
> ideal B of (16.7) lies in
> 2C(L;2).

Such a lemma would exclude Brownness
in that family. No reason has been
proved that this class must be
square. The composite-k joint
rank theorem (22.2) shows
precisely why repeating those
same local tests at all p|k
cannot substitute for that
kind of global relation.

The small-index alternative gives
another precise sufficient target:
prove that r_2(L;2) cannot exceed
w(k) whenever [O_L:R]<B_k in
a stated infinite family satisfying
the local square-ideal gate.
Alternatively a global relation
among the class-group characters
which contradicts the required
Artin evaluations would suffice.
Neither is asserted here, and
a theorem bounding an order
rather than the maximal order
does not automatically give such
a statement.

For the first, derivative-exceptional
case, a separate target is to
exploit the actual factorial
identities constraining the
power sums P_j and the higher
residual polynomial coefficients.
Even an exact local ideal
classification at every exterior
prime would not on its own
exclude a rational square
norm with odd ideal valuations.
A further arithmetic relation is
needed. There is no proof here
that either possibility cannot
hold at an isolated fourth
Brown index. Odd indices other
than the known solutions are
outside this reserved scope.

The Brocard--Ramanujan conjecture
therefore remains open. This
handoff completes the reserved
investigation, not the proof
of the conjecture.

### 28.3. Same-author proof audit of the final sections

The following checks are retained
explicitly to avoid overstating
the final results.

* In the joint residue map, the
  different projections correspond
  to disjoint sets of nontrivial
  pth root pairs in A_k. Only
  for composite k is a primitive
  kth root factor absent from
  every projection. Its field
  trace is onto, so one can adjust
  parity in the kernel. This
  proves the joint *image* rank,
  not the global equality of
  any squareclasses.
* In the even-k trace calculation
  ramification is permitted:
  the proof first puts a putative
  square root of 1+4t in 1+2 O_E.
  The trace at a b!=1 block for
  k=2 mod 4 is calculated in
  the actual residue field by
  the earlier Eisenstein
  factorization; no assertion
  about the exceptional b=1
  factor is used. The nonsquare
  U_1 class is detected at a
  completion with uniformizer
  beta-zeta, independently
  of the trace of the V_r.
* The displayed eta has norm N
  in all four congruence classes,
  since each correcting factor
  is a norm-one unit, and every
  correcting pair is totally
  positive. Local square status
  is not confused with global
  square status.
* In (24.5) the product of
  the r distinct positive
  integers c-i-j provides the
  additional factorial; without
  the quadratic spacing this
  bound would be false.
  A square relation can reduce
  to at most half of the shifted
  unit factors by the one product
  relation, with the sign
  retained. Interpolation uses
  a degree <k integer polynomial
  for Dz and the actual conjugate
  values. The factorial lower
  bounds give conservative
  symbolic thresholds, not
  numerical verification.
* A square root of an element of
  T need not lie in T even if
  integral. The assertion in
  (24.2) for nonmaximal orders
  is deliberately limited to
  square roots lying in T.
  A generator of a principal
  integral ideal of T belongs
  to T, which is sufficient
  for the ideal nonprincipality
  deductions. Only in the
  maximal order is the root
  condition automatic.
* The multiplier-order calculation
  uses the monic polynomial
  Q(X)=(-1)^k H(-X), whose constant
  term is m^2 and derivative is
  D_n. Its conductor is an
  invertible S-ideal, not
  necessarily a square. An
  integral square-root ideal,
  when assumed, is invertible
  because its square is
  invertible. No unrestricted
  ideal factorization in R
  or S is assumed.
* The dimension (25.1) is a
  dimension of order unit
  classes under the established
  basis. The exact real-signature
  rank and nontrivial dyadic
  constraints justify it. The
  dimension lost upon extension
  to the maximal order is
  retained in (25.4). A
  maximal-order principal
  square-root ideal cannot
  follow from an order
  principal test alone.
* In (26.5) the irreducible
  factor degree of the residual
  polynomial and the reduced
  slope denominator both divide
  their appropriate local
  invariants. Odd multiplicity
  then forces an odd ideal
  valuation only for an odd
  slope numerator. The
  converse in (26.6) is
  only a sufficient test
  using even numerators.
* The exponent-two polygon is
  determined by the first
  valuation-one coefficient
  below r. Case B has degree
  odd and integral valuation
  two. Case C has degree
  even, denominator b and
  possibly a double residual
  root. Its three degree
  patterns are all retained,
  and the field discriminant
  criterion does not confuse
  polynomial and field
  discriminants. Unit-valued
  local factors outside
  F_q do not enter its
  discriminant calculations.
* In (27.1) the unit residue
  is rational at all nonunit
  primes of beta. Multiplication
  with the ideal exponents
  supplies exactly the
  rational Jacobi denominator.
  At odd ramification (27.2)
  uses the leading unit of
  the element norm after
  removing a square, not
  the zero residue of beta.
  At even ramification the
  same norm sign does not
  recover the character.
  Formula (27.3) retains
  the sign (-1)^{k+r}
  and the coefficient h_r
  rather than silently
  reusing h_1.
* The rank statements
  are lower bounds; none
  supplies an impossible
  upper bound on actual
  class numbers. A possible
  large or even class group
  is not a contradiction.

These are internal symbolic
checks of written arguments.
All final statements remain
**AI proof candidates pending
independent mathematical
review**. There has been
no formal or human review
of this continuation.

### 28.4. Sources, comparison, and repository closure

**[S-NP]** Michael Stoll, *p-adic
Analysis in Arithmetic Geometry*,
University of Bayreuth, winter
semester 2015/2016, print version
29 March 2020,
[author PDF](https://mathe2.uni-bayreuth.de/stoll/teaching/pAdicAnalysis-WS2015/Skript-pAdicAnalysis-pub-print.pdf).
Section 3, Theorem 3.6 and Lemmas
3.7--3.8, printed p.16. The
statements and rendered page
were opened and checked on
13 December 2026. Only the
classical Newton-polygon slope
and factorization statements
are imported; the residual
parity, multiplicity, and
square-ideal deductions of
Section 26 are proved here.

The previously verified [M-ANT]
and [M-CFT] references in Sections
12 and 20 support Dirichlet's
unit theorem, the elementary
local-field facts, and the
Hilbert class field correspondence.
[C-E] and [C-D] of Section 12
support the tame field discriminant
formula and Eisenstein maximality
used in Section 26. The class-field
applications use the ordinary
ideal class group and its quotient
by dyadic prime classes because
the extensions split at every real
place and above two.

The following repository sources,
pinned to main at the stated base,
were reopened for the comparison
and proof framework:

- [R1, field-squares, Sections 3, 5--6 and 10](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-squares.md):
  general multiplier order, derivative bound,
  interpolation and unit signatures, and
  boundary factorization. Section 24 reuses
  the general algebraic method in the
  reflection quotient; Section 18 already
  explicitly credits the original boundary
  coefficient argument.
- [R1, field supplement, Sections 3--4](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-supplement.md):
  improved full-degree interpolation
  thresholds, unit Artin/Jacobi method,
  and ramified dyadic square criterion.
  Section 23's unit-pair trace formulas
  and Section 27's odd-degree multiple-
  root leading norm calculation are
  specific to the quotient.
- [V-factorial-field](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/V-factorial-field.md):
  project claims and scope comparisons.

No priority over all published
literature is claimed. The
classical tools are distinguished
from the new specialized
deductions. No shared index,
claim registry, proof source,
other manuscript, or other
branch has been modified.
The final handoff verifies the
remote tip, the required commit
trailers, and the sole changed
path relative to main. There is
no merge, force-push, deletion,
new branch, research code,
Lean, numerical experiment,
enumeration, or counterexample
search in this research direction.
