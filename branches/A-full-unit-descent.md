# Full unit targets and descent for triples

The [source manuscript](../docs/research/web-full-unit-triple-descent.md) and this
guide are AI-written. The original labels below point to the full proofs and
references. Independent review concerns the informal derivations with the stated
inputs. There is no Lean verification of these claims.

A binary assignment splits $N>1$ into $ab$ using pairwise coprime blocks greater
than one. The unit target $u/v$ has primitive nonzero coordinates coprime to $N$. It
accepts an assignment when $a\mid vb-u$ and $b\mid ua+v$. Its height is the minimum
of $\max(|u|,|v|)$ over representatives. A fiber is the set of accepted assignments.
For three of them ordered by $b$, let $p_i,q_i$ be the products where only row $i$
has a one or only that row has a zero. The all-equal product is $D$.

The [quartic height test](A-unit-height.md) strengthens TD9. At target one the
second assignment is exactly the consecutive factorization of $N$. A bound of two
still permits it.

In TD5–7 and TD10–12 the abstract input is $D\ge2$ and positive integers $B,G,r,q$
with $B,G,D$ pairwise coprime and $rG=B^3-D,\ qB=r^3-D^2$. The recurrence starts at
$X_{-1}=G,X_0=B,X_1=r$ and satisfies
$X_{i-1}X_{i+1}=X_i^3-\varepsilon_iD^{F_{2i+1}}$, where $F_j$ are Fibonacci numbers
and the signs repeat $+,+,-$. The block interpretation imposes extra conditions.

### A4.37 Fifth power for one assignment (TD1)

**Plain statement:** If a unit target of minimum height $H\ge2$ has a preimage, then
$N<H^5$.

**Proof idea:** Divide $u^2a-v^2b+uv$ by $N$ using both congruences. A zero quotient
forces height one. Complement and normalize signs to make both the quotient and $v$
positive. Bound $b$ using $(vb-u)/a$, then bound $ab$ using the same integer.

### A4.38 A sharp family for image membership (TD2)

**Plain statement:** For arbitrarily large heights $H$, one assignment is possible
with $N/H^5\to1$.

**Proof idea:** Take the two explicit coprime blocks of TD2 and check both
congruences. The target differs from both height-one targets. The modulus exceeds
$(H-1)^5$, so TD1 certifies the displayed height is minimal.

### A4.39 The cubic of the agreement equations (TD3)

**Plain statement:** For positive integral $D,\alpha,\beta,\gamma$, the three
bilinear equations (3.1) give a fixed-point-free translation on the smooth cubic
(3.2) over an algebraic closure of the rationals.

**Proof idea:** The determinant of the correspondence matrix cuts out the cubic.
Smoothness excludes rank below two and gives a unique point on the other side.
Reversing the sign of $D$ gives the inverse. There is no fixed point, so the
genus-one automorphism is a translation.

### A4.40 Order of the translation (TD4)

**Plain statement:** For $d=D^3\alpha\beta\gamma$, the translation has order six at
$d=1$ and infinite order for every integer $d\ge2$.

**Proof idea:** Rescale to a Hesse cubic and map its flex to infinity on the
integral model (4.2). The translating point becomes the negative of $T_d$ in (4.4).
The torsion integrality test and the multiples calculated in §4 separate $d=1$ from
all other inputs.

### A4.41 The signed recurrence never stops (TD5)

**Plain statement:** Every term of the abstract recurrence is a nonzero integer
coprime to $D$ and to its successor. Signs can change.

**Proof idea:** Reduce the two preceding equations modulo the current denominator.
The recurrence for Fibonacci exponents and the signs makes the next numerator
divisible by it. Coprimality propagates and excludes a zero numerator because
$D\ge2$.

### A4.42 Finite-depth exponent (TD6)

**Plain statement:** For every integer $k\ge2$, if $B\ge(4D^{F_{2k+1}})^{3^k}$ then
$G<4B^{F_{2k+2}/F_{2k}}$.

**Proof idea:** Integrality bounds how far the magnitude can fall at one step. The
assumed size keeps the first $k$ terms positive and the logarithmic errors small.
Solve the resulting inhomogeneous recurrence with Fibonacci coefficients.

### A4.43 A shorter threshold at exponent 55/21 (TD7)

**Plain statement:** The condition $B\ge2D^{104}$ gives $G<B^{55/21}$ under the
abstract input.

**Proof idea:** Write $w=(q^3+D^5)/r$. The recurrence implies $q\mid w^3-D^{13}$.
The threshold excludes small $q$, after which comparison of the first four terms
gives the strict exponent.

### A4.44 The exact maximum at fixed height (TD8)

