// Exact internal squareclass nullity census; independent arithmetic modes.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U = uint64_t;
using Row = std::vector<U>;

static bool bit(const Row& r,int i){return (r[i/64]>>(i%64))&1;}
static void flip(Row& r,int i){r[i/64]^=U(1)<<(i%64);}
static int parity(const Row& r){int s=0; for(U v:r)s^=__builtin_parityll(v);return s;}
static int weight(const Row& r){int s=0; for(U v:r)s+=__builtin_popcountll(v);return s;}
static Row intersect(const Row& a,const Row& b){Row c=a;for(size_t i=0;i<c.size();++i)c[i]&=b[i];return c;}
static void xors(Row& a,const Row& b){for(size_t i=0;i<a.size();++i)a[i]^=b[i];}
static int power(int a,int e,int p){int64_t x=a%p,y=1;while(e){if(e&1)y=y*x%p;x=x*x%p;e>>=1;}return int(y);}

int main(int argc,char** argv){
    const int N=argc>1?std::stoi(argv[1]):10000;
    const bool high=argc<=2||std::string(argv[2])=="a";
    if(N<4)throw std::runtime_error("N must be >=4");
    std::vector<int> spf(N+1),ps,index(N+1,-1);
    for(int i=2;i<=N;++i)if(!spf[i]){
        index[i]=int(ps.size());ps.push_back(i);
        for(int j=i;j<=N;j+=i)if(!spf[j])spf[j]=i;
    }
    const int R=int(ps.size()),W=(R+63)/64;
    std::vector<Row> table(R,Row(W));Row c4(W),c8(W),D(W);
    for(int i=1;i<R;++i){
        int p=ps[i];
        if(p%4==3)flip(c4,i);
        if(p%8==3||p%8==5)flip(c8,i);
        std::vector<char> sq(p);
        if(!high)for(int t=1;t<=p/2;++t)sq[int64_t(t)*t%p]=1;
        for(int j=0;j<R;++j){int a=ps[j]%p;
            if(a&&(high?power(a,(p-1)/2,p)==p-1:!sq[a]))flip(table[i],j);
        }
    }
    std::cout<<"n,r,nullity\n";
    for(int n=2;n<=N;++n){
        if(high){
            std::fill(D.begin(),D.end(),0);
            for(int i=0;i<R&&ps[i]<=n;++i){int t=n,e=0;while(t){t/=ps[i];e^=t&1;}if(e)flip(D,i);}
        }else{
            int t=n;while(t>1){int p=spf[t];flip(D,index[p]);t/=p;}
        }
        if(n<4)continue;
        int r=weight(D),rank=0;
        std::vector<Row> basis(R);
        auto add=[&](Row row){
            if(high){
                for(int w=W-1;w>=0;--w)while(row[w]){
                    int i=64*w+63-__builtin_clzll(row[w]);
                    if(basis[i].empty()){basis[i]=std::move(row);++rank;return;}
                    for(int j=0;j<=w;++j)row[j]^=basis[i][j];
                }
            }else{
                for(int w=0;w<W;++w)while(row[w]){
                    int i=64*w+__builtin_ctzll(row[w]);
                    if(basis[i].empty()){basis[i]=std::move(row);++rank;return;}
                    for(int j=w;j<W;++j)row[j]^=basis[i][j];
                }
            }
        };
        // Reverse row order in mode b, to vary pivot selection as well as arithmetic.
        int m=int(std::upper_bound(ps.begin(),ps.end(),n)-ps.begin());
        for(int k=1;k<m&&rank<r;++k){
            int i=high?k:m-k;
            Row a=intersect(table[i],D);
            int c=parity(a)^(ps[i]%4==3);
            if(bit(D,i)){if(c)flip(a,i);add(std::move(a));}
            else if(!c)add(std::move(a));
        }
        if(n>=8&&rank<r){
            Row u=intersect(D,c4),v=intersect(D,c8);
            int h1=parity(u)^1,h2=parity(v);
            if(bit(D,0)){if(h1)flip(u,0);if(h2)flip(v,0);add(u);add(v);}
            else if(!h1&&!h2){add(u);add(v);}
            else{Row a(W);if(h2)xors(a,u);if(h1)xors(a,v);add(std::move(a));}
        }
        if(rank>r)throw std::runtime_error("rank exceeds number of columns");
        std::cout<<n<<","<<r<<","<<r-rank<<"\n";
    }
}
