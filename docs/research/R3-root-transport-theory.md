# Factorial root transport: complete lifts and finite death certificates

Research branch: `research/R3-factorial-root-transport`.

Scope: exact transport along the **factorial index**, the finite candidate paths
in R3.17, and the algebra needed to certify their death. This note does not claim
a resolution of the Brocard–Ramanujan conjecture or mathematical novelty.

**Main research finding.** A candidate for target \(N=138\), whose minimal
anchor is \(h=80\), survives four subsequent transitions and dies at the
fifth, index 85. Thus a universal extension of the previously observed
four-step bound is false. This does not contradict the recorded finite
observation for targets at most 110.

## 1. Scope and the existing research

The starting point is R3.1–R3.16 in
[`branches/R-unit-shift-models.md`](../../branches/R-unit-shift-models.md).
Those claims already give the least-root criterion, monotonicity, plateau
criterion, anchor equivalence, digit identity, old-prime algebra, new-prime
algebra, Wilson congruence, and the composite divisibility result for indices at
least nine. The results here assemble those ingredients into a complete
canonical-root recurrence, including the exceptional transition to index eight.
They also specify exactly what the finite candidate-path experiment tests.

The separate
[`research/conditional-brocard-synthesis` branch](https://github.com/glorpware/brocard-problem/tree/ca43da34fe7b078b2551b5497f142c7e048567dc)
already contains `branches/R-prime-prefix-roots.md` and reserves R3.19–R3.24
for prime-prefix least-root certificates, abc root inequalities, prefix cutoffs,
and an interval limitation. Those topics are not claimed here as a separate
research discovery. Ordinary abc is the repository's standing hypothesis, but
the transport and finite-certificate results below are **unconditional**.

Evidence labels must be read at the level of the precise statement: a compiled
algebraic lemma does not by itself formalize this entire written classification,
and a checked finite path list does not establish a uniform bound for all
factorial indices.

## 2. Definitions

For an integer index \(n\ge4\), put

\[
 M_n=\frac{n!}{4},\qquad
 \mathcal R_n=\{x\in\mathbb Z:0\le x<M_n,
                          \ M_n\mid x(x+1)\}.
\]

The zero residue is included in \(\mathcal R_n\), because it can have a
nonzero lift at a later prime step. It is excluded from candidate solutions to
\(x(x+1)=M_N>0\). The least **positive** congruence root is a different
object; keeping only that root would lose valid later branches.

For a transition to \(s=n+1\ge5\), write \(M=M_{s-1}\). Every integer
\(y\) in the canonical interval \(0\le y<sM\) has a unique representation

\[
 y=x+tM,\qquad 0\le x<M,\quad 0\le t<s.
\]

If \(y\in\mathcal R_s\), then reduction modulo \(M\) shows that
\(x\in\mathcal R_{s-1}\). For such an \(x\), define the nonnegative
integer \(j=x(x+1)/M\). The exact identity R3.11 gives

\[
 y(y+1)=M\bigl(j+(2x+1)t+Mt^2\bigr).                 \tag{2.1}
\]

Consequently the admissible digits are exactly the roots modulo \(s\) of

\[
 j+(2x+1)t+Mt^2\equiv0\pmod s.                    \tag{2.2}
\]

All residues used below are represented in \(\{0,\ldots,s-1\}\).

## 3. R3.29: complete canonical lift classification

**Theorem.** For every \(s\ge5\) and every
\(x\in\mathcal R_{s-1}\), all canonical lifts to \(\mathcal R_s\) are
given by the following table. Every listed digit produces a root, and no other
digit does.

| Transition index \(s\) | Digits \(t\pmod s\) | Number of lifts |
| --- | --- | --- |
| Prime \(s\ge5\) | \(4x\), \(4(x+1)\) | Exactly two |
| Composite \(s\ne8\) | \(-j(2x+1)\) | Exactly one |
| \(s=8\) | \(-j(2x+5)\) | Exactly one |

### 3.1 Prime step

Let \(s=p\ge5\) be prime. Wilson's theorem gives
\(4M=(p-1)!\equiv-1\pmod p\), so \(M\) is invertible modulo \(p\)
and \(M^{-1}\equiv-4\pmod p\). A lift is a root exactly when

\[
 (x+tM)(x+tM+1)\equiv0\pmod p.
\]

Because \(\mathbb F_p\) is a field, this is equivalent to either
\(x+tM=0\) or \(x+tM=-1\). Solving those two linear equations gives
\(t=4x\) or \(t=4(x+1)\), respectively. Their difference is four,
which is nonzero modulo a prime at least five. Thus the two canonical digits
are distinct.

The reduction from divisibility by \(pM\) to the condition modulo \(p\)
is valid here because \(M\mid y(y+1)\) already follows from
\(x\in\mathcal R_{p-1}\) and \(y\equiv x\pmod M\), while
\(\gcd(p,M)=1\).

### 3.2 Composite steps other than eight

For \(s=6\), \(M=5!/4=30\), so \(s\mid M\). For every composite
\(s\ge9\), the existing factorial-specific theorem R3.16 gives
\(s\mid M\). These are exactly the composite transitions under consideration
other than eight.

Equation (2.2) therefore reduces to

\[
 j+(2x+1)t\equiv0\pmod s.
\]

Moreover,

\[
 (2x+1)^2=1+4x(x+1)=1+4Mj\equiv1\pmod s.
\]

Thus \(2x+1\) is a unit and is its own inverse, even though the modulus
\(s\) is composite. Multiplication by this inverse gives the unique digit
\(t\equiv-j(2x+1)\pmod s\). No primality assumption was used in this
linear step.

### 3.3 The exceptional step eight

Here \(M=7!/4=1260\equiv4\pmod8\), so discarding the quadratic term
in (2.2) would be an error. For every integer \(t\), the product
\(t(t-1)\) is even. Therefore

\[
 4t^2\equiv4t\pmod8,
\]

and (2.2) becomes

\[
 j+(2x+5)t\equiv0\pmod8.
\]

The coefficient \(2x+5\) is odd. Every odd integer has square congruent
to one modulo eight: writing it as \(2u+1\) gives
\((2u+1)^2-1=4u(u+1)\), which is divisible by eight. Hence that
coefficient is its own inverse modulo eight. The unique digit is
\(t\equiv-j(2x+5)\pmod8\), as asserted.

### 3.4 Completeness and absence of duplicate roots

Every canonical root at the new modulus reduces to a canonical root at the old
modulus, and every canonical integer has a unique pair \((x,t)\) in the
displayed ranges. The solved digit equations therefore establish both
surjectivity and injectivity of the enumeration. This proves a complete
recurrence, rather than a test that might discard some residue classes.

### 3.5 Root count and reflection

At index four, \(M_4=6\) and
\(\mathcal R_4=\{0,2,3,5\}\). The theorem doubles the root count at
each subsequent prime and leaves it unchanged at each composite. It follows by
induction that

\[
 |\mathcal R_n|=2^{\pi(n)}\qquad(n\ge4),           \tag{3.1}
\]

where \(\pi(n)\) counts primes at most \(n\). This also follows
independently from the Chinese remainder theorem: each full prime-power factor
of \(M_n\) must divide exactly one of the coprime integers \(x,x+1\),
and all primes at most \(n\) occur in \(M_n\) for \(n\ge4\).

There is a useful additional consistency check. The map
\(x\mapsto M_n-1-x\) preserves the root set, since

\[
 (M_n-1-x)(M_n-x)-x(x+1)=M_n(M_n-1-2x).
\]

It is a fixed-point-free involution: \(M_n\) is even for \(n\ge4\),
whereas a fixed point would require the even number \(2x\) to equal the
odd number \(M_n-1\). There are therefore \(2^{\pi(n)-1}\)
reflection pairs. In particular, zero must be paired with \(M_n-1\), not
removed before a complete root-count comparison.

## 4. R3.25: an exact finite survivor certificate

Fix a target \(N\ge4\). Let

\[
 h=h(N)=\min\{k\ge4:M_k^2\ge M_N\}
\]

be its minimal factorial anchor. It exists and satisfies \(h\le N\).
Define the integer bound

\[
 B_N=\left\lfloor\frac{\sqrt{1+4M_N}-1}{2}\right\rfloor
\]

and the complete initial candidate set

\[
 C_{N,h}=\{x\in\mathcal R_h:1\le x\le B_N\}.
\]

The bound is precisely equivalent to \(0<x\) and
\(x(x+1)\le M_N\). Every candidate satisfies \(x<M_h\): otherwise
\(x(x+1)\ge M_h(M_h+1)>M_h^2\ge M_N\).

For \(h\le s\le N\), put

\[
 A_{h,s}=\frac{s!}{h!},\qquad
 S_{N,s}=\{x\in C_{N,h}:A_{h,s}\mid x(x+1)/M_h\}.
                                                               \tag{4.1}
\]

Thus \(A_{h,h}=1\) and \(S_{N,h}=C_{N,h}\). The cancellation
identity \(M_s=M_h A_{h,s}\) proves that (4.1) is exactly

\[
 S_{N,s}=\{x\in C_{N,h}:M_s\mid x(x+1)\}.       \tag{4.2}
\]

The survivor sets are decreasing. In a successive quotient implementation,
the surviving quotient at index \(s-1\) must be divisible by \(s\)
and is then divided by \(s\). In a separate implementation one may check
the exact divisibility in (4.2) without reusing that recurrence.

**Certificate theorem.** The final survivor set is exactly

\[
 S_{N,N}=\{x\in\mathbb N:x(x+1)=M_N\}.          \tag{4.3}
\]

**Proof.** If a candidate survives, its positive product is a multiple of
\(M_N\) and is at most \(M_N\), so it equals \(M_N\).
Conversely, a solution has \(x>0\), satisfies the candidate bound, is
strictly less than \(M_h\), and is a root modulo every intermediate
factorial modulus. It therefore belongs to every survivor set. This proves
both directions.

Equation (4.3) also certifies the original positive square roots:
\(m=2x+1\), since \(m^2=4x(x+1)+1=N!+1\). No square-root
approximation is used in the divisibility argument; the bound \(B_N\)
can be computed with exact integer square root.

### 4.1 Why lifted digits cannot rescue a dead candidate

At every intermediate index \(s\ge h\), a nonzero lift of a fixed
canonical candidate has size at least \(M_s\ge M_h\). Its consecutive
product is therefore larger than \(M_h^2\), and hence larger than the
target \(M_N\). Every possible target solution is already one of the
fixed integers in \(C_{N,h}\); survival after the anchor is the retention
of the zero digit. It is not permission to select a later nonzero lift.

This observation is the reason that the finite death experiment can be much
cheaper than generating every root up to the target index. It does not change
the requirement that the initial anchor root set be complete.

### 4.2 Exact death time

For a non-solution candidate, define

\[
 d_{N,h}(x)=\min\{s:h<s\le N,\ M_s\nmid x(x+1)\}.
\]

The set is nonempty by (4.3). A solution is recorded separately, without an
artificial finite death time. The statement “dies within four steps” means
exactly \(d_{N,h}(x)-h\le4\) for every non-solution candidate in the
specified finite target range.

There is also a valuation description, useful for an independent audit. For a
positive integer \(z=4x(x+1)\), divisibility by \(M_s\) is equivalent
to divisibility of \(z\) by \(s!\). Thus the first failed index is the
first \(s\) for which at least one prime satisfies
\(v_p(s!)>v_p(z)\). This includes primes absent from \(z\), whose
threshold valuation is zero. Omitting those primes would give an incorrect
death-time calculation.

### 4.3 Direct small-index boundary checks

At \(N=4\), the anchor is \(h=4\) and the only initial candidate is
\(x=2\); it is the solution and there are no transitions. At \(N=5\),
the anchor is again four and the candidates are \(2,3,5\). Their initial
quotients are \(1,2,5\). Only the last is divisible by five, leaving
\(x=5\). At \(N=6\), the anchor is five and the candidates are
\(5,9\), with quotients \(1,3\); both die at transition six. These
cases check the treatment of the empty transition interval, positive roots,
and the small composite step.

## 5. R3.30: a factorial candidate requiring five steps

Consider target \(N=138\) and the following exact integer:

```text
x = 8824195153084505919819572064341221899743825966106073977512708946209619265752502587838332831614894079999999999999999999
```

Exact integer evaluation establishes

\[
 M_{79}^2<M_{138}\le M_{80}^2,
 \qquad 0<x<M_{80},\qquad
 M_{137}<x(x+1)<M_{138}.                            \tag{5.1}
\]

The minimal anchor is therefore 80, and \(x\) is a non-solution
candidate for target 138. Direct factorial divisibility gives

\[
 M_s\mid x(x+1)\quad(80\le s\le84),\qquad
 M_{85}\nmid x(x+1).                              \tag{5.2}
\]

In particular, its death time minus its anchor is \(85-80=5\).
The last failure can be isolated without a large factorial comparison:

\[
 v_5(x(x+1))=19=v_5(84!),\qquad v_5(85!)=20.
\]

Equivalently, the quotient at index 84 has residue

\[
 \frac{x(x+1)}{M_{84}}\equiv34\pmod{85},
\]

so it is divisible by 17 but not by 5. The transition to 85 requires one
additional factor of five and rejects the candidate.

These assertions have a short exact verification procedure: compute the
factorials with integer arithmetic, check the two anchor inequalities, compare
the two products, and perform the six divisions in (5.2). No prime-distribution
estimate, probabilistic independence assumption, or abc hypothesis is involved.
The reproduction script and evidence file on this branch record those checks.

**What this proves.** The proposed unrestricted statement “every non-solution
candidate dies within four steps of its minimal factorial anchor” is false.
The candidate is not a Brocard solution, since its product is strictly smaller
than \(M_{138}\). The finite statement in R3.17 remains a separate claim
about its stated range. The inequality involving \(M_{137}\) shows only
that this particular integer first becomes a size-admissible target candidate
at 138; a claim that 138 is the first failing target for **all** candidates
requires a complete independent search of the preceding targets.

**R3.31: first failing target, computed.** That completeness check was also
carried out on this branch. The two-method
[`root_transport.py`](../../scripts/models/root_transport.py) scan checks every
candidate through target 134 and records a maximum death delay of four.
The exact modular two-sum search in
[`root_transport_counterexample.py`](../../scripts/models/root_transport_counterexample.py)
then checks targets 135–138. An independent
[`root_transport_boundary.py`](../../scripts/models/root_transport_boundary.py)
calculation enumerates all 16,777,216 CRT assignments across the two boundary
moduli \(M_{83}\) and \(M_{84}\), using direct factorization and Gray
order. Both boundary methods obtain the same least positive roots and show no
four-step survivor at targets 135, 136, or 137; target 138 has the displayed
five-step candidate. Together these finite checks establish that **138 is the
first target whose non-solution candidate lifetime exceeds four**, under the
precise minimal-anchor and size-window definitions in Section 4. This is a
computed result, not a Lean verification of the complete search. The records
are [`r3-root-transport-134.json`](../evidence/r3-root-transport-134.json),
[`r3-four-step-boundary.json`](../evidence/r3-four-step-boundary.json), and
[`r3-root-transport-boundary.json`](../evidence/r3-root-transport-boundary.json).

## 6. A limitation of the generic transport algebra

The following supplementary argument explains why one should not have expected
the generic algebra alone to prove a constant bound. The generic anchor,
quotient and divisibility identities R3.1–R3.11 do not
imply a universal bound of four on candidate lifetime. The following
construction gives arbitrarily long non-solution candidate paths for a
divisibility chain with consecutive integer multipliers.

**Theorem.** Fix integers \(h\ge4\) and \(L\ge1\), and set

\[
 P=\prod_{i=1}^{L}(h+i),\quad q=h+L,\quad
 x=2qP-1,\quad M=2x,\quad J=qP,\quad A=(q+1)P.
\]

Then \(0<x<M\), \(0<A\le M\),
\(x(x+1)=MJ<MA\), and this candidate survives all of the first
\(L\) consecutive multipliers \(h+1,\ldots,h+L\). It dies at the
next multiplier \(q+1=h+L+1\). It gives no exact hit at any of these
targets.

**Proof.** Since \(x+1=2qP\) and \(M=2x\), direct multiplication
gives \(x(x+1)=MqP=MJ\). Positivity and \(x<M\) are immediate.
Also

\[
 M-A=(4qP-2)-(q+1)P=(3q-1)P-2\ge0.
\]

Since \(qP<(q+1)P\), the candidate product lies below the final
target. Every prefix of the first \(L\) multipliers divides \(P\)
and hence divides \(J\). After those \(L\) steps the remaining
quotient is \(q\), which is not divisible by \(q+1\). The candidate
therefore dies at exactly the next step. Every earlier prefix is at most
\(P<J\), while the final multiplier product is \(A>J\), so none
of the tested target multiples equals its product.

For a concrete path longer than four, take \(h=4\), \(L=5\). Then

\[
 P=15120,\quad q=9,\quad x=272159,\quad M=544318,
 \quad J=136080,\quad A=151200.
\]

It survives multipliers five through nine and dies at ten.

**Scope of this limitation.** The constructed \(M\) is not \(h!/4\).
This is not a counterexample to the factorial-specific finite observation
R3.17, and it does not satisfy all factorial-specific assumptions in
R3.12–R3.16. Its conclusion is narrower: a proof of a uniform short lifetime
must use additional arithmetic of the initial factorial modulus, rather than
only the generic anchor and quotient identities. The finite experiment is
reported with its actual target range elsewhere on this research branch.

## 7. Consequences and remaining questions

The complete lift classification supplies an enumeration method independent of
CRT assembly. Equality of the two complete root lists, together with the count
\(2^{\pi(n)}\), checks that neither implementation silently drops a
root. The finite certificate then explains why the recorded death lists suffice
to exclude the target indices they cover.

The factor \(2^{\pi(h)}\) is also a computational limitation: a full
canonical root list grows rapidly even though its integers can be manipulated
exactly. Increasing the finite target range therefore requires recording both
the range and the method, rather than presenting a larger experiment as an
asymptotic result.

The explicit factorial witness refutes the constant four, while the generic
construction identifies the limitations of the transport algebra. Neither
argument proves that actual factorial lifetimes are unbounded, nor that a
larger fixed bound exists. A subsequent experiment can investigate five-step
or longer survivors, but any universal conclusion requires a new
factorial-specific argument. The abc least-root and interval arguments on the
separate prime-prefix branch do not automatically answer that finer
finite-lifetime question.
