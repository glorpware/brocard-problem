# Restrictions on a triple in one full unit fiber

This proof uses [the pair equations](2026-12-11-assignment-lists.md) and [the nested case](2026-12-11-full-fibers.md). It is unconditional. A triple is still possible as far as the conclusions here go.

Let three distinct words share a full unit target on pairwise coprime
integer blocks $F_i>1$ of product $N$. Put $b_i$ equal to the product on ones, $a_i=N/b_i$,
and order by $b_1<b_2<b_3$. The unit at each block is $b_i$ on zero
bits and $-1/a_i$ on one bits, modulo that block. Write $D$ for the
product on all-equal columns. Let $G_{ij},B_{ij},C_{ij}$ be the
products of blocks on rises, falls and unchanged bits in a pair $i<j$.
By A4.3, A4.9 and A4.10, for every such pair

$$
B_{ij}>1,\qquad C_{ij}\mid G_{ij}-B_{ij},\qquad
 G_{ij}\mid 1+C_{ij} B_{ij}^2,\qquad G_{ij}<B_{ij}^3.
$$

Write $h_{ij}=(G_{ij}-B_{ij})/C_{ij}$ and use $G,B,C,h$ without
subscripts for pair $13$. Set $r=(B^3-h)/G$, a positive integer by
the cubic bound and multiplication of $1+CB^2$ by $h$ modulo $G$.

## The extreme gain is less than $B^{8/3}$

At least one of the following must hold.
* $G<B^2\sqrt D$ and $D<B^{2/5}$, so $G<B^{11/5}$.
* $h=D$, $r^3>4h^2$, $B\mid r^3-h^2$ and $G<B^{8/3}$.

These cases need not be disjoint as stated. Put

$$
x=b_1/b_2,\qquad y=b_2/b_3,\qquad t=x+y+1/N.
$$

Then $xy=B/G$ and

$$
(1-x)(1-y)=D^3 h_{12}h_{23} B/C.                         \tag{1}
$$

Indeed $C_{12} C_{23} C=ND^2$, since each nonconstant column
has one agreeing pair. Also $G_{12}G_{23} B=N/D$ by counting
cyclic rises, proving (1). Thus $C>D^3B$. Multiplying (1) by
$(1-xy)/(xy)$ gives $D^3 h_{12} h_{23} h\ge1$, so $x+y<1$
and $B/G=xy<1/4$. The denominators of $x,y$ divide $N$, hence
$0<t\le1$.

Both

$$
u=D(t+G/B),\qquad v=D((G/B)t+r/B^2)
$$

are integers. Indeed, $N/D$ divides $1+b_1a_2+b_2a_3+b_3a_1$
by reduction at every nonconstant block. On its unique cyclic rise
$i\to j$ the common unit makes $b_i a_j=-1$ modulo the block,
and the two other products vanish. This gives integrality of $u$.
The reverse cycle gives $D(1/x+1/y+xy+1/N)$, which equals $v$
since $B/G+(1-G/B)/N=r/B^2$.

Put $s=DBt=Bu-DG$ and

$$
m=(h s-D r^2)/B^2=B s-r v .
$$

The second equality follows from $h=B^3-rG$, so $m$ is integral.
Also $r\equiv B^2\pmod h$ since $G\equiv B\pmod h$ and
$\gcd(h,B)=1$. Thus

$$
h\mid D r+m.                                               \tag{2}
$$

Suppose $m\ge1$. Then $t>B/(Dh)$ and $h>B/D$, so
$B^3>G>hC>D^2 B^2$ and $D^2<B$. Consequently

$$
m/h<D/B\le1/2.
$$

For the last inequality use $B\ge D^2+1\ge2D$. Also

$$
\frac{Dr}{h}<\frac{DB^3}{h^2 C}
 < t^2\frac{D^3 B}{C}
 \le t^2(1-t+1/N+B/G)
 \le 4/27+1/N+B/G<1/2 .
