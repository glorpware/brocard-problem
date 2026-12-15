# A central product for reflected prime divisors (U1.11)

Let $p$ be an odd prime, $h=(p-1)/2$, $1\le r\le h$,
$a=h-r$, $b=h+r$. The case $r=0$ is different: the two indices then
coincide. For either sign $s=\pm1$ write $F_s(t)=t!+s$. Put

$$
e=(-1)^{a+1},\qquad L_r=(2r-1)!!,\qquad
 \eta=(-1)^{h+1},\qquad C_{p,r}=L_r^2-\eta\thinspace4^r.
$$

Only the class of $p$ modulo four enters $C_{p,r}$. The companion of
$F_s(a)$ is $F_{es}(b)$. Thus the original successor is compared with
another successor for odd $a$, but with a predecessor for even $a$.
The two signs let the argument start from either end. Use $v_p(0)=+\infty$
when a signed difference vanishes at 0 or 1.

## The transfer criterion

**Statement.** If either endpoint is divisible by $p$, so is the other.
For $j=1,2$, **provided one endpoint is already divisible by $p^j$**,
the other is divisible by $p^j$ if and only if $p^j\mid C_{p,r}$.
In particular, if one has valuation at least two, the other has valuation
exactly one unless $p^2\mid C_{p,r}$. The criterion does not assert that a
prime divisor of the central constant supplies an initial factorial hit.

**Proof.** Wilson gives $a!b!\equiv(-1)^{a+1}=e\bmod p$ by reflecting
the last $a$ factors of $(p-1)!$. Inversion of either signed unit proves
the first assertion. Now set $Q=b!/a!$. The exact identities are

$$
4^r Q=\prod_{j=1}^r \left(p^2-(2j-1)^2\right),\qquad
 F_{es}(b)=QF_s(a)+s(e-Q).
$$

The first pairs the factors $(p-(2j-1))/2$ and $(p+(2j-1))/2$;
the second is expansion. Since $Q$ and $4$ are units modulo $p$, either
endpoint being zero modulo $p^j$ leaves the condition $Q\equiv e\bmod p^j$
for the other. For $j\le2$ the product reduces to $(-1)^r L_r^2$;
$(-1)^r e=(-1)^{h+1}=\eta$ gives exactly the displayed criterion. At
$j\ge3$ the product identity remains exact but its $p^2$ terms must be kept.

There is a useful digit version. At a singular pair put
$u=F_s(a)/p$ and $v=F_{es}(b)/p$. Then

$$
4^r(v-eu)\equiv -s(-1)^r C_{p,r}/p\pmod p .
$$

Indeed $Q\equiv e\bmod p$ and the constant in the second identity
is now needed modulo $p^2$. For odd $a$, $s=1$, the Wilson relation
[U1.4](../../branches/U-external-prime-depth.md#u14-the-first-digit-after-zero-derived) also gives
$u+v\equiv W_p-H_a\bmod p$. The two equations specify the **difference
and sum** of the two first digits. They recover both since $2$ is invertible.
Equality of the digits is detected by the central constant; their sum
being zero, as a linear equation, permits opposite nonzero digits.
Consequently for an odd reflected pair of distinct indices with $p\mid a!+1$,

$$
p^2\mid a!+1\ \text{and}\ p^2\mid b!+1
 \quad\Longleftrightarrow\quad
 H_a\equiv W_p\pmod p\ \text{and}\ p^2\mid C_{p,r}.
$$

This separates a harmonic test depending on the prime from a divisibility
test depending only on the half-gap and the class of $p$ modulo four.

## A spacing restriction, including the sign split

For $p\equiv3\bmod4$, $\eta=1$ and $C_{p,r}=(L_r-2^r)(L_r+2^r)$.
The two factors have no common odd prime divisor: their difference is
$2^{r+1}$. Both factors are nonzero by parity. Thus if both endpoints
vanish modulo $p^j$, for $j=1,2$,

$$
\begin{array}{ll}
 p^j\le L_r+2^r, &p\equiv3\pmod4,\\
 p^j\le L_r^2+4^r, &p\equiv1\pmod4.
 \end{array}
$$

In particular at a fixed positive distance from the midpoint there are
only finitely many possible singular primes, even for a single endpoint.
Since $L_r\le(2r)^r$ and $2^r\le(2r)^r$, along any such sequence with
$p\to\infty$ and fixed $j\in\lbrace1,2\rbrace$ we get

$$
r\ \ge\ (1-o(1))\frac{j\log p}{c\log\log p},
 \qquad c=1\ (p\equiv3\bmod4),\quad c=2\ (p\equiv1\bmod4).
$$

Indeed $j\log p\le \log 2+cr\log(2r)$. If $r>\log p$ the conclusion
is immediate for large $p$; otherwise $\log(2r)\le\log\log p+\log 2$.
For $j=1$ either endpoint suffices by Wilson; for $j=2$ both are required.
The midpoint itself supplies no such bound, as $Q=1$ there.

## Checks and relation to other tests

At $p=71$, $a=7$, $b=63$, $r=28$, $s=e=1$, the first digit at 7 is
zero since $7!+1=71^2$. The other is $2$ modulo $71$; divisibility by
$71^2$ fails to transfer. At $p=61$, $a=18$, $b=42$, $s=1$, the digits
are $3$ for $18!+1$ and $38$ for $42!-1$ modulo $61$. Replacing the latter
by $42!+1$ would give the wrong sign.

The product is closely related to the half-factorial constants in
[B7](../../branches/B-modular.md#b7-primes-near-2n). Here it controls
a *pair of signed factorial hits* and their first nonzero digits. Even
perfect transfer only checks divisibility at this prime; it does not
construct a global square. Conversely, failure at the other
endpoint is not in general a contradiction at the first.
