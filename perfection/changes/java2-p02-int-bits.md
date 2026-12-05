## java2/integer-bits (java2@p02-int-bits): revision 2

**Root cause.** The slot's shared ledger `scoring/cases/p02-int-bits.jsonl` had six rows. None
decoded a packet with a trailing byte, although the brief makes a whole byte after the last field a
wire refusal; the write-side width refusal was scored on two of the five fields only (`bits64` at
2^64 and `uint32` at 2^32), so a missing width check on `bits(9)` or `bits(33)` passed; and no
accepted vector carried any field at its maximum, so an off-by-one bound or signed handling of the
`uint64` field (its one accepted value is below 2^63) passed.

**The fix.** Ledger only; the brief, the driver and the scorer are unchanged. Nine rows are
appended to the shared ledger (the six existing case ids keep their numbers):
- `case-0006`, `case-0007`: decode of the canonical 26-byte packet plus one `00` byte, and plus
  one `ff` byte: wire refusal.
- `case-0008`, `case-0009`, `case-0010`: encode with `bits9` = 512, `bits33` = 2^33 and
  `uint64` = 2^64, each alone with the other fields valid: range refusal.
- `case-0011`, `case-0012`: decode and encode with every field at its maximum (25 `ff` bytes then
  `03`, 202 bits).
- `case-0013`, `case-0014`: decode and encode with every field zero.
Each expected value was derived twice: by an independent LSB-first packing of the brief's
layout, and by green references through this scorer. `revision: 2`, and the card now pins the
ledger's digest (`cases_sha256:`).

**What it voids.** Every result for java2/integer-bits on revision 1.

**Proof.** `perfection/receipts/java2/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## java2/integer-bits (java2@p02-int-bits): revision 3

**Root cause.** The revision-2 suite scored one layout (ProbeBits), so a codec that ignored
`widths[]` passed; no row put a value at or above 2^63 (a negative `long`) into a field narrower
than 64 bits, so a signed range check that lets such values through and truncates them passed;
widths outside [1, 64], which the brief says both methods refuse, were never sent; the driver
exited without a record on value text with leading zeros, on a value count that differs from the
field count, on a return code outside the table and on a thrown exception, so those outcomes were
holds rather than completed answers. The brief cited `docs/SPEC.md` §5.1 row 10 (compressed and
ranged floats) as the source of the write refusal.

**The fix.** The slot's revision-3 suite (58 rows, shared by every p02 card) adds three more
layouts (BenchBits, the byte-aligned GaugeBits with widths under 8, EdgeBits), the 2^63 boundary
rows (`case-0024`, `case-0029`, `case-0034`, `case-0035`, `case-0040`..`case-0043`), value-text
rows (`case-0044`..`case-0051`), width 0 and width 65 on both methods (`case-0052`..`case-0055`)
and value-count rows (`case-0056`, `case-0057`). The java2 driver (`scoring/java2/driver_p02.java`):
- passes every width, 0 and 65 included, to `P02.decode` / `P02.encode`;
- passes an encode value list whose count differs from the field count to `P02.encode` as given
  (`values.length != widths.length`);
- reads decimal value text with leading zeros as the same number and passes values from 2^63 to
  2^64-1 to `P02` as the negative `long` with the same bit pattern; answers `value_out_of_range`
  itself only for what a `long` cannot carry: a value above 2^64-1, or text that is not decimal
  digits (empty, signed, letters), so a negative text never becomes the bit pattern of a large
  unsigned value;
- grades a thrown exception or error (`raise`), a return code outside the table and an impossible
  encode result as completed wrong answers.
The brief states that a value-count mismatch is refused with code `2`, that every other value,
2^63 and above included, reaches `encode`, that the referee answers non-digit text itself, that a
thrown exception fails the case, and cites §5.1 rows 2 and 11 for the write refusal (row 10 only
for the `invalid_value` name). The decode surface returns no bit count, so there is no bit-count
check. The three wire faults stay one ledger token; each has rows only its own check catches
(`case-0002`, `case-0017`, `case-0028` exhaustion; `case-0003`, `case-0018`, `case-0037` padding;
`case-0006`, `case-0019`, `case-0027` trailing).

**What it voids.** Every result for java2/integer-bits on revision 2.

**Proof.** `perfection/receipts/java2/integer-bits/` (revision 3, the 58-row suite and the
registered-hook case): the unmodified BASE is fail (gate fail, referee red); a reference is pass
(gate pass, referee green on all 58 rows and `case-hook-0`). Hand mutants of the reference, each
fail with a named row:
- a value-count check missing: gate pass, referee red, `case-0056` (and `case-0057`);
- no width check on decode: gate pass, referee red, `case-0052` (and `case-0054`);
- no width check on encode: gate pass, referee red, `case-0053` (and `case-0055`);
- the ProbeBits widths hard-coded: gate fail, referee red, `case-0015`;
- the width check done as a signed comparison, so values from 2^63 up pass a narrower field:
  gate pass, referee red, `case-0029` (and `case-0033`, `case-0040`..`case-0042`);
- an exception thrown on a short packet: gate fail, referee red, `case-0002` (graded as a raised
  error, also `case-0017`, `case-0028`);
- no trailing check: referee red, `case-0006`; no padding check: referee red, `case-0003`.
A mutant that swaps two wire codes stays green on the referee, as the single wire token intends.
