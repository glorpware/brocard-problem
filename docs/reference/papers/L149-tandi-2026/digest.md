L149 | pp 1-19 of 19 | done

# Measuring Decidability as Related to Busy Beaver Numbers

## Results

[p. 2] §2.1: There exists a TM of at most 72 states which halts if and only if at least one unknown Fermat prime exists (beyond n = 4). Conjecture: the only Fermat primes are those for n = 0, 1, 2, 3, 4.

[p. 6] §3.1: Brocard's problem: n!+1 = m^2, m and n integers; known solutions at n = 4, 5, 7. Conjecture: these are the only Brocard's numbers. There exists a TM of at most 43 states which halts if and only if at least one unknown solution exists (n > 7).

[note: These are the paper's stated upper bounds, not determinations of minimal state counts. The tables, diagrams and descriptions contain inconsistencies noted below; no corrected machine is substituted.]

## Notation

[p. 2] TM = binary Turing machine on one initially all-zero tape infinite in both directions. Each transition reads 0 or 1, writes 0 or 1, moves one cell L or R, calls a state; actions depend on read symbol. BB(N) = maximum number of state transitions before halting among halting TMs of size N. Fn = 2^(2^n) as printed. [note: The stated definition omits +1, contrary to §2's recurrence and primality discussion.] All tape integers unary. NM calls the first state of the next section being called.

[p. 3] x = number being doubled or squared; i = unary iteration index (also one factor in squaring).

[p. 5] x = candidate for primality; i = trial-divisor index, r = remaining index to its right, x%i = remainder.

[p. 6] F states (suffix f) compute factorials; S states (suffix s) test squares. n = factorial index, m = square root in Brocard's equation.

[p. 7] k = unary index of the odd number 2k+1.

## Proofs

### 1 Introduction

[p. 1] §1.1 Background and Motivation
- TM decidability requires a machine always halting in finite time with yes/no for input; another notion requires an algorithm determining truth/falsity in finitely many steps.
- A machine that halts iff a statement is true need not always halt: nonhalting corresponds to falsity.
- The authors associate a conjecture's minimum machine size with strength of logic systems: smaller minimal TM implies weaker logic system and higher decidability in their proposed sense. [note: no formal correspondence with particular logic systems is proved.]

[p. 2] §1.2 Turing Machines: model as in Notation [5].

[p. 2] §1.3 The Busy Beaver Function
- BB(N) well-defined <= finitely many TMs of size N, hence finitely many halting TMs and a maximum halting step count.
- A four-state TM running for at least 108 steps never halts <= BB(4) = 107 [1].
- BB is undecidable <= otherwise the halting problem would be decidable [5].
- BB-based decidability is thus a weaker notion than standard decidability, proposed as a heuristic for categorizing conjectures.

### 2 A TM That Halts If and Only If It Finds an Unknown Fermat Prime

[p. 2] §2.1 Description
- Initialization computes 2^16 from blank tape (Appendix A).
- Next candidate = square of current unary integer +1 (Appendix B).
- Primality test halts iff prime; on composite, decrement candidate by 1, call B again (Appendix C).
- 72-state upper bound <= combine states that only read 1 with states that only read 0, giving both read cases.
[note: the merged transition table or explicit pairing is not supplied.]

[p. 3] §2.2 Explanation

[p. 3] §2.2.1 Initialization
- 25-34 on Table 2 write unary 3 and 4 (11101111); head at leftmost shown cell.
- 2-11 double x = 4 three times, decrementing i = 3; 9 tests i = 0. On i = 0, x = 16 as stated.
- 0, 12-14 set x = 1, i = 16; 15-23 double x i times by the same method.
- 15 detects i = 0, head moves to leftmost cell of output; calls next section.
[note: the initialization rows are in Appendix A, not Table 2 (Appendix B); doubling 4 three times does not give 16 as stated. See also A's table/diagram mismatch.]
[omitted: illustrative doubling tape snapshots, p. 3]

[p. 3] §2.2.2 Calculating the Next Fermat Number
- Next Fermat number = (previous Fermat number - 1)^2+1.
- Table 2 states 0-4 copy x to the right of itself across a 0.
[p. 4]
- Left copy i, right copy x. Multiply i*x by accumulating copies of x to its right across a 0; since i = x, output x^2.
- 6-15 erase i and output x^2; 17 traverses cells, erases x, increments square by 1, calls next section with Fn.
[omitted: copy and multiplication tape examples with x = 2, p. 4]

[p. 4] §2.2.3 Primality Check
- Halt iff Fn prime; if composite decrement by 1 and call Table 2's first state.
[p. 5]
- 0-4 duplicate arbitrary candidate x (example x = 5).
- 5-8 split duplicate into i (middle) and r (right); initialize i = 3. Cannot test x < 5. Compute x%i; on nonzero remainder decrement r and increment i. r = 0 => prime.
- 10-16 and 32-34 increment index and decrement x by 3. 12, 16, 35 handle x reaching zero: restore x, increment i, decrement r.
- Last element of i is special: if x reaches 0 there, x is composite. Do not switch that element to 0; 36-39 decrement x and determine compositeness.
- x = 0 in composite case: 38 calls 43-46 and 24 to repair tape to x alone, decrement x by 1 and call squaring.
- Three cases: index at beginning of i, immediately after beginning, or later. In third case machine checks whether number after indexed number is 0 to accommodate factors > 3; 35 determines whether correction is made.
[p. 6]
- Prime case: after restoration of x, attempted increment of i finds r = 0; halt.
[note: prose leaves the number of the state checking r = 0 unspecified; calls state 46 although Appendix C ends at 45. Appendix C has a call to 25 but no outgoing row for 25; its diagram depicts q25 as a terminal node.]
[omitted: tape snapshots for copying, modulo and prime case x = 5, p. 5; composite example, p. 6]

### 3 A TM That Halts If and Only If It Finds an Unknown Solution to Brocard's Problem

[p. 6] §3.1 Description
- F states recursively compute factorial using index and add 1.
- S states check whether n!+1 is a sum of consecutive odd integers; halt if square.
- 43-state upper bound <= combine states having only 0-read behavior with those having only 1-read behavior.

[p. 6] §3.2 Explanation
- Start in middle of infinite blank tape; Df, Jf, Pf, Qf, Es initialize n and n! for n = 2 separated by 0, head at 0 left of n. Figure 1 (after 5 steps): ...011011...
- Af, Bf, Cf, Df increment n, enter (n-1)!.
- Ef, Ff, Gf, Hf, If, Jf add (n-1)*(n-1)! as a new unary block to right of (n-1)! separated by 0.
- Hf, Kf, Lf test completion, transitioning to Af if calculation finished (as stated); then return head to n.
[p. 7]
- Mf, Nf, Of, Pf, Qf, Rf, Sf test n > 7.
- If any reads 1, Vf, Wf, Xf, Sf restart factorial calculation; if none reads 1, Tf, Uf go to right of (n-1)! and (n-1)*(n-1)!, turn separator 0 into 1 to obtain n!+1, transition to As.
[note: the prose's branch conditions conflict with Appendix D, where 0 reads at Of/Pf/Qf/Rf/Sf lead to Vf and Sf reading 1 leads to Tf; Xf on 0 calls Ss, not Sf. Lf on 1 calls Af, on 0 calls Mf.]
- Subtract successive odd numbers starting at 1 by replacing 1s with 0s; for 2k+1 first subtract 2k (paper says "2k number of 0s"), subtract final +1 only if n!+1 not exhausted.
- k stored as unary block to right of n!+1. Af (as printed) writes a permanent 1 at right of n!+1 to retain position; Bs moves right leaving separator 0.
[note: table has Uf -> As, and As writes the marker, rather than Af.]
[omitted: Figure 2 intermediate tapes for computing 3!+1, p. 7]
[p. 8]
- Cs checks completion of subtracting 2k; if not complete, Ds, Es, Fs, Gs, Hs, Is, Js subtract 2.
- If n!+1 exhausted during this process, Os, Ps, Qs, Rs, Ss undo subtraction, remove k, separating 1 and rightmost 1 of n!+1, call Kf for next factorial.
- If Cs did not read 0 (as stated), subtraction of 2k completed; Ls, Ms subtract final +1.
- Ns checks remainder: none => halt, since n!+1 has form
(3.a) sum_(i=0..k) (2k+1)
for some k and is a square, as stated.
- Otherwise Ks returns to k, Bs increments k and next odd integer is subtracted.
[note: (3.a) retains the source's summand 2k+1 despite the description of consecutive odds. Table D gives Cs read 0 -> Ls, read 1 -> Ds, contrary to the prose's stated read condition.]
[omitted: Figure 3 tape snapshots for subtracting 2k+1 at k = 0, 1, then setting k := 2, p. 8]

### 4 Related Works

[p. 8] A TM can be constructed which halts iff a logic system is inconsistent [7]; inspiration for associating TMs and logic systems.

### Appendices: transition tables

[p. 9] Rows below preserve all published table entries, including conflicting entries. Each quintuple is (state, read, write, move, call); semicolons separate rows; numbering is local to each appendix. Missing read cases are not filled. Graph start/terminal information is recorded separately.

#### A FP Table 1 and Visualization

[p. 9]
```text
0 0 1 L 13; 2 1 1 R 3; 2 0 0 R 2; 3 0 0 L 4; 3 1 1 R 3
4 1 0 R 5; 5 0 1 L 6; 5 1 1 R 5; 6 0 1 L 7; 6 1 1 L 6
7 0 0 L 11; 7 1 0 R 5; 9 0 0 R 12
```
[p. 10]
```text
9 1 0 R 10; 10 0 0 R 2; 10 1 1 R 10; 11 0 0 R 9; 11 1 1 L 11
12 0 0 R 0; 12 1 1 R 12; 13 0 0 L 14; 14 0 0 R 15; 14 1 1 L 14
15 0 0 R NM; 15 1 0 R 16; 16 0 0 R 17; 16 1 1 R 16; 17 1 1 R 18
17 0 0 R 17; 18 1 1 R 18; 18 0 0 L 19; 19 1 0 R 20; 20 0 1 L 21
20 1 1 R 20; 21 1 1 L 21; 21 0 1 L 22; 22 0 0 L 23; 22 1 0 R 20
23 0 0 R 15; 23 1 1 L 23; 25 0 1 L 26; 26 0 1 L 27; 27 0 1 L 28
```
[p. 11]
```text
28 0 1 L 29; 29 0 0 L 30; 30 0 1 L 31; 31 0 1 L 31; 34 0 0 R 9
```
Diagram starts at q25; NM terminal for this section. [note: graph's q31 on 0 writes 1, moves L, calls q34, whereas table calls 31.]
[omitted: graphical layout of state-transition diagram, p. 11]

#### B FP Table 2 and Visualization

[p. 11]
```text
0 0 0 L 5; 0 1 0 R 1; 1 1 1 R 1; 1 0 0 R 2
```
[p. 12]
```text
2 0 1 L 3; 2 1 1 R 2; 3 0 0 L 4; 3 1 1 L 3; 4 0 1 R 0
4 1 1 L 4; 5 0 0 R 6; 5 1 1 L 5; 6 0 0 R 17; 6 1 0 R 7
7 0 0 R 8; 7 1 1 R 7; 8 1 0 R 9; 9 0 0 R 10; 9 1 1 R 9
10 0 1 L 11; 10 1 1 R 10; 11 0 0 L 12; 11 1 1 L 11; 12 1 1 L 13
12 0 1 L 14; 13 1 1 L 13; 13 0 1 R 8; 14 0 0 L 15; 14 1 1 L 14
15 0 0 R 6; 15 1 1 L 15; 17 0 1 R NM; 17 1 0 R 17
```
[p. 13] Diagram starts q0; NM terminal for this section.
[omitted: graphical layout of state-transition diagram, p. 13]

#### C FP Table 3 and Visualization

[p. 13]
```text
0 0 1 R 1; 0 1 1 L 0; 1 0 0 R 5; 1 1 0 R 2; 2 0 0 R 3
2 1 1 R 2; 3 0 1 L 4; 3 1 1 R 3; 4 0 0 L 0; 4 1 1 L 4
5 1 1 R 6; 6 1 1 R 7; 7 1 1 R 8; 8 1 0 L 9; 9 0 0 R 10
9 1 1 L 9; 10 1 0 L 11; 11 1 0 L 12; 11 0 0 L 11; 12 1 1 R 13
12 0 0 R 20; 13 1 0 L 14
```
[p. 14]
```text
13 0 0 R 13; 14 0 1 L 15; 15 1 0 L 16; 15 0 0 L 15; 16 0 0 R 17
16 1 1 R 32; 17 0 1 R 17; 17 1 1 L 40; 18 0 1 R 19; 18 1 1 R 18
19 0 0 R 23; 19 1 1 R 19; 20 1 1 L 41; 20 0 1 R 20; 21 1 0 L 22
22 0 0 L 15; 22 1 1 L 22; 23 1 0 L 30; 23 0 0 R 25; 24 1 1 R 43
24 0 0 R 24; 26 1 1 L 31; 26 0 1 R 26; 27 1 1 R 26; 28 1 0 L 27
28 0 0 L 28; 29 1 1 L 29; 29 0 0 L 28; 30 0 1 L 29; 31 1 0 R 10
```
[p. 15]
```text
32 1 1 R 33; 32 0 0 R 32; 33 0 1 R 34; 33 1 1 R 33; 34 1 1 R 35
35 0 0 L 36; 35 1 1 L 21; 36 0 0 L 37; 36 1 1 L 36; 37 1 0 L 38
37 0 0 L 37; 38 1 1 R 39; 38 0 0 R 24; 39 1 0 L 11; 39 0 0 R 39
40 1 0 R 18; 41 1 1 L 42; 42 1 0 R 19; 43 0 1 L 44; 43 1 1 R 43
44 0 0 R 45; 44 1 1 L 44; 45 1 0 R NM
```
[p. 16] Diagram starts q1; q25 and NM double-circled. [note: graph q34 -> q35 label 0,1,R, unlike table 34 1 1 R 35; graph q35 -> q36 label 0,0,L and q35 -> q21 label 1,1,L; the diagram start q1 differs from the first numbered state q0.]
[omitted: graphical state-transition diagram, p. 16]

#### D BP Table and Visualization

[p. 16]
```text
Af 0 1 R Bf; Af 1 1 L Af; Gf 0 0 L Hf; Gf 1 1 L Gf
Hf 1 1 L If; Hf 0 1 L Kf; If 0 1 R Jf; If 1 1 L If
Cf 0 0 R Df; Cf 1 1 R Cf; Jf 1 0 R Ef
```
[p. 17]
```text
Kf 0 0 L Lf; Kf 1 1 L Kf; Lf 0 1 L Mf; Lf 1 1 L Af
Pf 0 0 R Vf; Pf 1 1 L Qf; Ff 0 1 L Gf; Ff 1 1 R Ff
Qf 1 1 L Rf; Qf 0 0 R Vf; Mf 1 1 L Nf; Nf 1 1 L Of
Of 1 1 L Pf; Of 0 0 R Vf; Rf 0 0 R Vf; Rf 1 1 L Sf
Sf 1 1 R Tf; Sf 0 0 R Vf; Df 1 0 R Ef; Tf 0 0 R Uf
Tf 1 1 R Tf; Ef 0 0 R Ff; Ef 1 1 R Ef; Bf 1 0 R Cf
Uf 0 1 R As; Uf 1 1 R Uf; Vf 0 0 R Wf; Vf 1 1 R Vf
Wf 0 1 R Xf; Wf 1 1 R Wf
```
[p. 18]
```text
Rs 1 0 R Qs; Rs 0 0 L Ss; Qs 0 0 R Rs; Qs 1 0 R Qs
Xf 1 1 R Xf; Xf 0 0 L Ss; Ps 0 0 R Qs; Os 1 0 R Ps
Os 0 1 R Os; Ns 0 1 L HALT; Ns 1 1 R Ks; Ms 1 0 L Ns
Ms 0 0 L Ms; Ls 0 0 L Ls; Ls 1 1 L Ms; Ks 1 1 R Bs
Ks 0 0 R Ks; Js 0 0 R Os; Js 1 1 R Ks; Is 1 0 L Js
Is 0 0 R Os; Hs 1 0 L Is; Hs 0 0 L Hs; Gs 1 1 L Hs
Fs 0 0 L Gs; Fs 1 1 L Fs; Es 1 0 L Fs; Ds 0 1 L Es
Ds 1 1 R Ds; Cs 1 1 R Ds
```
[p. 19]
```text
Cs 0 1 L Ls; Bs 0 0 R Cs; As 0 1 R Bs; As 0 1 R As
Ss 0 1 L Kf; Ss 0 0 L Ss; Df 0 1 L Jf; Jf 0 1 L Pf
Pf 0 0 L Qf; Qf 1 0 L Es; Es 0 1 L Af
```
Graph starts Df (initialization chain Df -> Jf -> Pf -> Qf -> Es -> Af), ends at HALT via Ns. [note: graph shows separate nodes with identical labels Df, Jf, Pf, Qf in the initialization and factorial portions. Table has incompatible transitions for Pf on 0, Qf on 1, As on 0 and Ss on 0. The graph also shows two distinct 0-read arrows out of As and Ss. The printed entries do not specify a deterministic transition function as written; no repairs or state-count verification supplied.]
[omitted: graphical state-transition diagram, p. 19]

## Computations

[p. 3] Explicit unary algorithm descriptions and illustrative traces: initialization for 2^16; square/add-one (x = 2); primality (x = 5, and composite illustration, pp. 5-6); factorial initialization n = 2 and example 3!+1 (pp. 6-7); odd subtraction k = 0, 1, then k := 2 (p. 8). Tables A-D, pp. 9-19, specify transitions. No numerical search range, runtime, measured halting time, executed validation or new solution reported.

## Remarks

[p. 1] Decidability of the existence of further Brocard solutions and of further Fermat primes is unknown. The paper proposes minimal machine size as a heuristic for classifying conjectures. Its state counts are upper bounds; neither minimality nor a proof of relative independence from any named logical system is supplied.

## Cites

[p. 9]
- [1] Brady 1983: BB(4) = 107.
- [2] Brocard 1876: Brocard's problem and known-solution context.
- [3] Crandall and Pomerance 2005: known Fermat primes.
- [4] Euler 1738: Fermat-prime background.
- [5] Rado 1962: TM model, Busy Beaver function and noncomputability.
- [6] Ramanujan 1913: Brocard's problem and known-solution context.
- [7] Yedidia and Aaronson 2016: TMs halting iff a logic system is inconsistent.
