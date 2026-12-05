## scala/integer-bits (scala@p02-int-bits): revision 2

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

**What it voids.** Every result for scala/integer-bits on revision 1.

**Proof.** `perfection/receipts/scala/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate pass, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## scala/integer-bits (scala@p02-int-bits): revision 3

**Root cause.** Every scored row ran against one compiled declaration (ProbeBits), and the JVM
route refused any other layout. A hook that emits a trial bridge written for ProbeBits alone, with
its widths hard-coded instead of taken from the checked IR, passed every row although the brief
asks for compiler-computed layout from IR. The brief also showed the unit with semicolons, which
the grammar does not have.

**The fix.** The slot's revision-3 suite (58 rows, shared by every p02 card) adds three more
layouts (BenchBits, the byte-aligned GaugeBits with widths under 8, EdgeBits), the 2^63 boundary
rows, value-text rows, width 0 and width 65 rows and value-count rows. The JVM route
(`scoring/tools/trial_jvm.py`) now builds the published ProbeBits unit and each further
declaration (`scoring/jvm/p02/*.schema`) separately, through the candidate's own generator in its
own clean directory into its own jar, the second-declaration mechanism generalised to several
alternates, and routes each request by `params.schema.type`. Every value text (leading zeros,
empty, signed, non-digit, 2^63 and above, above 2^64-1) reaches the candidate as the JSON string it
is. Rows no declaration can express (a width outside 1..64: `case-0052`..`case-0055`; a value
list: `case-0056`, `case-0057`) are answered `range` by the adapter itself and never reach the
candidate; the brief promises neither. The brief now says the harness compiles each packet
declaration of `bits(N)` and full-range `uintN` fields on its own, that reply keys and widths
follow `params.schema.fields`, and that value text other than ASCII digits is refused `range`; it
shows the ProbeBits unit one field per line. scala: the brief cited a packet-end README that is absent at BASE; it now cites docs/SPEC-CONFORMANCE.md (Packet end and the logical bit count) and test/packet-end/PacketEnd.schema, both present at BASE. The three wire faults reach the candidate
and each has rows only its own check catches.

**What it voids.** Every result for scala/integer-bits on revision 2.

**Proof.** `perfection/receipts/scala/integer-bits/`: the unmodified BASE is fail (gate fail, referee
red); a reference is pass, green on all 58 rows. Hand mutants of the reference: the generated
codec using ProbeBits widths by position whatever the declaration says: fail (gate pass, referee red,
`case-0015`); the bits(N) width check done in signed 64-bit and the value masked to its width:
fail (gate pass, referee red, `case-0024`). A bridge written for ProbeBits alone (no entry point
for the other declarations) leaves those cases without a record: hold, never pass.
