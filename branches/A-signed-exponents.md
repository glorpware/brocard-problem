# Signed factorial units in the full rings of integers

**Precise statements and proofs.** [Prime-block tests and residual
checks](../docs/research/2026-12-12-mirror-capacity.md) and [uniform exponent
bounds](../docs/research/2026-12-12-signed-exponents.md). For $n\ge2$ write $F=n!$,
$e_p=v_p(F)$, $L=\log n$, $s\in\lbrace1,-1\rbrace$ and
$W=\prod_{p\ge5,\ e_p\ {\rm odd}} p^{e_p}$. Put
$E_s=\mathbb Q(\sqrt{F(F+s)})$ and
$\xi_s=2F+s+2\sqrt{F(F+s)}=\varepsilon_s^{k_s}$, where
$\varepsilon_s>1$ is the least totally positive unit above one
in the full ring. Write $h_s(Z)=Z^2(Z-3)-4sF$. This uses the
maximal order throughout. The characteristic-three obstruction is
an ordinary *cubic polynomial*, separate from any conjecture on
class groups. All logarithms are natural.

### A6.110 Two exact tests for the signed exponents

**Plain statement:** The integer $k_-$ is odd and $k_+$ is even exactly at a Brown index. For either sign $3\mid k_s$ exactly when $h_s$ has an integer root.

**Proof idea:** A prime between $n/2$ and $n$ ramifies in the indicated quadratic radical. The positive square root $\sqrt{F+s}+\sqrt F$ belongs to the field exactly if $F+s$ is a square and then has norm $s$. For cubes the trace $t$ obeys $t^3-3t=4F+2s$. Putting $z=st+1$ gives $h_s(z)=0$. Conversely the real trace root gives the totally positive unit by the norm-one quadratic and its cube fixes the field.

### A6.111 Odd prime blocks and an exceptional loss of at most two powers

**Plain statement:** Put $B=W2^a3^b$ with $a=e_2+2$ if $e_2$ is odd, $b=e_3-2$ if $e_3\ge4$ is even, and each zero otherwise. Then $B^3\ge4F$ rules out the positive cubic and $B^3>16F$ rules out both. If $(W2^{e_2+2}3^{e_3})^3\ge4F$, neither exponent has a prime divisor at least five.

**Proof idea:** In a cubic root $B\mid z-3$ by the valuation at three and coprimality elsewhere. Compare $|z-3|^3$ with the target. For a prime degree $\ell\ge5$ the symmetric geometric sum is prime to six. At the exceptional prime $\ell\mid W$ its derivative at trace two is $\ell(\ell^2-1)/24$, so its valuation is exactly one. Losing two powers there still leaves too large a trace since $n\ge3\ell$ in that case.

### A6.112 Both cubic signs through one hundred million

**Plain statement:** For all $2\le n\le10^8$ neither $h_s$ has a rational root. This finite result uses the archived two-method screen A8.80.

**Computation:** Recover the 203 survivors of the lower and upper weight screen and include $2,\ldots,9$. Check both signs on these 209 indices. The old substitution gives the minus sign at even indices, so a single-sign replay would miss part of the task. Two methods agree on 418 first rejecting primes. The earlier full C++ scan was reused and its hashes verified.

### A6.113 No prime above three and no ninth power

**Plain statement:** For every $n\ge2$ and both signs, no prime $\ell\ge5$ divides $k_s$ and $9\nmid k_s$.

**Proof idea:** The squared geometric sum in a putative $\ell$-th power exceeds $F^{4/5}$ for $n\ge4$, yet it uses only the exceptional prime and primes $\pm1\bmod\ell$. For ninth powers the last cubic step gives a square exceeding $F^{2/3}$ supported at $\pm1\bmod9$ apart from at most two powers of three. Apply partial summation with nonnegative intercept and explicit progression bounds. Large moduli use Brun–Titchmarsh. §1 handles the short initial ranges with direct factorial and valuation inequalities.

### A6.114 A uniform bias for complete blocks splitting in the field of √2

**Plain statement:** For $n>10^8$ let $Y=\prod_{p\le n,\ (2/p)=1}p^{e_p}$ over odd primes. Then $\log Y<(\log F-n)/2$, with no parity condition on $e_p$.

