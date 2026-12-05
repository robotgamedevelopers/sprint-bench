# go2/128-bit-integers-and-fixed-point (p05-int128-fixed): revision 4

## Root cause

- The brief asks for two codecs: `p05` helpers in the rendered slot template, and the standalone
  `run`. The trial driver built and called only the standalone file, so the template helpers were
  never exercised by the referee: a candidate that left the template at the BASE stub, or wrote
  helpers that clamp an offset above the span or report the wrong refusal, passed every case. The
  brief named no signature for the helpers, so nothing could call them.

## The fix

- Brief: THE TASK step 1 now gives the four helper signatures (`p05WriteUint128`,
  `p05ReadUint128`, `p05WriteRanged`, `p05ReadRanged`, values as `*big.Int`), says that the
  ranged helpers take the bounds on the wire (the raw bounds `MIN * 2^F`/`MAX * 2^F` for
  `fixed` and `ufixed`), names the `Refused` reasons of the read helpers (`past_end`,
  `value_out_of_range`), and says that a read helper reads only the field while the caller runs
  the shared `Finish`. A new section, RENDERED TEMPLATE CALL SURFACE, says how the referee renders
  the shared runtime and the slot template as package `main`, builds them apart from the standalone
  file with its own driver, what it calls for each layout and what it checks. No rule of the wire
  changed.
- `scoring/go2/driver_p05_template.go`: the trusted template driver. It answers the slot's token
  line ending in `template` through the four helpers and the shared `Finish`, in the slot's normal
  reply format. A write error must be an `*InvalidValue` with nothing written; a read error must be
  a `*Refused` with one of the two field reasons; anything else is a reply the ledger never
  expects.
- A template helper that panics is answered `refuse solver_exception`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- The card's private ledger keeps every revision-3 row unchanged and in order, and adds rows on the
  template surface (`"surface": "template"`) with fresh inputs: `uint128`, `int128` (a span wider
  than 64 bits, a 128-bit span and equal bounds), `fixed` (a narrow and a wider-than-64-bit
  offset) and `ufixed` (including equal bounds), in both directions, with every refusal token.
- `panel.json` regenerated.

## Results voided

Every result for go2/128-bit-integers-and-fixed-point on revision 3 and earlier.

## Proof

Through the same scorer: the unmodified BASE is fail (referee red); a reference written from the
brief is pass on every case, template rows included; the reference with the template reverted to
the BASE stub is red on a named template row (`template_build_failed`); the reference with a
template read helper that clamps an offset above the span instead of refusing is red on a named
template row. Every expected value was derived twice: by an independent computation from the BASE
spec (the field as one integer, LSB-first) and by the reference through the scorer.

The reference with a panic planted in `p05ReadUint128` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
