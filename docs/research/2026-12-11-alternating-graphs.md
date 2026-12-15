# Graph homology and the gap between local and global character data

Unconditional written proof. Fix $n\ge4$ and let $G=A_n$ be the even permutations of $n$ letters. Write $\rho_G$ for the character of the regular representation, of value $|G|=n!/2$ at the identity and zero elsewhere. A virtual character is a difference of characters of finite dimensional complex representations. Its degree is its value at the identity. All graphs below are finite. A cycle space uses complex coefficients.

## V5.1 · The three square roots as cycle spaces

**Claim.** The following condition on $G$ holds precisely for $n=4,5,7$. There is a virtual character $\chi$ of positive degree with

$$
\chi\overline\chi=1+2\rho_G. \tag{1}
$$

In those three cases an honest representation works. It is the action on the cycles of a connected graph built from subsets. In particular its degree is $5,11,71$, respectively.

A global lift in (1) would prove $n!+1$ square by evaluating at the identity. A lift is extra structure. There is no proof here that the numerical equation gives (1).

**Graph construction.** Use $(n,r)=(4,1),(5,2),(7,3)$. Place all $r$-subsets on each of two sides and join a left subset to a right subset when disjoint. Since $n\ge 2r+1$, two left vertices that differ by a single exchange have a common neighbor. Such exchanges connect the left side in two-step walks, and each right vertex has a neighbor. Orient edges left to right. Permutations preserve this orientation. The boundary of an edge is the difference of its two endpoints. The image of the boundary is the full coordinate-sum-zero space on vertices by connectedness. Subtracting its trace from that on edges shows that the trace on the kernel is

$$
\chi(g)=1-2v(g)+e(g).
$$

Here $v$ counts invariant $r$-subsets on one side and $e$ counts ordered disjoint pairs of them. A subset fixed as a set is a union of cycles. Thus one may read $v$ and $e$ from the coefficients of $x^r$ and $x^ry^r$ in $\prod_j(1+x^j+y^j)$, with one factor per cycle of length $j$. Repeated parts denote separate cycles. These are all the even cycle types. Any splitting into conjugacy classes in $A_n$ does not change the trace.

| $n$ | Cycle lengths | $v$ | $e$ | Trace |
|---|---|---:|---:|---:|
| 4 | $1^4$ | 4 | 12 | 5 |
| 4 | $3,1$ | 1 | 0 | −1 |
| 4 | $2^2$ | 0 | 0 | 1 |
| 5 | $1^5$ | 10 | 30 | 11 |
| 5 | $3,1^2$ | 1 | 0 | −1 |
| 5 | $2^2,1$ | 2 | 2 | −1 |
| 5 | $5$ | 0 | 0 | 1 |
| 7 | $1^7$ | 35 | 140 | 71 |
| 7 | $3,1^4$ | 5 | 8 | −1 |
| 7 | $2^2,1^3$ | 7 | 12 | −1 |
| 7 | $5,1^2$ | 0 | 0 | 1 |
| 7 | $4,2,1$ | 1 | 0 | −1 |
| 7 | $3^2,1$ | 2 | 2 | −1 |
| 7 | $3,2^2$ | 1 | 0 | −1 |
| 7 | $7$ | 0 | 0 | 1 |

**An abelian obstruction.** Let $U\subset G$ be a finite abelian subgroup of order $d>1$. Write $m=\chi(1)$ and $r=m\bmod d$ with $0\le r<d$. The commuting matrices of an honest representation on $U$ are simultaneously diagonalizable, since each has finite order. Thus on $U$ a virtual character is an integral sum of one-dimensional characters with multiplicities $b_\lambda$ of either sign. Distinct characters are orthogonal by summing their ratio over the group and translating by an element where the ratio is nontrivial. There are at most $d$ such characters, so pad with zeros to length $d$. For every virtual character

$$
\sum_{g\in U\setminus\lbrace1\rbrace}|\chi(g)|^2
=d\sum_\lambda b_\lambda^2-m^2 \ \ge\ r(d-r). \tag{2}
$$

