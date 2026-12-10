// Two exact integer screens for (w-1)^2(w+2)=+-4m!.
// A incremental SPF factorization, B prime-specific valuation plateaus.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using i64 = int64_t;
// Exact floor(4 log_2 p) and ceil(4 log_2 p), since p^4 < 2^128.
int low(int p){
    using u128=__uint128_t;
    u128 q=u128(unsigned(p))*unsigned(p);q*=q;
    auto hi=uint64_t(q>>64);auto lo=uint64_t(q);
    return hi?64+int(std::bit_width(hi))-1:int(std::bit_width(lo))-1;
}
int high(int p){return low(p)+(!std::has_single_bit(unsigned(p)));}
// e = valuation of m!, not 4m!; 2's extra factor and the gcd 3 handled here.
i64 forced(int p,int e){
    if(p==2){return e%2 ? i64(e+2)*low(p) : 0;}
    if(p==3){return (e>=4 && e%2==0) ? i64(e-2)*low(p) : 0;}
    return e%2 ? i64(e)*low(p) : 0;
}
std::vector<int> method_a(int n){
    std::vector<int> spf(n+1),e(n+1),survivors;
    for(int p=2;p<=n;p++)if(spf[p]==0){
        spf[p]=p;
        if(i64(p)*p<=n)for(i64 j=i64(p)*p;j<=n;j+=p)if(spf[j]==0)spf[j]=p;
    }
    i64 f=0,u=0;
    for(int m=2;m<=n;m++){
        int x=m;while(x>1){int p=spf[x],v=0;do{x/=p;++v;}while(x>1 && x%p==0);
            f-=forced(p,e[p]);e[p]+=v;f+=forced(p,e[p]);u+=i64(v)*high(p);
        }
        if(m>=4 && 3*f<=16+u)survivors.push_back(m);
    }
    return survivors;
}
std::vector<int> method_b(int n){
    std::vector<bool> prime(n+1,true);prime[0]=prime[1]=false;
    for(int p=2;i64(p)*p<=n;p++)if(prime[p])for(i64 j=i64(p)*p;j<=n;j+=p)prime[j]=false;
    std::vector<i64> delta(n+1),upper(n+1);
    for(int p=2;p<=n;p++)if(prime[p]){
        i64 old=0;int prev=0;
        for(i64 j=p;j<=n;j+=p){
            // Recompute the full Legendre sum at the plateau start.
            int e=0;for(i64 q=j/p;q;q/=p)e+=int(q);
            // Independently derive contribution from the parity conditions.
            i64 next=0;
            if(p==3){if(e>=4 && !(e&1))next=i64(e-2)*low(p);}
            else if(e&1)next=i64(e+(p==2?2:0))*low(p);
            delta[j]+=next-old;upper[j]+=i64(e-prev)*high(p);
            old=next;prev=e;
        }
    }
    std::vector<int> out;i64 f=0,u=0;
    for(int m=2;m<=n;m++){f+=delta[m];u+=upper[m];if(m>=4 && 3*f<=16+u)out.push_back(m);}
    return out;
}
int main(int argc,char** argv){
    int n=argc>1?std::stoi(argv[1]):1000000;
    if(n<4||n>100000000)throw std::invalid_argument("range 4..100000000");
    auto a=method_a(n);auto b=method_b(n);
    if(a!=b)throw std::runtime_error("disagreement");
    std::cerr<<"m=4.."<<n<<" capacity survivors "<<a.size()<<" max "<<(a.empty()?0:a.back())<<"\n";
    for(int m:a)std::cout<<m<<"\n";
}
