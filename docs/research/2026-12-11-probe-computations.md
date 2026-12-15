# Exact checks for paired probes and low differences

Run from the repository root with Python 3.14.6. Both scripts use the standard
library and exact arithmetic. Each checks the full comparison and its totals
before printing. The optimized runs give identical output.

```sh
.venv/bin/python -I scripts/arithmetic/paired_probes.py
.venv/bin/python -O -I scripts/arithmetic/paired_probes.py
.venv/bin/python -I scripts/arithmetic/low_differences.py
.venv/bin/python -O -I scripts/arithmetic/low_differences.py
uv run --offline --no-sync pytest -q tests/test_paired_probes.py tests/test_low_differences.py
```

In the factorial tables $F=Qn!$. Both small tables count the empty subset.
A private witness is a prime occurring to odd exponent in one term and absent
from all other terms at that input. A nonsquare private factor certifies such
a prime without factoring it.

## Paired probes

Put $D=F+1$, $M^2=D$, $H_a=a^2+2aM+1$ and
$N_a=H_a(M)H_a(-M)=(a^2-1)^2-4a^2F$. Use $2\le a<n$.

- For $4\le n\le13$ and $1\le Q\le12$, all **120 inputs** have trivial
  norm kernels. Direct products and signed prime parity equations agree on
  **49,104 subsets**. A product $x+yM$ is an algebra square precisely when
  some integer $s$ satisfies $s^2=x^2-Dy^2$ and both $2(x+s)$ and $2D(x-s)$
  are squares. The script tries both signs of $s$ and also tests both
  coordinates directly on the **13 inputs** with square $D$.
  Splitting the large prime rows by root gives a kernel containing all algebra
  relations and contained in the norm kernel. At $n=12,13$ the script verifies
  the sign is automatic. At $n=12$, $Q=4$, the four entries at 13 split into
  $\lbrace3,9\rbrace$ and $\lbrace4,10\rbrace$.
- For $14\le n\le100$ and $Q\in\lbrace1,2\rbrace$, all **9,570 offsets at 174 inputs**
  have private witnesses in the norms. Remove every power of primes dividing
  the product of the other norms. Repeat with the product of
  $|(a^2-b^2)(a^2b^2-1)|=|b^2N_a-a^2N_b|$ over $b\ne a$. The second remainder
  divides the first. Both are nonsquares.
- On the **2,047** nonempty even subsets of $2,\ldots,13$, exact rational
  recursion and scaled Catalan coefficients agree for the expansion of
  $\sqrt{\prod(4a^2X-(a^2-1)^2)}$ at infinity. The script checks residual
  degree and coefficient bounds. For
  $k=2u$ selected offsets, $n=1+\max a$, $W=16\operatorname{lcm}(a)^2$ and
  polynomial part $S$, the valuation of $W^u S(n!)$ is one at each prime
  above $\max(k,\sqrt n)$ dividing a unique chosen offset, **2,953 checks**.

## Low differences

Use $t^2-F$ for $1\le t\le T$.

- For $4\le n\le12$, $1\le Q\le12$ and
  $T=\min(14,\lfloor\sqrt{F-1}\rfloor)$, signed products and binary elimination
  of the sign and prime rows agree on **1,639,248 subsets at 108 inputs**.
  **12 inputs** have nonempty relations, **36** in total, with maximum
  nullity **3**. Each relation is even and avoids odd valuations above $2T$.
- For $13\le n\le100$, $Q\in\lbrace1,2\rbrace$ and $T=4n$, all **39,776 positions at
  176 inputs** have private witnesses. One method removes primes through $2T$.
  The other removes every power of each shared prime by repeatedly dividing
  by the greatest common divisor with
  $\prod_{s\ne t}|s^2-t^2|=(T-t)!(T+t)!/(2t^2)$. Both remainders are
  nonsquares. A direct product of the other terms checks the formula for
  $2\le T\le15$ with $F=T^2+1$.
- On the **2,047** nonempty even subsets of $1,\ldots,12$, coefficient recursion
  and a Catalan expansion agree for $\sqrt{\prod(X-t^2)}$. With $k$ terms
  and $T=\max t$, the script checks residual degree and coefficient bounds,
  the approximation error and nonsquareness at $(32T^2)^k+(8T^2)^k+1$.

These are finite computations. They supply no asymptotic cutoff and exclude
no additional Brown index. A norm square need not be an algebra square.
Paired independence allows relations at the positive root alone. For instance,
at $F=4!$, one has $H_2(5)=25$ and $H_2(-5)=-15$.

OpenAI Codex (GPT-6, owner-supplied model ID `gpt-6.3-astra`) prepared
the scripts, tests and summary. The checks above ran locally. No human or
Lean verification is claimed for these computations.
