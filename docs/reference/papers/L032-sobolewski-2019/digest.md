L032 | pp 1-14 of 14 | done

# On the last nonzero digits of n! in a given base

## Results
[p. 2] Throughout, b >= 2, k >= 1 an integer, b = p_1^l_1 * ... * p_r^l_r with distinct primes p_i and positive integers l_i. If r >= 2, order them by

(1) l_1(p_1-1) >= l_2(p_2-1) >= ... >= l_r(p_r-1).

(2) p_1 = max{p_i : l_i(p_i-1) = l_1(p_1-1)}.

**Theorem 1.** If either b = p_1^l_1 or l_1(p_1-1) > l_2(p_2-1), then {ℓ_(b,k)(n!)}_(n>=0) is p_1-automatic. If l_1(p_1-1) = l_2(p_2-1), then it is not m-automatic for any m; however, it coincides with a p_1-automatic sequence on a set of asymptotic density 1.

[p. 3] **Theorem 2.** Let a in {1,...,b^k-1} with b not dividing a. Then f_(b,k)(a) = p_1^(ν_(p_1)(a)-kl_1+1)/((p_1-1)l_1) if (b/p_1^l_1)^k | a, and 0 otherwise. Moreover, for any integers c >= 1 and d >= 0, a appears in {ℓ_(b,k)((cn+d)!)}_(n>=0) with the same asymptotic frequency f_(b,k)(a), regardless of c,d.

**Corollary 1.** Assume l_1 = 1 and let a in {1,...,b^k-1} with b not dividing a. Then f_(b,k)(a) = 1/((p_1-1)p_1^(k-1)) if (b/p_1)^k | a, and 0 otherwise.

## Notation
[p. 1] Asymptotic density of A subset of N: lim_(n->inf) |A ∩ {1,...,n}|/n, if it exists.

[p. 2] For positive integer m, ν_c(m) = largest integer l with c^l | m (c not necessarily prime); m mod c in {0,...,c-1}. ℓ_(b,k)(m) is the integer represented by the k last nonzero digits of m in base b (pad on the left with zeros), i.e.

(2.a) ℓ_(b,k)(m) = (m/b^ν_b(m)) mod b^k; 1 <= ℓ_(b,k)(m) <= b^k-1 and b does not divide ℓ_(b,k)(m).

ℓ_b(m) = ℓ_(b,1)(m). f_(b,k)(a) = density of {n >= 0 : ℓ_(b,k)(n!) = a} if it exists.

[p. 4] For finite alphabets Σ, Δ, Σ* and Δ* are finite words including empty word ε. Morphism φ: Σ* -> Δ* satisfies φ(xy)=φ(x)φ(y) for all x,y in Σ*, hence determined by letters. It is l-uniform (integer l >= 1) if |φ(x)|=l for all letters x; 1-uniform = coding. For Σ=Δ, φ^i is iteration (φ^0 identity); φ prolongable on x if φ(x)=xy with φ^i(y) != ε for all i >= 0. Then φ^ω(x)=xyφ(y)φ^2(y)..., limit in prefix sense of φ^i(x), is the unique fixed point starting at x (extend φ to infinite words). Morphic sequence α = τ(φ^ω(x)) for prolongable φ and coding τ: Σ -> Δ; l-automatic if φ can be chosen l-uniform.

[p. 5] Fixed-point criterion for l-uniform φ: for all n >= 0,

(2.b) φ(β(n)) = β(ln) β(ln+1) ... β((l+1)n-1).

[note: the last index is printed as (l+1)n-1; it is inconsistent with length l, already at n=0. Retained as printed.]

φ primitive if some integer i >= 1 has every y in Σ occurring in φ^i(x) for every x in Σ. Write Σ={a_1,...,a_d}, |w|_(a_i) = count of a_i in w. Incidence matrix M=[m_(i,j)]_(1<=i,j<=d), m_(i,j)=|φ(a_j)|_(a_i). For all w in Σ*, integers n >= 1,

(2.c) (|φ^n(w)|_(a_i))_(i=1..d) = M^n (|w|_(a_i))_(i=1..d) (column vectors).

