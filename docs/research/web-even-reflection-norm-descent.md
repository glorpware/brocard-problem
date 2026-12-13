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

\[
 a_j=j(c-j)\ (1\le j\le k),\quad
 G(X)=\prod_{j=1}^{2k}(X-j)+1,\quad
 H(Y)=\prod_{j=1}^k(Y-a_j)+(-1)^k.
 \tag{1.1}
\]

Put N=n!+1. For a root alpha of G define

\[
 \beta=\alpha(c-\alpha),\quad L=\mathbb Q(\beta),\quad
 K=\mathbb Q(\alpha),\quad d=c^2-4\beta.
 \tag{1.2}
\]

The fields are totally real, [L:Q]=k, [K:L]=2, and K=L(sqrt(d)).
All ideal valuations are normalized at a local uniformizer and concern
maximal orders unless explicitly stated otherwise. Define

\[
 A_k=(2k-1)!!,\quad T_k=A_k^2+(-4)^k,\quad
 D_n=\frac{n!}{n+1}\sum_{j=1}^n\frac1j=|H'(0)|\in\mathbb Z.
 \tag{1.3}
\]

Let C(L;2) be the ordinary ideal class group modulo the subgroup generated
by the classes of primes above 2, and let
r_2(L;2)=dim over F_2 of C(L;2)/2C(L;2).

### Theorem A: the reflection discriminant

One has

\[
 G(X)=(-1)^kH(X(c-X)),\quad
 N_{K/L}(\alpha)=\beta,\quad N_{L/\mathbb Q}(\beta)=N,
 \tag{1.4}
\]

\[
 N_{L/\mathbb Q}(d)=T_k,\qquad
 \operatorname{disc}(G)=T_k\operatorname{disc}(H)^2.
 \tag{1.5}
\]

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

\[
 \boxed{\gcd(N,D_n)=1,\quad r_2(L;2)=0
 \quad\Longrightarrow\quad n!+1\text{ is not a square}.}
 \tag{1.6}
\]

More generally, for every n>=6 congruent to 6 modulo 8, the conclusion
follows from gcd(N,D_n)=1, r_2(L;2)=0, and beta nonsquare in L.

For n=2 modulo 8 put U_j=beta-a_j and

\[
 \gamma_r=\beta U_{2r}U_{2r+1},\qquad
 1\le r\le(k-1)/2.
 \tag{1.7}
\]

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

\[
 N_{L/\mathbb Q}(\beta-a_j)=(-1)^kH(a_j)=1.
 \tag{2.1}
\]

### 2.2 Real root positions

Put B_s=prod_{i=1}^s(i-1/2), B_0=1. At j+1/2 the absolute unshifted
factorial product is B_j B_{2k-j}. Its consecutive ratio is
(j+1/2)/(2k-j-1/2), so the minimum is B_k^2>=B_3^2=225/64>1.
Adding one preserves the alternating half-integer signs. Hence G has
one root alpha_j in each (j-1/2,j+1/2), and

\[
 \alpha_j>j\quad(j\text{ odd}),\qquad
 \alpha_j<j\quad(j\text{ even}).
 \tag{2.2}
\]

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

\[
 \operatorname{disc}(G)
 =N_{L/\mathbb Q}(d)\operatorname{disc}(H)^2.
\]

Moreover

\[
 N_{L/\mathbb Q}(d)=4^kH(c^2/4)
 =\prod_{j=1}^k(c-2j)^2+(-4)^k=T_k.
 \tag{3.1}
\]

These are polynomial discriminants; field discriminants require order
indices.

For k=3,4, respectively,

\[
 12^2<15^2-4^3<13^2,\qquad
 106^2<105^2+4^4<107^2.
\]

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

\[
 \mathfrak d_{K/L}
 =\prod_{v_{\mathfrak p}(d)\ {\rm odd}}\mathfrak p.
 \tag{3.2}
\]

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

\[
 \gcd(N,T_k)=
 \gcd\bigl(N,\ 1+(-1)^k(4^k k!)^2\bigr),
 \tag{3.3}
\]

obtained by multiplying T_k by (2^k k!)^2 and using N-1=2^k k!A_k.

