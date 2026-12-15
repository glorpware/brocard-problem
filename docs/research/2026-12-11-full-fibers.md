# Full assignment fibers and nested pairs

The maps and pair criterion are from [A4.3](2026-12-11-assignment-lists.md). We improve the list bound in A4.5 by combining a cubic divisibility with a separate argument excluding a third word beside a nested pair.

Let $N=\prod_i F_i$ with $F_i>1$ pairwise coprime integers. For a binary word
$y$ set $b_y=\prod_i F_i^{y_i}$ and $a_y=N/b_y$. Use the full modulus throughout.
We have the following bounds for arbitrary targets.

1. The difference $b_y-a_y\bmod N$ has fibers of size at most two, and two is attained.
2. The unit-valued map with rows

   $$\Phi_i(y)=\prod_{j\ne i}F_j^{y_j}(-N/F_i)^{-y_i}\pmod {F_i}$$

   has fibers of size at most four. If a fiber contains two distinct words one of
   which contains the other coordinatewise, those are the only two words in it.

For the first assertion the distinct $b_y$ lie in $[1,N]$. The function
$b-N/b$ is strictly increasing there and ranges from $1-N$ to $N-1$.
Three integers in that range cannot be mutually distinct and congruent modulo $N$.
At $N=6$ with blocks $2,3$, the choices $b=1,3$ give differences $-5,1$.
They also collide for $\Phi$. The empty block system is immediate.

## What every pair must satisfy

In a $\Phi$ fiber, pass from the smaller $b$ to the larger. Let $G,B,C$
be the products on the gained, lost and unchanged blocks, respectively.
Then $N=GBC$ and $G>B$. The coordinate at block $i$ is $b$ on a zero
bit and $-1/a$ on a one bit. On unchanged blocks equality gives $G/B=1$
locally. On a gain it gives $-1/(B^2 C)=1$ by taking the ratio of
coordinates, and on a loss it gives $-G^2 C=1$. Hence

$$
C\mid G-B,\qquad G\mid 1+CB^2,\qquad B\mid 1+CG^2.
$$

In particular $G>C$. Put $h=(G-B)/C$. Multiplying $1+CB^2$ by $h$ gives
$G\mid h-B^3$. For $B>1$ we have

$$
G<B^3.
$$

Indeed $0<h<G$, so $G\ge B^3$ would imply $h=B^3$, impossible since
$h$ is coprime to $B$.

If $B=1$ then $G\mid C+1$ and $G>C$, hence $G=C+1$. The ordered pair
of numbers $G,C$ is then uniquely determined by $N=C(C+1)$.
Also the gained set is uniquely determined by $G$, by coprimality.

## No third word beside a nested pair

Assume a pair is nested, so that its larger word gains a product $A=C+1$
and loses nothing. Suppose a third word occurs. Split $A=TU$ according
as the third word has bit one or zero. On the other blocks, let $R$ be
the product where both endpoints have bit one and the third has zero,
$S$ the product where both endpoints have zero and the third has one,
and $D$ the product where all three agree. Then

$$
A=TU=RSD+1,\qquad N=A R S D.
$$

The five products $R,S,D,T,U$ are pairwise coprime. After dividing all
three $b$ values by their common factor their values are $R,TS,RA$,
in the order lower endpoint, third word, upper endpoint.

For the two pairs with the third word, the necessary divisibilities above
give, irrespective of ordering,

$$
UD\mid TS-R,\qquad TD\mid UR-S,\qquad
 TS\mid 1+DUR^2,\qquad UR\mid 1+DTS^2.                       \tag{1}
$$

If $TS<R$, then $1+DTS^2<1+DRS=A<UR$, contradicting (1).
Complementing all words preserves collisions because
$\Phi(\mathbf1-y)=\Phi(\mathbf1)\Phi(y)^{-1}$ and it reverses the order
of their $b$ values. Thus $TS>RA$ is also impossible. The third word
must lie strictly between the endpoints.

Both $R$ and $S$ exceed one. For instance, $R=1$ would give another
nested pair from the lower endpoint to the third word. It would have
to gain exactly the original set and hence have the original upper
endpoint. Complementation handles $S=1$. Also $T,U>1$. If $T=1$,
then $0<S-R<UD=AD$ contradicts (1). Complementation handles $U=1$.

