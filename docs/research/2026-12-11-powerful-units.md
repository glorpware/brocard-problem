# Arbitrarily deep components in the joint local law

## Statement

In [the joint local law](2026-12-11-joint-local.md) keep $T=n!/4$, $L=\log n$, $M=\log L$, $0<c<1/(2\log 2)$ fixed and $x=cLM$. Fix constants $a,b_0>0$ with $a+b_0<1/4$. In both (1) and (2) we may take **any** positive integer $B$ such that

$$
p\mid B\Longrightarrow p\le x,\qquad
 \log B\le b_0 L^2/M,
$$

retaining all uniformities, $h\ge\exp(-a L^2/M)$ and decreasing $\alpha$ if needed. The prime exponents of $B$ can be chosen independently within this allowance. The primes are small enough that the first floor alone shows $B\mid T$ for sufficiently large $n$. An example is to combine the entire least common multiple through $x$ with the modulus $2^{\lfloor b_1 L^2/(M\log 2)\rfloor}$, for any $0<b_1<b_0$.

## 1. High frequencies

Choose $a<a'<1/4-b_0$ in [joint-local](2026-12-11-joint-local.md). For brevity put $b=b_0$ here. The proof of (3) there goes through unchanged with $a'+b$ replacing $a'$ in the prime product count and the choice of $\delta$, since now $u_0\le(a'+b)L/M+O(1)$. The upper frequency endpoint stays $U=\exp(a'L^2/M)$. In the final tail estimate one now integrates by parts $j$ times with $j>(a'+b)/(a'-a)$ to absorb the larger $B$. In the remaining argument it suffices to prove (5) there at $|\tau|\le n^{-\delta}$, where $\tau$ is the frequency in the unnormalized log ratio. We may suppose $\delta>0$ arbitrarily small. For the conditional splitting in that proof we may still condition at every prime through $x$, regardless of whether all divide $B$.

## 2. Large-order characters by integer spacing

Fix $2b<\rho<1/2$. Suppose $\psi$ on the units modulo $B$ has order $d\ge n^\rho$. Here no estimate for a short sum of a character on the primes is needed. Use the same prime interval $\mathcal P=(.6n,.9n]$ as in (3) of joint-local. We prove that for $|\tau|\le1$,

$$
\prod_{p\in\mathcal P}\left|\frac{1+\psi(p)\exp(2i\tau\log p)}2\right|
    \le\exp(-n^{\epsilon})                                         \tag{7}
$$

for some $\epsilon>0$ fixed. The following counting fact uses the order, regardless of the size of the kernel of $\psi$.

Take any $0<\Delta<1/10$ and $H\ge1$. The number of integers $m\in(H,2H]$ coprime to $B$ such that

$$
|\arg(\psi(m)\exp(2i\tau\log m))|\le\Delta
$$

is $O(H(\Delta+1/d)+B)$, with principal arguments. Indeed the relevant unit classes have images in an arc of length at most $2\Delta+2|\tau|\log2$. A finite subgroup of the circle of order $d$ consists of the $d$ equally spaced $d$-th roots, with the same number of preimages for each, so there are $O(B(\Delta+|\tau|+1/d))$ such classes. On any one class the permitted real arguments $m$ in the interval form at most two subintervals of total length $O(H\min(1,\Delta/|\tau|))$ by monotonicity and the derivative, with the minimum taken as one for $\tau=0$. Counting terms spaced by $B$ in these intervals proves the bound, since $|\tau|\min(1,\Delta/|\tau|)\le\Delta$.

Choose $0<\eta$ so small that $2b+3\eta<\rho$ and $4b+8\eta<1$. Set $\Delta=n^{-2b-2\eta}$ and $u_0=\lfloor\log_n B\rfloor+3$. If at least half the primes in $\mathcal P$ have individual argument of absolute value at most $\Delta/u_0$, take all products of $u_0$ distinct such primes. They give at least $n^{u_0-2b-\eta}$ different integers as in joint-local. They have argument at most $\Delta$. But summing the preceding bound over dyadic subintervals of $[1,n^{u_0}]$ gives at most

$$
O(n^{u_0}(\Delta+1/d)+B(1+u_0 L))=o(n^{u_0-2b-\eta})
$$

because $n^{u_0}/B\ge n^2$. This is a contradiction. The remaining half with large argument therefore gives (7) by the cosine bound and $n\Delta^2/(L u_0^2)\gg n^\epsilon$ for small enough $\epsilon$.

## 3. Other characters

For any **fixed** bounded order $d$, the primitive conductor $q$ divides $B_\ast=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$ eventually. In fact for any order $d$, $q/\operatorname{rad}(q)\mid 2d$, where $\operatorname{rad}(q)$ is the product of its distinct prime divisors. To see this, at an odd $p^m\parallel q$, $m\ge2$, the powers of $1+p$ have order $p^{m-1}$, and their subgroup of order $p$ is the kernel of reduction modulo $p^{m-1}$. A primitive local character cannot be trivial on that kernel. Hence $p^{m-1}\mid d$. At $2^m$, $m\ge3$, use 5 of order $2^{m-2}$ and the same last kernel of order two. These order statements follow by binomial expansion, each raising to the $p$-th power adding exactly one to the valuation of the difference from 1, starting at valuation two for 5. This proves the divisibility, including $4\parallel q$. When $d$ is bounded only bounded primes can repeat and their powers are bounded. The previous low-order supplies of [longer-modulus](2026-12-11-longer-modulus.md) therefore apply exactly, by lifting the primitive character to $B_\ast$ and testing only primes above $x$.

It remains to handle characters of orders $k\le d<n^\rho$ for a sufficiently large **fixed** $k$. We prove that the high-order supply of §1 in longer-modulus still applies. Take $\tau_0$ strictly between $c$ and $1/(2\log 2)$ and then choose a constant $b'$ with

$$
\max(2\tau_0\log 2,2\rho)<b'<1.
$$

Choose small fixed $\sigma,h_0>0$ with $b'+6h_0<1-2\sigma$ and $k>1/\sigma$. Use its length $k$ Fejér test. Each nonconstant power has conductor $q$ with

$$
\log q\le\log\operatorname{rad}(B)+\log(2d)\le \tau_0 LM
$$

eventually by the prime number theorem. The product $q_{\mathrm{rep}}$ of all full $p^m\parallel q$ with $m\ge2$ satisfies $q_{\mathrm{rep}}\le(2d)^2\le4 n^{2\rho}$. In particular this **one** factor fits below $n^{b'}$. In choosing the final squarefree factor $q_0$ of the differencing argument, ignore $q_{\mathrm{rep}}$ and primes through $L^\nu$ with $2\tau_0\log 2/b'<\nu<1$. If the remaining squarefree part is below $n^{h_0}$, then the entire conductor is $\le n^{b'+2h_0}$ and full periods suffice on $X\ge n^{1-2\sigma-h_0}$. Otherwise take $n^{h_0}\le q_0\le n^{2h_0}$ and $H=\lfloor n^{3h_0}\rfloor$ there. Put $q_{\mathrm{rep}}$ in its own step if nonempty, and pack the rest with cap $n^{b'}$ as in §1 of longer-modulus. This extra step costs at most a factor two in the number of translates, so it remains $\le L^\theta$ eventually with $\tau_0\log2/b'<\theta<\nu/2$. The same collision bound, differencing and imprimitive truncation now work unchanged. The truncation uses only divisors of the radical of $B$, hence no prime above $x$. This gives the sieve bound (6) there and thus $\gg_{c,\rho} n/L$ primes in $\mathcal P$ with $|1-\psi(p)|$ bounded below by a positive constant depending on $c,\rho$. For $|\tau|\le n^{-\delta}$ the extra angle at these primes is negligible.

The bounded orders give (5) of joint-local by its small- and intermediate-frequency argument, using this fixed $k$. Together with (7) and §1 above, this covers every order and frequency. The principal-character convergence uses no character estimate, and the final cutoffs were checked in §1. This proves the extension.
