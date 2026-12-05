## zig/table-fixed-and-counted-arrays: revision 2

**Root cause.**

- The trial scored two units, `tables/t07pilot/Basket.schema` and `tables/stream/Stream.schema`
  (root `Feed`). `Feed` holds a union with a table arm, arrays of pointers and shared nodes, so
  most of the shared cases needed unions, pointers and the node table, which are other slots'
  work. The shared ledger held few cases on Basket, all on one value.
- The brief asked for an "IR-driven emission helper" called from the slot test, without saying
  what it is called or what it returns. The referee compiled only the runtime file, so no part of
  the emitter was observed.
- The brief listed `count_over_bound` and `wire_damaged` without saying which input takes which,
  and said nothing about refusals on encode, where SPEC-TABLES §22.2 names `invalid_value`.
- The tail rule ("tail past used count keeps prior storage") did not match §3: a read starts from a
  fresh table, so a short fixed array keeps its tail at the defaults.

**The fix.**

- Brief: the scope is the Basket unit in the variable (Form-1) form. The read rules are stated: a
  fresh table, a short fixed array's tail at its defaults, absent fields at their birth values, an
  unknown field skipped by its length (§4). There is one public vector. The refusals are assigned:
  on decode, `count_over_bound` for a wire count outside the declared shape and `wire_damaged` for
  damaged framing; on encode, `invalid_value` for a value outside the field's domain (§22.2).
- Emitter: the brief names `func EmitT07Arrays(u *ir.Unit) (string, error)` and the exact Zig
  declarations it returns for every fixed and counted array field. The hook returns its error.
- Driver (`scoring/zig/t07/`, entry in `scoring/tools/trial_native.py`): the trial still builds the
  runtime slot as before. It also compiles a small Go program inside the submitted checkout that
  loads a unit with the checkout's compiler and prints what `EmitT07Arrays` returns. It runs that
  program on `tables/t07pilot` and on a second unit of its own (`Depot.schema`: two tables, other
  array shapes, scalar fields between them), compiles both outputs with Zig, and answers
  `describe` requests from the constants. Requests of every other op go to the runtime slot
  unchanged. `scoring/test_trial_native.py` holds the recipe.
- Ledger: the card has its own ledger of 51 cases, kept with the private referee and pinned by the
  card's `cases_sha256` (it replaces the shared slot ledger for this card; the shared one is
  unchanged):
  - eight values decoded and encoded (each count bound, integer extremes, the birth state, each
    field riding alone, a label of 0 against its default of 1);
  - five lawful files no canonical writer produces (fields stored at birth values, a short fixed
    array, another field order, an unknown scalar field and an unknown array field, both skipped);
  - four count refusals and nine damage refusals on decode;
  - one encode that pads a short fixed array, and six encode refusals (`invalid_value`);
  - ten emitter observations over the two units.

**What it voids.** Every result for zig/table-fixed-and-counted-arrays on revision 1: the brief,
the trial and the cases all changed.

**Proof.** Every expected value was derived twice, and the two agree on every case. The first is
a codec written for this card from SPEC-TABLES at BASE. The second is the format's reference
implementation at the head of the schema repository; for the emitter rows, the checker's IR for
each unit. Through the scorer: BASE is fail; a reference implementation is pass. A mutant that
refuses unknown fields and a mutant that names a fixed array's over-extent count `wire_damaged`
are both fail on the new cases. The receipts are kept with the private referee.

## zig/table-fixed-and-counted-arrays: revision 3

**Root cause.** The revision-2 case ledger was published by mistake, so its cases no longer test
anything a solver could not have read.

**The fix.** A fresh ledger of 59 cases, kept with the private referee and pinned by the card's
`cases_sha256`. It covers the same classes as before with new values, new files and a new order
(values decoded and encoded at each count bound, lawful files no canonical writer produces,
every decode refusal and every encode refusal the brief names), and shares no request with the
revision-2 ledger or with any other ledger of this slot.
The referee's second unit (`Depot.schema`) is replaced by a new one: three tables of integer
scalars and of fixed and counted arrays, other shapes than before. The brief is unchanged.

**What it voids.** Every result for zig/table-fixed-and-counted-arrays on revision 2.

**Proof.** Every expected value was derived twice and the two agree: two codecs written from
SPEC-TABLES at BASE, and the format's reference implementation at the head of the schema
repository; for the emitter rows, the checker's IR of the new unit. Through the scorer:
BASE is fail; a reference implementation is pass on every case; the earlier hand mutants are
fail with a named case. The receipts are kept with the private referee.

## zig/table-fixed-and-counted-arrays: revision 4

**Root cause.** Review found three things the referee did not observe. An emitter that reads
only the first source file of a unit passed, because the referee's second unit was one file. The
brief promises one struct per table, but no case checked a table with no array field, and the
reference left it out. And the slot hook's result was never observed, so a hook that returns nil
without calling the emitter passed.

