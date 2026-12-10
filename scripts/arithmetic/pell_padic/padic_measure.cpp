// Independent p-adic L(1) residues from regularized Bernoulli distributions.
// A contains the complete p-power in F=A*B; signed discriminants dA,dB
// have coprime conductors dividing A,B. All arithmetic is integer arithmetic.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using I=std::int64_t;
I mod(I a,I m){a%=m;return a<0?a+m:a;}
I mul(I a,I b,I m){return (I)((__int128)a*b%m);}
I power(I a,I e,I m){I x=1;while(e){if(e&1)x=mul(x,a,m);a=mul(a,a,m);e/=2;}return x;}
I kronecker(I d,I a){
    if(a==0)return d==1?1:0;
    int z=1;
    while(a%2==0){if(d%2==0)return 0;I r=mod(d,8);if(r==3||r==5)z=-z;a/=2;}
    I b=mod(d,a);
    while(b){while(b%2==0){if(a%8==3||a%8==5)z=-z;b/=2;}if(b%4==3&&a%4==3)z=-z;I c=a%b;a=b;b=c;}
    return a==1?z:0;
}
I measure(I p,I t,I A,I B,I dA,I dB,I c){
    I M=1;for(I j=0;j<t+(p==2?1:0);j++)M*=p;I F=A*B;
    if(A%M || B%p==0 || std::gcd(A,B)!=1 || A%std::abs(dA) || B%std::abs(dB) || std::gcd(c,F)!=1 || kronecker(dA*dB,c)!=-1)throw std::runtime_error("invalid measure parameters");
    I invF=0;for(I r=1;r<c;r++)if(mul(F%c,r,c)==1){invF=r;break;}if(!invF)throw std::runtime_error("bad inverse F");
    I sign=kronecker(dA,B)*kronecker(dB,A);if(!sign)throw std::runtime_error("bad CRT sign");
    // For odd p work with doubled measure; at 2 use the integral measure.
    std::vector<std::vector<I>> weight(c,std::vector<I>(c));
    for(I z=0;z<c;z++)for(I j=0;j<c;j++){
        I w=c-1-2*mod(-mul(mod(z+mul(A%c,j,c),c),invF,c),c);
        weight[z][j]=(p==2?w/2:w);
    }
    std::vector<I> inv(M);for(I a=1;a<M;a++)if(a%p)inv[a]=power(a,M-M/p-1,M);
    std::vector<I> total(c),prefix(c);std::vector<int8_t> v(B);
    for(I j=0;j<B;j++){v[j]=kronecker(dB,j);total[j%c]+=v[j];}
    I sum=0,j=0;
    for(I i=A;i-->0;){
        I bound=(F-B*i+A-1)/A;while(j<bound){prefix[j%c]+=v[j];++j;}
        if(i%p==0)continue;
        I ca=kronecker(dA,i);if(!ca)continue;
        I z=mul(B%c,i%c,c),zz=mod(z-F%c,c),acc=0;
        for(I r=0;r<c;r++)acc+=weight[z][r]*prefix[r]+weight[zz][r]*(total[r]-prefix[r]);
        sum=mod(sum+mul(ca*mod(acc,M),inv[mul(B%M,i%M,M)],M),M);
    }
    sum=mod(-sign*sum,M);
    if(p==2){if(sum%2)throw std::runtime_error("nonintegral L2");return sum/2;}
    return mul(sum,power(4,M-M/p-1,M),M);
}
// Slow independent replay: literal Bernoulli measure, no CRT decomposition.
I inverse(I a,I m){
    I r=m,s=a,u=0,v=1;
    while(s){I q=r/s,z=r-q*s;r=s;s=z;z=u-q*v;u=v;v=z;}
    if(r!=1)throw std::runtime_error("not invertible");return mod(u,m);
}
I direct(I p,I t,I A,I B,I dA,I dB,I c){
    I M=1;for(I j=0;j<t+(p==2?1:0);j++)M*=p;I F=A*B,d=dA*dB;
    if(F%M || F%std::abs(d) || kronecker(d,c)!=-1 || std::gcd(c,F)!=1)throw std::runtime_error("bad direct parameters");
    I invc=inverse(c%F,F),sum=0;std::vector<I> inv(M);
    for(I a=1;a<M;a++)if(a%p)inv[a]=inverse(a,M);
    std::vector<int8_t> chars(std::abs(d));for(I a=0;a<std::abs(d);a++)chars[a]=kronecker(d,a);
    for(I a=1;a<F;a++)if(a%p){
        I ch=chars[a%std::abs(d)];if(!ch)continue;
        I ap=mul(invc,a,F),num=a-c*ap;if(num%F)throw std::runtime_error("bad measure quotient");
        I w=c-1+2*(num/F);if(p==2)w/=2;
        sum=mod(sum+mul(ch*w,inv[a%M],M),M);
    }
    sum=mod(-sum,M);if(p==2){if(sum%2)throw std::runtime_error("nonintegral L2");return sum/2;}
    return mul(sum,inverse(4%M,M),M);
}
int main(int argc,char** argv){I p,t,A,B,dA,dB,c;while(std::cin>>p>>t>>A>>B>>dA>>dB>>c)std::cout<<(argc>1&&std::string(argv[1])=="direct"?direct(p,t,A,B,dA,dB,c):measure(p,t,A,B,dA,dB,c))<<std::endl;}
