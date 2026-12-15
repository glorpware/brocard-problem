# H3 continuation: exact denominators, centered Laurent moments and compressed gap sieves

**Continuation and final frontier:** [Higher-order Laurent certificates and dyadic fixed divisors (H3.36–H3.43)](H-higher-order-laurent.md). All even lengths through 128 are now classified, with additional exclusions at 144, 160 and 192. The old frontier below records the earlier stage, not the current open range.

Research session 2026-12-10, continuation of H3.22–H3.27. H3.28, H3.29, H3.31 and H3.32 passed an independent hostile review during integration. H3.30 remains heuristic. The numerical exclusions have two complete arithmetic implementations. No claim of literature priority or Lean verification.

### H3.28: exact denominator theorem

Plain statement: Pairing formal square-root factors modulo four proves D=1 for 8|k, D=2^v2((k/4)!) for k=4 mod 8, D=2^v2(k!) for k=2 mod 4.

Proof idea: Write $k=2m$, $P(a)=\prod_{i=0}^{k-1}(a+i)$, $F=P+1$. Let $Q$ be the unique monic degree $m$ polynomial with $\deg(Q^2-F)<m$, obtained recursively by matching leading coefficients. Let $D$ be its least positive denominator, $Z=DQ$, and $B=Z^2-D^2F$. Then

$$
D_k=\begin{cases}1&8\mid k,\cr2^{v_2((k/4)!)}&k=4\bmod8,\cr2^{v_2(k!)}&k=2\bmod4.\end{cases}
$$

Proof: reverse the coefficients through degree $m$ of $\prod_{i=0}^{k-1}(1+iu)^{1/2}$; adding 1 to $P$ does not change those coefficients. The square-root recurrence gives only dyadic denominators. In the formal series ring over the 2-adic integers, shifts $b,c$ equal modulo 4 pair into an integral unit

$$
(1+bu)\sqrt{1+(c-b)u/(1+bu)},
$$

since $v_2\binom{1/2}{r}=-r-v_2(r!)=-v_2((2r)!)$ for $r\ge1$. Multiplication by an integral unit and substitution $u\mapsto du/(1+bu)$ for odd $d$ preserve minimal denominators through any truncation degree, by applying their integral inverses. For $k=4s+2$, the counts of shifts in the four residue classes are $s+1,s+1,s,s$. Pairing leaves exactly two with odd difference, reducing to the series $\sqrt{1+u}$. Its largest denominator through degree $m$ is $2^{v_2(k!)}$.

For $4\mid k$, pair outer factors and set $x=a(a+k-1)$. Then $P=\prod_{i=0}^{m-1}(x+i(k-1-i))$. The shifts modulo 4 repeat $0,2,2,0$. If $8\mid k$, every shift pairs; otherwise two remain differing by twice an odd integer. The latter case reduces to $\sqrt{1+2u}$ through degree $k/4$, whose coefficient valuation is $-v_2(r!)$. Monic integral composition with $x$ preserves minimal denominator: subtract successive leading terms to recover each outer coefficient from the composed polynomial. This proves all three cases.

### H3.29: exact dyadic coefficient valuations and projection

Plain statement: For k=2 mod 4, v2(z_i)=v2(k!)-v2((k-2i)!). For k>=6 the image of Tj modulo 2^s, 3<=s<=v2(k!), is exactly a single class modulo eight; j specifies one start class modulo D/2.

Proof idea: If $k=2\bmod4$, write $e=v_2(k!)$, $Z(a)=\sum_{i=0}^m z_i a^i$. Then

$$
v_2(z_i)=e-v_2((2(m-i))!).
$$

Indeed, the strictly decreasing valuations of $\binom{1/2}{r}$ are preserved individually under multiplication by the paired unit (constant 1) and the above substitution: at degree $r$ the diagonal term has odd multiplier and every earlier term has strictly larger valuation. Consequently $z_0$ is odd, $v_2(z_1)=1$, and $8\mid z_i$ for $i\ge2$ (when these coefficients exist). Factoring $Z(a)-Z(b)$ gives valuation $1+v_2(a-b)$ for distinct integer starts. Each odd target $j$ determines exactly one class of starts modulo $D/2$ satisfying $Z(a)\equiv j\bmod D$, by injectivity and counting.

