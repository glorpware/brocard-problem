#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <omp.h>
using U=uint64_t;
struct Table {size_t p; std::vector<unsigned char> ok; std::vector<U> words;};
// input is a domain of offsets 0..n-1 and periodic masks, already phased.
int main(int argc,char**argv){
 U n;size_t nt;if(!(std::cin>>n>>nt)||!nt)return 2;
 std::vector<Table> ts; for(size_t i=0;i<nt;i++){size_t p;std::string s;std::cin>>p>>s;if(p<2||s.size()!=p)return 2;Table t{p,{},{}};for(char c:s){if(c!='0'&&c!='1')return 2;t.ok.push_back(c=='1');}ts.push_back(std::move(t));}
 constexpr size_t block=16384;
 size_t dense=std::min<size_t>(ts.size(),12);
 for(size_t j=0;j<dense;j++){auto&t=ts[j]; t.words.resize(block+t.p); for(size_t i=0;i<t.p;i++){U w=0; for(size_t b=0;b<64;b++)w|=U(t.ok[(64*i+b)%t.p])<<b;t.words[i]=w;}for(size_t i=t.p;i<t.words.size();i++)t.words[i]=t.words[i%t.p];}
 U nw=n/64+(n%64!=0), blocks=nw/block+(nw%block!=0); std::vector<U> survivors;
 bool wordwise=argc>1&&std::string(argv[1])=="wordwise";
 #pragma omp parallel
 {
 std::vector<U> buf(block);std::vector<U> local;
 #pragma omp for schedule(static)
 for(U bi=0;bi<blocks;bi++){
 U base=bi*block;size_t len=std::min<U>(block,nw-base);
 if(!wordwise){
 auto &t=ts[0];std::copy_n(t.words.data()+base%t.p,len,buf.data());
 for(size_t j=1;j<dense;j++){auto&t=ts[j];const U *src=t.words.data()+base%t.p;for(size_t i=0;i<len;i++)buf[i]&=src[i];}
 }else{
 std::vector<size_t> ph(dense);for(size_t j=0;j<dense;j++)ph[j]=base%ts[j].p;
 for(size_t i=0;i<len;i++){U w=~U(0);for(size_t j=0;j<dense;j++){w&=ts[j].words[ph[j]+i];if(!w)break;}buf[i]=w;}
 }
 for(size_t i=0;i<len;i++){U w=buf[i];while(w){unsigned bit=__builtin_ctzll(w);w&=w-1;U x=(base+i)*64+bit;if(x>=n)continue;bool ok=true;for(size_t j=dense;j<ts.size();j++)if(!ts[j].ok[x%ts[j].p]){ok=false;break;}if(ok)local.push_back(x);}}
 }
 #pragma omp critical
 survivors.insert(survivors.end(),local.begin(),local.end());
 }
 std::sort(survivors.begin(),survivors.end());for(U x:survivors)std::cout<<x<<'\n';std::cerr<<"covered "<<n<<" positions, "<<survivors.size()<<" survivors\n";
}
