// Swamp demo: open with the Swamp theme and a C++ language server
#include <iostream>
#include <vector>
#include "config.h"

#define MAX_ITEMS 64
#define SQUARE(x) ((x) * (x))
#pragma once

namespace swamp {

static int g_counter = 0;          // global, static
constexpr double kPi = 3.14159;

enum class Color { Red, Green, Blue };

/**
 * A small templated container.
 * @param T element type
 * @return nothing interesting
 */
template <typename T, std::size_t N = MAX_ITEMS>
class Pond {
public:
    explicit Pond(const std::string& name) : name_(name), size_(0) {}
    virtual ~Pond() = default;

    [[nodiscard]] std::size_t size() const noexcept { return size_; }

    void push(const T& value) {
        if (size_ >= N) {
            throw std::out_of_range("pond is full");
        }
        items_[size_++] = value;
        ++g_counter;
    }

private:
    std::string name_;
    std::size_t size_;
    T items_[N];
};

} // namespace swamp

int main(int argc, char** argv) {
    swamp::Pond<int> pond{"lake"};
    auto local = SQUARE(argc);
    const char* msg = "frogs: %d\n";
    char c = '\t';
    bool ok = true && pond.size() == 0;
    void* p = nullptr;

    for (int i = 0; i < 10; ++i) {
        pond.push(i * local);
    }
    std::cout << msg << static_cast<long>(pond.size()) << std::endl;
    return ok ? 0 : 1;
}
