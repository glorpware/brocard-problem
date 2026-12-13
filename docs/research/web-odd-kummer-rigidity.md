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
