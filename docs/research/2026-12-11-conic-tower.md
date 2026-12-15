# Recovering the residue orders of a unit through rational conics

## 1. What can be measured without finding the unit?

Let $D>1$ be positive squarefree, $K=\mathbb Q(\sqrt D)$, $\mathcal O$ its maximal order, $S$ the set of ramified rational primes and $r=|S|$. Let $\eta>1$ generate the totally positive units and let $G$ be the narrow class group of the maximal order. Write $2^s$ for the exponent of its 2-primary subgroup, with $s=0$ allowed. For any finite set $P$ of odd **unramified** primes put

$$
T_p=\ker(N:(\mathcal O/p\mathcal O)^\times\to\mathbb F_p^\times),\quad
 r_p=v_2(p-(D/p)),\quad R=\max_{p\in P}r_p
$$

with $R=0$ for an empty list. Write $U=\prod_{p\in P}T_p(2)$ for the product of their 2-primary parts. Projecting to $T_p(2)$ always means the canonical group projection, with kernel the odd part. All these finite groups are written additively. Let $v\in U$ be the image of $\eta$, so the order of its $p$-coordinate is $2^{\lambda_p}$. We seek the $\lambda_p$.

Identify the vector space $E=\mathbb F_2^S$ with the products $J_d$ of ramified prime ideals, indexed by products $d$ of distinct members of $S$. The identity vector is $d=1$. The map to $G$ has image $G[2]$ and a single nonzero relation $d_\ast= \operatorname{sf}(\operatorname{Tr}\eta+2)$, with $J_{d_\ast}=(\alpha)$ for totally positive $\alpha$ satisfying $\alpha/\bar\alpha=\eta$. This uses the maximal-order statement of B5.12 and A6.84.

**Recovery theorem.** A sequence of finite subgroup computations using rational norm equations determines $d_\ast$ and every $\lambda_p$ simultaneously. More precisely, for $k\ge 1$ one computes a subgroup

$$
\mathcal H_k\ \subseteq E\times U/2^kU
$$

by at most $rk(k+1)/2$ rational norm solves, none of which needs a specified integral generator of a principal ideal. Each $\mathcal H_k$ contains the reductions of

$$
\lbrace(1,2jv):j\in\mathbb Z\rbrace\ \cup\space
 \lbrace(d_\ast,(2j+1)v):j\in\mathbb Z\rbrace.                               \tag{1}
$$

Under reduction, the next subgroup maps into the preceding one. For $k\ge\max(1,s,R,s+R-1)$ **equality** holds with (1), without any reduction since $2^kU=0$. One can certify termination without knowing $s$. These assertions count norm equations only. Integer sizes, finding a rational point on a conic, factoring and the costs of computing with ideals remain separate issues.

For $F=n!=Dz^2$, $n\ge4$, write $m+\sqrt F=\eta^h$ at a Brown solution and take $P$ to contain the unramified odd primes through $n$. For ramified odd primes the indicator $p\mid d_\ast$ is already $\lambda_p$ by A6.84. Thus every odd block of $F/4$ can be assigned as in A6.80, without class numbers or a real fundamental unit as inputs. Precisely, put the blocks with largest $\lambda_p$ among the odd primes dividing $F/4$ in the upper neighbor and the other odd blocks in the lower. Try the entire dyadic block on either side. An adjacent pair, upper larger by one, is equivalent to a Brown solution. The necessity uses the fact from A6.80 that the upper member has an odd prime. There is no assertion that the procedure beats direct square testing.

## 2. A group of chains

Let $\mathcal I$ be the group of fractional ideals prime to $P$, modulo ideals of positive rationals that are units at $P$. Let $\mathcal T$ be the group of totally positive elements of $K$ which are units at $P$, modulo those same rationals. A unit at $P$ means valuation zero at **every** prime above any member of $P$. Write $b:\mathcal T\to\mathcal I$ for the principal ideal map and $w:\mathcal T\to U$ for the reductions of $x/\bar x$, projected as above. Write both groups additively even when an element is specified by a generator in multiplicative notation.

By prime ideal factorization, $\mathcal I$ has one infinite cyclic factor for each allowed split prime, one order-two factor for each ramified prime and no other factors. In particular $\mathcal I[2]=E$. We have $\mathcal I/b\mathcal T=G$. Indeed one can always move a fractional ideal away from a finite set of primes by multiplication by a totally positive element. To see the required approximation, for specified integer valuations at finitely many prime ideals clear denominators by a positive rational integer. Prescribe each resulting nonnegative valuation by a congruence modulo one higher prime ideal power, combine by the Chinese remainder theorem, and add a large positive rational integer in the common modulus for total positivity. The kernel of $b$ consists of the images of the totally positive units, hence $w(\ker b)=\langle2v\rangle$.

