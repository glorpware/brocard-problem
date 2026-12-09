/* Exact dual threshold scans of fundamental units of factorial fields.
 * Build: g++ -O3 -std=c++17 regulator_threshold.cpp -lgmpxx -lgmp -o regulator_threshold
 * Run: ./regulator_threshold 1000 8 > regulator_1000_8.csv
 * A uses quadratic complete quotients and the norm identity.
 * B uses rational bracket CF and direct recurrence of the norm form.
 * No claim to compute the full period if the threshold is crossed.
 */
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using Z=mpz_class;
struct Result { unsigned mask=0; unsigned long steps=0; Z trace=0; int sign=0; };
static Z root(const Z& x){ Z s; mpz_sqrt(s.get_mpz_t(),x.get_mpz_t()); return s; }
static Z power(const Z& x,unsigned e){ Z t; mpz_pow_ui(t.get_mpz_t(),x.get_mpz_t(),e); return t; }
static void record(Result &out,const Z& h,const Z& k,int q0,int sign,const std::vector<Z>& ts){
    // Unit epsilon>1 with trace 2h for sqrt(D), 2h-k for omega.
    Z tr=2*h; if(q0==2) tr-=k;
    out.trace=tr; out.sign=sign;
    for(unsigned j=0;j<ts.size();++j){ const Z& t=ts[j]; if(tr*t<=t*t+sign)out.mask|=1u<<j; }
}
static Result method_a(const Z& d,const std::vector<Z>& ts){
    const int q0=(d%4==1)?2:1;
    const Z s=root(d), B=(ts.back()+1)/(q0==2?s:2*s);
    Z P=q0==2?1:0,Q=q0,h0=0,h1=1,k0=1,k1=0;
    Result out;
    for(;;){
        const Z a=(P+s)/Q,h=a*h1+h0,k=a*k1+k0;
        ++out.steps;
        if(k>B) return out;
        h0=h1; h1=h; k0=k1; k1=k;
        P=a*Q-P; Z num=d-P*P;
        assert(num>0 && mpz_divisible_p(num.get_mpz_t(),Q.get_mpz_t()));
        Q=num/Q;
        if(Q==q0){record(out,h,k,q0,(out.steps%2)?-1:1,ts); return out;}
    }
}
static Result method_b(const Z& d,const std::vector<Z>& ts){
    const int q0=(d%4==1)?2:1;
    const Z s=root(d), B=(ts.back()+1)/(q0==2?s:2*s);
    const Z L=16*(B+1)*(B+1);
    Z N=root(d*L*L),Q=L;
    if(q0==2){N+=L;Q*=2;}
    Z h0=0,h1=1,k0=1,k1=0;
    // For f(h,k)=h^2+b*h*k+c*k^2, store f on the two
    // previous convergents and twice their bilinear inner product.
    const int b=q0==2?-1:0; Z c=-d; if(q0==2)c=(1-d)/4;
    Z f0=c,f1=1,g=b;
    Result out;
    while(Q>0){
        const Z a=N/Q,h=a*h1+h0,k=a*k1+k0;
        ++out.steps;
        if(k>B) return out;
        const Z f=a*a*f1+a*g+f0, newg=2*a*f1+g;
        if(f==1 || f==-1){
            // Confirm with the full norm polynomial as well.
            assert(h*h+b*h*k+c*k*k==f);
            record(out,h,k,q0,f.get_si(),ts);return out;
        }
        h0=h1; h1=h; k0=k1; k1=k;
        f0=f1; f1=f; g=newg;
        const Z rem=N-a*Q; N=Q;Q=rem;
    }
    return out;
}
int main(int argc,char**argv){
    const unsigned limit=argc>1?std::stoul(argv[1]):1000;
    const unsigned maxpower=argc>2?std::stoul(argv[2]):8;
    if(limit<2||maxpower<1||maxpower>16)throw std::invalid_argument("range/power");
    std::vector<unsigned> spf(limit+1),primes;
    for(unsigned i=2;i<=limit;++i)if(!spf[i]){
        primes.push_back(i);for(unsigned j=i;j<=limit;j+=i)if(!spf[j])spf[j]=i;
    }
    Z D=1,R=1;
    std::cout<<"n,mask,steps_a,steps_b,trace_a,sign_a,trace_b,sign_b\n";
    for(unsigned n=2;n<=limit;++n){
        unsigned z=n;
        while(z>1){unsigned p=spf[z];z/=p;if(mpz_divisible_ui_p(D.get_mpz_t(),p))D/=p;else D*=p;}
        if(spf[n]==n)R*=n;
        // Independent Legendre decomposition and primorial reconstruction.
        Z checkD=1,checkR=1;
        for(unsigned p:primes){if(p>n)break;unsigned t=n,e=0;while(t){t/=p;e+=t;}if(e%2)checkD*=p;checkR*=p;}
        assert(D==checkD&&R==checkR&&D>1);
        std::vector<Z> thresholds;for(unsigned e=1;e<=maxpower;++e)thresholds.push_back(power(R,e));
        const auto a=method_a(D,thresholds),b=method_b(checkD,thresholds);
        if(a.mask!=b.mask || (a.mask && (a.trace!=b.trace || a.sign!=b.sign)))throw std::runtime_error("disagreement at "+std::to_string(n));
        // Retain a trace only when the unit is within the stated threshold.
        std::cout<<n<<','<<a.mask<<','<<a.steps<<','<<b.steps<<','<<(a.mask?a.trace:Z(0))<<','<<(a.mask?a.sign:0)<<','<<(b.mask?b.trace:Z(0))<<','<<(b.mask?b.sign:0)<<'\n';
    }
}
