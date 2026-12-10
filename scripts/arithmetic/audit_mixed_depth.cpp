// Independent dyadic audit. See docs/research/T4-transducer.md.
// g++ -std=c++17 -O3 -fopenmp -march=native audit_mixed_depth.cpp -lgmpxx -lgmp -o audit
// The fast path uses AVX-512BW and AVX-512CD. Other builds use a slow GMP reference path.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#if defined(__AVX512BW__) && defined(__AVX512CD__)
#include <immintrin.h>
#define VECTOR_AUDIT
#endif

using U = uint32_t;
using Z = mpz_class;
constexpr int W = 7, R = 1 << W, K = 2 * W, M = R * R;
constexpr int N = 21, Depth = N * K, H = Depth + 20, Bits = 78;
alignas(64) U lut[M];

void check(bool ok, const char* why) {
    if (!ok) throw std::runtime_error(why);
}

struct Row {
    int x, y;
    int norm() const { return x*x + y*y; }
};

// Each packed pair of rows spans the entire kernel modulo R. Validate
// membership, determinant, and the norm and packing bounds at construction.
void tables() {
    for (int a = 0; a < R; ++a) for (int b = 0; b < R; ++b) {
        if ((a | b) % 2 == 0) continue;
        int s = 0;
        while ((a%2 ? a*s+b : b*s+a) % R) ++s;
        Row u{R, 0}, v{s, 1};
        if (!(a%2)) {
            std::swap(u.x, u.y);
            std::swap(v.x, v.y);
        }
        for (;;) {
            if (u.norm() > v.norm()) std::swap(u, v);
            int d = u.x*v.x + u.y*v.y;
            if (std::abs(2*d) <= u.norm()) break;
            int q = (d + (d < 0 ? -1 : 1) * (u.norm()/2)) / u.norm();
            v.x -= q*u.x;
            v.y -= q*u.y;
        }
        for (Row* r : {&u, &v}) {
            if (r->x == R || r->y == R) { r->x = -r->x; r->y = -r->y; }
            check((a*r->x + b*r->y) % R == 0, "kernel membership");
            check(std::abs(r->x) + std::abs(r->y) <= R, "row norm");
            check(r->x < R && r->y < R, "packing");
        }
        check(std::abs(u.x*v.y - u.y*v.x) == R, "determinant");
        lut[a + b*R] = U(u.x&255) | U(u.y&255)<<8 | U(v.x&255)<<16 | U(v.y&255)<<24;
    }
}

struct Prime { unsigned long p; int shift; uint16_t c[N]; };

// Linearization at 1+2^H. No discrete logarithms or modular inverses.
Prime prime(unsigned long p) {
    Z power = Z(1) << (H-2), m = Z(1) << (2*H), v = p;
    mpz_powm(v.get_mpz_t(), v.get_mpz_t(), power.get_mpz_t(), m.get_mpz_t());
    v -= 1;
    check(v > 0 && mpz_divisible_2exp_p(v.get_mpz_t(), H), "principal unit");
    v >>= H;
    auto s = mpz_scan1(v.get_mpz_t(), 0);
    check(s <= H - Depth, "coefficient shift");
    v >>= s;
    Prime out{p, int(s), {}};
    for (auto& c : out.c) {
        c = v.get_ui() & (M-1);
        v >>= K;
    }
    return out;
}

Z unpack(const Prime& p) {
    Z v = 0;
    for (int i = N-1; i >= 0; --i) v = (v << K) + p.c[i];
    return v;
}

// Work a single 7-bit block at a time with unbounded coefficients.
// Keep the whole product for a sharper second test if the score is too low.
struct Result { int score; bool excluded; };