A chain of length $k$ consists of $I_0,\ldots,I_k\in\mathcal I$ with $I_0\in E$ and $x_0,\ldots,x_{k-1}\in\mathcal T$ satisfying

$$
b(x_i)=I_i+2I_{i+1},\qquad 0\le i<k.                             \tag{2}
$$

Its two outputs are $I_0$ and $V_k=\sum_{i<k}(-2)^i w(x_i)$ modulo $2^kU$. Take the image of the whole group of chains as $\mathcal H_k$. Truncation proves nesting in the sense above. For $I_0=0$ one may take $x_0$ to be any totally positive unit. For $I_0=J_{d_\ast}$ take $\alpha$ times any such unit. Take the remaining entries zero in additive notation. This proves inclusion of (1).

In $G$ one has $[I_i]=(-2)^{k-i}[I_k]$. Since $2[I_0]=0$, the class $[I_k]$ is killed by $2^{k+1}$. Thus $[I_i]=0$ for every $i\le k-s$. At $k\ge s$ the only possibilities for the first vector are $1,d_\ast$. At $k\ge s+R$ take totally positive generators $a_i$ of $I_i$ in the quotient, for $0\le i\le R$. Then $x_i-a_i-2a_{i+1}$ belongs to $\ker b$ for $i<R$. In the alternating sum for $V_k$ these identities telescope, since $2^RU=0$, leaving $w(a_0)$ modulo $\langle2v\rangle$. This proves equality in (1), also when $R=0$. To save the last step when $s,R\ge1$, take $k=s+R-1$. Then $[I_i]=0$ for $0\le i<R$, while $2[I_R]=0$. By the ramified generators $I_R=b(a_R)+J_e$ for some $e$. Since $2J_e=0$ in $\mathcal I$, the telescoping calculation is unchanged.

For a stopping rule, take $k\ge\max(1,R)$. First wait until the image in $E$ has dimension one, which identifies $d_\ast$. At each $p$ project the outputs at $1$ to a subgroup $B_p\le T_p(2)$ and the outputs at $d_\ast$ to a coset $a_p+B_p$. If this coset omits zero then all its elements have the same order, because a cyclic 2-group has linearly ordered subgroups. If it is the singleton zero the order is one. Either case settles $\lambda_p$ by (1). When (1) is exact one of the two cases holds at every $p$, since $B_p=\langle2v_p\rangle$ and $a_p=v_p$ is a representative. Thus the rule terminates. There is no need to test whether equality in (1) itself has been reached.

## 3. Building the subgroups with few norm equations

For a fixed $I\in\mathcal I$ the existence of $x$ and $I'$ with $b(x)=I+2I'$ is equivalent to $[I]\in2G$. For an actual representative ideal of absolute norm $c>0$, any such $x$ can be scaled by a positive rational to have norm $c$, since rational principal ideals have square norm. Conversely, if $N x=c$ and $x$ is totally positive and a unit at $P$, then $(x)/I$ has norm one. At split primes its valuations are opposite, and at all nonsplit primes they vanish. Thus its class in $\mathcal I$ is twice a computable element, by taking one of the two split primes in each pair with its signed exponent. This gives (2). The possible $I'$ for that choice differ exactly by $E$.

The test for $[I]\in2G$ is finite and binary. For every odd $p\mid D$, let $a=v_p(c)$ and use the sign

$$
\left(\frac{c p^{-a}}p\right)\left(\frac{-D/p}p\right)^a.         \tag{3}
$$

The second numerator is an integer quotient and the first is reduced as a rational unit. A positive principal norm has sign $+1$, since locally division by $(\sqrt D)^a$ makes the generator a unit and a unit norm is a square in the ramified residue field. These characters detect $G/2G$. Indeed the dimension is $r-1$. When $D\equiv1\bmod4$, the odd rows on split rational primes realize all patterns of product one by reciprocity and Dirichlet's theorem. For $D\equiv3\bmod4$, prescribe the residue modulo four as well to ensure splitting, so every odd pattern occurs. When $2\mid D$, choose the residue modulo eight to ensure splitting by adjusting $(2/q)$ independently while keeping the residue of the auxiliary prime $q$ modulo four fixed. In each case take a prime away from $P$ and $2D$, and use a prime ideal of norm $q$. Thus the number of patterns is at least $2^{r-1}$. This also works for $D=2$. In particular (3) on the initial vectors gives exactly $W_1$.

