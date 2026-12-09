# Vendored: the sprint-corpus card judge

The upstream baseline is `cardgen/runtime/check.py` from mas-bandwidth/sprint-corpus at
`29961499220f5c014d6fe1eeb57502600c22c2c6`. Its SHA-256 is
`0c410df41e4ef062b06517655a7a496bd08d23351472198be9af240a6be37b37`.
The benchmark copy adds an absolute-error comparison for scalar float functions that explicitly
declare `tolerance_kind` as `absolute`. Other functions keep the original comparison. When a stdio
program exits nonzero with empty stderr, its failure line also quotes the last 400 bytes of its stdout
(Lobster's VM reports crashes there); this changes the detail text only, never a verdict.

- Benchmark copy SHA-256: `51b18dc56b2cdbdbd8b525db6fa628556f3957ee3362a064de1123d6ad98087f`
- Licence: AGPL-3.0-or-later (its SPDX header), Copyright mas-bandwidth, the same licence as this
  repository. Every corpus card's base tree also carries a copy as `tests/check.py`.

`scoring/corpus_adapter.py` runs it in the trusted parent for both the public gate and the private
referee of a corpus card, with every build, run and toolchain command rewritten to run inside the
candidate wall. Its exit codes and `RESULT` lines are the verdict contract; nothing else in it is
changed. Update it only by copying a newer sprint-corpus revision whole, recording the commit and
SHA-256 here, raising the panel version, and noting it in CHANGES.md.

The judge revisions the first exported cards were proven with (their bases' `tests/check.py`, with
the canary put back to `@CANARY@`) are ef00ded8 and c15502c3; this revision is a superset of both
(native Python container results, set-member identity for unhashable members).
