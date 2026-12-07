// Exact cubic-capacity scan by prime-specific valuation plateaus.
// Build (from root): g++ -std=c++17 -O3 scripts/arithmetic/cubic_plateaus.cpp -o /tmp/cubic_plateaus
// Run: /tmp/cubic_plateaus 10000000
#include <boost/multiprecision/cpp_int.hpp>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using I = std::int64_t;
constexpr I scale = 64;
constexpr int max_limit = 100'000'000;

// Exact floor(64 log_2 p), without floating-point operations.
I weight(int p) {
    boost::multiprecision::cpp_int x = p;
    for (int j = 0; j < 6; ++j) {
        x *= x;
    }
    return static_cast<I>(boost::multiprecision::msb(x));
}

std::vector<bool> sieve(int limit) {
    std::vector<bool> prime(static_cast<std::size_t>(limit) + 1, true);
    prime[0] = prime[1] = false;
    for (int p = 2; p <= limit / p; ++p) {
        if (prime[p]) {
            for (int k = p * p; k <= limit; k += p) {
                prime[k] = false;
            }
        }
    }
    return prime;
}

struct Result {
    std::vector<int> cube;
    std::vector<int> linear;
    std::vector<int> joint;
};

Result plateaus(int limit) {
    const auto prime = sieve(limit);
    std::vector<I> dc(static_cast<std::size_t>(limit) + 1, 0);
    std::vector<I> dd(static_cast<std::size_t>(limit) + 1, 0);
    for (int p = 2; p <= limit; ++p) {
        if (!prime[p]) {
            continue;
        }
        const I w = weight(p);
        I prev_c = 0;
        I prev_d = 0;
        // On kp <= n < (k+1)p, v_p(n!) = k + v_p(k!).
        for (int k = 1; k <= limit / p; ++k) {
            if ((k + 1) * p <= 4) {
                continue;
            }
            const int start = k * p < 4 ? 4 : k * p;
            I e = k - (p == 2 ? 2 : 0);
            for (int q = k / p; q > 0; q /= p) {
                e += q;
            }
            if (e < 0) {
                throw std::logic_error("negative normalized valuation");
            }
            // Signed contributions to the two necessary-condition margins.
            const I c = 2 * (e % 3 == 0 ? e : 0) * (w + 1) - e * w;
            const I d = e * (w + 1) - 6 * (p % 3 == 2 && e % 3 != 0 ? e : 0) * w;
            dc[start] += c - prev_c;
            dd[start] += d - prev_d;
            prev_c = c;
            prev_d = d;
        }
    }
    Result result;
    I c = scale;
    I d = 7 * scale;
    for (int n = 4; n <= limit; ++n) {
        c += dc[n];
        d += dd[n];
        if (c >= 0) {
            result.cube.push_back(n);
        }
        if (d >= 0) {
            result.linear.push_back(n);
        }
        if (c >= 0 && d >= 0) {
            result.joint.push_back(n);
        }
    }
    return result;
}
// Separate smallest-prime-factor sieve; zero marks primes, and every
// composite has a smallest factor <= sqrt(limit) <= 10000.
Result pointwise(int limit) {
    const auto size = static_cast<std::size_t>(limit) + 1;
    std::vector<std::uint16_t> spf(size, 0);
    for (int p = 2; p <= limit / p; ++p) {
        if (spf[p] == 0) {
            for (int k = p * p; k <= limit; k += p) {
                if (spf[k] == 0) {
                    spf[k] = static_cast<std::uint16_t>(p);
                }
            }
        }
    }
    std::vector<int> exps(size, 0);
    std::vector<std::uint16_t> weights(size, 0);
    I c = scale;
    I d = 7 * scale;
    Result result;
    for (int n = 2; n <= limit; ++n) {
        int k = n;
        while (k > 1) {
            const int p = spf[k] == 0 ? k : spf[k];
            int v = 0;
            do {
                k /= p;
                ++v;
            } while (k % p == 0);
            if (weights[p] == 0) {
                weights[p] = static_cast<std::uint16_t>(weight(p));
            }
            I old = exps[p];
            I next = old + v;
            exps[p] = static_cast<int>(next);
            if (p == 2 && n >= 4) {
                next -= 2;
                if (n > 4) {
                    old -= 2;
                }
            }
            const I w = weights[p];
            // Increment raw weighted valuations and the masked capacities.
            const I delta = next - old;
            c -= delta * w;
            c += 2 * ((next % 3 == 0 ? next : 0) - (old % 3 == 0 ? old : 0)) * (w + 1);
            d += delta * (w + 1);
            if (p % 3 == 2) {
                d -= 6 * ((next % 3 != 0 ? next : 0) - (old % 3 != 0 ? old : 0)) * w;
            }
        }
        if (n >= 4) {
            if (c >= 0) {
                result.cube.push_back(n);
            }
            if (d >= 0) {
                result.linear.push_back(n);
            }
            if (c >= 0 && d >= 0) {
                result.joint.push_back(n);
            }
        }
    }
    return result;
}
} // namespace

int main(int argc, char** argv) {
    try {
        std::size_t end = 0;
        const int limit = argc == 2 ? std::stoi(argv[1], &end) : 0;
        if (argc != 2 || end != std::string(argv[1]).size() || limit < 4 || limit > max_limit) {
            throw std::invalid_argument("provide one integer limit in [4,100000000]");
        }
        const auto result = plateaus(limit);
        std::cout << "plateau scan completed" << std::endl;
        const auto other = pointwise(limit);
        if (result.cube != other.cube || result.linear != other.linear || result.joint != other.joint) {
            throw std::runtime_error("independent scans disagree");
        }
        std::cout << "pointwise scan agrees" << std::endl;
        std::cout << "range 4 " << limit << '\n';
        std::cout << "cube " << result.cube.size() << " max " << (result.cube.empty() ? 0 : result.cube.back()) << '\n';
        std::cout << "linear " << result.linear.size() << '\n';
        std::cout << "both " << result.joint.size() << ":";
        for (const int n : result.joint) {
            std::cout << ' ' << n;
        }
        std::cout << '\n';
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
