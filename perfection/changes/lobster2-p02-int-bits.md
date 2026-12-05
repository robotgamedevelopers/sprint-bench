## lobster2/integer-bits (lobster2@p02-int-bits): revision 2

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

**What it voids.** Every result for lobster2/integer-bits on revision 1.

**Proof.** `perfection/receipts/lobster2/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## lobster2/integer-bits (lobster2@p02-int-bits): revision 3

**Root cause.** Revision 2 scored one layout (ProbeBits) only, so a runtime with hard-coded
widths passed; no value of 2^63 or more (a negative `int`) went into a field narrower than 64
bits, so a signed-only fit check passed; the driver discarded the decode bit count the brief
requires; and the driver itself answered a value-count mismatch and widths outside 1..64, so the
brief's count refusal never reached the candidate.

**The fix.** The card pins the revision-3 shared suite (58 rows: BenchBits, GaugeBits and EdgeBits
layouts beside ProbeBits, values at and above 2^63 in narrow and 64-bit fields, value-text rows,
width 0 and 65, value lists of the wrong length). `scoring/lobster2/driver_p02.lobster`:
- every width reaches `p02_decode`/`p02_encode` as given, 0 and 65 included;
- an encode value list reaches `p02_encode` as given, its count included;
- a value text of decimal digits (leading zeros allowed) up to 2^64-1 reaches `p02_encode` as its
  64-bit pattern; an empty, signed or non-digit text, or one above 2^64-1, has no pattern of its own
  and the driver answers the range refusal itself (a negative text never aliases a value of 2^63
  or more);
- an ok decode whose returned bit count differs from the sum of the widths is answered as the named
  mismatch `wrong_decode_bits`.
The brief now states that a width outside 1..64 returns status 4 on either call, before any other
check, that the referee passes value lists of another length, and that the decode bit count is
checked. The three wire faults keep the one ledger reason; each has rows only its own check
catches (case-0002, case-0017, case-0028 past the end; case-0003, case-0018, case-0037 padding;
case-0006, case-0019, case-0027 trailing data).

**What it voids.** Every result for lobster2/integer-bits on revision 2.

**Proof.** The unmodified BASE is fail (gate fail, referee red). A reference written to the
revision-3 brief is pass, green on all 58 rows and the hook case. Hand mutants of it, each fail
with a named case:
- widths hard-coded to ProbeBits: `case-0016` (gate fail, referee red);
- fit check as a signed comparison: `case-0029` (gate fail, referee red);
- decode bit count from the byte length: `case-0000` (gate fail, referee red);
- no width check: `case-0052` (gate pass, referee red);
- no value-count check: `case-0056` (gate pass, referee red);
- no exhaustion check: `case-0002`; no trailing-data check: `case-0006`; no padding check:
  `case-0003` (each gate fail, referee red).
