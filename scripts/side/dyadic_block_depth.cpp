// Exact capped maximum signed 2-adic depth of nonempty odd factorial blocks.
// Build: g++ -std=c++20 -O3 -Wall -Wextra -pedantic dyadic_block_depth.cpp -o depth
// Run: ./depth 180 > dyadic-block-depth.csv
// Unsigned 64-bit arithmetic is intentionally modulo 2^64.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

namespace {
using U = std::uint64_t;
using V = std::vector<U>;
constexpr int bits = 64;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}
U mask(int k) { return k == bits ? ~U{0} : (U{1} << k) - 1; }
U power(U x, U k) {
    U ans = 1;
    while (k) {
        if (k & 1) ans *= x;
        x *= x;
        k >>= 1;
    }
    return ans;
}
U normalize(U x) { return (x & 3) == 1 ? x : U{0} - x; }
U inverse(U x) {
    // Newton lifting doubles the number of correct low bits each time.
    U y = 1;
    for (int i = 0; i < 6; ++i) y *= 2 - x*y;
    require(x*y == 1, "bad inverse");
    return y;
}
U reverse_bits(U x) {
    x = ((x & 0x5555555555555555ULL) << 1) | ((x >> 1) & 0x5555555555555555ULL);
    x = ((x & 0x3333333333333333ULL) << 2) | ((x >> 2) & 0x3333333333333333ULL);
    x = ((x & 0x0f0f0f0f0f0f0f0fULL) << 4) | ((x >> 4) & 0x0f0f0f0f0f0f0f0fULL);
    x = ((x & 0x00ff00ff00ff00ffULL) << 8) | ((x >> 8) & 0x00ff00ff00ff00ffULL);
    x = ((x & 0x0000ffff0000ffffULL) << 16) | ((x >> 16) & 0x0000ffff0000ffffULL);
    return (x << 32) | (x >> 32);
}
std::vector<int> primes(int n) {
    std::vector<bool> marked(n + 1, false);
    std::vector<int> ps;
    for (int p = 2; p <= n; ++p) if (!marked[p]) {
        ps.push_back(p);
        for (int j = p + p; j <= n; j += p) marked[j] = true;
    }
    return ps;
}
int legendre(int n, int p) {
    int e = 0;
    while (n) { n /= p; e += n; }
    return e;
}
V subset_products(const V& blocks, std::size_t first, std::size_t last, bool inv) {
    V values{1};
    values.reserve(std::size_t{1} << (last-first));
    for (std::size_t i = first; i < last; ++i) {
        const U b = inv ? inverse(blocks[i]) : blocks[i];
        const std::size_t old = values.size();
        for (std::size_t j = 0; j < old; ++j) values.push_back(values[j]*b);
    }
    return values;
}
int product_depth(int n, const std::vector<int>& ps) {
    const int cap = std::min(legendre(n, 2)-2, bits);
    if (cap < 3) return cap;
    V blocks;
    for (const int p : ps) if (p > 2 && p <= n)
        blocks.push_back(normalize(power(static_cast<U>(p), legendre(n,p))));
    const auto half = blocks.size()/2;
    auto left = subset_products(blocks, 0, half, false);
    auto right = subset_products(blocks, half, blocks.size(), true);
    // Handle empty-left/nonempty-right separately, then remove empty-left.
    int best = 2;
    for (std::size_t j = 1; j < right.size(); ++j)
        best = std::max(best, std::min(cap, std::countr_zero(right[j]-1)));
    left.erase(left.begin());
    for (auto& x : left) x = reverse_bits(x);
    for (auto& x : right) x = reverse_bits(x);
    std::sort(left.begin(),left.end());
    std::sort(right.begin(),right.end());
    // A maximal common prefix between different colors occurs at a
    // consecutive different-color pair in their sorted merge.
    std::size_t i=0, j=0;
    U prev=0;
    int color=-1;
    while (i<left.size() || j<right.size()) {
        const bool from_left = j==right.size() || (i<left.size() && left[i]<=right[j]);
        const U now = from_left ? left[i++] : right[j++];
        const int next_color=from_left ? 0 : 1;
        if (color>=0 && color!=next_color)
            best = std::max(best,std::min(cap,std::countl_zero(now^prev)));
        prev=now; color=next_color;
    }
    return best;
}
U discrete_log(U odd, int cap) {
    // 5^(2^i)-1 has valuation i+2; lift successive bits uniquely.
    const U target = odd % 4 == 1 ? odd : -odd;
    U exponent=0, current=1, step=5;
    for (int i=0; i<cap-2; ++i) {
        if (((target^current) & (U{1}<<(i+2))) != 0) {
            exponent |= U{1}<<i;
            current *= step;
        }
        require(((target^current)&mask(i+3))==0,"log bit mismatch");
        step *= step;
    }
    require((power(5,exponent)&mask(cap))==(target&mask(cap)),"bad log");
    return exponent;
}
V subset_sums(const V& weights, std::size_t first, std::size_t last) {
    V values{0};
    values.reserve(std::size_t{1}<<(last-first));
    for (std::size_t i=first;i<last;++i) {
        auto old=values.size();
        for (std::size_t j=0;j<old;++j) values.push_back(values[j]+weights[i]);
    }
    return values;
}
bool sum_hit(const V& left, const V& right, int k) {
    const U low=mask(k);
    std::unordered_set<U> seen;
    seen.reserve(left.size());
    for (std::size_t i=1;i<left.size();++i) seen.insert(left[i]&low);
    for (std::size_t j=0;j<right.size();++j) {
        const U r=right[j]&low;
        if ((j>0 && r==0) || seen.contains((-r)&low)) return true;
    }
    return false;
}
void increment(int n, std::vector<int>& es) {
    // Independent trial factorization of successive factorial multipliers.
    for (int p=2;p<=n/p;++p) while(n%p==0) {++es[p];n/=p;}
    if(n>1)++es[n];
}
int log_depth(const std::vector<int>& es) {
    const int cap=std::min(es[2]-2,bits);
    if(cap<3)return cap;
    V weights;
    for(std::size_t p=3;p<es.size();++p) if(es[p])
        weights.push_back(discrete_log(power(p,es[p]),cap));
    // Interleave rather than use the contiguous partition of method A.
    V interleaved;
    for(std::size_t j=0;j<weights.size();j+=2) interleaved.push_back(weights[j]);
    const auto half=interleaved.size();
    for(std::size_t j=1;j<weights.size();j+=2) interleaved.push_back(weights[j]);
    const auto left=subset_sums(interleaved,0,half);
    const auto right=subset_sums(interleaved,half,interleaved.size());
    int lo=0,hi=cap-2;
    while(lo<hi) {
        const int mid=(lo+hi+1)/2;
        if(sum_hit(left,right,mid))lo=mid;else hi=mid-1;
    }
    return lo+2;
}
} // namespace

int main(int argc,char** argv) {
    try {
        std::size_t end=0;
        const int limit=argc==2?std::stoi(argv[1],&end):0;
        require(argc==2&&end==std::string(argv[1]).size()&&limit>=4&&limit<=200,"limit must be in [4,200]");
        const auto ps=primes(limit);
        std::vector<int> exponents(limit+1,0);
        std::cout<<"n,e,odd_blocks,cap,max_depth,excluded_by_modulus\n";
        for(int n=2;n<=limit;++n) {
            increment(n,exponents);
            if(n<4)continue;
            for(int p:ps)if(p<=n)require(exponents[p]==legendre(n,p),"factorial valuations differ");
            const int e=exponents[2]-2,cap=std::min(e,bits);
            const int a=product_depth(n,ps),b=log_depth(exponents);
            require(a==b,"two maximum depth methods disagree");
            const auto k=std::upper_bound(ps.begin(),ps.end(),n)-ps.begin()-1;
            // If a==cap<e, report no exclusion, not a full-modulus hit.
            std::cout<<n<<','<<e<<','<<k<<','<<cap<<','<<a<<','<<(a<cap?1:0)<<std::endl;
        }
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
