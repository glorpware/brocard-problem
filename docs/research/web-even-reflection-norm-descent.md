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

