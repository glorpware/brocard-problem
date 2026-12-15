# Which strings of Wilson witnesses can one prime realize?

For an odd prime $p$ and $1\le j<p$, put $n=p-1-j$, $f_j=j!-(-1)^j$ and $W_j=j!f_j$. Wilson's theorem gives $((j!)^2)(n!+1)\equiv W_j\pmod p$. A negative Legendre symbol therefore certifies an individual nonsolution. For a fixed finite set of rows omit the finitely many primes dividing $2\prod W_j$ or below the window. Prime density here means the limiting fraction **among primes**. [Wilson reduction B3](B-modular.md) · [Earlier small-offset relations I3.2–5](I-probability.md)

### I3.6 Independent sign changes at every odd prime row

**Plain statement:** Choose any $k$ distinct odd primes $\ell$. As the witness prime $p$ varies, the signs of $(W_{\ell-1}W_\ell/p)$ are jointly uniform on all $2^k$ patterns. The number of sign changes in these $k$ pairs has exactly the binomial limiting distribution with parameters $k$ and $1/2$. The pairs are disjoint, so each change witnesses a different factorial index.

**Proof idea:** At every odd prime $q<\ell$ both shifts $f_{\ell-1},f_\ell$ are units, and $(\ell-1)!\ell!=\ell((\ell-1)!)^2$ has even valuation. At $q=\ell$ the shifts are congruent to $-2$ and $1$, respectively, by Wilson's theorem. The valuation of $W_{\ell-1}W_\ell$ there is exactly one. For any nonempty product of the selected transitions, its smallest selected prime has odd valuation. This proves independence in $\mathbb Q^\times/\mathbb Q^{\times2}$. Independent quadratic characters realize all sign vectors with equal prime density: expand a pattern indicator as $2^{-k}\prod_i(1+\sigma_i\chi_i)$ and use the prime number theorem in fixed arithmetic progressions on each nonprincipal product. No hypothesis on primes in tuples is involved. Thus the rank of the offsets $1\le j\le D$ is at least $\pi(D)-1$ for $D\ge2$. [PNT in progressions, ch. 11](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf)

An unconditional consequence for a moving window is qualitative. For any integer function $D(p)\to\infty$ with $D(p)<p-1$ and fixed $b$, the fraction of primes witnessing **at most** $b$ indices among $p-1-j$, $1\le j\le D(p)$, tends to zero. For each fixed $k$, eventually the window contains the first $k$ selected pairs. Its exceptional fraction has upper limit at most $2^{-k}\sum_{i=0}^b\binom{k}{i}$, which tends to zero. This order of limits supplies no rate for a prescribed growing window.

### I3.7 Independent consecutive rows under ordinary abc

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 only skimmed it; no step was found wrong and none was checked in full.

**Plain statement:** Fix $0<c<2$. For all sufficiently large $J$, the $h$ Wilson squareclasses at $J\le j<J+h$ are independent for every $1\le h\le c\sqrt J$. For each such fixed block every sign pattern has prime density $2^{-h}$. In particular one prime can certify every one of the $h$ consecutive indices immediately corresponding to these offsets. For $c<\sqrt2$ each individual row also has a prime of multiplicity one occurring in no other row of the block.

**Proof idea:** For either sign, the product $U_j$ of the primes occurring exactly once in $f_j$ has $\log U_j\sim j\log j$ under ordinary abc. E1.24 covers the plus sign. For the minus sign use $1+(j!-1)=j!$. With $P_j=\prod_{q\le j}q$, abc bounds $\operatorname{rad}(f_j)$ below by $(j!/K_\varepsilon)^{1/(1+\varepsilon)}/P_j$. The repeated-prime part is at most $(f_j/\operatorname{rad}(f_j))^2$. Take the upper limit of its relative log size and then let $\varepsilon$ decrease to zero. This proves the same limit on both parity subsequences, uniformly for $J\le j<J+h$ as $J\to\infty$. [E1.24 and its formalized plus-sign version](E-conditional-abc.md)

