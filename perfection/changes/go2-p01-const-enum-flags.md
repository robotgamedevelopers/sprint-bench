## go2/constants-enums-and-flags: revision 3 (rendered template surface)

**Root cause.** The brief asks for `p01`-prefixed template helpers in `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go.tmpl` and for a standalone `run` in `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go`, but the referee compiled and called only the standalone file. A candidate that left the template at the BASE stub (two comment lines and `package {{.Package}}`) could be green on every referee case. The brief also did not name the helpers' signatures, so no trusted driver could call them.

**The fix.**

- Brief: THE TASK step 1 names the two required helpers, `func p01EncodeSample(w *BitWriter, state, mask int) error` and `func p01DecodeSample(r *BitReader) (state, mask int, err error)`, their error types (`*InvalidValue` on a write outside the domain, `*Refused` on a malformed read) and that the packet-end checks stay with the shared `(*BitReader).Finish`. A new section, RENDERED TEMPLATE CALL SURFACE, says how the referee renders the shared runtime and this slot's template with package `main`, builds them with its own driver apart from the standalone file, what it calls for `encode` and `decode`, and what it checks. No rule of the wire changed.
- `scoring/go2/driver_p01_template.go`: the trusted template driver. It answers `encode Sample STATE MASK template` with one `p01EncodeSample` call on a fresh `*BitWriter` (`BitsWritten()` and the bytes of `Finish()`), and `decode Sample HEX template` with one `p01DecodeSample` call followed by the shared `Finish()` (`BitsRead()` and both fields). A write error must be `*InvalidValue` and a read error `*Refused`; any other error type is answered as a reason no case expects. A helper that panics is answered `refuse solver_exception`, a named mismatch (as the standalone go2 drivers answer a panicking solver), never a missing reply.
- The card's ledger (pinned by `cases_sha256`) keeps the revision 2 rows unchanged and in order and adds 21 rows on the template surface: both helpers, accepted packets in both directions, and each refusal kind (state above the enum, mask above five bits, a negative state, a negative mask; a wrong constant, a set reserved bit, each spare ordinal, a trailing byte, nonzero terminal padding). Their inputs appear in no earlier public case, card vector or BASE conformance vector. A packet too short for its fields has no such fresh input (every one-byte packet whose prefix is legal is already public), so the short-packet rule stays covered by the revision 2 rows.
- `panel.json` regenerated (same version string).

Every expected value was derived twice: by an independent bit-level model of the BASE wire algorithm, and by the card's reference solution run through the scorer. They agree on every row.

**Results voided.** Every result recorded on go2/constants-enums-and-flags before revision 3, for every model and harness: none of them called the template helpers.

**Proof.** On the unmodified BASE tree the gate fails and the referee is red. The reference (template helpers, standalone `run`, tests, hook returning nil) passes the gate and every referee case, including all template rows. With the reference's template reverted to the BASE stub, the referee is red on the first template row (`template_build_failed`). With the right signatures but a template read that admits spare ordinals, the referee is red on the template row with ordinal 5, while every standalone row stays green. With a template helper that panics, the referee is red on the first template row that calls it, as `mismatch (solver_exception)`.

## go2/constants-enums-and-flags: revision 2

**Root cause.** The slot ledger of 16 cases left edges the brief names unscored: a decoder that accepts a trailing zero byte, one that admits spare ordinal 5 on read, and an encoder that admits mask 32 each passed all 16 rows. No row sent the negative writer argument the brief says must refuse. The brief cited §2.4/§3.3 for the constant and reserved rows, which are in §2.2/§3.1.

**The fix.** The card scores `scoring/cases/go2/p01-const-enum-flags.jsonl` (28 cases, pinned by `cases_sha256`): the 16 slot-wide rows unchanged, then:

| case | request | expected | what it catches |
|---|---|---|---|
| case-0016 | decode `451900` | `refuse wire` | a decoder that accepts a whole trailing byte when it is zero (the old trailing row's extra byte was nonzero) |
| case-0017 | decode `a519` | `refuse wire` | the spare-ordinal edge: ordinal 5 (the old row used 6) |
| case-0018 | decode `e519` | `refuse wire` | the top spare ordinal, 7 |
| case-0019 | decode `4d19` | `refuse wire` | the low reserved bit, bit 3 (the old row set only bit 4) |
| case-0020 | decode `4539` | `refuse wire` | padding bit 13 (the old row set only bit 15) |
| case-0021 | decode `4559` | `refuse wire` | padding bit 14 |
| case-0022 | decode `-` (the empty image) | `refuse wire` | an empty packet |
| case-0023 | encode state 2, mask 32 | `refuse invalid_value` | the mask edge on encode (the old row used 34) |
| case-0024 | encode state 3, mask 0 | `ok 13 6500` | state 3 and an all-clear mask on write |
| case-0025 | decode `6500` | `ok 13 3 0` | the same packet on read |
| case-0026 | encode state -1, mask 25 | `refuse invalid_value` | a negative state (the brief names it; the token reaches the solution) |
| case-0027 | encode state 2, mask -1 | `refuse invalid_value` | a negative mask |

The brief cites `docs/PACKET-WIRE-ALGORITHM.md` §2.2 and §3.1 for the constant and reserved rows and §2.4 and §3.3 for the enum and flags rows.

Every expected value was derived twice: by an independent bit-level model of the BASE wire algorithm (§§1-3), and by the card's reference solution run through the scorer. They agree on every row.

**Voids.** Every result recorded on go2/constants-enums-and-flags before revision 2, for every model and harness.

**Proof.** `perfection/receipts/go2/constants-enums-and-flags/`: `base-red`, `reference-green` (28 cases), the controls, and `mutant-new-rows.json`: four hand mutants of the reference (trailing zero byte accepted; ordinal 5 admitted on read; mask 32 admitted on write; negative writer arguments admitted) each pass all 16 slot-wide rows and are red on the new row that names the fault (case-0016, case-0017, case-0023, case-0026).
