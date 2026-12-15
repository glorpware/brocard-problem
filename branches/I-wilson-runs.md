# Long runs of factorial nonsquares witnessed by one prime

For an odd prime $p$ and $0\le j<p-1$, put $W_j=j!(j!-(-1)^j)$. Wilson's theorem gives $(j!)^2((p-1-j)!+1)\equiv W_j\bmod p$. Thus a negative Legendre symbol certifies a nonsolution at $n=p-1-j$. All densities below are relative to the primes. For any fixed finite family of positive integers of squareclass rank $r$, each sign pattern compatible with its square relations occurs with density $2^{-r}$. Indeed, select a basis, expand the sign indicator as a product of quadratic characters and apply the prime number theorem in fixed arithmetic progressions. Every nonempty basis product has nonprincipal quadratic character. Finitely many ramified primes can be omitted. [I3.6 and its proof](I-wilson-blocks.md)

### I3.9 One prime can certify a whole interval of any length

**Plain statement:** For each prime $q$, a positive density of primes $p$ witness all the nonsolutions $p-2q,\ldots,p-q-1$. The relative density is exactly $2^{-r}$ where $r$ is the rank of $W_q,\ldots,W_{2q-1}$ modulo rational squares.

**Proof idea:** For every $q\le j<2q$, the prime $q$ occurs exactly once in $j!$ and never in $j!-(-1)^j$. The functional $v_q\bmod2$ on squareclasses therefore takes value one on every row. It gives a compatible all-negative pattern, irrespective of linear relations among the rows. Apply the fixed-family density statement above.

For example, take $q=11$ and $p=508675\cdot2^{70}+1=600537442668429194769203201$. This single prime certifies eleven consecutive nonsolutions from $p-22$ through $p-12$, inclusive. The following exact certificate can be replayed with Python 3. Its first assertion proves primality: the order of 3 modulo each prime divisor of $p$ is divisible by $2^{70}$, which exceeds $\sqrt p$. The remaining assertions apply Euler’s criterion to the eleven Wilson residues.

```python
from math import factorial

p = 508675 * 2**70 + 1
assert 2**140 > p and pow(3, (p - 1) // 2, p) == p - 1
for j in range(11, 22):
    f = factorial(j)
    assert pow(f * (f - (-1) ** j), (p - 1) // 2, p) == p - 1
```

### I3.10 Almost all long blocks have full squareclass rank

**Plain statement:** Fix $0<c<1/\sqrt2$. Put $L=\log N$, $S=\sqrt{L\log L}$ and $H=\lfloor e^{cS}\rfloor$. For all but $o(N)$ integer starts $J\in[N,2N]$, the $H$ rows beginning at $J$ are independent over $\mathbb F_2$. For each such fixed block every assignment of Wilson signs has relative prime density $2^{-H}$. No uniform lower bound on the number of witness primes up to a specified cutoff is asserted.

**Proof idea:** Almost every increment in the block has a prime above $H$ to odd order. Such a prime belongs to just one increment. After removing a second explicit exceptional set, it contributes no valuation to any shifted factorial factor. These primes detect the transitions between adjacent rows. One more prime detects the initial row.

To count the first exceptions, choose $c<b<1/(2c)$ and $\sigma=1-b\sqrt{\log L/L}$. The number of $m\le3N$ whose squarefree part has all primes at most $H$ is at most

$$
(3N)^\sigma\zeta(2\sigma)\prod_{p\le H}(1+p^{-\sigma}).
$$

This follows by writing $m=d t^2$ and majorizing the indicator of $m\le3N$ by $(3N/m)^\sigma$ on that range. For large $N$, $\zeta(2\sigma)$ is bounded and the logarithm of the product is $O(H^{1-\sigma}\log\log H)=o(S)$ by the reciprocal-prime estimate and $bc<1/2$. Each exceptional integer spoils at most $H$ starts. The number of starts lost is at most $N\exp(-(b-c+o(1))S)$. For every other start, each $J+i$ with $1\le i<H$ has a prime $q_i>H$ of odd valuation. These primes are distinct.

Write $f_j=j!-(-1)^j$. For $q_i\le J$ every $f_j$ in the block is a unit at $q_i$. For $q_i>J$ apply Wilson at $q_i$ itself. At $j<q_i$, setting $d=q_i-1-j$ gives

$$
f_j\equiv (-1)^{j+1}(1+d!)/d!\pmod{q_i}.
$$

Here $0\le d<H$; at $j\ge q_i$ we again have a unit. Exclude every $J$ for which a prime in $(J,J+H]$ divides $\prod_{0\le d\le H}(d!+1)$. The logarithm of that product is $O(H^2\log H)$, so at most $O(H^3\log H/\log N)=o(N)$ starts are lost. This addresses primes of the block itself as well as its composite increments.

In squareclasses replace the row list by $W_J$ and the transitions $W_{J+i-1}W_{J+i}$. At $q_k$ the valuation parity of transition $i$ is exactly $v_{q_k}(J+i)\bmod2$. This matrix is the identity. For large $N$, the prime number theorem gives a prime $r\in((J+H)/2,J]$ uniformly in $J\in[N,2N]$, since $H=o(N)$. Each row has valuation one at $r$, so $r$ detects the initial row and kills all transitions. This proves full rank. In particular all detecting primes exceed $H$, a property needed for independence across different blocks.

### I3.11 Almost every prime witnesses arbitrarily long runs in growing windows

**Plain statement:** Fix any integer function $D(p)\to\infty$ with $D(p)<p-1$. For every fixed $h\ge1$, the fraction of primes witnessing at least one run of $h$ consecutive nonsolutions at offsets $1\le j\le D(p)$ tends to one as the prime cutoff tends to infinity.

**Proof idea:** Construct any fixed number $k$ of disjoint length $h$ blocks, jointly independent. After choosing some blocks, take $N$ so large in I3.10 that $H$ exceeds $h$ and every prime in the previous squareclass support. Choose a good block beyond the earlier endpoints. Its detecting primes vanish on every old row, so independence holds even modulo the old span. Retain its first $h$ rows. For the resulting fixed collection the failure density is exactly $(1-2^{-h})^k$ by joint sign uniformity. Every one of these fixed offsets eventually lies within $D(p)$. Take an upper limit in the prime cutoff and only then let $k$ tend to infinity. This controls runs behind a varying prime. It gives no coverage theorem for a prespecified factorial index.