Let $T=2a+k-1$. Reflection $a\mapsto-a-k+1$ makes $Q$ odd about its center for odd $m$, by uniqueness of the polynomial part. Thus $W=TZ=V(x)$ with $V\in\mathbb Z[x]$, $x=a(a+k-1)$: subtract multiples of the monic powers of $x$ successively from the invariant polynomial (each nonconstant invariant has even degree). For $k\ge6$, coefficients of $W$ in degrees at least 3 are multiples of 8, and its quadratic coefficient has valuation 2. Hence $V_1$ has valuation 2 and $V_i$ for $i\ge2$ are divisible by 8. Since $x$ is even on integer starts, $W(a)\equiv(k-1)z_0\bmod8$. Moreover $V(2b)=V(0)+8U(b)$, where $U$ has odd linear coefficient and even higher coefficients, and therefore permutes every ring $\mathbb Z/2^\ell$. Restricting to even starts $a=2c$, $b=c(2c+k-1)$ also permutes those rings (odd difference quotient). Thus for $3\le s\le e$, the local image of $Tj=T(Z-Dy)$ under $y^2\equiv F(a)\bmod2^s$ is precisely one complete class modulo 8, reduced modulo $2^s$: $k!\mid P(a)$ makes $y=1$ available for every start. Standalone projection onto $Tj$ modulo larger powers dividing $D$ cannot improve this factor-eight compression.

## H3.30: uniform positive residual and centered Laurent bound

For every even $k\ge8$, put $h=(k-1)/2$, $t=a+h$, $T=2t$, $f(a)=\sqrt{P(a)}$, and $d=1$ for odd $m$, $d=2$ for even $m$. There exists an explicitly rational $\Lambda>0$ such that for every real $a\ge1$,

$$
0<T^d D(Q(a)-\sqrt{F(a)})-\Lambda
<\frac{2^{d-2}D\sqrt{(k-1)!}h^{d+1}}{a(a+k-1)}.
$$

In particular $B(a)>0$ on this range, and $B$ has degree exactly $m-d$ with positive leading coefficient. This does not assert coefficientwise positivity.

Proof: the product of the principal roots of $z+i$ is analytic off the cuts $[-2r-1,-2r]$, $0\le r<m$, with upper boundary imaginary part $(-1)^r\rho(s)$ at $z=-s$, where $\rho(s)=\sqrt{\prod_{i=0}^{k-1}|s-i|}$. Applying Cauchy's formula to the decaying remainder $f-Q$, deforming onto the cuts (endpoint circles vanish by boundedness), yields

$$
Q(a)-f(a)=\frac1\pi\sum_{r=0}^{m-1}(-1)^r\int_{2r}^{2r+1}\frac{\rho(s)}{a+s}\thinspace ds.
$$

Let $I_r=[2r,2r+1]\cap[0,h]$ and $M_\ell=\sum_r(-1)^r\int_{I_r}\rho(s)(h-s)^\ell ds$, omitting empty intervals. Reflection across $h$ pairs the cuts with same sign for odd $m$ and opposite signs for even $m$. The paired kernels are respectively $2t/(t^2-w^2)$ and $2w/(t^2-w^2)$, with $w=h-s$. The geometric expansion converges uniformly on the compact integration domain for $a>0$, giving

$$
Q-f=\frac2\pi\sum_{n\ge0}M_{d-1+2n}t^{-d-2n}.
$$

All moments are positive: successive left-half integrals decrease strictly by the ratio

$$
\frac{\rho(s+2)}{\rho(s)}=\sqrt{\frac{(s+1)(s+2)}{(k-1-s)(k-2-s)}}<1
$$

whenever both points lie in the left half, and the weight decreases too. The last interval may be truncated, strengthening the comparison. The first minus the second integral is at least half the first for $k\ge8$ (ratio on $0<s<1$ bounded by $\sqrt{6/((k-2)(k-3))}<1/2$). On this first interval, $\sqrt{(k-2)!s(1-s)}\le\rho(s)\le\sqrt{(k-1)!s(1-s)}$. Integration using $\int_0^1\sqrt{s(1-s)}ds=\pi/8$ gives

$$
\frac{\pi}{16}\sqrt{(k-2)!}(h-1)^\ell\le M_\ell\le\frac{\pi}{8}\sqrt{(k-1)!}h^\ell.
$$

The leading constant is $\Lambda=2^{d+1}DM_{d-1}/\pi$, rational by the Laurent expansion of the normalized square root. Since $m\ge d+2$, the perturbation $\sqrt{P+1}-f=1/(\sqrt{P+1}+f)$ is higher order. Comparing with $B$ gives $\Lambda=2^{d-1}b_{m-d}/D$.

