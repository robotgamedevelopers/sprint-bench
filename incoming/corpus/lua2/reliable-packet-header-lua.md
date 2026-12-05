---
family: corpus
slot: reliable-packet-header-lua
language: lua2
corpus_language: lua
revision: 1
base: a59740c2dbdcb7ef6ac45ca03817b736ef555357
base_files_sha256: d9e0ac13de8193c54286f012d791ac5d6cef856df9562ec51e4f2943f2ab9115
cases_sha256: 4936890b0881977f249f7cca909117cf3c2213ff419c69a02470805a507f21df
owned: packet_header.lua
licence: BSD-3-Clause
notice: incoming/corpus/lua2/reliable-packet-header-lua.base/NOTICE.md
---
tier: flash
PATHS: packet_header.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=reliable/packet-header kind=spec-impl

# Encode a Reliable packet header (Lua)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Return a module table in `packet_header.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `packet_header(sequence: int, acknowledgement: int, acknowledgement_bits: int) -> list<int>` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.
