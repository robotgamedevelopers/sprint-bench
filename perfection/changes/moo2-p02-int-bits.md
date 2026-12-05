## moo2/integer-bits (moo2@p02-int-bits): revision 2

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

**What it voids.** Every result for moo2/integer-bits on revision 1.

**Proof.** `perfection/receipts/moo2/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## moo2/integer-bits (moo2@p02-int-bits): revision 3

**Root cause.** The revision-2 suite scored one layout (ProbeBits), so a module that ignored
`widths` passed; it sent no value text other than canonical digit strings, so an encoder that read
an empty string as zero, accepted a sign, or refused leading zeros passed, although the brief names
all three; and the driver itself died on a width outside [1, 64], on a value count other than the
field count, on a candidate that raised and on a reply outside the contract, so none of those
reached the candidate as a scored case and the driver's own failures were holds rather than
completed answers. The brief said the referee always passes valid widths.

**The fix.** The slot's revision-3 suite (58 rows, shared by every p02 card) adds three more
layouts (BenchBits, the byte-aligned GaugeBits with widths under 8, EdgeBits), the 2^63 boundary
rows (`case-0024`, `case-0029`, `case-0034`, `case-0035`, `case-0040`..`case-0043`), value-text
rows (`case-0044`..`case-0051`: signed, leading-zero, empty and non-digit text), width 0 and width 65
on both calls (`case-0052`..`case-0055`) and value-count rows (`case-0056`, `case-0057`). The moo2
driver (`scoring/moo2/driver_p02.moo`):
- passes every width, 0 and 65 included, to `decode` / `encode`;
- passes every value text unchanged (an empty item between commas is the empty string) and the value
  list with its own count, so every value refusal is the candidate's own; nothing is answered by the
  driver;
- answers `raise` when the candidate raises (or the module raises while loading) and a named
  malformed reply when a result is outside the contract: both are completed wrong answers;
- passes an `invalid_value` refusal from `decode` (a width outside [1, 64]).
The brief now states that both calls refuse a width outside 1..64 with `invalid_value` (checked first
on decode), that `encode` refuses a value count other than the field count, and spells out that
leading zeros keep the number (and do not hide an overflow) while an empty string, a sign, a space, a
letter or an exponent are not decimal digit strings. The three wire faults stay one ledger token;
each has rows only its own check catches (`case-0002`, `case-0017`, `case-0028` exhaustion;
`case-0003`, `case-0018`, `case-0037` padding; `case-0006`, `case-0019`, `case-0027` trailing).
The decode call returns no bit count on this card, so there is none to check.

**What it voids.** Every result for moo2/integer-bits on revision 2.

**Proof.** `perfection/receipts/moo2/integer-bits/`: the unmodified BASE is fail (gate fail, referee
red: the stub does not load standalone); a reference is pass, green on all 58 rows and both hook
cases (`case-hook-0` registered slot, `case-hook-1` assembled runtime). Hand mutants of the
reference, each fail with the rows named (the first one is the referee's case):
- widths hard-coded to ProbeBits: `case-0015` (and every other non-ProbeBits row);
- the value range checked as signed 64-bit (values at or above 2^63 refused): `case-0001`,
  `case-0012`, `case-0035`, `case-0043`;
- no width check: `case-0052`..`case-0055` (gate pass);
- no value-count check: `case-0057` (gate pass);
- leading zeros refused: `case-0046` (gate pass);
- an empty value read as zero: `case-0048` (gate pass);
- a leading `+` stripped: `case-0049` (gate pass); a leading sign of either kind stripped and the
  empty value read as zero: `case-0044`, `case-0045`, `case-0048`, `case-0049` (gate pass);
- an error raised on a non-digit instead of the refusal: `case-0044`, `case-0045`, `case-0049`,
  `case-0050`, `case-0051`, each a completed wrong answer;
- no padding check: `case-0003`, `case-0018`, `case-0037`;
- no trailing check: `case-0006`, `case-0007`, `case-0019`, `case-0027`.
A mutant that swaps two wire refusals stays green on the referee, as the single wire token intends.
