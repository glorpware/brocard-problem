// Exact character-weighted polynomial sums modulo M using a balanced CRT sweep.
// Input: A B M degree, then integer coefficients low-to-high, then the signed
// prime-discriminant factors assigned to A and B. Output: sum modulo M.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using I = std::int64_t;
using V = std::vector<I>;
I mod(I a,I m){a%=m;return a<0?a+m:a;}
I prod(I a,I b,I m){return (I)((__int128)a*b%m);}
std::vector<int8_t> table(const V& qs,I A){
    std::vector<int8_t> v(A,1);
    for(I q:qs){
        I p=std::abs(q); if(p<3 || p>1000)throw std::runtime_error("unsupported prime-discriminant factor"); std::vector<int8_t> w(p,0);
        if(p==4 || p==8){for(I x=1;x<p;x+=2){int z=1;if(q<0 && x%4==3)z=-z;if(p==8 && (x==3||x==5))z=-z;w[x]=z;}}
        else{std::fill(w.begin()+1,w.end(),-1);for(I x=1;x<p;x++)w[x*x%p]=1;}
        for(I x=0;x<A;x++)v[x]*=w[x%p];
    }
    return v;
}
I direct(const V& q,I f,I m,const V& co){
    auto t=table(q,f);V weights(m);for(I x=0;x<m;x++)for(auto j=co.rbegin();j!=co.rend();++j)weights[x]=mod(prod(weights[x],x,m)+*j,m);
    I s=0;for(I a=0;a<f;a++)s=mod(s+t[a]*weights[a%m],m);return s;
}
I crt(I A,I B,I m,const V& co,const V& qa,const V& qb){
    auto ca=table(qa,A),cb=table(qb,B);I f=A*B;int k=(int)co.size()-1;
    I sign=ca[B%A]*cb[A%B];if(!sign)throw std::runtime_error("bad CRT split");
    V apow(k+1,1);for(int j=1;j<=k;j++)apow[j]=prod(apow[j-1],A%m,m);
    std::vector<V> bin(k+1,V(k+1));for(int j=0;j<=k;j++){bin[j][0]=bin[j][j]=1;for(int l=1;l<j;l++)bin[j][l]=mod(bin[j-1][l-1]+bin[j-1][l],m);}
    // Coefficients of P(z+A*j) in j, for z modulo M. No floating point.
    std::vector<V> C(m,V(k+1));for(I z=0;z<m;z++){V zpow(k+1,1);for(int j=1;j<=k;j++)zpow[j]=prod(zpow[j-1],z,m);for(int l=0;l<=k;l++){I v=0;for(int j=l;j<=k;j++)v=mod(v+prod(prod(co[j],bin[j][l],m),zpow[j-l],m),m);C[z][l]=prod(v,apow[l],m);}}
    V total(k+1),prefix(k+1);
    auto add=[&](V& v,I j){I z=cb[j],x=j%m;for(int l=0;l<=k;l++){v[l]=mod(v[l]+z,m);z=prod(z,x,m);}};
    for(I j=0;j<B;j++)add(total,j);
    I j=0,s=0;
    for(I i=A;i-->0;){ // threshold grows as i decreases
        I bound=(f-B*i+A-1)/A;while(j<bound){add(prefix,j);++j;}
        if(!ca[i])continue;
        const V& c0=C[(B*i)%m];const V& c1=C[mod(B*i-f,m)];I z=0;
        for(int l=0;l<=k;l++){z=mod(z+prod(c0[l],prefix[l],m)+prod(c1[l],mod(total[l]-prefix[l],m),m),m);}s=mod(s+ca[i]*z,m);
    }
    return mod(sign*s,m);
}
int main(int argc,char** argv){
    I A,B,m,k;
    while(std::cin>>A>>B>>m>>k){V co(k+1);for(auto& x:co)std::cin>>x;I a,b;std::cin>>a>>b;V qa(a),qb(b);for(auto& x:qa)std::cin>>x;for(auto& x:qb)std::cin>>x;
        if(A==1 || B==1 || (argc>1 && std::string(argv[1])=="direct")){V q=qa;q.insert(q.end(),qb.begin(),qb.end());std::cout<<direct(q,A*B,m,co)<<std::endl;}
        else std::cout<<crt(A,B,m,co,qa,qb)<<std::endl;
    }
}
