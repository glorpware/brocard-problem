#include <gmpxx.h>
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <stdexcept>
#include <cstdint>
using Z=mpz_class;
using V=std::array<Z,3>;
using Basis=std::array<V,3>;
Z absz(const Z& x){return x<0?-x:x;}
Z dot(const V&a,const V&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
V cross(const V&a,const V&b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
Z norm1(const V&a){return absz(a[0])+absz(a[1])+absz(a[2]);}
Z mod(const Z&a,const Z&m){Z r;mpz_mod(r.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());return r;}
Z powm(const Z&a,const Z&e,const Z&m){Z r;mpz_powm(r.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),m.get_mpz_t());return r;}
Z invert(const Z&a,const Z&m){Z r;if(!mpz_invert(r.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t()))throw std::runtime_error("inverse");return r;}
Z nearest(const Z&a,const Z&b){Z n=2*a+b,d=2*b,r;mpz_fdiv_q(r.get_mpz_t(),n.get_mpz_t(),d.get_mpz_t());return r;}
void reduce(V&a,const V&b,const Z&c){for(int i=0;i<3;i++)a[i]-=c*b[i];}
// Exact rational Gram-Schmidt through integer minors. LLL is only a certificate proposer.
void lll(Basis& B){
    const Z det=dot(B[0],cross(B[1],B[2])); const Z D3=det*det;
    int k=1; unsigned iterations=0;
    while(k<3){
        if(++iterations>10000)throw std::runtime_error("iteration cap");
        const Z D1=dot(B[0],B[0]);
        if(k==2){
            Z g01=dot(B[0],B[1]),g02=dot(B[0],B[2]),g12=dot(B[1],B[2]);
            Z D2=D1*dot(B[1],B[1])-g01*g01;
            Z m21=D1*g12-g01*g02;
            reduce(B[2],B[1],nearest(m21,D2));
        }
        reduce(B[k],B[0],nearest(dot(B[k],B[0]),D1));
        bool pass=false;
        if(k==1){pass=4*dot(B[1],B[1])>=3*D1;}
        else{
            const Z g01=dot(B[0],B[1]),g02=dot(B[0],B[2]),g12=dot(B[1],B[2]);
            const Z D2=D1*dot(B[1],B[1])-g01*g01;
            const Z m21=D1*g12-g01*g02;
            pass=4*D3*D1+4*m21*m21>=3*D2*D2;
        }
        if(pass)++k;else{std::swap(B[k],B[k-1]);k=std::max(1,k-1);}
    }
}
Z digitlog(unsigned p, unsigned A){
    const Z M=Z(1)<<(A-2), mod0=Z(1)<<(A+1), target=Z(p)*p;
    Z val=1, power=9, t=0;
    // unique lifting: compare residual modulo 2^(k+4) at k=0,...,A-3.
    for(unsigned k=0;k<A-2;k++){
        Z small=Z(1)<<(k+4);
        if(mod(val-target,small)!=0){t+=Z(1)<<k; val=mod(val*power,mod0);}
        power=mod(power*power,mod0);
    }
    if(val!=mod(target,mod0)||powm(9,t,mod0)!=mod(target,mod0))throw std::runtime_error("log check");
    return t;
}
Z principal(unsigned p,unsigned A){
    unsigned precision=A-2;
    const Z div=Z(1)<<(precision+3), M=Z(1)<<precision, mod0=div*M;
    const Z z=powm(Z(p),Z(1)<<(precision+1),mod0);
    if(mod(z-1,div)!=0)throw std::runtime_error("principal unit");
    return mod((z-1)/div,M);
}
bool check(std::array<Z,3> coeff,const Z& fullM,const Z&E,bool dual){
    // Normalize by common power of two, permute a unit coefficient first.
    unsigned v=mpz_scan1(fullM.get_mpz_t(),0),j=0;
    for(unsigned i=0;i<3;i++)if(coeff[i]!=0){unsigned w=mpz_scan1(coeff[i].get_mpz_t(),0);if(w<v){v=w;j=i;}}
    std::swap(coeff[0],coeff[j]);const Z M=fullM>>v;
    if(M==1)return false;
    for(Z&c:coeff)c>>=v;
    const Z inv=invert(coeff[0],M),a=mod(coeff[1]*inv,M),b=mod(coeff[2]*inv,M);
    Basis B= dual ? Basis{V{1,a,b},V{0,M,0},V{0,0,M}} : Basis{V{M,0,0},V{-a,1,0},V{-b,0,1}};
    lll(B);
    const Z d=absz(dot(B[0],cross(B[1],B[2])));
    if(dual){
        if(d==0)return false;
        for(const auto&r:B){
            if(mod(r[1]-a*r[0],M)!=0||mod(r[2]-b*r[0],M)!=0||E*norm1(r)>=M)return false;
        }
        return true;
    }
    if(d!=M)return false;
    for(const auto&r:B)if(mod(r[0]+a*r[1]+b*r[2],M)!=0)return false;
    // Gram-Schmidt lengths squared; every nonzero vector has norm at least the minimum.
    const Z D1=dot(B[0],B[0]),g01=dot(B[0],B[1]);
    const Z D2=D1*dot(B[1],B[1])-g01*g01, bound=3*E*E;
    return D1>bound&&D2>bound*D1&&M*M>bound*D2;
}
int main(int argc,char**argv){
    const unsigned N=argc>1?std::stoul(argv[1]):500, A=argc>2?std::stoul(argv[2]):296, exponent=argc>3?std::stoul(argv[3]):74;
    const bool dual=argc>4&&std::string(argv[4])=="dual";
    if(N<7||A<4||exponent<1)throw std::runtime_error("parameters");
    std::vector<unsigned> ps;
    if(!dual){std::vector<bool> sieve(N+1,true);sieve[0]=sieve[1]=false;for(unsigned p=2;p<=N/p;p++)if(sieve[p])for(unsigned j=p*p;j<=N;j+=p)sieve[j]=false;for(unsigned p=3;p<=N;p++)if(sieve[p])ps.push_back(p);}
    else{for(unsigned p=3;p<=N;p+=2){bool prime=true;for(unsigned d=3;d<=p/d;d+=2)if(p%d==0){prime=false;break;}if(prime)ps.push_back(p);}}
    std::vector<Z> cs;for(unsigned p:ps)cs.push_back(dual?principal(p,A):digitlog(p,A));
    const Z M=Z(1)<<(A-2), E=Z(1)<<exponent;
    std::uint64_t total=0,fail=0,with3=0,fail3=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:total,fail,with3,fail3)
    for(int i=0;i<(int)ps.size()-2;i++)for(unsigned j=i+1;j+1<ps.size();j++)for(unsigned k=j+1;k<ps.size();k++){
        bool good=check({cs[i],cs[j],cs[k]},M,E,dual);
        ++total;if(!good)++fail;if(ps[i]==3){++with3;if(!good)++fail3;}
        if(!good&&N<=100){
            #pragma omp critical
            std::cerr<<"uncertified "<<ps[i]<<","<<ps[j]<<","<<ps[k]<<"\n";}
    }
    std::cout<<"{\"method\":\""<<(dual?"dual-principal":"primal-digits")<<"\",\"prime_ceiling\":"<<N<<",\"binary_depth\":"<<A<<",\"exponent_bits\":"<<exponent<<",\"primes\":"<<ps.size()<<",\"triples\":"<<total<<",\"failed\":"<<fail<<",\"triples_with_3\":"<<with3<<",\"failed_with_3\":"<<fail3<<"}\n";
    return fail?1:0;
}
