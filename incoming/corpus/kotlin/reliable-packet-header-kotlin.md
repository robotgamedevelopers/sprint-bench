---
family: corpus
slot: reliable-packet-header-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: b2d67ab34cc428361ab257374d179b0c99b6e386
base_files_sha256: 2ca8bab24d87b6a6dc7ef1a3ad140d814062b6d1f815dba2dcb71a2d95ad8d2d
cases_sha256: 77d811ee272f4b2d9722c43d46ea204e80cca0c91fde22a352951c97b1cbddb1
owned: Solution.kt
licence: BSD-3-Clause
notice: incoming/corpus/kotlin/reliable-packet-header-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=reliable/packet-header kind=spec-impl

# Encode a Reliable packet header (Kotlin)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `packetHeader`(`sequence`: Long, `acknowledgement`: Long, `acknowledgementBits`: Long): List<Long>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.
