// Method B: full Lucas primality certificates with independent GMP arithmetic.
// Read docs/data/A8-cubic-gap-primes.tsv from stdin. No probable-prime calls.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <iostream>
#include <limits>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>

using Integer = mpz_class;

static constexpr std::array<unsigned, 17> expected_exponents = {
    30, 36, 41, 66, 189, 201, 209, 276, 353, 408, 438, 534,
    2208, 2816, 3168, 3189, 3912
};
static const std::string header =
    "m\tn\tp\tproth_base\tlucas_base\ttwo_cubic_character\texcluded"
    "\trejection_depth_bound";

static void require(bool test, const std::string& message) {
    if (!test) throw std::runtime_error(message);
}

static bool decimal(const std::string& text) {
    return !text.empty() && std::all_of(text.begin(), text.end(), [](char c) {
        return c >= '0' && c <= '9';
    });
}

static unsigned parse_unsigned(const std::string& text) {
    require(decimal(text), "expected unsigned decimal integer");
    const unsigned long value = std::stoul(text);
    require(value <= std::numeric_limits<unsigned>::max(), "unsigned integer overflow");
    return static_cast<unsigned>(value);
}

static Integer parse_integer(const std::string& text) {
    require(decimal(text), "expected positive decimal integer");
    return Integer(text, 10);
}

static Integer mod_power(Integer base, Integer exponent, const Integer& modulus) {
    Integer result = 1;
    base %= modulus;
    while (exponent > 0) {
        if ((exponent & 1) != 0) result = (result * base) % modulus;
        exponent >>= 1;
        base = (base * base) % modulus;
    }
    return result;
}

static Integer euclid(Integer a, Integer b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        Integer remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}

static void verify() {
    std::string line;
    require(bool(std::getline(std::cin, line)), "empty input");
    require(line == header, "incorrect TSV header");
    unsigned rows = 0, rejected = 0, even = 0, passing = 0;
    std::set<unsigned> seen;
    while (std::getline(std::cin, line)) {
        std::istringstream input(line);
        std::array<std::string, 8> fields;
        for (auto& field : fields) {
            require(bool(input >> field), "empty or malformed row");
        }
        std::string trailing;
        require(!(input >> trailing), "trailing token in row");
        const unsigned m = parse_unsigned(fields[0]);
        require(std::find(expected_exponents.begin(), expected_exponents.end(), m)
                != expected_exponents.end(), "unexpected exponent");
        require(seen.insert(m).second, "duplicate exponent");
        const Integer n = parse_integer(fields[1]);
        const Integer p = parse_integer(fields[2]);
        const unsigned proth_base = parse_unsigned(fields[3]);
        const unsigned lucas_base = parse_unsigned(fields[4]);
        const Integer residue = parse_integer(fields[5]);
        const unsigned excludes = parse_unsigned(fields[6]);
        require(excludes <= 1, "exclusion flag must be 0 or 1");
        const Integer two_part = Integer(1) << m;
        require(n == 3 * two_part && p == n + 1, "incorrect p or n");
        require(proth_base >= 2 && lucas_base >= 2, "invalid primality base");
        require(m >= 6 && m + 2 < 13500 && n > 100000000, "outside specified gap");

        // Full Lucas criterion: the complete prime factorization is p-1=2**m*3.
        require(mod_power(lucas_base, n, p) == 1, "failed Lucas Fermat equality");
        require(euclid(mod_power(lucas_base, n / 2, p) - 1, p) == 1,
                "failed Lucas q=2");
        require(euclid(mod_power(lucas_base, n / 3, p) - 1, p) == 1,
                "failed Lucas q=3");
        // Primality is now proved. Recalculate the independent cubic criterion.
        require(residue > 0 && residue < p, "noncanonical cubic residue");
        require(mod_power(2, n / 3, p) == residue, "different cubic residue");
        require(mod_power(residue, 3, p) == 1, "not a cube root of unity");
        require(bool(excludes) == (residue != 1), "incorrect exclusion flag");
        require(bool(excludes) == (m != 41 && m != 209), "unexpected control outcome");
        if (m % 2 == 0) {
            require(residue != 1, "even-exponent family failed");
            ++even;
        }

        // e_2(n!/4)=n-4 is forced, and this margin makes D**(m+1)>n!/4.
        const unsigned depth = m + 1;
        require((n - 4) % 3 == 2, "incorrect forced 2-adic exponent");
        require(n >= Integer(24) * depth, "failed depth margin");
        require(6 * (n - 4) * depth >= n * (6 * m + 5), "failed exponent comparison");
        if (excludes) {
            require(parse_unsigned(fields[7]) == depth, "incorrect rejection depth");
        } else {
            require(fields[7] == "-", "passing control must not claim rejection");
        }
        // Check the independently supplied Proth witness after the Lucas proof.
        require(two_part * two_part > p, "insufficient Proth 2-part");
        require(mod_power(proth_base, n / 2, p) == p - 1, "failed Proth witness");
        ++rows;
        if (excludes) ++rejected; else ++passing;
    }
    require(!std::cin.bad(), "input read failure");
    require(rows == expected_exponents.size() && seen.size() == expected_exponents.size(),
            "missing selected exponents");
    require(rejected == 15 && even == 11 && passing == 2, "incorrect coverage counts");
    std::cout << "verified " << rows << " Lucas primality certificates; "
              << rejected << " cubic exclusions; " << even
              << " even-exponent instances; " << passing << " passing controls\n";
    std::cout << "verified k=m+1 exponent margins; no rejection claimed for controls\n";
}

int main() {
    try {
        verify();
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "certificate verification failed: " << error.what() << '\n';
        return 1;
    }
}