$$

Here we used (1), $t^2(1-t)\le4/27$, $B/G<1/4$ and $N\ge10$
since $B\ge2$, $G>4B$. This contradicts (2), proving $m\le0$.

If $m<0$ then $Dr^2>B^2$ and $G<B^3/r<B^2\sqrt D$.
As $G>C>D^3 B$, this gives $D<B^{2/5}$.

If $m=0$ then $h s=D r^2$. We have $\gcd(h,r)=1$ since $h$
is coprime to $B$ and $rG+h=B^3$. Also $s(GC/D)=1+N(x+y)$
is one modulo $D$, since on constant columns the products
$b_1a_2,b_2a_3$ vanish. Hence $\gcd(s,D)=1$, so $h=D$ and
$s=r^2$. It follows that

$$
r^2/(Bh)=t>2\sqrt{B/G}>2\sqrt r/B,
$$

which gives $r^3>4h^2$. Finally $B\mid G^3+h$ by multiplying
$1+CG^2$ by $h$ modulo $B$ (the other changed-block condition
in A4.3). Thus $r\equiv G^2\pmod B$ and $B\mid r^3-h^2$ by $rG\equiv-h\pmod B$
and $\gcd(h,B)=1$. This yields $r^3>B$ and $G<B^{8/3}$.

## Both orientations for the middle word

Let $p_i$ be the product where word $i$ alone is one and $q_i$
the product where it alone is zero. Then

$$
q_1>1,\quad p_2>1,\quad q_2>1,\quad p_3>1,
 \qquad p_1q_3>1 .
$$

In particular at least five of the six oriented classes occur.

Dividing $b_i$ by their all-one factor gives the ordered numbers
$c_i=p_i q_j q_k$ for $\lbrace i,j,k\rbrace=\lbrace1,2,3\rbrace$.
We have $G_{ij}=p_j q_i$, $B_{ij}=p_i q_j$, $C_{ij}=D p_k q_k$.
The inequalities $G_{12}>C_{12}$ and $G_{13}>C_{13}$ imply
$q_1^2>D^2 q_2 q_3$. Reversing the order and complementing
every bit preserves collisions (each unit becomes its negative
inverse), giving $p_3>1$ as well. A4.10 gives $B=p_1 q_3>1$.

Suppose $q_2=1$. Then $p_1=B_{12}>1$, and the adjacent margins give

$$
p_2 q_1>D p_3 q_3,\qquad p_3>D p_1 q_1,\qquad
 p_2>D^2 p_1 q_3 .
$$

For each $i$, the other two $c$ values agree modulo $p_i$ by
the common unit on the zero bits there. Thus $p_1 p_3$ divides
$c_1-c_2+c_3$ and $p_2 p_3$ divides $-c_1+c_2+c_3$. These
numbers are positive and less than $c_3=p_3 q_1$ and $2c_3$,
respectively. Hence $q_1>p_1$ and $2q_1>p_2$.
If $q_3=1$, then $G=p_3q_1>D p_1 q_1^2>B^3$, impossible.
Thus $q_3\ge2$ and

$$
p_1^3>p_2 q_1>2p_1(p_1+1)
$$

by A4.9 for pair $12$. In fact $p_1\ge4$, as $p_1=2$ fails
this inequality and $p_1=3$ gives $p_2\ge7$, $q_1\ge4$,
$p_2 q_1\ge28$.

Now

$$
G=p_3 q_1>D p_1 q_1^2>D^5 p_1^3 q_3^2/4\ge B^2\sqrt D.
$$

The first part forces $h=D$. But $C=D p_2$ gives

$$
p_3=(B+D^2 p_2)/q_1<2/D^2+2D^2\le4D^2 ,
$$

whereas $p_3>D p_1 q_1>4D^2$ by $p_1\ge4$ and
$q_1> D^2 p_1 q_3/2$. This excludes $q_2=1$.
Reversing and complementing excludes $p_2=1$.
