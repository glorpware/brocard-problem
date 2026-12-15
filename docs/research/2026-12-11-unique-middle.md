# At most three words, with middle ratios determined by the extremes

Only the part through integrality of $m$ in the linked proof is needed. The later case split is independent of this argument.

In the notation of [the cyclic argument](2026-12-11-triple-restrictions.md), fix the extreme pair products $G,B,C$
over **all** ordered triples with a common full target within each
triple. The target need not be the same across triples. Then the
all-equal product $D$ and the unordered pair of successive ratios
$\lbrace b_1/b_2,b_2/b_3\rbrace$ are unique, if a triple exists at all.

Indeed $C>D^3B$, $G=B+hC<B^3$ and $0<t\le1$. We first show
$D^2<B$. Otherwise

$$
h<B^2/D^3\le B/D,\qquad r<B^3/G<B^2/D^3\le B/D .
$$

But $s=DBt$ and $B^2\mid h s-D r^2$ by the cyclic identity.
The two positive terms $h s$ and $Dr^2$ would each be less than
$B^2$, hence equal. Then $D\mid h$ because $\gcd(s,D)=1$.
To see this coprimality, use $s(GC/D)=1+N(x+y)$, which is one
modulo $D$ by inspecting the two products $b_1a_2,b_2a_3$ on
all-equal columns. This contradicts $h<B/D\le D$.

For another such triple write $D',s',t'$ for the corresponding
parameters. The two congruences give

$$
B^2\mid h(sD'-s'D),\qquad
 |sD'-s'D|=BDD'|t-t'|<B^2.
$$

Since $\gcd(h,B)=1$ we have $sD'=s'D$. Coprimality gives
$D'=D$ and $s'=s$. Consequently $x+y=t-1/N$ and $xy=B/G$
are fixed, as claimed.

Thus no four distinct words in one full target exist. Otherwise
apply uniqueness to triples $124$ and $134$ in order of increasing
$b$. The first successive ratios differ, so swapping is forced
and $b_1 b_4=b_2 b_3$. Coprimality gives the same additive
relation $x_1+x_4=x_2+x_3$ for the four bits at every block.
Hence pairs $12$ and $13$ change disjoint sets of blocks, since
a binary bit cannot change to both other bits in such a relation.
Now $G_{12}>C_{12}\ge G_{13}>C_{13}\ge G_{12}$, a contradiction.

With the block system also fixed, uniqueness gives at most two
possible patterns on the nonconstant columns of a triple with these
extreme products. Indeed the reduced fractions $x,y$ determine,
by their numerator and denominator blocks, the signed changes in
each of the two steps. Every nonconstant binary column is uniquely
specified by these changes. Interchanging $x,y$ corresponds precisely
to reversing and complementing the three rows on these columns.
Constant columns may still be chosen independently when the target
is free, since the ratios of the unit coordinates depend only on
the differences of the words.

## Recovering the only possible middle ratios

Use the cyclic congruence and $D^2<B$ above.
Given the blocks and the extreme gain, loss and agreement products,
one can decide existence of a triple in time polynomial in the bit
length of $N$. The full unit target may be free, or one may specify
both extreme words. This does not find the extreme pair in the first
place.

First reject data not partitioning the given blocks, inconsistent prescribed endpoints, $G\le B$, $B\le1$, failure of either $C\mid G-B$ or $G\mid1+CB^2$, or $G\ge B^3$. These checks are necessary by A4.3 and A4.9–10. Then $h,r$ are positive integers coprime to $B$.

Compute $A$ as the least residue of $r^2 h^{-1}$ modulo $B^2$.
It is positive since $rG+h=B^3$ and $\gcd(h,B)=1$.
For any triple the integer $k=(AD-s)/B^2$ satisfies

$$
\frac{A}{B^2}-\frac1B\le\frac{k}{D}<\frac{A}{B^2},
 \qquad \gcd(k,D)=1,\qquad D\le L=\lfloor\sqrt{B-1}\rfloor.
$$

This follows from $s=DBt$ and $0<t\le1$, with $\gcd(s,D)=1$.
Two distinct fractions of denominators at most $L$ differ by at
least $1/L^2>1/B$. Also $k\ge0$, as any negative such fraction
is at most $-1/L$.

Here is a short way to find the candidate. Keep a bracket
$a/b< A/B^2\le c/d$ with $bc-ad=1$, starting at $0/1,1/1$.
While $b+d\le L$, compare the mediant $(a+c)/(b+d)$ to $A/B^2$.
If strictly smaller, add the right numerator and denominator to the
left ones. Otherwise add the left ones to the right ones. Both
operations preserve the determinant and bracket. Perform each run
of identical operations in one step by computing the largest positive
integer number of repetitions allowed by the corresponding linear
comparison and denominator bound. The number of runs is logarithmic
in $L+1$, since in two alternating runs the sum of denominators
at least doubles. At termination $a/b$ is the greatest eligible
fraction strictly below $A/B^2$. Indeed any strictly intervening
fraction $p/q$ between the bracket endpoints has
$q=b(cq-dp)+d(bp-aq)\ge b+d$.

Check the lower interval bound on $a/b$. If it passes, take
$D=b$, $k=a$, recover $s=AD-kB^2$, and test the roots of

$$
z^2-\left(\frac{s}{DB}-\frac1N\right)z+\frac BG=0 .
$$

Require rational roots in $(0,1)$, testing the discriminant by integer
square roots. For each of the two orders of the roots, the numerator
and denominator blocks of each reduced fraction give the falls and
rises in the corresponding step. Check that they are whole blocks
and specify compatible binary columns. Constant columns can be set
to zero with a free target, or to the prescribed endpoint bits if
the extremes are given. Finally check the resulting three ordered
words against the prescribed extreme data and all full unit coordinates.
Correctness follows from the necessary reconstruction above and direct
verification of any accepted candidate. All steps use a polynomial
number of operations on integers of bit length polynomial in $\log N$.
