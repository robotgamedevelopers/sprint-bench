# go2/table-strings-and-bytes (t04-table-strings-bytes): revision 2

## Root cause

- The brief asks for two codecs: `t04` helpers in the rendered slot template
  (`runtime/slot_t04-table-strings-bytes.go.tmpl`) that encode a Note record to its Form-1
  packet and decode it back, and the standalone file of the trial contract. The trial driver
  built and called only the standalone file, so the referee never compiled or called the
  template: a candidate that left the template as the BASE stub, or wrote a template codec
  that skips a bound, a UTF-8 or interior-zero check, or accepts a damaged blob frame, was
  still green.
- The brief described the template helpers by role only and named no carrier type and no
  signature, so nothing outside the candidate's own test could call them.

## The fix

- Brief, THE TASK step 1: the carrier type `t04Note` (fields `Title string`,
  `Payload []byte`, `Seq int32`) and the two helpers
  `t04EncodeNote(v t04Note) ([]byte, error)` and
  `t04DecodeNote(packet []byte) (t04Note, error)` are named exactly, with their error values
  (`&InvalidValue{Reason: "wire_damaged"}` for a field outside its domain on write,
  `&Refused{Reason: "wire_damaged"}` for a damaged frame). A new section, RENDERED TEMPLATE
  CALL SURFACE, says how the referee renders and builds the template and what each call is
  checked for. No rule of the wire changed.
- `scoring/go2/driver_t04_template.go`: the trusted template driver, built with the rendered
  shared runtime and the rendered slot template apart from the standalone file. It answers
  the slot's token line with `template` last, in the slot's normal reply formats: `encode`
  calls `t04EncodeNote` once and replies `ok BITS HEX`; `decode` calls `t04DecodeNote` once
  and replies the three fields. A write error that is not an `*InvalidValue` with reason
  `wire_damaged`, a read error that is not a `*Refused` with reason `wire_damaged`, or an
  empty packet from a successful write answers a refusal name no ledger row expects.
- A template helper that panics is answered `refuse solver_exception`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- The card's own ledger (`scoring/cases/go2/t04-table-strings-bytes.jsonl`, private): the 5
  shared rows unchanged and in order, then 44 rows on the template surface covering both
  helpers: writes of every field alone, of all three, of text and bytes at their declared
  bound, of multi-byte text and of bytes holding zeros; each write refusal (text over its
  bound, an interior zero, ill-formed UTF-8, bytes over their bound, `seq` below and above
  its range); reads of a whole packet, of `seq` at lawfully widened kinds, and of text and
  bytes at their bound; and each read refusal kind (empty, truncated, wrong form byte,
  missing or trailing id count, duplicate id, `seq` outside its range, text or bytes over
  their bound, an interior zero, ill-formed UTF-8, a damaged blob frame, an unknown kind,
  text or bytes at the wrong kind, a `seq` kind wider than declared or from the unsigned
  family, a length past the body, a non-canonical length, a byte between the terminator and
  the id table, a reference past the table). Their inputs are new.
- `panel.json` regenerated (version string kept).

## Results voided

Every result for go2/table-strings-and-bytes on revision 1 (brief `328a8baf…`, shared ledger
`ef5041ee…`). A revision-1 pass does not carry over: it never compiled the template.

## Proof

Through the scorer with the card's ledger: the unmodified BASE is fail (gate fail, referee
red); a reference written from the brief is pass on every case, the template rows included;
the reference with the template reverted to the BASE stub is red on the first template row
(`template_build_failed`); the reference with the blob element-kind check dropped from the
template's decode is red on the template row that reads a blob whose element kind is not
`6`. Every expected value was derived twice: by an independent model of the BASE spec
(SPEC-TABLES §3 and §22.2 and the card's rules, checked first against the shared rows), and
by the reference through the scorer.

The reference with a panic planted in `t04DecodeNote` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
