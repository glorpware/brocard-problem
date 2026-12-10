// Dyadic two-prime exclusion.  Build with g++ -std=c++17 -O3 -fopenmp
// mixed_depth.cpp -lgmpxx -lgmp -o mixed. Run ./mixed [prime_limit].
// Every acceptance checks two integer multipliers against the original slope.
// Truncations in the probe affect speed only.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Z = mpz_class;
using U = uint64_t;
using W = __uint128_t;
static_assert(sizeof(unsigned long) == 8);

struct Word { U l, m, h; }; // little-endian, arithmetic modulo M=2^192
static Word pack(const Z& x) {
    if (x < 0 || mpz_sizeinbase(x.get_mpz_t(), 2) > 192)
        throw std::runtime_error("coefficient overflow");
    return {mpz_getlimbn(x.get_mpz_t(), 0), mpz_getlimbn(x.get_mpz_t(), 1),
            mpz_getlimbn(x.get_mpz_t(), 2)};
}
static_assert(GMP_NUMB_BITS == 64);
static Z unpack(Word x) { return (((Z(x.h) << 64) + x.m) << 64) + x.l; }

static Word mul(Word a, Word b) {
    W x = W(a.l)*b.l;
    W y = W(a.m)*b.l + U(x>>64);
    W z = W(a.l)*b.m + U(y);
    return {U(x), U(z), U(y>>64)+U(z>>64)+a.h*b.l+a.m*b.m+a.l*b.h};
}
static Word neg(Word x) {
    return {0-x.l, 0-x.m-(x.l!=0), 0-x.h-((x.l|x.m)!=0)};
}
static Word times(Word t, W k) { return mul(t, {U(k),U(k>>64),0}); }
static bool small(Word x) { return x.h==0 && (x.m>>49)==0 && (x.m|x.l)!=0; }

// Seek positive h,k < 2^113 for which hT and -kT both have representatives
// strictly between 0 and 2^113. For |x|,|y|<=2^78, the two linear forms
// h*x+(hT mod M)*y and k*x-(-kT mod M)*y then vanish over Z.
static bool probe(Word t) {
    W h=1, k=1;
    Word a=t, b=neg(t);
    for (int round=0; round<5; ++round) {
        // Quotients of the leading limbs suggest updates to h and k.
        U u,v;
        if (U top=a.h|b.h) {
            int s=__builtin_clzll(top);
            u=a.h<<s; v=b.h<<s;
            if (s) {u|=a.m>>(64-s); v|=b.m>>(64-s);}
        } else {
            U mid=a.m|b.m;
            if (!mid) return false;
            int s=__builtin_clzll(mid);
            u=a.m<<s; v=b.m<<s;
            if (s) {u|=a.l>>(64-s); v|=b.l>>(64-s);}
        }
        constexpr U stop=U(1)<<41;
        while (u>=stop && v>=stop) {
            U j=u/v;
            u-=j*v; h+=j*k;
            if (u<stop) break;
            j=v/u;
            v-=j*u; k+=j*h;
        }
        // Reconstruct both residues exactly, even if a guess was poor
        // or a candidate multiplier wrapped modulo 2^128.
        a=times(t,h); b=neg(times(t,k));
        if (small(a) && small(b) && h && k && ((h|k)>>113)==0) return true;
    }
    return false;
}

static bool exact(Word t) {
    const Z M=Z(1)<<192, cap=Z(1)<<113, T=unpack(t);
    Z a=T,b=M-T,h=1,k=1;
    while (a>=cap || b>=cap) {
        if (a==0 || b==0) return false;
        if (a>b) { Z j=a/b; a-=j*b; h+=j*k; }
        else     { Z j=b/a; b-=j*a; k+=j*h; }
    }
    return a>0 && b>0 && h>0 && k>0 && h<cap && k<cap &&
           (h*T)%M==a && (k*T+b)%M==0;
}

struct Prime { int p; unsigned defect; Word log, inv; };

static std::vector<Prime> prepare(int limit) {
    const Z M=Z(1)<<192, order=M<<20, modulus=order<<3;
    // Digit lift 25^l = p^2 mod 2^215. The generator at digit j
    // differs from 1 by 2^(j+3) times an odd unit.
    std::vector<Z> steps;
    Z step=25;
    for (int i=0; i<212; ++i) {
        steps.push_back(step);
        step=(step*step)%modulus;
    }
    std::vector<bool> composite(limit+1);
    std::vector<Prime> result;
    for (int p=2; p<=limit; ++p) {
        if (composite[p]) continue;
        for (int j=2*p; j<=limit; j+=p) composite[j]=true;
        if (p<5) continue;
        Z target=Z(p)*p, x=1, l=0;
        for (int j=0; j<212; ++j) {
            if (mpz_tstbit(x.get_mpz_t(),j+3)!=mpz_tstbit(target.get_mpz_t(),j+3)) {
                x=x*steps[j]%modulus;
                mpz_setbit(l.get_mpz_t(),j);
            }
        }
        if (x!=target || !l) throw std::runtime_error("invalid logarithm");
        unsigned d=mpz_scan1(l.get_mpz_t(),0);
        if (d>20) throw std::runtime_error("defect exceeds reserve");
        Z odd=l>>d, inv;
        if (!mpz_invert(inv.get_mpz_t(),odd.get_mpz_t(),M.get_mpz_t()) ||
            odd*inv%M!=1) throw std::runtime_error("bad inverse");
        // Keep odd part for the second prime; shift left by the defect difference.
        result.push_back({p,d,pack(odd%M),pack(inv)});
    }
    std::stable_sort(result.begin(),result.end(),[](Prime a,Prime b){
        return a.defect<b.defect;
    });
    return result;
}

static Word scale(Word x, unsigned d) {
    if (!d) return x;
    return {x.l<<d,(x.m<<d)|(x.l>>(64-d)),(x.h<<d)|(x.m>>(64-d))};
}

int main(int argc,char** argv) {
    int limit=argc>1?std::stoi(argv[1]):1000000;
    if (limit<7 || limit>1000000 || argc>2) return 2;
    auto primes=prepare(limit);
    const int n=primes.size();
    U count=0, fallback=0, failed=0;
    #pragma omp parallel for schedule(dynamic,8) reduction(+:count,fallback,failed)
    for (int i=0; i<n; ++i) {
        const auto& p=primes[i];
        for (int j=i+1; j<n; ++j) {
            const auto& q=primes[j];
            auto t=scale(mul(p.inv,q.log),q.defect-p.defect);
            ++count;
            if (probe(t)) continue;
            ++fallback;
            if (!exact(t)) {
                ++failed;
                #pragma omp critical
                std::cerr<<"uncertified pair "<<p.p<<" "<<q.p<<"\n";
            }
        }
    }
    if (count!=U(n)*(n-1)/2) throw std::runtime_error("pair count mismatch");
    std::cout << "{\n  \"prime_limit\": " << limit << ",\n  \"prime_count\": " << n
              << ",\n  \"pairs\": " << count << ",\n  \"max_defect\": " << primes.back().defect
              << ",\n  \"log_bits\": 212,\n  \"slope_bits\": 192,\n  \"box_bits\": 78,"
              << "\n  \"fallback\": " << fallback << ",\n  \"failed\": " << failed << "\n}\n";
    return failed?1:0;
}
