# rust2/packet-structs-and-unions: revision 3

## Root cause

The card was scored on the shared slot ledger `scoring/cases/p08-packet-structs-unions.jsonl`
(16 rows: five accepted writes, five accepted reads, six refused reads). The brief requires five
writer refusals (`invalid_value`), but no row refused a write, so a writer that masks an
out-of-domain value to its field width, refuses with another code, or refuses one step too early
at a field's maximum scored green. A TAG of 3 on encode could not reach the codec at all: the line
transport refused to translate it. The end-of-packet check was scored only on `HoldsUneven`, so
an `ArmsDisagree` reader that never ran it scored green. The one bad-tag row was a complete
packet, so a reader that checked the tag only after reading the body scored green too. The brief
also left open whether the untaken `ArmsDisagree` argument is checked on encode.

## The fix

- The card has its own complete ledger, `scoring/cases/rust2/p08-packet-structs-unions.jsonl`
  (56 rows, private, pinned by `cases_sha256`). It keeps the 16 shared rows unchanged and in
  order, and adds 40: an `invalid_value` write for each field one step past its width on each
  live branch of both layouts (LEAD, A with FLAG 1, B with FLAG 0, TAIL on both `ArmsDisagree`
  paths, the narrow and wide arms, TAIL after each union arm) and for TAG 3, each beside an
  accepted write at that field's maximum (the wide arm also at the 32-bit group boundary);
  accepted writes with an out-of-width untaken argument; `trailing_data` after both
  `ArmsDisagree` paths; `ArmsDisagree` reads at the maxima and short reads; `value_out_of_range`
  for TAG 3 in a one-byte packet (with and without a set bit after the tag) and in an over-long
  packet (decoding stops at the tag, so neither is `past_end` nor `trailing_data`); and
  `HoldsUneven` padding, trailing-byte and short reads after each arm.
- The line transport passes an encode TAG of 3 to the codec with ARM 0
  (`scoring/tools/line_bridge.py`, unit test `scoring/test_p08_bridge_reserved_tag.py`), so the
  refusal is the candidate's own.
- The brief states the BASE rule for the untaken side: only the taken branch is written
  (PACKET-WIRE-ALGORITHM §2.2), so the untaken argument is neither written nor checked against its
  width; the writer refusals name the B of 8 beside the A of 2048.
- The trial driver contract no longer names a file the solver cannot see at BASE: the runtime is
  copied "next to the referee's own driver source", built "with `rustc --edition 2021 -O`".

The shared ledger is unchanged, so no other language of this slot changes in revision or result.
No row sends a token the referee's driver answers on its own (every value is decimal and fits a
signed 64-bit integer).

## What this voids

Every result for `rust2/packet-structs-and-unions` on revisions 1 and 2.

## Proof

Every expected value was derived twice: by an independent computation from
`docs/PACKET-WIRE-ALGORITHM.md` at BASE (§1.1, §1.4, §2.2, §2.4, §2.6, §3, §3.5), and by the
card's reference implementation run through this repository's scorer (green on all 56 rows).
Receipts are in `perfection/receipts/rust2/packet-structs-and-unions/`: BASE is red, the reference is
green, and named mutants of the reference are red at the referee on the new rows: a writer that
masks instead of refusing (`case-0016`), a writer that refuses each field's maximum
(`case-0017`; its own public gate stays green), a writer that refuses with the reader's code,
a writer that accepts TAG 3, an `ArmsDisagree` reader without the end check, and a reader that
checks TAG 3 only after the body.

# rust2/packet-structs-and-unions: revision 4

## Root cause

Two wrong writers and readers still scored green on revision 3. A writer that narrows a field to
the integer type it is stored in (LEAD to a byte, say) before checking its domain accepts a LEAD
of 256 as 0: every revision-3 writer refusal was within the storage width, so none saw the
narrowing. A reader that checks the unused bits of the final body byte before looking for a whole
trailing byte answers `nonzero_padding` where `END` (PACKET-WIRE-ALGORITHM §3) answers
`trailing_data`; only one calibration row had dirty padding and a trailing byte together. A
union TAG wider than two bits could not reach the codec at all: the line transport refused to
translate it.

## The fix

- The card's ledger `scoring/cases/rust2/p08-packet-structs-unions.jsonl` (private, pinned by
  `cases_sha256`) keeps its 56 revision-3 rows unchanged and in order and adds 57:
  - writes past each field's storage width, all `invalid_value`: LEAD in both layouts, A, B,
    TAIL on both `ArmsDisagree` paths, the `HoldsUneven` TAIL, TAG and the narrow arm, each at
    2^S (narrows to 0), 2^S plus the field's maximum (narrows to the maximum) and 2^(S+1)-1 for a
    byte or 16-bit storage S (LEAD and TAG also at 2^S+1), each beside an accepted write at the
    field's maximum. The 37-bit wide arm is already stored in the full 64-bit argument, so no
    wider value can be passed to it.
  - `END` precedence on `HoldsUneven` after each arm (18, 21 and 55 bits): a set unused bit
    together with a trailing zero byte and with a trailing nonzero byte (`trailing_data`), the
    same set bit alone (`nonzero_padding`), a clean packet with a trailing byte
    (`trailing_data`) and the clean packet (accepted). `ArmsDisagree` packets are 16 or 24 bits
    and have no unused bits, so there the rows are a trailing byte with its high bit set
    (`trailing_data`) beside the clean packet.
- The line transport passes any canonical decimal union TAG past the named arms (the reserved 3 or
  wider) to the codec with ARM 0 (`scoring/tools/line_bridge.py`, unit test
  `scoring/test_p08_bridge_reserved_tag.py`), so the refusal is the candidate's own.

The brief is unchanged: it already refuses every write-side value outside its field's domain and
gives `trailing_data` precedence over padding. Every new value is canonical decimal below 2^63, so
each reaches the candidate. The shared ledger is unchanged.

## What this voids

Every result for `rust2/packet-structs-and-unions` on revision 3.

## Proof

Every expected value was derived twice: by an independent computation from
`docs/PACKET-WIRE-ALGORITHM.md` at BASE, and by the card's reference implementation run through
this repository's scorer (green on all 113 rows). Receipts are in
`perfection/receipts/rust2/packet-structs-and-unions/`. Named mutants of the reference are red on
the new rows: a writer that narrows LEAD to a byte before checking it (`case-0056`), a writer that
narrows every field to its storage type (`case-0056` onward, one row per field), and a reader
that checks final-byte padding before a trailing byte (`case-0094`). Every revision-3 mutant
stays red.
