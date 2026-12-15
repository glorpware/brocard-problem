# Simultaneous control of mixed traces by cycle type

An unconditional construction for [V5.18–20](../../branches/V-permutation-marks.md). For background see [the graph construction](2026-12-11-alternating-graphs.md) and [the lower bound from integral polynomials](2026-12-11-character-disk.md).

## Statement

Let $G=A_n$, $n\ge4$. For each prime $p\mid |G|$, prescribe $\epsilon_p=\pm1$ and suppose $m$ is any integer with $|G| _ p\mid m-\epsilon_p$. Here $|G| _ p$ is the largest power of $p$ dividing $|G|$. These hypotheses hold for a Brown root by V5.2. For a finite group of order greater than one, say its primes have a common sign if all primes dividing its order have that sign. For an element, apply this definition to its cyclic subgroup.

There is an **integral combination of finite $G$-sets** $X$ of cardinality $m$ with the following simultaneous properties. A fixed-point count for a formal difference is the difference of the counts. Put $\chi(g)=|X^{\langle g\rangle}|$, a virtual permutation character.

1. Every nontrivial subgroup $H$ whose primes have a common sign has $|X^H|$ equal to that sign, including noncyclic subgroups.
2. For every $g$ whose order has primes of both signs, writing $a_j$ for the number of cycles of length $j$ including fixed points, one has

   $$|\chi(g)|\le \tfrac12\prod_{j=1}^n j^{a_j}\le \tfrac12 3^{n/3}.$$

   The trace depends only on the cycle type, including on types that split in $A_n$.
3. For $m>0$ the restriction of this same $\chi$ to any $H\le G$ for which

   $$\sum_{1\ne g\in H}\prod_j j^{a_j(g)}\le 2m$$

   is the character of an honest complex representation. In particular this holds if $(|H|-1)3^{n/3}\le 2m$. It also holds simultaneously on all subgroups acting on at most $k$ letters whenever $k!\exp(2\sqrt{k})\le2m$, $k\ge1$. At a sufficiently large Brown index one can take $k=\lfloor n/2+c n/\log n\rfloor$ for any fixed $c\le(\log 2)/2$.

Thus an exponential upper bound on **every** mixed trace is possible at the same time as all the prime-power constraints. For the degree and signs of a sufficiently large Brown solution, V5.17 forces $\exp(.21n)$ on some mixed elements, while the upper rate here is $(\log3)/3$. This proof does not give positivity on the whole group or traces of absolute value one. An integer combination can have negative coefficients.

## Interpolation at all subgroups with a common sign

The construction works on any finite group of order $N$. A mark is a fixed-point count at a subgroup. For finite sets with a group action, disjoint union adds marks and Cartesian product multiplies them. Thus these operations extend to integer combinations. We first make a virtual set $X_0$ with all the specified marks in part 1, degree $m$ and other marks depending only on the subgroup order.

For any prime $\ell$ put $L=N_\ell$, $U=N/L$, taking $L=1$ if $\ell\nmid N$. Put $e=\epsilon_\ell$ if $\ell\mid N$, otherwise $e=1$. Let $A$ consist of the trivial subgroup and all nontrivial subgroups with common sign $e$. Let $B$ consist of nontrivial subgroups with common sign $-e$. For $H\in A$ write $|H|=\ell^i d$ with $\ell\nmid d$. Let $F_H$ be the set of subsets of the underlying regular $G$-set of cardinality $Ld$ under left translation. Every subgroup $K$ partitions the regular set into $N/|K|$ orbits of size $|K|$. Hence the mark of $F_H$ at $K$ vanishes unless $|K|\mid Ld$, in which case it is $\binom{N/|K|}{Ld/|K|}$. In particular it vanishes throughout $B$. Its mark $f_H$ at $H$ itself is

$$
\binom{(U/d)\ell^a}{\ell^a}\equiv U/d\not\equiv0\pmod\ell,\qquad \ell^a=L/\ell^i,
$$

by comparing coefficients in $(1+t)^{(U/d)\ell^a}\equiv(1+t^{\ell^a})^{U/d}$.

Write $D=\prod_{H\in A} f_H$, $Y=\prod_{H\in A}(f_H\cdot1-F_H)$ with $1$ the one-point set. The marks of $Y$ vanish on $A$ and equal $D$ on $B$. Then

$$
Ue(D\cdot1-2Y)+D\thinspace\frac{m-e}{L}\thinspace G
$$

uses the regular $G$-set in its last summand and has all required marks, including degree, multiplied by $UD$, which is prime to $\ell$. All its marks depend only on subgroup order. The integer multipliers realizable with this dependence form an additive subgroup of $\mathbb Z$ containing a positive integer and an integer prime to each prime. Its positive generator is one. This gives $X_0$.

## A correction at a single cycle type

For a partition $\lambda=(1^{a_1}2^{a_2}\cdots)$ of $n$ write $p_\lambda=\prod p_j^{a_j}$ in formal variables $p_j$ of weight $j$ and $z_\lambda=\prod j^{a_j}a_j!$. Write $W(\lambda)=\prod j^{a_j}$. Define

$$
H(t)=\sum_{d\ge0} h_d t^d=\exp\Big(\sum_{i\ge1}p_i t^i/i\Big).
$$

