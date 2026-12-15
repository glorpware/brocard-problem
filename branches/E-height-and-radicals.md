# Height exponents and fields of diagonal twists

Read the [notation for E2.1–11](E-diagonal-descent.md) and the
[proofs](../docs/research/2026-12-12-quartic-endpoint.md).
Set $D_r(h)=\operatorname{fr} _ r(h(h-1))$ for **any** integer $h\ge2$.
The broad inequality asks for $\log h\le C\log(2D_r(h))+K$ uniformly
in $h$, allowing $K$ to depend on $C,r$. At a Brown index write
$L_n=\mathbb Q((a/b)^{1/r})$, $M_n=\mathbb Q(N^{1/r})$, using positive
roots, and $J_{a,b}=\operatorname{Jac}(bY^r-aX^r=Z^r)$.
The control has coefficients $(N,1)$. Only E2.14 assumes abc.

### E2.12 The endpoint fails for even degrees

**Plain statement:** Every even $r\ge4$ requires $C>(r-1)/(r-2)$ in the broad inequality. At $r=4$ even adding $\beta\log\log h$ at $C=3/2$ fails for $\beta<5/4$. For odd $r\ge3$ one needs at least $C>(2r-1)/(2r-2)$.

**Proof idea:** Take $s=r$ for even degree and $2r$ otherwise. Start at $s/2$ and iterate $h\mapsto(2h-1)^s$. Factoring the next neighbor retains $4h(h-1)$ and a geometric sum divisible by $s/2$. Remove the finitely many prime factors of $s$ just once. Normalizing the remaining product by $h^\alpha$, $\alpha=(s-2)/(s-1)$, gains a factor $1/((s/2)2^\alpha)$ each step up to a convergent product. The logarithm of the height grows like $s^j$ and the quartic saving is $(\log h)^{-5/6}$.

### E2.13 Matching all internal valuations is insufficient

**Plain statement:** The quartic iteration from 16 misses every $R_4(n)$, $n\ge4$. For each fixed $n$, another such sequence matches every exponent residue through $n$ but fails at a prime above $n$.

**Proof idea:** The new odd factors divide $2h^2-2h+1$ and are one modulo four. Thus top primes three modulo four would already have to occur at the seed, which excludes $n\ge7$ for seed 16. The first three cases follow from the seed and factor 37. Instead start at $NP$ for a prime $P>n$. Odd prime valuations already present persist and the dyadic valuation increases by three each step. Every fourth iterate has the desired residues with $P$ still present once.

### E2.14 Conditional sharp open range

**Plain statement:** Assuming ordinary integer abc, each fixed $r\ge3$ admits every $C>(r-1)/(r-2)$. For even $r\ge4$ this gives exactly the allowable coefficients under abc.

**Proof idea:** Use $(h-1)+1=h$. The radical is at most $D_r(h)^{1-1/r}h^{2/r}$. Set $\varepsilon=(C(r-2)-(r-1))/(2C+r-1)$ and move the height power to the left. The unknown abc constant remains in $K$, so there is no numerical cutoff.

### E2.15 Residual products distinguish all Brown indices

**Plain statement:** At any fixed $r\ge2$ the products $R_r(n)$ distinguish all Brown indices. For $r\ge4$ the abstract curves are pairwise nonisomorphic over the rationals.

**Proof idea:** A repeated product would require adjacent Brown indices by E2.1. The only possible pair by C5.86 is $4,5$ and the quotient five is no proper power. For even degrees the elementary comparison between consecutive squares already excludes the adjacent case. Isomorphic curves in E2.7 have equal products.

### E2.16 Disjoint ratio fields even in different degrees

**Plain statement:** For distinct Brown indices and arbitrary exponents at least two the two positive ratio fields are linearly disjoint and have no isomorphic subfields of degree above one.

**Proof idea:** Traces separate different classes of positive radicals. Each subfield of a degree $r$ ratio field is its unique radical subfield of that degree, by summing the embeddings fixing it. Even degrees are distinguished by their quadratic subfields. An odd-degree coincidence for $k<n$ forces a power relation on the ratios by a top-prime valuation. A denominator bound gives $b_n>b_k^2/8$, incompatible with Nagura's prime interval and factorial growth for $k\ge100$. For smaller $k$ use $n<2k$ and P3. Trivial intersection of the radical classes gives the product degree.

### E2.17 Comparison with the product field

**Plain statement:** Let $G$ be the larger of the two gcds of positive prime exponents of $a,b$. Then $L_n\cap M_n=\mathbb Q(N^{1/d})$ with $d=\gcd(r,2G)$. Equality of fields tests whether either neighbor is a perfect $(r/\gcd(r,2))$-th power.

**Proof idea:** The trace description in §4 makes the subfield of each divisor degree unique. At that degree a common radical would identify the two generating classes up to a power. A terminal prime forces this power to be plus or minus one. The quotient or product is a neighbor square, giving exactly the divisibility by $2G$.