If a prime of L above p<=n has residue degree one, it is inert in K/L.
Otherwise alpha would reduce to t in F_p, but G(t)=1 because the nodes
1,...,n include all residues modulo p. This again is independent of
Brownness.


## 4. The quotient squareclass at two

Each a_j is even. Set e_1=sum a_j and e_2=sum_{i<j}a_i a_j. Then

\[
 e_1=k(k+1)(2k+1)/3,\qquad 4\mid e_2,
\]
\[
 H(Y)\equiv Y^k-e_1Y^{k-1}+e_2Y^{k-2}+(-1)^k\pmod8.
 \tag{4.1}
\]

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

\[
\begin{array}{c|cc}
k&e_1\bmod8&e_2\bmod8\\ \hline
4s+1&2+4s&4s\\
4s+3&4(s+1)&4(s+1).
\end{array}
\]

Expansion at zeta gives

\[
 \beta\equiv
 \begin{cases}
 \zeta+2+4s(1+\zeta^{-1}) &(k=4s+1),\\
 \zeta+4(s+1)(1+\zeta^{-1}) &(k=4s+3)
 \end{cases}\pmod8.
 \tag{4.2}
\]

To check the first line put beta=zeta+2+4t. Multiplying H(beta)=0
by zeta gives, modulo eight,

\[
 4kt+(2k-e_1)+(4\binom{k}{2}+e_2)\zeta^{-1}=0.
\]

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

\[
 H(\zeta)\equiv2-e_1\zeta^{-1}.
 \tag{4.3}
\]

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

\[
 a_j+a_{j+1}=2k+8r(k-r)\equiv2\pmod8,\qquad 8\mid a_j a_{j+1}.
\]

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

\[
 (\alpha+t)^2=\alpha(c+2t)
\]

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

\[
 j(c-j)=(euv)^2.
 \tag{5.1}
\]

Conversely, if j(c-j) is square, divide j and c-j by their gcd.
The resulting positive coprime factors are r^2 and s^2. The odd
integer r^2+s^2>1 divides c. Every prime q dividing it is odd and
does not divide rs, so -1 is a square modulo q. A square root of
-1 has multiplicative order four; hence q=1 modulo four.
This proves the equivalence.

### 5.2 A square node prevents beta from being square when n>=160

Suppose beta is square in L. Its integral square root generates L,
so its monic minimal polynomial V has degree k and

\[
 H(Z^2)=(-1)^k V(Z)V(-Z).
 \tag{5.2}
\]

The roots of V are epsilon_i sqrt(beta_i), with one sign epsilon_i
for each conjugate. If a_j=t^2, with t a positive integer, then
H(t^2)=(-1)^k, and (5.2) forces

\[
 |V(t)|=|V(-t)|=1.
 \tag{5.3}
\]

We show that one of these absolute values is larger than one.

At alpha_j the unshifted product has absolute value one. From its
half-integer window,

\[
 |\alpha_j-j|
 <\frac1{B_{j-1}B_{2k-j}}
 \le\frac1{B_{k-1}B_k}.
\]

The last inequality follows by consecutive ratios; the smallest product
with total index 2k-1 is the central one. Since j<=k and alpha_j lies
in its window,

\[
 |\beta_j-a_j|
 =|\alpha_j-j|\,|c-\alpha_j-j|
 <\frac{2k}{B_{k-1}B_k}.
 \tag{5.4}
\]

All beta_i and a_j lie strictly between 0 and c^2/4 by Section 2.
For i!=j,

\[
 |-\epsilon_jt-\epsilon_i\sqrt{\beta_i}|
 \ge |t-\sqrt{\beta_i}|
 =\frac{|a_j-\beta_i|}{t+\sqrt{\beta_i}}
 >\frac{|a_j-\beta_i|}{c}.
\]

The jth factor is t+sqrt(beta_j)>sqrt n because a_j>=a_1=n.
Moreover H(a_j)=(-1)^k implies
prod_{i!=j}|a_j-beta_i|=1/|a_j-beta_j|. Hence

\[
 |V(-\epsilon_jt)|
 >\frac{\sqrt n}{c^{k-1}|\beta_j-a_j|}
 >\frac{\sqrt n\,B_{k-1}B_k}{2k\,c^{k-1}}.
 \tag{5.5}
\]

