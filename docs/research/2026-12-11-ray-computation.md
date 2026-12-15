# Checking the ray scores in two ways

Run `.venv/bin/python -O -I scripts/arithmetic/ray_profiles.py` from the repository root. This is a finite integer-arithmetic check, independent of the asymptotic bounds.

For $4\le n\le19$ put $\Delta=\operatorname{disc}\mathbb Q(\sqrt{\operatorname{sf}(n!)})$. For every odd $p\le n$ use finite modulus $p\mathcal O$, and for $p=2$ and $n\ge6$ use $4\mathcal O$. In all ray and base class numbers mark both infinite places. The script prints $n,\Delta,H$ and triples $(p,R_p,\lambda_p)$ in the notation of [the ray proof](2026-12-11-ray-profiles.md).

## Counting marked cycles without a fundamental unit as input

Write $x=(b+\sqrt\Delta)/(2a)$ with $a,c$ positive integers, $4ac=\Delta-b^2$ and $\gcd(a,b,c)=1$. Enumerate exactly $x>1$ with $-1<x'<0$. Necessarily $1\le a<\sqrt\Delta$ and $|\sqrt\Delta-2a|<b<\sqrt\Delta$. Put $L_x=\mathbb Z+\mathbb Zx$. One digit $a_0=\lfloor x\rfloor$ sends $x$ to $y=1/(x-a_0)$ and $yL_x=L_y$. The ordinary cycles of this permutation on reduced numbers count wide classes. Minimal period lengths are odd exactly when the field admits a unit of norm $-1$. See M. Kaneko, H. Sakata and M. Takeuchi, [*On the parity of calibers of real quadratic orders*](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf), Šiauliai Mathematical Seminar 11(19) (2016), 35–43, §§1–2, especially the discussion before Lemma 1 and (1). Thus two digits per step count $H$ cycles. Two steps leave one orbit on an odd length cycle, and split an even length cycle in two. The narrow class number equals the wide one in the former case and twice the wide one in the latter by the sign map on units.

Let $\omega=(l+\sqrt\Delta)/2$ with $l=\Delta\bmod2$. Since $ax=\omega+(b-l)/2$ and $ax^2=bx+c$, $L_x$ is a fractional $\mathcal O$-ideal. Its multiplier ring is $\mathcal O$ by maximality. For an integer modulus $q\ge2$ mark a generator of $L_x/qL_x$ as an $\mathcal O/q\mathcal O$-module. In coordinates an element $u+vx$ has this property exactly when

$$
\gcd(q,au^2+buv-cv^2)=1.
$$

The determinant of its two columns under multiplication by $1,\omega$ from the basis of $\mathcal O$ to the basis of $L_x$ is $a$ times its field norm. Each fiber has $|(\mathcal O/q\mathcal O)^\times|$ elements since invertible ideals are locally free of rank one. The script checks this separately. A digit sends $(u,v)$ to $(v,u+a_0v)$ by multiplication by $y$.

The proof of the unmarked multiplier in [§5 of the ray proof](2026-12-11-ray-profiles.md) applies to each such $L_x$. Each two-step cycle therefore returns with multiplier $\eta$, the positive generator in $\mathcal O$. The marked cycles above it have length $\operatorname{ord}(\eta\bmod q\mathcal O)$ times its length. Their total number is

$$
H |(\mathcal O/q\mathcal O)^\times|/\operatorname{ord}(\eta\bmod q\mathcal O),
$$

