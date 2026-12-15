# Restrictions on triples and quadruples of assignments

The [three-word theorem](2026-12-11-unique-middle.md) now rules out four words unconditionally. The four-word estimates below describe intermediate steps under an impossible hypothesis.

These are necessary conditions for collisions in the [full unit map](2026-12-11-assignment-lists.md). They use no abc hypothesis. Neither the existence nor the impossibility of three distinct preimages follows here.

For pairwise coprime blocks $F_i>1$ of $N$, a word has
$b=\prod F_i^{y_i}$ and $a=N/b$. The common target at a block is
$b$ if the bit is zero and $-1/a$ otherwise, modulo that block.
Number distinct words by increasing $b$. For $i<j$ use $G_{ij},B_{ij},C_{ij}$
for the products on the gained, lost, and equal bits in that comparison.
Suppressing subscripts, equality of target units gives

$$
C\mid G-B,\qquad G\mid 1+CB^2,\qquad B\mid 1+CG^2.
$$

Indeed, the two $(b,a)$ pairs are $(BU,GV),(GU,BV)$ with $UV=C$ the
common one and zero factors. These divisibilities follow by comparing
the two coordinates for each type of block. In particular $G>C$ and
$h=(G-B)/C$ is a positive integer. Multiplication by $h$ gives
$G\mid h-B^3$, hence $G<B^3$ for $B>1$ since $0<h<G$ and
$\gcd(h,B)=1$.

## Three words

Let $D$ be the product on all-equal columns, and $T_i$ the product
on columns where word $i$ alone differs from the other two. Thus
$N=DT_1 T_2 T_3$ and $C_{ij}=DT_k$ when $k$ is the third index.
Put $A=G_{13}$, $B=B_{13}$, $C=C_{13}$. Then

$$
G_{12}G_{23}=AC/D,\qquad C_{12}C_{23}=AB D^2.
$$

The first identity counts a rise once if the endpoints rise or the
middle bit differs from two equal endpoints. All other columns contribute
none. The second follows from the partition above. Consequently

$$
C>D^3 B,\qquad b_3/b_1>D^3.
$$

Indeed each adjacent gain exceeds its agreement, and $A>C$.
Whenever $B>1$, we have $B^3>A>C>D^3 B$ and thus
$N>C^2 B>D^6 B^3>D^{21/2}$. The separate nested-pair exclusion in
[A4.10](2026-12-11-full-fibers.md) removes the qualification $B>1$. Even without
that exclusion, $B=1$ implies $A=C+1$ and
$G_{12}G_{23}>C_{12}C_{23}$ still gives $C>D^3$.

There is also an exact spacing formula. With $x=b_1/b_2$, $y=b_2/b_3$,

$$
\frac{(1-x)(1-y)(1-xy)}{xy}
 =D^3 h_{12} h_{23} h_{13}.                                    \tag{1}
$$

In the product of the three differences the numerators
$G_{ij}-B_{ij}$ multiply to $ND^2\prod h_{ij}$, and the denominator
after division by $xy$ is $G_{12}G_{23}B_{13}=N/D$.
In particular $(1-x)(1-y)>xy$, hence $x+y<1$ and $b_3/b_1>4$.
Every $T_i$ exceeds one. If $T_i=1$ the two comparisons involving
$i$ change disjoint sets, so each gain would exceed an agreement
containing the other's gain.

For the rational sums

$$
S=x+y+1/(xy),\qquad S'=1/x+1/y+xy,
$$

