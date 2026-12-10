#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using U=uint64_t; using W=__uint128_t;
using Row=std::array<U,7>;
U mul(U a,U b,U m){return W(a)*b%m;}
U power(U a,U b,U m){U r=1;while(b){if(b&1)r=mul(r,a,m);a=mul(a,a,m);b>>=1;}return r;}
U sub(U a,U b,U m){return a>=b?a-b:m+a-b;}
struct Mod { U m, inv; Mod(U mm):m(mm),inv(UINT64_MAX/mm){} U times(U a,U b)const{U t=a*b,q=W(t)*inv>>64,v=t-q*m;return v>=m?v-m:v;} };
std::vector<U> primes(U N){std::vector<bool> s(N+1,true);for(U i=2;i*i<=N;++i)if(s[i])for(U j=i*i;j<=N;j+=i)s[j]=false;std::vector<U> out;for(U i=3;i<=N;i+=2)if(s[i])out.push_back(i);return out;}
bool trial(U p){for(U d=3;d*d<=p;d+=2)if(p%d==0)return false;return true;}
U midpoint(U B,U p,U h){U m=p*p,e=(h&1)?1:m-1,v=sub(1,mul(e,mul(B,B,m),m),m);if(v%p)throw std::runtime_error("midpoint");return v/p;}
std::array<U,2> digits(U P,U A,U r,U p,U h){U m=p*p,V=(r&1)?m-A:A,z=mul((P+V)%m,(m+1)/2,m),dz=sub(P,V,m);if(dz%p)throw std::runtime_error("difference");U S2=mul(dz/p,power(z%p,p-2,p),p),e=(h&1)?1:m-1,c=sub(mul(e,mul(z,z,m),m),1,m);if(c%p)throw std::runtime_error("c");return {S2,c/p};}
std::vector<Row> direct(U p){U h=(p-1)/2,m=p*p;Mod mod(m);std::vector<U> f(p,1);for(U n=1;n<p;++n)f[n]=mod.times(f[n-1],n);U M=midpoint(f[h],p,h);std::vector<Row> out;for(U r=0;r<=h;++r){U x=f[h-r],y=f[h+r],a=x%p,b=y%p;bool hit=a==1||a==p-1;if(hit!=(b==1||b==p-1))throw std::runtime_error("reflection");if(!hit)continue;U dx=sub(mul(x,x,m),1,m)/p,dy=sub(mul(y,y,m),1,m)/p,inv2=(p+1)/2,S2=(mul((dx+dy)%p,inv2,p)+M)%p,c=mul(sub(dy,dx,p),inv2,p);out.push_back({p,r,x,y,M,S2,c});}return out;}
std::vector<Row> central(U p){U h=(p-1)/2,m=p*p;Mod mod(m);U B=1;for(U i=1;i<=h;++i)B=mod.times(B,i);U M=midpoint(B,p,h),A=1,P=1;std::vector<Row> out;for(U r=0;r<=h;++r){U d=A%p,b=B%p;if(d==b||d==p-b){U x=mul(B,power(A,m-p-1,m),m),y=mul(B,P,m);auto ds=digits(P,A,r,p,h);out.push_back({p,r,x,y,M,ds[0],ds[1]});}if(r<h){A=mod.times(A,h-r);P=mod.times(P,h+r+1);}}return out;}
int main(int argc,char**argv){U N=argc>1?std::stoull(argv[1]):200000;if(N<3||N>1000000)throw std::invalid_argument("range");U pairs=0,pr=0;std::cout<<"p,r,x,y,M,2S,c\n";auto ps=primes(N);size_t i=0;for(U p=3;p<=N;p+=2){if(!trial(p))continue;if(i>=ps.size()||ps[i++]!=p)throw std::runtime_error("prime methods disagree");auto a=direct(p),b=central(p);if(a!=b)throw std::runtime_error("methods disagree at "+std::to_string(p));pairs+=p;++pr;for(auto &row:a){for(size_t k=0;k<row.size();++k)std::cout<<(k?",":"")<<row[k];std::cout<<'\n';}}if(i!=ps.size())throw std::runtime_error("prime count");std::cerr<<"primes="<<pr<<" pairs="<<pairs<<"\n";}
