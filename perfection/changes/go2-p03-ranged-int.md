# go2/ranged-integers (p03-ranged-int): revision 2

## Root cause

- The brief asks for two codecs: a ranged-integer codec over the slot's own LSB-first bit cursor in
  the rendered slot template, and the standalone `p03Decode` / `p03Encode`. The trial driver built
  and called only the standalone file, so the template was never exercised by the referee: a
  template left at the BASE stub (`package {{.Package}}` only), or one that clamps an offset above
  the span, did not change a single case. The brief named no signature for the template codec, so
  nothing could call it.

## The fix

- Brief: THE TASK step 1 now names the template's types and functions exactly (`p03BitWriter`,
  `p03NewWriter`, `p03PutRanged`, `p03BitsWritten`, `p03WriterFinish`, `p03BitReader`,
  `p03NewReader`, `p03GetRanged`, `p03BitsRead`, `p03ReaderFinish`, `p03BitsRequired`), their
  errors (the shared runtime's `*InvalidValue` for a write outside the range, `*Refused` with
  `past_end` or `value_out_of_range` from the field read and `trailing_data` or `nonzero_padding`
  from the read-side END), and the golden test bullet in those names. A new section, RENDERED
  TEMPLATE CALL SURFACE, says how the referee renders the shared runtime and the slot template as
  package `main`, builds them apart from the standalone file with its own driver, and what it
  checks. No rule of the wire changed; the standalone contract is unchanged.
- `scoring/go2/driver_p03_template.go`: the trusted template driver. It reads the same JSON
  request as `scoring/go2/driver.go` (with `"surface": "template"` in `params`), calls the template
  helpers once per request, checks the bit count against `p03BitsRequired` and runs the END after a
  read, and prints one JSON record of the same shape. A write error that is not an
  `*InvalidValue`, or a read error that is not a `*Refused` with the token the rules assign, is
  reported as `other_error`, which no case expects.
- A template helper that panics is answered `{"ok":false,"reason":"solver_exception"}`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- `scoring/cases/go2/p03-ranged-int.jsonl`: this card's own ledger. The shared rows are kept
  unchanged and in order; rows on the template surface are added for both directions: accepts on a
  shifted range, a zero-crossing span above 2^31, the full `int64` range, a span above 2^63, a
  singleton and a small range; each read refusal (an offset above the span under one and two 32-bit
  groups, a short packet, a trailing byte, a non-empty singleton, nonzero padding); and the write
  refusals (above, below, an inverted range, `int64` minimum below the range).
- `panel.json` regenerated.

## Results voided

Every result for go2/ranged-integers on revision 1 (brief `c2c38f48…`, shared ledger `e2e811a8…`).

## Proof

Through the same scorer: the unmodified BASE is fail (gate fail, referee red); a reference written
from the brief is pass on every case, the template rows included; the reference with its template
reverted to the BASE stub is red on the first template row (`template_build_failed`); the reference
with one template helper given wrong logic and the right signatures is red on a named template row.
Every expected value was derived twice: an independent computation from the BASE spec and the
reference through the scorer.

The reference with a panic planted in `p03GetRanged` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
