// Midpoint test at primes p=2n+1, p=3 mod 4.
// g++ -O3 -std=c++17 scripts/modular/prime_jet_midpoint.cpp -lgmpxx -lgmp -o /tmp/jetmid
// /tmp/jetmid 1000000 > docs/data/u-midpoint-1000000.json
//
// A: sieve, GMP accumulating remainder trees for (p-1)! mod p² and n! mod p,
//    and the Fermat quotient of 2. B: trial division and direct n! mod p².
// The independent methods must agree at every prime on the sign and jet.
#include <gmpxx.h>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Wide = __uint128_t;
using Numbers = std::vector<U>;
using Big = std::vector<mpz_class>;

static Numbers sieve(U limit) {
    std::vector<bool> prime(limit + 1, true);
    for (U p = 2; p * p <= limit; ++p)
        if (prime[p])
            for (U j = p * p; j <= limit; j += p) prime[j] = false;
    Numbers result;
    for (U p = 11; p <= limit; p += 4)
        if (prime[p]) result.push_back(p);
    return result;
}

static bool trial(U n) {
    for (U d = 3; d * d <= n; d += 2)
        if (n % d == 0) return false;
    return true;
}

// Product of leaves before each node, reduced modulo the node's modulus.
static Big accumulate(const Big &values, const Big &moduli, const mpz_class &seed) {
    if (values.size() == 1) return {seed % moduli[0]};
    Big upper_values, upper_moduli;
    for (std::size_t i = 0; i < values.size(); i += 2) {
        if (i + 1 == values.size()) {
            upper_values.push_back(values[i]);
            upper_moduli.push_back(moduli[i]);
        } else {
            upper_values.push_back(values[i] * values[i + 1]);
            upper_moduli.push_back(moduli[i] * moduli[i + 1]);
        }
    }
    const Big above = accumulate(upper_values, upper_moduli, seed);
    Big result;
    for (std::size_t i = 0; i < values.size(); ++i) {
        mpz_class residue = above[i / 2] % moduli[i];
        if (i % 2) residue = residue * (values[i - 1] % moduli[i]) % moduli[i];
        result.push_back(residue);
    }
    return result;
}

static Numbers factorial_tree(const Numbers &primes, bool half) {
    Big values, moduli;
    const auto stop = [half](U p) { return half ? (p + 1) / 2 : p; };
    mpz_class seed = 1;
    for (U j = 1; j < stop(primes[0]); ++j) seed *= j;
    for (std::size_t i = 0; i < primes.size(); ++i) {
        const U p = primes[i];
        mpz_class product = 1;
        if (i + 1 < primes.size())
            for (U j = stop(p); j < stop(primes[i + 1]); ++j) product *= j;
        values.push_back(product);
        moduli.emplace_back(half ? p : p * p);
    }
    Numbers result;
    for (const auto &r : accumulate(values, moduli, seed)) result.push_back(r.get_ui());
    return result;
}

static U power(U base, U exponent, U modulus) {
    U result = 1;
    while (exponent) {
        if (exponent & 1) result = Wide(result) * base % modulus;
        base = Wide(base) * base % modulus;
        exponent >>= 1;
    }
    return result;
}

// Direct factorial arithmetic: p<=10^6, so every product is <=p^3<2^64.
// The reciprocal approximation underestimates the quotient by at most one.
static U direct_half(U p) {
    const U modulus = p * p;
    const U inv = std::numeric_limits<U>::max() / modulus;
    U r = 1;
    for (U j = 2; j <= (p - 1) / 2; ++j) {
        const U a = r * j;
        const U q = (Wide(a) * inv) >> 64;
        r = a - q * modulus;
        if (r >= modulus) r -= modulus;
    }
    return r;
}

struct Counts {
    U tested = 0, negative = 0, positive = 0, unit_reject = 0;
    U depth_two_reject = 0, quotient_hits = 0, double_negative = 0;
    U double_positive = 0, depth_three_reject = 0;
};