To prove the strict lower bound including that perturbation, use the next moment: it suffices that $(4M_{d+1}/\pi)f>t^{d+2}$. The ratio $f/t^{d+2}$ is nondecreasing by the logarithmic derivative $\frac12\sum_i1/(a+i)\ge m/t$. At $a=1$, the moment lower bound gives

$$
\frac{4M_{d+1}f}{\pi t^{d+2}}\ge\frac{\sqrt{k!(k-2)!}}{2(k+1)}\left(\frac{k-3}{k+1}\right)^{d+1}>1.
$$

For the final strict inequality use $k\ge8$, ratio $>1/2$, $d+1\le3$, and $\sqrt{k!(k-2)!}\ge720(k-1)$. For the upper bound drop the perturbation and sum the remaining geometric series with the moment upper bounds; $t^2-h^2=a(a+k-1)$. This proves the claimed inequalities.

If $F(a)=y^2$, $j=Z(a)-D|y|$ is positive integer and $T^dj$ is an integer just above $\Lambda$. Write $K$ for any rational upper bound on the numerator above. Checking starts $1\le a<A$ and integers in $(\Lambda,\Lambda+K/A^2)$ suffices. The count balances at cube-root scale in $K$, rather than the square-root scale of the previous uncentered linear-gap method. This is a fixed-length algorithm, not a uniform finite cutoff for all lengths.

### H3.31: tighter rational certificate for odd half-length

Plain statement: For k=2 mod 4 and k>=6, U=TZ-Lambda, E=T^2 B-2 Lambda TZ+Lambda^2, Lambda chosen by leading cancellation. Verified positive coefficients and degree drop yield Lambda<Tj<Lambda+K/a^2, K=max ceil(E_i/U_(i+2)).

Proof idea: For $k=2\bmod4$, $k\ge6$, form $W=TZ$, $G=T^2B$, $\Lambda=\operatorname{lc}(G)/(2\operatorname{lc}(W))$, $U=W-\Lambda$, $E=G-2\Lambda W+\Lambda^2$. Both $G,W$ are reflection invariant, of degree $m+1$ when $B$ has degree $m-1$. Leading cancellation and parity give $\deg E\le\deg U-2$. In the computational certificate check degrees, identity and signs: every coefficient of $U,E$ positive, $Z$ positive and $B$ nonnegative coefficientwise. Set

$$
K=\max_i\left\lceil E_i/U_{i+2}\right\rceil.
$$

Then $a^2E(a)\le KU(a)$ for $a\ge1$. With $q=DT\sqrt F>0$, the identity $U^2-q^2=E$ yields

$$
0<TD(Q-\sqrt F)-\Lambda=U-q=\frac E{U+q}<E/U\le K/a^2.
$$

Thus no square at $a\ge A$ unless an integer $r=Tj$ lies strictly between $\Lambda$ and $\Lambda+K/A^2$. Use exact floor/ceiling for exclusive endpoints, and project onto the single residue class modulo 8 by direct enumeration. For each further prime $p$, enumerate all pairs $(u,v)$ with $v^2=F(u)\bmod p$ and retain only residues $(2u+k-1)(Z(u)-Dv)\bmod p$. Both signs must be included. Exhaustively intersect the masks on the progression; empty intersection excludes the tail. Prefix uses the ordinary square image for starts. Use $A=\lceil(K/8)^{1/3}\rceil$. This rational certificate is independent of the analytic moment proof in H3.30.

### H3.32: fixed-divisor compression

Plain statement: If D=1, gcd of the first m+1 polynomial values divides all Z(a), by Newton differences. Square implies j congruent to +/-1 modulo 2^min(v2(g),v2(k!)-1).

Proof idea: For $4\mid k$ use H3.26's quadratic-gap bound $C_2=\max_i\lceil b_i/(2z_{i+2})\rceil$. For $a\ge A$ set $J=\lceil C_2/A^2\rceil$; verify $1\le J<2z_0$ as required by the previous certificate, then $1\le j<J$. When $D=1$, the fixed divisor $g=\gcd(Z(0),\ldots,Z(m))$ divides $Z(a)$ for every nonnegative integer $a$: Newton's expansion $Z(a)=\sum_r\Delta^r Z(0)\binom ar$ proves it, and every common divisor must divide those first values. Since $k!\mid P(a)$, $y^2\equiv1\bmod2^e$ with $e=v_2(k!)$ implies $y\equiv\pm1\bmod2^{e-1}$ (factor the difference of squares and note one adjacent even factor has valuation 1). Thus $j\equiv\pm1\bmod M$, where $M=2^{\min(v_2(g),e-1)}$. If $D>1$, instead enumerate the modulo-2 gap image. Balance $A$ near $\lceil(C_2 \cdot\operatorname{card}\text{residues}/M)^{1/3}\rceil$, and sieve the remaining arithmetic progressions exactly.

