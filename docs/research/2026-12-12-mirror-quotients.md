# An imaginary class group test from the exceptional cubic

**Conclusion.** The exceptional cubic in
[the marked division calculation](2026-12-12-marked-division.md#7-simultaneous-division-over-the-cm-torsion-field)
has **no rational root for all sufficiently large factorials**. More
generally the following necessary condition for a Brown index involves
only $F=n!$, with no need to factor $F+1$.

Write $e_p=v_p(F)$. Set
$$
 M(n)=3^{\max(0,\lfloor(e_3-2)/2\rfloor)}
       \prod_{5\le p\le n}p^{\lfloor(e_p-1)/2\rfloor},
 \qquad D=\operatorname{sf}(F),
$$
where products indexed by $p$ run over primes and $\operatorname{sf}$
denotes the positive squarefree part. For odd $m>1$ dividing $M(n)$
form
$$
 K_m=\mathbb Q(\sqrt D,\zeta_m)^{\langle\tau\rangle},\qquad
 \tau:(\sqrt D,\zeta_m)\mapsto(-\sqrt D,\zeta_m^{-1}).
$$
Here $\zeta_m$ is a primitive $m$th root of unity. Write
$\mathrm{Cl}_{\le n}(K)$ for the ordinary ideal class group of the maximal
order modulo the classes of **all** primes over rational primes up to $n$.

At any sufficiently large Brown index, simultaneously for every such $m$,
$$
                 \mathrm{Cl}_{\le n}(K_m)\twoheadrightarrow
                          \mathbb Z/m\mathbb Z .                  \tag{1}
$$
This is even an equivariant quotient. An automorphism specified upstairs
by $\sqrt D\mapsto\epsilon\sqrt D$, $\zeta_m\mapsto\zeta_m^a$ acts
on it by multiplication by $\epsilon a$. In particular complex
conjugation acts by negation. The field has degree $\varphi(m)$, where
$\varphi$ is Euler's totient. The permitted log order reaches
$\tfrac12\log F+O(n)$, with the field varying too.

For $m=3$ this is a quotient of the imaginary **quadratic** field
$\mathbb Q(\sqrt{-3D})$. A direct finite criterion in §1 avoids the
asymptotic qualifier. It includes the residue $D\equiv6\bmod9$ and
requires splitting even at primes whose classes have odd order. Compare
[A6.45–47](../../branches/A-pell-structural-plateaus.md), which use
3-rationality and the **ordinary** class number before dividing out the
small primes.

The same quotient at a predictable twist exists **without** a square
assumption. This fact explains the limitation. No theorem here makes the
quotient impossible in the untwisted fields. These deductions are AI
mathematics. All arguments are unconditional and informal. No numerical
onset is inferred from a limit.

## 1. The cubic alone

Take any $n\ge9$ and suppose
$$
                  h(X)=X^3-3X^2-4F                              \tag{2}
$$
has no integral root. This is equivalent to irreducibility over the
rationals since the cubic is monic. Its discriminant is
$-432F(F+1)$, which is negative. Its splitting field has Galois group
$S_3$ and is cyclic of degree three over
$$
                  J=\mathbb Q(\sqrt{-3F(F+1)}).
$$
Indeed the action is transitive, and the product of root differences
detects the sign.

**Every prime over $F(F+1)$ splits completely in this cubic extension.**
For $p\mid F$, $p\ne3$, lift the root 3 modulo $p$. For $p\mid F+1$
lift $-1$. Both derivatives equal 9 and $3\mid F$. At 3 divide
$h(3u)$ by 27 and lift 1 in $u^2(u-1)-4F/27$, using $e_3\ge4$.
In each case there is a root in $\mathbb Q_p$, so the decomposition
group fixes a letter and has trivial intersection with $A_3$.
At all other finite primes the discriminant is a unit. Inertia fixes
each integral root since the reductions are distinct. There is no
real place of $J$.

By the class field theorem the extension supplies a quotient of order
three of the ordinary class group of $J$, annihilating the classes of
every prime over $F(F+1)$. In particular, if $F+1$ is square, then
$J=\mathbb Q(\sqrt{-3D})$. Hence a finite test is
$$
 3\nmid|\mathrm{Cl}_{\le n}(\mathbb Q(\sqrt{-3D}))|
 \quad\text{and (2) irreducible}\quad\Longrightarrow\quad
 n\text{ is not Brown}.                                         \tag{3}
$$
A test for (2) needing only odd blocks is
$$
            W^3\ge4F,\qquad
 W=\prod_{\substack{p\ge5\\ e_p\ {\rm odd}}}p^{e_p}.
                                                                    \tag{4}
$$
Indeed an integral root $z$ is greater than 3. Since
$\gcd(z,z-3)\mid3$, all these blocks divide $z-3$. This would give
$W^3\le(z-3)^3<4F$. By [A7.9](../../branches/A-growing-digits.md)
at modulus two, $\log W=(1/2+o(1))\log F$. Removing 2 and 3 costs
only $O(n)$ by Legendre's formula. This proves eventual irreducibility
and removes the possible loss of a factor three from **all** the
translation degrees (18) of the marked division calculation. It also
applies at nonsolutions.

## 2. A unit present even when the factorial fails

For all $n\ge9$ put
$$
 E=\mathbb Q(\sqrt{F(F+1)}),\qquad
 \xi=2F+1+2\sqrt{F(F+1)}.
$$
This is a nontrivial totally positive norm-one unit in a real
quadratic field. A prime in $(n/2,n]$ has valuation one in $F$
and does not divide $F+1$. For a sufficient **finite** condition let
$P$ be the largest individual block in $W$ of (4), or 1 for the empty
product. If
$$
                         (W/P)^3\ge 4F,                           \tag{5}
$$
then $\xi$ is no odd prime power in $E$. This holds eventually
since $\log P=O(n)$ by $e_p\le n/(p-1)$.

Suppose $\xi=\beta^\ell$ for some odd prime $\ell$. The root is
integral, a unit, positive at both embeddings and greater than 1
at the chosen embedding. For $t=\beta+\beta^{-1}>2$ an integer,
$$
 4F=\xi+\xi^{-1}-2=(t-2)U_\ell(t)^2,\qquad
 U_\ell(t)=\sum_{j=-(\ell-1)/2}^{(\ell-1)/2}\beta^j .
$$
The sum is an integer polynomial in $t$, by pairing terms and the
recurrence $c_{j+1}=tc_j-c_{j-1}$ with $c_0=2,c_1=t$.
It has degree $(\ell-1)/2$, leading coefficient 1 and value $\ell$ at
2. Every odd-valuation block of $W$ away from $\ell$ must therefore
divide $t-2$ in full. Also
$$
 \frac{\xi+\xi^{-1}-2}{(t-2)^\ell}
     =\left(\frac{1-\beta^{-\ell}}{(1-\beta^{-1})^\ell}\right)^2>1.
$$
Now $4F>(t-2)^\ell\ge (W/P)^3$, a contradiction. Removing just one
largest block makes this argument uniform even in $\ell$.

Here $U_3(t)=t+1$, giving (2) with $z=t+1$. Conversely, for a root
$z>3$, take the larger root $\beta$ of $X^2-(z-1)X+1$. The preceding
trace equation gives $\beta^3=\xi$, hence $\mathbb Q(\beta)=E$ by
degree. Moreover $\xi$ is a square in $E$ exactly at a Brown index.
Its positive real square root is $\sqrt{F+1}+\sqrt F$, and its norm
if in $E$ is either sign. Taking the trace then makes one of
$2\sqrt{F+1}$ and $2\sqrt F$ an integer. The second is impossible.
Conversely the first condition gives the root in $E$ of norm one.
Thus for all sufficiently large **non-Brown** indices, $\xi$ is
itself the least totally positive unit **greater than 1 in the chosen
embedding** of $E$. Indeed minimize the integral trace among such
units. This minimizes their value as well, and division by powers
of the minimizer proves it is a generator. Any larger exponent
would give a square or an odd prime power. In particular the
existence of a small regulator in this larger-discriminant family
is no evidence for a solution.

## 3. Local roots with a common growing exponent

Let $m>1$ divide $M(n)$, with no condition (5) yet. At every place of
$E$ over $p\mid F(F+1)$ the unit $\xi$ is an $m$th power.

For $p\nmid m$ it reduces to 1 or $-1$. The root with the same sign
lifts by Hensel since $m$ is odd and prime to $p$, including at 2.
If $p\mid m$, normalize $v(p)=1$ in the completion and put $a=v_p(m)$.
Then
$$
       v(\xi-1)=e_p/2>a+1/(p-1).
$$
Indeed $p\mid F$, and the square-root term has strictly smaller
valuation than $2F$. The separate choice of exponent at 3 avoids
equality when $e_3$ is odd.

Here is a direct local extraction argument. For $v(b)=1+t$ with
$t>1/(p-1)$ solve $(1+u)^p=1+b$ by iterating
$$
 u\longmapsto b/p-\sum_{j=2}^p\binom pj u^j/p
$$
on the closed ball $v(u)\ge t$. Each nonlinear term has valuation
strictly above $t$. In differences they improve the valuation by at
least $\min(t,(p-1)t-1)>0$. Completeness gives a fixed point of exact
valuation $t$. Iterating the root extraction $a$ times leaves a unit
congruent to 1, and the remaining prime-to-$p$ root lifts simply.

Consequently over $L=E(\zeta_m)$ adjoining $w=\xi^{1/m}>0$ gives
complete splitting at every prime over $F(F+1)$. At all other primes
the polynomial $X^m-\xi$ has separable reduction because $\xi$ is a
unit and $p\nmid m$. Inertia permutes the roots trivially there. Thus
$L(w)/L$ is everywhere unramified. The local argument is over the
quadratic field itself and gives splitting at **both** places when
$p$ splits there.

## 4. Galois descent and the quotient

Assume (5), or more generally that $\xi$ is no $\ell$th power in
$E$ for any prime $\ell\mid m$. The prime of valuation one in §2
ramifies in $E$ and does not divide $m$ since each prime dividing $m$
has exponent at least three in $F$. Thus $E$ is disjoint from the
cyclotomic field, which is unramified at that prime. It follows that
$L/\mathbb Q$ is abelian with group
$\{\pm1\}\times(\mathbb Z/m\mathbb Z)^\times$. The first factor acts
on $\xi$ by its sign as exponent.

The extension $L(w)/L$ is cyclic of degree exactly $m$. Indeed its
group embeds by $\sigma\mapsto\sigma(w)/w$ into the roots of unity of
order dividing $m$. If the order were $a<m$ then $w^a\in L$ and
$\xi^{1/\ell}\in L$ for a prime $\ell\mid m/a$. This positive real
radical has only real conjugates since $L/\mathbb Q$ is abelian.
Over $E$ there is just one real root of $X^\ell-\xi$. Thus the
radical would lie in $E$, a contradiction.

All automorphisms $(\epsilon,b)$ of $L$ lift by $w\mapsto w^\epsilon$,
since the polynomial has full degree. These lifts form a group.
Conjugation on $\sigma:w\mapsto\zeta_m w$ gives
$\sigma^{\epsilon b}$. The lifted element $\tau=(-1,-1)$ therefore
acts centrally and has order two. Taking its fixed fields gives an
extension
$$
         L(w)^{\langle\tau\rangle}/L^{\langle\tau\rangle}
$$
still cyclic of order $m$. Its base has degree $\varphi(m)$ and
Galois group identified with $(\mathbb Z/m\mathbb Z)^\times$ by
$(\epsilon,b)\mapsto\epsilon b$. In particular complex conjugation
has nontrivial image $-1$ and the base has no real places.

The ramification indices in the descended extension divide two by
the tower through $L$, and also divide $m$, hence are one. The same
holds for local degrees above $F(F+1)$ by §3. Artin reciprocity now
gives the claimed cyclic quotient, even after killing the primes
over $F(F+1)$. It is equivariant since conjugating Frobenius takes
it to Frobenius at the conjugate prime. For arbitrary $n$ satisfying
(5), this uses the field built with $\sqrt{F(F+1)}$ in place of
$\sqrt D$. At a Brown index these fields coincide, proving (1).
The difference between $\tfrac12\log F$ and $\log M(n)$ is $O(n)$
by $e_2\le n$ and the elementary estimate
$\sum_{p\le n}\log p=O(n)$ in the marked division calculation, §7.

## 5. Compatibility and the first missing step

When $3\mid M(n)$ and (2) is irreducible the descended extension for
$m=3$ is exactly its splitting field. Indeed its quadratic base is $J$.
The three values $1+\zeta_3^i w+\zeta_3^{-i}w^{-1}$ are fixed by
$\tau$ and are the roots of (2) by §2. Both splitting field and
descended top have degree six.

For $m\mid m'\mid M(n)$, $m>1$, choose
$\zeta_j=\exp(2\pi i/j)$ and the positive radicals. Under (5) the
two descended extensions are nested, since both the radicals and
roots of unity are related by raising to $m'/m$ and the involutions
restrict compatibly. On the cyclic quotients, the ideal norm from
level $m'$ to $m$ induces reduction modulo $m$. In fact the generator
at $m'$ restricts to the generator at $m$. At an upstairs prime of
relative residue degree $f$, Frobenius restricts to the $f$th power
of the lower Frobenius, which is the Artin symbol of its ideal norm.
Primes removed in the quotient map to removed primes.

For the Brown specialization, if $m$ is a power of an odd prime
$\ell$, the action on the order-$\ell$ quotient can already be tested
at level $\ell$. Merely finding some $\ell$-torsion can miss failure
of the specified action or of splitting at the small primes.
Conversely (1) asserts existence. A class field with the right
action and splitting need not recover the unit with the required
coefficient. To use (3) for eventual exclusion it would suffice to
generate the 3-primary part of the imaginary quadratic class group
by prime ideals through $n$ whenever (4) holds, for all sufficiently
large $n$. Ramified primes alone contribute no 3-part, since their
squares are rational. Thus the relevant test uses split primes
outside the discriminant. There is no generation theorem at that
cutoff here.

## Sources

The [marked division calculation](2026-12-12-marked-division.md)
§7 identifies the cubic exception. The argument here needs no result
on ranks of elliptic curves. The uniform estimate in §1 uses
[A7.9 and its stated dependencies](../../branches/A-growing-digits.md)
only at modulus two. For the standard local and class field facts see
Andrew V. Sutherland, *Number Theory I*, MIT 18.785 (2021),
[Lecture 9, Lemma 9.16](https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf#page=6)
for local lifting,
[Lecture 10, Corollary 10.16](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf#page=6)
for unramified cyclotomic extensions away from the order, and
[Lecture 22, §§22.5–6](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf#page=10)
for the ordinary class group and unramified abelian extensions.
The elementary Galois argument above gives the required radical
degree without an independence hypothesis.
