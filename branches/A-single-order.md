# A single relation in a shorter quadratic order

**Precise link.** Take squarefree $D>1$ and an odd squarefree $f$ coprime to $D$. Write $M=Df^2$ and $O_f=\mathbb Z[\sqrt M]$. In its strict class group, $R_f$ labels the unique nonempty principal product of the ambiguous generators specified in [§1 of the proof](../docs/research/2026-12-11-ambiguous-order.md). Its labels are primes. Put $d_f=\prod_{p\in R_f,\ p\nmid f}p$ and let $\epsilon_f>1$ generate the totally positive units. At odd primes set $r_p=1$ for $p\mid D$ and $r_p=v_2(p-(D/p))$ otherwise. The symbol $(D/p)$ is the Legendre symbol.

### A6.95 A relation reads signs on and off the discriminant

**Plain statement:** For $p$ odd dividing $M$ the constant coefficient of $\epsilon_f$ has sign $(-1)^{[p\in R_f]}$ modulo $p$. At odd $p\nmid M$ with $r_p=1$, the order of $\epsilon_f$ modulo $p$ is even precisely if $(d_f/p)=-1$.

**Proof idea:** Let $\alpha$ be a totally positive generator of the principal product of ideals. Its quotient by its conjugate is an odd power of $\epsilon_f$, since an even power would make the ideal rational principal. At primes dividing $M$, reducing this quotient reads the labeled signs directly. Away from $M$ its quadratic character in the norm-one group reads the squareclass of the norm of $\alpha$. When $r_p=1$ this detects the full even part of the order.

### A6.96 One candidate for both kinds of upper neighbor

**Plain statement:** Take $F=n!=Ds^2$ for $n\ge4$, with $D$ squarefree. Choose $f$ supported on odd $p\le n$ with $r_p\ge2$ so that the product $Q$ of the full odd-prime blocks at $r_p=1$ or $p\mid f$ satisfies $4Q(Q+1)>F$. The signs in A6.95 give a single candidate $a_0$ by the Chinese remainder theorem in §2, and $F+1$ is a square exactly when $4a_0(a_0+1)=F$.

**Proof idea:** If $m^2=F+1$, the unit $m+(s/f)\sqrt M$ is a power of $\epsilon_f$. An even power would make all the prescribed signs positive, forcing $Q$ to divide $(m-1)/2$ despite the size condition. An odd power gives precisely the signs from the one labeled relation, even if $(m+1)/2$ is square. The signs assign each full block to one of the two consecutive factors. The smaller factor lies below $Q$, so it is the least nonnegative representative. The counterexample at $n=7,f=1$ explains why equality in the threshold is insufficient.

### A6.97 The size of the chosen order

**Plain statement:** Take the eligible primes in increasing order and stop at the first adequate product, possibly empty. Then $\log f\le\exp(C(\log n)^{3/4})$ eventually for an absolute $C$, and $\log(4M)\sim n\log2$. Outside $O_\delta(X^{3/4+\delta})$ integers $4\le n\le X$ the choice is $f=1$, for every fixed $\delta>0$.

**Proof idea:** The full prefix through the cutoff in A7.14 is already adequate. The sum of the logarithms of those primes bounds the log of the conductor multiplier. The leading cost comes from the odd-valuation primes above $\sqrt n$, giving the alternating harmonic series. B5.38 bounds the exceptional count. This is a size estimate for the discriminant, with no practical running-time guarantee.

### A6.98 Recovering all residue orders in groups

**Plain statement:** For a finite nonempty list of odd unramified primes, let $\lambda_p$ be the exponent of 2 in the order of the maximal-order positive generator modulo $p$. The labeled relation and the size of the strict 2-class group at $f=1$ and at most $\max r_p$ products of the primes suffice to recover all $\lambda_p$.

**Proof idea:** At each step take the product of the remaining primes. The index of positive unit groups has 2-part determined by the largest remaining order modulo signs. The change in class number measures this part, while the labels detect every prime attaining the largest level. Remove the detected primes and continue. At index of odd order the same labels distinguish levels zero and one.
