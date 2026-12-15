# Reconstructing a sparse exchange at higher precision

[The joint-support manuscript](../docs/research/web-joint-valuation-residue-support.md)
uses a reference split of $N=n!/4$ near the minimum support exponent.
Here the cutoff moves to the **allowed** exponent. That makes the
denominator small enough for a fixed number of modular lifts at every
fixed exponent below one. These AI-written arguments assume no abc
or zeta hypotheses.

### B8.98 Lift only the side with few moved primes

**Plain statement:** Suppose $U,V$ are coprime positive integers,
$V>1$, $N=UV$. Write $D=Uz/a$, $E=Va/z$ with $a\mid U$,
$z\mid V$ positive unitary divisors. If $E-D=\sigma=\pm1$,
then for every $k\ge0$,

$$
V^k\mid z^k(\sigma a-r_k z),\qquad
 r_0=0,\qquad r_{k+1}=V r_k^2-U. \tag{1}
$$

**Proof idea:** A unitary divisor is coprime to its cofactor.
At the primes of $V/z$ the denominator $z$ is a unit.
The exact quadratic identity improves the approximation by a full
factor $V/z$ at each iteration. Multiplying by $z^k$ restores
the omitted primes without identifying them.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.gap_lift_iff`](../lean/drafts/SupportGapLift.lean) — Includes exact_of_small_gap. The valuation refinement is in the text.

**Proof.** Write $b=\sigma a$, $q=V/z$. Then
$Vb^2-Uz^2=bz$. With $d_j=b-r_jz$ one gets

$$
z d_{j+1}=Vd_j(b+r_j z),\qquad
 d_{j+1}=q d_j(b+r_j z).
$$

Thus $q^k\mid d_k$ by induction, giving (1) without any
inversion. In fact $\gcd(b,q)=1$ and for $j\ge1$ the second
factor $b+r_j z$ is congruent to $2b$ modulo $q$.
At every odd prime $p\mid q$, the exact valuation of $d_k$ is
$k v_p(q)$, since $d_0=b$. No exact equality is claimed at two.

The same recurrence tests false assignments. Put
$G=E-D-\sigma$. Direct substitution gives

$$
d_{j+1}=q d_j(b+r_j z)-aG.
$$

Since $a$ is prime to $q$, for every $k\ge1$,
$q^k\mid d_k$ **if and only if** $q^k\mid G$.
Indeed the first step gives $d_1=qb^2-aG$. Iterating the formula writes
$d_k=q^k T-aG(1+qS)$ with integers $S,T$ for each $k\ge1$,
and the coefficient of $G$ is a unit modulo $q^k$.
Thus (1) is exact adjacency whenever $|G|<q^k$.
This also explains its limitation when $q=1$.

### B8.99 An asymmetric reconstruction bound

**Plain statement:** For $k\ge1$, upper bounds $a\le A$, $z\le Z$
and $V^k>2AZ^{2k+1}$, the lifted test (1) gives at most one
reduced signed ratio $\sigma a/z$. It can be recovered using the
continued fraction of a known rational number.

**Proof idea:** The unknown multiplier of the congruence costs $z^k$
on both coordinates. Two lattice vectors in the resulting rectangle
have determinant too small to be a nonzero multiple of the modulus.
An exceptionally small approximation error identifies a convergent.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.lifted_unique`](../lean/drafts/SupportLattice.lean) — Uniqueness of the slope under the stated size bound.
- [`Brocard.Draft.Support.recover_slope`](../lean/drafts/SupportConvergent.lean) — The continued fraction step for an integer lattice vector.

**Proof.** Put $M=V^k$, $R=r_k\bmod M$. Here $R$ is a unit since
$r_k\equiv-U\bmod V$. The vectors
$(x,y)=(z^{k+1},\sigma az^k)$ satisfy $y\equiv Rx\bmod M$,
$1\le x\le X=Z^{k+1}$ and $0<|y|\le Y=AZ^k$.
The determinant of any two is divisible by $M$ and has absolute
value at most $2XY<M$. Thus their slopes coincide. Coprimality
of $a,z$ and positivity recover both integers and the sign.

To find the slope, reduce $((Rx-y)/M)/x$ to $p/d$ with $d>0$.
Then $d\le X$, $0<|Rd-Mp|\le Y$ and

$$
|R/M-p/d|\le Y/(Md)<1/(2d^2).
$$

By the continued fraction criterion cited in the manuscript (§20,
[R9]), this is a convergent. Inspect convergents with these two bounds
and reduce $(Rd-Mp)/d$ to recover the signed ratio. Test the original
divisibilities, the unitary conditions and the exact equation.
No rounding, assumption of randomness, or claim of improved speed
is involved.

### B8.100 Every fixed sublinear support exponent

**Plain statement:** Fix a nonempty selection of reduced prime classes
and valuation residues as in JVR §1. Write $\rho>0$ for the fraction
of all $h\varphi(d)$ cells selected at the fixed moduli $h,d$. Suppose one
Brown neighbor $D$ contains at most $n^{s+o(1)}$ selected primes,
$0\le s<1$. Every fixed integer $k\ge1$ with
$(k+1)\rho(1-s)>1/2$ suffices for the modular reconstruction of
B8.99 at all sufficiently large such indices.

**Proof idea:** Put all selected prime powers above $n^s$ in $V$.
The selected primes that moved out of $V$ have negligible total
logarithmic weight. The numerator may be large, but the cost
of increasing precision depends mainly on the denominator.

**Proof.** Use $L=\log N$ and full blocks $p^{v_p(N)}$.
[B8.23](B-modular.md) gives $\log V/L\to c=\rho(1-s)$.
Take $z=\gcd(V,D)$ and $a=\gcd(U,E)$ with $U=N/V$ and $E=N/D$.
These are unitary and give precisely the split in B8.98.
For any fixed $0<\delta<1-s$, the part of $z$ up to
$n^{s+\delta}$ has weight at most $(\rho\delta+o(1))L$.
Each larger block weighs at most $2n\log n/n^{s+\delta}$
by Legendre's formula. Their total is $o(L)$ by the count bound.
Letting $\delta$ decrease to zero yields $\log z=o(L)$.
Now $a=Ez/V$ gives $\log a=(1/2-c+o(1))L$, so $c>1/2$
is impossible along an unbounded sequence.

For a fixed small rational $\epsilon>0$ take
$Z=\lceil N^\epsilon\rceil$ and
$A=\lceil(\lfloor\sqrt N\rfloor+1)Z/V\rceil$.
The root in this bound can instead be replaced by a power of two
within a factor two using only the bit length of $N$.
Then $\log(2AZ^{2k+1})/L\le1/2-c+(2k+2)\epsilon+o(1)$.
Choose $\epsilon$ so this leading bound is below $kc$.
The thresholds are uniform for a specified exponent error tending
to zero. No effective onset is supplied.

For JVR's concrete selector $p\equiv3,5,7\bmod8$ and
$4\nmid v_p(N)$, $\rho=9/16$. One lift reaches $s<5/9$,
two reach $s<19/27$, and three reach $s<7/9$. The strict
threshold at depth $k$ is $1-8/(9(k+1))$. By contrast, the
balanced reference of JVR.19 gives $s<1/3$ for its first modular
test. The separate real test there reaches $s<5/9$.

**What remains.** This is a way to reconstruct and test the only possible
correction, not a proof that it fails. In particular it gives no bound
away from the minimum at a single Brown index.