Result reference(const Prime& p, const Prime& q) {
    int bits = Bits + std::max(p.shift, q.shift), score = -bits;
    Z x = unpack(p), y = unpack(q);
    Z a = 1, b = 0, c = 0, d = 1;
    for (int i = 0; i < N; ++i) {
        int h = 1, j = 0, k = 0, l = 1;
        for (int step = 0; step < 2; ++step) {
            int u = mpz_fdiv_ui(x.get_mpz_t(), R), v = mpz_fdiv_ui(y.get_mpz_t(), R);
            U t = lut[u + v*R];
            check(t != 0, "nonprimitive coefficient pair");
            auto entry = [t](int i) { return int(((t >> (8*i)) & 255) ^ 128) - 128; };
            int e = entry(0), f = entry(1), g = entry(2), r = entry(3);
            Z X = e*x + f*y, Y = g*x + r*y;
            check(X%R == 0 && Y%R == 0, "inexact update");
            x = X/R;
            y = Y/R;
            int h0 = h, j0 = j;
            h = e*h0 + f*k; j = e*j0 + f*l;
            k = g*h0 + r*k; l = g*j0 + r*l;
        }
        int bound = std::max(std::abs(h)+std::abs(j), std::abs(k)+std::abs(l));
        check(bound > 0 && bound <= M, "composed norm");
        for (; bound <= M/2; bound *= 2) ++score;
        Z a0 = a, b0 = b;
        a = h*a0 + j*c; b = h*b0 + j*d;
        c = k*a0 + l*c; d = k*b0 + l*d;
    }
    const Z modulus = Z(1) << Depth;
    check(abs(a*d-b*c) == modulus, "final determinant");
    check((a*unpack(p)+b*unpack(q))%modulus == 0 &&
          (c*unpack(p)+d*unpack(q))%modulus == 0, "final congruences");
    bool excluded = (abs(a)+abs(b) < (modulus >> bits)) &&
                    (abs(c)+abs(d) < (modulus >> bits));
    check(score <= 0 || excluded, "score contradiction");
    return {score, excluded};
}

#ifdef VECTOR_AUDIT
using V = __m512i;
struct alignas(64) Batch { V c[N], shift; };

Batch pack(const Prime* ps) {
    Batch t;
    alignas(64) U buf[16];
    for (int j = 0; j < N; ++j) {
        for (int k = 0; k < 16; ++k) buf[k] = U(ps[k].c[j]) << 16;
        t.c[j] = _mm512_load_si512(buf);
    }
    for (int k = 0; k < 16; ++k) buf[k] = ps[k].shift;
    t.shift = _mm512_load_si512(buf);
    return t;
}

inline V val(int a) { return _mm512_set1_epi32(a); }
inline V lookup(V c) {
    V key = (c & val(R-1)) | (_mm512_srli_epi32(c, 16-W) & val((R-1)<<W));
    return _mm512_i32gather_epi32(key, lut, 4);
}
inline V col0(V t) { return _mm512_srai_epi16(_mm512_slli_epi16(t, 8), 8); }
inline V col1(V t) { return _mm512_srai_epi16(t, 8); }
inline V pack2(V x, V y) { return (x & val(M-1)) | _mm512_slli_epi32(y & val(M-1), 16); }
inline V dot(V a, V b) { return _mm512_madd_epi16(a, b); }
inline V row0(V t) {
    V perm = _mm512_broadcast_i32x4(_mm_set_epi32(0x0d0d0c0c,0x09090808,0x05050404,0x01010000));
    return _mm512_srai_epi16(_mm512_shuffle_epi8(t, perm), 8);
}
inline V row1(V t) {
    V perm = _mm512_broadcast_i32x4(_mm_set_epi32(0x0f0f0e0e,0x0b0b0a0a,0x07070606,0x03030202));
    return _mm512_srai_epi16(_mm512_shuffle_epi8(t, perm), 8);
}

// A 32-bit lane stores two 14-bit digits in separate 16-bit halves.
// Matrix row sums are <= M, signed dot products plus carry are <= M^2
// in magnitude. Arithmetic shifts give the floor carry for negative words.
V run(const Prime& p, const Batch& b) {
    V c[N], score = _mm512_sub_epi32(val(-Bits), _mm512_max_epi32(val(p.shift), b.shift));
    for (int i = 0; i < N; ++i) c[i] = b.c[i] | val(p.c[i]);
    for (int j = N-1; j >= 0; --j) {
        V t = lookup(c[0]), x = col0(t), y = col1(t);
        // The low seven bits of the next column need only this first digit.
        V d = pack2(_mm512_srli_epi32(dot(row0(t), c[0]), W),
                    _mm512_srli_epi32(dot(row1(t), c[0]), W));
        V w = lookup(d), r = row0(w), s = row1(w);
        // Rows of the product w*t.
        V a = (dot(r,x) & val(65535)) | _mm512_slli_epi32(dot(r,y), 16);
        V e = (dot(s,x) & val(65535)) | _mm512_slli_epi32(dot(s,y), 16);
        V nr = dot(_mm512_abs_epi16(a), _mm512_set1_epi16(1));
        V ns = dot(_mm512_abs_epi16(e), _mm512_set1_epi16(1));
        V lz = _mm512_lzcnt_epi32(_mm512_sub_epi32(_mm512_max_epi32(nr,ns), val(1)));
        score = _mm512_add_epi32(score, _mm512_sub_epi32(lz, val(32-K)));
        V u = _mm512_srai_epi32(dot(a,c[0]), K), v = _mm512_srai_epi32(dot(e,c[0]), K);
        for (int i = 1; i <= j; ++i) {
            V m = _mm512_add_epi32(dot(a,c[i]), u), n = _mm512_add_epi32(dot(e,c[i]), v);
            c[i-1] = pack2(m,n);
            u = _mm512_srai_epi32(m, K);
            v = _mm512_srai_epi32(n, K);
        }
    }
    return score;
}
#endif