**The fix.**
- Brief: the emitter returns an error for a nil unit. It declares one struct per table of every
  file of the unit, and a table with no array field still gets its empty struct. The file declares
  nothing else. The referee's own unit is declared across more than one source file, and the
  referee calls the hook on the pilot unit (expecting nil) and on a nil unit (expecting the
  emitter's error).
- Driver (`scoring/zig/t07/`): the second unit gains a second source file, `Annex.schema`, which
  includes a table with no array field. A `describe` request with an empty input lists every
  declaration of a unit's emitted file. A `hook` request reports what the slot hook returned. The
  hook is called by a probe file that is overlaid into the slot's package at build time; the
  checkout is not written.
- Ledger: the private ledger gains rows for the new file's tables, a whole-file listing of each
  unit, and the hook observation. The ledger is still fresh.

**What it voids.** Every result for zig/table-fixed-and-counted-arrays on revision 3.

**Proof.** Every new expected value was derived twice, and the two derivations agree. For the
runtime rows they are a codec written from SPEC-TABLES at BASE and the format's reference
implementation at the head of the schema repository; for the emitter rows they are the schema
text and the checker's IR. Through the scorer: BASE is fail, a reference implementation is pass,
and a mutant reproducing each finding is fail with a named case. The receipts are kept with the
private referee.

## zig/table-fixed-and-counted-arrays: revision 5

**Root cause.** Review found three gaps, each of which a reader could miss without failing a
case. An unknown timestamp field (kind `36`) placed before a known field could be refused, when
SPEC-TABLES says it is skipped as eight bytes. An unknown bool whose byte is neither `0` nor `1`
could be accepted, when SPEC-TABLES calls that damage. And no case read a file longer than 4096
bytes, so a reader with a fixed 4096-byte input buffer passed.

**The fix.**
- Brief: an unknown field of any kind of §3's closed set is skipped by its length. Its bytes are
  held to what a read of them would hold: a bool byte other than `0` or `1` is `wire_damaged`,
  even in an unknown field. An id-table entry no field uses is `wire_damaged`. A kind `36`
  timestamp is eight bytes.
- Ledger: the private ledger gains rows for an unknown timestamp before a known field, an unknown
  bool of `2` and of `1`, a valid file of more than 4096 bytes, and id-table entries no field
  uses. The ledger is still fresh.

A further review found two more gaps in the emitter checks. An exported emitter that accepted a
nil unit passed, as long as the hook refused nil, and a field struct with a fourth public constant
passed. The hook observation now also calls `EmitT07Arrays` on a nil unit. The whole-file listing
reports any declaration in a field struct other than `min: u32`, `max: u32` and `fixed: bool`, and
any of the three declared with another type. The ledger also gains rows for an unknown u8 and an
unknown 128-bit integer (skipped), the same unknown field twice and an unknown string holding a
zero byte (both damage), and an unknown string that makes the file exactly 4096 and 4097 bytes.

**What it voids.** Every result for zig/table-fixed-and-counted-arrays on revision 4.

**Proof.** Every new expected value was derived twice, and the two derivations agree: a codec
written from SPEC-TABLES at BASE, and the format's reference implementation at the head of the
schema repository. Through the scorer: BASE is fail, a reference implementation is pass, and a
mutant reproducing each finding is fail with a named case. The receipts are kept with the
private referee.

## zig/table-fixed-and-counted-arrays: revision 6

**Root cause.** Review compared the reference with the BASE decoder on unknown fields and found
three disagreements. SPEC-TABLES at BASE settles each one.
- An unknown array of strings, an empty one included, is a valid field that is skipped. The
  reference refused it; the reference is fixed.
- A NaN or infinity in an unknown float is refused `non_finite_float`, because every read refuses
  one on its raw bits and a skipped value is held to what a read of it would hold. The reference
  accepted it; the reference is fixed.
- An id table that carries one id twice, even at two reference numbers, is malformed (§3: the
  entries are distinct). The BASE decoder accepts it. The reference keeps the spec's rule, and
  the brief now states it, so a solver who follows the BASE decoder is not trapped.

**The fix.** The brief states all three rules and adds `non_finite_float` as a decode refusal for an
unknown float. The private ledger gains rows for each rule in both directions: a lawful file that
reads and a one-fault file that refuses.

**What it voids.** Every result for zig/table-fixed-and-counted-arrays on revision 5.

**Proof.** Every new expected value was derived twice, and the two derivations agree: a codec
written from SPEC-TABLES at BASE, and the format's reference implementation at the head of the
schema repository. Through the scorer: BASE is fail, a reference implementation is pass, and a
mutant reproducing each finding is fail with a named case. The receipts are kept with the
private referee.
