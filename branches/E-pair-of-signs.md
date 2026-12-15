# Using both orientations of the residue matrix

As in [E3.76](E-cross-residue-rank.md), let $n\ge8$, $N=n!/4$,
$W=\log N$, $ab=N$ with $a,b$ positive and coprime. Call a
sequence of these splits balanced if $\log a/W,\log b/W\to1/2$.
For each of $a,b$ let $P_a,P_b$ be its odd prime factors,
$R_a,R_b$ the subsets congruent to one modulo four. In binary
notation put $[q/p]=(1-(q/p))/2$ and write

$$
j_+=\operatorname{rank} _ {\mathbb F_2}([q/p]) _ {p\in P_a,q\in R_b},
 \quad
 j_-=\operatorname{rank} _ {\mathbb F_2}([q/p]) _ {p\in P_b,q\in R_a}.
$$

The choice of direction matters. If $a,b$ are consecutive and
$b=a+1$, these are the two directions associated with the two
signs of the root $m=2a+1$.

### E3.95 A one-third exponent in at least one direction

**Plain statement:** For any fixed $0<\tau<1/3$, along balanced
splits we have

$$
\max(j_+,j_-)\gg_\tau n^\tau\log n.
$$

This still holds after deleting primes whose blocks have total
weight $o(W)$, with a block at $p$ weighted by $v_p(N)\log p$.
The direction may vary.

**Proof idea:** Some factor has many primes congruent to one
modulo four near the top of the factorial. Use it for the columns.
The other factor has to carry half the logarithm of $N$. Since
every one of its odd primes can supply a row, we can work near
the square-root cutoff on that side.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.third_power`](../lean/drafts/ThirdPowerRank.lean) — The finite rank bound in the chosen direction, with prime counts, endpoints and quadratic sieve as inputs.

**Proof.** Choose $0<\delta<1/2$ so small that

$$
\tau/(1-\delta)+\tau/(1/2-\delta)<1.
$$

In units of $W$, the primes $1\bmod4$ above $n^{1-\delta}$
have weight $\delta/2+o(1)$ by [B8.23](B-modular.md). One factor
therefore supplies at least $\delta/4+o(1)$ after deletions.
The primes up to $n^{1/2-\delta}$ have total weight
$1/2-\delta+o(1)$, including two which contributes $o(1)$.
So the opposite factor supplies at least $\delta+o(1)$ in the
higher range for rows.

Apply the dyadic extraction in [E3.76–78](E-cross-residue-rank.md).
With upper endpoints $n^x,n^y$ in the two ranges we have
$x\ge1-\delta$, $y\ge1/2-\delta$, and counts
$\gg_\delta n^x/\log n,\gg_\delta n^y/\log n$ respectively.
For $H=n^\tau\log n$ take products of $\lfloor n^\tau/x\rfloor$
columns and $\lfloor n^\tau/y\rfloor$ rows. Both products are
bounded by $e^H$, and the two logarithmic counts are at least
$(1-\tau/x-o(1))H$ and $(1-\tau/y-o(1))H$ by E3.78. Thus for any
fixed $\lambda>0$ the rank $j$ in this direction satisfies

$$
j\log2\ge(1-\tau/x-\tau/y-2\lambda-o(1))H
$$

by E3.77. Choose $\lambda$ small compared with the fixed margin.
Only the onset depends on the balance and deletion errors.

### E3.96 Nondegenerate subspaces on the two signs

**Plain statement:** Suppose $b=a+1$ and $32\mid N=ab$.
For $i=a,b$, let $T_i$ be its primes $p\equiv3\bmod4$ with
$v_p(N)$ odd, $t_i=|T_i|$ and
$h(t)=2\lfloor\max(0,t-1)/2\rfloor$. In the twist notation of
[E3.93–94](E-twist-pairing.md), the two-primary Tate–Shafarevich
groups of $C_1,C_{-1}$ have orthogonal elementary abelian direct
summands of dimensions at least

$$
d_+=2\max(0,j_+-1)+h(t_b),\qquad
 d_-=2\max(0,j_--1)+h(t_a)
 \tag{1}
$$

respectively. Each comes from (1) of E3.93. No nonzero element
of either summand is twice another element of the ambient group.

**Proof idea:** Choose the unrestricted side as the rows and
impose one parity condition. Combine an invertible minor using
regular columns with an even block of pairs of exceptional primes.
The intervening entries cannot create a kernel. A nondegenerate
space injects into the Tate–Shafarevich group and splits off.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.rank_cost`](../lean/drafts/ParityRank.lean) — The rank lost by imposing one parity condition on the rows.

**Proof.** For $D=1$ take the row side $a$ and the column side
$b$. For $D=-1$ take the row side $b$ and the column side $a$.
In either direction the row primes are unrestricted, and the
allowed column primes are precisely the regular primes $R_i$
and the exceptional primes $T_i$ on the column side $i$. Restrict
each side separately to vectors having even parity at primes
$3\bmod4$, so all products lie in $V_D$. By (2) of E3.94
the row space is isotropic. Indeed for $D=1$ its matrix
$uu^\top$ vanishes on this hyperplane and for $D=-1$ its
matrix is already zero. Against regular columns the cross entries
are the indicated $[q/p]$ in both orientations by quadratic
reciprocity. Restricting the rows costs at most one in rank.
The regular columns pair trivially with the whole column space.

