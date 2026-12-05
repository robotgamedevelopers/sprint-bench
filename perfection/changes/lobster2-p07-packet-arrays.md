# lobster2/packet-arrays (p07-packet-arrays): revision 2

## Root cause

- The hidden cases used one declaration per shape (`fixed 4` and `counted 2..6`), so a codec with
  the count prefix fixed at three bits passed. No case had an empty list, a counted array from
  zero, a count of another width, a count range with no spare code, or the element boundaries.
- The brief names five refusals, but the line bridge folded `past_end`, `trailing_data` and
  `nonzero_padding` into one ledger reason, so a codec that returned the wrong one of the three
  passed, and the brief did not say which wins when two apply.
- The driver refused a negative element token itself, so the one case with a negative element
  never reached the codec's own range check.
- The brief cited `docs/PACKET-WIRE-ALGORITHM.md` §2.4 for the array rule. At BASE the array rule
  is §2.3 (write) and §3.3 (read); §2.4 is the scalar table. It also gave a rule for
  `Min == Max`, a declaration `docs/SPEC.md` §4.6 refuses to compile, without saying whether the
  codec is called with one, and it cited a driver file that is not in the BASE tree.

## The fix

- `scoring/cases/lobster2/p07-packet-arrays.jsonl`: this card's own ledger, 79 rows. The 21
  shared requests are kept in order (case-0000 to case-0020), each refusal now expected by its
  exact token. 58 rows are added: fixed arrays of 1, 2, 3 and 7 elements; counted `0..6` (the
  empty list both ways, padding, a spare byte, no count at all), `0..1`, `1..2`, `0..3`, `3..10`
  (no spare code), `5..9`, `0..255`, `0..256` and `0..1000`; a spare count code on a packet too
  short for its elements; a spare byte together with set padding bits; element boundaries and a
  negative element.
- `scoring/tools/line_bridge.py`: a row whose params carry `native_reason` is answered with the
  refusal token as the codec gave it (five lines, used by this card's rows only).
- `scoring/lobster2/driver_p07.lobster`: a negative element token is parsed and passed to
  `p07_encode`.
- Brief: citations corrected to §2.3, §2.4, §3.2 and §3.3; the domain of the bounds stated
  (`N >= 1`, `0 <= Min < Max`, `Min` may be 0) in place of the `Min == Max` clause; the order of
  the read refusals spelled out and the statement that the exact token is compared; the negative
  control's damaged byte described plainly; the driver sentence no longer cites a file outside
  the BASE tree. No rule of the wire changed.

## Results voided

Every result for lobster2/packet-arrays on revision 1 (brief `8a1af75a…`, shared ledger
`c6954ac4…`).

## Proof

Receipts under `perfection/receipts/lobster2/packet-arrays/`: the unmodified BASE is fail (gate
fail, referee red); a reference is pass on all 79 cases; mutants of that reference are fail with a
named case. By hand, through the same scorer, each with a green gate: a count prefix fixed at
three bits is red on case-0049 (a new row; it passes the 21 old requests); a codec that reports a
short packet as `trailing_data` and a long one as `past_end` is red on case-0004; a codec that
checks the padding bits before the spare byte is red on case-0005. A codec that reports a count
code above the span as `past_end` when the packet is also short is red on case-0017. A codec that
masks a negative element is red on case-0020 (`mutants-by-hand.json`). The four controls whose
candidate prints no reply line (`control-missing-silent`, `control-duplicate-reply-extra`,
`-verdict`, `-verdict-only`) are red with `case exited nonzero` rather than a hold: the lobster2
runner's warning filter exits nonzero when it filters every line, a runner matter outside this card. Every expected value was derived twice: by an independent
computation from the BASE spec (the packet built as one integer), and by the reference through
the scorer.

## lobster2/packet-arrays: revision 3

**Root cause.** The revision-2 case ledger was published by mistake, so its cases no longer test
anything a solver could not have read.

**The fix.** A fresh ledger of 88 cases, kept with the private referee and pinned by the card's
`cases_sha256`. It covers the same classes as before with new bounds and elements: fixed arrays of
one, two, three, five and eight elements; counted arrays whose count takes 1, 2, 3, 8, 9 and 10 bits,
with and without spare codes, at the minimum, the maximum and between, the empty list where the
minimum is 0, and elements at 0, 32768 and 65535; and every refusal by its own token, with the
first-failure order the brief states (a spare count code on a packet too short for any element, a
whole byte left over whatever the padding holds). It shares no request with the revision-2 ledger or
with any other ledger of this slot ever published. The brief and the driver are unchanged.

**What it voids.** Every result for lobster2/packet-arrays on revision 2.

**Proof.** Every expected value was derived twice and the two agree: two models written apart from the
spec at BASE, and a reference implementation through the scorer. Through the scorer: BASE is fail; the
reference is pass on every case; every hand mutant of the earlier review (missing length or element
checks, wrong count widths or count codes, alignment after the count, byte-swapped or signed elements,
the order of the read refusals, a clamped or unchecked count code, a missing or partial packet end,
bits counted with the padding, hard-coded bounds, an empty list with no byte) is fail with a named case.
The receipts are kept with the private referee.

## lobster2/packet-arrays: revision 4

**Root cause.** Four revision-3 cases (the empty list of a counted array from 0: its encode and decode,
a trailing byte after it, and an empty packet) repeat requests that other public ledgers of this slot
had already published, once the scorer's own reporting flag is set aside.

**The fix.** Those four cases leave the scored ledger for a calibration ledger, kept with the private
referee, that is run against the reference but never scored. The scored ledger, pinned by the card's
`cases_sha256`, keeps the other 84 cases and adds 7 new held-back ones of the same classes (empty lists
both ways under other bounds, a whole byte left after an empty count, an empty packet), so every mutant
those four cases caught still fails on a scored case. Overlap with every ledger of this slot ever
published is now checked on the request without the scorer's own flags. The brief and the driver are
unchanged.

**What it voids.** Every result for lobster2/packet-arrays on revision 3.

**Proof.** Every expected value was derived twice and the two agree. Through the scorer: BASE is fail;
the reference is pass on every scored case and on every calibration case; every hand mutant is fail on a
named scored case. The receipts are kept with the private referee.
