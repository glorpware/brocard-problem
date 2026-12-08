// A6: two exact valuation scans for exclusion of Pell indices divisible by 3.
#include <boost/multiprecision/cpp_int.hpp>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using I = std::int64_t;
using boost::multiprecision::cpp_int;
constexpr int scale = 64;
constexpr int max_limit = 100'000'000;

cpp_int power64(int p) {
    cpp_int x = p;
    for (int j = 0; j < 6; ++j) x *= x;
    return x;
}
I weight(int p) {
    return static_cast<I>(boost::multiprecision::msb(power64(p)));
}
int valuation(int n, int p) {
    int e = 0;
    while (n > 0) { n /= p; e += n; }
    return e;
}
int forced(int p, int e) {
    if (p == 2) return e;
    if (p == 3) return e < 3 ? 0 : (e % 2 == 0 ? e - 2 : 1);
    return e % 2 == 0 ? 0 : e;
}

std::vector<int> plateaus(int limit) {
    std::vector<bool> prime(static_cast<std::size_t>(limit) + 1, true);
    prime[0] = prime[1] = false;
    for (int p = 2; p <= limit / p; ++p) {
        if (prime[p]) {
            for (int k = p*p; k <= limit; k += p) prime[k] = false;
        }
    }
    std::vector<I> delta(static_cast<std::size_t>(limit) + 1, 0);
    for (int p = 2; p <= limit; ++p) {
        if (!prime[p]) continue;
        I w = weight(p);
        I prev = 0;
        for (int j = 1; j <= limit/p; ++j) {
            int e = j + valuation(j,p);
            I next = 3*forced(p,e)*w - e*(w+1);
            delta[j*p] += next-prev;
            prev = next;
        }
    }
    std::vector<int> hits;
    I margin = 4*scale;
    for (int n=2; n<=limit; ++n) {
        margin += delta[n];
        if (n>=4 && valuation(n,3)>=3 && margin<0) hits.push_back(n);
    }
    return hits;
}

// Independently compute each weight by threshold bisection.  cut[w] is the
// smallest integer p with p^64 >= 2^w; it need not be prime.
std::vector<int> thresholds(int limit) {
    std::vector<int> cut;
    const int top = static_cast<int>(weight(limit));
    cpp_int target=1;
    for (int w=0; w<=top; ++w) {
        int lo=1, hi=limit;
        while (lo<hi) {
            int mid=lo+(hi-lo)/2;
            if (power64(mid)>=target) hi=mid;
            else lo=mid+1;
        }
        cut.push_back(lo);
        target *= 2;
    }
    return cut;
}

std::vector<int> pointwise(int limit) {
    const auto size=static_cast<std::size_t>(limit)+1;
    std::vector<std::uint16_t> spf(size,0);
    for (int p=2; p<=limit/p; ++p) {
        if (spf[p]==0) {
            for (int k=p*p; k<=limit; k+=p) {
                if (spf[k]==0) spf[k]=static_cast<std::uint16_t>(p);
            }
        }
    }
    std::vector<int> exps(size,0);
    std::vector<std::uint16_t> weights(size,0);
    const auto cut=thresholds(limit);
    I margin=4*scale;
    std::vector<int> hits;
    for (int n=2; n<=limit; ++n) {
        int k=n;
        while (k>1) {
            int p=spf[k]==0 ? k : spf[k];
            int v=0;
            do { k/=p; ++v; } while (k%p==0);
            if (weights[p]==0) {
                auto w=std::upper_bound(cut.begin(),cut.end(),p)-cut.begin()-1;
                weights[p]=static_cast<std::uint16_t>(w);
            }
            int old=exps[p], next=old+v;
            exps[p]=next;
            // Deliberately separate formula from the plateau helper.
            int a=0, b=0;
            if (p==2) { a=old; b=next; }
            else if (p==3) {
                if (old>=3) a=(old&1) ? 1 : old-2;
                if (next>=3) b=(next&1) ? 1 : next-2;
            } else {
                if (old&1) a=old;
                if (next&1) b=next;
            }
            I w=weights[p];
            margin += 3*(b-a)*w-v*(w+1);
        }
        if (n>=4 && exps[3]>=3 && margin<0) hits.push_back(n);
    }
    return hits;
}
} // namespace

int main(int argc, char** argv) {
    try {
        std::size_t end=0;
        int limit=argc==2 ? std::stoi(argv[1], &end) : 0;
        if (argc!=2 || end!=std::string(argv[1]).size() || limit<4 || limit>max_limit)
            throw std::invalid_argument("provide limit in [4,100000000]");
        auto first=plateaus(limit);
        std::cout << "plateau scan completed: " << first.size() << " survivors" << std::endl;
        auto second=pointwise(limit);
        if (first!=second) throw std::runtime_error("independent scans disagree");
        std::cout << "pointwise scan agrees" << std::endl;
        std::cout << "range 4 " << limit << '\n';
        std::cout << "survivors " << first.size() << ':';
        for (int n:first) std::cout << ' ' << n;
        std::cout << '\n';
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
