# go2/table-scalars (t01-table-scalars): revision 2

## Root cause

- The brief asks for two codecs: `t01` helpers in the rendered slot template
  (`runtime/slot_t01-table-scalars.go.tmpl`) that encode a Pilot record to its Form-1 packet and
  decode it back, and the standalone file of the trial contract. The trial driver built and called
  only the standalone file, so the referee never compiled or called the template: a candidate that
  left the template as the BASE stub, or wrote a template codec that skips a range check, elides
  the wrong field or accepts a damaged frame, was still green.
- The brief described the template helpers by role only and named no carrier type and no
  signature, so nothing outside the candidate's own test could call them.

## The fix

- Brief, THE TASK step 1: the carrier type `t01Pilot` (fields `Alpha int16`, `Beta int32`,
  `Gamma int64`, `Delta uint16`) and the two helpers `t01EncodePilot(v t01Pilot) ([]byte, error)`
  and `t01DecodePilot(packet []byte) (t01Pilot, error)` are named exactly, with their error values
  (`&InvalidValue{Reason: "wire_damaged"}` for a write outside a declared range,
  `&Refused{Reason: "wire_damaged"}` for a damaged frame). A new section, RENDERED TEMPLATE CALL
  SURFACE, says how the referee renders and builds the template and what each call is checked
  for. No rule of the wire changed.
- `scoring/go2/driver_t01_template.go`: the trusted template driver, built with the rendered
  shared runtime and the rendered slot template apart from the standalone file. It answers the
  slot's token line with `template` last, in the slot's normal reply formats: `encode` calls
  `t01EncodePilot` once and replies `ok BITS HEX`; `decode` calls `t01DecodePilot` once and
  replies the four fields. A write error that is not an `*InvalidValue` with reason
  `wire_damaged`, a read error that is not a `*Refused` with reason `wire_damaged`, or an empty
  packet from a successful write answers a refusal name no ledger row expects.
- A template helper that panics is answered `refuse solver_exception`: a named mismatch, as the standalone go2
  drivers answer a panicking solver; a failure before the driver's first helper call still holds.
- The card's own ledger (`scoring/cases/go2/t01-table-scalars.jsonl`, private): the 3 shared rows
  unchanged and in order, then 33 rows on the template surface covering both helpers: writes with
  every field at a declared bound, with some fields at their defaults (elision), and with one field
  off its default; each write refusal (every field below or above its declared range); reads of a
  whole packet, of lawfully widened kinds, and of an elided record; and each read refusal kind
  (empty, truncated, wrong form byte, missing or trailing id count, duplicate id, a stored value
  outside its range, an unknown kind, a kind from the other integer family, a kind wider than
  declared, a non-canonical or out-of-table reference, a byte between the terminator and the id
  table, a missing terminator, a short payload). Their inputs are new.
- `panel.json` regenerated (version string kept).

## Results voided

Every result for go2/table-scalars on revision 1 (brief `d1a3e7b6…`, shared ledger `2487ffd7…`).
A revision-1 pass does not carry over: it never compiled the template.

## Proof

Through the scorer with the card's ledger: the unmodified BASE is fail (gate fail, referee red);
a reference written from the brief is pass on every case, the template rows included; the
reference with the template reverted to the BASE stub is red on the first template row
(`template_build_failed`); the reference with the declared maximum of `delta` dropped from the
template's decode is red on the template row that reads a stored `delta` above its range. Every
expected value was derived twice: by an independent model of the BASE spec (SPEC-TABLES §3 and
the card's rules, checked first against the shared rows), and by the reference through the scorer.

The reference with a panic planted in `t01DecodePilot` is red on the first template row that calls it,
as `mismatch (solver_exception)`.
