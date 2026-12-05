## goose2/packet-arrays (goose2@p07-packet-arrays): revision 2

**Root cause.** The brief introduced its token grammar with "The driver speaks
`tools/line_bridge.py`'s token line". That file is not in the tree at the card's BASE (it is
the referee's own file), so the sentence pointed outside the card. The token grammar that
followed it was complete without the file.

**The fix.** Brief only; the ledger, the driver and the scorer are unchanged. The sentence now
begins "The referee's driver passes the request as a token line" and names no file. Everything
after those words, the grammar included, is byte for byte the same. `revision: 2`. No
requirement changed.

**What it voids.** Every result for goose2/packet-arrays on revision 1.

**Proof.** `perfection/receipts/goose2/packet-arrays/`: the unmodified BASE is not
green, a reference is green at gate and referee on every row, and a mutant of the reference is
red at the referee with a named case (`case-0008`, a mismatch). The change of words changes no
behaviour.

## goose2/packet-arrays (goose2@p07-packet-arrays): revision 3

**Root cause.** The card was scored on the shared 21-row ledger. It has one counted declaration,
`[2..6]` (a 3-bit count), and one fixed length, 4. So a codec that hard-codes the count width,
takes it from `bits_required(0, Max)` instead of `bits_required(0, Max - Min)`, or ignores the
fixed length passed every row. No row had an empty list or a zero-bit count. The three packet-end
refusals (`past_end`, `nonzero_padding`, `trailing_data`) reached the judge as the single token
`wire`. A decoder that swapped them, or reported every end fault as one of them, also passed. The
brief cited PACKET-WIRE-ALGORITHM §2.4 (`WRITE_SCALAR`) for the array rows; they are §2.3
(`WRITE_FIELD`) and §3.3 (`READ_FIELD`). It also described the goose binary lookup's last fallback
as `$GOOSE`, where `foundation_test.go`'s `gooseBinary` lists the SDK paths.

**The fix.**
- The card's own ledger, 75 rows. The 21 shared rows are kept as they are, with the `wire` token
  where it matches BASE. 54 rows are added, and every added refusal row names its native token.
  - Fixed lengths 1, 3 and 6, in both directions, with a short packet, a trailing byte, a long and
    an empty list, and an element past `uint16`.
  - Counted declarations with count widths 1 (`[0..1]`), 2 (`[1..4]`), 3 from a span below Max
    (`[3..10]`, `[4..9]`; `bits_required(0, Max)` is 4) and 5 (`[5..36]`; 6 from Max), plus 9
    (`[0..300]`) and a zero-bit count (`[2..2]`).
  - Empty lists (`[0..1]`, `[0..12]`) and the first spare code of `[2..6]` and `[4..9]`.
  - For each end fault, a row that only that check catches. A packet with set padding and a whole
    trailing byte is `trailing_data`, the §3 `END` order.
- Brief: the citation reads "§2.3 and §3.3 (the fixed and counted array rows of `WRITE_FIELD` and
  `READ_FIELD`, with §3.2 `GET_RANGED` for the count code)". The goose check sentence names
  `gooseBinary(t)` in `foundation_test.go` and its fallbacks as that file lists them. No
  requirement changed. `revision: 3`, `cases_sha256` added.
- The driver and the scorer are unchanged. The goose2 driver already prints the native token, and
  rows carrying `native_reason` are compared on it.

**What it voids.** Every result for goose2/packet-arrays on revisions 1 and 2.

**Proof.** BASE is fail (gate fail, referee red). A reference is pass at gate and referee on all
75 rows and the hook cases. Each mutant of the reference below is red at the referee on a named
new row:
- the padding checked before the trailing byte: `case-0071` (gate pass);
- every end fault reported as `trailing_data`: `case-0027` (gate also fails);
- a count width hard-coded to 3 bits: `case-0032` (gate pass);
- the count width taken from Max: `case-0037` (gate pass);
- a fixed array always four long: `case-0021` (gate pass);
- an empty list refused on write: `case-0032` (gate also fails).
