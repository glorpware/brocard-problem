// Independent reverse-prime audit using a quadratic group homomorphism
// and Gauss reduction in dimension two. Requires a 64-bit unsigned long.
// g++ -O3 -std=c++17 -fopenmp audit_sparse_neighbour_kernel.cpp -lgmpxx -lgmp
#include <algorithm>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = mpz_class;
struct Bounds {
  Integer side;
  Integer minimum_index;
};

Integer power(unsigned long p, unsigned long k) {
  Integer result;
  mpz_ui_pow_ui(result.get_mpz_t(), p, k);
  return result;
}

Integer reduction(const Integer &x, const Integer &m) {
  Integer result;
  mpz_mod(result.get_mpz_t(), x.get_mpz_t(), m.get_mpz_t());
  return result;
}

// On units 1+er, L(1+er)=2r-er² is additive modulo N whenever N|e².
// Taking (p-1)p^(k-1)-th powers puts 2 and 3 in this subgroup for e=p^k.
Integer coefficient(unsigned long base, const Integer &exponent,
                    const Integer &modulus, const Integer &e,
                    const Integer &index) {
  Integer raised, w;
  mpz_powm(raised.get_mpz_t(), Integer(base).get_mpz_t(), exponent.get_mpz_t(),
           modulus.get_mpz_t());
  --raised;
  if (!mpz_divisible_p(raised.get_mpz_t(), e.get_mpz_t()))
    throw std::runtime_error("power did not reach expected subgroup");
  mpz_divexact(w.get_mpz_t(), raised.get_mpz_t(), e.get_mpz_t());
  return reduction(w * (2 - e * w), index);
}

struct Vector {
  Integer x;
  Integer y;
};

Integer inner(const Vector &a, const Vector &b) {
  return a.x * b.x + a.y * b.y;
}

// A basis with |a|<=|b| and 2|a.b|<=|a|² has shortest squared length |a|².
Integer shortest(Vector a, Vector b) {
  Integer x = inner(a, a), y = inner(b, b);
  for (;;) {
    if (x > y) {
      std::swap(a, b);
      swap(x, y);
    }
    const Integer dot = inner(a, b);
    if (2 * abs(dot) <= x)
      return x;
    Integer twice = 2 * dot + x, denominator = 2 * x, multiple;
    mpz_fdiv_q(multiple.get_mpz_t(), twice.get_mpz_t(),
               denominator.get_mpz_t());
    b.x -= multiple * a.x;
    b.y -= multiple * a.y;
    y = inner(b, b);
  }
}

unsigned long audit_prime(unsigned long p, const Bounds &bound) {
  unsigned h = 1;
  Integer index = p;
  while (index < bound.minimum_index) {
    ++h;
    index *= p;
  }
  const unsigned k = (h + 1) / 2;
  const Integer e = power(p, k), exponent = (e / p) * (p - 1),
                modulus = e * index;
  Integer first = coefficient(2, exponent, modulus, e, index);
  Integer second = coefficient(3, exponent, modulus, e, index);
  if (first % p == 0)
    swap(first, second);
  Integer inverse;
  if (!mpz_invert(inverse.get_mpz_t(), first.get_mpz_t(), index.get_mpz_t()))
    throw std::runtime_error("both coefficients divisible by the prime");
  const Integer root = reduction(-second * inverse, index);
  if (reduction(first * root + second, index) != 0)
    throw std::runtime_error("basis column violates the linear condition");
  const Integer length2 = shortest({root, 1}, {index, 0});
  if (length2 <= 2 * bound.side * bound.side)
    throw std::runtime_error("short-vector criterion failed");
  const Integer necessary_modulus = p * index;
  return mpz_sizeinbase(necessary_modulus.get_mpz_t(), 2);
}

int main(int argc, char **argv) {
  unsigned long limit = 100000000;
  bool five = false, got_limit = false;
  for (int i = 1; i < argc; ++i) {
    const std::string arg(argv[i]);
    if (arg == "--five" && !five)
      five = true;
    else if (!got_limit &&
             arg.find_first_not_of("0123456789") == std::string::npos &&
             !arg.empty()) {
      limit = std::stoul(arg);
      got_limit = true;
    } else
      return 2;
  }
  if (limit < 5 || limit > 100000000)
    return 2;
  const Bounds bound{power(10, five ? 22 : 19), Integer(1)
                                                    << (five ? 184 : 164)};
  // The short base-prime table comes from trial division, independently
  // of the segmented sieve that uses it to enumerate odd candidates.
  std::vector<unsigned long> base;
  for (unsigned long p = 3; p * p <= limit; p += 2) {
    bool prime = true;
    for (auto q : base) {
      if (q * q > p)
        break;
      if (p % q == 0) {
        prime = false;
        break;
      }
    }
    if (prime)
      base.push_back(p);
  }
  const long span = 16384;
  unsigned long count = 0, failed = 0, maxbits = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : count, failed)     \
    reduction(max : maxbits)
  for (long block = 0; block <= static_cast<long>(limit) / span; ++block) {
    const unsigned long low = 1 + block * span,
                        high = std::min(low + span - 1, limit);
    if (low > high)
      continue;
    std::vector<bool> flags((high - low) / 2 + 1, true);
    for (auto q : base) {
      if (q * q > high)
        break;
      unsigned long first = std::max(q * q, ((low + q - 1) / q) * q);
      if (first % 2 == 0)
        first += q;
      for (auto j = first; j <= high; j += 2 * q)
        flags[(j - low) / 2] = false;
    }
    for (unsigned long p = low; p <= high; p += 2) {
      if (p < 5 || !flags[(p - low) / 2])
        continue;
      try {
        maxbits = std::max(maxbits, audit_prime(p, bound));
        ++count;
      } catch (const std::exception &e) {
        ++failed;
#pragma omp critical
        std::cerr << "at " << p << ": " << e.what() << '\n';
      }
    }
  }
  std::cout << "exponent_bound=" << bound.side << " verified=" << count
            << " failed=" << failed << " max_bits(p^(h+1))=" << maxbits << '\n';
  return failed || maxbits > (five ? 237UL : 213UL) ||
         (limit == 100000000 && count != 5761453);
}