For $k=56,64$ the computed fixed-divisor valuations are 10 and 30. At $k=8,16,32,64,128$ they are 2,6,14,30,62, suggesting (not proving) $v_2(g)=k/2-2$ at powers of two. Other multiples of eight give irregular values. This is an open follow-up.

## H3.33–H3.35: complete computations

All six lengths 34, 38, 42, 52, 56, 64 have no positive integer start yielding a square. Both engines finish the entire indicated prefix and tail progressions, all final survivor lists empty.

| k | Exclusive start stop A | Tail progression entries | Tail modulus |
|---:|---:|---:|---:|
|34|5732058891|5732058889|8 (scaled)|
|38|132997795282|132997795282|8 (scaled)|
|42|4143651725396|4143651725394|8 (scaled)|
|52|1194491967674|1194491967673|2 (original)|
|56|270705243206|270705243203|1024 (original)|
|64|642593707951|642593707951|1073741824 (original)|

Total 12,780,344,996,786 prefix and tail positions per engine. These are modular sieve positions, not individual factorial evaluations. The full gap upper endpoint at length 64 is 344989870032607638216; progression compression makes the scan feasible. The scaled method rechecked 22 and 30 in much smaller domains than the prior method. The length-six positive control returns start 2 and square root 71 but also a modular tail gap survivor 63, so that run is explicitly incomplete, not an exclusion. The prior classification still applies. Length 46 was parameterized (A=108610496251210, tail entries=108610496251208) but not scanned, so remains open here.

Together with earlier work: complete classification for every even length through 44, also exclusion at 48,52,56,64. Within those lengths only the k=4 identity family and k=6,a=2 yield squares. No conclusion for arbitrary length.

### Reproduction and audit

See scripts/variants/h3_centered_extension.py and the two independent C++ traversal engines; compact exact results are in docs/data/h3-centered-extension-summary.json. The two full scans used different periodic mask constructions: A uses 64-bit words and 16384-word blocks, B uses residue marking and 65537-byte blocks. Final replay methods reconstruct coefficients by the square-root recurrence versus independent truncated binomial products, and evaluate modular products by direct multiplication versus polynomial Horner evaluation. The original full runs shared the coefficient recurrence; the final independent reconstruction was checked against every full-run coefficient list, parameter and phased table digest, not a new unperformed full scan. Both full scan outputs agreed. Each engine passed 120 direct small-domain mask controls (including boundaries 0,1,7,8,63,64,65). Both methods agreed on all 40 even lengths 2..80 for coefficients; dyadic valuations and scaled coefficient hypotheses were checked there where applicable. A recurrence-based additional check covered denominator and sign predictions through length 160. The final replay driver was executed with both engines for lengths 6 and 22; the stored full-run records for all lengths were reconciled with independently reconstructed inputs.

Compile and replay, using fresh output paths:

    g++ -O3 -march=native -std=c++17 -fopenmp scripts/variants/h3_centered_words.cpp -o /tmp/h3-words
    g++ -O3 -march=native -std=c++17 -fopenmp scripts/variants/h3_centered_bytes.cpp -o /tmp/h3-bytes
    OMP_NUM_THREADS=4 python scripts/variants/h3_centered_extension.py --method A --accelerator /tmp/h3-words --lengths 6 22 30 34 38 42 52 56 64 --output /tmp/h3-A.json
    OMP_NUM_THREADS=4 python scripts/variants/h3_centered_extension.py --method B --accelerator /tmp/h3-bytes --lengths 6 22 30 34 38 42 52 56 64 --output /tmp/h3-B.json

Compare the two JSON results using Python exact integers. For comparison with the compact summary, remove "primes" from each row's "start" and each of its "tails". Do not use JavaScript Number for the large integer parameters.

Limitations: session Python 3.13.5, GCC 14.2.0; no pinned Lean toolchain, fresh subagent/hostile-referee tool, full authenticated git checkout, parent workspace instructions, or complete repository CI available. The included scalar Lean draft is outside the generated project and unbuilt. Written proofs require review. The computations are not Lean-certified. No literature priority asserted. Prior literature: Abe (2000), Wada (2003), DOI 10.3792/pjaa.79.99, explicitly stopped before length 30; Bilu–Kulkarni–Sury's related finiteness results do not imply this classification. No abc or other conjecture used.