After this test a rational point on $X^2-DY^2=c$ with the stated positivity and local unit requirements exists by the class argument. Even enumeration with increasing denominator and numerator bounds terminates. Starting with an unrestricted rational point one can also change the overall sign and remove any opposing valuations at split primes in $P$ by multiplying by $z/\bar z$ using the approximation argument in §2. There are no valuations to remove at inert primes. This describes the mathematical input without a computational complexity assumption.

Here is why one solution per required step suffices. If $x,x'$ are two choices for a fixed $I$, their ratio after rational rescaling has norm one and is totally positive. Every such $t$ equals $z/\bar z$ with $z=1+t$. One may divide $z$ by rational prime powers to put it in $\mathcal T$, since $t$ being a unit at $P$ implies equal valuations at the conjugate primes there. Thus $x'-x=2y$ in $\mathcal T$ for some $y$ (take the class of $z$). A change at step $i$ of the form

$$
x_i\longmapsto x_i+2y,\quad I_{i+1}\longmapsto I_{i+1}+b(y),
 \quad x_{i+1}\longmapsto x_{i+1}+y                               \tag{4}
$$

preserves the chain, omitting the last term when $i+1=k$. This leaves the output unchanged, with the possible final discrepancy divisible by $2^k$. Each change on a prefix extends to a change on the next length by including the last term if needed.

Maintain a list of actual chains generating all chains under integer combinations and (4). At length zero start with the $r$ ramified generators. For a list of size $m$ at length $j$, the coefficient vectors in $\mathbb Z^m$ admitting one more step are the kernel of (3) on the last ideal. This sublattice has a basis of $m$ vectors. Explicitly take twice the pivot unit vectors for independent columns of the binary matrix and each remaining unit vector minus its binary combination of pivots. Solve one conic for each of these $m$ chains, adjoining one further step. Also include $r$ chains zero except for $I_{j+1}$ in the ramified basis. Every extendible prefix is equivalent under (4) to a combination of the selected prefixes. Subtract the corresponding extensions. A chain with zero prefix has $x_j$ twice some $y$ by the norm-one argument, hence by (4) it reduces to a choice in $E$ at $I_{j+1}$. This proves induction without computing any relations among generators. The list size is at most $(j+1)r$ before step $j+1$, giving the claimed count. Reading the finite image and its projections requires only finite abelian groups.

## 4. A nested class-group criterion

For an integer $u\ge0$ put $P=\lbrace p\mid f_{u+2}\rbrace$ with $f_j$ as in B5.16, so that $r_p\ge u+2$ throughout $P$. The discussion also works for any such set of odd unramified primes. At depth $k$ keep the first coordinates whose second coordinate has some representative in $U[2^{u+1}]$. Call the subgroup kept $E_{u,k}$. These are nested **linear** tests on the same initial vector. At a Brown solution with $v_2(h)=u$ they must retain $d_\ast$ at every depth by A6.80 and (1). At large depth they decide whether $\lambda_p\le u+1$ throughout $P$.

A depth-one second coordinate at $p$ modulo $2T_p(2)$ is the quadratic character of $N x_0$ because reduction followed by $x\mapsto x/\bar x$ gives that character on the norm-one group, as in B5.12. Here the squareclass of $N x_0$ is $d$. It follows that $E_{u,1}=W_{f_{u+2}}$.

Let $G_f$ be as in B5.12 for $f=\prod_{p\in P}p$. Write $\pi:U\to G_f$ for the composite of the inclusion of the 2-primary part into the full residue product with the order-change map, oriented so a residue represented by $x/\bar x$ goes to $[(x)]$. In this convention the formula for a general residue uses the full product until one projects to 2-primary parts. The kernel of $\pi$ is $\langle2v\rangle$ and the image is the 2-primary part of the kernel of $G_f\to G$. These follow from (2) in the real-order proof and the canonical primary decomposition of a finite cyclic subgroup. In $G_f$ write $[J_d] _ f$ for the class of $J_d$. We have the identity

$$
E_{u,k}=\lbrace d:[J_d] _ f\in 2^kG_f+\pi(U[2^{u+1}])\rbrace.                 \tag{5}
$$

In one direction, project (2) to $G_f$ and telescope. Rational ideals prime to $f$ represent zero, and odd-order classes already lie in $2^kG_f$. This gives the asserted membership.

