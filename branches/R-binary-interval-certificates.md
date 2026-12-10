# R3 — Binary vectors in factorial interval lattices

Research branch: `research/r3-binary-interval-certificates`.
Base: `fbbc55d9492c906d889f8704c818c675826cd9e4` (`origin/main`, read
2026-12-10). This investigation is unconditional except where the recurring-family
discussion explicitly invokes ordinary abc. It does not extend the known global
Brocard search range. [Reproduction and handoff](../docs/research/R3-binary-interval-handoff.md)

The existing sufficient conditions are in
[prefix_lattice_certificate.py](../scripts/arithmetic/prefix_lattice_certificate.py)
(leading Gram determinants) and
[prefix_lattice_dual.py](../scripts/arithmetic/prefix_lattice_dual.py)
(inverse-column Euclidean norms). Both certify the original interval
100001–110000. R3.19 and R3.23–24 provide the prefix reduction, interval
construction and common-modulus ceiling. [Previous proofs](R-prime-prefix-roots.md)

### R3.40 Binary dual-support certificates

**Plain statement:** There are two sufficient integer tests for excluding every
positive root of a fixed factorial-prefix congruence through an endpoint height.
They use the binary assignment coordinates. A test may succeed even when the
lattice actually contains a nonzero vector below the previous norm budget.
Checking a supplied basis requires polynomially many matrix and support
operations, with no enumeration of assignment masks. No abc hypothesis is used.

**Proof idea:** Let the interval be the inclusive integer interval $[s,t]$,
$4\le s\le t$. For a cutoff $3\le y\le s$, take every prime through $y$,
and define pairwise coprime blocks
$$
 q_0=2^{v_2(s!)-2},\qquad q_i=p_i^{v_{p_i}(s!)}\quad(p_i>2),
 \qquad M=\prod_{i=0}^{d}q_i.
$$
All blocks exceed one. The common modulus divides every $n!/4$ for
$s\le n\le t$. Set
$$
 H=H_t=\max\{a\ge0:4a(a+1)\le t!\},\qquad Q=H+1.
$$
A solution at any index in the interval would provide $1\le a\le H$
with $M\mid a(a+1)$. Choose $T=2^h$, $h\ge1$, with $TQ\le M$.
The implemented tests retain this condition, including for the signed refinement.

#### Which coordinates are binary?

Since consecutive integers are coprime, each entire prime-power block goes to
one of $a,a+1$. Choose $x\in\{-a,a+1\}$ to be zero modulo the reserved
block $q_0$. The anchor bit is thus fixed to zero, not enumerated. The
other residues are $b_i\in\{0,1\}$, $1\le i\le d$. With
$$
 r_i\equiv\left(\frac{M}{q_i}\right)^{-1}\pmod {q_i},\quad 1\le r_i<q_i,
 \qquad e_i=\frac{M}{q_i}r_i,\quad 0<e_i<M,
$$
CRT gives
$$
 x=\sum_{i=1}^{d}b_i e_i-kM,\qquad k\in\mathbb Z.
$$
Here $-H\le x\le Q$, $x\ne0$, and $|x|<M$. Consequently the
binary vector is nonzero: if all its bits vanished, $x$ would be a
multiple of $M$ of absolute value below $M$. Although the height also
imposes finite bounds on $k$, the lattice treats it as an unrestricted integer.

Round $Te_i/M$ to the nearest integer $w_i$, resolving a tie upward.
In the standard row basis
$$
 A=\begin{pmatrix}I_d&w\\0&T\end{pmatrix},
$$
the row coefficients are $(b_1,\ldots,b_d,-k)$. Only the first $d$
coefficients are binary. The last coefficient supplies the modular multiple.
The resulting **ambient** vector is
$$
 v=(b_1,\ldots,b_d,z),\qquad z=\sum_i b_iw_i-kT.
$$
The coordinate $z$ is the rounded residual; it is neither the bit of the
anchor nor the modular multiple $k$, and it need not be zero or one.
Writing $\epsilon_i=w_i-Te_i/M$, $|\epsilon_i|\le1/2$, gives
$$
 z=Tx/M+\sum_i b_i\epsilon_i,\qquad |z|\le L:=1+\lfloor d/2\rfloor.
