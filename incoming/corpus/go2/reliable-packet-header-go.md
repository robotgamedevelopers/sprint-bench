---
family: corpus
slot: reliable-packet-header-go
language: go2
corpus_language: go
revision: 1
base: 4cbf61c4da9fdb0feff39afd3db600ffc241c4f9
base_files_sha256: 330c873173c45504e75f9156295f278e987ed41a1529dac97e7c4e15ef329626
cases_sha256: dc3a4bac2586f8c7ef3be1d1551c4bbdc704db73e2cde957169280f26f15b729
owned: packetheader.go
licence: BSD-3-Clause
notice: incoming/corpus/go2/reliable-packet-header-go.base/NOTICE.md
---
tier: flash
PATHS: packetheader.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=reliable/packet-header kind=spec-impl

# Encode a Reliable packet header (Go)

## The task

Return the exact bytes of a regular packet header as a list of integers (0–255). The inputs sequence and acknowledgement are integers in [0,65535], and acknowledgement_bits is in [0,4294967295]. Only values in those domains are supplied. Start with a one-byte prefix; write sequence in two little-endian bytes after it. Let d be (sequence minus acknowledgement) modulo 65536. For d at most 255, set prefix bit 5 and write d in one byte. Otherwise leave bit 5 clear and write acknowledgement in two little-endian bytes. Inspect the four bytes of acknowledgement_bits in order, least significant first. For byte index i, omit that byte if it is 255; otherwise set prefix bit i+1 and append the byte. All unspecified prefix bits are zero. Include the header alone.

## Interface

Implement these functions in `packetheader.go`, package `packetheader` (Go 1.26 or newer, standard library only):

```go
func PacketHeader(sequence int, acknowledgement int, acknowledgementBits int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/reliable `STANDARD.md` at `b6245763cedb` (BSD-3-Clause, Copyright © 2017–2026, Más Bandwidth LLC.); see `NOTICE.md`.
