"""Verify the upper nonsquare gap and the rational margins in its large-index proof."""
from fractions import Fraction as Q
from math import isqrt

def main():
    assert Q(9,4)**2>5
    assert Q(126,100)-Q(1,2)<Q(1002,1000)
    assert Q(126,100)*Q(3,2)-Q(8,9)<Q(1002,1000)
    # log(10^9)>20.5. Bound exp(20.5)<10^9 using log(10)>41/18
    # and log(10) >= 3 log(2) + log(5/4) via the atanh series.
    def lower_log(z):
        u=(z-1)/(z+1)
        return 2*sum(u**(2*k+1)/(2*k+1) for k in range(5))
    assert 9*(3*lower_log(Q(2))+lower_log(Q(5,4)))>Q(41,2)
    assert Q(1002,1000)/Q(41,2)<Q(49,1000)
    # Comparing the estimated count to (h+1)^2/2 for h>=10^9.
    H=10**9
    assert (Q(6019,10000)-2*Q(49,1000)-Q(1,2))*H>24
    sorenson=3655334429477057460046489
    assert 5*H**2 < sorenson
    f=1
    detections=[]
    for n in range(1,2048):
        f*=n
        if n>=6:
            for x in range(isqrt(f)+1,isqrt(f+5*n*n)+1):
                a=x*x-f
                if isqrt(a)**2!=a:
                    detections.append((n,x,a))
    assert detections==[(6,30,180)]
    print('Positive nonsquare offsets through the inclusive boundary:', detections)

if __name__=='__main__':
    main()
