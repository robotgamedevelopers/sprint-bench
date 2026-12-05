---
family: corpus
slot: reliable-packet-header-java
language: java2
corpus_language: java
revision: 1
base: 297411569c75cae41e2fafaa2b567ec99a6c6e8f
base_files_sha256: d1c45f8bce7243054bb30f14e18efacb7eb296f2d165e4064cd248ff8bc497dc
cases_sha256: 42b9df779407eff3f7b17e54ebfb662891bdbd5ed3de182d6ebb8be79487ebcc
owned: Solution.java
licence: BSD-3-Clause
notice: incoming/corpus/java2/reliable-packet-header-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=reliable/packet-header kind=spec-impl

# Encode a Reliable packet header (Java)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static List<Long> solve_packet_header(long arg_sequence, long arg_acknowledgement, long arg_acknowledgement_bits)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.
