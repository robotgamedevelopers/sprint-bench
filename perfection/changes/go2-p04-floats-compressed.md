# go2/floats-and-compressed-floats (p04-floats-compressed): revision 2

## Root cause

- The brief asks for two codecs: `p04` helpers in the rendered slot template
  (`runtime/slot_p04-floats-compressed.go.tmpl`), and the standalone file of the trial contract.
  The trial driver built and called only the standalone file, so the template was never compiled
  or called by the referee: a candidate that left the template as the BASE stub, or wrote it with
  a wrong quantizer, a missing refusal or a wrong width, was still green.
- The brief described the template helpers by role only (raw-bit float reads and writes, a
  parameter fold, the compressed value write and read) and named no signature, so nothing outside
  the candidate's own test could call them.

## The fix

- Brief, THE TASK step 1: the seven helpers are named with exact signatures over the shared
  `*BitWriter` / `*BitReader`: `p04ReadFloat32`, `p04WriteFloat32`, `p04ReadFloat64`,
  `p04WriteFloat64`, `p04CompressedFold`, `p04WriteCompressed` (takes the float32 value and runs
  the §2.5 quantization) and `p04ReadCompressed` (the §3.4 decode). Read errors are `*Refused`,
  write errors `*InvalidValue` that leave the writer untouched; read helpers read only their field
  and the caller runs `Finish`. A new section, RENDERED TEMPLATE CALL SURFACE, says how the referee
  renders and builds the template and what each call is checked for. No rule of the wire changed.
- `scoring/go2/driver_p04_template.go`: the trusted template driver, built with the rendered
  shared runtime and the rendered slot template apart from the standalone file. It answers the
  slot's token line with `template` last, in the slot's normal reply formats:
  `float32` / `float64` decode and encode (the read helpers then `Finish`; the write helpers);
  `compressed_float` decode (`ok BITS STEP`: the fold, then the read helper over the packet, then
  `Finish`; it checks the width the helper consumed); `compressed_value` decode (`ok VALUEBITS`: a
  step packed at the fold's width by the shared writer, decoded by the read helper); and
  `compressed_value` encode (`ok STEP`: the value write, which takes a float32 value, so it uses
  the `compressed_value` layout, whose encode input is a float32 bit pattern and whose reply is
  the step; the driver checks the width written, zero padding and the step bound). A read error
  that is not a `*Refused`, a write error that is not an `*InvalidValue` or that moved the writer,
  and a wrong width each answer a refusal name no ledger row expects.
- A template helper that panics is answered `refuse solver_exception`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- The card's own ledger (`scoring/cases/go2/p04-floats-compressed.jsonl`, private): the 20 shared
  rows unchanged and in order, then 48 rows on the template surface covering every helper in both
  directions, accepts and each refusal kind (non-finite, past end, trailing byte, nonzero padding,
  step above steps, non-finite decode, off-range and non-finite writes), the clamps of the fold at
  both ends, the quantizer clamp, and values where one rounding or float64 arithmetic differs from
  the pinned float32 roundings. Their inputs and declarations are new.

## Results voided

Every result for go2/floats-and-compressed-floats on revision 1 (brief `9c789ed7…`, shared ledger
`c4567d39…`). A revision-1 pass does not carry over: it never compiled the template.

## Proof

Through the scorer with the card's ledger: the unmodified BASE is fail (gate fail, referee red);
a reference written from the brief is pass on every case, the template rows included; the
reference with the template reverted to the BASE stub is red on the first template row
(`template_build_failed`); the reference with the quantizer clamp removed from the template's
compressed write is red on the template row that writes the top value of a declaration whose
step count is odd and at least 2^23. Every expected value was derived twice: by an independent
float32 model of the BASE spec (exact rational rounding, checked first against every record of
the BASE compressed-float corpus), and by the reference through the scorer.

The reference with a panic planted in `p04ReadFloat32` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
