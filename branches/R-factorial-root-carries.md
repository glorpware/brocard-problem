# Finite and infinite continuation of factorial roots

**Precise statements and proofs.** [PRO-07](../docs/research/2026-12-12-pro-07-factoradic.md).
At level $k$ use $0\le r<k!$ with $r^2\equiv1\bmod k!$ and
$c=(r^2-1)/k!$. A lift adds $dk!$ for a digit $0\le d\le k$.
For targets $n\ge4$ let $H_n=\lfloor\sqrt{n!+1}\rfloor$ and let
$h(n)$ be the first index with $h!>H_n$. Compare
[R3.11–16](../ai/R3.11.md), [R3.19](../ai/R3.19.md),
[R3.23](../ai/R3.23.md) and [R3.28–33](../ai/R3.29.md).
A sequence of compatible residues need not come from one ordinary integer.

### R3.67 Even carry is exactly infinite extendibility

**Plain statement:** For $k\ge4$ a state continues indefinitely exactly when $c$ is even. An odd carry dies by the next even level under every digit choice. A nontrivial infinitely extendible $r$ satisfies $r\ge\lceil\sqrt{2k!+1}\rceil$.

**Proof idea:** At a new odd prime $q$ the two Wilson digits are $r\pm1\bmod q$. At a composite step $q\ne4$ solve $2rd\equiv-c\bmod q$, giving one child for odd $q$, and zero or two for even $q$ according to parity. At four all four digits work. The exceptional dyadic roots have odd carry and cannot lift to the next dyadic power. The other roots have compatible choices of signs at every prime and so continue. The height bound follows from $c\ge2$ and is attained at $(4,7)$.

### R3.68 Zero digits and the bounded carry

**Plain statement:** A fixed root $1<r<k!$ keeps its digits zero to level $j\ge k$ precisely when $(j!/k!)\mid c$. For $h(n)\le j\le n$ the nontrivial roots up to height $H_n$ are exactly $r>1$ with $r^2=1+bj!$, $1\le b\le n!/j!$.

**Proof idea:** Each zero digit divides the carry by the next index. It suffices to retain its gcd with the remaining product for the zero run. The whole lift system instead retains all prime-power signs and the dyadic exception, equivalently the Chinese remainder data. At $j=n-1$ only $b=n$ can finish, which still asks for the original square.

### R3.69 Unbounded false runs on doubling chains

**Plain statement:** For every $t\ge3$ the moduli $M_i=2^i(2^{t-1}-1)$, $0\le i\le t+2$, admit a reachable root within the final square-root height with $t-1$ zero digits followed by a step with no lift.

**Proof idea:** Take $r=2^t-1$. The first modulus larger than $\lfloor\sqrt{M_{t+2}+1}\rfloor$ is $M_2$, and the root is reached from one. Since $r^2-1=M_{t+1}$, the carry halves to one. Neither final digit clears it. These ratios are all two, so this control says nothing about a factorial-specific bound.

### R3.70 Global signs cannot persist at fixed lag

**Plain statement:** For $t\ge1$, $k\ge16t!$ and $j=k+t+1$ there is no $1<r<(j-1)!$ with $r\equiv\pm1\bmod k!$ and $j!\mid r^2-1$.

**Proof idea:** Put $r=u k!+\varepsilon$. The old prime-power part of $j!/k!$ divides $2u$, and each new prime $p=k+a$ is simple. Wilson determines a zero or one specified nonzero residue of $u$ there. Combine the nonzero choices after multiplying by $t!$. An integral error of absolute value below one vanishes. The resulting sum excludes gaps $j-p\le2$. Equal parity of the remaining gaps contradicts integrality after clearing denominators.

### R3.71 All one-step sign exceptions

**Plain statement:** For $h\ge2$ the pairs $1<r<h!$ with $r\equiv\pm1\bmod (h-1)!$ and $(h+1)!\mid r^2-1$ are $(3,5),(4,11),(4,19),(5,71)$ in $(h,r)$ coordinates.

**Proof idea:** For $h\ge6$ the global negative root would need $h+1\mid h!-2$, impossible by Wilson or compositeness. Odd composites have no other possibilities. Even composites leave $h!/2\pm1$ with carries $h!/4\pm1$, neither divisible by $h+1$. For prime $h$ the two nontrivial Wilson digits force $h+1$ to divide four or six. Direct substitution handles smaller $h$.

### R3.72 Classification of dyadic neighbors

