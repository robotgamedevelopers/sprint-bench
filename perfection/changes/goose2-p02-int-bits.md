## goose2/integer-bits (goose2@p02-int-bits): revision 2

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

**What it voids.** Every result for goose2/integer-bits on revision 1.

**Proof.** `perfection/receipts/goose2/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## goose2/integer-bits (goose2@p02-int-bits): revision 3

**Root cause.** Three holes. (1) Every scored row carried the brief's one example layout, so a
slot that ignored `widths` and hard-coded that layout passed. (2) The brief requires status `4`
(`value_out_of_range`) for a width outside [1, 64] on both calls and for an encode whose value
count differs from the width count, but the trusted driver exited before calling the slot on
either input, so neither requirement reached the candidate; the driver also refused value text
with leading zeros and exited on an empty value. (3) Two minor brief defects: the description of
the goose binary the test helper uses did not match `gooseBinary` at BASE, and the brief offered
an unexported helper in the Go file to a test package (`goose2_test`) that cannot reach it.

**The fix.** The card pins the shared revision-3 suite (58 rows: three further layouts, values at
and above 2^63 in narrower fields, value text, widths 0 and 65, value lists). The driver
(`scoring/goose2/driver_p02.goose`) now passes every width as given and the value list as given
(its count may differ from the width count) to `p02_decode` / `p02_encode`; values at and above
2^63 travel as `u64` and reach the candidate in every field. Decimal value text with leading
zeros is the same number; text the `u64` interface cannot carry (empty, signed, other characters,
above 2^64-1) is answered `value_out_of_range` by the driver. A reply the driver can check and
finds wrong (a status outside the table, a decode value count other than the width count, an
encode byte count other than ceil(bits/8)) is now a named refusal no row expects (red), where it
used to end the driver with no record (a hold). The brief now states that the
referee sends widths outside [1, 64] on both calls and mismatched value counts, names
`gooseBinary(t)` for the binary, and drops the unexported-helper clause. The wire collapse
(`past_end`, `nonzero_padding`, `trailing_data` graded as one `wire` reason) is kept by ruling;
each of the three checks has rows that only it catches (see the proof).

**What it voids.** Every result for goose2/integer-bits on revision 2.

**Proof.** The unmodified BASE is fail (gate fail, referee red: the candidate does not build
against the driver). A reference is pass (gate pass, referee green on all 58 rows and the 3 hook
cases). Hand mutants of the reference, each fail with a named case unless marked:
- the example layout hard-coded, `widths` ignored: `case-0015`;
- the value range checked as a signed 64-bit integer: `case-0024` (gate pass); checked signed for
  widths under 63 only: `case-0033` (gate pass);
- no width check: `case-0052`;
- a value list longer than the widths encoded over the shorter list: `case-0057` (gate pass);
- no count check at all, indexing past a short value list: hold, not fail (`case-0056`: a Goose
  runtime abort cannot be caught, so the case ends with no record; never green);
- padding unchecked: `case-0003`; a trailing byte accepted: `case-0006`; a short packet read as
  zeros: `case-0002` (each wire check has its own rows: short `case-0002`, `case-0017`,
  `case-0028`; padding `case-0003`, `case-0018`, `case-0037`; trailing `case-0006`, `case-0007`,
  `case-0019`, `case-0027`);
- a decode that returns one value fewer than the widths: `case-0000` (the driver's named refusal).

Receipts (`perfection/prove.py`): `perfection/receipts/goose2/integer-bits/` (base red, reference
green, mutant red, the controls).
