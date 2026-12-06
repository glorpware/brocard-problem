"""Rational upper bounds for small progression sums and normalized margin tests."""
from fractions import Fraction as F
from math import isqrt
qphi=[(5,4),(7,6),(9,6),(11,10),(16,8),(24,8)]
T=1000
for q,phi in qphi:
    S=sum(F(7*p.bit_length(),10*(p-1)) for p in range(2,T+1) if p%q==1
          and all(p%j for j in range(2,isqrt(p)+1)))
    # Use log(1000)>6.9, sqrt(1000)>31.6.
    scale=F(T,T-1)
    e=F(2072,1000)*(scale+2*scale**2)/F(316,10)
    b=F(102,100*phi)
    assert F(101,100*phi)*scale**2<b
    remainder=S+F(101,100*phi)*scale+e-b*F(69,10)
    assert remainder<F(7,100)
    a=F(phi,2*q)
    assert (a-b)*F(69,10)>a+F(7,100)+F(17,1000)
    print(q,phi,round(float(S),6),round(float(remainder),6))

assert (F(6,13)-F(34,100))*F(69,10) > F(6,13)+F(17,1000)
