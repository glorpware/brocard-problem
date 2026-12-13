# Odd factorial polynomials: Kummer rigidity and unramified class-group obstructions

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Written mathematics and independent AI proof audits;
no human review, formal verification, research code, experiments, numerical
enumeration or counterexample searches.

The Brocard--Ramanujan conjecture remains open. This manuscript supplies an
unconditional sufficient exclusion criterion for a specified class of indices,
and a stronger necessary class-group representation under an explicit Galois
hypothesis. It does not exclude a new individual index or finite range.
The general Kummer mechanism is classical; no literature-priority claim is made.

## 0. Reservation and scope

- Key: **odd-kummer-rigidity**, extending the factorial-polynomial model of V5.64--65.
- Branch: research/web-odd-kummer-rigidity.
- Sole edited manuscript: docs/research/web-odd-kummer-rigidity.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation commit:
  [8a20a401721091c7c2ce0fb911d59c8d1dbde154](https://github.com/glorpware/brocard-problem/commit/8a20a401721091c7c2ce0fb911d59c8d1dbde154).
- Reserved question: classify multiplicative square relations among the
  **conjugate roots** of the odd factorial polynomial in its splitting field,
  assuming its root-permutation group contains the alternating group.
- Method: binary permutation modules, quadratic descent by odd-degree norms,
  the Kummer pairing, and local ramification. The resulting unramified
  extensions give the class-group consequences below.

This concerns conjugate roots, not the shifted units alpha-j in one root field.
It is distinct from the active quadratic-order class-group-exponent manuscript:
the fields here have degree n and, under the group hypothesis, n! or n!/2;
the obstruction concerns a specific binary Galois module, not a large cyclic
conductor subgroup.

Ordinary integer abc is a standing project hypothesis but **is not used**.
No announced statement, GRH, finite search or numerical abc constant is used.
The hypothesis that the factorial polynomial's Galois group contains A_n is
retained wherever needed; it is not asserted uniformly.

## 1. Definitions and principal results

For odd n>=9 define

\[
Q_n(X)=\prod_{j=1}^{n}(X-j),\quad
g_n(X)=Q_n(X)-1,\quad f_n(Y)=g_n(Y^2),\quad N_n=n!+1.
\tag{1.1}
\]

Let alpha_1,...,alpha_n be the roots of g_n, and put

\[
K_n=\mathbb Q(\alpha_1),\quad
L_n=\mathbb Q(\alpha_1,\ldots,\alpha_n),\quad
M_n=L_n(\sqrt{\alpha_1},\ldots,\sqrt{\alpha_n}).
\tag{1.2}
\]

All root fields are conjugate and hence isomorphic. Section 2 proves, without
any Brown hypothesis, that g_n and f_n are irreducible, all alpha_i are
positive, and alpha_1 is not a square in K_n. Thus [K_n:Q]=n.

Write the harmonic number in lowest terms as

\[
H_n=\sum_{j=1}^{n}\frac1j=\frac{a_n}{b_n},
\qquad a_n,b_n>0,\quad\gcd(a_n,b_n)=1.
\tag{1.3}
\]

For a number field F, define

\[
C(F;2)=\operatorname{Cl}(F)/
 \left\langle[\mathfrak p]:\mathfrak p\mid2\right\rangle,\qquad
r_2(F;2)=\dim_{\mathbb F_2} C(F;2)/2C(F;2).
\tag{1.4}
\]

Here Cl(F) is the ordinary ideal class group. C(F;2) kills the classes of
prime ideals above 2; it does **not** denote the 2-primary subgroup.
Equivalently it is the ideal class group of O_F[1/2]. These groups are finite.

### Theorem A: an unconditional exclusion criterion

For every n>=15 with n congruent to 7 modulo 8,

\[
\boxed{\gcd(N_n,a_n)=1,\quad r_2(K_n;2)=0
\quad\Longrightarrow\quad N_n\text{ is not a square}.}
\tag{1.5}
\]

Equivalently, a Brown index in this residue class satisfying the stated
coprimality condition forces a quotient

\[
C(K_n;2)\twoheadrightarrow\mathbb Z/2\mathbb Z.
\tag{1.6}
\]

No Galois-group hypothesis is needed. The class-group parity condition
has not been established uniformly for the relevant root fields.

### Theorem B: exact Kummer rigidity under alternating containment

Suppose n>=9 is odd, N_n=m^2, and, in its natural action on the roots,

\[
A_n\subseteq G_n:=\operatorname{Gal}(L_n/\mathbb Q)\subseteq S_n.
\tag{1.7}
\]

Define the relation space and the even-coordinate space by

\[
R_n=\left\{e\in\mathbb F_2^n:
 \prod_i\alpha_i^{e_i}\in L_n^{\times2}\right\},\qquad
E_n=\left\{v\in\mathbb F_2^n:\sum_i v_i=0\right\}.
\tag{1.8}
\]

Then

\[
\boxed{R_n=\langle(1,\ldots,1)\rangle,\quad
[M_n:L_n]=2^{n-1},\quad
\operatorname{Gal}(M_n/\mathbb Q)=E_n\rtimes G_n.}
\tag{1.9}
\]

The total product m^2 is the only nonempty square relation. No product
of a proper nonempty subset of the roots is a square in L_n.
For G_n=S_n, the last group is the even signed permutation group,
also called the Weyl group of type D_n. The equality specifies its action
on the 2n roots, not just its abstract isomorphism type.

### Theorem C: a class-group module forced by a Brown index

Under Theorem B's hypotheses, additionally suppose

\[
n\equiv7\pmod8,\qquad \gcd(N_n,a_n)=1.
\tag{1.10}
\]

There is a G_n-equivariant surjection

\[
\boxed{C(L_n;2)/2C(L_n;2)\twoheadrightarrow E_n.}
\tag{1.11}
\]

Consequently

\[
\boxed{r_2(L_n;2)\ge n-1,\qquad
2^{n-1}\mid |C(L_n;2)|.}
\tag{1.12}
\]

An independently proved failure of this module quotient, or merely
r_2(L_n;2)<n-1, excludes an index when the other hypotheses are established.
A quotient of this form need not be a direct factor of the class group.

### Evidence and dependencies

These labels are local to this manuscript, not additions to claims.sql.

| Label | Result | Dependencies |
|---|---|---|
| OKR.1 | Positivity and irreducibility for odd n>=9 | Elementary reproof of existing V5.65 |
| OKR.2 | Theorem B, exact relation space and signed group | Brown identity and (1.7); classical framework [1,2] |
| OKR.3 | Odd ramification confined to gcd(N_n,a_n) | Brown identity; local proof |
| OKR.4 | Complete splitting above 2 for n congruent to 7 mod 8 | Reproof of the relevant part of V5.78 |
| OKR.5 | Theorem A, one-root exclusion criterion | OKR.1,3,4 and ordinary class field theory [3] |
| OKR.6 | Theorem C, localized class-group quotient | OKR.2--4 and [3] |
| OKR.7 | All-or-nothing unramified intermediate extension | OKR.2 and irreducibility of E_n |
| OKR.8 | Exact parity restrictions and their limitation | OKR.2; density statement also uses Chebotarev [3] |

All results remain AI deductions pending review. The new project consequence
is the class-group obstruction retaining dyadic splitting and the full
Galois module. Irreducibility and dyadic factorization are predecessors;
the general theory of g(Y^2) is established literature.

## 2. A self-contained factorial irreducibility lemma

This reproves the needed range of V5.65, using the root windows from
the existing field supplement [5,6]. No finite search is used.

### 2.1. Irreducibility at the integer nodes

If g_n=UV were a proper rational factorization, Gauss's lemma would give
monic U,V in Z[X] of positive degrees below n. At j=1,...,n,
U(j)V(j)=-1, so U(j)+V(j)=0. The polynomial U+V has degree below n
and n distinct zeros, so it vanishes identically. Two monic polynomials
cannot have zero sum. Thus g_n is irreducible.

### 2.2. Positive roots in short intervals

Set A_0=1 and A_r=product_{k=1}^r(k-1/8). At the endpoints around j,

\[
|Q_n(j\pm1/8)|\ge\frac18 A_{j-1}A_{n-j}.
\tag{2.1}
\]

For fixed r+s, balancing minimizes A_r A_s: if s>=r+2,

\[
\frac{A_rA_s}{A_{r+1}A_{s-1}}
=\frac{s-1/8}{r+1-1/8}>1.
\]

Since n is odd, the minimum occurs at r=s=(n-1)/2>=4.
Now A_2=105/64>1, and the next two factors exceed 2, so A_4>4.
Subsequent factors exceed 1. Therefore (2.1) is greater than 2.

The opposite signs of Q_n at the two endpoints survive subtraction
of 1. Hence there is exactly one root alpha_j in (j-1/8,j+1/8);
the n disjoint intervals exhaust the degree. Every root is positive
and simple. Also alpha_1>1, since g_n(1)=-1 and Q_n(1+1/8)>1:
the latter has n-1 negative factors, an even number.

### 2.3. Substitution of a square

Let beta^2=alpha_1. Its degree over Q is n or 2n. If it were n, its
monic minimal polynomial U would be integral and its roots would
choose one square root of each alpha_j. Thus

\[
U(Y)=\prod_{j=1}^{n}(Y-\epsilon_j\sqrt{\alpha_j}),\quad
\epsilon_j\in\{1,-1\},\qquad f_n(Y)=-U(Y)U(-Y).
\tag{2.2}
\]

Since f_n(1)=-1, we have |U(1)|=|U(-1)|=1. But at Y=-epsilon_1,
the first factor has absolute value greater than 2 and the others
have absolute values greater than sqrt(j-1/8)-1. Therefore

\[
|U(-\epsilon_1)|>
2\prod_{j=2}^{n}(\sqrt{j-1/8}-1).
\tag{2.3}
\]

Squaring positive quantities gives the fixed rational bounds

\[
\begin{aligned}
\sqrt{2-1/8}-1&>1/3,&
\sqrt{3-1/8}-1&>2/3,&
\sqrt{4-1/8}-1&>3/4,\\
\sqrt{j-1/8}-1&>1\ (j\ge5),&&
\sqrt{j-1/8}-1&>3/2\ (j\ge7).
\end{aligned}
\]

Using the last bound at j=7,8,9 makes the right side of (2.3) exceed

\[
2\cdot\frac13\cdot\frac23\cdot\frac34
 \left(\frac32\right)^3=\frac98>1.
\]

This contradiction proves that f_n is irreducible and alpha_1 is
not a square in K_n. The proof is uniform for odd n>=9; these fixed
rational inequalities do not enumerate factorial inputs.

## 3. Square relations and the exact signed group

The following general argument is a self-contained specialization of
Cohen--Stothers [1] and ordinary Kummer theory [2].

Let g be monic, separable and irreducible of odd degree n>=5 over Q.
Assume g(Y^2) is irreducible, its nonzero root product is q^2 in Q,
and its root-permutation group G contains A_n. Write L for its
splitting field, M=L(sqrt(alpha_i)), V=F_2^n, T=<1>, and
E={v:sum v_i=0}.

### 3.1. Invariant-subspace dichotomy

Any A_n-invariant subspace containing a nonconstant vector contains E.
Choose two coordinates with the same bit and a third with the opposite
bit. Adding the vector to its translate by a 3-cycle produces a
weight-two vector. The group A_n is transitive on unordered pairs:
an odd permutation taking one pair to another can be made even by a
transposition in the complement of the target pair. Thus all e_i+e_j
belong to the subspace, and these span E.

The square-relation space R is G-invariant and contains 1 because
the total product is q^2. Since n is odd, 1 is not in E. Hence

\[
R=T\quad\text{or}\quad R=V.
\tag{3.1}
\]

### 3.2. A square root cannot lie in L

Fix alpha=alpha_1 and K=Q(alpha). Irreducibility of g(Y^2) makes alpha
a nonsquare in K. If it were square in L, then K(sqrt(alpha))/K
would be a nontrivial quadratic subextension of L/K.

For G=A_n the root stabilizer is A_{n-1}. It has no quotient of
order two, since it is generated by 3-cycles. This includes A_4;
no simplicity assertion about A_4 is needed.

For G=S_n the stabilizer S_{n-1} has just one nontrivial homomorphism
to a group of order two: its conjugate transpositions generate the
group, so that homomorphism is the sign. Put

\[
d=\operatorname{disc}(g),\quad
\delta=\prod_{i<j}(\alpha_i-\alpha_j),\quad \delta^2=d.
\]

The Vandermonde delta transforms by the sign and is not fixed by
the root stabilizer. The unique quadratic extension of K inside L
is therefore K(sqrt(d)). Moreover d is not a rational square because
G=S_n. Thus alpha=d gamma^2 for some gamma in K^*. Taking norms gives

\[
q^2=d^n N_{K/\mathbb Q}(\gamma)^2.
\tag{3.2}
\]

Since n is odd, this would make d a rational square, a contradiction.
Consequently alpha is a nonsquare in L in both cases. The alternative
R=V in (3.1) is impossible, and R=T.

### 3.3. Direct proof of the Kummer pairing

Choose beta_i^2=alpha_i. Each element of Gal(M/L) has a unique sign
vector w in V, defined by sigma(beta_i)=(-1)^{w_i} beta_i.
Let W be the image of this injective homomorphism. For e in V set
beta_e=product beta_i^{e_i}. Then

\[
\begin{aligned}
e\in W^\perp
&\Longleftrightarrow \beta_e\text{ is fixed by }\operatorname{Gal}(M/L)\\
&\Longleftrightarrow \beta_e\in L\\
&\Longleftrightarrow \prod_i\alpha_i^{e_i}\in L^{\times2}
\Longleftrightarrow e\in R.
\end{aligned}
\tag{3.3}
\]

A square root of a square a^2 is a or -a, justifying the third
equivalence. Finite-dimensional duality gives W=R^\perp=E.
Thus [M:L]=2^{n-1}, with no unproved independence assumption.

### 3.4. Equality of the whole group

The action on the roots plus-or-minus beta_i embeds Gal(M/Q) in
V semidirect G. The product of the beta_i is q or -q, hence rational,
so every occurring sign vector has even sum. Therefore

\[
\operatorname{Gal}(M/\mathbb Q)\subseteq E\rtimes G.
\]

Restriction onto G is surjective and its kernel is all of E by
(3.3). Equality follows by orders. We have not assumed that an
arbitrary abstract group extension splits.

For g=g_n the root product is (-1)^n g_n(0)=N_n.
Section 2 supplies irreducibility, proving Theorem B.

## 4. Where the radical extensions can ramify

Assume n>=9 is odd and N_n=m^2. The arguments apply both in K_n
for its distinguished root and in L_n for every root.

### 4.1. The harmonic numerator and odd primes

Differentiation at zero gives

\[
g_n(0)=-m^2,\qquad g_n'(0)=n!H_n=n!\frac{a_n}{b_n}.
\tag{4.1}
\]

The denominator b_n divides lcm(1,...,n). Every prime p dividing m
is greater than n, because N_n is 1 modulo every prime through n.

If p does not divide m, all roots are p-adic units at every prime
above p: they are integral and their product m^2 is a unit.
Suppose p divides m but not a_n. Then p>n and g_n'(0) is a p-adic
unit. Hensel lifting gives a root r in p Z_p. Writing

\[
g_n(X)=-m^2+c_1X+X^2A(X),\qquad c_1\in\mathbb Z_p^\times,
\]

we get r(c_1+rA(r))=m^2 and v_p(r)=2v_p(m).
Factor g_n=(X-r)h over Z_p. The polynomial h is monic with unit
constant term, so all its roots are units in every finite extension
of Q_p. Thus any root with positive valuation equals this same
rational p-adic root r. In a completion F of K_n or L_n,

\[
v_F(r)=e(F/\mathbb Q_p)\,2v_p(m),
\tag{4.2}
\]

which is even. This includes ramified base fields.

Over odd residue characteristic, an element of even valuation is a
square power of a uniformizer times a unit. Adjoining its square root
is trivial or unramified: X^2-u has separable reduction, and its
factors lift. Composita of unramified local extensions are unramified.
Therefore

\[
\boxed{\text{Odd ramification in }M_n/L_n
\text{ is confined to primes over }\gcd(N_n,a_n).}
\tag{4.3}
\]

The same assertion holds for K_n(sqrt(alpha_1))/K_n.
Membership in this exceptional set does not assert actual ramification.
A square norm alone does not guarantee even ideal valuations; the
derivative condition is essential to the proof.

### 4.2. Complete splitting above two

Let n+1=8k. Here is a short reproof of V5.78's relevant conclusion [6].
Every alpha-j, 1<=j<=n, is a global algebraic unit because their
product is 1. The derivative of
Q_4(X)=(X-1)(X-2)(X-3)(X-4) has even coefficients, so

\[
Q_4(X-4)\equiv Q_4(X)\pmod8,\qquad
Q_8(X)\equiv Q_4(X)^2\pmod8.
\tag{4.4}
\]

Every block of eight factors has the same reduction modulo 8.
Hence Q_{8k}(X) is congruent to Q_4(X)^{2k} modulo 8.
At a root alpha of g_n,

\[
\alpha\equiv\alpha-8k=Q_{8k}(\alpha)
\equiv Q_4(\alpha)^{2k}\pmod{8\mathcal O}.
\tag{4.5}
\]

Here O is the integers of K_n or L_n. The element v=Q_4(alpha)^k
is a global unit. In any dyadic completion F, alpha/v^2 lies in
1+8 O_F and is a square: apply strong Hensel to X^2-alpha/v^2
at 1, whose value has valuation at least 3v_F(2), strictly greater
than twice the derivative valuation.

Thus alpha is an actual square in every dyadic completion. Every
prime above 2 splits completely in both K_n(sqrt(alpha_1))/K_n
and M_n/L_n. This works over arbitrarily ramified dyadic fields.
In fact (4.5) itself requires no Brown hypothesis.

### 4.3. Infinite places

All conjugate roots are positive by Section 2. Hence alpha_1 is
totally positive in K_n, K_n(sqrt(alpha_1)) is totally real, and
the splitting fields L_n and M_n are totally real as well.
Every real place of the base splits in the respective extension.

## 5. Class-field consequences

We use the ordinary Hilbert class field theorem in this precise form:
a finite abelian extension unramified at every finite place, with
all real places split, receives a surjective Artin map from the
ordinary ideal class group. The class of a prime which splits
completely maps to the identity. See [3, Theorem 0.4 and Example V.3.9].

### 5.1. The one-root obstruction without a Galois hypothesis

Suppose n>=15, n congruent to 7 modulo 8, N_n=m^2, and gcd(N_n,a_n)=1.
Section 2 proves that K_n(sqrt(alpha_1))/K_n is a nontrivial quadratic
extension. Section 4 makes it unramified at every finite place, split
at every real place, and split at every prime above 2. Artin
reciprocity therefore factors as

\[
C(K_n;2)\twoheadrightarrow
\operatorname{Gal}(K_n(\sqrt{\alpha_1})/K_n)
\cong\mathbb Z/2\mathbb Z.
\tag{5.1}
\]

This proves (1.6); its contrapositive is Theorem A. For a finite
abelian group, r_2=0 is equivalent to the order being odd.
No assumption about Gal(L_n/Q) has entered.

Existing V5.76 already gives ordinary class-group consequences under
a square-ideal hypothesis in a different range. The present assertion
retains splitting at 2 by passing to C(K_n;2), then connects it to
the full splitting-field module. It is not a claim that class groups
were previously absent from the factorial-polynomial model.

### 5.2. Amplification over the splitting field

Add hypothesis (1.7). Theorem B identifies Gal(M_n/L_n) with E_n.
The local proof makes this elementary abelian extension everywhere
unramified and completely split at every prime above 2. Thus

\[
C(L_n;2)\twoheadrightarrow E_n.
\tag{5.2}
\]

Since E_n has exponent two, this factors through C(L_n;2)/2C(L_n;2).
It is G_n-equivariant: the Artin symbol at a conjugate prime is the
conjugate of the original symbol, directly from Frobenius on residues.
Dyadic prime classes form a stable subgroup. Conjugation on the
abelian relative Galois group is independent of the chosen lift
of an element of G_n. Theorem C follows.

For odd n, E_n is irreducible under A_n: a nonzero vector of E_n
cannot be constant, and Section 3.1 generates all of E_n.
Thus (5.2) requires a specific irreducible quotient, more information
than a bound on the total number of even class factors.

Neither (5.1) nor (5.2) asserts a direct factor of the class group.
Cyclic factors of order four or higher can contribute to a quotient
of exponent two.

## 6. An all-or-nothing ramification theorem

Assume Theorem B's hypotheses, without imposing the harmonic
coprimality or the residue class in Theorem C.

For a rational prime p, let I_p be the subgroup of Gal(M_n/L_n)=E_n
generated by the **relative** inertia groups at all primes of M_n
above p. Conjugation by Gal(M_n/Q) permutes these groups; its action
on E_n factors through G_n. Thus I_p is a G_n-invariant subspace.
Irreducibility of E_n gives

\[
I_p=0\quad\text{or}\quad I_p=E_n.
\tag{6.1}
\]

If p ramifies anywhere in M_n/L_n, the second alternative holds.
An intermediate extension F/L_n is unramified at every prime above p
only if Gal(M_n/F) contains all those inertia groups. Equation (6.1)
then forces F=L_n.

We have therefore proved:

> If a rational prime ramifies anywhere in M_n/L_n, every nontrivial
> intermediate extension ramifies at some prime above that same prime.

In particular M_n/L_n is either everywhere unramified, or it contains
no nontrivial everywhere-unramified intermediate extension. Its
intersection with the ordinary Hilbert class field of L_n is L_n
or all of M_n.

This identifies a limitation of (4.3). One cannot subtract the number
of exceptional rational primes from n-1 and assert that the remaining
dimensions give an unramified class-group quotient. The conjugates
of one nonzero inertia element already generate E_n. Conversely,
a prime merely dividing gcd(N_n,a_n) has not been proved to ramify.

## 7. Local factorization and the limit of the group-only approach

Assume Theorem B. Away from primes dividing 2 N_n disc(g_n),
factorization degrees equal Frobenius cycle lengths: the irreducible
factors are the orbits of x -> x^p on the distinct residue roots.

For a permutation sigma in G_n, let C_1,...,C_c be its cycles.
A sign vector v in E_n accumulates sign
(-1)^{sum_{i in C_j}v_i} around C_j. A cycle of length d gives

| Accumulated sign | Factor degrees of f_n arising from that cycle |
|---|---|
| Positive | Two factors of degree d |
| Negative | One factor of degree 2d |

The cycle signs have positive total product. Conversely, each choice
of c signs with positive product is realized by exactly 2^{n-c}
vectors in E_n. Indeed, the c cycle-sum equations on F_2^n have
rank c, and their consistency with E_n is exactly total parity.
Hence the fiber over a fixed permutation is uniform on the
2^{c-1} permitted sign patterns.

There are no further restrictions on such patterns from the signed
group. Chebotarev [3, Theorem V.3.23] makes every resulting conjugacy
invariant pattern occur at a positive-density set of rational primes.
This holds with n fixed and primes varying. It is not a coverage
theorem for factorial indices.

Two precise consequences are:

- If g_n is irreducible modulo a good prime, Frobenius is an n-cycle.
  Its sole permitted cycle sign is positive, so f_n has two irreducible
  factors of degree n. These primes have density 1/n when G_n=S_n
  and 2/n when G_n=A_n.
- At primes where g_n splits completely, exactly k of the n roots
  may be nonsquares, with k even. For even 0<=k<=n-1, the density
  among all rational primes is

\[
\frac{\binom nk}{2^{n-1}|G_n|}.
\tag{7.1}
\]

For (7.1), count the binomial(n,k) sign vectors of weight k over
the identity and divide by the whole group order. Their union is
conjugacy invariant, so no labeling choice is assigned to a prime.
Conditional on complete splitting of g_n, these probabilities sum
to one.

The group acts transitively on the 2n roots but has no 2n-cycle.
Thus global irreducibility is compatible with reducibility modulo
every prime, as the earlier discriminant argument already indicated.

### The scalar character that cannot be assumed away

For any separable g with nonzero root product P, the product of chosen
square roots is a square root of P. The total-sign character acts
on this element. Consequently

\[
\operatorname{Gal}(g(Y^2)/\mathbb Q)
\subseteq\{\text{even sign vectors}\}
\quad\Longleftrightarrow\quad P\in\mathbb Q^{\times2}.
\tag{7.2}
\]

For g_n, this is exactly N_n=m^2. Proving that the full signed group
has an odd-sign element would already resolve that square question;
it cannot be imported as generic behavior.

The predicted even group is itself realizable. Bary-Soroker,
Ben-Porath and Matei [4, Proposition 3.1] realize it for the generic
polynomial with constant term (-1)^n B_0^2 after substituting Y^2.
This is a limitation of the group-only argument, not a construction
of Brown solutions. The class-group criterion retains additional
arithmetic information about the exact factorial polynomial.

## 8. First gap and next lemmas

### 8.1. Unconditional route

The first unproved step after Theorem A is an **independent** control
of C(K_n;2). Neither oddness of its order nor an incompatible
condition on its 2-part has been proved for a new infinite family
of the relevant indices. The harmonic coprimality condition is
also explicit, not a uniform theorem about Brown indices.

A precise sufficient next lemma is:

> Specify an infinite set S of integers n>=15, n congruent to 7
> modulo 8, and prove for every n in S that gcd(n!+1,a_n)=1 and
> |C(K_n;2)| is odd.

This would exclude S without a Galois-group assumption. It is a
research target, not a conjecture asserted to be true. A sparse
set S would still leave all other indices to be handled.

### 8.2. Amplified route

If alternating containment is established for a specified family,
one may instead rule out E_n as a quotient of
C(L_n;2)/2C(L_n;2). The sufficient numerical bound is
r_2(L_n;2)<n-1; a module obstruction could avoid bounding the whole
class-group rank.

Three obligations remain separate: prove (1.7), remove or control
the possible ramification in (4.3), and contradict the specific
class-group quotient. None is supplied uniformly here. Proving
(1.7) alone would produce an allowed signed group, not a contradiction.

An independent ideal or class-group estimate is required. Deriving
the invariant by first deciding the same radical extension would
only return to the original square question.

### 8.3. Scope boundaries

For even n the canonical polynomial is Q_n(X)+1 and satisfies
g_n(n+1-X)=g_n(X). Its roots have Galois-stable reflection pairs;
a uniform alternating/symmetric natural-action hypothesis is
inappropriate in that degree. Even indices lie outside this work.

The other three odd residue classes modulo eight are outside the
unramified class-group criterion, though Theorem B applies under
its own hypotheses. We do not assert that the harmonic exceptional
set is empty, that the relevant class groups are small, or that
alternating containment holds for every odd n.

## 9. Proof audit and status

Two independent AI passes examined the invariant-subspace argument,
root-stabilizer descent, odd norm, Kummer pairing, odd-prime valuations,
dyadic base-field ramification and ordinary-versus-narrow class groups.
The stronger mod-eight splitting and the unconditional one-root
criterion also received a separate audit. A source pass identified
the Cohen--Stothers predecessor and the realizability limitation [4].
These are not human review or formal verification.

| Potential error | Resolution retained in the proof |
|---|---|
| Square norm confused with square ideal | Derivative coprimality supplies the needed even valuations |
| Simple Q_p root does not alone classify the other roots | Factoring it off leaves unit constant term |
| Ramified base change changes valuation parity | Equation (4.2) includes the ramification index |
| Square modulo 4 confused with actual splitting | Use square modulo 8 and the strict Hensel inequality |
| Ordinary versus narrow class groups | Every real place splits by total positivity |
| Quotient confused with direct factor | Only the quotient and rank/divisibility consequences are asserted |
| Abstract extension assumed split | Equality follows inside the signed group by orders |
| Oddness omitted | It is essential in both the module and norm arguments |
| Generic signed group treated as contradiction | Equation (7.2) isolates the original square question |
| A few bad primes subtracted from rank | Section 6 shows why one nonzero inertia orbit can kill the whole unramified quotient |

Every new deduction is marked **AI mathematics pending review**.
No shared status, index or claim registration is changed.

## 10. Verified sources

[1] S. D. Cohen and W. W. Stothers, *The Galois group of f(x^r)*,
Glasgow Mathematical Journal 25 (1984), 75--91,
[DOI 10.1017/S0017089500005449](https://doi.org/10.1017/S0017089500005449).
[Official full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8CB33674D9DE174E8745EA2B2934ECC8/S0017089500005449a.pdf/galois_group_of_fxr.pdf).
The introduction and Sections 3--4, especially Lemmas 4 and 6, were
read for the radical-extension and stabilizer framework. Section 3
above provides the complete specialization needed here.

[2] J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022),
Theorem 5.30 and Remark 5.32, printed pp. 75--76.
[Official notes](https://www.jmilne.org/math/CourseNotes/FT.pdf).
These give the Kummer correspondence and pairing, reproved here
in the quadratic setting.

[3] J. S. Milne, *Class Field Theory*, version 4.03 (2020),
Theorem 0.4, Example V.3.9, and Theorem V.3.23.
[Official notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf).
The first two specify the ordinary Hilbert class field, including
real places; the last is Chebotarev. The Artin map, its splitting
criterion and compatibility with conjugation are the class-field inputs.

[4] L. Bary-Soroker, O. Ben-Porath and V. Matei,
*Probabilistic Galois Theory -- The Square Discriminant Case*,
[arXiv:2207.12493v2, Section 3, Proposition 3.1](https://arxiv.org/html/2207.12493v2).
The signed constant (-1)^n B_0^2 is retained. The source establishes
realizability in a generic square-product family, not a factorial
specialization theorem.

[5] Existing project manuscript, *Squares in the factorial field,
its orders and two group rings*, Sections 1--2 and 5--6, at the base.
[Immutable source](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-squares.md).
Predecessors include V5.65, the derivative/ideal distinction, and
ordinary class-group consequences.

[6] Existing project manuscript, *Character roots, factorial bounds
and local factors at two*, Sections 3--4, at the base.
[Immutable source](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-supplement.md).
The root windows and V5.78's dyadic splitting are reproved here.

No verified source was found proving (1.7) for every odd n in this
family. Classical results for exponential or Laguerre polynomials
are not substituted for that missing assertion.

## 11. Coordination record and handoff

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main,
the proof tree, PRO integration, relevant factorial-field notes,
all live research branch scopes, and open PR/issue lists.
The referenced local parent files ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable. The user's
explicit pure-mathematics and single-manuscript instructions govern.

All eight live PRO branches were ancestors of main with zero commits
ahead; their topic manuscripts were inspected. The following
divergent scopes were checked before and after reservation:

| Branch | Inspected tip | Distinct subject |
|---|---|---|
| research/web-A6.109 | 4933da3eac8b32943c901651fa8efdaa570feff2 | Continued-fraction returns and periods |
| research/web-E2.12 | b09ec500d770ed0b7f44f1f6fed21c8ddcc1a46b | Power-free heights and polynomial models |
| research/web-factorial-order-exponent | 4b6892d3ce6e1eaaef3756f0fa1315e20c99004e | Cyclic conductor subgroups in quadratic orders |
| research/wilson-smooth-density-2026-12-13 | b343e9abaa7a11ac0b895a21a161ffdc16cebe3b | Wilson valuation lattices and smooth gaps |

The branch was absent before creation and was created from the
live main tip in Section 0. Its reservation was immediately committed,
pushed, verified, and followed by a collision check.
A further check during proof development found no competing scope,
main unchanged, and no open PRs. The initial open issue list was empty.
The final check before publication again found the same branch tips,
main unchanged, and no open PRs. Independent AI audits, including a final
adversarial reading of the integrated manuscript, found no mathematical
error; these audits do not replace human review.

Only this manuscript is edited. Shared indexes, the claims database,
main and other branches are outside this change. The next work is
the explicit class-group or module lemma in Section 8. The general
Brocard classification is not claimed.


---

## 12. Continuation: localization at many primes and amplification of independent class-group characters

**13 December 2026; GPT-6.2, commit model identifier gpt-6.2-sol-web.**
New written AI deductions pending independent review. Sections 1--11 are
retained as the earlier investigation. No Lean, research code, experiments,
numerical enumeration, or counterexample search. No abc, GRH, announcement,
or finite Brocard search is used. The factorial sign input is the existing
reviewed written deduction V5.73, not a new empirical assertion. The
general amplification theorem in Section 12.6 does not use V5.73 or any
factorial-specific theorem.

The previous unramified criterion applied to n congruent to 7 modulo 8.
This continuation removes that restriction by twisting a root by explicitly
chosen totally positive units. It also retains complete splitting at a
growing set of small rational primes. The key new ingredient is a finite
multiplicative rigidity lemma obtained by powering explicit Pell units in
a finite residue ring. It establishes the existence of a detecting Artin
character without assuming independence of shifted-unit squareclasses.

### 12.1. Statements, assumptions, and exact arithmetic scope

Retain g_n, K=K_n, L=L_n, N=n!+1, and H_n=a_n/b_n from Sections 1--5.
Take n odd, n>=401, and write O_K for the maximal order of K.
The main factorial results in this continuation assume the **ideal-square
condition**

\[
(\alpha)=J^2\quad\text{in }\mathcal O_K
\tag{12.1}
\]

for an integral ideal J. Taking absolute norms implies N=m^2 and N(J)=m
for a positive integer m. Thus (12.1) implies Brownness, but Brownness
does not by itself imply (12.1). Section 4.1 proves (12.1) whenever
N=m^2 and gcd(N,a_n)=1. This is a sufficient condition, not an
equivalence. The results below also apply to square ideals with nontrivial
harmonic gcd.

For any finite set S of rational primes containing 2, put

\[
C(F;S)=\operatorname{Cl}(F)/
\langle[\mathfrak p]:\mathfrak p\mid p,\ p\in S\rangle,
\qquad
r(F;S)=\dim_{\mathbb F_2}C(F;S)/2C(F;S).
\]

The prime-ideal classes are killed, not merely restricted to odd order.
These groups classify ordinary unramified abelian extensions with complete
splitting at every prime above S; in particular, in the totally real
fields used here every real place must also split.

Put

\[
P=\prod_{p\in S,\ p\ne2}p,\qquad t=4P,\qquad
B_S=256\prod_{p\in S,\ p\ne2}(2p),\qquad
T_S=(8t+2)^{B_S}.
\tag{12.2}
\]

All products over an empty set equal 1. The following are the new
local manuscript labels; no shared claim IDs are registered.

**OKR.9 (finite localization theorem).** Assume (12.1), n odd,
n>=401, and n>=T_S. Then every prime of S is at most n, and

\[
\boxed{
C(K;S)=\langle[J]\rangle\oplus C',\quad
\langle[J]\rangle\simeq\mathbb Z/2\mathbb Z,\quad r(K;S)\ge2.
}
\tag{12.3}
\]

Here [J] denotes the image of the actual square-root ideal class.
The theorem also holds for S={2} at every odd n>=401, without
the large threshold T_S. No assertion that C' has a direct factor
of order two is made. There is a biquadratic extension of K that
is everywhere unramified, totally real, and split above all p in S.

**OKR.10 (uniform moving-set consequence).** Fix 0<epsilon<1. For
all sufficiently large odd n satisfying (12.1), (12.3) holds
simultaneously as a statement for each finite set S containing 2
with

\[
\prod_{p\in S,\ p\ne2}p\le(\log n)^{1-\epsilon}.
\tag{12.4}
\]

In particular it holds for S consisting of all primes at most
y=(1-epsilon) log log n. There is no numerical asymptotic onset
asserted here; (12.2) supplies the finite sufficient test. In the
moving-set assertion, "simultaneously" means the conclusion holds
for every such S; the quadratic extensions may depend on S.
No claim is made that one common extension splits above the union
of every admissible set.

**OKR.11 (general amplification).** Let K be any totally real field
of odd degree n>=5, let L be its normal closure, and suppose the
natural Galois group G of L/Q contains A_n. For any finite set S
of rational primes containing 2, set r=r(K;S). There is a
G-equivariant surjection

\[
\boxed{
C(L;S)/2C(L;S)\twoheadrightarrow E_n^{\oplus r},
\qquad E_n=\{v\in\mathbb F_2^n:\sum v_i=0\}.
}
\tag{12.5}
\]

The compositum over L of the conjugates of all S-split unramified
quadratic extensions of K has degree exactly 2^{r(n-1)} over L.
The whole localized class group of L can have other quotients as
well. In the factorial setting, (12.3) implies

\[
\boxed{r(L;S)\ge2(n-1),\qquad 2^{2(n-1)}\mid |C(L;S)|.}
\tag{12.6}
\]

Thus the previous lower bound n-1 is doubled, the mod-eight
restriction is removed, and complete splitting at S is retained.
The alternating-containment hypothesis in (12.5)--(12.6) is
still explicit, and has not been established for the factorial
polynomials uniformly.

### 12.2. Totally positive twists that split at S

For 1<=j<=n let u_j=alpha-j. The polynomial identity
prod u_j=1 makes each u_j an algebraic unit; its rational norm
is 1, since (-1)^n g_n(j)=1. As in Section 2, alpha has one
conjugate in each (j-1/8,j+1/8). At odd j, Q_n is positive
at j+1/8 and greater than 1, whereas at even j it is positive
at j-1/8 and greater than 1. As g_n(j)=-1, the corresponding
roots are to the right of the odd nodes and to the left of the
even nodes. In particular no root lies between 2i and 2i+1.

Write ell=(n-1)/2 and define

\[
v_i=u_{2i}u_{2i+1},\qquad A_i=2i(2i+1)\quad(1\le i\le\ell).
\tag{12.7}
\]

Both u_1 and all v_i are totally positive units, by the root
locations. For i,j congruent modulo t define

\[
\eta_{ij}=v_iv_j .
\tag{12.8}
\]

It is totally positive. Since the corresponding shifts differ
by a multiple of 2t=8P, v_i and v_j agree modulo every odd
p in S and modulo 8 at 2. Thus eta_{ij} is congruent to the
square of a unit modulo these moduli. At odd primes in S,
ordinary Hensel lifting shows it is a local square. At every
dyadic completion the quotient by the indicated unit square
is 1 modulo 8, so the strong Hensel argument in Section 4.2
applies, even for ramified completions. At all other finite
primes it is a unit and the residue characteristic is odd;
adjoining its square root is unramified or trivial. The real
places split by positivity. Therefore every eta_{ij} gives
a character of C(K;S), possibly the trivial one.

If 2t+1<=n, we can similarly define the **nonunit twist**

\[
\gamma_t=\alpha u_1v_t .
\tag{12.9}
\]

Here gamma_t has norm N, is totally positive, and generates
the same principal ideal as alpha. At every p in S, alpha
and alpha-1 are units locally: alpha has norm N prime to
all p<=n, and alpha-1 is a global unit. At odd p in S,
and at 2 modulo 8, we have

\[
\gamma_t\equiv\alpha^2(\alpha-1)^2 .
\tag{12.10}
\]

This uses 2t=8P, so u_{2t} is congruent to alpha and u_{2t+1}
to alpha-1. The same Hensel argument gives complete splitting.
At all odd primes outside S, condition (12.1) gives even
valuations for gamma_t, hence the quadratic radical extension
is unramified. Positivity treats the infinite places.

The construction alone does not prove gamma_t nonsquare. That
will follow from nonprincipality of [J] in the localized class
group. The distinction is necessary because a unit twist can
in principle turn a nonsquare into a square.

### 12.3. Multiplicative rigidity at a prescribed modulus

The next lemma is independent of algebraic number fields. Its
purpose is to avoid a probabilistic or independence hypothesis
about Jacobi symbols.

**Lemma 12.1.** Let S, t and B_S be as in (12.2), n odd with
n>=T_S, and let chi be a completely multiplicative sign on the
positive integers with all prime factors at most n. Suppose

\[
\chi(A_i)=\chi(A_j)
\quad\text{whenever }1\le i,j\le(n-1)/2,\quad i\equiv j\pmod t.
\tag{12.11}
\]

Then chi(k)=1 for every positive integer k<=n.

The sign need not be defined outside the indicated multiplicative
monoid; in the application chi is a Jacobi symbol with odd
denominator prime to n!. The conclusion also holds for t=4
at every odd n>=35, without the condition n>=T_S.

**Proof of the general bound.** Use the elementary identity

\[
(4i+1)^2-4A_i=1.
\tag{12.12}
\]

For a positive nonsquare integer D consider the ring
R_D=(Z/(4t)Z)[X]/(X^2-D). The norm-one elements x+yX
form a finite group: multiplication preserves the norm and
the inverse is x-yX. By CRT this group is a product of
norm-one groups modulo 16 and the distinct odd primes p in S.
There are at most 16^2 choices of (x,y) modulo 16. Modulo
an odd p, for each y there are at most two x satisfying
x^2-Dy^2=1, even if p divides D. Thus the group order is
at most B_S. No estimate on a real quadratic regulator is
needed.

For each i=1,...,t put D=A_i and choose the explicit
norm-one unit

\[
z=(4i+1)+2\sqrt{A_i}>1 .
\]

A_i is nonsquare because 2i and 2i+1 are coprime consecutive
positive integers, and both could be squares only if they
were 0 and 1. For these i, z<8t+2. Also choose the explicit
units 3+2 sqrt(2), 2+sqrt(3), 5+2 sqrt(6), of norm one
for D=2,3,6 respectively; each is less than 8t+2.

For each of these units let h be its order in the finite
norm-one group modulo 4t. Thus 1<=h<=B_S. Write its
ordinary positive real h-th power as

\[
z^h=x_h+y_h\sqrt D,\quad x_h,y_h\in\mathbb Z,\qquad
x_h\equiv1\pmod{4t},\quad y_h\equiv0\pmod{4t}.
\]

Both coefficients are positive, and x_h>1, by the norm-one
identity and z^h>1. Put j=(x_h-1)/4. Then j is a positive
multiple of t, and

\[
A_j=D(y_h/2)^2,\qquad
2j+1=(x_h+1)/2<z^h<(8t+2)^{B_S}\le n.
\tag{12.13}
\]

All factors of D and y_h/2 on the right divide the
n-smooth integer A_j, so chi is defined there. Hence
chi(A_j)=chi(D). Let c_0 be the common sign in the
zero residue class of (12.11), which is nonempty since
n>=T_S>2t+1. Applying (12.13) to D=2,3,6 yields

\[
c_0=\chi(2)=\chi(3)=\chi(6)=\chi(2)\chi(3)=c_0^2=1.
\]

Applying it to each D=A_i, i=1,...,t, now gives
chi(A_i)=c_0=1. These indices represent every class modulo t,
so (12.11) implies chi(A_i)=1 for all i<=ell. Induct on k:
for even k use chi(2)=1 and multiplicativity, and for odd
k>=3 use chi(k)chi(k-1)=chi(A_{(k-1)/2})=1. This proves
the conclusion for every k<=n. All powers in the argument
are existence constructions in a finite group, not
executed searches for Pell solutions or factorial inputs.

**The short dyadic case.** Suppose t=4 and n>=35 odd.
Write A=chi(2), B=chi(3), C=chi(5), D=chi(7) in this paragraph.
The four common values c_1,c_2,c_3,c_0 of chi(A_i) are obtained
from i=1,2,3,4:

\[
c_1=AB,\quad c_2=C,\quad c_3=ABD,\quad c_0=A .
\]

For every odd k=2i+1>=3, chi(k)=A chi(i)c_{i\bmod4}.
At k=15 this gives chi(15)=B, while multiplicativity gives BC,
so C=1. At k=21 it gives chi(21)=1, hence BD=1. At k=25 it
gives chi(25)=B, so B=1 and D=1. At k=17 it gives chi(17)=A.
At k=35 it gives chi(35)=A, while chi(5)chi(7)=1, so A=1.
Now every c_r equals 1, and the same induction proves the
lemma. These are fixed exact multiplicative identities,
not a computation over candidate indices. QED.

### 12.4. The Artin character that detects the square-root ideal

Assume (12.1), so N=m^2, N(J)=m, and every prime divisor of
m exceeds n. Define chi(k)=(k/m), the Jacobi symbol. It is a
completely multiplicative sign on the n-smooth monoid. At a
prime ideal q dividing J, lying over an odd rational prime p,
the residue of alpha is zero. Thus eta_{ij} reduces to A_i A_j
in its residue field. If the residue degree is f_q, its
quadratic character on a rational integer prime to p is the
Legendre symbol at p to the f_q-th power. This follows directly
by raising to (p^{f_q}-1)/2 and comparing the odd/even parity
of 1+p+...+p^{f_q-1}. Taking the Artin symbols with the ideal
multiplicities therefore gives

\[
\theta_{ij}([J])=\left(\frac{A_i A_j}{m}\right)
=\chi(A_i)\chi(A_j)
\qquad(i\equiv j\pmod t).
\tag{12.14}
\]

The norm relation N(J)=m accounts for all residue degrees.
The formula is valid without assuming g_n has simple roots
modulo every p dividing m. At such primes eta_{ij} is a
unit and the associated quadratic extension is unramified.

Suppose every sign (12.14) were +1. Then (12.11) holds, so
Lemma 12.1 would give chi(k)=1 for every k<=n. This is
incompatible with the existing project deduction **V5.73**
at n>=400. We recall precisely the input: with epsilon_m
the sign m modulo 4, there is at least one prime p<=n,
p congruent to 3 modulo 4, such that

\[
m\equiv-\epsilon_m\pmod p.
\tag{12.15}
\]

In fact V5.73 proves a positive log-mass bound n/26 for
the full blocks of such primes. We only use existence.
For clarity, the contradiction is

\[
\chi(p)=\left(\frac p m\right)
=\epsilon_m\left(\frac m p\right)
=\epsilon_m(-\epsilon_m)=-1
\]

by quadratic reciprocity (extended multiplicatively to
the odd denominator m), since m is plus or minus one
modulo p. The proof of V5.73 is in the base manuscript
*Character roots, factorial bounds and local factors at
two*, Section 2, equations (2) and (6). That written
estimate is an explicit dependency, not reclassified as a
human-reviewed or Lean-checked theorem by this continuation.
It does not require a Galois-group hypothesis or finite
Brocard classification.

Consequently some eta_{ij} gives theta_{ij}([J])=-1.
This character factors through C(K;S) by Section 12.2.
The image of J has order dividing two by (12.1), and
the negative character shows its order is exactly two,
not one. The map to the sign group restricts to an
isomorphism on <[J]>. Every class c can be expressed
uniquely as a member of its kernel times a member of
<[J]>, which proves the direct decomposition (12.3).

In particular [J] is not in 2C(K;S). More precisely it
is not the sum of a square class in the additive class
group and any combination of the killed prime classes.
This is a detection statement about a particular
order-two ideal, not simply the parity of a class number.

To establish the rank bound, gamma_t from (12.9) is
available because 2t+1<=n. If gamma_t were a square in K,
its square-root principal fractional ideal would equal J,
by unique factorization of fractional ideals. This
contradicts [J] nontrivial in C(K;S). The same argument
rules out gamma_t times eta_{ij} being a square: the unit
does not change its ideal. Since eta_{ij} itself is
nonsquare (its Artin character is nontrivial), the two
radical classes are independent over F_2. Their biquadratic
compositum is unramified everywhere and split above S.
Class field theory therefore supplies r(K;S)>=2.

In fact gamma_t cannot be represented by an S-unit
times a square, where an S-unit has zero valuations
outside the primes over S. Otherwise equality of ideal
valuations away from S makes [J] vanish in C(K;S).
This strengthens the distinction between the two
independent classes. It also checks that nonprincipality
was used in the right localized group.

For S={2}, the short case of Lemma 12.1 and 2t+1=9
apply at n>=401; no additional threshold is needed.
This proves OKR.9.

**An exact Artin bit when the harmonic gcd is one (OKR.12).**
If also gcd(N,a_n)=1, Section 4.1 shows that for each
p dividing m there is exactly one prime q of K at
which alpha has positive valuation. Its completion is
Q_p because the corresponding polynomial factor is
linear, and v_q(alpha)=2v_p(m). In particular J has
exponent v_p(m) there. Let r denote the simple local root,
and use c_1=g_n'(0)=n!H_n. The local equation gives

\[
\frac r{m^2}=(c_1+rA(r))^{-1}\equiv c_1^{-1}\pmod p.
\]

Since n! congruent to -1 modulo p, c_1 congruent to -H_n.
Evaluating the other factors of gamma_t at r gives

\[
\frac{\gamma_t}{m^2}\equiv\frac{A_t}{H_n}\pmod p .
\]

The denominator is a unit by harmonic coprimality.
The local unit represents the same squareclass as gamma_t.
Multiplying the Legendre symbols at p with multiplicity
v_p(m), the Artin character of gamma_t satisfies

\[
\boxed{
\theta_{\gamma_t}([J])=
\left(\frac{A_t a_n b_n}{m}\right).
}
\tag{12.16}
\]

Inverses have the same quadratic sign. This identity
retains the harmonic numerator and denominator in an
actual class-group character. It gives an exact sign,
not a proved sign bias for a moving harmonic numerator.
By multiplying gamma_t by the detecting eta_{ij} if
needed we can choose a nonunit radical class whose
character is trivial on [J] but is independent of
the detecting character. This is consistent with the
direct decomposition in (12.3); it does not prove
another direct factor of order two.

### 12.5. Localization uniformly at a growing collection of primes

The exact test (12.2) can be turned into the moving-set
criterion (12.4). If S contains 2 and P is the product
of its odd primes, then for every fixed delta>0 there
is a constant c_delta such that

\[
2^{|S|-1}\le c_\delta P^\delta.
\tag{12.17}
\]

Indeed 2<=p^delta for every sufficiently large prime p;
the finitely many smaller primes cost at most a fixed
constant. The bound is uniform in S. Consequently

\[
\log T_S
=B_S\log(8t+2)
\ll_\delta P^{1+\delta}\log(2P).
\tag{12.18}
\]

If (12.4) holds, choose delta>0 so that
(1-epsilon)(1+delta)<1. Then the right hand side of
(12.18) is o(log n), uniformly over all such S,
including the bounded P cases. Thus n>=T_S for
all sufficiently large n. All primes of S are
at most n, as was also implied by the exact test.

For S_y consisting of all primes p<=y with
y=(1-epsilon)log log n, the prime number theorem
in the form theta(y)=sum_{p<=y}log p~y gives

\[
\log P=(1-\epsilon+o(1))\log\log n.
\]

For sufficiently large n this fits (12.4) with
epsilon replaced by epsilon/2. This proves OKR.10.
The more general product-budget theorem uses only
(12.17); the prime number theorem is needed just
to translate it into a prime cutoff.

In particular, at each hypothetical sufficiently
large odd Brown index satisfying (12.1), no set
of prime ideals over rational primes with product
budget (12.4) can generate [J] modulo the squares
of the class group. The bound on P is a sufficient
budget, not an asserted sharp threshold.

### 12.6. Amplification of every independent quadratic class

This section proves the general theorem OKR.11, which
strengthens the single-vector Kummer argument of Section 3.
Let K, L, G, n, S have the hypotheses in OKR.11.
Let U_F be the vector space of squareclasses in F^*/F^{*2}
whose radical extensions are unramified at all finite
primes, split at every real place and at all primes over S.
Use additive notation for squareclasses in this section.
The ordinary Hilbert class field theorem and the quadratic
Kummer pairing identify U_F with
Hom(C(F;S)/2C(F;S), F_2). In particular it is finite and
dim U_K=r(K;S)=r.

Every a representing a class in U_K is totally positive
and has even valuations at every finite prime. Indeed an
odd valuation of a would force ramification index two on
adjoining its square root, by the half-integral valuation
of that root in the base normalization. Total positivity
and the norm formula for principal fractional ideals show

\[
N_{K/\mathbb Q}(a)\in\mathbb Q^{*2}.
\tag{12.19}
\]

This assertion also allows fractional representatives
with negative even valuations. Splitting at a prime
is stronger than even valuation, but only the latter
is needed for (12.19).

**Injectivity after base change.** U_K maps into U_L by
base change, because an unramified local extension stays
unramified after any finite base change, and complete
splitting is preserved. For instance the unramified
extension is obtained by lifting separable residue
extensions, and after base change these factors are
still unramified (or split). All real places remain real.

Suppose a nonzero class of U_K becomes a square in L.
Then K(sqrt a) is a nontrivial quadratic intermediate
extension of L/K. In the A_n case the stabilizer
A_{n-1} has no quotient of order two. In the S_n case
the unique possible extension is K(sqrt d), where d
is the nonsquare rational discriminant of a separable
minimal polynomial defining K. This follows from the
sign character of S_{n-1} and the Vandermonde, exactly
as in Section 3.2. Thus a=d b^2 for b in K in the
latter case. Its norm would be d^n N(b)^2, contradicting
(12.19) since n is odd. We have proved

\[
U_K\hookrightarrow U_L.
\tag{12.20}
\]

The same proof applies to every product of classes in
U_K, so this is injectivity of a vector space, not
merely the survival of individual chosen generators.

**The orbit map.** Put V=F_2^n, T=<1>, E=E_n. Oddness
of n gives V=T direct sum E. Identify the coordinates
with the embeddings K into L, or equivalently the cosets
of the root stabilizer in G. For each a in U_K there is
a G-linear map

\[
\Phi_a:V\longrightarrow U_L,\qquad e_i\longmapsto
[\sigma_i(a)].
\]

It is well-defined independently of the chosen extensions
sigma_i of the embeddings. Equation (12.19) kills T.
For a nonzero class a, (12.20) implies this map is nonzero.
By Section 3.1, E is a simple G-module: each nonzero vector
in E is nonconstant, and its G-orbit spans E. Hence
Phi_a|_E is injective, with image isomorphic to E.

**The endomorphism calculation.** We claim

\[
\operatorname{End}_{\mathbb F_2[G]}(E)=\mathbb F_2.
\tag{12.21}
\]

Extend a G-endomorphism of E by zero on T. The resulting
linear map on V commutes with all permutation matrices
of G. Because A_n (n>=5) is doubly transitive, its
matrix entries must be constant on the diagonal and
constant off the diagonal: there are just those two
orbits on ordered coordinate pairs. It is therefore
a linear combination of the identity and the all-ones
matrix. The all-ones matrix vanishes on E. Restriction
to E proves (12.21). This uses the direct-sum decomposition
only in odd degree; characteristic two does not permit
assuming general Maschke semisimplicity for G.

**Independence of the orbit modules.** Choose a basis
a_1,...,a_r of U_K. Define

\[
\Psi:E^{\oplus r}\longrightarrow U_L,\qquad
(w_1,\ldots,w_r)\longmapsto\sum_j\Phi_{a_j}(w_j).
\]

Suppose its kernel is nonzero. It contains a nonzero
simple submodule W, by choosing an invariant nonzero
subspace of minimum dimension. A nonzero projection
of W onto a factor E is injective by simplicity of
W and onto by simplicity of E. Hence W is isomorphic
to E. With such an identification, every coordinate
map E -> E is a scalar c_j in F_2 by (12.21), at
least one nonzero. We would obtain

\[
\sum_j c_j\Phi_{a_j}(w)=0\quad\text{for all }w\in E.
\]

Take w=e_1+1, which belongs to E since n is odd,
with e_1 corresponding to the inclusion of K.
As each Phi kills 1, this gives
[prod_j a_j^{c_j}]=0 in U_L. By (12.20) the
same relation holds in U_K, contradicting the basis.
Thus Psi is injective.

The image has dimension r(n-1) and is exactly the
span of the squareclasses of all conjugates of all
a_j: each e_i is congruent to e_i+1 modulo T.
The elementary Kummer pairing in (3.3), applied
to these independent squareclasses, shows the
corresponding compositum over L has degree
2^{r(n-1)}. This does not assert that it is the
entire Hilbert class field of L or even its
entire elementary 2-part.

Finally Artin reciprocity is equivariant under the
G-action on ideal classes and the corresponding
contragredient action on characters, by Frobenius
at conjugate primes. Dualizing Psi gives a
G-equivariant surjection from C(L;S)/2C(L;S)
onto (E^*)^{direct sum r}. The dot product on V
restricts nondegenerately to E: its radical on
E is E intersect T=0. Hence E is self-dual,
which proves (12.5). Formula (12.6) follows from
(12.3). QED.

One should not reverse (12.5) without further work.
A quadratic extension unramified over L need not
descend unramified over K, and an invariant
squareclass does not automatically descend.
The proof uses only the forward base-change map
and an exact calculation of the span of its
conjugates.

### 12.7. Revised exclusion criteria and first gap

The continuation gives the following pointwise
contrapositives, in the exact ranges of OKR.9
or the asymptotic range of OKR.10, with no Galois
hypothesis for the first two.

* If r(K;S)<=1, then (alpha) is not a square ideal.
  Thus if gcd(N,a_n)=1, N cannot be a rational square.
* If C(K;S) has no direct factor of order two, the same
  conclusion holds. A rank bound alone does not imply
  this: the factor generated by [J] has exact order two
  and lies outside twice the group.
* If G contains A_n and r(L;S)<2(n-1), or if the
  specified double E_n module quotient is absent,
  then again (alpha) is not a square ideal.
  With harmonic coprimality this excludes Brownness.

A hypothetical Brown index failing the ideal-square
condition must have a prime p>n dividing both N
and a_n at which some valuation of alpha is odd.
Indeed the even-valuation proof in Section 4.1
treats all other primes; the dyadic valuation of
alpha is zero. Such a prime is only a necessary
exception, not a contradiction. The arithmetic
condition cannot be omitted by invoking norm
squareness or a generic unramified extension theorem.

The first missing input remains an independent
upper or structure bound for these localized class
groups. The new result says much more than evenness:
the class of the specific ideal J survives removing
many prime classes and cannot be twice another class,
and an independent nonunit class survives as well.
However neither the existence of the direct factor
nor a rank of at least two is inherently impossible
in a number field. General class-number upper bounds
are far larger than the divisibilities in (12.3) and
(12.6).

A concrete sufficient next lemma is now:

> Find a specified infinite family S0 of odd n>=401
> and, for every n in S0, a set of rational primes S_n
> containing 2 with the product budget (12.4) for some
> fixed epsilon>0, such that gcd(N,a_n)=1 and
> C(K_n;S_n)/2C(K_n;S_n) has dimension at most one
> (or C(K_n;S_n) has no direct order-two factor).

The theorem would exclude the sufficiently large
members of S0. Neither the class-group hypothesis nor
uniform harmonic coprimality has been established for
such a new family. A different sufficient next lemma
would show that, for all sufficiently large n with
the specified group hypothesis, the irreducible
module E_n occurs in the localized class-group
quotient of L_n with multiplicity less than two.
Here "multiplicity" must mean that no quotient
isomorphic to E_n direct sum E_n exists, not merely
a composition-factor heuristic.

One may instead try to exploit (12.16) and the unit
characters to force a contradiction for the same
distinguished ideal [J]. Those signs are now
explicit, but no relation contradicting class
field theory at every index has been proved.

No new individual n, infinite family of actual
indices, or finite interval is claimed excluded.
The scope remains the odd factorial-polynomial model.
Even n and the non-square-ideal exceptions remain
outside the established localization theorem.

### 12.8. Sources, proof audit and coordination

The general sources [1]--[3] of the earlier manuscript
remain applicable. The following checks were made
for this continuation.

- J. S. Milne, *Class Field Theory*, v4.03, 6 August 2020,
  [author notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf),
  Theorem 0.4, printed p. 4, and Exercise V.3.15,
  printed p. 160. The text and rendered pages were
  inspected in this turn. These specify the ordinary
  unramified class field and the extra splitting
  requirement for a set of primes. Our quotient is
  the modulus-one specialization. The norm descent,
  module calculation and localized factor detection
  are proved above.
- Atle Selberg, *An Elementary Proof of the
  Prime-Number Theorem*, Annals of Mathematics 50
  (1949), 305--313,
  [primary scan](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf).
  Equations (1.1)--(1.2), printed p. 305, were
  checked in text and page image. Only theta(y)~y
  is used, in Section 12.5.
- Existing V5.73, V5.75--77 in
  [branches/V-factorial-field.md](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/V-factorial-field.md)
  and [the field supplement, Section 2](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-field-supplement.md).
  V5.73 is the explicitly inherited written sign
  estimate. V5.76 already detects J in the ordinary
  class group and supplies unit characters modulo
  four. The new points are the arbitrary localized
  splitting constraints, their exact multiplicative
  proof via the norm-one residue groups, and the
  amplification of an entire space of classes.
  We do not assume the order-index or unit-basis
  bounds of V5.75 to hold in the maximal order.
  No worldwide novelty claim is made.

Written self-audit (not an independent referee pass):

1. The unit twists are totally positive because of
   the direction of the root displacement, not
   merely because the roots are close to the nodes.
2. The square congruence for gamma_t uses that alpha
   is a unit at the selected primes. The norm N is
   prime to every p<=n, and the finite test assures
   S lies in this range.
3. A unit square modulo 8 gives actual dyadic
   splitting, including ramified completions.
4. The norm-one group bound works even for p dividing
   D; the equation is counted by fixing y, and the
   inverse exists by the norm-one identity.
5. The Pell powers are theoretical existence
   constructions. The size bound gives both
   neighboring factors <=n, so all Jacobi values
   are on the required monoid. No candidate index
   enumeration is used.
6. The direct factor requires the order-two
   element [J] and a negative Artin value on that
   very element. The additional independent
   character gives rank two, not a second direct
   factor of order two.
7. The Artin calculation at arbitrary residue
   degree uses ideal norms, not a premise that all
   primes dividing m have degree one. The stronger
   formula (12.16) separately uses harmonic
   coprimality to obtain the linear local factor.
8. Odd degree is essential in the descent and
   self-duality arguments. The endomorphism ring
   proof does not presume that representations in
   characteristic two are semisimple in general.
9. The moving-set estimate is uniform over product
   budgets, not over arbitrary growing sets. The
   prime number theorem is used at y tending to
   infinity, with fixed epsilon.
10. The theorem assumes a square **ideal** in the
    maximal order. Neither a square norm alone nor
    a square ideal in a nonmaximal order is silently
    substituted. No Galois containment, small class
    group, or absence of bad harmonic primes is
    asserted as a general fact.

All new results remain AI mathematics pending
independent review. No independent delegated reviewer
or formal checker was available in this continuation.

**Coordination.** At entry the remote tip was the
previous verified commit 705a69848bbd59df1748716fea0ef6eb9732826a,
and main remained 5cd33a380926705e083a3addbebe7515b05ac389.
Rechecked branch/PR/issue lists and the live scope notes.
The newly observed web-character-template-distance branch
at 2b3b029f22fd4ed48cb5f91e7e12f2621bf8d4a3 concerns
fixed Dirichlet-character prime-block patterns; we use
V5.73 as an existing input rather than duplicating its
bias investigation. The web-A6.109 tip advanced to
a31dceefe3d1c5fc3bea7d8d1cae3db2dbab146e (continued
fraction transitions); web-factorial-order-exponent at
1a9c8f13d3fce612628d99e8656502a496e67646 concerns
quadratic-order class-number ratios and Bernoulli
values; the Wilson branch at
676d8b7ddd47574fadcc39843405777c69a8714c concerns
smooth gaps and integer valuation rank. The E2.12
branch is unchanged and remains in its power-free
height direction. No open PRs or issues were returned.
No competing scope was identified. The two parent
workspace rule files remain unavailable as recorded
in Section 11. This continuation creates no branch,
edits only this manuscript, preserves the earlier
text, and does not modify main, other branches,
shared indexes or the claims database. No merge,
force-push or deletion is performed. Final remote
tip, trailers and changed-path verification accompany
delivery.
