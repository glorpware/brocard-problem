// Exact two-place exponent-lattice certificate for the five-prime,
// same-side factorial-depth problem.  This program proves only the finite
// lattice assertion; the analytic exponent bound is a separate input.
//
// Build: g++ -std=c++17 -O3 same_side_support_lattice.cpp -lgmpxx -lgmp -o verifier
// Run:   verifier [prime_limit=10000 [first_index=100 [exponent_bits=66]]]
// Output is deterministic JSON.  No floating-point arithmetic is used.

#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Z = mpz_class;

static Z power(unsigned long base, unsigned long exponent) {
    Z value;
    mpz_ui_pow_ui(value.get_mpz_t(), base, exponent);
    return value;
}

static Z mod(const Z& value, const Z& modulus) {
    Z answer;
    mpz_mod(answer.get_mpz_t(), value.get_mpz_t(), modulus.get_mpz_t());
    return answer;
}

static Z gcd(const Z& a, const Z& b) {
    Z answer;
    mpz_gcd(answer.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return answer;
}

static Z inverse(const Z& value, const Z& modulus) {
    if (modulus == 1) return Z(0);
    Z answer;
    if (mpz_invert(answer.get_mpz_t(), value.get_mpz_t(), modulus.get_mpz_t()) == 0)
        throw std::runtime_error("inverse requested for a nonunit");
    return answer;
}

static void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

static unsigned long valuation_factorial(unsigned long n, unsigned long p) {
    unsigned long value = 0;
    while (n != 0) {
        n /= p;
        value += n;
    }
    return value;
}

struct LiftStep {
    Z level;
    Z place;
    unsigned long unit_inverse;
    std::array<Z, 3> factors;
};

class SquareLogarithm {
    unsigned long p_;
    unsigned long generator_;
    Z modulus_;
    Z order_;
    std::vector<LiftStep> steps_;

  public:
    SquareLogarithm(unsigned long p, unsigned long generator,
                    unsigned long generator_depth, unsigned long modulus_depth)
        : p_(p), generator_(generator), modulus_(power(p, modulus_depth)),
          order_(power(p, modulus_depth - generator_depth)) {
        require(modulus_depth > generator_depth, "insufficient logarithm depth");
        Z generator_power = generator;
        Z place = 1;
        Z level = power(p, generator_depth);
        for (unsigned long k = generator_depth; k < modulus_depth; ++k) {
            const Z unit_value = (generator_power - 1) / level;
            const unsigned long unit = mpz_fdiv_ui(unit_value.get_mpz_t(), p);
            require(unit != 0, "generator does not have the required order");
            unsigned long unit_inverse = 1;
            while ((unit_inverse * unit) % p != 1) ++unit_inverse;
            LiftStep step{level, place, unit_inverse, {Z(1), Z(1), Z(1)}};
            step.factors[1] = inverse(generator_power, modulus_);
            step.factors[2] = mod(step.factors[1] * step.factors[1], modulus_);
            steps_.push_back(std::move(step));
            Z next;
            mpz_powm_ui(next.get_mpz_t(), generator_power.get_mpz_t(), p,
                        modulus_.get_mpz_t());
            generator_power = next;
            place *= p;
            level *= p;
        }
        require(generator_power == 1, "generator order check failed");
    }

    const Z& order() const { return order_; }
    const Z& modulus() const { return modulus_; }

    Z of_square(unsigned long prime) const {
        const Z target = mod(Z(prime) * prime, modulus_);
        Z residual = target;
        Z logarithm = 0;
        for (const auto& step : steps_) {
            require(mod(residual - 1, step.level) == 0, "invalid lifting residual");
            const Z quotient = (residual - 1) / step.level;
            const unsigned long digit =
                (mpz_fdiv_ui(quotient.get_mpz_t(), p_) * step.unit_inverse) % p_;
            logarithm += step.place * digit;
            residual = mod(residual * step.factors[digit], modulus_);
        }
        require(residual == 1, "logarithm lifting did not terminate at one");
        Z restored;
        const Z generator(generator_);
        mpz_powm(restored.get_mpz_t(), generator.get_mpz_t(), logarithm.get_mpz_t(),
                 modulus_.get_mpz_t());
        require(restored == target, "independent modular logarithm check failed");
        return logarithm;
    }
};

struct Vector {
    Z x;
    Z y;
};

static Z norm(const Vector& vector) { return vector.x * vector.x + vector.y * vector.y; }
static Z dot(const Vector& a, const Vector& b) { return a.x * b.x + a.y * b.y; }
static Z determinant(const Vector& a, const Vector& b) { return a.x * b.y - a.y * b.x; }

static Z abs_z(const Z& value) { return value < 0 ? -value : value; }

static std::pair<Vector, Vector> gauss_reduce(Vector a, Vector b) {
    Z aa = norm(a);
    Z bb = norm(b);
    for (;;) {
        if (bb < aa) {
            std::swap(a, b);
            std::swap(aa, bb);
        }
        require(aa > 0, "zero lattice vector");
        const Z product = dot(a, b);
        if (2 * abs_z(product) <= aa) break;
        // Nearest integer to product/aa; the stopping condition above deals
        // with half-integer ties and prevents reduction cycles at the boundary.
        Z numerator = 2 * product + aa;
        Z denominator = 2 * aa;
        Z quotient;
        mpz_fdiv_q(quotient.get_mpz_t(), numerator.get_mpz_t(), denominator.get_mpz_t());
        require(quotient != 0, "nonterminal zero Gauss quotient");
        b.x -= quotient * a.x;
        b.y -= quotient * a.y;
        bb = norm(b);
    }
    require(norm(a) <= norm(b), "norm ordering failed");
    require(2 * abs_z(dot(a, b)) <= norm(a), "Gauss terminal inequality failed");
    if (a.x < 0 || (a.x == 0 && a.y < 0)) {
        a.x = -a.x;
        a.y = -a.y;
    }
    return {a, b};
}

static std::vector<unsigned long> primes_through(unsigned long limit) {
    std::vector<bool> composite(limit + 1, false);
    for (unsigned long i = 2; i <= limit / i; ++i)
        if (!composite[i])
            for (unsigned long j = i * i; j <= limit; j += i) composite[j] = true;
    std::vector<unsigned long> primes;
    for (unsigned long p = 5; p <= limit; ++p)
        if (!composite[p]) primes.push_back(p);
    return primes;
}

struct PrimeData {
    unsigned long prime;
    Z binary_log;
    Z ternary_log;
    Z coefficient;
    Z coefficient_gcd;
    Z reduced_modulus;
    Z reduced_inverse;
};

struct Failure {
    unsigned long r;
    unsigned long t;
    Z squared_norm;
    Vector vector;
};

struct SelfCheckCounts {
    unsigned long logarithm_pairs = 0;
    unsigned long local_vectors = 0;
    unsigned long kernel_cases = 0;
    unsigned long kernel_vectors = 0;
};

static Z signed_power(const Z& base, long exponent, const Z& modulus) {
    const Z unit = exponent < 0 ? inverse(base, modulus) : base;
    const auto absolute = static_cast<unsigned long>(exponent < 0 ? -exponent : exponent);
    Z answer;
    mpz_powm_ui(answer.get_mpz_t(), unit.get_mpz_t(), absolute, modulus.get_mpz_t());
    return answer;
}

// These small independent checks exercise zero and nonunit coefficients and
// compare the logarithmic congruences with direct modular exponentiation.
// They are part of every run, rather than a substitute for the full certificate.
static SelfCheckCounts self_check() {
    SelfCheckCounts counts;
    const SquareLogarithm binary(2, 25, 3, 6);
    const SquareLogarithm ternary(3, 4, 1, 4);
    const auto primes = primes_through(31);
    for (std::size_t i = 0; i < primes.size(); ++i) {
        for (std::size_t j = i + 1; j < primes.size(); ++j) {
            const Z c2 = binary.of_square(primes[i]);
            const Z d2 = binary.of_square(primes[j]);
            const Z c3 = ternary.of_square(primes[i]);
            const Z d3 = ternary.of_square(primes[j]);
            for (long u = -4; u <= 4; ++u) {
                for (long v = -4; v <= 4; ++v) {
                    const bool logarithmic = mod(c2 * u + d2 * v, binary.order()) == 0 &&
                        mod(c3 * u + d3 * v, ternary.order()) == 0;
                    const bool direct =
                        mod(signed_power(Z(primes[i]), 2 * u, binary.modulus()) *
                            signed_power(Z(primes[j]), 2 * v, binary.modulus()),
                            binary.modulus()) == 1 &&
                        mod(signed_power(Z(primes[i]), 2 * u, ternary.modulus()) *
                            signed_power(Z(primes[j]), 2 * v, ternary.modulus()),
                            ternary.modulus()) == 1;
                    require(logarithmic == direct, "small direct modular check failed");
                    ++counts.local_vectors;
                }
            }
            ++counts.logarithm_pairs;
        }
    }
    for (const unsigned long modulus : {8UL, 9UL, 12UL, 18UL, 24UL, 36UL}) {
        const Z M(modulus);
        for (unsigned long c1 = 0; c1 < 8; ++c1) {
            for (unsigned long c2 = 0; c2 < 8; ++c2) {
                const Z g = gcd(Z(c1), M);
                const Z d = gcd(Z(c2), g);
                const Z m = M / g;
                const Z h = g / d;
                const Z u0 = mod(-(Z(c2) / d) * inverse(Z(c1) / g, m), m);
                auto [a, b] = gauss_reduce({m, 0}, {u0, h});
                const Z det = determinant(a, b);
                const Z positive_det = abs_z(det);
                require(positive_det == M / d, "small kernel index check failed");
                const Z minimum = norm(a);
                Z root;
                mpz_sqrt(root.get_mpz_t(), minimum.get_mpz_t());
                const long radius = std::max(8L, root.get_si() + 1);
                bool attained = false;
                for (long x = -radius; x <= radius; ++x) {
                    for (long y = -radius; y <= radius; ++y) {
                        const Vector z{Z(x), Z(y)};
                        const bool congruence = mod(Z(c1) * x + Z(c2) * y, M) == 0;
                        const bool in_basis = mod(determinant(z, b), positive_det) == 0 &&
                            mod(determinant(a, z), positive_det) == 0;
                        require(congruence == in_basis, "small kernel membership check failed");
                        if (congruence && (x != 0 || y != 0)) {
                            require(norm(z) >= minimum, "small shortest-vector check failed");
                            if (norm(z) == minimum) attained = true;
                        }
                        ++counts.kernel_vectors;
                    }
                }
                require(attained, "small shortest vector was not enumerated");
                ++counts.kernel_cases;
            }
        }
    }
    return counts;
}

int main(int argc, char** argv) {
    try {
        require(argc <= 4, "usage: verifier [prime_limit [first_index [exponent_bits]]]");
        const unsigned long limit = argc > 1 ? std::stoul(argv[1]) : 10000;
        const unsigned long first_index = argc > 2 ? std::stoul(argv[2]) : 100;
        const unsigned long exponent_bits = argc > 3 ? std::stoul(argv[3]) : 66;
        require(limit >= 7 && first_index >= 9 && exponent_bits >= 1,
                "invalid finite-certificate parameters");
        const auto checks = self_check();
        const unsigned long A = valuation_factorial(first_index, 2) - 2;
        const unsigned long B = valuation_factorial(first_index, 3);
        const SquareLogarithm binary(2, 25, 3, A + 1);
        const SquareLogarithm ternary(3, 4, 1, B);
        const Z M2 = binary.order();
        const Z M3 = ternary.order();
        const Z M = M2 * M3;
        const Z crt_inverse = inverse(M2, M3);
        const Z bound = power(2, exponent_bits);
        const Z squared_bound = 2 * bound * bound;
        const auto primes = primes_through(limit);
        std::vector<PrimeData> data;
        for (const auto p : primes) {
            const Z c2 = binary.of_square(p);
            const Z c3 = ternary.of_square(p);
            const Z coefficient = c2 + M2 * mod((c3 - c2) * crt_inverse, M3);
            require(mod(coefficient, M2) == c2 && mod(coefficient, M3) == c3,
                    "CRT reconstruction failed");
            const Z g = gcd(coefficient, M);
            const Z reduced_modulus = M / g;
            data.push_back({p, c2, c3, coefficient, g, reduced_modulus,
                            inverse(coefficient / g, reduced_modulus)});
        }

        Z minimum = 0;
        std::array<unsigned long, 2> minimizing_primes{0, 0};
        Vector minimizing_vector{0, 0};
        Vector minimizing_second_vector{0, 0};
        Z minimizing_index = 0;
        Z smallest_index = 0;
        unsigned long long pairs = 0;
        unsigned long long failed = 0;
        unsigned long long nonunit_pairs = 0;
        std::vector<Failure> examples;

        for (std::size_t i = 0; i < data.size(); ++i) {
            const auto& r = data[i];
            for (std::size_t j = i + 1; j < data.size(); ++j) {
                const auto& t = data[j];
                const Z d = gcd(t.coefficient, r.coefficient_gcd);
                const Z h = r.coefficient_gcd / d;
                const Z u0 = mod(-(t.coefficient / d) * r.reduced_inverse,
                                 r.reduced_modulus);
                const Z index = M / d;
                const Vector initial_a{r.reduced_modulus, 0};
                const Vector initial_b{u0, h};
                require(determinant(initial_a, initial_b) == index,
                        "initial lattice index mismatch");
                auto [a, b] = gauss_reduce(initial_a, initial_b);
                require(abs_z(determinant(a, b)) == index,
                        "Gauss reduction changed the lattice index");
                for (const auto* vector : {&a, &b}) {
                    require(mod(r.coefficient * vector->x + t.coefficient * vector->y, M) == 0,
                            "reduced vector is not in the CRT kernel");
                    require(mod(r.binary_log * vector->x + t.binary_log * vector->y, M2) == 0,
                            "reduced vector fails the binary congruence");
                    require(mod(r.ternary_log * vector->x + t.ternary_log * vector->y, M3) == 0,
                            "reduced vector fails the ternary congruence");
                }
                const Z squared_norm = norm(a);
                if (minimum == 0 || squared_norm < minimum) {
                    minimum = squared_norm;
                    minimizing_primes = {r.prime, t.prime};
                    minimizing_vector = a;
                    minimizing_second_vector = b;
                    minimizing_index = index;
                }
                if (smallest_index == 0 || index < smallest_index) smallest_index = index;
                if (d > 1) ++nonunit_pairs;
                if (squared_norm <= squared_bound) {
                    ++failed;
                    if (examples.size() < 16)
                        examples.push_back({r.prime, t.prime, squared_norm, a});
                }
                ++pairs;
            }
        }

        std::cout << "{\n"
                  << "  \"schema\": \"brocard.same-side-support-lattice.v1\",\n"
                  << "  \"method\": \"square-log-crt-exact-gauss\",\n"
                  << "  \"prime_limit\": " << limit << ",\n"
                  << "  \"first_index\": " << first_index << ",\n"
                  << "  \"exponent_bits\": " << exponent_bits << ",\n"
                  << "  \"binary_factorial_depth\": " << A << ",\n"
                  << "  \"ternary_factorial_depth\": " << B << ",\n"
                  << "  \"binary_square_modulus\": \"" << binary.modulus() << "\",\n"
                  << "  \"ternary_square_modulus\": \"" << ternary.modulus() << "\",\n"
                  << "  \"crt_log_modulus\": \"" << M << "\",\n"
                  << "  \"prime_count\": " << primes.size() << ",\n"
                  << "  \"pair_count\": " << pairs << ",\n"
                  << "  \"nonunit_pair_count\": " << nonunit_pairs << ",\n"
                  << "  \"smallest_lattice_index\": \"" << smallest_index << "\",\n"
                  << "  \"squared_box_bound\": \"" << squared_bound << "\",\n"
                  << "  \"minimum_squared_norm\": \"" << minimum << "\",\n"
                  << "  \"minimizing_primes\": [" << minimizing_primes[0] << ", "
                  << minimizing_primes[1] << "],\n"
                  << "  \"minimizing_vector\": [\"" << minimizing_vector.x << "\", \""
                  << minimizing_vector.y << "\"],\n"
                  << "  \"minimizing_second_vector\": [\"" << minimizing_second_vector.x
                  << "\", \"" << minimizing_second_vector.y << "\"],\n"
                  << "  \"minimizing_lattice_index\": \"" << minimizing_index << "\",\n"
                  << "  \"failed_pair_count\": " << failed << ",\n"
                  << "  \"passes\": " << (failed == 0 ? "true" : "false") << ",\n"
                  << "  \"self_check\": {\"logarithm_pairs\": " << checks.logarithm_pairs
                  << ", \"local_vectors\": " << checks.local_vectors
                  << ", \"kernel_cases\": " << checks.kernel_cases
                  << ", \"kernel_vectors\": " << checks.kernel_vectors << "},\n"
                  << "  \"failure_examples\": [";
        for (std::size_t i = 0; i < examples.size(); ++i) {
            if (i != 0) std::cout << ", ";
            const auto& f = examples[i];
            std::cout << "{\"primes\": [" << f.r << ", " << f.t << "], "
                      << "\"squared_norm\": \"" << f.squared_norm << "\", "
                      << "\"vector\": [\"" << f.vector.x << "\", \"" << f.vector.y << "\"]}";
        }
        std::cout << "]\n}\n";
        return failed == 0 ? 0 : 1;
    } catch (const std::exception& error) {
        std::cerr << "same_side_support_lattice: " << error.what() << '\n';
        return 2;
    }
}
