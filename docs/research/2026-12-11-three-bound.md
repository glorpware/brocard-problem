# At most three words in any full unit fiber

This is a second, independent proof of [the three-word bound](2026-12-11-unique-middle.md). The only prior result used below is [the nested-pair exclusion A4.10](2026-12-11-full-fibers.md). No abc hypothesis is used.

Let pairwise coprime integer blocks $F>1$ have product $N$. A binary
assignment has $b$ equal to the product on bits one, and $a=N/b$.
At a block its full unit coordinate is $b$ modulo $F$ for bit zero,
and $-1/a$ modulo $F$ for bit one. For **any** simultaneous target
there are at most three assignments.

Suppose four distinct assignments have this target. Order them by
$b_1<b_2<b_3<b_4$, which are distinct by coprimality. For $i<j$
write $G_{ij},B_{ij},C_{ij}$ for the products of blocks on rises,
falls and equal bits. With the subscripts suppressed, we have

$$
N=GBC,\qquad b_j/b_i=G/B,\qquad C\mid G-B,\qquad G\mid 1+CB^2 .
$$

Indeed, the two $(b,a)$ pairs are $(BU,GV),(GU,BV)$ with $UV=C$.
On equal blocks compare the ratios of the two unit coordinates, and
on rising blocks compare $BU$ with $-1/(BV)$. In particular
$M_{ij}=G_{ij}/C_{ij}>1$. No pair is nested by A4.10, so each $B>1$.

## An integer from each middle word

In this section and below let $G,B,C$ without subscripts belong to
the extreme pair $14$. Put

$$
h=(G-B)/C,\qquad r=(B^3-h)/G,\qquad J=B^3/G .
$$

Here $r$ is integral by multiplying $1+CB^2$ by $h$ modulo $G$.
Since $0<h<G$, we have $r\ge0$, with equality impossible because
$\gcd(h,B)=1$ and $B>1$. Thus $1\le r<J$.

For $j=2,3$ let $D_j$ be the product on columns where rows $1,j,4$
agree. Define

$$
x=b_1/b_j,\qquad y=b_j/b_4,\qquad t_j=x+y+1/N .
$$

We claim that

$$
D_j\left(h t_j-\frac{r^2}{B}\right)\in B\mathbb Z.             \tag{1}
$$

In fact, both

$$
u=D_j(t_j+G/B),\qquad v=D_j\left((G/B)t_j+r/B^2\right)
$$

are integers. For $u$, reduce
$1+b_1 a_j+b_j a_4+b_4 a_1$ at every block outside $D_j$.
The directed cycle has exactly one rise on such a binary column.
There $b_i a_k\equiv-1$ on the rise $i\to k$ by the common unit
target. The other terms $b_i a_k$ vanish since $b_i$ or $a_k$ is
divisible by the block. Thus $N/D_j$ divides this sum including
the initial one, giving $u$. The reverse cycle gives integrality of

$$
D_j(1/x+1/y+xy+1/N)
 =D_j\left((G/B)t_j+B/G+(1-G/B)/N\right)=v,
$$

since $xy=B/G$ and $B/G+(1-G/B)/N=(B^3-h)/(B^2G)$.
Now (1) follows from

$$
D_j(h t_j-r^2/B)=B^2(Bu-D_jG)-r B v ,
$$

using $h=B^3-rG$.

Also $0<t_j\le1$. To check the upper bound, observe that

$$
\frac{(1-x)(1-y)(1-xy)}{xy}
 =D_j^3 h_{1j} h_{j4} h_{14}\ge1,
 \qquad h_{ik}=(G_{ik}-B_{ik})/C_{ik}.
$$

Indeed $C_{1j}C_{j4}C_{14}=ND_j^2$, as each nonconstant column
has one agreeing pair. Also $G_{1j}G_{j4}B_{14}=N/D_j$ by counting
cyclic rises. This proves the formula by substitution. It implies
$(1-x)(1-y)>xy$, so $x+y<1$. Each of $x,y$ has denominator
dividing $N$, giving $1-x-y\ge1/N$.

## Four-row estimates

Write $x_i$ for the bit of row $i$ in a given column. We may suppose $b_1 b_4>b_2 b_3$. Equality would imply
$x_1+x_4=x_2+x_3$ on each column of bits by coprimality.
Then the changed sets for pairs $12$ and $13$ would be disjoint.
Each pair's gain would exceed its agreement, which contains the
other pair's gain. This is impossible. If the sign is reversed,
complement all rows and reverse their order. Complementation sends
$b$ to $N/b$, and inverts each unit coordinate up to a common factor
$-1$ (compare the two bit formulas).

Write $D$ for the product on constant columns of the four rows,
$V=b_2/b_1$ and $s=x_1-x_2-x_3+x_4$ at each column. Write
$X=\prod F^{\max(s,0)}$, $Y=\prod F^{\max(-s,0)}$ and let $Z_0$
be the product of blocks with $s=0$. Then $X/Y=b_1 b_4/(b_2 b_3)>1$
and $Z_0\mid X-Y$. Indeed at a block $F$ the coordinate on a word
of bits $x$ is

$$
\left(\prod_{F'\ne F} (F')^{x(F')}\right)(-N/F)^{-x(F)}
 \pmod F.
$$

Multiply the coordinates of rows $1,4$ and divide by those of
$2,3$. At $s=0$ the displayed last factor cancels, leaving $X/Y=1$
modulo $F$. Thus $Z=X/Z_0>1$.

The following exact identities give the needed size bounds.

$$
B=D^{12} J^2 M_{14}^2 (V M_{23} Z)^3 M_{12}M_{24}M_{13}M_{34},
                                                               \tag{2}
$$

$$
B^3=D^{12} (D_j J M_{14})^3 (V M_{23} Z)^3
      (M_{12}M_{24})^{4-j}(M_{13}M_{34})^{j-1}
      \quad (j=2,3).                                           \tag{3}
$$

For a direct verification set $g_{ik}=[x_i<x_k]$,
$e_{ik}=[x_i=x_k]$, $b=[x_1>x_4]$. The exponents of a block in
$B,J,M_{ik},V,Z,D_j$ are respectively

$$
b,\quad 3b-g_{14},\quad g_{ik}-e_{ik},\quad x_2-x_1,\quad
 \max(s,0)-[s=0],\quad [x_1=x_j=x_4].
$$

Substituting these into the right side minus the left side in
exponents, omitting $D^{12}$, gives in each of (2), (3) for $j=2$
and (3) for $j=3$, in binary column order $0000$ through $1111$,

$$
(-12,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-12).
$$

Because $V,Z,M_{ik}>1$, identities (2) and (3) give respectively
$r^2<J^2<B$ and $D_j r h<D_j J M_{14}<B$. Hence

$$
0<D_j h t_j<B,\qquad 0<D_j r^2/B<D_j<B .
$$

By (1) these two numbers are equal. Consequently

$$
b_1/b_j+b_j/b_4=r^2/(Bh)-1/N
$$

for both middle words. Subtracting gives
$(b_3-b_2)(b_1 b_4-b_2 b_3)=0$, contrary to the strict inequalities.
This proves the bound. Existence of a triple is left open.