$$
Thus $v\ne0$ lies in
$$
 \mathcal L=\{(u,z)\in\mathbb Z^{d+1}:z\equiv\sum_i u_iw_i\pmod T\},
$$
and its old squared-norm budget is $B_0=d+L^2$.

#### Exact inverse and the binary box

Let $B$ be the supplied square row basis. Both verifiers recompute the
blocks, endpoint height and rounded weights, check every row's membership,
and check $|\det B|=T$. Since $\mathcal L$ has index $T$, these
conditions prove that the rows span the full lattice. They compute the integer
matrix $C=TB^{-1}$ and explicitly verify $BC=TI$.

In the reduced basis the coefficients $\alpha=vB^{-1}$ are unrestricted
integers, not bits. For column $c^{(j)}$ of $C$,
$v\cdot c^{(j)}=T\alpha_j$. Define
$$
 \ell_j=\sum_{i=1}^{d}\min(0,c_i^{(j)})-L|c_z^{(j)}|,
 \qquad
 u_j=\sum_{i=1}^{d}\max(0,c_i^{(j)})+L|c_z^{(j)}|.
$$
The exact support bounds over the binary box imply
$\ell_j\le v\cdot c^{(j)}\le u_j$. If every column satisfies
$$
 -T<\ell_j\quad\hbox{and}\quad u_j<T, \tag{box}
$$
every multiple $T\alpha_j$ is zero. Therefore $\alpha=0$ and
$v=0$, contradicting the nonzero assignment. The strict inequalities
matter: a boundary value $T$ can represent a valid assignment.

#### Keeping the signed rounding error

The error term can be kept exactly instead of treating $z$ as independent
of the bits. Put
$$
 \rho_i=Mw_i-Te_i,\qquad
 A_i^{(j)}=Mc_i^{(j)}+c_z^{(j)}\rho_i.
$$
The candidate identity implies
$$
 MT\alpha_j=M(v\cdot c^{(j)})
       =\sum_i b_i A_i^{(j)}+T c_z^{(j)}x.
$$
Define the integer endpoints
$$
 \ell_j^*=\sum_i\min(0,A_i^{(j)})
       +T\min(-Hc_z^{(j)},Qc_z^{(j)}),
$$
$$
 u_j^*=\sum_i\max(0,A_i^{(j)})
       +T\max(-Hc_z^{(j)},Qc_z^{(j)}).
$$
If all these intervals lie strictly inside $(-MT,MT)$, the same
integer-multiple argument forces $\alpha=0$. This is the `signed` test.
It uses the asymmetric range $[-H,H+1]$, the exact signed errors and
the binary coefficients together. It is a different sufficient relaxation;
the implementation accepts when either complete test passes. It does not
assume one relaxation dominates the other in every instance.

The primary verifier uses triangular fraction-free elimination and exact
back-substitution. The independent verifier imports no project code and uses
full fraction-free Gauss–Jordan elimination, factorial-factor counting and a
separate height calculation. Both check the exact matrix product after
inversion. [Primary](../scripts/arithmetic/prefix_binary_certificate.py) ·
[Independent](../scripts/arithmetic/prefix_binary_independent.py)

### R3.41 Finite separation, exact endpoint and recurring sample

**Plain statement:** For the same fixed prefix $M(50,17)$, the coarse
binary certificate excludes all positive roots through $H_{64}$, while
the signed refinement reaches $H_{66}$. The old all-vector criterion
cannot succeed for either displayed lattice. Endpoint 67 has an admissible
prefix assignment and is correctly retained. Twelve initial members of the
recurrence in R3.42 independently certify every index 50–167. These are finite,
unconditional computations, not a proof for all indices.

**Proof idea:** The seven blocks at $s=50,y=17$ are
$$
 2^{45},\ 3^{22},\ 5^{12},\ 7^8,\ 11^4,\ 13^3,\ 17^2,
