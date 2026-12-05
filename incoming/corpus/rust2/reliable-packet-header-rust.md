---
family: corpus
slot: reliable-packet-header-rust
language: rust2
corpus_language: rust
revision: 1
base: 04d11ef83870a27ba9f3d5ac2b99468750ae851f
base_files_sha256: c976cfa2fdcec704788c372a39fbafce9590d4fc86b4e6f735f159cb07cc54d8
cases_sha256: ee528c9e0867c95f9164cb26b9fdcefd07b3c44afbb08472282ba1e7e39c70e7
owned: solution.rs
licence: BSD-3-Clause
notice: incoming/corpus/rust2/reliable-packet-header-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=reliable/packet-header kind=spec-impl

# Encode a Reliable packet header (Rust)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn packet_header(sequence: i64, acknowledgement: i64, acknowledgement_bits: i64) -> Vec<i64>
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.