### E2.18 Nonisogeny over abelian extensions

**Plain statement:** For any two distinct Brown indices and $r\ge3$ their Jacobians cannot be isogenous over an abelian extension of $\mathbb Q$. Over any number field of isogeny the degree is divisible by $r/\gcd(r,2)$. For cubics the least degree is three.

**Proof idea:** Over a cyclotomic splitting base compare the three boundary counts modulo $r^2$. The interior is a union of free orbits. Agreement of the boundary counts would force a character identity incompatible with the factorial quotient in §4. Chebotarev gives distinguishing primes. Restricting to the subgroup over a proposed field of isogeny gives the degree divisibility even without normality. In degree three the differential descends the isomorphism to a cube root of the factorial ratio.

### E2.19 A control can hide one perfect power

**Plain statement:** For $r\ge4$ isogeny to the control over some abelian extension is equivalent to $L_n=M_n$. For fixed $r\ge5$ this eventually fails. For odd $r\ge5$ the least field degree for this comparison is $r/\gcd(r,G)$.

**Proof idea:** A boundary character of the control is trivial. Comparison forces a neighbor power, and conversely that power allows a coordinate rescaling over an abelian field. For a fixed exponent $s\ge3$ prime powers with valuation divisible by $s$ have only a fraction $1/s+o(1)$ of the mass by B8.23, whereas a neighbor needs half. Restricting characters over any field forces the degree divisor attained by the real radical. Cubics behave differently as their Jacobians are already isomorphic.

### E2.20 Quartic isogeny fields from two ratios

**Plain statement:** For two quartics with consecutive or control coefficients let $c_j=(-a_j,b_j,-1)$, $v_i=c_{n,i}/c_{k,\pi(i)}$ for a permutation $\pi$, and $A_\pi=v_1/v_3,B_\pi=v_2/v_3$. The Jacobians are isogenous over a characteristic-zero field $T$ exactly when some such pair consists of fourth powers in $T(\mathrm i)$. Least field degrees over $\mathbb Q$ for $(4,5),(4,7),(5,7)$ are $8,16,16$.

**Proof idea:** Split the Jacobian up to isogeny into the three elliptic factors $E_{-a^2b},E_{ab^2},E_{-ab}$ with $E_c:y^2=x^3+cx$. Their complex multiplication gives the matching test. Multiply negative ratios by $-4$, a fourth power over $\mathbb Q(\mathrm i)$. The subgroup order of the two corrected classes modulo rational fourth powers divides every degree realizing this matching and is attained by adjoining real roots. Take the minimum in the six-column table.

### E2.21 Exact quartic conductor

**Plain statement:** For consecutive positive $a,b$ put $e=v_2(N)$, $N=ab$. The quartic Jacobian has conductor exponent at two equal to 21 for $e=1$, 22 for larger odd $e$, and 16 for even $e$. The full conductor agrees with the control precisely for $4\mid N$ and recovers the squarefree part of $N$.

**Proof idea:** The two-isogeny $E_c\to E_{-4c}$ reduces the dyadic computation to coefficient valuations zero and one. Tate's algorithm gives exponents five or six for the odd representatives and eight for valuation one. Sum over the three factors. The control exponents are 22 at odd $e$ and 16 at even $e$. The odd-prime formula in E2.6 detects odd valuations by conductor exponent six. Hence distinct Brown indices have distinct quartic conductors.

### E2.22 The quartic control at two and over the rationals

**Plain statement:** At a Brown index the minimum degree for quartic isogeny or curve isomorphism to the control is the order of $b$ modulo rational fourth powers. For consecutive positive neighbors the curves are isomorphic over $\mathbb Q_2$ exactly for $e\ge4$. For local isogeny add $e=2$ with $a\equiv4$ or $b\equiv-4\bmod64$.

**Proof idea:** A top prime three modulo four excludes a square lower neighbor, with the small cases checked directly. The elliptic test then forces a fourth root of $b$ or $4a$ after adjoining $\mathrm i$. The positive radical degree of $b$ suffices by rescaling. At two, an odd unit is a fourth power precisely at one modulo sixteen. The extra isogeny possibility comes from $-4$ times a fourth power. At seven the conductors agree yet neither local test succeeds.

### E2.23 Equal discriminants of unequal fields

**Plain statement:** For positive consecutive neighbors the two quartic fields $L_n,M_n$ defined by their ratio and product have equal discriminants. For general $r$ at a Brown point this equality holds whenever $v_p(N)\ge v_p(r)+1$ for every $p\mid r$.

**Proof idea:** In degree four the product is strictly between consecutive squares. At odd primes use tame ramification. At two apply the pure-quartic integral basis table to both normalized radicands. In general the indicated depth makes the correcting unit square an $r$-th power locally at every $p\mid rN$. At the other primes the polynomial discriminants are units, and the signatures coincide.
