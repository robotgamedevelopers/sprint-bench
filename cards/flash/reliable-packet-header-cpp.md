# Encode a Reliable packet header (C++)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Implement the following C++20 functions in `solution.cpp` within namespace `solution`.
The declarations are in `solution.hpp`. Use the standard library. The driver runs on POSIX hosts.

```cpp
std::vector<std::int64_t> fn_packet_header(std::int64_t arg_sequence, std::int64_t arg_acknowledgement, std::int64_t arg_acknowledgement_bits);
```

Strings contain UTF-8 bytes. Integers are signed 64-bit values.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cpp) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/cpp2/reliable-packet-header-cpp.md) · [Starter files](../../extra/flash/corpus/cpp2/reliable-packet-header-cpp.base/)