On the parity-restricted exceptional coordinates the form is the
ordinary dot product. This is immediate on $b$ for $D=1$ and
the extra $uu^\top$ term on $a$ for $D=-1$ vanishes there.
If $t_i>0$, select one distinguished prime and $h(t_i)$
others, pairing each with the distinguished prime. Their Gram
matrix is $J+I$ with $J$ all ones, invertible since $J^2=0$
in this even dimension. For $t_i=0$ take the zero space.
Together with an invertible rank-size minor of the restricted
rectangle this gives exactly the three-block argument of
[E3.80](E-regular-columns.md), including empty blocks.

The resulting nondegenerate space maps into
$\operatorname{Sha}(C_D)[\widehat\phi_D]\subseteq \operatorname{Sha}(C_D)[2]$ injectively, since we used the
pullback of its pairing. Any element of the ambient two-primary
group pairs with this finite space by a functional valued in
$\tfrac12\mathbb Z/\mathbb Z$. Subtract its unique representative
in the space to obtain an orthogonal complement, as in
[E3.79](E-cross-residue-rank.md). Every double is orthogonal
to all elements killed by two, proving the last assertion.
In particular each nonzero vector gives a quartic with points
over all completions and **no rational point**. We use neither
finiteness of the whole group nor a formula for the full Selmer
group at negative sign.

For the positive sign alone E3.80 with the full space of FS1 and
FS7 gives the stronger bound $2j_++2\lfloor t_b/2\rfloor$.
Here we have used just the same restricted family on both signs.

### E3.97 A combined bound at every Brown index

**Plain statement:** If $t_i>0$ in E3.96 then the corresponding
$2\max(0,j-1)$ in (1) can be replaced by $2j$. Use also the
full positive-sign form of FS1 and FS7, allowing signed representatives
outside the restricted $V_1$. At a Brown index $n\ge8$
let $U=t_a+t_b$. We can choose the two summands with dimensions
$s_+,s_-$ satisfying

$$
s_++s_-\ \ge\ 2(j_++j_-)+2\left\lfloor\frac{U-1}2\right\rfloor.
 \tag{2}
$$

Consequently, for each fixed $\epsilon>0$ and every sufficiently
large Brown index,

$$
s_++s_-\ge U+n^{1/3-\epsilon},\qquad
 \max(s_+,s_-)\ge\left(\frac{\log2}4-o(1)\right)\frac n{\log n}.
 \tag{3}
$$

We do not specify which sign attains the second bound.

**Proof idea:** A single exceptional prime can correct the parity
of a row without changing its regular entries. A modification of
the row block does not affect the invertibility proof. The parity
of the odd neighbor prevents simultaneous worst losses. The total
exceptional count is independent of the split.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.repaired_minor`](../lean/drafts/RepairedMinor.lean) — The nonsingular three-block form after correcting row parity.
- [`Brocard.Draft.CrossResidue.signed_sum`](../lean/drafts/RepairedMinor.lean) — The loss of at most two from both signs together, before rounding.

**Proof.** In the direction with column side $i$ and $t_i>0$,
take any nonsingular $j$ by $j$ regular minor. For each row prime
congruent to three modulo four replace its vector by the sum with
the distinguished exceptional column of E3.96. Now take the same
$h(t_i)$ pairs as before. All vectors are in $V_D$ and the
regular minor $J_0$ has not changed. The selected form is

$$
\begin{pmatrix}Y&J_0&X\cr J_0^\top&0&0\cr X^\top&0&J+I\end{pmatrix}.
$$

The second block row of a null vector equation kills the first
input. The third kills the last and the first then kills the
middle, regardless of $Y,X$. This also proves independence of
the modified vectors. The splitting proceeds as in E3.96.
This refinement uses a suggestion from its independent AI referee.

Write $\eta_i=t_i\bmod2$ in $\lbrace0,1\rbrace$. In the negative direction
we now have $s_-\ge 2j_-+t_a-2+\eta_a$, including $t_a=0$
by (1). The full positive form in [E3.80](E-regular-columns.md)
gives $s_+\ge 2j_++t_b-\eta_b$. If $b$ is odd then $b\equiv1\bmod32$
and $\eta_b=0$. Otherwise $a\equiv-1\bmod32$ and $\eta_a=1$.
Thus $\eta_a\ge\eta_b$ and the sum is at least
$2(j_++j_-)+U-2$. Round up to an even integer to obtain (2).

The consecutive split is balanced, so take
$\max(0,1/3-\epsilon)<\tau<1/3$ in E3.95. This absorbs the
bounded loss in (2). Finally $U$ counts **all** primes
$p\equiv3\bmod4$ with odd $v_p(n!)$, so
$U\sim(\log2)n/(2\log n)$ by [E3.71](E-selmer-growth.md).
Halving the sum proves the last assertion. The estimates in (3)
are conditional on being a large Brown index, with no assumption
that such indices exist. They do not give an upper bound or a
contradiction.
