#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using U = uint64_t;
using Byte = unsigned char;
struct Mask { U period; std::string allowed; std::vector<Byte> bytes; };
int main() {
    U count, number;
    if (!(std::cin >> count >> number) || number == 0) return 2;
    constexpr U segment = 65537;  // bytes, deliberately non-power-of-two
    std::vector<Mask> masks;
    for (U j = 0; j < number; ++j) {
        U p; std::string flags;
        if (!(std::cin >> p >> flags) || p < 2 || flags.size() != p ||
            flags.find_first_not_of("01") != std::string::npos) return 2;
        Mask mask{p, flags, {}};
        if (j < 12) {
            // Construct a complete byte cycle by marking individual residues.
            mask.bytes.resize(p + segment);
            for (U r = 0; r < p; ++r) if (flags[r] == '1') {
                for (U q = 0; q < 8; ++q) {
                    U bit = r + q * p;
                    mask.bytes[bit / 8] |= Byte(1u << (bit % 8));
                }
            }
            for (U i = p; i < mask.bytes.size(); ++i)
                mask.bytes[i] = mask.bytes[i - p];
        }
        masks.push_back(std::move(mask));
    }
    U bytes = count / 8 + (count % 8 != 0);
    U blocks = bytes / segment + (bytes % segment != 0);
    std::vector<U> result;
    #pragma omp parallel
    {
        std::vector<Byte> buf(segment);
        std::vector<U> local;
        #pragma omp for schedule(static)
        for (U block = 0; block < blocks; ++block) {
            U base = block * segment, size = std::min(segment, bytes - base);
            std::fill_n(buf.begin(), size, Byte(255));
            for (const auto& mask : masks) {
                if (mask.bytes.empty()) break;
                const Byte* pattern = mask.bytes.data() + base % mask.period;
                for (U i = 0; i < size; ++i) buf[i] &= pattern[i];
            }
            for (U i = 0; i < size; ++i) if (buf[i]) {
                unsigned bits = buf[i];
                while (bits) {
                    unsigned bit = __builtin_ctz(bits);
                    bits &= bits - 1;
                    U index = 8 * (base + i) + bit;
                    if (index >= count) continue;
                    bool accepted = true;
                    for (const auto& mask : masks) if (mask.bytes.empty() &&
                        mask.allowed[index % mask.period] == '0') {
                        accepted = false; break;
                    }
                    if (accepted) local.push_back(index);
                }
            }
        }
        #pragma omp critical
        result.insert(result.end(), local.begin(), local.end());
    }
    std::sort(result.begin(), result.end());
    for (U x : result) std::cout << x << '\n';
    std::cerr << "covered " << count << " positions, " << result.size() << " survivors\n";
}
