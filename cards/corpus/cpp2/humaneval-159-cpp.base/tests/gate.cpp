// canary: sprint-corpus-ea081e79-7e3c-428c-9ed5-fdacf4ac3ce6
#include "../solution.hpp"
#include <charconv>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <limits>
#include <type_traits>
#include <utility>
#include <unistd.h>

namespace {
std::string quoted(const std::string& s) {
    const char hex[] = "0123456789abcdef";
    std::string out = "\"";
    for (std::size_t i = 0; i < s.size();) {
        unsigned char c = s[i++];
        if (c < 0x20) {
            out += "\\u00";
            out += hex[c >> 4];
            out += hex[c & 15];
        } else if (c < 0x80) {
            if (c == '"' || c == '\\') out += '\\';
            out += static_cast<char>(c);
        } else {
            const int count = c < 0xe0 ? 1 : c < 0xf0 ? 2 : 3;
            if (c < 0xc2 || c > 0xf4 || s.size() - i < static_cast<unsigned>(count))
                throw std::runtime_error("invalid UTF-8");
            const unsigned char next = s[i];
            if ((c == 0xe0 && next < 0xa0) || (c == 0xed && next >= 0xa0) ||
                (c == 0xf0 && next < 0x90) || (c == 0xf4 && next >= 0x90))
                throw std::runtime_error("invalid UTF-8");
            out += static_cast<char>(c);
            for (int j = 0; j < count; ++j) {
                const unsigned char b = s[i++];
                if ((b & 0xc0) != 0x80) throw std::runtime_error("invalid UTF-8");
                out += static_cast<char>(b);
            }
        }
    }
    return out + '"';
}

template<class T> std::string json(const T& v) {
    if constexpr (std::is_same_v<T, std::string>) {
        return quoted(v);
    } else if constexpr (std::is_same_v<T, bool>) {
        return v ? "true" : "false";
    } else if constexpr (std::is_same_v<T, double>) {
        if (!std::isfinite(v)) throw std::runtime_error("nonfinite");
        char buf[64];
        auto result = std::to_chars(buf, buf + sizeof(buf), v);
        if (result.ec != std::errc{}) throw std::runtime_error("number encoding");
        std::string number(buf, result.ptr);
        // Keep integral-valued doubles (including negative zero) typed as floats in JSON.
        if (number.find_first_of(".eE") == std::string::npos) number += ".0";
        return number;
    } else if constexpr (std::is_integral_v<T>) {
        return std::to_string(v);
    } else if constexpr (requires { v.has_value(); }) {
        return v ? json(*v) : "null";
    } else if constexpr (requires { typename T::mapped_type; }) {
        std::string s = "{";
        for (const auto& [key, value] : v) {
            if (s.size() > 1) s += ',';
            s += quoted(key) + ":" + json(value);
        }
        return s + "}";
    } else {
        std::string s = "[";
        auto append = [&](const auto& x) {
            if (s.size() > 1) s += ',';
            s += json(x);
        };
        if constexpr (requires { v.begin(); })
            for (const auto& item : v) append(item);
        else
            std::apply([&](const auto&... items) { (append(items), ...); }, v);
        return s + "]";
    }
}

template<class F, class... A>
void one(std::FILE* out, const std::string& id, bool errors, F fn, A&&... args) {
    std::string result;
    try {
        result = "{\"v\":" + json(fn(std::forward<A>(args)...)) + "}";
    } catch (const std::invalid_argument&) {
        result = errors ? "{\"e\":1}" : "{\"x\":\"unexpected invalid_argument\"}";
    } catch (...) {
        result = "{\"x\":\"exception or invalid return value\"}";
    }
    std::fprintf(out, "@@case %s %s\n", id.c_str(), result.c_str());
    std::fflush(out);
}
} // namespace