static void write_counts(const Counts &x) {
    std::cout << "{\"tested\":" << x.tested << ",\"minus_one\":" << x.negative
              << ",\"plus_one\":" << x.positive << ",\"unit_reject\":" << x.unit_reject
              << ",\"valuation_one\":" << x.depth_two_reject
              << ",\"quotient_hits\":" << x.quotient_hits
              << ",\"minus_one_mod_p_squared\":" << x.double_negative
              << ",\"plus_one_mod_p_squared\":" << x.double_positive
              << ",\"additional_depth_three_reject\":" << x.depth_three_reject << "}";
}

int main(int argc, char **argv) {
    const U limit = argc > 1 ? std::stoull(argv[1]) : 1000000;
    if (limit < 11 || limit > 1000000) throw std::invalid_argument("11 <= limit <= 10^6");
    const Numbers primes = sieve(limit);
    const Numbers wilson = factorial_tree(primes, false);
    const Numbers signs = factorial_tree(primes, true);
    std::cerr << "Both accumulating remainder trees complete: " << primes.size() << " primes\n";
    std::size_t i = 0;
    Counts mod3, mod7;
    bool comma = false;
    std::cout << "{\n  \"minimum_p\":11,\n  \"maximum_p\":" << limit
              << ",\n  \"p_mod_4\":3,\n  \"combined_quotient_rows\":[";
    for (U p = 11; p <= limit; p += 4) {
        if (!trial(p)) continue;
        if (i >= primes.size() || p != primes[i]) throw std::runtime_error("prime mismatch");
        const U h = (p - 1) / 2, m = p * p;
        const U pow2 = power(2, p - 1, m);
        if ((wilson[i] + 1) % p || (pow2 - 1) % p) throw std::runtime_error("quotient");
        const U w = ((wilson[i] + 1) / p) % p;
        const U q = (pow2 - 1) / p;
        const U jet = (w + 2 * q) % p;
        const U a = direct_half(p);
        const U a2 = Wide(a) * a % m;
        if (a % p != signs[i] || (a2 + p * jet) % m != 1)
            throw std::runtime_error("independent half-factorial mismatch");
        if ((a == 1 || a == m - 1) != (jet == 0)) throw std::runtime_error("combined quotient");
        Counts &x = (p % 8 == 3 ? mod3 : mod7);
        ++x.tested;
        if (signs[i] == 1) {
            ++x.positive;
            if ((power(2, h, p) == p - 1) != (p % 8 == 3))
                throw std::runtime_error("quadratic character of 2");
            if (p % 8 == 3) ++x.unit_reject;
        } else if (signs[i] == p - 1) {
            ++x.negative;
            if (jet) ++x.depth_two_reject;
        } else throw std::runtime_error("half-factorial not a sign");
        if (!jet) {
            ++x.quotient_hits;
            if (comma) std::cout << ",";
            comma = true;
            std::cout << "\n    {\"p\":" << p << ",\"n\":" << h << ",\"W_mod_p\":" << w
                      << ",\"q2_mod_p\":" << q << ",\"half_factorial_mod_p2\":" << a;
            if (a == m - 1) {
                ++x.double_negative;
                U r = 1, s = 1;
                for (U j = 1; j <= h; ++j) r = Wide(r) * j % (p * m);
                for (U j = p - 1; j > 0; --j) s = Wide(s) * j % (p * m);
                U t = 1;
                for (U j = h + 1; j < p; ++j) t = Wide(t) * j % (p * m);
                if (Wide(r) * t % (p * m) != s) throw std::runtime_error("cubic check");
                const U unit = ((r + 1) / m) % p;
                const bool reject = unit && power(unit, h, p) == p - 1;
                if (reject) ++x.depth_three_reject;
                std::cout << ",\"factorial_plus_one_div_p2_mod_p\":" << unit
                          << ",\"rejects_at_depth_three\":" << (reject ? "true" : "false");
            } else ++x.double_positive;
            std::cout << "}";
        }
        ++i;
    }
    if (i != primes.size()) throw std::runtime_error("prime count mismatch");
    std::cout << "\n  ],\n  \"p_mod_8_3\":";
    write_counts(mod3);
    std::cout << ",\n  \"p_mod_8_7\":";
    write_counts(mod7);
    std::cout << "\n}\n";
}