Thus $h_d=\sum_{\lambda\vdash d}p_\lambda/z_\lambda$. Each homogeneous integral polynomial of weight $n$ in the $h_d$ prescribes a virtual $S_n$-set. For a monomial $h_{d_1}\cdots h_{d_b}$ use the set of ordered partitions of the letters into blocks of the indicated sizes. At any subgroup $K$ with orbit sizes $\mu$, the mark equals $z_\mu$ times the coefficient of $p_\mu$ in the monomial. Indeed the blocks must be unions of orbits and the factorial ratios count the assignments of equal-sized orbits to blocks. The assertion follows by taking integer combinations. No uniqueness of a set from the polynomial is required.

For each $j\ge1$, let $h_a[p_j]$ denote $h_a$ after replacing each $p_i$ by $p_{ij}$. This is an integral polynomial in the $h_d$. To check this, let $C$ be the integer permutation matrix of a $j$-cycle. Diagonalizing $C$ with eigenvalues the $j$-th roots of unity gives

$$
\det H(tC)=\prod_{\zeta^j=1}H(\zeta t)=\exp\Big(\sum_{r\ge1}p_{jr}t^{jr}/r\Big)=\sum_{a\ge0}h_a[p_j]t^{ja}.
$$

The determinant on the left has coefficients integral in the $h_d$. Every coefficient has the required weight.

Use the polynomial

$$
P_\lambda=\prod_{j\ge1}h_{a_j}[p_j].
$$

Every type $\mu$ in its support is obtained by grouping, separately for each $j$, the $a_j$ parts of size $j$ into groups and replacing a group of $r$ parts by one part of size $rj$. Thus every prime dividing a part of $\lambda$ still divides some part of $\mu$. The only supported type with at least as many parts as $\lambda$ is $\lambda$ itself. Its coefficient is $1/\prod_j a_j!$, so the mark at orbit type $\lambda$ is exactly $W(\lambda)$. All these claims concern the resulting $S_n$-set combination and continue to hold after restriction to $A_n$.

## Rounding and positivity

Start with $X_0$. Process each even cycle type $\lambda$ involving primes of both signs in order of decreasing number of cycles, breaking ties arbitrarily. All elements of that type have the same current trace, since the initial trace depends only on order and the corrections depend only on cycle type. Add an integer multiple of the restricted $P_\lambda$ set combination to make that trace have magnitude at most $W(\lambda)/2$. No earlier type changes. The degree and all marks in part 1 are unchanged because the orbit sizes of a subgroup divide its order, whereas any supported orbit partition for this correction involves both signs. This proves parts 1 and 2, using $j\le 3^{j/3}$ for positive integers $j$, which holds for $1,2,3,4$ and persists on adding three.

For nonidentity elements with a common sign, $1\le W(\lambda)/2$ as well. If $V$ is an irreducible representation of $H$ of dimension $d$ and trace $\psi$, the multiplicity in $\chi| _ H$ is

$$
|H|^{-1}\sum_{g\in H}\chi(g)\overline{\psi(g)}\ge \frac{d}{|H|}\left(m-\tfrac12\sum_{1\ne g\in H}W(g)\right).
$$

Indeed averaging on the space of linear maps from $V$ projects to the equivariant maps, and $|\psi(g)|\le d$ since the eigenvalues are roots of unity. Nonnegative multiplicities give an actual representation by splitting invariant subspaces with the orthogonal complements for a group-averaged inner product. The scalar endomorphisms of a complex irreducible exhaust its equivariant endomorphisms by taking any eigenvalue, so the equivariant-map dimensions used here are the multiplicities.

If $H$ fixes all but at most $k$ letters in common, its sum is bounded by the sum over $S_k$. Counting $k!/z_\mu$ permutations per type by ordering the letters and removing cycle rotations and permutations of equal cycles gives

$$
\frac1{k!}\sum_{g\in S_k} W(g)=[x^k]\exp\Big(\sum_{j\ge1}x^j\Big)\le\exp(2\sqrt{k}),
$$

by evaluating the nonnegative series at $x=\exp(-1/\sqrt{k})$ and using $1/(\exp(1/\sqrt k)-1)\le\sqrt{k}$. At a Brown index $\log m=(n\log n-n)/2+O(\log n)$ by bounding the sum of logarithms by integrals. The same estimate for $k!$ gives $\log(k!)+2\sqrt k-\log m=(c-(\log2)/2)n-c(\log2)n/\log n+O_c(n/\log^2 n)$ for the stated $k$, by expansion of $\log(1+2c/\log n)$. The second term is negative at equality. This proves part 3.

## Boundary checks

At $n=4,5,7$ every nonidentity element has order involving only one sign. In particular the order-six cycle type on seven letters has the common negative sign at 2 and 3. The known graph characters of V5.1 have exactly the prescribed values, consistent with the construction. At the nonsolution $n=12$ one can prescribe opposite modular signs at 2 and 3. The first mixed type $(3,2,2,1^5)$ has $W=12$, giving $|\chi|\le6$. V5.5 forces $\chi$ in the nearest residue class $\pm5$ modulo 12, so this is sharp after accounting for the congruence. This control only uses a modular root. For example $m=1+2^9\cdot5^2\cdot7\cdot11\cdot t$ with $t=61$ gives $m=60{,}121{,}601$, chosen to make $m\equiv-1\pmod{3^5}$ and hence trace $-5$ for this rounded lift. The displayed $2^9$ is the full dyadic part of $12!/2$. Nothing asserts $m^2=12!+1$ for this example.