For $i<j$, a common divisor of $f_i,f_j$ divides $j!/i!-(-1)^{j-i}$. Consequently $\log\gcd(f_i,f_j)\le |j-i|\log(J+h)+\log 2$. The signed cancellation is also checked in a [standalone Lean file](../lean/DependencyArithmetic.lean), which compiles standalone with `lake env lean` (Lean 4.24.0, pinned Mathlib, 2026-12-09) and is not part of the build or the axiom audit. Every prime in $U_j$ exceeds $j$. Removing those that can divide any factorial in the block costs at most $h\log(J+h)$ in log mass. To show a nonempty subset $S$ of the $W_i$ has nonsquare product, choose a median $j\in S$. If $m$ is a median of the entire block, then

$$
\sum_{i\in S}|j-i|\le\sum_{i\in S}|m-i|\le\sum_{i=J}^{J+h-1}|m-i|=\lfloor h^2/4\rfloor.
$$

After removing primes shared with the shifted factorials of the other indices in $S$, at least $(1-c^2/4-o(1))J\log J$ remains. Thus an odd prime divides the selected product exactly once. This proves independence. If one needs a private prime for **every** row against the entire block, the maximal sum is $h(h-1)/2$, giving $c<\sqrt2$. The prime density follows as in I3.6. The threshold in $J$ is ineffective under ordinary abc; the equal-density conclusion is for each fixed block separately.

### I3.8 An unconditional 500-index family

**Plain statement:** The 500 consecutive integers $W_8,\ldots,W_{507}$ have rational squareclass rank 500. Hence the primes which witness *every* index in $[p-508,p-9]$ have relative density $2^{-500}$. This is an unconditional infinite family.

**Proof idea:** Evaluate the constants at successive unramified odd primes, encode a nonresidue as a one, and do exact binary column elimination. By the prime 5501 this gives 500 pivots. A square product would vanish in every column, so full rank certifies independence over the rationals. A second arithmetic method deletes all prime factors shared with any other row by repeated gcd, then uses an integer square root on what remains. It finds private odd factors for 499 rows. Every square relation must omit these rows, and the remaining constant is a nonsquare by an integer square-root comparison. This second method therefore verifies all 500 independent rows. It also finds private factors for all 300 rows in $100\le j\le399$. [Reproduction script](../scripts/modular/wilson_block_rank.py)

| Rows $j$ | Count | Private odd factors found in this many rows | Prime-character rank certified | Last pivot prime |
|---|---:|---:|---:|---:|
| 32–255 | 224 | 224 | 224 | 2357 |
| 100–399 | 300 | 300 | 300 | 3301 |
| 8–507 | 500 | 499 | 500 | 5501 |

Run `python scripts/modular/wilson_block_rank.py --start 8 --length 500`. The example deliberately keeps $j$ separate from $n$: a prime at 5501 finishes the rank certificate; a prime realizing any particular one of the $2^{500}$ patterns can be much larger. The argument proves the frequency of such primes without exhibiting the first prime for that pattern.

For a smaller instance with an actual witness, the prime $1{,}449{,}673$ certifies all 16 indices from $1{,}449{,}649$ through $1{,}449{,}664$. Forward multiplication of each factorial modulo this prime gives Euler-criterion value $-1$ at all 16 indices. This is a check inside the previously searched range.

### The missing covering estimate

For classification, **every index** in the residual interval needs a prime. I3.6–8 control several indices behind **one chosen prime**. The quantifier changes when the rows are read at a fixed $n$. A specific open target is to prove for each $n$ in a residual dyadic interval that

$$
\sum_{n<p\le n+D}\left(\frac{W_{p-1-n}}{p}\right)
\mkern5mu<\mkern5mu\operatorname{card}\lbrace p\in(n,n+D]:p\nmid W_{p-1-n}\rbrace.
$$

Use $W_0=0$. Unit symbols are $\pm1$, so this strict inequality is exactly the assertion of a negative symbol. A genuinely sufficient analytic leaf would be a lower bound for the right side and an independently smaller upper bound for the left, valid pointwise without assuming $n!+1$ nonsquare. The same-prime independence results can be used to design block tests and to falsify proposed independence models. They leave this different-prime estimate open. [Earlier means, pointwise GRH certificate and computing limits](B-witness-scales.md)
