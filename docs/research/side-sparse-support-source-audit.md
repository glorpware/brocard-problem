# Source audit: the rational Yu estimate with variable support

Research branch: `research/side-uniform-sparse-support`.

This note records the external input and its specialization for the full
factorization of a shifted factorial. It does not claim a new theorem of
linear forms in logarithms, and it does not register claim IDs. The final registered deductions and their completed independent review are
linked from `branches/W-uniform-sparse-support.md`. This audit retains its
valid preliminary constant 14; the final note improves it to 13.

## 1. Source that was actually inspected

Attila Bérczes, Jan-Hendrik Evertse and Kálmán Győry, **Effective results for
hyper- and superelliptic equations over number fields**, *Publicationes
Mathematicae Debrecen* **82** (2013), 727–756,
[DOI: 10.5486/PMD.2013.5748](https://doi.org/10.5486/PMD.2013.5748).
The [publisher's complete PDF](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf)
was opened on 10 December 2026. Relevant printed pages are **737–738**
(PDF indices 10–11): Section 3.5 supplies the notation; the finite-place
part of the proof of Proposition 3.10 supplies the estimate.

The setup has an integer number of factors `r >= 2`, nonzero algebraic
numbers `alpha_i`, integer exponents `b_i` not all zero, and
`Lambda = product alpha_i^b_i - 1 != 0`. It uses

$$
B=\max(3,|b_1|,\ldots,|b_r|),\qquad
\Theta=\prod_{i=1}^r\max\lbrace h(\alpha_i),m(d)\rbrace,\quad m(1)=\log 2.
$$

The displayed finite-place estimate on p. 738 is

$$
\operatorname{ord} _ {\mathfrak p}(\Lambda)
\le (16ed)^{2r+2}r^{3/2}\log(2rd)\log(2d)e_{\mathfrak p}^{\thinspace r}
\frac{N\mathfrak p}{(\log N\mathfrak p)^2}\thinspace\Theta\log B.
$$

The authors attribute it to the consequence of Yu's Main Theorem on p. 190
of **K. Yu, p-adic logarithmic forms and group varieties III**, *Forum
Mathematicum* **19** (2007), 187–280,
[DOI: 10.1515/FORUM.2007.009](https://doi.org/10.1515/FORUM.2007.009).
Yu's publisher metadata and abstract were opened; his full original PDF
was not accessible in this session. Thus the inspected mathematical input
is the displayed estimate in Bérczes–Evertse–Győry, not a claim to have
checked Yu's proof.

## 2. Exact rational specialization

For rational prime bases `alpha_i = q_i`, take `d = 1`. At a rational
prime `p` the ramification index is one, the residue-field cardinality is
`p`, and `h(q_i) = log q_i >= log 2`. Therefore define

$$
D_r=(16e)^{2r+2}r^{3/2}\log(2r)\log2.
$$

For `r >= 2`, integer exponents `b_i`, and nonzero
`product q_i^b_i - 1`, the source gives

$$
v_p\negthinspace\left(\prod_{i=1}^r q_i^{b_i}-1\right)
\le D_r\frac{p}{(\log p)^2}
\left(\prod_{i=1}^r\log q_i\right)
\log\max\lbrace3,|b_1|,\ldots,|b_r|\rbrace.
\tag{Y}
$$

The use below has distinct primes, positive exponents, and `p = 2`,
with every `q_i > n >= 4`. In particular all bases are 2-adic units.
No multiplicative-independence hypothesis needs to be added to (Y).

The support dependence is uniform: there is no hidden `r!` or `r^r`
factor in `D_r`. In fact

$$
\log D_r=2r\log(16e)+O(\log r).
$$

This constant is smaller than the constant proposed in the earlier W4.1
note. If that note's rank-only constant is
`C_r = (16e)^(2r+2) r^(5/2) (log(2r))^2`, then

$$
\frac{C_r}{D_r}=\frac{r\log(2r)}{\log2}>1 \quad(r\ge2).
$$

The factor `p/(log p)^2` is separate in both formulas. In particular,
it becomes `2/(log 2)^2` at `p = 2`; omitting it would strengthen the
assertion without justification.

## 3. Direct shifted-factorial consequence

Write `A = n! + 1 = product q_i^f_i`, with distinct prime divisors
`q_i`, `r = omega(A) >= 2`, `n >= 4`, and `a = v_2(n!) = n-s_2(n)`.
Every `q_i > n`. Also `A <= n^n`, so `f_i < n`: the strict inequality
uses `q_i > n`, rather than merely `q_i >= n`. Consequently
`max(3,f_1,...,f_r) <= n` and (Y) gives

$$
a\le \frac{2D_r}{(\log2)^2}
\left(\prod_{i=1}^r\log q_i\right)\log n.
\tag{F}
$$

Keeping the actual exponent maximum in (Y) is sharper than replacing it
by `n`. With `P = max q_i`, (F) in turn gives

$$
\log P\ge
\left(\frac{a(\log2)^2}{2D_r\log n}\right)^{1/r}.
\tag{P}
$$

These deductions concern the complete factorization of `n!+1`, not the
two factors of `n!/4`. They do not need ordinary abc, the announced
effective-abc hypotheses, a smooth-neighbor height estimate, or a square
assumption. If `n!+1=m^2`, the same distinct primes divide `m`.

For a convenient coarse constant, `D_r < exp(13r)` for all `r >= 2`.
Indeed `2r+2 <= 3r`, `log(2r) <= r`, `log 2 < 1`, and
`log r <= r/e < 3r/8`. Hence

$$
\log D_r < 3r\log(16e)+\tfrac52\log r
< (11.4+15/16)r < 13r.
$$

Since `2/(log2)^2 < 5 < exp(r)` for `r >= 2`, and `a >= n/2`
for `n >= 4`, (F) implies the explicit support inequality

$$
r>
\frac{\log n-\log\log n-\log2}{\log\log P+14}.
\tag{S}
$$

In particular, for each fixed real `C > 0`, along indices satisfying
`P <= n^C`,

$$
r>
\frac{\log n-\log\log n-\log2}{\log\log n+\log C+14}
=(1-o(1))\frac{\log n}{\log\log n}.
$$

For actual factorizations `P > n`, the assumption `P <= n^C` is empty
when `C <= 1`. The denominator is positive throughout the nonempty
range. No uniform lower bound tending to infinity for `r` is asserted
without an upper bound for `P`.

## 4. The omitted rank-one case is elementary

If `n!+1=q^f` with one prime divisor, then `q>n`, `f<n`, and `q` is
odd. For odd `f`, the elementary lifting formula gives
`a = v_2(q-1)`, so `q >= 2^a+1`. For even `f`, it gives

$$
a=v_2(q-1)+v_2(q+1)+v_2(f)-1.
$$

One of `v_2(q-1),v_2(q+1)` is exactly one. The other is therefore
`a-v_2(f)`, whence

$$
q\ge2^{a-v_2(f)}-1\ge 2^a/f-1>2^a/n-1.
$$

Thus rank one cannot be silently covered by an estimate whose source
requires `r >= 2`. It has a stronger elementary bound. In the Brocard
specialization `f` is even; these inequalities still allow a prime root
with exponential size.

## 5. Scope and coordination

The new work sharpens and resolves the precise constant audit behind
the existing W4.1 heuristic. The analogous general consecutive-smooth
neighbor theorem is claimed by the separate branch
`research/side-moving-prime-smooth-support`; this note makes no priority
claim on that generalization. Neither (F) nor (S) classifies Brocard
solutions. The remaining unrestricted obstruction is parity-sensitive:
large primes and sufficiently many distinct primes are both compatible
with `n!+1` being a square.

No Lean build, axiom audit, independent proof review, or finite computation
is certified by this source note. Those are separate evidence records.