Conversely, suppose $[J_d] _ f=(-2)^k g+\pi(z)$ with $z\in U[2^{u+1}]$. Let $c$ be the image of $g$ in $G$. Choose $I_0=J_d$ and $I_i$ mapping to $(-2)^{k-i} c$ in $G$ for $1\le i\le k$. We can choose each $x_i$ as in (2) since the right side is narrowly principal. Projecting the telescoping identity to the 2-part of $G_f$, and using $[I_k] _ f-g$ in the order-change kernel, gives

$$
V_k-z\in 2^k U+\langle2v\rangle
$$

where $V_k$ is read before reduction. If $k=1$ the last summand is already zero modulo $2^kU$. Otherwise one can add $J_{d_\ast}$ to $I_1$ and $\alpha$ to $x_1$ in additive notation, fixing $x_0$ and all the other entries. This works since $2J_{d_\ast}=0$ in $\mathcal I$. Its change to $V_k$ is $-2v$, so repetitions give the required chain. This is an existence argument. The algorithm in §3 uses no prior identification of $d_\ast$.

As a simpler variant, take only $p$ with $r_p\ge k+1$ and impose $V_k=0\bmod 2^kU$, without the $U[2^{u+1}]$ allowance. Denote the resulting space by $W_f^{(k)}$. The same proof gives

$$
W_f^{(k)}=\lbrace d:[J_d] _ f\in2^kG_f\rbrace,\qquad
 \dim W_f^{(k)}=1-\omega(f)+r_{2^{k+1}}(G_f).                      \tag{6}
$$

For the dimension, as in B5.13, the image of $G_f[2]$ modulo $2^kG_f$ is spanned by the ramified columns. Indeed they lift the maximal-order 2-torsion. Every additional element in the order-change kernel killed by two is represented by $jv+y$ with $y\in U[2]$, since $2(jv+y)$ must lie in $\langle2v\rangle$. Now $U[2]\subseteq2^kU$ and $\pi(v)=[J_{d_\ast}] _ f$. The dimension of this image is $r_2(G_f)-r_{2^{k+1}}(G_f)$ with $r_2(G_f)=r+\omega(f)-1$. Subtraction from $r$ proves (6).

In (5) with the full $P$, projection to the coordinates with $r_p\ge k+u+1$ gives the necessary test (6) on that smaller set. Keeping all coordinates accounts for simultaneous choices of the **same chain**, even when earlier components stop imposing further conditions. No eventual zero rank is established.

## 5. A control on the extra level

Take $D=2$, so $\eta=3+2\sqrt2$ and $\alpha=2+\sqrt2$ with $d_\ast=2$ (the integer Pell equation has no smaller generating solution by inspecting the second coordinate). Here $G[2]=0$, so $s=0$. At $p=73$, choose $\sqrt2=32$ in the first factor, so $M_p=72$ and $r_p=3$. The image of $\eta$ there is $-6$, with $(-6)^{18}=-1$ modulo 73, hence $\lambda_p=2$. The depth-one test for $u=0$ sees the class as a square while the next test rejects it. In fact at $k=2$ use the telescoping argument with $s=0$ and reduction modulo $4U$ to get exactly (1) modulo $4U$. The stopping rule still requires all requested components or a proof that a discarded component does not matter.

