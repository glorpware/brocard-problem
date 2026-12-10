// Independent residual decisions for the parity screen.
// A exact GMP factorial and integer cube-root bracket;
// B trial-proved primes, Wilson complementary factorial, and exhaustive
//   evaluation of the trace polynomial over each finite prime field.
#include <gmpxx.h>
#include <cstdint>
#include <iostream>
#include <stdexcept>
using i64=int64_t;
bool prime(int p){if(p<2)return false;for(int q=2;i64(q)*q<=p;q++)if(p%q==0)return false;return true;}
i64 modpow(i64 a,int k,int p){i64 r=1;while(k){if(k&1)r=r*a%p;a=a*a%p;k>>=1;}return r;}
bool exact_root(int m){
    mpz_class fac,T,u,v;
    mpz_fac_ui(fac.get_mpz_t(),static_cast<unsigned long>(m));
    T=4*fac;if(m%2)T=-T;T-=2;
    v=abs(T);
    // mpz_root returns floor cube root and nonzero iff the root is exact.
    if(!mpz_root(u.get_mpz_t(),v.get_mpz_t(),3))++u;
    if(T<0)u=-u;
    return u*u*u-3*u==T;
}
int modular_obstruction(int m){
    // T=4*(-1)^m*m!-2. For p>m use Wilson's theorem.
    for(int p=m+1;p<=m+2048;++p){if(!prime(p))continue;
        int d=p-m;i64 fac=1;
        for(int j=1;j<d;j++)fac=fac*j%p;
        i64 c=modpow(fac,p-2,p);if(d%2)c=p-c;
        i64 T=(4*(m%2?p-c:c)+p-2)%p;
        bool has=false;
        for(i64 w=0;w<p;++w){if(((w*w%p*w%p-3*w-T)%p)==0){has=true;break;}}
        if(!has)return p;
    }
    return 0;
}
int main(){
    int m,count=0,maxd=0;while(std::cin>>m){if(m<1||m>100000000)throw std::invalid_argument("range");
        if(exact_root(m))throw std::runtime_error("unexpected integer trace root");
        int p=modular_obstruction(m);if(!p)throw std::runtime_error("no modular obstruction within window");
        maxd=std::max(maxd,p-m);++count;std::cout<<m<<","<<p<<","<<p-m<<"\n";
    }
    std::cerr<<"independent exact/root and modular rejection: "<<count<<"; max offset "<<maxd<<"\n";
}