int main(int argc, char** argv) {
    if (argc > 2) throw std::runtime_error("usage: audit [prime-limit]");
    int limit = argc == 2 ? std::stoi(argv[1]) : 10000;
    check(7 <= limit && limit <= 1000000, "limit outside [7,1000000]");
    tables();
    std::vector<Prime> ps;
    for (int p = 5; p <= limit; p += 2) {
        int d = 3;
        while (d*d <= p && p%d) d += 2;
        if (d*d > p) ps.push_back(prime(p));
    }
    const int n = ps.size();
    // Same coefficient twice always admits the signed relation (1,-1).
    check(!reference(ps[0], ps[0]).excluded, "failed negative control");
    uint64_t gaps = 0, pairs = 0, failed = 0;
#ifdef VECTOR_AUDIT
    while (ps.size()%16) ps.push_back(ps.front());
    std::vector<Batch> batches;
    for (int j = 0; j < n; j += 16) batches.push_back(pack(&ps[j]));
    for (int i = 0; i < 96; ++i) {
        int j = (i*7919)%n, k = ((i*313)%n)/16;
        alignas(64) int scores[16];
        _mm512_store_si512(scores, run(ps[j], batches[k]));
        for (int r = 0; r < 16; ++r)
            check(scores[r] == reference(ps[j], ps[k*16+r]).score, "SIMD reference mismatch");
    }
    #pragma omp parallel for schedule(dynamic,10) reduction(+:gaps,pairs,failed)
    for (int j = 1; j < n; ++j) {
        for (int k = 0; k < j; k += 16) {
            int mask = (1 << std::min(j-k,16)) - 1;
            int left = _mm512_cmple_epi32_mask(run(ps[j],batches[k/16]), val(0)) & mask;
            gaps += __builtin_popcount(left);
            pairs += __builtin_popcount(mask);
            while (left) {
                int index = k + __builtin_ctz(left);
                auto result = reference(ps[j], ps[index]);
                check(result.score <= 0, "SIMD fallback disagreement");
                if (!result.excluded) ++failed;
                left &= left-1;
            }
        }
    }
#else
    #pragma omp parallel for schedule(dynamic,10) reduction(+:gaps,pairs,failed)
    for (int j = 1; j < n; ++j) for (int k = 0; k < j; ++k) {
        auto result = reference(ps[j], ps[k]);
        gaps += result.score <= 0;
        failed += !result.excluded;
        ++pairs;
    }
#endif
    check(pairs == uint64_t(n)*(n-1)/2, "pair count");
    std::cout << "{\n  \"method\": \"binary-principal-unit-kernel-transducer\",\n"
              << "  \"prime_limit\": " << limit << ",\n"
              << "  \"prime_count\": " << n << ",\n"
              << "  \"pair_count\": " << pairs << ",\n"
              << "  \"depth_2\": " << 2*H << ",\n"
              << "  \"coefficient_bits\": " << H << ",\n"
              << "  \"kernel_bits\": " << Depth << ",\n"
              << "  \"exponent_bound\": \"" << (Z(1)<<Bits) << "\",\n"
              << "  \"block_bits\": " << K << ",\n"
              << "  \"blocks\": " << N << ",\n"
              << "  \"full_matrix_checks\": " << gaps << ",\n"
              << "  \"failed_certificates\": " << failed << "\n}\n";
    return failed ? 1 : 0;
}
