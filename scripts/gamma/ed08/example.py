"""Verify both signs of 2^1000 independently using valuations and modular witnesses."""
from math import isqrt
from index_cap import cap


def primes(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2]=bytes(2)
    for q in range(2,isqrt(limit)+1):
        if sieve[q]:
            sieve[q*q::q]=bytes(1+(limit-q*q)//q)
    return [q for q in range(2,limit+1) if sieve[q]]


def floor_root(z,d):
    a=1 << ((z.bit_length()+d-1)//d)
    while True:
        nxt=((d-1)*a + z//a**(d-1))//d
        if nxt>=a:
            assert a**d<=z<(a+1)**d
            return a
        a=nxt


def main():
    endpoint=cap({2:1000})
    assert endpoint==4158
    prime_list=primes(150000)
    degrees=[q for q in prime_list if 3<=q<=1001]+[4]
    trial=[q for q in prime_list if q>endpoint]
    witnesses={d:[r for r in trial if (r-1)%d==0][:14] for d in degrees}
    count=direct=0
    f=1
    for n in range(endpoint+1):
        if n: f*=n
        v=n-n.bit_count()
        assert v!=1000
        for sign in (-1,1):
            value=f+sign*(1<<1000)
            magnitude=abs(value)
            for d in degrees:
                if d==4 and value<0:
                    continue
                if v:
                    if min(v,1000)%d:
                        continue
                elif d>=magnitude.bit_length():
                    continue
                count+=1
                for r in witnesses[d]:
                    residue=magnitude%r
                    if residue and pow(residue,(r-1)//d,r)!=1:
                        break
                else:
                    direct+=1
                    assert floor_root(magnitude,d)**d != magnitude, (n,sign,d)
    print(f'{2*(endpoint+1)} signed targets, {count} reduced-degree tests, {direct} exact-root fallbacks. Zero higher powers.')


if __name__=='__main__':
    main()