A nonnegative square matrix is primitive if some positive integer power has all entries positive; φ primitive iff M primitive. By [1, Thm. 8.4.7], for primitive φ the frequencies in φ^ω(x) exist, are nonzero and form the positive normalized eigenvector for the Perron–Frobenius eigenvalue of M, in alphabet order. If M/C is row-stochastic for C>0, that eigenvalue is C and frequencies are all 1/d. Coding frequencies obtained by summing over preimages. Automatic sequences need not have frequencies [1, Ex. 8.1.2].

q_i=p_i^l_i (i=1,...,r). q=b/q_1; t inverse of q mod q_1^k; s order of q mod q_1^k where used with base b. These letters are locally reused in Lemmas 2, 6, 7.

[p. 6] s_p(n) = base-p digit sum. For prime p, n >= 0,

(9.a) ν_p(n!)=(n-s_p(n))/(p-1) (Legendre); ν_(p^l)(n!)=floor(ν_p(n!)/l).

[p. 7] For prime p, positive integers k,u, and positive integer v divisible by lcm(p^(k-1),u,2), additionally 4 | v if p=2,k=2, define

(10.a) α_(p,k,u,v)(n)=(ℓ_(p,k)(n!), ν_p(n!) mod u, n mod v), n >= 0.

For fixed integer c >= 2, n_c! = 1 if n=0; prod_(1<=m<=n, gcd(c,m)=1) m if n>0 (Gauss factorial).

[p. 8] Λ_(p,k,u,v) = (Z/p^k Z)^× × (Z/u Z)^+ × {0,...,v-1}; first two coordinates form a group (multiplication, addition). In proofs using fixed p,k,u,v write Λ, α, ψ for the corresponding alphabet, sequence and morphism (defined below).

## Proofs
[p. 3] **Corollary 1.** Immediate from Theorem 2: when l_1=1 and q^k | a but b does not divide a, ν_(p_1)(a)=0.

[p. 3] **Example 1.** b=720=5*3^2*2^4, k=1, p_1=5,p_2=3,p_3=2, l_1=1,l_2=2,l_3=4. All three l_i(p_i-1) are equal. By Theorem 2 the sequence ℓ_720(n!) is not automatic but agrees with a 5-automatic sequence β on a set of density 1. [note: the cited nonautomaticity result is Theorem 1, not Theorem 2.]
- β(0)=576; by computation analogous to Proposition 4, for all n >= 0, j=0,1,2,3,4,

(3) β(5n+j)=β(n)*j! mod 720.

- Alphabet Σ={144,288,432,576}; 5-uniform morphism φ(x)=x_0 x_1 x_2 x_3 x_4 with x_j=x*j! mod 720, explicitly:
  - φ(144)=144 144 288 144 576; φ(288)=288 288 576 288 432.
  - φ(432)=432 432 144 432 288; φ(576)=576 576 432 576 144.
- [p. 4] Exactly 4 fixed points; β=φ^ω(576) by (3), a pure morphic sequence.
- f_720(a)=0 for a not in Σ <= density-1 agreement.
- Incidence matrix in ascending alphabet order:

  $M=\begin{bmatrix}3&0&1&1\cr1&3&1&0\cr0&1&3&1\cr1&1&0&3\end{bmatrix}$.

- M^2 has all entries positive; M/5 row-stochastic => φ primitive, f_720(a)=1/4 for a in Σ <= §3 frequency rule.

[p. 5] **Lemma 1.** Let b have at least two distinct prime factors and m >= 1 an integer. Assume

(4) ν_(q_1)(m)+k <= ν_(q_i)(m) for all i=2,...,r.

[p. 6] Then

(5) ℓ_(b,k)(m) = ℓ_(q_1,k)(m) q^k t^(k+ν_(q_1)(m)) mod b^k,

where q=b/q_1, t the multiplicative inverse of q modulo q_1^k.

- Write m with l >= 0 an integer:

(6) m=b^ν_b(m)(b^k l+ℓ_(b,k)(m)).

- 0 <= ν_(q_1)(b^k l+ℓ_(b,k)(m)) <= ν_(q_i)(b^k l+ℓ_(b,k)(m))-k, each i=2,...,r <= (4), (6).
- ν_(q_i)(ℓ_(b,k)(m)) >= k =>

(7) ℓ_(b,k)(m) ≡ 0 (mod q^k).