Using B_r>=r!/2^r gives

\[
 |V(-\epsilon_jt)|
 >\frac{\sqrt n\,((k-1)!)^2}{4^k c^{k-1}}
 >\frac{\sqrt n}{4}
   \left(\frac{(k-1)^2}{36c}\right)^{k-1}.
 \tag{5.6}
\]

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

\[
 E=L(u,v)=K(u,\sqrt\beta).
 \tag{6.1}
\]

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

\[
 N_{L/\mathbb Q}(\beta/d)=m^2/T_k
\]

equal to a rational square, contrary to Theorem A. Thus C_4 is
impossible. The nonsquare alternatives in Theorem B force D_4,
proving Theorem C. Also,

\[
 N=m^2\quad\Longrightarrow\quad
 \bigl(\beta\in K^{\times2}\iff\beta\in L^{\times2}\bigr).
 \tag{6.2}
\]

The Brown norm hypothesis is essential to this last statement and
to the exclusion of C_4; neither has been asserted for arbitrary n.

## 7. The derivative gate and the class-group criterion

Differentiating the reflection identity at zero gives

\[
 H'(0)=(-1)^{k-1}\frac{n!}{c}\sum_{j=1}^n\frac1j.
 \tag{7.1}
\]

This proves the integrality of D_n. Suppose gcd(N,D_n)=1.
Every p|N exceeds n, and zero is a simple root of H modulo p.
Coprime Hensel factorization gives exactly one local factor on which
beta is nonunit: a linear factor over Q_p. The other factors have
unit beta. If b is this root, expansion at zero gives