Indeed, the minimum sum of squares at fixed integer sum $m$ occurs when the entries differ by at most one, by transferring a unit between any pair differing by at least two. In (1), $d\mid m^2-1$ so $r\ne0$, and the left side of (2) is $d-1$. Hence $m\equiv\pm1\bmod d$.

For $n\ge9$ there is an even permutation of order 12, using a 3-cycle, a 4-cycle and a transposition on disjoint letters. Thus the signs of $m$ at 3 and modulo 4 are equal. For each odd prime $5\le p\le n-3$, a 3-cycle and a disjoint $p$-cycle give order $3p$. Consequently all primes through $n-3$ require the same sign. From $(m-1)(m+1)=n!$ each odd prime power divides the indicated factor, and $2^{v_2(n!)-1}$ divides the factor divisible by 4, since the other has valuation one. Put $a=(m-1)/2$ and $b=(m+1)/2$. One of $a,b$ is therefore made entirely of primes among $n-2,n-1,n$. At most two are prime, each with exponent one, so $a\le n^2$. But

$$
n!/4> n^2(n^2+1)\qquad(n\ge9).
$$

This holds at 9 and the right side increases by a factor at most $(1+1/n)^4<n+1$. The contradiction excludes (1). The omitted $n=6,8$ fail at the identity since $26^2<721<27^2$ and $200^2<40321<201^2$.

## V5.2 · What the numerical equation does force

Call a virtual character *locally constant with signs* here if for each prime $p\mid |G|$ it has a single value $\epsilon_p\in\lbrace1,-1\rbrace$ on **all nonidentity elements of $p$-power order**. The mixed orders are unrestricted.

**Claim.** For every integer $m$ and choice of signs there is such a virtual character of degree $m$ if and only if

$$
m\equiv\epsilon_p\pmod{|G| _ p}\quad\text{for all }p\mid |G|, \tag{3}
$$

where $|G| _ p$ is the largest power of $p$ dividing $|G|$. Thus a Brown index is equivalent to existence of such a character with $1<m<\sqrt{2n!+1}$. On every Sylow subgroup its restriction can then be realized by an honest representation. No global positivity or bound on the mixed traces is claimed.

**Proof.** Average on a Sylow $p$-subgroup of order $|G| _ p$ to get integral multiplicity of the trivial character. Its numerator is $m+(|G| _ p-1)\epsilon_p$, giving necessity. One can construct a subgroup of this order directly. In the base $p$ expansion of $n$ take one block of $p^j$ letters per copy of that summand. On a $p^j$-block use the groups on $p$ subblocks of size $p^{j-1}$ independently and rotate the subblocks cyclically. This gives order $p^{1+p+\cdots+p^{j-1}}$ by induction. Multiplying over the blocks gives the $p$-part of $n!$ by the floor formula. At odd $p$ these permutations are even. At 2 pass to the index two kernel of the sign, since the construction contains a transposition.

For sufficiency fix one prime $\ell\mid |G|$ and set $P=|G| _ \ell$. We first allow denominators prime to $\ell$. For $g\in G$, let $h=g^P$. Its cycle lengths are prime to $\ell$ because each cycle length divides the order of $g$. Consider

$$
f_h(X)=\det(1-Xh)=\prod_{\text{cycles of }h}(1-X^j)
$$

in the permutation representation. Its coefficients as functions of $g$ are virtual characters. Indeed they are signed traces at $g^P$ of exterior powers. For any representation with eigenvalues $z_i$ at $g$, the sum $\sum_i z_i^P$ is an integer polynomial in elementary symmetric functions by Newton's identities (iterate the coefficient comparison in $-Xf'(X)/f(X)$ for ${f=\prod(1-Xz_i)}$). Products of characters come from tensor products.

Distinct cycle types of $h$ give distinct coefficient vectors even modulo $\ell$. In an algebraic closure of the residue field, each factor $1-X^j$ has simple roots of orders dividing $j$, including primitive roots of order $j$ since $\ell\nmid j$. The multiplicity at a primitive root counts the cycles whose lengths are multiples of that order. These integer counts recover the cycle numbers by descending in length.

