# go2/packet-structs-and-unions (p08-packet-structs-unions): revision 2

## Root cause

- The brief asks for two codecs: `p08` helpers in the rendered slot template, and the standalone
  `run`. The trial driver built and called only the standalone file, so the template helpers were
  never exercised by the referee: a candidate that left the template at the BASE stub, or wrote
  helpers that accept a reserved union tag or report the wrong refusal, passed every case. The
  brief named no signature for the helpers, so nothing could call them.

## The fix

- Brief: THE TASK step 1 now gives the four helper signatures (`p08WriteArmsDisagree`,
  `p08ReadArmsDisagree`, `p08WriteHoldsUneven`, `p08ReadHoldsUneven`, fields as `uint64`, FLAG as
  `bool`), names the `Refused` reasons of the read helpers (`value_out_of_range` at the tag,
  `past_end`), and says that a read helper may run the packet-end check itself or leave it to the
  shared `Finish`, which the caller runs after a successful read either way. A new section,
  RENDERED TEMPLATE CALL SURFACE, says how the referee renders the shared runtime and the slot
  template as package `main`, builds them apart from the standalone file with its own driver, what
  it calls for each layout and what it checks. No rule of the wire changed.
- `scoring/go2/driver_p08_template.go`: the trusted template driver. It answers the slot's token
  line ending in `template` through the four helpers and the shared `Finish`, in the slot's normal
  reply format. A write error must be an `*InvalidValue` with nothing written; a read error must be
  a `*Refused` with one of the slot's read-side reasons, and a refused union tag must leave the
  cursor just after the tag; a failed `Finish` is named by the driver (`trailing_data` when a whole
  byte is left, else `nonzero_padding`); anything else is a reply the ledger never expects.
- A template helper that panics is answered `refuse solver_exception`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- The card's private ledger keeps every revision-1 row unchanged and in order, and adds rows on the
  template surface (`"surface": "template"`) with fresh inputs: both layouts in both directions
  (each FLAG side, each union arm), each write refusal the brief names (a LEAD of 32, an A past
  its width on the taken side, a B past its width on the taken side, a TAG of 3, a narrow and a
  wide arm past their widths, a TAIL past its width in each layout) and the read refusals (a TAG
  of 3, with and without the rest of the packet; short fields; trailing data; nonzero padding;
  trailing data over nonzero padding).
- `panel.json` regenerated.

## Results voided

Every result for go2/packet-structs-and-unions on revision 1.

## Proof

Through the same scorer: the unmodified BASE is fail (referee red); a reference written from the
brief is pass on every case, template rows included; the reference with the template reverted to
the BASE stub is red on a named template row (`template_build_failed`); the reference with a
template read helper that does not refuse the reserved union tag is red on a named template row.
Every expected value was derived twice: by an independent computation from the BASE spec (each
packet as one integer, fields LSB-first) and by the reference through the scorer.

The reference with a panic planted in `p08ReadArmsDisagree` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