**Proof idea:** Use the quadratic character modulo eight on the full valuation sum. The twisted von Mangoldt sum exceeds the prime sum by more than $0.37n$ already at the even powers of three and five. Expand the weighted character sum $\sum_{j\le n}\chi(j)\log(j)/j$ using divisors, bound the character tail by partial summation and group the remaining terms by $\lfloor n/d\rfloor$. The estimates in (6)–(7) and the missing dyadic block give the saving.

### A6.115 Every signed exponent divides the stated small integer

**Plain statement:** For every $n\ge2$ one has $k_-\mid3$, $k_+\mid12$ and $3\nmid\gcd(k_+,k_-)$. At least one of the two cubics is irreducible.

**Proof idea:** An eighth power on the positive side gives $4F=(V^2-4)V^2$ with $V=v^2-2$ even of valuation one at two. Thus $V^2/4\mid Y$ while $V^2>2\sqrt F$, contradicting A6.114 in its range. For smaller indices P2.1 and the three direct trace tests suffice. The two cubic trace targets differ by four whereas successive values of $t^3-3t$ from three differ by at least 34. Apply A6.110 and A6.113.

### A6.116 The four possible maximal-order Brown exponents

**Plain statement:** At a solution $m_0^2=F+1$ write $m_0+\sqrt F=\varepsilon_+^h$. Then $h\in\lbrace1,2,3,6\rbrace$. It is even exactly for $(m_0+1)/2$ square and divisible by three exactly for $h_+$ reducible.

**Proof idea:** We have $k_+=2h$. A totally positive square root has trace squared $2(m_0+1)$, and the substitution $m_0=2a^2-1$ gives the converse. If $3\mid h$, then $2m_0=x(x^2-3)$ for the trace of the cube root. Removing the single factor two gives coprime factors greater than one, with all primes above $n$. An odd half-integral generator returns to integer coordinates precisely at multiples of three by squaring and cubing.

### A6.117 Explicit lower bounds for the mass in odd exponents

**Plain statement:** For $L\ge550$, $\log W>0.17nL$. For $L\ge6000$, $\log W>0.334nL$. In particular $W^6>4F$ and $W^3>16F$, respectively.

**Proof idea:** On bands with a fixed number of Legendre terms, express oddness by a product of alternating step functions. Smooth away the discontinuities after bounding the integers near them. Expand in nonconstant Fourier modes and bound the prime sums by a divisor decomposition, derivative estimates and shorter shifts in the bilinear ranges. The table in §6 bounds the normalized phase errors by 0.0014 and 0.00072 respectively. Partial summation over the full bands leaves the displayed lower bounds.

### A6.118 A bounded interval for the cubic cases

**Plain statement:** Any further Brown index with $h=6$ must satisfy $10^9<n<\exp(550)$. For $3\mid h$ it must satisfy $10^9<n<\exp(6000)$. Both signed cubics are irreducible at every index with $L\ge6000$.

**Proof idea:** For $h=6$ the generator trace $v$ gives $4F=(v^2-4)v^2(v^2-1)^2(v^2-3)^2$. Every block of $W$ divides $v^2-4$ in full. This implies $W^6<4F$. The first bound in A6.117 excludes that case. The second bound excludes both cubic signs by A6.111. The lower endpoints for Brown indices come from P2.1.

### A6.119 One candidate per sign for the remaining cubic tests

**Plain statement:** For $n>10^8$ take $N=4F/27$. Multiply the full blocks of $N$ of odd exponent or for which the negative signed stripped unit fails the square test of §5 to get $G$. Set $B=\sqrt{N/G}$. The cubic has an integer root exactly if the single residue $v$ in (12) with $k=16$ is positive and satisfies $Gv^3+sv=B$. For $L\ge550$ one may take $k=1$.

**Proof idea:** Rewrite the trace equation as $N=u(u+s)^2$. The coprime allocation forces $G\mid u$ and $u=Gv^2$. The local inverse uses $P=1+XP^3$ through degree $k-1$, giving $v\equiv sB P(-sN)\bmod G^k$. Its derivative condition gives uniqueness. Prime bands and A6.117 bound $v<G^k$. The test still involves integers of factorial size.
