// Approximate Gram-Schmidt LLL for candidate discovery only. The resulting
// integer coefficients must be certified by exact polynomial bounds.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <algorithm>
using Z=mpz_class; using Q=mpf_class;
using Vec=std::vector<Z>; using RVec=std::vector<Q>;
Q dot(const RVec&a,const RVec&b){Q r=0;for(size_t i=0;i<a.size();++i)r+=a[i]*b[i];return r;}
Z nearest(const Q&x){Q y=x+Q(0.5); Z z;mpz_set_f(z.get_mpz_t(),y.get_mpf_t());if(y<0&&Q(z)>y)--z;return z;}
int main(int argc,char**argv){
 size_t n,w;if(!(std::cin>>n>>w)||n<1||w<n)return 2;
 std::vector<Vec>b(n,Vec(w));size_t bits=0;for(auto&row:b)for(auto&x:row){if(!(std::cin>>x))return 2;bits=std::max(bits,mpz_sizeinbase(x.get_mpz_t(),2));}
 mpf_set_default_prec(argc>1?std::stoul(argv[1]):std::max<size_t>(4096,4*bits));
 std::vector<RVec> mu(n,RVec(n)),star(n,RVec(w));std::vector<Q> norm(n);
 for(size_t i=0;i<n;++i){for(size_t h=0;h<w;++h)star[i][h]=Q(b[i][h]);
 for(size_t j=0;j<i;++j){mu[i][j]=dot(star[i],star[j])/norm[j];for(size_t h=0;h<w;++h)star[i][h]-=mu[i][j]*star[j][h];}
 norm[i]=dot(star[i],star[i]);if(norm[i]<=0)throw std::runtime_error("dependent rows");}
 auto reduce=[&](size_t k,size_t j){Z r=nearest(mu[k][j]);if(r==0)return;for(size_t h=0;h<w;++h)b[k][h]-=r*b[j][h];for(size_t i=0;i<j;++i)mu[k][i]-=Q(r)*mu[j][i];mu[k][j]-=Q(r);};
 size_t k=1,steps=0;while(k<n){if(++steps>200000)return 3;reduce(k,k-1);Q old=mu[k][k-1];if(norm[k]>=(Q(0.75)-old*old)*norm[k-1]){for(size_t j=k-1;j>0;--j)reduce(k,j-1);++k;continue;}
 Q prev=norm[k-1], alpha=norm[k]+old*old*prev;if(alpha<=0)return 4;Q now=old*prev/alpha;
 norm[k]=norm[k]*prev/alpha;norm[k-1]=alpha;mu[k][k-1]=now;
 std::swap(b[k],b[k-1]);for(size_t j=0;j+1<k;++j)std::swap(mu[k][j],mu[k-1][j]);
 for(size_t i=k+1;i<n;++i){Q x=mu[i][k];mu[i][k]=mu[i][k-1]-old*x;mu[i][k-1]=x+now*mu[i][k];}
 k=std::max<size_t>(1,k-1);}
 for(auto&row:b){for(size_t i=0;i<w;++i)std::cout<<(i?" ":"")<<row[i];std::cout<<'\n';}
}
