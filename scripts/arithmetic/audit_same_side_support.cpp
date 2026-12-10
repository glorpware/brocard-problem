// Independent audit for T4: quadratic principal-unit maps, successive
// congruence intersections, and determinant certificates for an exponent box.
// This program does not read the discrete logarithms, bases, or output of
// same_side_support_lattice.cpp. All verification uses exact GMP integers.
// Build: g++ -O3 -std=c++17 audit_same_side_support.cpp -lgmpxx -lgmp -o audit
#include <algorithm>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Z = mpz_class;

Z mod(const Z &a, const Z &m) {
  Z r;
  mpz_mod(r.get_mpz_t(), a.get_mpz_t(), m.get_mpz_t());
  return r;
}

Z power(unsigned long p, unsigned long k) {
  Z r;
  mpz_ui_pow_ui(r.get_mpz_t(), p, k);
  return r;
}

Z gcd(const Z &a, const Z &b) {
  Z r;
  mpz_gcd(r.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
  return r;
}

void require(bool ok, const char *message) {
  if (!ok)
    throw std::runtime_error(message);
}

unsigned long factorial_depth(unsigned long n, unsigned long p) {
  unsigned long v = 0;
  while ((n /= p) != 0)
    v += n;
  return v;
}

struct Row { Z x, y; };
struct Basis { Row u, v; };

Z dot(const Row &u, const Row &v) { return u.x * v.x + u.y * v.y; }
Z det(const Basis &b) { return b.u.x * b.v.y - b.u.y * b.v.x; }

// Intersect a full rank lattice with c*x+d*y=0 modulo m. For coefficients
// f,g on the present basis, g1=gcd(f,m), g2=gcd(g,g1), the new second
// coefficient is a multiple of g1/g2. The remaining invertible congruence
// determines its first coefficient modulo m/g1. No unit assumption is used.
void intersect(Basis &b, const Z &c, const Z &d, const Z &m) {
  const Z f = mod(c * b.u.x + d * b.u.y, m);
  const Z g = mod(c * b.v.x + d * b.v.y, m);
  const Z g1 = gcd(f, m), g2 = gcd(g, g1);
  const Z width = m / g1, step = g1 / g2;
  Z slope = 0;
  if (width != 1) {
    Z inverse;
    const Z reduced = f / g1;
    require(mpz_invert(inverse.get_mpz_t(), reduced.get_mpz_t(),
                       width.get_mpz_t()) != 0, "noninvertible quotient");
    slope = mod(-(g * step / g1) * inverse, width);
  }
  const Row old = b.u;
  b.u = {width * old.x, width * old.y};
  b.v = {slope * old.x + step * b.v.x,
         slope * old.y + step * b.v.y};
}

// A basis finder only: correctness of the final exclusion does not depend
// on the shortest-vector theorem. The determinant and row bounds below are
// the certificate. Every operation here is unimodular.
void shorten(Basis &b) {
  for (;;) {
    if (dot(b.u, b.u) > dot(b.v, b.v))
      std::swap(b.u, b.v);
    const Z norm = dot(b.u, b.u), product = dot(b.u, b.v);
    require(norm > 0, "zero row");
    if (2 * abs(product) <= norm)
      return;
    Z quotient;
    const Z numerator = 2 * product + norm, denominator = 2 * norm;
    mpz_fdiv_q(quotient.get_mpz_t(), numerator.get_mpz_t(),
               denominator.get_mpz_t());
    b.v.x -= quotient * b.u.x;
    b.v.y -= quotient * b.u.y;
  }
}

struct Place {
  unsigned long p;
  Z index, e, exponent, modulus;
};

Place place(unsigned long p, unsigned long h) {
  const unsigned long k = std::max(p == 2 ? 3UL : 1UL, (h + 1) / 2);
  const Z e = power(p, k), index = power(p, h);
  // Odd r raised to 2^(k-2) lies in 1+2^k; a 3-adic unit raised to
  // 2*3^(k-1) lies in 1+3^k. Both statements follow from elementary LTE.
  const Z exponent = p == 2 ? power(2, k - 2) : 2 * power(3, k - 1);
  require(mod(e * e, index) == 0, "insufficient linearization precision");
  return {p, index, e, exponent, e * index};
}

Z coefficient(unsigned long r, const Place &v) {
  Z raised;
  const Z base = r;
  mpz_powm(raised.get_mpz_t(), base.get_mpz_t(), v.exponent.get_mpz_t(),
           v.modulus.get_mpz_t());
  require(mod(raised - 1, v.e) == 0, "power misses principal subgroup");
  const Z w = (raised - 1) / v.e;
  // On 1+e*w these are additive modulo index. The identities leave only
  // multiples of e^2 (or e^3/2 at 2); index divides each such error.
  if (v.p == 2)
    return mod(w - (v.e / 2) * w * w, v.index);
  return mod(2 * w - v.e * w * w, v.index);
}

// Trial division, independently of the sieve in the primary verifier.
std::vector<unsigned long> primes(unsigned long limit) {
  std::vector<unsigned long> all;
  for (unsigned long p = 2; p <= limit; ++p) {
    bool is_prime = true;
    for (auto q : all) {
      if (q > p / q)
        break;
      if (p % q == 0) { is_prime = false; break; }
    }
    if (is_prime)
      all.push_back(p);
  }
  if (all.size() < 2)
    return {};
  return {all.begin() + 2, all.end()};
}

void self_check() {
  // Check both polynomial homomorphisms against direct multiplication.
  for (auto p : {2UL, 3UL}) {
    const auto v = place(p, 7);
    for (unsigned long x = 1; x <= 40; ++x)
      for (unsigned long y = 1; y <= 40; ++y) {
        if (x % p == 0 || y % p == 0)
          continue;
        require(mod(coefficient(x * y, v) - coefficient(x, v)
                    - coefficient(y, v), v.index) == 0,
                "principal-unit homomorphism check failed");
      }
  }
  // Validate successive intersections by enumerating small signed vectors,
  // including zero and nonunit congruence coefficients.
  for (long a = 0; a < 8; ++a)
    for (long b = 0; b < 8; ++b) {
      Basis lattice{{1, 0}, {0, 1}};
      intersect(lattice, a, b, 8);
      intersect(lattice, b + 1, a + 2, 9);
      const Z determinant = abs(det(lattice));
      for (long x = -10; x <= 10; ++x)
        for (long y = -10; y <= 10; ++y) {
          const bool congruent = (a * x + b * y) % 8 == 0 &&
                                ((b + 1) * x + (a + 2) * y) % 9 == 0;
          const bool member = mod(Z(x) * lattice.v.y - Z(y) * lattice.v.x,
                                  determinant) == 0 &&
                              mod(lattice.u.x * y - lattice.u.y * x,
                                  determinant) == 0;
          require(congruent == member, "intersection membership check failed");
        }
    }
}

int main(int argc, char **argv) {
  try {
    if (argc > 4)
      throw std::runtime_error("usage: audit [prime-limit [start-n [exponent-bits]]]");
    const unsigned long limit = argc > 1 ? std::stoul(argv[1]) : 10000;
    const unsigned long start = argc > 2 ? std::stoul(argv[2]) : 100;
    const unsigned long bits = argc > 3 ? std::stoul(argv[3]) : 66;
    require(limit >= 7 && start >= 8 && bits > 0 && bits <= 1024,
            "invalid bounds");
    self_check();
    const unsigned long A = factorial_depth(start, 2) - 2;
    const unsigned long B = factorial_depth(start, 3);
    require(A >= 3 && B >= 2, "insufficient prescribed depths");
    const auto v2 = place(2, A - 2), v3 = place(3, B - 1);
    const Z E = power(2, bits), M = v2.index * v3.index;
    const auto ps = primes(limit);
    std::vector<Z> c2, c3;
    for (auto p : ps) {
      c2.push_back(coefficient(p, v2));
      c3.push_back(coefficient(p, v3));
    }
    std::uint64_t count = 0, failures = 0;
    Z min_num = 0, min_den = 1, min_length = 0;
    unsigned long worst_p = 0, worst_q = 0;
    // Reverse pair order to keep enumeration independent of the primary scan.
    for (std::size_t j = ps.size(); j-- > 1;) {
      for (std::size_t i = j; i-- > 0;) {
        Basis lattice{{1, 0}, {0, 1}};
        intersect(lattice, c3[i], c3[j], v3.index);
        intersect(lattice, c2[i], c2[j], v2.index);
        const Z expected = abs(det(lattice));
        shorten(lattice);
        const Z determinant = abs(det(lattice));
        require(determinant == expected && mod(M, determinant) == 0,
                "determinant changed or impossible index");
        for (const Row &row : {lattice.u, lattice.v}) {
          require(mod(c2[i] * row.x + c2[j] * row.y, v2.index) == 0 &&
                  mod(c3[i] * row.x + c3[j] * row.y, v3.index) == 0,
                  "row misses necessary congruences");
        }
        const Z row_u = abs(lattice.u.x) + abs(lattice.u.y);
        const Z row_v = abs(lattice.v.x) + abs(lattice.v.y);
        const Z budget = E * std::max(row_u, row_v);
        if (budget >= determinant)
          ++failures;
        if (count == 0 || determinant * min_den < min_num * budget) {
          min_num = determinant;
          min_den = budget;
          worst_p = ps[i]; worst_q = ps[j];
        }
        const Z length = dot(lattice.u, lattice.u);
        if (count == 0 || length < min_length)
          min_length = length;
        ++count;
      }
    }
    require(count == ps.size() * (ps.size() - 1) / 2,
            "pair count does not match prime table");
    const Z common = gcd(min_num, min_den);
    min_num /= common; min_den /= common;
    std::cout << "{\n  \"method\": \"quadratic-maps-intersections-determinants\",\n"
              << "  \"prime_limit\": " << limit << ",\n"
              << "  \"start_n\": " << start << ",\n"
              << "  \"depth_2\": " << A << ",\n"
              << "  \"depth_3\": " << B << ",\n"
              << "  \"exponent_bound\": \"" << E << "\",\n"
              << "  \"prime_count\": " << ps.size() << ",\n"
              << "  \"pair_count\": " << count << ",\n"
              << "  \"failed_certificates\": " << failures << ",\n"
              << "  \"minimum_squared_norm_diagnostic\": \"" << min_length << "\",\n"
              << "  \"minimum_determinant_margin\": {\"numerator\": \""
              << min_num << "\", \"denominator\": \"" << min_den << "\"},\n"
              << "  \"worst_margin_pair\": [" << worst_p << ", " << worst_q << "]\n}\n";
    return failures == 0 ? 0 : 1;
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 2;
  }
}
