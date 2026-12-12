# Counterexamples to discarding the exact cofactor

**Precise link.** A positive square at $F+1$ and the valuations of $F$
at all primes up to $n$ do not by themselves imply $F=n!$.
The [PRO-10 manuscript](../docs/research/2026-12-12-pro-10-independent.md)
exhibits explicit failures. For the square-multiplier restriction use
H4.2–3, and for the single-orientation question compare R1.41 and R2.4.
Neither of the following constructions produces a further Brown solution.

### R2.11 Minimal-degree Catalan controls at all truncation orders

**Plain statement:** Let $n\ge4$, $N=n!/4$, $r\ge0$ integral and $X(T)=1+2T\sum_{j=0}^r(-1)^j C_j T^j$ with Catalan numbers $C_j$. Then $X(N)^2-1=n!Q$ is no factorial, $Q\ge N+1$ and $Q\equiv1\bmod N^{r+1}$. Among rational polynomials whose squares agree with $1+4T$ modulo $T^{r+2}$, the only ones of least degree are $\pm X$, of degree $r+1$.

**Proof idea:** The Catalan recurrence forces all coefficients successively once the constant sign is chosen. The final required coefficient is nonzero. Pair consecutive terms by parity to bound the sum below by 1 for even $r$ and above by $1-N$ for odd $r$. Expanding the square gives the size and congruence, so the value exceeds $(n+1)!$ without increasing the exponent of 2. Arbitrary signs of $X(N)$ at the prime-power components of $n!N^{r+1}$ give arbitrarily large roots retaining the same cofactor congruence by the Chinese remainder theorem.

### H4.9 A simultaneous Pell control preserving all internal valuations of nine factorial

**Plain statement:** For a nonsquare integer $R>1$ and fixed $B\ge1$ there are arbitrarily large $F$ divisible by $B$ with $F+1$ and $RF+1$ square. At $R=10$ one can even require $F\equiv157\cdot9!\bmod 210\cdot9!$, preserving every valuation of $9!$ at primes through 9.

**Proof idea:** Multiply $1+\sqrt R$ by successive powers of a positive integral norm-one unit greater than one returning to 1 modulo $B$. The norm $1-R$ gives the two squares with $F=Y^2-1$ for the second coordinate $Y$. At 10 take $19+6\sqrt{10}$ to powers $4320+1814400j$ for $j\ge0$. The initial power has coordinates $(1,28486080)$ modulo $210\cdot9!$, and the added power returns to 1. This gives the congruence by multiplication and $\gcd(157,210)=1$. Square $R$ instead has the sharp size restriction H4.2.