- Write with j >= 0 an integer:

(8) m=q_1^ν_(q_1)(m)(q_1^k j+ℓ_(q_1,k)(m)).

- ν_b(m)=ν_(q_1)(m) <= (4).
- q^ν_(q_1)(m) ℓ_(b,k)(m) ≡ ℓ_(q_1,k)(m) (mod q_1^k) <= (6),(8).
- Equivalently

(9) ℓ_(b,k)(m) ≡ t^ν_(q_1)(m) ℓ_(q_1,k)(m) (mod q_1^k).

- (5) <= Chinese remainder theorem on (7),(9).

[p. 6] **Lemma 2.** If b has at least two distinct prime factors, then S_(b,k)={n >= 0 : ν_(q_i)(n!) >= ν_(q_1)(n!)+k for i=2,...,r} has asymptotic density 1. If furthermore l_1(p_1-1)>l_2(p_2-1), then S_(b,k) contains all but finitely many nonnegative integers.

- Strict case l_1(p_1-1)>l_2(p_2-1): fix any 2 <= i <= r. lim_(n->inf) ν_(q_i)(n!)/ν_(q_1)(n!) = l_1(p_1-1)/(l_i(p_i-1)) > 1 <= (9.a). Hence all sufficiently large n in S_(b,k).
- [p. 7] Tie case l_1(p_1-1)=l_i(p_i-1) for i=2,...,s: by [6, Lemma 3] some δ_i>0 has s_(p_i)(n) <= s_(p_1)(n)-δ_i log n on a set of density 1 (using (2)).
- For such n, ν_(q_i)(n!)=floor((n-s_(p_i)(n))/(l_i(p_i-1))) >= floor((n-s_(p_1)(n)+δ_i log n)/(l_1(p_1-1))) >= ν_(q_1)(n!)+floor(δ_i log n/(l_1(p_1-1))).
- For sufficiently large n these differences are >=k; indices with strict inequality use the first case; finite intersection of density-1 sets gives result.

[p. 7] Prime-power case: put S_(b,k)=N; then (5) with m=n! holds for all b>=2 and n in S_(b,k). Further,
- ℓ_(q_1,k)(m)=ℓ_(p_1,l_1k)(m) p_1^(ν_(p_1)(m) mod l_1) mod q_1^k.
- Write s for order of q mod q_1^k, so t^ν_(q_1)(m) depends only on ν_(q_1)(m) mod s.
- For n in S_(b,k),

(10) ℓ_(b,k)(n!) = ℓ_(p_1,l_1k)(n!) p_1^(ν_(p_1)(n!) mod l_1) q^k t^(k+(floor(ν_(p_1)(n!)/l_1) mod s)) mod b^k.

