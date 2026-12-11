// Exact weighted-prime-sum certificate for the exponent-capacity side branch.
// Build: g++ -O2 -std=c++17 scripts/arithmetic/sharp_capacity_prime_sum.cpp -o /tmp/sharp-capacity-prime-sum
// Run: /tmp/sharp-capacity-prime-sum
// No floating-point operations are used. All intervals are in units of 10^-18.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using I = __int128_t;
constexpr I SCALE = I(1000000000) * 1000000000;
struct Interval { I lo; I hi; };

I ceil_div(I a, I b) { return (a + b - 1) / b; }
std::string decimal(I x) {
    if (x == 0) return "0";
    bool neg = x < 0;
    if (neg) x = -x;
    std::string s;
    while (x) { s += char('0' + int(x % 10)); x /= 10; }
    if (neg) s += '-';
    std::reverse(s.begin(), s.end());
    return s;
}

// 2 atanh(a/b), 0<=a/b<=1/3. Twenty-five terms leave a tail
// below 2/(51*3^51*(1-1/9)) < 10^-18. Each operation rounds outwards.
Interval twice_atanh(I a, I b) {
    if (a < 0 || b <= 0 || 3*a > b) throw std::runtime_error("atanh domain");
    Interval z{a*SCALE/b, ceil_div(a*SCALE,b)};
    Interval z2{z.lo*z.lo/SCALE, ceil_div(z.hi*z.hi,SCALE)};
    Interval power=z, sum{0,0};
    for (int j=0;j<25;++j) {
        sum.lo += power.lo/(2*j+1);
        sum.hi += ceil_div(power.hi,2*j+1);
        power={power.lo*z2.lo/SCALE,ceil_div(power.hi*z2.hi,SCALE)};
    }
    return {2*sum.lo,2*sum.hi+1};
}

Interval log_integer(std::uint64_t n) {
    if (!n) throw std::runtime_error("log domain");
    unsigned k=0; std::uint64_t b=1;
    while (b<=n/2) { b*=2; ++k; }
    static const Interval ln2=twice_atanh(1,3);
    Interval r=twice_atanh(I(n-b),I(n+b));
    return {k*ln2.lo+r.lo,k*ln2.hi+r.hi};
}

int main() {
    constexpr int start=34000, stop=3600000;
    std::vector<bool> composite(stop+1,false);
    for (int p=2;p<=stop/p;++p) if (!composite[p])
        for (int j=p*p;j<=stop;j+=p) composite[j]=true;
    I sum_lo=0,sum_hi=0,theta_lo=0,theta_hi=0;
    Interval failed_theta{0,0};
    I min_lo=SCALE,min_hi=SCALE;
    int min_at=0, endpoint_count=0, prime_count=0;
    const I shift=57721*(SCALE/100000);
    auto check_endpoint=[&](int x) {
        Interval lx=log_integer(x);
        I lo=sum_lo-lx.hi+shift, hi=sum_hi-lx.lo+shift;
        if (lo<=0) throw std::runtime_error("nonpositive certified margin");
        if (lo<min_lo) { min_lo=lo; min_hi=hi; min_at=x; }
        ++endpoint_count;
    };
    // At p the left limit is the worse value: S is constant between primes.
    // At start we include all primes <=start (start itself is composite).
    for (int p=2;p<=stop;++p) if (!composite[p]) {
        if (p>start) check_endpoint(p);
        if (p==40751) failed_theta={theta_lo,theta_hi};
        Interval lp=log_integer(p);
        sum_lo+=lp.lo/(p-1); sum_hi+=ceil_div(lp.hi,p-1);
        theta_lo+=lp.lo; theta_hi+=lp.hi;
        ++prime_count;
    }
    check_endpoint(stop);
    if (1000*failed_theta.hi>=993*I(40751)*SCALE)
        throw std::runtime_error("missing counterexample to theta >= .993 x");
    // The first right-limit interval starts at start; its right endpoint
    // is checked above and its margin is smaller than the margin at start.
    std::cout << "{\n"
      << "  \"method\": \"Eratosthenes; outward fixed-point atanh intervals\",\n"
      << "  \"range\": [" << start << ", " << stop << "],\n"
      << "  \"scale\": \"" << decimal(SCALE) << "\",\n"
      << "  \"prime_count\": " << prime_count << ",\n"
      << "  \"endpoints_checked\": " << endpoint_count << ",\n"
      << "  \"minimum_left_endpoint\": " << min_at << ",\n"
      << "  \"minimum_margin_scaled\": [\"" << decimal(min_lo) << "\", \"" << decimal(min_hi) << "\"],\n"
      << "  \"final_sum_scaled\": [\"" << decimal(sum_lo) << "\", \"" << decimal(sum_hi) << "\"],\n"
      << "  \"theta_left_at_40751_scaled\": [\"" << decimal(failed_theta.lo) << "\", \"" << decimal(failed_theta.hi) << "\"],\n"
      << "  \"failed_shortcut\": \"theta(40751-) < 0.993 * 40751; a uniform lower bound 0.993x from x=34000 is false\",\n"
      << "  \"assertion\": \"S(x) > log(x) - 57721/100000 throughout the real interval\"\n"
      << "}\n";
}