**Plain statement:** At height $H\ge2$ the largest possible modulus is
$(H^2-H+1)(H^3-2H^2+3H-1)$. Equality forces a singleton fiber with factors (11.2) up
to complementation.

**Proof idea:** Keep the integer losses in TD1 and maximize over both coordinate
sizes. Check both boundaries of the height square, using primitivity to exclude its
diagonal corner. Equality fixes both factors and the sign. The reverse orientation
gives a strict loss.

### A4.45 The interval argument for three assignments (TD9)

**Plain statement:** A target of minimum height $H$ with at least three preimages
satisfies $N^2<4H^9$.

**Proof idea:** Choose two normalized positive quotients $K_i$ and put
$e_i=(vb_i-u)/a_i$. A sufficiently large modulus places both integers $K_i^2e_i$ in
an interval of length below one. Their equality gives the stronger incompatible size
estimate (12.4).

### A4.46 Endpoint of the signed descent (TD10)

**Plain statement:** Put $\lambda=(3+\sqrt5)/2$, $\eta=5/\lambda^2$ and
$S=(\sqrt5-1)/8$. The abstract input gives $G<2^S D^\eta B^\lambda$.

**Proof idea:** Follow the positive terms until the first time
$X_i\le D^{F_{2i+1}/3}$. Telescope the logarithmic recurrence, counting positive
errors only at indices congruent to two modulo three. If the threshold is reached
use the next nonzero integer. Otherwise take a limit.

### A4.47 Sharp dependence on the abstract parameter (TD11)

**Plain statement:** At exponent $\lambda$ the power $\eta$ of $D$ in TD10 cannot be
lowered uniformly, even by changing the constant.

**Proof idea:** Set $q=1$, $r=D^5+1$ and $B=r^3-D^2$. Expand $(B^3-D)/r$ and check
the coprimalities. Its size relative to $B^\lambda$ has exactly the stated exponent
of $D$. This example need not come from three assignments.

### A4.48 The extra restriction from a genuine triple (TD12)

**Plain statement:** With the additional bound $r\le D^4q^3$, the exponent $\eta$ in
TD10 may be replaced by $13/\lambda^3$. For exceptional triples with $D\ge2$, also
$N<2^{2S}D^{26/\lambda^3-1}B^{4+\sqrt5}$.

**Proof idea:** The additional bound controls the first possible threshold at index
two. For every later threshold the ratio of the Fibonacci exponent to $\lambda^i$ is
at most $13/\lambda^3$. Insert the estimate in $N=BG(G-B)/D$.

### A4.49 One congruence for all changed blocks (TD13)

**Plain statement:** Under the agreement equations put $M=N/D$ and let $R$ be the
cyclic polynomial (14.1). Then $R$ is a unit modulo $M$, and the remaining
conditions are equivalent to $M\mid1+DR$.

**Proof idea:** Move the constant blocks to the all-zero class. At each nontrivial
changing factor only its unique zero-to-one transition survives in the cyclic sum.
That term gives the required congruence, and the agreements transfer it to the third
row.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.cyclic_iff`](../lean/drafts/CyclicTransition.lean) — Three paired transitions and the unit calculation cyclic_coprime. The agreement transfer is separate.

### A4.50 An inverse determines the constant blocks (TD14)

**Plain statement:** For six pairwise coprime products ordered by $p_i/q_i$, the
three quotients (14.3) must be integral. If they are, a completion with some
constant product exists exactly when the least positive residue of $-R^{-1}$ modulo
$M$ divides their gcd $L$, and this residue is the only possible $D$.

**Proof idea:** Every allowed $D$ divides $L$ and is strictly smaller than $M$. The
cyclic congruence fixes it in that interval. Conversely divisibility supplies the
agreement parameters, and TD13 supplies all remaining conditions. For prescribed
blocks one must also check their actual product.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.completion_iff`](../lean/drafts/ConstantProduct.lean) — From the integral agreement quotients. The unique residue is constant_unique.

### A4.51 Radical obstruction under ordinary abc (TD15)

**Plain statement:** Assume ordinary integer abc with constant $K_\epsilon$ for
$0<\epsilon<1$. A triple forces
$N^{1-\epsilon}D^{2+4\epsilon}<K_\epsilon^3\operatorname{rad}(N)^{3+3\epsilon}$. For
$N=n!/4$, $n\ge4$, this gives $n<\max(2^{40},6\log_2\max(1,K_{1/2}))$.

**Proof idea:** Apply abc to the three coprime gain-minus-loss equations. Multiply
and use the exact products of their agreement factors. For the factorial cutoff take
$\epsilon=1/2$, bound the primorial by $4^n$ and bound the factorial below. This
gives no numerical abc constant.
