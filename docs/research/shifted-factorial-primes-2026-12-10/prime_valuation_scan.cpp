#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <set>
#include <tuple>
using namespace std;
using u64=uint64_t;
int main(int argc,char**argv){
 int P=argc>1?stoi(argv[1]):50000,N=argc>2?stoi(argv[2]):10000;
 if(P<5||P>1000000||N<4||N>=P)return 2;
 vector<bool> composite(P+1); for(int i=2;i<=P/i;++i)if(!composite[i])for(int j=i*i;j<=P;j+=i)composite[j]=true;
 vector<int> first(N+1),first_simple(N+1); long long incid=0,rep=0,incidN=0,repN=0,paired=0,one=0,both=0,neither=0,checked=0,nonwilson=0,wilson=0;
 vector<pair<int,int>> repeated;
 for(int p=3;p<=P;++p)if(!composite[p]){
  u64 mod=(u64)p*p,f=1;
  vector<unsigned char> a(p),b(p);
  for(int n=1;n<p;++n){f=f*n%mod;if((f+1)%p==0)a[n]=1+(f+1==mod);}
  u64 w=f, tail=1;
  if(w+1==mod)++wilson;else ++nonwilson;
  for(int n=p-1;n>=1;--n){ // n! * tail = (p-1)!; n! == -1 iff tail == -(p-1)!
   if((w+tail)%p==0)b[n]=1+((w+tail)%mod==0);
   tail=tail*n%mod;
  }
  assert(a==b);checked+=p-1;
  for(int n=1;n<p;++n)if(a[n]){
   ++incid;if(a[n]==2){++rep;repeated.emplace_back(n,p);}
   if(n>=4&&n<=N){++incidN;if(a[n]==2)++repN;
    if(!first[n])first[n]=p;if(a[n]==1&&!first_simple[n])first_simple[n]=p;
   }
   int k=p-1-n;
   if(n%2==1&&n<k){assert(a[k]);++paired;if(a[n]==2&&a[k]==2)++both;else if(a[n]==2||a[k]==2)++one;else ++neither;}
  }
 }
 cout<<"p<= "<<P<<" n<= "<<N<<" compared "<<checked<<" entries\n";
 cout<<"all incidences "<<incid<<" repeated "<<rep<<" odd distinct reflected pairs "<<paired<<" both simple "<<neither<<" one repeated "<<one<<" both repeated "<<both<<"\n";
 cout<<"Wilson primes "<<wilson<<" non-Wilson odd primes "<<nonwilson<<"\n";
 cout<<"target incidences "<<incidN<<" repeated "<<repN<<"\n";
 for(int bound:{16,64,256,1024}){int any=0,simple=0;for(int n=4;n<=N;++n){any+=first[n]&&first[n]-n<=bound;simple+=first_simple[n]&&first_simple[n]-n<=bound;}cout<<"offset "<<bound<<" any "<<any<<" simple "<<simple<<"\n";}
 for(int bound:{2,3,5}){int any=0,simple=0;for(int n=4;n<=N;++n){any+=first[n]&&first[n]<=bound*n;simple+=first_simple[n]&&first_simple[n]<=bound*n;}cout<<"ratio "<<bound<<" any "<<any<<" simple "<<simple<<"\n";}
 int any=0,simple=0;for(int n=4;n<=N;++n){any+=first[n]!=0;simple+=first_simple[n]!=0;}cout<<"full range any "<<any<<" simple "<<simple<<"\n";
 cout<<"repeated pairs (n,p):";for(auto [n,p]:repeated)cout<<" ("<<n<<","<<p<<")";cout<<"\n";
}
