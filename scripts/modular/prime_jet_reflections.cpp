// Full triangular check at all odd primes 3 <= p <= 100000 and 0 <= n < p.
// g++ -O3 -std=c++17 scripts/modular/prime_jet_reflections.cpp -o /tmp/jetreflect
// /tmp/jetreflect 100000 > docs/data/u-prime-reflections-100000.json
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <tuple>
#include <vector>

using U = std::uint64_t;
using Row = std::tuple<U, U, U, U, U>;
using Rows = std::vector<Row>;

struct Result {
    U prime_count = 0, total = 0, singular = 0, odd_singular = 0;
    Rows lifted, resonant;
};

// A: direct products in increasing n, then compare the two actual digits.
static Result direct(U limit) {
    Result out;
    std::vector<bool> sieve(limit + 1, true);
    for (U p = 2; p * p <= limit; ++p)
        if (sieve[p])
            for (U j = p * p; j <= limit; j += p) sieve[j] = false;
    for (U p = 3; p <= limit; p += 2) {
        if (!sieve[p]) continue;
        ++out.prime_count;
        out.total += p;
        const U m = p * p;
        std::vector<U> values(p, 1);
        for (U n = 1; n < p; ++n) values[n] = values[n - 1] * n % m;
        for (U n = 0; n < p; ++n) {
            if ((values[n] + 1) % p) continue;
            ++out.singular;
            const U k = p - 1 - n, a = (values[n] + 1) % m, b = (values[k] + 1) % m;
            if (!a) out.lifted.emplace_back(p, n, k, a, b);
            if (n % 2) {
                ++out.odd_singular;
                if (b % p) throw std::runtime_error("odd mirror missing");
                if ((a + b) % m == 0) out.resonant.emplace_back(p, n, k, a, b);
            }
        }
    }
    return out;
}

// B: trial division, backward Wilson factorial, and complementary products
// with their derivatives. At a singular row T=1 mod p, so H_k=-T' mod p.
static Result complementary(U limit) {
    Result out;
    for (U p = 3; p <= limit; p += 2) {
        bool prime = true;
        for (U d = 3; d * d <= p; d += 2)
            if (p % d == 0) { prime = false; break; }
        if (!prime) continue;
        ++out.prime_count;
        const U m = p * p;
        U full = 1;
        for (U i = p - 1; i > 0; --i) full = full * i % m;
        if ((full + 1) % p) throw std::runtime_error("Wilson congruence");
        const U w = ((full + 1) / p) % p;
        U tail = 1, derivative = 0;
        for (U k = 0; k < p; ++k) {
            ++out.total;
            const U n = p - 1 - k;
            if (tail % p == 1) {
                ++out.singular;
                const U a = (full + tail) % m; // T=1 mod p, p|a, so a/T=a mod p².
                if (n % 2) ++out.odd_singular;
                const bool resonant = n % 2 && (w + derivative) % p == 0;
                if (!a || resonant) {
                    U mirror = 1;
                    for (U j = k; j > 0; --j) mirror = mirror * j % m;
                    const U b = (mirror + 1) % m;
                    if (!a) out.lifted.emplace_back(p, n, k, a, b);
                    if (resonant) out.resonant.emplace_back(p, n, k, a, b);
                }
            }
            derivative = ((p - k - 1) * derivative + tail) % p;
            tail = tail * (p - k - 1) % m;
        }
    }
    std::sort(out.lifted.begin(), out.lifted.end());
    std::sort(out.resonant.begin(), out.resonant.end());
    return out;
}

static void write_rows(const Rows &rows) {
    bool comma = false;
    std::cout << "[";
    for (auto [p, n, k, a, b] : rows) {
        if (comma) std::cout << ",";
        comma = true;
        std::cout << "\n    {\"p\":" << p << ",\"n\":" << n << ",\"k\":" << k
                  << ",\"F_n_mod_p_squared\":" << a << ",\"F_k_mod_p_squared\":" << b << "}";
    }
    std::cout << "\n  ]";
}

int main(int argc, char **argv) {
    const U limit = argc > 1 ? std::stoull(argv[1]) : 100000;
    if (limit < 3 || limit > 100000) throw std::invalid_argument("3 <= limit <= 100000");
    const Result a = direct(limit), b = complementary(limit);
    if (a.prime_count != b.prime_count || a.total != b.total || a.singular != b.singular ||
        a.odd_singular != b.odd_singular || a.lifted != b.lifted || a.resonant != b.resonant)
        throw std::runtime_error("methods disagree");
    std::cout << "{\n  \"minimum_prime\":3,\n  \"maximum_prime\":" << limit
              << ",\n  \"prime_count\":" << a.prime_count << ",\n  \"index_pairs\":" << a.total
              << ",\n  \"singular_rows\":" << a.singular << ",\n  \"odd_singular_rows\":" << a.odd_singular
              << ",\n  \"lifted_rows\":";
    write_rows(a.lifted);
    std::cout << ",\n  \"odd_resonant_rows\":";
    write_rows(a.resonant);
    std::cout << "\n}\n";
}