$$
and
$$
 M=14445760861383445812510880256369885184000000000000.
$$
Both examples use the **largest admissible power-of-two scale** for their
endpoint. This prevents a comparison based on deliberately lowering the scale.

| Interval | Scale | Old budget | Existing Gram bound | Existing dual bound | Binary box | Signed support |
|---|---:|---:|---:|---:|---|---|
| 50–64 | $2^{16}$ | 22 | 11 | 7 | passes | passes |
| 50–66 | $2^{10}$ | 22 | 6 | 3 | inconclusive | passes |
| 50–67 | $2^7$ | 22 | not used | not used | inconclusive | inconclusive, as required |

For 50–64 the supplied lattice contains
$$
 (0,0,-1,0,-1,3,0),\qquad \|v\|^2=11\le22.
$$
Neither its first six coordinates nor their negatives are binary. Its existence
rules out *any* sound assertion that this same lattice has no nonzero vector
under the old budget; this is not just poor basis reduction. In contrast,
the maximum absolute binary support endpoint is $51920<65536$, with
margin 13616. The exact support intervals, column by column, are

| Column | Lower | Upper |
|---:|---:|---:|
| 1 | -51920 | 41626 |
| 2 | -48476 | 40701 |
| 3 | -20992 | 26560 |
| 4 | -29296 | 11532 |
| 5 | -46374 | 45053 |
| 6 | -16322 | 20040 |
| 7 | -39932 | 19288 |

For 50–66, the coarse maximum is $1527>1024$, but the signed test has
maximum absolute endpoint divided by $MT$ at most 0.877075405, rounded
**upward** for display. Acceptance uses exact integers, not this decimal.
The lattice has the nonbinary vector $(-1,-1,0,1,-1,1,-1)$ of squared
norm 6. [50–64 basis](../docs/data/r3-binary-basis-50-64.json) ·
[50–66 basis](../docs/data/r3-binary-basis-50-66.json)

As a third method, a small independent oracle enumerates the 128 unitary splits
$uv=M$, solving $a=u(-u^{-1}\bmod v)$. It gives
$$
 r(50,17)=26998508723024620549155412250921724081787109375,
$$
where
$$
 H_{66}=11665600489017304161938028916324408108761691267<r(50,17)
$$
and
$$
 H_{67}=95487055298334398485004336214694277290057122102>r(50,17).
$$
Thus 66 is the exact largest endpoint this fixed prefix can exclude. At 67
the valid candidate has $x=r+1$, bits $(0,1,1,1,1,1)$, $k=2$,
and $z=1$ at scale $T=128$. This is a prefix-congruence root, not a
claimed solution of $67!+1=m^2$.
[Surviving input](../docs/data/r3-binary-basis-50-67.json)

The controls also retain the genuine assignments $(n,a)=(4,2),(5,5),(7,35)$.
Eight damaged inputs test residual membership, covolume, singularity, boolean
headers, boolean coordinates, row size, endpoint height and scale. Both new
verifiers reject them. An inconclusive generation attempt preserves an existing
destination file. The original 100001–110000 certificate is a positive control,
rechecked by both old verifiers and both new binary-box verifiers.
[Control program](../scripts/arithmetic/check_binary_prefix_controls.py) ·
[Recorded output and timings](../docs/data/r3-binary-validation.json)

The 128-split oracle and similar small family checks are **validation only**.
Neither new verifier visits an assignment mask. Changing the cutoff or scale
can let the old method succeed in another lattice; this comparison concerns
the same specified parameters.

### R3.42 An explicit recurring family and its unresolved uniform bound

**Plain statement:** For seed $s_0\ge50$, define
$$
 x_0=s_0,\qquad x_{j+1}=\lceil11x_j/10\rceil,\qquad
 I_j=[x_j,x_{j+1}-1].