the narrow ray number by [Kopp and Lagarias, Corollary 6.7](https://arxiv.org/pdf/2212.09177v3#page=34). The implementation counts marked cycles directly, with inputs $\Delta,q$ on this path. Neither the discriminant nor the number of unmarked states is claimed to be polynomial in $n$.

## Independent absolute count by a norm search

Starting from $\Delta$, find the least positive $B$ such that $A^2=\Delta B^2+4$ with $A>0$ integral and $A\equiv\Delta B\bmod2$. Then $\eta=(A+B\sqrt\Delta)/2$. Monotonicity in $B$ proves minimality. Direct multiplication in the basis $(1,\omega)$ gives its exact residue order. The coefficient cap 700,000 raises an error if exceeded and suffices here.

For an independent computation of $H$, enumerate ideals

$$
I(a,b)=\mathbb Za+\mathbb Z(b+\omega),\quad 1\le a\le\sqrt\Delta,\quad
 0\le b<a,\quad a\mid b^2+l b-C,\quad C=(\Delta-l)/4.
$$

Indeed $\omega^2=l\omega+C$, so the divisibility condition means closure under $\omega$. These are exactly the primitive integral ideals in this norm range. In triangular form $\mathbb Za+\mathbb Z(b+k\omega)$, closure under $\omega$ forces $k\mid a$ and $k\mid b$, so primitivity forces $k=1$.

Every wide class has a representative in that list. Given an integral ideal $J$ in its inverse class, the real two-embedding lattice has covolume $\sqrt\Delta\thinspace\mathrm N(J)$. A square of side $T$ with $T^2>\sqrt\Delta\thinspace\mathrm N(J)$ contains two distinct points congruent modulo this lattice, by translation into a fundamental domain and comparison of areas. Their difference gives a nonzero $\delta\in J$ of absolute norm at most $T^2$. The integral ideal $(\delta)J^{-1}$ has norm at most $T^2/\mathrm N(J)$, hence one can take norm at most $\sqrt\Delta$ by integrality and choosing $T$ just above the threshold. Removing rational integer content can only decrease this norm.

Two entries $I(a,b),I(d,e)$ are wide-equivalent exactly when $I(a,b)$ times the conjugate of $I(d,e)$ contains an element of norm $\pm ad$. The four generating columns in the basis $(1,\omega)$ are

$$
(ad,0),\quad(a(e+l),-a),\quad(db,d),\quad(b(e+l)-C,e-b).
$$

The index is $ad$. An element belongs precisely when its determinants with each generator are divisible by $ad$. The gcd of the minors is the index, and adding one element preserves the lattice exactly when the index is unchanged.

For norm $M$ of either sign, multiply the candidate $\delta=(u+v\sqrt\Delta)/2$ by a power of $\eta$ so the first embedding has absolute value in $[\sqrt{|M|/\eta},\sqrt{|M|\eta}]$. Then $\Delta v^2\le |M|\operatorname{Tr}\eta-2M$ by comparing embeddings. Multiplication by $-1$ makes $v\ge0$. Check both signs of $u$ with $u^2=\Delta v^2+4M$. The same search determines whether a unit of norm $-1$ exists, giving $H$ from the independent ordinary count. For squarefree positive $M$ supported on ramified primes, this norm test detects narrow-principal ramified products, since for each $p\mid M$ there is exactly one ideal above $p$ of norm $p$.

## Results and boundary cases

The two paths agree for all 16 factorial fields counted with repetition. The script covers 815 reduced states, 1,146 primitive lattice ideals, 183 narrow cycles, 567,324 marked states, 78 individual ray counts and 80 complete trace towers (the first return exponent in the factorial order times $1,2,3,4,8$). The ramified support is checked by norm tests for all subsets against the squarefree part of the trace plus two. The block-gap decision and direct integer-square test both return $4,5,7$.

* At $n=7$ one gets $\Delta=140$, $H=4$ and triples $(2,8,2),(3,8,2),(5,16,0),(7,12,1)$. These separate 35 and 36 and further separate $6-1$ from $6+1$.
* At $n=10$ the odd exponents $\lambda_p$ are $1,1,0$ on $3,5,7$ and the dyadic exponent is 2. Odd blocks alone give $V=3^4\cdot5^2=2025$, $U=7$, $d=64$. Neither gap is one.
* At $n=17$ the odd $\lambda_p$ run from 0 to 3 with $\lambda_7=3$. This illustrates the high level without assuming that any asymptotic cutoff applies to this example.
