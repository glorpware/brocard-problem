// Optional C++17 evaluator for the generator's periodic byte masks.
// stdin: exclusive stop, number of templates, then (length, decimal bytes).
// stdout: survivors in [1, stop), followed by an explicit completion marker.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

constexpr std::size_t chunk = 4096;
struct Pattern {
    std::size_t period;
    std::vector<unsigned char> data;
};

int main() {
    std::uint64_t stop;
    std::size_t count;
    if (!(std::cin >> stop >> count) || !stop || stop > (1ULL << 62) || !count)
        return 1;
    std::vector<Pattern> patterns(count);
    for (auto &p : patterns) {
        if (!(std::cin >> p.period) || !p.period || p.period > (1U << 20))
            return 2;
        p.data.resize(chunk + p.period);
        for (std::size_t i = 0; i < p.period; ++i) {
            unsigned int byte;
            if (!(std::cin >> byte) || byte > 255) return 3;
            p.data[i] = static_cast<unsigned char>(byte);
        }
        for (std::size_t i = p.period; i < p.data.size(); ++i)
            p.data[i] = p.data[i - p.period];
    }
    std::array<unsigned char, chunk> mask;
    for (std::uint64_t base = 0; base < stop; base += 8 * chunk) {
        mask.fill(255);
        unsigned int any = 0;
        for (const auto &p : patterns) {
            const auto *phase = p.data.data() + (base / 8) % p.period;
            any = 0;
            for (std::size_t i = 0; i < chunk; ++i) {
                mask[i] &= phase[i];
                any |= mask[i];
            }
            if (!any) break;
        }
        if (!any) continue;
        for (std::size_t i = 0; i < chunk; ++i) {
            if (!mask[i]) continue;
            for (unsigned bit = 0; bit < 8; ++bit) {
                const auto x = base + 8 * i + bit;
                if (x > 0 && x < stop && (mask[i] & (1U << bit)))
                    std::cout << x << '\n';
            }
        }
    }
    std::cout << "complete " << stop << '\n';
    return std::cout ? 0 : 4;
}