- Thus (10) is a coding of α_(p,k',u,v) for p=p_1,k'=l_1k,u=l_1s, with third coordinate used only in recurrences.

[p. 8] **Lemma 3.** (p^k)_p! ≡ 1 (mod p^k) if p=2 and k!=2; ≡ -1 (mod p^k) otherwise.
- Product of all elements of a finite abelian group equals product of the elements of order two => result for (Z/p^k Z)^×.

**Lemma 4.** For all n >= 0 and i=0,...,p-1,

(11) ℓ_(p,k)((pn+i)!)=ℓ_(p,k)(n!) (pn+i)_p! mod p^k.

- n=i=0 immediate.
- Induct on n for i=0 (all congruences mod p^k):
  ℓ_(p,k)((p(n+1))!) ≡ ℓ_(p,k)((pn)!) ℓ_(p,k)(pn+p) prod_(i=1..p-1) ℓ_(p,k)(pn+i)
  ≡ ℓ_(p,k)(n!) (pn)_p! ℓ_(p,k)(n+1) prod_(i=1..p-1)(pn+i)
  ≡ ℓ_(p,k)((n+1)!) (p(n+1))_p!.
- i>0 follows since pn+1,...,pn+p-1 are not divisible by p.

[p. 8] Define p-uniform morphism ψ_(p,k,u,v): Λ* -> Λ*, ψ(x,y,z)=(x_0,y_0,z_0)...(x_(p-1),y_(p-1),z_(p-1)), where for i=0,...,p-1:

(11.a) x_i=x (pz+i)_p! mod p^k; y_i=(y+z) mod u; z_i=(pz+i) mod v.

**Proposition 1.** {α_(p,k,u,v)(n)}_(n>=0) is the fixed point of ψ_(p,k,u,v) starting with (1,0,0).

- [p. 9] Take any n>=0, (x,y,z)=α_(p,k,u,v)(n), n=mv+z with integer m>=0; fix any 0<=i<=p-1.
- ℓ_(p,k)((pn+i)!) ≡ ℓ_(p,k)(n!) (pn+i)_p! ≡ x (pvm+pz+i)_p! ≡ x ((p^k)_p!)^(mv/p^(k-1)) (pz+i)_p! ≡ x_i (mod p^k) <= Lemmas 3,4, divisibility of v. For p=2,k=2 use 4 | v because 4_4! ≡ -1 (mod 4).
- ν_p((pn+i)!)=ν_p((pn)!)=(pn-s_p(pn))/(p-1)=ν_p(n!)+n; hence ≡ y_i (mod u).
- pn+i ≡ pz+i ≡ z_i (mod v); α(0)=(1,0,0) => fixed point.

(11.b) Translation property: if (x',y',z') occurs at position i in ψ^m(x,y,z), integer m>=1, then (x'x'',y'+y'',z') occurs at position i in ψ^m(xx'',y+y'',z), for group elements (x'',y'').

[p. 9] **Lemma 5.** For any (x,y,z),(x',y',z') in Λ, define (x,y,z) R (x',y',z') iff for some integer m>=0, (x',y',z') appears in ψ^m(x,y,z). Then R is an equivalence relation on Λ.
- R transitive by iteration, reflexive by m=0.
- If (x,y,z)R(x',y',z'), third coordinates of ψ^m(x',y',z') are p^m consecutive integers mod v for each integer m>=0 => (x',y',z')R(xx'',y+y'',z) for some group element (x'',y'') (choose m large enough).
- If (x'',y'')=(1,0), symmetry follows; otherwise transitivity yields (x,y,z)R(xx'',y+y'',z).
- (xx'',y+y'',z)R(x(x'')^n,y+ny'',z) for all n>=2 <= (11.b), induction, transitivity.
- Choose n the order of (x'',y'') in the group; symmetry follows. Thus the automaton is a disjoint union of strongly connected components.

[p. 10] **Lemma 6.** For any integers n,m>=0 not divisible by p, and integers s>=0, t>=k+floor(log_p m),

(12) ℓ_(p,k)((p^(s+t)n-p^s m)!) ℓ_(p,k)((p^s m)!) n ≡ (-1)^(pm-1) ℓ_(p,k)((p^(s+t)n)!) m (mod p^k).

- Factor factorial quotient, strip p-powers:

(13) ℓ_(p,k)((p^(s+t)n)!) ≡ ℓ_(p,k)((p^(s+t)n-p^s m)!) n prod_(j=1..p^s m-1) ℓ_(p,k)(np^(s+t)-j) (mod p^k).

- ℓ_(p,k)(np^(s+t)-j) ≡ -ℓ_(p,k)(j) (mod p^k) for j=1,...,p^s m-1 <= t>=k+floor(log_p m).
- Multiply (13) by m, use ℓ_(p,k)(p^s m)=m mod p^k => (12).

[p. 10] **Lemma 7.** Each symbol (x,y,z) in Λ_(p,k,u,v) appears in ψ_(p,k,u,v)^ω(1,0,0).

- H={(x,y) in (Z/p^k Z)^× × (Z/u Z)^+ : (x,y,0) occurs in ψ^ω(1,0,0)} = {(ℓ_(p,k)((vn)!),ν_p((vn)!) mod u): n>=0} <= Proposition 1.
- (1,0) in H. If (x,y),(x',y') in H then (1,0,0)R(x,y,0), (1,0,0)R(x',y',0). Reasoning as Lemma 5 yields (x,y,0)R(x^(-1),-y,0); hence (1,0,0)R(x^(-1),-y,0).
- (x',y',0)R(x'x^(-1),y'-y,0) <= (11.b). Therefore (x'x^(-1),y'-y) in H => H subgroup.
- Let H_1 be the first-coordinate projection, subgroup of (Z/p^k Z)^×. In (12) choose s=ν_p(v), m=v/p^s, t>=k+floor(log_p m), n in {xm : x in (Z/p^k Z)^×}. Since pm even,

(14) -ℓ_(p,k)((p^t x v-v)!) ℓ_(p,k)(v!) x ≡ ℓ_(p,k)((p^t x v)!) (mod p^k).

- All three factorial digits in (14) belong to H_1 by definition; so p^k-x in H_1. Hence H_1=(Z/p^k Z)^×.
- Fix x=1 in (14). ℓ_(p,k)((p^t v)!) ≡ ℓ_(p,k)(v!) prod_(i=1..t)(p^i v)_p! ≡ ℓ_(p,k)(v!) (mod p^k) <= Lemmas 3,4 and lcm(p^(k-1),2) | v.
- Thus ℓ_(p,k)((v(p^t-1))!) ≡ -1 (mod p^k) for every integer t>=k+floor(log_p m) <= (14).
- [p. 11] ν_p((v(p^(t+1)-1))!)-ν_p((v(p^t-1))!) = (p^t v(p-1)-s_p(m(p^(t+1)-1))+s_p(m(p^t-1)))/(p-1) = p^t v-1 <= (9.a): for t>=1+floor(log_p m), the base-p expansion of mp^(t+1)-m has exactly one more digit p-1 than that of mp^t-m, other digits unchanged.
- Put y=ν_p((v(p^t-1))!). Since u|v, (p^k-1,y),(p^k-1,y-1) in H; subgroup => (1,1) in H.
- H=(Z/p^k Z)^× × (Z/u Z)^+ <= surjectivity of first projection and (1,1) in H.
- Any (x,y,z) in Λ is reachable from some (x',y',0) with (x',y') in group <= (11.a). Those states occur by H being whole group => result.

[p. 11] **Proposition 2.** ψ_(p,k,u,v) is primitive.
- (1,0,0)R(x,y,z) for every (x,y,z) in Λ <= Lemma 7; all states related <= Lemma 5.
- Incidence M=[m_(i,j)]_(1<=i,j<=d) irreducible: for every i,j some positive integer n with m^(n)_(i,j)>0, where M^n=[m^(n)_(i,j)].
- Nonzero diagonal entry for (1,0,0) <= (11.a). Irreducible nonnegative M with nonzero diagonal entry is primitive => ψ primitive.

[p. 11] **Proposition 3.** Each element (x,y,z) in Λ_(p,k,u,v) appears in {α_(p,k,u,v)(n)}_(n>=0) with frequency 1/(p^(k-1)(p-1)uv). Equivalently, for any integers c>=1 and 0<=d<=c-1, each (x,y) in (Z/p^k Z)^× × (Z/u Z)^+ appears in {(ℓ_(p,k)((cn+d)!),ν_p((cn+d)!) mod u)}_(n>=0) with frequency 1/(p^(k-1)(p-1)u).
- By §3 and Proposition 2, suffice M/p row-stochastic, i.e. every fixed (x',y',z') occurs exactly p times in all words ψ(x,y,z), (x,y,z) in Λ.
- For any (x'',y'') in group, occurrences of (x',y',z') in ψ(x,y,z) match occurrences of (x'x'',y'+y'',z') in ψ(xx'',y+y'',z) <= (11.b). Total independent of x',y' for fixed z'.
- [p. 12] (x',y',z') occurs at position i in ψ(x,y,z) for some (x,y,z) in Λ iff

(15) pz+i ≡ z' (mod v).

- Exactly p solutions (z,i) in {0,...,v-1} × {0,...,p-1}, regardless of z'; for each the first two coordinates determine x,y uniquely by (11.a).
- Thus M/p row-stochastic => uniform frequencies via §3, |Λ|=p^(k-1)(p-1)uv. Progression version by choosing v divisible by c in addition to the required divisibilities and restricting third coordinate.
- Informally, coordinates of α(n) for random n>=0 behave as independent uniform random variables.

[p. 12] Construction for Theorems 1,2. With (1),(2), q_1=p_1^l_1, q=b/q_1, t inverse and s order of q mod q_1^k, set p=p_1, k'=l_1k, u=l_1s, and
- v=lcm(p_1^(kl_1-1),2,u) if b^k!=4; v=4 if b=2,k=2 or b=4,k=1.
- Σ_(b,k)=Λ_(p_1,l_1k,u,v), φ_(b,k)=ψ_(p_1,l_1k,u,v).
- Δ_(b,k)={1<=a<=b^k : b does not divide a}.
- Coding τ_(b,k): Σ*_(b,k) -> Δ*_(b,k):

(15.a) τ_(b,k)(x,y,z)=x p_1^(y mod l_1) q^k t^(k+(floor(y/l_1) mod s)) mod b^k.

- {β_(b,k)(n)}_(n>=0)=τ_(b,k)(φ_(b,k)(1,0,0)). [note: source omits the ω superscript on φ here, although the sequence is infinite and Proposition 1 is about the fixed point.]
- β values in Δ̃_(b,k)={a in Δ_(b,k): q^k|a}.
- β_(b,k)(n)=ℓ_(b,k)(n!) for n in S_(b,k) <= (10), Proposition 1.

[p. 12] **Proof of Theorem 1.**
- β p_1-automatic <= Proposition 1, (15.a).
- Prime power: S_(b,k)=N => result.
- If r>=2 and l_1(p_1-1)>l_2(p_2-1), β and ℓ_(b,k)(n!) agree except finitely many terms <= Lemma 2; finite changes preserve l-automaticity.
- If l_1(p_1-1)=l_2(p_2-1), agreement on density 1 <= Lemma 2; ℓ_b(n!) is a coding of ℓ_(b,k)(n!), so automaticity would contradict Lipka [8] for k=1 (nonautomatic for any m).
- [p. 13] To represent ℓ_(b,k)(n!) in automatic case as coding of fixed point of uniform morphism, add finitely many letters to Σ_(b,k) for exceptional terms, modify φ_(b,k),τ_(b,k) accordingly. [note: the paper supplies no explicit exceptional-letter construction.]

[p. 13] **Proof of Theorem 2.**
- ℓ_(b,k)(n!) and β_(b,k)(n) have same frequencies <= density-1 agreement, also on any fixed arithmetic progression (exceptional set of density 0).
- a not in Δ̃_(b,k) => frequency 0.
- τ does not depend on z; define Σ'_(b,k) as first two components of Σ_(b,k) and τ'_(b,k)(x,y)=τ_(b,k)(x,y,z), a coding into Δ_(b,k).
- For q^k|a, τ'_(b,k)(x,y)=a equivalent to

(15.b) y ≡ ν_(p_1)(a) (mod l_1); x t^floor(y/l_1) p_1^ν_(p_1)(a) ≡ a (mod q_1^k).

- Exactly s p_1^ν_(p_1)(a) solutions (x,y) in Σ'_(b,k) (s choices of y, p_1^ν_(p_1)(a) lifts of x for each).
- |Σ'_(b,k)|=p_1^(l_1k-1)(p_1-1)l_1s.
- Thus frequency f_(b,k)(a)=p_1^(ν_(p_1)(a)-kl_1+1)/((p_1-1)l_1), both in β and {β(cn+d)}_(n>=0) <= Proposition 3 (reduce d modulo c by finite shift) => same for factorial digits.

[p. 13] Smaller alphabet construction. Define Σ̃_(b,k)=Δ̃_(b,k) × {0,...,v-1}; p_1-uniform morphism φ̃_(b,k): Σ̃*_(b,k) -> Σ̃*_(b,k) by φ̃_(b,k)(x,z)=(x_0,z_0)...(x_(p-1),z_(p-1)). For j=0,...,p_1-1,

(15.c) x_j=x p_1^(z mod l_1) t^((floor(z/l_1)+ε(x,z)) mod s) (p_1 z+j)_(p_1)! mod b^k; z_j=(p_1 z+j) mod v,

where ε(x,z)=0 if (ν_(p_1)(x) mod l_1)+(z mod l_1)<l_1, 1 otherwise. In particular if l_1=1,

(15.d) x_j=x t^(z mod s) (-1)^z j! mod b^k.

Coding τ̃_(b,k): Σ̃*_(b,k) -> Δ̃*_(b,k) by τ̃_(b,k)(x,y)=x. [note: φ̃ uses p in its displayed word length but p_1 in the range of j; τ̃ uses y instead of z. The simplified (15.d) replaces (p_1 z+j)_(p_1)! by (-1)^z j! without an additional hypothesis on k. Formula retained as printed.]

[p. 14] **Proposition 4.** {β_(b,k)(n)}_(n>=0)=τ̃_(b,k)(φ̃_(b,k)^ω(q^k t^k,0)).
- Suffices φ̃_(b,k)^ω(q^k t^k,0)={(β_(b,k)(n),n mod v)}_(n>=0).
- By definition β_(b,k)(0)=q^k t^k. [note: definition (15.a) uses reduction modulo b^k; the equality here and the seed omit that reduction.]
- For n>=0 let (x,z)=(β_(b,k)(n),n mod v). For each j=0,...,p_1-1, by Lemma 4 and Proposition 1 (all congruences mod b^k):
  - β_(b,k)(p_1 n+j) ≡ ℓ_(p_1,l_1k)((p_1 n+j)!) p_1^(ν_(p_1)((p_1 n+j)!) mod l_1) q^k t^(k+(floor(ν_(p_1)((p_1 n+j)!)/l_1) mod s)).
  - ≡ ℓ_(p_1,l_1k)(n!) (p_1 n+j)_(p_1)! p_1^((ν_(p_1)(n!)+n) mod l_1) q^k t^(k+(floor((ν_(p_1)(n!)+n)/l_1) mod s)).
  - ≡ β_(b,k)(n) (p_1 z+j)_p! p_1^(z mod l_1) t^((floor(z/l_1)+ε(x,z)) mod s).
  - ≡ x_j.
- By (15.c) result follows.
[note: in the third congruence, when ε(x,z)=1, the product of p_1-powers has not accounted for the wrap of the exponent modulo l_1 in the preceding line. The proof and (15.c) are retained as printed; this step is not justified by the displayed formulas in that case.]

(15.e) |Σ̃_(b,k)|=q_1^(k-1)(q_1-1)v <= q_1^(k-1)(q_1-q_1/p_1)uv=|Σ_(b,k)|, with equality iff u=1, equivalently l_1=s=1. Thus the smaller alphabet contains roughly u times fewer elements.

## Computations
[p. 3–4] Example 1: b=720,k=1; explicit recurrence (3), four symbols and matrix above give frequency 1/4 each for 144,288,432,576, 0 otherwise. The author also reports that applying Proposition 4 to b=144,k=1 gives the "smallest" example (in |Σ|) of nonautomaticity with unequal nonzero frequencies, with |Σ|=48. No search range, timing or explicit minimality computation supplied.

## Remarks
[p. 1] Earlier applications: Dresden [7] proved sum_(n>=0) ℓ_10(n!)/10^n transcendental; [6] found f_(12,1)(a)=1/2 for a=4,8 and 0 otherwise for 1<=a<=11. Deshouillers–Luca [5] proved |{0<=n<=x : n! is a sum of three squares}|=(7/8)x+O(x^(2/3)); by Legendre's three-square theorem, m is not such a sum iff its last two nonzero base-4 digits are 13 or 33.

[p. 3] Theorem 2 recovers [6] at b=12,k=1 and gives a slightly weaker version of [5] at b=4,k=2.

[p. 4] Bases with nonautomatic sequences and unequal nonzero frequencies generally need substantially larger alphabets by the §4 approach, e.g. b=144,k=1 above. [p. 13–14] Proposition 4 aims to reduce the alphabet size; see (15.e). No explicit open question formulated.

## Cites
[p. 4–5] [1] Allouche–Shallit 2003: uniform morphisms and automatic sequences (Chs. 4–6), failure of frequencies (Ex. 8.1.2), incidence matrix frequencies for primitive morphisms (Thm. 8.4.7, Ch. 8).

[p. 7] [6] Deshouillers–Ruzsa 2011: Lemma 3, comparison of digit sums in distinct prime bases on a density-1 set (Lemma 2).

[p. 12] [8] Lipka 2018: automaticity criterion for last nonzero digit (k=1), nonautomaticity in tie case (Theorem 1).