int main() {
    // Keep result frames separate from both iostream and stdio output by the solution.
    std::FILE* out = ::fdopen(::dup(STDOUT_FILENO), "w");
    if (!out || ::dup2(STDERR_FILENO, STDOUT_FILENO) < 0) return 1;
    one(out, std::string("p000", 4), false, solution::fn_eat, std::int64_t{5LL}, std::int64_t{6LL}, std::int64_t{10LL});
    one(out, std::string("p001", 4), false, solution::fn_eat, std::int64_t{4LL}, std::int64_t{8LL}, std::int64_t{9LL});
    one(out, std::string("p002", 4), false, solution::fn_eat, std::int64_t{1LL}, std::int64_t{10LL}, std::int64_t{10LL});
    one(out, std::string("p003", 4), false, solution::fn_eat, std::int64_t{2LL}, std::int64_t{11LL}, std::int64_t{5LL});
    one(out, std::string("p004", 4), false, solution::fn_eat, std::int64_t{4LL}, std::int64_t{5LL}, std::int64_t{7LL});
    one(out, std::string("p005", 4), false, solution::fn_eat, std::int64_t{4LL}, std::int64_t{5LL}, std::int64_t{1LL});
    one(out, std::string("p006", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{0LL}, std::int64_t{0LL});
    one(out, std::string("p007", 4), false, solution::fn_eat, std::int64_t{5LL}, std::int64_t{0LL}, std::int64_t{5LL});
    one(out, std::string("p008", 4), false, solution::fn_eat, std::int64_t{2LL}, std::int64_t{2LL}, std::int64_t{2LL});
    one(out, std::string("p009", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{0LL}, std::int64_t{5LL});
    one(out, std::string("p010", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{0LL}, std::int64_t{1LL});
    one(out, std::string("p011", 4), false, solution::fn_eat, std::int64_t{1LL}, std::int64_t{0LL}, std::int64_t{1LL});
    one(out, std::string("p012", 4), false, solution::fn_eat, std::int64_t{6LL}, std::int64_t{0LL}, std::int64_t{6LL});
    one(out, std::string("p013", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{4LL}, std::int64_t{0LL});
    one(out, std::string("p014", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{5LL}, std::int64_t{1LL});
    one(out, std::string("p015", 4), false, solution::fn_eat, std::int64_t{3LL}, std::int64_t{9LL}, std::int64_t{4LL});
    one(out, std::string("p016", 4), false, solution::fn_eat, std::int64_t{4LL}, std::int64_t{5LL}, std::int64_t{5LL});
    one(out, std::string("p017", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{1LL}, std::int64_t{1LL});
    one(out, std::string("p018", 4), false, solution::fn_eat, std::int64_t{9LL}, std::int64_t{0LL}, std::int64_t{7LL});
    one(out, std::string("p019", 4), false, solution::fn_eat, std::int64_t{1LL}, std::int64_t{9LL}, std::int64_t{0LL});
    one(out, std::string("p020", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{6LL}, std::int64_t{7LL});
    one(out, std::string("p021", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{7LL}, std::int64_t{7LL});
    one(out, std::string("p022", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{5LL}, std::int64_t{5LL});
    one(out, std::string("p023", 4), false, solution::fn_eat, std::int64_t{6LL}, std::int64_t{1LL}, std::int64_t{7LL});
    one(out, std::string("p024", 4), false, solution::fn_eat, std::int64_t{2LL}, std::int64_t{3LL}, std::int64_t{1LL});
    one(out, std::string("p025", 4), false, solution::fn_eat, std::int64_t{0LL}, std::int64_t{10LL}, std::int64_t{5LL});
    one(out, std::string("p026", 4), false, solution::fn_eat, std::int64_t{1LL}, std::int64_t{10LL}, std::int64_t{5LL});
    one(out, std::string("p027", 4), false, solution::fn_eat, std::int64_t{5LL}, std::int64_t{6LL}, std::int64_t{6LL});
    one(out, std::string("p028", 4), false, solution::fn_eat, std::int64_t{5LL}, std::int64_t{5LL}, std::int64_t{5LL});
    one(out, std::string("p029", 4), false, solution::fn_eat, std::int64_t{7LL}, std::int64_t{7LL}, std::int64_t{6LL});
    return std::fclose(out) != 0;
}
