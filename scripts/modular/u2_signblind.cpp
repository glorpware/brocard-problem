// g++ -O3 -std=c++17 u2_signblind.cpp -o u2sign && ./u2sign 100000 64
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using U=uint64_t;using W=__uint128_t;
struct Mod {U p, inv;Mod(U m):p(m),inv(UINT64_MAX/m){} U mul(U a,U b)const{U t=a*b,q=W(t)*inv>>64,v=t-q*p;return v>=p?v-p:v;} U pow(U a,U b)const{U r=1;while(b){if(b&1)r=mul(r,a);a=mul(a,a);b>>=1;}return r;} bool nonres(U a)const{return pow(a%p,(p-1)/2)==p-1;} };
int jac(U a,U b){int s=1;a%=b;while(a){while(!(a&1)){a>>=1;if(b%8==3||b%8==5)s=-s;}if(a%4==3&&b%4==3)s=-s;U t=b%a;b=a;a=t;}return b==1?s:0;}
bool trial(U p){for(U d=3;d*d<=p;d+=2)if(p%d==0)return false;return true;}
int main(int argc,char**argv){U N=argc>1?std::stoull(argv[1]):100000,R=argc>2?std::stoull(argv[2]):64;if(N<4||N>1000000||R<1||R>1000)throw std::invalid_argument("range");U lim=2*(N+R)+1;std::vector<bool> s(lim+1,true);for(U q=2;q*q<=lim;++q)if(s[q])for(U j=q*q;j<=lim;j+=q)s[j]=false;std::cout<<"n,p,r,side\n";U checked=0;for(U p=3;p<=lim;p+=4){if(s[p]!=trial(p))throw std::runtime_error("primality");if(!s[p])continue;U h=(p-1)/2,rr=std::min(R,h-1);if(!rr)continue;Mod mod(p);U first=h-rr,last=h+rr,f=1;for(U j=1;j<=first;++j)f=mod.mul(f,j);std::vector<U> fac(last-first+1);fac[0]=f;for(U j=first+1;j<=last;++j)fac[j-first]=mod.mul(fac[j-first-1],j);U z=1;for(U r=1;r<=rr;++r){z=mod.mul(mod.mul(z,2*r-1),(p+1)/2);U a=h-r,b=h+r;for(U side=0;side<2;++side){U n=side?b:a;if(n<4||n>N)continue;++checked;U x=fac[n-first];bool direct=mod.nonres(x+1)&&mod.nonres(p+1-x);U plus=(1+z)%p,minus=(p+1-z)%p;bool central=side?(jac(plus,p)==-1&&jac(minus,p)==-1):(jac(mod.mul(z,plus),p)==-1&&jac(mod.mul(z,(z+p-1)%p),p)==-1);if(direct!=central)throw std::runtime_error("disagreement");if(direct)std::cout<<n<<','<<p<<','<<r<<','<<(side?'U':'L')<<'\n';}}}std::cerr<<"endpoint tests="<<checked<<'\n';}