$$
Let $p_j$ be the first prime $p$ with $p^5\ge x_j^3$, use cutoff
$y_j=\min(x_j,p_j)$, and use the largest power of two satisfying
$T_j(H_{x_{j+1}-1}+1)\le M(x_j,y_j)$, when it is at least two.
The uniform research target is to construct full bases meeting either R3.40
support condition for this family, with an explicit range or onset. This
target remains unproved. Seed 100001 is the intended large-index continuation;
seed 50 supplies the following finite experiment.
For seed 100001 the first target interval is 100001–110001; the existing
100001–110000 positive control alone does not certify that full family member.

**Proof idea:** The definition gives adjacent intervals with no gaps or overlap.
The cutoff satisfies $y_j\ge x_j^{3/5}$, and $3/5>(11/10)/2=11/20$.
Also $x_{j+1}-1\le\lfloor11x_j/10\rfloor$. Consequently, under ordinary
abc, prefix monotonicity and R3.24 imply eventual **exact prefix-root
exclusion** for the family. This does not imply the success of this particular
dual-support sufficient condition, an effective onset, or a suitable basis.
The determinant fixes volume and does not control every column's support width.
No assertion about an infinite family is inferred from the table.

| $j$ | Interval | Cutoff | Scale bits |
|---:|---:|---:|---:|
| 0 | 50–54 | 11 | 26 |
| 1 | 55–60 | 13 | 38 |
| 2 | 61–67 | 13 | 32 |
| 3 | 68–74 | 13 | 37 |
| 4 | 75–82 | 17 | 49 |
| 5 | 83–91 | 17 | 49 |
| 6 | 92–101 | 17 | 53 |
| 7 | 102–112 | 17 | 54 |
| 8 | 113–124 | 19 | 70 |
| 9 | 125–137 | 19 | 75 |
| 10 | 138–151 | 23 | 107 |
| 11 | 152–167 | 23 | 99 |

All twelve pass both new implementations and the independent small-root oracle.
They also pass the older bounds; they test recurrence and reproducibility, not
the necessity of the binary improvement at every step. Their 118-index union
is 50–167. [Committed family matrices](../docs/data/r3-binary-family/)

For a supplied $k\times k$ basis, exact inversion and inverse multiplication
use $O(k^3)$ arithmetic operations; support checks use $O(k^2)$.
Integer sizes and factorial construction costs are additional and grow with
the endpoints. This is not a polynomial bound in the binary encoding length
of the index. The simple exact-rational LLL generator recomputes
Gram–Schmidt after every row operation and is intended for small demonstrations.
It gives reproducible certificates without an optional package, but offers
no practical large-dimension performance guarantee. A uniform support-width
theorem and efficient discovery are the remaining bottlenecks. No recursive
split over all bit assignments is hidden in the proposed certificate.

### R3.43 A draft Lean arithmetic component

**Plain statement:** If $b_i\in\{0,1\}$, $|z|\le L$, $T>0$,
and $T$ divides $P=\sum b_ic_i+zt$, then support bounds placing
$P$ strictly in $(-T,T)$ force $P=0$.

**Proof idea:** Bound each binary contribution between $\min(0,c_i)$
and $\max(0,c_i)$, bound $|zt|$ by $L|t|$, and use that no
nonzero integer multiple of $T$ lies strictly between $-T,T$.

**Lean:** `Brocard.binaryIntervalMultiple_eq_zero` in
[`Brocard/Arithmetic/BinaryIntervalCertificate.lean`](../lean/Brocard/Arithmetic/BinaryIntervalCertificate.lean).
This is an **unbuilt draft**, not a formalized interval certificate. The source
contains no proof placeholder or new axiom. The pinned Lean 4.24.0 toolchain,
Mathlib build and axiom-audit environment are unavailable here. The draft
formalizes only the scalar arithmetic component if it compiles; it does not
encode the CRT reduction, endpoint height, basis coverage or concrete inputs.

## Deep continuation

[R3.44–R3.50](R-binary-interval-depth.md) develops scale-free signed forms, matrix-free multiplier certificates, rank-deficient ray exclusion, and ordinary-abc conditional uniform mass-weighted shortest-vector separation. The new one-multiplier finite certificate extends the internally verified original interval to 110064. The asymptotic result is ineffective and the written proofs await separate hostile review.