\[
 H(0)=-b\bigl(H'(0)+bQ(b)\bigr),
\]

with Q p-integral and the parenthesis a unit. Hence v_p(b)=v_p(N).
If N=m^2, every prime-ideal valuation of beta is even, and

\[
 (\beta)=J^2,\qquad N_{L/\mathbb Q}(J)=m.
 \tag{7.2}
\]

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

\[
 H(Y)=(-1)^k(A(Y)^2-YB(Y)^2),
 \tag{8.1}
\]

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

\[
 A(0)^2=N,\qquad
 A(a_j)^2-a_jB(a_j)^2=1\quad(1\le j\le k).
 \tag{8.2}
\]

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

\[
 v_p(N)=2a,\qquad v_p(\mathcal H_n)=2,\qquad a\ge1.
 \tag{9.1}
\]

Then L tensor Q_p is Q_p times a totally ramified field of degree k-1.
The valuations of beta in these components, normalized separately,
are 2a-1 and 1. In particular (beta) is not an ideal square.
For every a,

\[
 v_p(\operatorname{Disc}L)=k-2,\quad
 v_p(\operatorname{disc}H)=k,\quad
 v_p[\mathcal O_L:\mathbb Z[\beta]]=1.
 \tag{9.2}
\]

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

\[
 \prod_{j=1}^k(Y+j^2)=Y^k-(-1)^k,\qquad H(Y)=Y^k\pmod p.
 \tag{9.3}
\]

Equation (7.1) gives v_p H'(0)=1. Set r=2a-1. The polynomial

\[
 J(Z)=H(p^r Z)/p^{2a}
\]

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

\[
 \operatorname{disc}H=\operatorname{disc}Q\cdot Q(b)^2,\qquad
 Q(b)=H'(b)
\]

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

\[
 d=p^2(1-4b/p^2)
\]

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

\[
 \mathcal H_{p-1}\equiv
 -p\sum_{j=1}^{(p-1)/2}j^{-2}\pmod{p^2}.
\]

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

\[
 N_{K/L}(U)=\prod_{j=1}^k(\beta-a_j)=(-1)^{k+1}.
 \tag{10.1}
\]

The elements

\[
 b=U+\sigma(U),\qquad
 w=(U-\sigma(U))/(2\alpha-c)
\]

belong to Z[beta]. An invariant integer polynomial under X -> c-X
is an integer polynomial in X(c-X), by removing its highest even
term successively. The difference of a polynomial at X and c-X
is divisible by 2X-c over Z[X], and the quotient is invariant.
These facts prove the membership assertions. They give

\[
 b^2-dw^2=4(-1)^{k+1}.
 \tag{10.2}
\]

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

\[
 \deg A\le(k-1)/2,\quad B\text{ monic of degree }(k-1)/2,
\]
\[
 A(Y)^2-YB(Y)^2
 =1-\prod_{j=1}^k(Y-j(n+1-j)).
 \tag{11.1}
\]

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

\[
 \bar G(X)=(X^p-X)^{2k/p}+1
          =\big((X^p-X)^{2h}+1\big)^{p^{a-1}}. \tag{14.1}
\]

The inner polynomial is squarefree: its derivative is
-2h (X^p-X)^{2h-1}, and its roots have X^p-X nonzero.
Every root of bar G thus has odd multiplicity p^{a-1}.

Choose i in F_{p^2} with i^2=-1. Since p=3 mod 4,
i does not lie in F_p and i^p=-i. For x in F_p put

\[
 A_x=\frac{1+x+i}{2},\qquad b_x=A_x(1-A_x)
             =\frac{2-x^2-2ix}{4}. \tag{14.2}
\]

Here A_x^p-A_x=-i and k/p is odd. Hence bar G(A_x)=0.
As c=1 in F_p, the exact reflection identity (1.4) gives
bar H(b_x)=0. The derivative of the substitution X(1-X)
at A_x is -x-i, which is nonzero. The multiplicity of b_x
as a root of bar H is therefore exactly p^{a-1}.
For nonzero x, b_x lies outside F_p, and b_x^p=b_{-x}.
These are distinct quadratic orbits, indexed by the unordered
pairs {x,-x} of nonzero residues.

The field norm of b_x down to F_p is

\[
 N_{\mathbb F_{p^2}/\mathbb F_p}(b_x)
       =\frac{x^4+4}{16}. \tag{14.3}
\]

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

\[
 \boxed{\quad
 n=2k\ge6\ \Longrightarrow\ \beta\notin L^{\times2}
 \quad\text{and}\quad H(Y^2)\text{ is irreducible over }\mathbb Q.
 \quad} \tag{14.4}
\]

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

\[
 U_j=\beta-a_j,\qquad V_r=U_{2r}U_{2r+1},\qquad
 1\le r\le (k-1)/2.
\]

Each V_r is a totally positive unit by Section 2. Let chi
be the Legendre symbol of F_p. Set, for x in F_p,

\[
 h_0(x)=\chi(x^2+1),\qquad
 g(x)=h_0(x-1)h_0(x+1)=\chi(x^4+4),\qquad
 (-1)^{f(x)}=g(x),\quad f(x)\in\mathbb F_2.
 \tag{15.1}
\]

Here h_0 takes only the values +/-1 because -1 is nonsquare.
The function f is even, f(0)=0, and f is nonzero by
Section 14.1. All the symbols below can be computed by
reduction in F_{p^2}, because the chosen residue fields have
odd degree over it.

### 15.1. Exact local character formulas

For j between 1 and k, put t=2j-1 modulo p. We have

\[
 b_x-a_j=(A_x-j)(1-A_x-j)
       =-(A_x-j)(A_x-(1-j)).
\]

The two factors on the right, apart from -1, are
(x-t+i)/2 and (x+t+i)/2. Taking norms and then Legendre
symbols yields

\[
 \chi_{\mathbb F_{p^2}}(b_x-a_j)
       =h_0(x-t)h_0(x+t).
\]

These are nonzero units: b_x is outside F_p when x is nonzero.
For beta the formula is g(x), by (14.3). For the two indices
2r and 2r+1, multiplication gives the character

\[
 g(x-4r)g(x+4r).
\]

Equivalently, in additive squareclass notation the joint
evaluation at the chosen P_x maps

\[
 [\beta]\longmapsto f,\qquad
 [V_r]\longmapsto (T_{4r} f)(x)=f(x-4r)+f(x+4r).
 \tag{15.2}
\]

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

\[
 o_p=\min\{e\ge1:2^e\equiv 1\text{ or }-1\pmod p\}.
\]

Identify even binary functions with their coefficient
polynomials in R_p=F_2[X]/(X^p-1). Define the subalgebra

\[
 {\cal A}_p=\{F\in R_p:F(X^{-1})=F(X),\ F(1)=0\}.
\]

It has basis T_a=X^a+X^{-a}, one for each nonzero pair
{a,-a}. Indeed inversion fixes the constant coefficient
and pairs all other coefficients; the augmentation condition
F(1)=0 sets the constant coefficient to zero. The identity
of this subalgebra is

\[
 e_p=\sum_{a=1}^{p-1}X^a=\sum_{\{a,-a\}}T_a.
\]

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

\[
 {\cal A}_p\simeq
       \prod_{j=1}^{d_p/o_p}\mathbb F_{2^{o_p}}.
 \tag{15.3}
\]

This also proves o_p divides d_p. Define

\[
 R(p)=\dim_{\mathbb F_2}({\cal A}_p f).
\]

By (15.3), this rank is exactly o_p times the number of
nonzero components of f. In particular

\[
 \boxed{R(p)\ge o_p\ge\log_2(p-1),\qquad R(p)\le d_p.}
 \tag{15.4}
\]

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

\[
 a_{2r}+a_{2r+1}=2k+8r(k-r),\qquad
 8\mid a_{2r}a_{2r+1},
\]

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

\[
 {\cal A}_p^0=\{\sum_a c_a T_a:\ \sum_a c_a=0\}.
\]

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

\[
 \boxed{
 \dim(\operatorname{image} W)=
 \begin{cases}
 R(p),&k>p,\\
 R(p),&k=p,\ R(p)<d_p,\\
 d_p-1,&k=p,\ R(p)=d_p .
 \end{cases}}
 \tag{15.5}
\]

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

\[
 \boxed{n=6\bmod8,\ (\beta)=J^2
       \quad\Longrightarrow\quad r_2(L;2)\ge R(p)
       \quad(p=3\bmod4,\ p\mid k).} \tag{15.6}
\]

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

\[
 \boxed{n\ge14,\ n=6\bmod8
       \ \Longrightarrow\ r_2(L;2)\ge1,
       \quad\text{independently of }N\text{ being square}.}
 \tag{15.7}
\]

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

\[
 o_p=d_p. \tag{16.1}
\]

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

\[
 -1,\quad U_{2r}\ (1\le r\le d_p),\quad
             V_r\ (1\le r\le d_p). \tag{16.2}
\]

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

\[
 \boxed{\ \beta\notin O_L^\times L^{\times2}
       \quad\text{when }k=p=3\bmod4,\ R(p)=d_p.\ }
 \tag{16.3}
\]

This does not require a Brown assumption. If
(beta)=J^2, then [J] has exact order two in the
ordinary ideal class group: it is 2-torsion, and
if J were principal beta would be a unit times
a square, contrary to (16.3).

If N is square and gcd(N,D_n)=1, the ideal-square
condition follows from Section 7. In this case
S_L contains W and the independent class [beta],
so

\[
 r_2(L;2)\ge d_p. \tag{16.4}
\]

The earlier unconditional unit contribution is
exactly d_p-1, and no other unramified squareclasses
have been classified. Thus the correct replacement
for the old odd-order test is, in this prime-half family,

\[
 \boxed{\gcd(N,D_n)=1,\ r_2(L;2)=d_p-1
              \ \Longrightarrow\ N\text{ nonsquare}.} \tag{16.5}
\]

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

\[
 \boxed{\text{Under the hypotheses of (16.3) and the
 derivative gate, a Brown index requires all }d_p
 \text{ specified prime classes to be independent in }
 C(L;2)/2C(L;2).} \tag{16.6}
\]

In particular any nonempty product of distinct
P_x having square class in C(L;2) excludes
Brownness. This is stronger than (16.4), which
only constrains the rank of the full group.

There is a single possible nonzero relation
consistent with all the explicit unit-character
tests. It can be specified exactly. In A_p let

\[
 \ell(z)=\operatorname{Tr}_{A_p/\mathbb F_2}(z f^{-1}).
\]

Its value on every T_{4r} f is one, and its
value on f is the trace of e_p, equal to
d_p mod 2 = 1. Its kernel is the residue
image of W, a hyperplane. Since T_x is the
coordinate vector for the nonzero pair {x,-x},
the ideal

\[
 {\mathfrak B}=\prod_{\{x,-x\}}\mathfrak P_x^{\ell(T_x)}
 \tag{16.7}
\]

annihilates all unit characters in W and
has beta-character -1 whenever that
character is unramified. The functional ell
is nonzero, so the subset in (16.7) is nonempty.
Any binary relation among the specified
prime classes must have its coefficient
vector in this one-dimensional annihilator.
It follows that the following targeted test
is equivalent to failure of their independence:

\[
 [\mathfrak B]\in 2C(L;2).
\]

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

\[
 \prod_{r=1}^{d_0}\gamma_r
      =\beta^{d_0}/U_1. \tag{17.1}
\]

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

\[
 b_j=a_j-a_1=(j-1)(n-j),\quad 2\le j\le k.
\]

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

\[
 |V(-\epsilon_jt)|>
 \frac{\sqrt{n-2}}4
       \left(\frac{(k-1)^2}{36c}\right)^{k-1}>1
 \qquad(k\ge80).
\]

The last inequality follows from the same
factorial lower bound and base comparison
as in Section 5; sqrt(n-2)/4>1. This is a
contradiction. Hence U_1 is nonsquare and
(17.1) applies.

**(iii) n=10 mod 48.** Write k=24s+5. Modulo
3, c=2 and the nodes a_j equal 1 exactly
when j=1 mod 3, and are zero otherwise.
Set B=(k+1)/3=8s+2 and A=k-B. Then

\[
 \bar H(Y)=Y^A(Y-1)^B-1.
\]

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

\[
 C(X)=\frac{T'(X)+1}{p}=\frac{(XG(X))'}p
\]

is an integral monic polynomial of degree 2k.
If every coefficient of G below degree k were
divisible by p^2, then X^k would divide bar C.
The identity

\[
 T(X+1)-T(X)=pP(X+1)
\]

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

\[
 \frac{p-2}{p}\sum_{1\le i<j<p}ij
 =\frac{(p-1)(p-2)^2(3p-1)}{24}
 \equiv\frac16\pmod p.
\]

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

\[
 \boxed{v_{\mathfrak p}(\beta)=1,\quad
       e_{\mathfrak p}>k/2,\quad f_{\mathfrak p}=1.}
 \tag{18.1}
\]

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

\[
 e=k-j_0,\qquad 0\le j_0<k/2. \tag{18.2}
\]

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

\[
 \begin{aligned}
 v_p(\operatorname{Disc}L)&=k-2,\\
 v_p(\operatorname{disc}H)&=k-2+2j_0,\\
 v_p[O_L:\mathbb Z[\beta]]&=j_0.
 \end{aligned} \tag{18.3}
\]

Also T_k=4^k H(p^2/4) has valuation two:
its constant term has that valuation,
and all nonconstant nonleading terms
have valuation at least three while
the leading term has valuation 2k>=6.
Using (1.5) and the two upper field
degrees, we obtain

\[
 \begin{aligned}
 v_p(\operatorname{Disc}K)&=n-2,\\
 v_p(\operatorname{disc}G)&=n-2+4j_0,\\
 v_p[O_K:\mathbb Z[\alpha]]&=2j_0 .
 \end{aligned} \tag{18.4}
\]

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

\[
 A_r=a_{2r}a_{2r+1}
 =2r(2r+1)\,2(k-r)(2(k-r)+1),\qquad
 \chi(z)=\left(\frac{z}{m}\right),
 \tag{19.1}
\]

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

\[
 \boxed{\theta_{V_r V_s}([J])=\chi(A_r A_s).}
 \tag{19.2}
\]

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

\[
 \boxed{\theta_\beta([J])=\chi(D_n)\qquad(n=6\bmod8).}
 \tag{19.3}
\]

If n=2 mod 8, the same argument with beta V_r
and the unit residue A_r yields

\[
 \boxed{\theta_{\gamma_r}([J])=\chi(D_n A_r)
                  \qquad(n=2\bmod8).} \tag{19.4}
\]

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

\[
 \prod_r A_r=\prod_{j=2}^k a_j=(n-1)! .
\]

Since n!=m^2-1 is -1 modulo m, multiplying
(19.4) over r gives

\[
 \prod_r\theta_{\gamma_r}([J])
       =\chi((n-1)!)=\chi(-n).
\]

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