**Plain statement:** For $h\ge2$ the only roots $1<r<h!$ of one modulo $h!$ with $r=2^a\pm1$, $a\ge1$, are $(h,r)=(3,5),(4,5),(4,7),(4,17),(5,31),(8,8191)$.

**Proof idea:** At $h\ge9$ put $E=v_3(h!)$. Factor $r^2-1$ and lift at three to obtain $3^{E-1}\mid a-1$, with $a\ge2$. Already $2^{3^{E-1}}>h!$ at $9,10,11$. Increasing $h$ by three at least cubes the left side, preserving the contradiction. The remaining small exponents can be tested directly.

### R3.73 Least roots and exact intervals for a false candidate

**Plain statement:** For $j\ge3$ let $\rho(j)$ be the least root above one below $j!$. It is nondecreasing. At $h(n)\le j\le n$ a bounded run reaches $j$ exactly if $\rho(j)\le H_n$ and a fixed $r>1$ of factorial order $J=\max\lbrace j:j!\mid r^2-1\rbrace\ge3$ gives a false run starting at $h(n)$ exactly for $r^2-1<n!\le(J!)^2-2$.

**Proof idea:** Any smaller root at the next level also works at the current one. Staying within height is sufficient because the representative is already below the starting modulus. Remove equality $r^2-1=n!$ for a false candidate. Then $h(n)\le J$ gives precisely the upper endpoint.

### R3.74 A shared modulus for the dyadic screen

**Plain statement:** Set $M_a=\operatorname{lcm}(h(a)!,2^{v_2(a!)})$ and let $R$ be its least root of one above one. If $4\le a\le b$ and $b!<R^2-1$, no $a\le n\le b$ admits $1<r\le H_n$ with $M_n\mid r^2-1$.

**Proof idea:** Both ingredients of the lcm grow by divisibility. A survivor would lie below $R$ and be a root for $M_a$. The last endpoint certified using this one minimum is characterized by $b!<R^2-1\le(b+1)!$. This specialization of the shared-modulus principle makes no assertion about the next minimum.

### R3.75 Both odd parts grow effectively

**Plain statement:** Write $C_0=57(20\sqrt3)^6\log(2e^5)/\log3$. For $h\ge12$ with $h/(8C_0\log h)>\log3$, both odd parts of $r\pm1$ exceed $\exp(h/(8C_0\log h))$ whenever $1<r<h!$ and $h!\mid r^2-1$.

**Proof idea:** Write $r-\varepsilon=2^a u$ with $u$ odd. If $3\mid u$ then $3^{v_3(h!)}\mid u$. Otherwise apply Yu to $2,-\varepsilon u$ with exponents $a-1,1$. Subtracting one gives $-\varepsilon(r+\varepsilon)/2\ne0$, divisible by the full power of three. Use $B=\max(3,\log(h!)/\log 2)\le h^2$ and $v_3(h!)\ge h/4$. The stated threshold lets the bound on $\max(\log u,\log3)$ pass to $\log u$.

### R3.76 Complete trajectories and small horizons

**Plain statement:** The complete root sets agree at every level 2–59, reaching 262,144 roots at 59. Among targets 4–100 only $(4,5),(5,11),(7,71)$ reach the target within height.

**Computation:** Try every digit and divide carries exactly. Independently enumerate local signs, including the dyadic exceptions, and recombine by CRT. Check last horizons for all bounded candidates by prime-power membership and compare the endpoints with integer square roots.

### R3.77 Exact zero-run records through 250

**Plain statement:** For targets 4–250 the maximum number of zero digits of a false candidate is five. The first targets for records of zero through five digits are $5,8,9,25,138,213$ respectively.

**Computation:** Compute $\rho$ through 148 by a successor scan of pairs of ordinary roots and a predecessor scan of pronic idempotents. The omitted second representative in the latter cannot improve the minimum because $j!/2-1$ is available. The final minimum exceeds $H_{250}$. Exclude the actual Brown roots separately. Compare the different starting level and death convention in R3.33.

### R3.78 Thirty exact intervals for the dyadic screen

**Plain statement:** The dyadic screen is empty for every target from 39 through 316. Target 38 has a survivor.

**Computation:** At each anchor compare the two minimum searches in the manuscript and certify both endpoints of the interval. Use complete CRT through target 100 and brute force through nine as checks. Only the anchor minima are needed for the contiguous cover. This is independent of the stronger separate tests for actual solutions.
