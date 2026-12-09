// Certify that two bounded exponents cannot produce a deep congruence
// 2^i 3^j = +/-1 at any prime between 5 and the supplied upper limit.
// Compile: g++ -O3 -std=c++17 -fopenmp sparse_neighbour_kernel.cpp -lgmpxx
// -lgmp
#include <algorithm>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = mpz_class;
const Integer target = Integer(1) << 180;
const Integer modulus_limit = Integer(1) << 260;

Integer power_mod(const Integer &base, const Integer &exponent,
                  const Integer &modulus) {
  Integer result;
  mpz_powm(result.get_mpz_t(), base.get_mpz_t(), exponent.get_mpz_t(),
           modulus.get_mpz_t());
  return result;
}

// The normalized logarithm is needed only to propose the slope. An exact
// modular power below checks that slope before it is used as a certificate.
Integer unit_log(const Integer &unit, unsigned long prime, unsigned h,
                 const Integer &order) {
  Integer delta = unit - 1;
  Integer p = prime;
  if (prime <= h + 2) {
    Integer modulus = order * order * p;
    return (power_mod(unit, order, modulus) - 1) / (order * p);
  }
  // h! clears the series denominators and is prime to p. Terms from h+1
  // on vanish modulo p^h after division by p, since p > h+2.
  Integer factorial;
  mpz_fac_ui(factorial.get_mpz_t(), h);
  Integer acc = 0;
  for (unsigned j = h; j > 0; --j) {
    acc *= delta;
    if (j % 2 == 1)
      acc += factorial / j;
    else
      acc -= factorial / j;
    mpz_mod(acc.get_mpz_t(), acc.get_mpz_t(), order.get_mpz_t());
  }
  return ((delta / p) * acc) % order;
}

// Find a basis of {(x,y): x = t*y (mod N)} by Euclidean division. If
// a point lies in the exponent box, its two integer basis coefficients
// have absolute value < 1 by the inverse determinant formula.
bool excludes_box(const Integer &order, const Integer &slope,
                  const Integer &exponent_bound) {
  Integer prev = order, cur = slope, u = 0, v = 1, quo, rem, next;
  const Integer threshold = order / (4 * exponent_bound);
  while (cur > 0 && prev > threshold) {
    mpz_fdiv_qr(quo.get_mpz_t(), rem.get_mpz_t(), prev.get_mpz_t(),
                cur.get_mpz_t());
    next = u - quo * v;
    swap(prev, cur);
    swap(cur, rem);
    swap(u, v);
    swap(v, next);
  }
  if (abs(prev * v - cur * u) != order)
    throw std::runtime_error("basis determinant");
  return (prev + abs(u)) * exponent_bound < order &&
         (cur + abs(v)) * exponent_bound < order;
}

unsigned long bit_ceiling(const Integer &n) {
  return mpz_sizeinbase(n.get_mpz_t(), 2);
}

unsigned long verify_prime(unsigned long p, const Integer &exponent_bound) {
  unsigned h = 1;
  Integer order = p;
  while (order < target) {
    order *= p;
    ++h;
  }
  const Integer modulus = order * p;
  if (modulus >= modulus_limit)
    throw std::runtime_error("modulus too large");
  Integer g, f;
  mpz_powm_ui(g.get_mpz_t(), Integer(2).get_mpz_t(), p - 1,
              modulus.get_mpz_t());
  mpz_powm_ui(f.get_mpz_t(), Integer(3).get_mpz_t(), p - 1,
              modulus.get_mpz_t());
  if ((g - 1) % (Integer(p) * p) == 0)
    swap(g, f);
  if ((g - 1) % (Integer(p) * p) == 0)
    throw std::runtime_error("no full-order base");
  Integer x = unit_log(g, p, h, order), y = unit_log(f, p, h, order), inv;
  if (!mpz_invert(inv.get_mpz_t(), x.get_mpz_t(), order.get_mpz_t()))
    throw std::runtime_error("normalized logarithm is not a unit");
  Integer slope = (y * inv) % order;
  if (power_mod(g, slope, modulus) != f)
    throw std::runtime_error("slope witness");
  // Signs and swapping coordinates preserve the symmetric exponent box.
  if (!excludes_box(order, slope, exponent_bound))
    throw std::runtime_error("box not excluded");
  return bit_ceiling(modulus);
}

int main(int argc, char **argv) {
  if (argc > 3 || (argc == 3 && std::string(argv[2]) != "--five")) {
    std::cerr << "usage: sparse_kernel [prime-limit [--five]]\n";
    return 2;
  }
  const unsigned long limit = argc >= 2 ? std::stoul(argv[1]) : 100000000;
  const Integer exponent_bound(argc == 3 ? "10000000000000000000000"
                                         : "10000000000000000000");
  if (limit < 5 || limit > 100000000)
    return 2;
  std::vector<bool> prime(limit + 1, true);
  for (unsigned long p = 2; p * p <= limit; ++p) {
    if (prime[p])
      for (unsigned long m = p * p; m <= limit; m += p)
        prime[m] = false;
  }
  std::vector<unsigned long> primes;
  for (unsigned long p = 5; p <= limit; p += 2)
    if (prime[p])
      primes.push_back(p);
  unsigned long largest_bits = 0, count = 0, failure = 0;
#pragma omp parallel for schedule(dynamic, 256) reduction(max : largest_bits)  \
    reduction(+ : count)
  for (long i = 0; i < static_cast<long>(primes.size()); ++i) {
    try {
      largest_bits =
          std::max(largest_bits, verify_prime(primes[i], exponent_bound));
      ++count;
    } catch (const std::exception &e) {
#pragma omp critical
      {
        if (!failure || primes[i] < failure)
          failure = primes[i];
        std::cerr << "at " << primes[i] << ": " << e.what() << '\n';
      }
    }
  }
  std::cout << "limit=" << limit << " primes_certified=" << count
            << " largest_modulus_bits=" << largest_bits
            << " first_failure=" << failure << '\n';
  return failure || largest_bits > 232 ||
         (limit == 100000000 && count != 5761453);
}
