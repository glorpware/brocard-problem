id=M status=heuristic branch=branches/M-distances.md  powers near n!
F: M1.1 bracket; .2/.3 |7!-m^3|>=127 iff-eq m=17; .4 slope<127/7
F: M3.1 q^v_q(n!)<=2^n; .2 witness transfer(hyp); .3 v<=a=>n<q(a+1)
F: M4.1-5 repeated base; .6 smooth n<4Pq; .7 n<8P^2; .8 base2 only (n,p)=(2,2),(4,8)
computed: M1.7 .11(1e12 screens) M5.1(n<=5000). h (computed, scripts removed): M1.5 .6 .15; M2.2 (154+282) M2.5; M3.5 M3.6(19 sols)
h(paper): M1.8 min D/n=127/7 (Sorenson unread) M1.9 D>100n/49 M1.10 D>n^2/4 eventual; M2.1 31 classes n<=32; M3.4 n<max(log2 H,J); M5.2 .3
blocked: G17 d=+1, G18 composite modulus
todo: referee M1.9, M2.1, M3.4; open (K48): strip to 1e6, M1.15 to 1e7, M5.1 window to 5e4

M4 continuation: ai/M4.md; branches/M-smooth-base-classification.md
F: M4.10 unitary iff; .11 full support recovers b^i; .12 exactly3 tuples for 3smooth bases
C: M4.9 restored 100smooth; .14 extends to500smooth, only4 tuples,984894 supports, matching independent transcript hashes
D: .13 rough tail; .15 n<=(1+o1)PlogP/loglogP, fixedgap liminf P/n>=exp(gamma-1); .16 abc eventual unique positive shift per pair; .17 primitive base descriptions

M4 finalround .18-.25: unrestricted-base gap classification; effective n<max(563,10T*bit_length(10T)); derived t>=(1-o(1))nloglogn/logn; weighted algebra and power bracket formalized. See ai/M4.md and branches/M-unrestricted-gap-classification.md.
