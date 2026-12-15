# Repeated rational norm equations for the order rows

**Precise link.** The [full proof and algorithm](../docs/research/2026-12-11-conic-tower.md) use the maximal order of $\mathbb Q(\sqrt D)$, with $D>1$ squarefree. Let $G$ be its narrow class group, $2^s$ the exponent of the 2-part of $G$, $E$ the binary space on the $r$ ramified primes, and $d_\ast$ the unique nonempty principal relation of A6.84. We use the label $d$ for a subset of ramified primes by multiplying them.

For odd unramified primes $p$ in a finite set $P$, put $M_p=p-(D/p)$, $r_p=v_2(M_p)$ and $R=\max r_p$, with empty maximum zero. Let $U$ be the product of the 2-parts of their norm-one residue groups. The distinguished vector $v\in U$ is obtained by projecting the totally positive generator $\eta$ to these 2-parts. The order of its coordinate at $p$ is $2^{\lambda_p}$. We want the orders even if the generator is too large to write down.

### B5.31 Chains of norm equations recover the unit orders

**Plain statement:** The depth $k$ chain output $\mathcal H_k$ of §2 is a subgroup of $E\times U/2^kU$. For $k\ge\max(1,s,R,s+R-1)$ it consists exactly of the identity ramified vector with all even multiples of $v$, and $d_\ast$ with all odd multiples. A stopping test recovers $d_\ast$ and the orders of the coordinates without prior knowledge of $s$.

**Proof idea:** In ideals modulo rational ideals, take successive steps $(x_i)=I_i+2I_{i+1}$ from a ramified product $I_0$. Add the residue vectors of $x_i/\bar x_i$ with coefficients $(-2)^i$. The classes $[I_i]$ in $G$ are successive halves up to sign, and at sufficient depth the early ideals are principal. Their generators telescope up to even multiples of $v$, with a final ramified term killed by two. Project onto each cyclic coordinate and stop where the possible values at $d_\ast$ all have the same order. For $D=\operatorname{sf}(n!)$, A6.80 then leaves only the dyadic block to try.

### B5.32 Linear generation using a bounded number of conics

**Plain statement:** At most $rk(k+1)/2$ rational norm equations suffice to compute generators for $\mathcal H_k$. This counts equations, with no bound here on the cost of solving each one.

**Proof idea:** Odd ramified norm characters test whether the last ideal has square class in $G$. Then one rational point of the required positive norm determines the next ideal up to a ramified correction. Two choices of point differ modulo scalars by a square, which can be absorbed at the next step without changing the final output. A basis of the integer lattice of extendible combinations needs no more vectors than the current list. Appending the ramified generators increases its size by at most $r$ per level. See §3 for extension of changes at the end of a prefix.

### B5.33 Simultaneous order constraints on the same initial vector

**Plain statement:** At $f=f_{u+2}$ from B5.16, let $E_{u,k}$ retain the initial vectors whose depth $k$ output is represented by an element of $U[2^{u+1}]$. These are exactly the ramified products whose narrow order class belongs to $2^kG_f+\pi(U[2^{u+1}])$, with $\pi$ the order-change map. At a solution with $v_2(h)=u$ they must retain $d_\ast$.

**Proof idea:** Project each step to the order class group and telescope modulo $2^k$. For the reverse inclusion lift a chain of classes in the maximal order, taking any ideals representing them away from the test primes. The discrepancy in residues is a multiple of $2v$ modulo $2^kU$. Change the generator by a totally positive unit to remove that discrepancy. The test at depth one is precisely $W_f$.

### B5.34 Higher ranks as dimensions

**Plain statement:** For $f$ supported on primes with $r_p\ge k+1$, require the depth $k$ output to vanish modulo $2^kU$. The dimension of the surviving ramified space is $1-\omega(f)+r_{2^{k+1}}(G_f)$ with the rank convention of B5.13.

**Proof idea:** The vanishing test says the ramified class is a $2^k$-th power. In the order-change kernel the 2-torsion is represented by multiples of $v$ and by $U[2]$. The latter maps to zero modulo $2^k$, while $v$ is represented by the ramified relation. Thus the image of the ramified columns is that of all the 2-torsion. Compute its dimension by subtracting ranks as in B5.13.

### B5.35 The cost of learning residue signs

**Plain statement:** In §6 let $s_{u,k}$ count binary dimensions when keeping the initial vector and the detected signs for $u+1\le r_p\le u+k$, and $e_{u,k}=\dim E_{u,k}$. Then $s_{u,1}=e_{u,1}$ and $s_{u,k}=e_{u,k}+s_{u+1,k-1}-e_{u,k-1}$ for $k\ge2$. In particular $s_{u,k}\le\dim W_{f_{u+k+1}}$ for the factorial prime sets.

**Proof idea:** At depth one all bits come from the norm character. In the kernel of the first projection, normalize the first generator to one and remove that step. This divides the residue data by $-2$ while increasing the allowable exponent by one. Forgetting the next initial vector loses exactly the dimension of the stronger order test at the preceding depth. Apply nesting for the final bound.

### B5.36 One point gives the second test

**Plain statement:** For $d\in W_{f_{u+2}}$ a rational point of norm $d$, integral and a unit at the tested primes, gives a translated binary system for depth two. If it is consistent, the number of patterns at $r_p=u+2$ is $|W_{f_{u+3}}|/|W_{f_{u+2}}|$.

**Proof idea:** Compute the denominator in the maximal order. It is the norm of the initial half-ideal up to the selectable ramified product. The next generator enters the fourth-order character through its norm alone. Test the ramified equations and (8) of §7, then read the remaining binary signs. The kernel of the last reading consists exactly of the stronger level-one rows.

### B5.37 Second-level replay

**Plain statement:** For $4\le n\le736$ the second conic level reduces 43 nonidentity projected vectors at $u=0$ to 24 and 195 full nonidentity vectors at $u=1$ to 103. The last represented indices are 123 and 474 respectively.

**Proof idea:** Run `.venv/bin/python -O -I scripts/modular/conic_affine.py`. One calculation uses fourth-order powers and affine row elimination. Another uses a different rational point, the trace of a residue square root, and column dependencies. The [full comparison](../docs/research/2026-12-11-conic-replay.md) includes the genuine ambiguity at $n=22$ and a denominator error that would change the sign at 37. These counts measure the effect of this extra algebraic condition, independent of the size tests in B5.23.