Interpolate any integer values on this finite list of coefficient vectors. For a chosen vector $u$, and each different $v$, select a coordinate $i$ where $u_i-v_i$ is a unit modulo $\ell$. Multiply the factors $(X_i-v_i)/(u_i-v_i)$ over $v$. This gives the indicator of $u$ with denominators prime to $\ell$. Give the identity type of $h$ value $\epsilon_\ell$, give nonidentity types of prime-power order $p^j$ value $\epsilon_p$, and other types zero. This works at the required elements of $g$: $\ell$-elements power to the identity and powering preserves order for other prime powers. Add

$$
\frac{m-\epsilon_\ell}{|G|}\rho_G
$$

to set the degree. Its denominator after reduction is prime to $\ell$ by (3). Clearing denominators supplies an integral virtual character with every prescribed value multiplied by some integer $d_\ell$ coprime to $\ell$. To ensure the multipliers have gcd one, include also an integral multiple supported on the prescribed data as follows. For each prime $q$ dividing the gcd of these finitely many $d_\ell$, repeat the construction with $P=1$ and $\ell=q$, giving the identity value $m$ directly since $q\nmid |G|$. The resulting multiplier is prime to $q$. A Bézout combination now gives the specified values integrally.

For $n\ge4$ a Brown solution satisfies (3) by factoring $m^2-1$, with the dyadic sign fixed modulo 4. Conversely (3) implies $n!\mid m^2-1$: for odd primes this is immediate, and at 2 the extra factor comes from the even complementary neighbor. In the asserted range the positive multiple must equal $n!$. On a Sylow subgroup the restriction is

$$
\epsilon_p 1+\frac{m-\epsilon_p}{|G| _ p}\rho_{P_p}.
$$

For $m>1$ and $\epsilon_p=-1$ this contains at least one regular copy before subtracting the trivial character, so it is honest, as is the positive case.

## V5.3 · An exponential lower bound on mixed traces

**Claim.** For any sufficiently large Brown index, every extension from V5.2 has, on some element of order $3q$ with $q$ an odd prime different from 3, absolute trace at least $3^{n/6-o(n)}$. More precisely one can take $q\le n^{1/2+\delta}$ for every fixed $0<\delta<1/2$ and all sufficiently large $n$ depending on $\delta$. The estimate concerns all virtual lifts with the prescribed prime-power signs.

**Proof.** The prime powers in $T_n=n!/4$ lying on the side opposite the power of 3 have product at least $a=(m-1)/2$ with $\log a=(1/2+o(1))n\log n$. If none of the odd primes up to $Y=n^{1/2+\delta}$ has opposite sign, that product has logarithm at most

$$
O(n)+n\sum_{Y<p\le n}\frac{\log p}{p-1}
=(1/2-\delta)n\log n+O(n),
$$

