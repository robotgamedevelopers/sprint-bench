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

## goose2/packet-arrays (goose2@p07-packet-arrays): revision 4

**Root cause.** The brief promises that `p07_encode` and `p07_decode` append to the caller's `out`,
and append nothing on refusal. The trusted driver always called them with an empty `out` and, on
a refusal, printed the token and returned without looking at `out`. So neither promise was ever
observed. A codec that overwrote the caller's first element passed every revision 3 row, and so
did one that appended to `out` before refusing.

**The fix.**
- The goose2 p07 driver gains two requests, `encode-buffer` and `decode-buffer`, with the same
  five-token shape. Each calls the codec with an `out` that already holds elements: bytes
  `174, 57` for encode, values `701, 9901` for decode. It replies
  `observed STATUS BITS|- V1 V2 ...` with the returned status, the bit count when the status is 0,
  and every element of `out` afterwards, prefix included, whatever the status.
- `tools/line_bridge.py` sends those requests only for ledger rows that carry
  `"goose_append": true`, and grades the reply as `{status, output, bits}`. On success the whole
  array must be the prefix followed by the new data. On refusal it must be exactly the prefix,
  with the expected status. Every other row of every slot is translated exactly as before.
  `scoring/test_goose_p07_buffer.py` checks that no public row carries the field. It also checks
  that each public p07 row keeps its token line and its reply.
- The card's ledger keeps its 75 revision 3 rows and adds 18 fresh rows with that field. Eight
  are successes: fixed lengths 2 and 3, counted `[1..5]`, `[2..9]` and `[3..3]`, `[1..1]`, and an
  empty list written and read. Ten are refusals: a short list, a long list, a late element past
  `uint16`, a first element past `uint16` and an empty list on encode, then a spare count code,
  a packet one element short, one byte for five elements, a trailing byte and nonzero padding on
  decode.
- Brief: one sentence states the caller-owned output contract. Existing elements are kept in
  place, new data is appended on success, and `out` is unchanged on refusal. The second return
  value is unspecified on refusal. `revision: 4`, `cases_sha256` updated.

**What it voids.** Every result for goose2/packet-arrays on revisions 1 to 3.

**Proof.** BASE is fail (gate fail, referee red, build error). A reference is pass at gate and
referee on all 93 rows and the three hook cases; on revision 3 the same reference and the three
mutants below are all pass. Each mutant of the reference is red at the referee on a named row:
- the caller's first element overwritten by the first new byte or element: `case-0075` (gate pass);
- data appended before refusing (encode writes the packed bytes before the element check,
  decode appends each element as it reads it): `case-0085` (gate pass), also `case-0089` to `case-0091`;
- data written from index 0 of the caller's output: `case-0075` (gate pass);
- the revision 3 mutants stay red where they were: `case-0071`, `case-0027`, `case-0032`,
  `case-0037`, `case-0021`, `case-0032`.
Receipts: `perfection/receipts/goose2/packet-arrays/`.

## goose2/packet-arrays (goose2@p07-packet-arrays): revision 5

**Root cause.** The revision 4 refusal rows with caller-owned output refused early. On encode
they refused on the count or the first element, and the one late bad element was in a counted
list. On decode the only fixed truncations cut a short packet. A codec that streams into the
caller's `out` and refuses late passed every row: a fixed-array writer that writes each element
as it checks it, or a counted-array reader that appends each element as it reads it and so leaves
the earlier elements behind when a later element is cut off. Both broke the brief's "on refusal,
leave `out` exactly as it was".

**The fix.** The ledger keeps its 93 revision 4 rows and adds 24 fresh rows with caller-owned
output. Each refusal comes late, after several good elements, and sits beside a lawful neighbour.
- Encode: fixed `[5]` with a bad fifth element, `[4]` with a bad fourth, and `[6]` with a bad
  fifth. Counted `[0..6]` with a bad fifth, `[2..8]` with a bad seventh, and `[5..5]` with a bad
  fifth. Each expects the output to be exactly the prefix.
- Decode: fixed `[5]` with the fifth element cut and with it missing, `[4]` with the fourth cut.
  Counted `[1..6]` with the fifth cut, `[0..7]` with the fourth missing, and `[6..6]` with the
  sixth cut. Then a trailing byte and nonzero padding after five counted elements, and a trailing
  byte after five fixed elements.
- The brief, the driver and the bridge are unchanged. `revision: 5`, `cases_sha256` updated.

**What it voids.** Every result for goose2/packet-arrays on revisions 1 to 4.