both $D(S+1/N)$ and $D(S'+1/N)$ are integers. Their difference is
$D^4 h_{12} h_{23} h_{13}$ by (1). To check integrality, reduce
$NS=b_1 a_2+b_2 a_3+b_3 a_1$ at each block. A term is zero except
on a rise, where it is $-1$ by the common target. Each nonconstant
binary column has exactly one rise in the cyclic order. Thus
$1+NS$ is divisible by $N/D$. The reverse cycle gives $S'$.

## Parity of any even subset

Select an even number of words from one fiber. Let $X$ be the product
on columns where the number of selected ones is odd and $Y=N/X$.
Then $-Y$ is a square modulo $X$ and $X$ is a square modulo $Y$.
In fact add half the selected words and subtract the other half to
obtain an integer vector $v$ with $\Phi(v)=1$, using the multiplicative
extension of $\Phi$. At a block $F_i$,

$$
(-1)^{v_i}\prod_{j\ne i} F_j^{v_j-v_i}=1\pmod {F_i}.
$$

Removing squares from the unit factors gives $-Y$ if $v_i$ is odd,
$X$ otherwise. Combine the local square roots by the Chinese remainder
theorem. For four selected words $X$ consists exactly of the blocks
with a three-to-one split.

For $N=n!/4$ in prime power blocks this gives the passing split
$(a,b)=(Y,X)$ of the project's A5.27
([prime profile](../../branches/A-prime-profile.md), opening definition and §A5.27).
At each tested odd prime the required symbol is one by the square
congruences. Thus for all sufficiently large $n$, A5.27 applies to $\operatorname{sf}(Y)$ and also
to $\operatorname{sf}(X)$ when the latter exceeds one, including the
support conclusions under their stated size conditions. Here
$\operatorname{sf}$ takes the squarefree representative modulo squares.
This use of A5.27 is separate from the elementary results below.

## When four divides the modulus

For three words and $4\mid N$, every odd $T_i$ is $1\bmod 4$.
If the block containing 2 varies, then $D\equiv3\pmod4$.
In all cases $D>1$.

Here are details including the reciprocity signs. Choose any two odd
$u=T_i$, $v=T_j$, and put $w=T_k$ for the remaining class. The pair
conditions or the parity result give

$$
-Du\text{ square modulo }vw,\quad
 -Dv\text{ square modulo }uw,\quad
 uv\text{ square modulo }Dw .
$$

If $D$ is even then $4\mid D$ and $u\equiv v\pmod4$ by the last
condition. If $D$ is odd then $4\mid w$ and $u\equiv v\equiv-D\pmod4$
by the first two. Thus $uv\equiv1\pmod4$.

Use Jacobi symbols on odd positive denominators, with value one at
denominator one. Write $D=2^e d$ with $d$ odd. Then
$(d/uv)=(uv/d)=1$ by quadratic reciprocity and the last square condition.
Also $(2/uv)^e=1$. Indeed if $e$ is odd then $e\ge3$ since $4\mid N$
and a single block contains the entire 2-part, so $uv\equiv1\pmod8$.
Consequently

$$
1=\left(\frac{-Du}{v}\right)\left(\frac{-Dv}{u}\right)
 =\left(\frac{u}{v}\right)\left(\frac{v}{u}\right).
$$

Reciprocity precludes $u\equiv v\equiv3\pmod4$.
There are at least two odd classes, so this covers every odd one and
forces $D\equiv3\pmod4$ when $D$ is odd.

For completeness, the symbol rules used here follow by a short counting
argument. For an odd prime $p$, set $m=(p-1)/2$. The nonzero squares
are exactly the $m$ roots of $z^m=1$ modulo $p$ by Fermat's elementary
permutation argument and the polynomial root bound. Thus $a^m$ is
the Legendre symbol for units, giving multiplicativity. Among the
residues of $a,2a,\ldots,ma$, write least absolute representatives.
Their absolute values permute $1,\ldots,m$ by reduction up to sign,
so multiplying gives the symbol as $(-1)^r$ with $r$ the number
of negative representatives. This gives $(-1/p)=(-1)^m$ and
$(2/p)=(-1)^{m-\lfloor p/4\rfloor}=(-1)^{(p^2-1)/8}$.
For positive odd $a$ coprime to $p$, summing the least positive residues and reducing
modulo two gives $r\equiv\sum_{k=1}^m\lfloor ak/p\rfloor\pmod2$.
Taking $a=q$ a distinct odd prime and adding the swapped floor sum
counts the $m(q-1)/2$ points in the positive integer rectangle
$[1,m]\times[1,(q-1)/2]$, split by the line of slope $q/p$.
This proves prime reciprocity. Multiplying over prime factors gives
the stated rules for odd denominators, since the sign exponents
$(u-1)/2$ and $(u^2-1)/8$ are additive modulo two under multiplication
of odd integers.

For $N=n!/4$ in prime power blocks with $n\ge8$, every block exceeds
$n/2$. For odd $p$, $m=\lfloor n/p\rfloor\ge1$ gives
$p^{v_p(N)}\ge p^m\ge mp>n/2$, using $2^{m-1}\ge m$.
For 2, the multiples of four alone supply at least two extra powers
besides those from the even integers, so $v_2(N)\ge\lfloor n/2\rfloor$.
Thus every triple has

$$
b_3/b_1>(n/2)^3.
$$

If the 2-block is constant the lower bound is even
$b_3/b_1>2^{3v_2(N)}$.

## Four words

Redefine $D$ as the product on columns where all four agree.
Write $T_i$ for the product on columns where $i$ alone differs from
the other three. Let $U_{ij}=U_{kl}$ be the product for the two-to-two
partition $ij\mid kl$, including both orientations. Then

$$
U_{13}^3 h_{13}h_{24}
 =U_{12}^3 h_{12}h_{34}+U_{14}^3 h_{14}h_{23}.                    \tag{2}
$$

To verify this, let $L$ be the product where all bits are one,
$Q_i$ the product where only $i$ is zero, and $P_{ij}$ the product
where exactly $i,j$ are one. For each pair $i<j$ with complement $k,l$,

$$
b_j-b_i=\gcd(b_i,b_j)C_{ij}h_{ij}
 =LQ_k Q_l P_{ij}\thinspace D T_k T_l U_{ij} h_{ij}.
$$

Multiplying by the complementary difference gives the common factor
$L^2 D^2\prod_i(Q_i T_i)$ times $U_{ij}^3 h_{ij}h_{kl}$, with each
difference taken positively. Substitute in the elementary identity
$(b_3-b_1)(b_4-b_2)=(b_2-b_1)(b_4-b_3)+(b_4-b_1)(b_3-b_2)$.

If $4\mid N$ then all odd products among the four $T_i$ and three
$U_{ij}$ have the same residue modulo four. If $D$ is odd the common
residue is $-D$. Indeed the triple omitting $l$ has all-equal product
$DT_l$ and isolated products $T_i U_{il}$ for $i\ne l$. If $D$ is even,
the triple result gives $T_i U_{il}\equiv1\pmod4$ for every such
ordered pair, proving the assertion by symmetry. If $D$ is odd,
omitting any $l$ with odd $T_l$ gives $DT_l\equiv3\pmod4$. For an
odd $U_{il}$ choose $i$ from its defining pair with odd $T_i$, which
is possible since at most one class is even. Then
$T_i U_{il}\equiv1\pmod4$, as required.
In particular if $D\equiv1\pmod4$, all seven classes occur, since
each of the six odd products is $3\bmod4$.