Write

$$
h=\frac{TS-R}{UD},\quad j=\frac{UR-S}{TD},\qquad
 x=\frac{R}{TS},\quad y=\frac{S}{UR}.
$$

Here $h,j$ are positive integers, $0<x,y<1$, and $xy=1/A$.
By (1) the quantity $m$ below is a positive integer.

$$
m=\frac{1+DUR^2}{TS}\frac{1+DTS^2}{UR}-D^2RS
   =Dx+Dy+\frac{1}{ARS}.
$$

A second expansion yields

$$
hjD^3=\frac{D}{A}\big((A+1)RS-TS^2-UR^2\big)
      =1+(D-m)RS.                                              \tag{2}
$$

Complementing if necessary, take $R>S$. The cubic bound for the pair
from the third word to the upper endpoint gives $UR<S^3$. Therefore

$$
Dx=\frac{(A-1)U}{AS^2}<\frac SR.
$$

Also

$$
h(Dx)^2=(1-x)\frac{A-1}{A}\frac{R}{S^2},
 \qquad j(Dy)^2=(1-y)\frac{A-1}{A}\frac{S}{R^2}.
$$

In particular $(Dx)^2<R/S^2$ and $Dy<\sqrt S/R$. Combining the two
bounds on $Dx$ gives $(Dx)^3<1/S$.

Since $RS\ge6$ and $A\ge7$, we obtain

$$
1\le m < \frac{S+\sqrt S}{R}+\frac{1}{ARS}
 \le 1+\frac1{\sqrt2}+\frac1{42}<2,
$$

so $m=1$. If $S\ge6$ then

$$
m<S^{-1/3}+S^{-1/2}+\frac1{42}
 <\frac59+\frac5{12}+\frac1{42}=\frac{251}{252},
$$

a contradiction. For $S=2,3,4,5$ we have
$S<R<S+\sqrt S+1/(AS)\le S+\sqrt S+1/14$.
Using the respective upper bounds $3/2,7/4,2,9/4$ on $\sqrt S$ and
coprimality, the only possible $(S,R)$ are
$(2,3),(3,4),(4,5),(5,6),(5,7)$.

For $D\ge2$, (2) now gives
$RS\equiv 1+D+D^2\pmod {D^3}$, since $(1-D)(1+D+D^2)=1-D^3$.
The displayed representative lies strictly between $0$ and $D^3$.
As $RS\le35$, we have $D\le5$. For $D=2,3,4,5$ respectively the
possible positive residues lifted through 35 are
$\lbrace7,15,23,31\rbrace,\lbrace13\rbrace,\lbrace21\rbrace,\lbrace31\rbrace$.
None occurs among $6,12,20,30,35$.

If $D=1$ then (2) gives $h=j=1$. We can now complement independently
of our previous choice to ensure $T>U$, since both exceed one and
are coprime. From $TS-R=U$ and $UR-S=T$ we get
$(TU-1)S=U^2+T$. But

$$
2(TU-1)-(U^2+T)=(2U-1)(T-U)+(U-2)(U+1)>0,
$$

contradicting $S\ge2$. This proves the nested-pair assertion.

## Excluding five

Order five coimages by increasing $b$. On any column $x\in\lbrace0,1\rbrace^5$
set $f_{ij}(x)=[x_i<x_j]-[x_i=x_j]$. With weights in lexicographic
pair order

$$
(5,4,4,2,\quad 4,3,4,\quad4,4,\quad5)
$$

one has

$$
\sum_{i<j}c_{ij}f_{ij}(x)+3(3[x_1>x_5]-[x_1<x_5])\le0.
$$

Indeed, for the first three bits in increasing binary order, the maxima
over the four possibilities for the last two bits are
$0,0,0,0,0,0,-3,-9$. For a reproducible check, initialize the value
for each column to $9[x_1>x_5]-3[x_1<x_5]$, add $c_{ij}$ for each
rise and subtract $c_{ij}$ for each equal pair.

Weight each column by $\log F_i$ for its block and sum. Each pair
contributes a positive multiple of $\log(G/C)$. No nested pair can
occur, so the extra endpoint term is $3\log(B_{15}^3/G_{15})>0$.
This contradicts the column inequality.

These arguments do not exclude three or four incomparable words.
They apply in particular to factorial prime power blocks.
