# A finite search with two capped exponents

This note concerns the [quadratic height inequality H](conditional-height.md#1-the-height-input)
for **all** assignments, including those with simple factors. It uses
only the ordinary value test. The [derivative calculation](height-traces.md)
is independent of this search.

## A sufficient inequality

For a positive integer $d$, let

$$
F(d)=\prod_{p\mid d}p^{\min(2,v_p(d))}.
$$

Thus $F$ retains up to two copies of each prime. Write $d_-=k-2$,
$d_+=k+2$ and $\Delta=d_-d_+$. We already know that every positive
exponent passing H satisfies $e_p\le\max(v_p(d_-),v_p(d_+))$ by the
[squared distance identity](height-traces.md#an-unconditional-bound-near-the-cutoff).
For $p\ne3$ this gives

$$
30g(p,e_p)\le7\big((v_p(d_-)-2) _ ++(v_p(d_+)-2) _ +\big)
$$

with $x_+=\max(0,x)$. At exponent zero the gain is zero. At exponent
one it is negative. At each higher exponent the bound follows by
subtracting two on the chosen side. At 3 we know $e_3\ge5$, so we can
subtract a further 21 from the right side. Both neighbors may be even.
Counting the two excesses separately is still an upper bound at 2.
Summing with weights $\log p$ gives

$$
30\sum_p g(p,e_p)\log p
 \le 7\log\frac{\Delta}{F(d_-)F(d_+)}-21\log3.
$$

Since $\Delta<k^2$, a failure of H at a trace $k\le 2^B$ would imply

$$
2^{129}\thinspace3^{21}\big(F(d_-)F(d_+)\big)^7<k^4\le 2^{4B}.
 \tag{16}
$$

Here $129\log2<129\cdot0.694<90$. The implication has discarded
negative gains and relaxed the constant, so the converse is not asserted.
It suffices to exclude pairs of integers four apart with

$$
F(d_-)F(d_+)\le C_B,\qquad
 C_B=\left\lfloor\sqrt[7]{2^{4B-129}/3^{21}}\right\rfloor.
$$

This is a finite integer comparison. One can keep the necessary filter
$3^5\mid d_-d_+$ or drop it to check a larger set.

## Exhaustive enumeration

For $L\le k\le U=2^B$ one of the neighbors $d$ must have
$F(d)\le M=\lfloor\sqrt{C_B}\rfloor$ if the product is at most $C_B$.
Enumerate these neighbors in $[L-2,U+2]$. Test both orientations
$k=d-2,d+2$ that lie in $[L,U]$.

1. For each squarefree $r\le\lfloor\sqrt M\rfloor$, generate
   $x=\prod_{p\mid r}p^{a_p}$ with each $a_p\ge2$ and $x\le U+2$.
   Multiply by every squarefree $b$ coprime to $r$ with
   $b\le M/r^2$ and $L-2\le xb\le U+2$. Then $F(xb)=r^2b$.
   Unique factorization gives exactly this decomposition of every
   required $d$, taking $r$ to be the product of the repeated primes.
2. An independent enumeration can instead run through $f\le M$
   whose prime exponents are at most two. Start with $d=f$ and
   multiply by all products of primes whose squares divide $f$,
   allowing repetitions and the empty product, stopping at $U+2$.
   This lists exactly the positive integers with
   $F(d)=f$ up to this bound. Keep those at least $L-2$.

For the opposite neighbor $n=2k-d$, it remains to decide
$F(n)\le D=\lfloor C_B/F(d)\rfloor$. Trial division through
$\lfloor\sqrt D\rfloor$ suffices. Remove the full powers found and
charge only their first two copies. If the remaining integer exceeds
the remaining budget, it cannot pass. Indeed, every remaining prime
has square exceeding $D$, so either one repeated prime already breaks
the bound or the remaining integer is squarefree. Otherwise the
remaining integer itself is an upper bound for its charge.
One can shorten the division as soon as the square of the next
possible prime **strictly exceeds** the remaining budget
$T=\lfloor D/\text{charge so far}\rfloor$. Apply the same argument to
the unprocessed integer with $T$ in place of $D$. Equality is insufficient,
as $n=8$ with $D=4$ shows.

The absence of a surviving pair in a stated interval rules out a
failure of H there. It gives no inference above the last endpoint.

The second implementation uses a different test on $n$. Choose a
primorial $P$ through at least $\sqrt D$ and put $g=\gcd(n,P^2)$.
Divide $n$ by $g$ and remove any remaining copies of primes dividing $g$
by repeated greatest common divisors. Call the result $t$. Then
$F(n)=gF(t)$. If $t$ is squarefree this is $gt$. Otherwise a prime
of square exceeding $D$ occurs twice in $t$ and both $gF(t)$ and $gt$
exceed $D$. Thus the single test $gt\le D$ is exact.

## Finite computation

In [height_range.py](../../scripts/geometry/height_range.py) use the
47 bands $2^{B-1}< k\le 2^B$ for $54\le B\le100$. Run the following
command from the repository root.

```sh
python3 -I -B -O scripts/geometry/height_range.py --through 100 --verbose
```

Both methods check the larger search **without** the filter at 3.
They agree in every band on the number of orientations, the sums of
their traces and charges $F(d)$, and the result of testing the opposite
neighbor. The root defining $C_B$ is checked by raising both integer
endpoints to the seventh power. Some rows for reproduction follow.

| $B$ | $C_B$ | Orientations per method | Surviving orientations |
| ---: | ---: | ---: | ---: |
| 54 | 204 | 6 | 0 |
| 55 | 303 | 4 | 0 |
| 56 | 450 | 8 | 0 |
| 96 | 3,425,539,147 | 199,174 | 0 |
| 100 | 16,703,115,974 | 460,818 | 0 |
| All bands | | **2,362,158** | **0** |

An orientation is a choice of trace and a side with charge at most $M$.
The count does not measure the number of tested jets. The argument
covers **every** choice of exponents in H on this interval because
(16) is necessary for any failing assignment. The
[tests](../../tests/test_height_range.py) compare with direct
factorization on small intervals including cases with survivors.
They also insert disagreements and matching positive counts to test
that the replay fails in either case.

This is finite computational evidence, independent of the spectral
method and of J₁. It supplements the
[analytic bound through](height-traces.md#an-unconditional-bound-near-the-cutoff) $2^{53}$.
This search alone gives no bound outside its range. The separate
[Lean proof of H](height-verification.md) covers every admissible trace.
The written reduction and
software were produced by AI. This computation has no Lean certificate.

## How much an abc bound would supply

Here is a separate implication using the project's
[ordinary integer abc hypothesis](../../lean/Brocard/Geometry/AbcFiniteness.lean).
It explains why previous work on the size of the constant is still relevant.
It is independent of the proof of H from the cyclic inequality.

Suppose $K>0$ is any witness at $\varepsilon=1/2$. Thus
$c<K\operatorname{rad}(abc)^{3/2}$ for positive pairwise coprime
$a+b=c$. For **every** failure of H, we have

$$
\boxed{ 2^{338}\thinspace3^{63} k^2<K^{14}. }\tag{17}
$$

To see this, put $g=\gcd(k-2,4)$ and
$(a,b,c)=((k-2)/g,4/g,(k+2)/g)$. The first two entries are coprime,
so the triple is pairwise coprime. With $F=F(k-2)F(k+2)$ in the
rest of this paragraph, we have
$\operatorname{rad}(abc)\le 2\operatorname{rad}(\Delta)\le2F$
since $abc$ divides $4\Delta$. Also $k<4c$, hence
$k^2<2^7 K^2 F^3$. Raise this to the seventh power. Cubing
$2^{129}3^{21}F^7<k^4$ from (16) gives the other estimate on $F^{21}$.
Cancel $k^{12}>0$ and use $3\cdot129-7\cdot7=338$.

In particular ordinary abc implies H at every sufficiently large trace.
The same $K$ works for **all** exponent assignments and all traces.
Only finitely many traces can fail, and each has finitely many possible
$N$ since $N\mid\Delta$. A numerical upper bound for $K$ would be a
**separate** hypothesis. For example, $K\le2^{38}$ suffices to combine
(17) with the analytic result through $2^{53}$. Indeed $3^{63}>2^{98}$
and $338+98+106>38\cdot14$. With the finite computation through
$2^{100}$ one could instead use $K\le2^{45}$ since
$338+98+200>45\cdot14$. Neither bound on $K$ is assumed here.

The [OpenAI Lean statement of ordinary abc](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Main.lean#L42-L57)
at the same revision uses an existential constant and the
[product of distinct primes](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Basic.lean#L10-L19).
Its conclusion alone supplies no numerical value meeting these thresholds.
No verification of its proof is used. This comparison does not require
any announced effective version of abc.