The inputs in addition to the proofs here are [A6.80 and A6.84](2026-12-11-ray-profiles.md), [B5.12–13 and B5.16](2026-12-11-redei.md) and their cited primary sources, including [Stevenhagen (2022), §§2–3](https://arxiv.org/pdf/1806.06250#page=5), [Kopp and Lagarias (2025), §6.2, Theorem 6.5](https://arxiv.org/pdf/2212.09177v3#page=33), [reciprocity and supplements](https://dlmf.nist.gov/27.9#E1) and [Dirichlet's theorem in B5.14](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf#page=1). The conics are rational. No efficient integral Pell algorithm, numerical class-number bound or heuristic about ranks is being used.

## 6. The cost of the simultaneous sign information

Now use a single $P$ of all odd unramified primes through $n$, at every level, including those with $r_p=1$. The definition of $E_{u,k}$ by chains still works, since primes with $r_p\le u+1$ impose no output restriction. The group proof of (5) with this enlarged $P$ uses only (2) of the real-order proof, the change-of-order exact sequence, which needs no condition on $r_p$. Equivalently one can carry out (5) on the smaller set. Chains can always be moved off the additional primes, as explained below. Write $e_{u,k}=\dim E_{u,k}$.

For chains with $V_k\in U[2^{u+1}]+2^kU$ one can also read a bit at every $p\in P$ with $u+1\le r_p\le u+k$. Namely, a representative in $T_p(2)[2^{u+1}]$ has order $2^{u+1}$ or smaller. This distinction is unchanged by $2^kT_p(2)$, whose elements have order at most $2^u$. It is a binary homomorphism there. Let $S_{u,k}$ be the vector space of joint outputs consisting of $I_0$ and all these bits. Its projection onto the first coordinate is $E_{u,k}$. At a Brown solution with $v_2(h)=u$, the distinguished output $(d_\ast,v)$ from (1) supplies the actual bits. For that output the bit one means $p\mid m+1$. Other outputs are candidates, even when the first coordinate equals $d_\ast$.

Write $s_{u,k}=\dim S_{u,k}$. Then

$$
s_{u,1}=e_{u,1},\qquad
 s_{u,k}=e_{u,k}+s_{u+1,k-1}-e_{u,k-1}\quad(k\ge2),\qquad
 s_{u,k}\le \dim W_{f_{u+k+1}}.                                  \tag{7}
$$

In the last bound $f_j$ refers to the original factorial prime sets. At depth one all bits are determined by $I_0$ via the norm character. For larger depths look at chains with $I_0=0$. By (4) they can be taken to have $x_0=0$ and $I_1\in E$. Thus $V_k=-2V' _ {k-1}$ for an arbitrary chain starting at $I_1$. The output condition is then precisely $V' _ {k-1}\in U[2^{u+2}]+2^{k-1}U$ by division by two in each cyclic group. The bits for $r_p=u+1$ vanish, and all other bits are those of $S_{u+1,k-1}$ with the initial coordinate forgotten. The kernel of forgetting that coordinate has dimension $e_{u,k-1}$. Indeed requiring the visible bits to vanish is exactly the stronger condition $V' _ {k-1}\in U[2^{u+1}]+2^{k-1}U$. At larger $r_p$ both torsion allowances are already inside $2^{k-1}T_p(2)$. This proves the recursion. Since $E_{u,k}\subseteq E_{u,k-1}$, iteration gives the bound.

For the assertion about changing $P$, start with a chain avoiding a smaller set, with $I_0\in E$. For each $i=1,\ldots,k$ move $I_i$ away from the additional primes by (4) at step $i-1$, using approximation at those primes and keeping the old local units. This leaves $V_k$ unchanged on the smaller set modulo $2^k$. Once the ideals are units at the additional primes the $x_i$ have principal ideals there equal to rational ideals locally, so they can be made units by rational rescaling. This proves the assertion.

## 7. A single rational point for the second test

Here is the concrete depth-two test at fixed $u\ge0$. For each nontrivial $d\in W_{f_{u+2}}$ take one totally positive $\beta$ of norm $d$, unit at all the unramified primes under consideration. Let $z$ be the smallest positive integer with $z\beta\in\mathcal O$. The initial $I_1$ from §3 can be chosen with absolute norm $z$. In fact $(\beta)/J_d$ has opposite nonzero valuations only over split primes. The negative exponents determine the denominator and choosing the positive prime of each pair with its full exponent gives this $I_1$. All other choices after (4) are $I_1+J_b$ for a ramified vector $b$. Impose the signs (3) for $c=zb$. For $r_p\ge u+2$, put

$$
L_p=\left(\frac{\beta}{\bar\beta}\bmod p\right)^{(p-(D/p))/4}.
$$

This is a sign, since $\beta/\bar\beta$ is a square in the residue torus by the tests on $d$. For $r_p\ge u+3$ require

$$
L_p=(zb/p).                                                       \tag{8}
$$

For $r_p=u+2$ read the sign $L_p(zb/p)$, with $-1$ meaning the bit one. For $r_p=u+1$ use $(d/p)$.

Indeed $V_2=w(\beta)-2w(x_1)$, with the norm squareclass of $x_1$ equal to $zb$. Taking the indicated fourth-order character of the torus reads the quadratic character of $N x_1$ on twice the second term's base. For $r_p\ge u+3$ it must be trivial on $V_2$, and for $r_p=u+2$ it reads exactly the next bit. Conversely the signs (3) suffice for $x_1$ and the conditions just listed exhaust the output requirements. Thus (8) together with (3) is a translated binary system on $b$ with homogeneous space $W_{f_{u+3}}$. When nonempty, it gives exactly

$$
|W_{f_{u+3}}|/|W_{f_{u+2}}|
$$

possible patterns at $r_p=u+2$, since two choices give the same pattern precisely when their difference also satisfies all the extra rows defining $W_{f_{u+2}}$. No second norm equation needs to be solved to get this test.