a contradiction. The first term allows the entire dyadic block. The prime sum follows from the elementary estimate in [the sign construction](2026-12-11-factorial-signs.md#elementary-estimates-and-supplies). This argument uses only the factorial valuations and elementary bounds on binomial coefficients.

Take an opposite odd prime $q$ in this range. On disjoint letters form an abelian subgroup $U$ generated by one $q$-cycle and $r=\lfloor(n-q)/3\rfloor$ disjoint 3-cycles. Put $P=3^r$ and $d=Pq$. By (3), $m\equiv\epsilon_3\bmod P$ and $m\equiv-\epsilon_3\bmod q$. The least absolute residue of $m\bmod d$ is at least $P-1$, since neither sign of 1 meets both congruences. Thus (2) has right side at least $(P-1)d/2$. Let $B$ be the largest absolute trace on elements of order $3q$ in $U$. All other nonidentity traces in $U$ have modulus one. Hence

$$
B^2\ge (P-1)/2-1 .
$$

This gives the assertion since $q=o(n)$. An abelian obstruction identifies the precise problem for a representation-theoretic proof. One would need a further argument from the factorial equation that forces a lift with much smaller mixed traces. Local solvability in the representation ring alone gives none.

## V5.4 · Which roots lift globally?

The graph construction can be compared with the classification of an entire set of modular roots. Let $n\ge9$ and $m$ be any integer with $n!\mid m^2-1$. Specify the signs as in (3). Write

$$
H=\frac{n!/2}{\prod_{n-3<p\le n}p},
$$

where the product uses primes only. The following three conditions are equivalent.

1. There is a virtual character of degree $m$ on $A_n$ with absolute trace one at each nonidentity element.
2. There is such a virtual character with the prime-power signs (3), taking only real values.
3. $m\equiv\pm1\bmod H$, with one common sign.

In particular this criterion is uniform in the multiplier $(m^2-1)/n!$.

**Proof.** The abelian-subgroup argument in V5.1 used only $d\mid m^2-1$ and the modulus-one hypothesis. It forces the same sign on every prime through $n-3$, with the 2-part taken at $v_2(n!)-1$. This gives 1 ⇒ 3. For 3 ⇒ 2 note that any element with order divisible by an odd prime $p>n-3$ must be a lone $p$-cycle. There are at most two letters left, and a single transposition is odd. Give every nonidentity element the sign common to its order's prime divisors. This prescription is consistent, since the only primes allowed different signs are isolated in the sense just described. In the interpolation proof of V5.2, for each $\ell$, give every nonidentity type of $h$ this common sign and the identity type $\epsilon_\ell$. This realizes the desired values away from the identity on **all** elements $g$. Apply the same degree adjustment, clearing and Bézout argument as before. This proves 2, which implies 1 directly.

## V5.5 · The first support where a local lift must fail

For an element of $A_n$ its support size is its number of moved letters. Consider the same modular roots $m$ and the virtual characters with data (3). Suppose the signs are not all the same. Put

$$
(s,p,q,b)=
\begin{cases}
(7,2,3,4)&\epsilon_2\ne\epsilon_3,\\
(q+3,3,q,3)&\epsilon_2=\epsilon_3,\quad q=\min\lbrace j\text{ prime}:\epsilon_j\ne\epsilon_3\rbrace.
\end{cases}
$$

In the second line $q\ge5$. Suppose $s\le n-2$. Then:

* There is a virtual lift with absolute trace one on all nonidentity elements moving fewer than $s$ letters.
* The least possible maximum absolute trace over nonidentity elements moving **at most** $s$ letters is precisely

$$
\min_{z\in\mathbb Z}\lbrace|z|: z\equiv\epsilon_q\pmod b,\quad z\equiv\epsilon_p\pmod q\rbrace
{}=
\begin{cases}
5 &p=2,\\
q+1 &p=3,\ q\equiv1\bmod3,\\
q-1 &p=3,\ q\equiv2\bmod3 .
\end{cases} \tag{4}
$$

Both optima can be attained by the same lift. The optimization leaves larger supports outside its objective. The character identities still apply there.

For a hypothetical Brown solution with $n\ge11$, these hypotheses on the signs and $s$ follow automatically. Otherwise all primes through $n-5$ would have the same sign, making one of the two consecutive factors at most $n^3$ since the remaining five integers contain at most three primes, to exponent one. But $n!/4> n^3(n^3+1)$ at 11 and thereafter by the consecutive ratio estimate with exponent six.

**Lower bound.** Take a $q$-cycle disjoint from a cyclic group of order 3 on three letters if $p=3$, or from the four-group of double transpositions on four letters if $p=2$. Write $B$ for that group, of size $b$. Every product of nonidentity elements from the two groups has the same cycle type. They are conjugate even under $A_n$, since a transposition of two fixed letters can correct the parity of any conjugation. Thus their common trace $z$ is an integer. In detail the trace is an algebraic integer as a sum or difference of roots of unity. It is rational by averaging over powers prime to $pq$ that preserve this cycle type: for each eigenvalue the sum over such powers is an integer, by inclusion-exclusion from complete geometric sums. Average the $q$-cycle trace over its translates by $B$. The average is the trace on the $B$-invariants, virtually, so $(\epsilon_q+(b-1)z)/b$ is a rational algebraic integer. The same argument in the other direction gives $(\epsilon_p+(q-1)z)/q\in\mathbb Z$. These are exactly the congruences in (4). Dividing by $\epsilon_p$ reduces to residues $-1\bmod b$ and $1\bmod q$, giving the displayed minima by inspection.

**Attainment.** Among permutations moving at most $s$ letters, the only type whose order includes opposite signs is the product just used. Two distinct odd primes require at least their sum in moved letters. An even order and an odd prime $j$ require at least $j+4$ letters in an even permutation: a disjoint odd cycle requires two further even cycles, and a single even cycle of length divisible by $j$ needs length at least $2j$ and another even cycle. This proves the assertion, including uniqueness at equality for the stated $s$.

Prescribe $z$ of least magnitude in (4) on this mixed type. Elsewhere up to support $s$ prescribe the common sign on the primes in the order, keeping the required prime-power values also on larger supports. Construct each localized interpolation as in V5.2. For $\ell\notin\lbrace p,q\rbrace$ the exceptional type retains its type under powering and is assigned $z$ directly. For $\ell=p$ its residual type is a single $q$-cycle. Add to the localized character

$$
\mathbf1_{\lbrace h\ {\rm a\ single}\ q\text{-cycle}\rbrace}
\thinspace\frac{z-\epsilon_q}{b}
\left(\operatorname{fix}(h)-\operatorname{fix}(g)\right),
\qquad h=g^{|G| _ \ell}.
$$

The indicator is available from the same interpolation. The fixed point counts are permutation traces and their power substitutions. Only a mixed type can trigger a nonzero change. Every such type in the prescribed range involves both $p,q$. For $\ell=q$, use the indicator of the nonidentity $B$-type (one 3-cycle or a double transposition), and the factor $(z-\epsilon_p)/q$. All coefficients are integral by (4) except for denominators already prime to $\ell$. Interpolation at primes outside $|G|$ is direct. Clearing and combining as before gives the claimed lift.

**Example and boundary.** Already for a nonsolution one can test both jumps independently of squarehood. At $n=12$, prescribe opposite signs at 2 and 3, or a common sign there and an opposite sign at 5. The Chinese remainder theorem at the full prime powers of $12!/2$ gives integers $m$ in both cases, with $12!\mid m^2-1$. Formula (4) forces minima 5 at support 7 and 4 at support 8 respectively. These controls illustrate why an extension with unrestricted mixed traces can exist even where a bounded one cannot.

## Elementary finite versions

The arithmetic bounds below are used in the formal subgroups argument. In the formal exclusion proof the order-12 subgroup uses a four-group and a disjoint 3-cycle. The proof of V5.1 above instead exhibits a cyclic subgroup of order 12. Both give the same obstruction by (2).

## V5.6

For a solution with $n\ge9$, either $m$ is neither $1$ nor $-1$ modulo 12, or there
is a prime $5\le p\le\lceil n/2\rceil$ for which $m$ is neither $1$ nor $-1$
modulo $3p$. The cutoff satisfies $\lceil n/2\rceil\le n-3$ for $n\ge9$
and $\lceil n/2\rceil\le n-5$ for $n\ge11$.

Write $m=2a+1$ and $n!=4a(a+1)$ by A1.1. Either side $x\in\lbrace a,a+1\rbrace$ is
positive and $n!\le4x(x+1)$. Put $k=\lceil n/2\rceil$.
If $x$ has no prime divisor through $k$, it is coprime to both $k!$ and $(n-k)!$.
Thus $x\mid\binom nk$, so $x\le2^{n-1}$ by Pascal's recurrence starting at $n=1$.
But $n!>(2^n+1)^2$ holds at $9$ and persists since the square grows by a
factor below $4$. This contradicts $n!\le4x(x+1)$.
If $m$ is $\pm1$ modulo 12, the corresponding side $y$ is divisible by 6.
The opposite side $x$ has a prime divisor $p\le k$, necessarily $p\ge5$ by
coprimality. Since $3\nmid 2x$ and $p\nmid 2y$, the two signs modulo $3p$ fail.
The threshold $n=9$ is sufficient, with no assertion at $n=8$. In particular
$n=7,m=71$ cannot be included.

## V5.7

Let $n\ge1$, $11b^2\le n\le bk$ with $b,k$ positive integers. If $n!+1=m^2$,
then both $a=(m-1)/2$ and $a+1$ have odd prime divisors at most $k$.
In particular, one of these primes $p$ satisfies $5\le p\le k$, and
$3\mid m-1, p\mid m+1$ or $3\mid m+1, p\mid m-1$.
One can take $b=\lfloor\sqrt{n/11}\rfloor$ and $k=\lceil n/b\rceil$ for $n\ge11$.

For a divisor $u$ of $n!$ coprime to $k!$, partition $n$ labelled letters into
$b$ labeled blocks of prescribed sizes at most $k$ summing to $n$ (zeros allowed).
The corresponding multinomial coefficient is divisible by $u$, since all denominator
factorials are coprime to $u$. This coefficient counts some of the $b^n$
assignments to blocks. Thus $u\le b^n$.

Apply this to the odd part $u$ of $4x$, for either side $x$ with no odd prime
divisor through $k$. Indeed $4x\mid n!$ and any odd prime dividing $4x$ divides $x$.
By Legendre's formula $v_2(4x)\le v_2(n!)\le n$. Therefore $4x\le(2b)^n$.
Because the other side is at most $x+1\le2x$,

$$
n!\le 8x^2 < (4x)^2\le (4b^2)^n.
$$

But $n^n/n!\le\exp(n)<(11/4)^n$ by the exponential series, and
$11b^2\le n$ implies $(4b^2)^n\le n!$. This contradiction proves the assertion.
Since $3\mid n!$ and the sides are coprime, the side opposite 3 supplies the
claimed prime $p\ne3$.

A uniform corollary for $n\ge396$ is $k=4\lfloor\sqrt n\rfloor$
for the same $b$. Indeed $b\ge6$ and
$n<11(b+1)^2\le4b(4b-1)$ by $5b^2-26b-11\ge0$.
Put $s=\lfloor\sqrt n\rfloor$. If $s\ge4b-1$, then $n\le4bs$ directly.
Otherwise $s\le4b-2$, whence $n\le s^2+2s\le4bs$.
Thus $n\le bk$ in either case. This gives an explicit $O(\sqrt n)$
upper bound on the first odd prime opposite 3.


## V5.10 and V5.12 · A finite mixed trace bound

Use the hypotheses and notation of V5.3. More generally take a virtual character $\chi$ of a finite abelian product $A\times B$, where $|A|=P>1$ and $|B|=q>2$. Assume its degree $m$ satisfies $m\equiv\epsilon\bmod P$ and $m\equiv-\epsilon\bmod q$ for a common $\epsilon\in\lbrace1,-1\rbrace$, and all nonidentity elements on either axis have absolute trace one. Then some element with both coordinates nonidentity satisfies

$$
|\chi|^2\ge P-1/(P-1).
$$

Indeed $r=m\bmod Pq$ and $Pq-r$ are both at least $P-1$. Both numbers reduce to one of the two signs modulo $P$. Neither can equal one by the opposite congruences when $P>2$ and $q>2$ (and if $P=2$ the bound $P-1$ is automatic). Thus (2) in V5.1 gives total energy off the origin at least $(P-1)(Pq-P+1)$. Subtracting $P-1+q-1$ for the axes leaves $(q-1)(P(P-1)-1)$, and division by $(P-1)(q-1)$ gives the result. For $n\ge396$ a Brown solution forces an odd prime $5\le q\le4\lfloor\sqrt n\rfloor$ of sign opposite 3 by V5.7. On disjoint letters take $A$ generated by $r'=\lfloor(n-q)/3\rfloor$ disjoint 3-cycles and $B$ by a $q$-cycle. Then $P=3^{r'}$, the two axes contain only prime powers off the identity, and each mixed element has order $3q$. The resulting squared lower bound holds for every virtual lift in V5.2.
