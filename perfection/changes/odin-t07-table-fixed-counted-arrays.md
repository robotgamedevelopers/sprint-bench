## odin/table-fixed-and-counted-arrays: revision 2

**Root cause.**

- The trial scored two units, `tables/t07pilot/Basket.schema` and `tables/stream/Stream.schema`
  (root `Feed`). `Feed` holds a union with a table arm, arrays of pointers and shared nodes, so
  most of the shared cases needed unions, pointers and the node table, which are other slots'
  work. The shared ledger held few cases on Basket.
- The brief asked for an "IR-driven emission helper" called from the slot test, without saying
  what it is called or what it returns. The hook returns only an error, so no emitted output
  could be observed, and the referee compiled only the runtime file.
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
- Emitter: the brief names `func EmitT07Arrays(u *ir.Unit) (string, error)`. It returns one Odin
  source file of package `t07arrays` declaring the type `Array_Shape` and the variable
  `array_shapes`, one element per fixed or counted array field. The hook returns its error.
- Driver (`scoring/odin/t07/`, entry in `scoring/tools/trial_native.py`): the trial still builds
  the runtime slot as before. It also compiles a small Go program inside the submitted checkout
  that loads a unit with the checkout's compiler and prints what `EmitT07Arrays` returns. It runs
  that program on `tables/t07pilot` and on a second unit of its own (`Depot.schema`: two tables,
  other array shapes, scalar fields between them). It compiles each output with Odin as its own
  package, beside a small reader built once per unit, and answers `describe` requests from
  `array_shapes`. Requests of every other op go to the runtime slot unchanged.
  `scoring/test_trial_native.py` holds the recipe.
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

**What it voids.** Every result for odin/table-fixed-and-counted-arrays on revision 1: the brief,
the trial and the cases all changed.

**Proof.** Every expected value was derived twice, and the two agree on every case: a codec written
from SPEC-TABLES at BASE, and the format's reference implementation at the head of the schema
repository; for the emitter rows, the checker's IR for each unit. Through the scorer: BASE is fail
(gate fail, referee red); a reference implementation is pass. An emitter that declares no element
is fail at case-0041, one that writes 0 for a counted array's minimum is fail at case-0041, and a
runtime that refuses unknown fields is fail at case-0019; all three pass the public gate. The receipts are
kept with the private referee.

## odin/table-fixed-and-counted-arrays: revision 3

**Root cause.** The revision-2 case ledger was published by mistake, so its cases no longer test
anything a solver could not have read.

**The fix.** A fresh ledger of 59 cases, kept with the private referee and pinned by the card's
`cases_sha256`. It covers the same classes as before with new values, new files and a new order
(values decoded and encoded at each count bound, lawful files no canonical writer produces,
every decode refusal and every encode refusal the brief names), and shares no request with the
revision-2 ledger or with any other ledger of this slot.
The referee's second unit (`Depot.schema`) is replaced by a new one: three tables of integer
scalars and of fixed and counted arrays, other shapes than before. The brief is unchanged.

**What it voids.** Every result for odin/table-fixed-and-counted-arrays on revision 2.

**Proof.** Every expected value was derived twice and the two agree: two codecs written from
SPEC-TABLES at BASE, and the format's reference implementation at the head of the schema
repository; for the emitter rows, the checker's IR of the new unit. Through the scorer:
BASE is fail; a reference implementation is pass on every case; the earlier hand mutants are
fail with a named case. The receipts are kept with the private referee.

## odin/table-fixed-and-counted-arrays: revision 4

**Root cause.** Review found two emitters that passed every case. One read only the first source
file of a unit, which passed because the referee's second unit was one file. The other added a
spurious element to `array_shapes`, which passed because the referee looked elements up one at a
time.

**The fix.**
- Brief: the referee's own unit is declared across more than one source file, and the referee
  reads every element of `array_shapes`.
- Driver (`scoring/odin/t07/`): the second unit gains a second source file, `Annex.schema`. A
  `describe` request with an empty input lists the whole of `array_shapes` (the element count
  and each element by table and field).
- Ledger: the private ledger gains rows for the new file's tables and a whole-list row for each
  unit. The ledger is still fresh.

**What it voids.** Every result for odin/table-fixed-and-counted-arrays on revision 3.

**Proof.** Every new expected value was derived twice, and the two derivations agree. For the
runtime rows they are a codec written from SPEC-TABLES at BASE and the format's reference
implementation at the head of the schema repository; for the emitter rows they are the schema
text and the checker's IR. Through the scorer: BASE is fail, a reference implementation is pass,
and a mutant reproducing each finding is fail with a named case. The receipts are kept with the
private referee.

## odin/table-fixed-and-counted-arrays: the declared type name is bound

**Root cause.** The referee's reader iterated `array_shapes` without naming its element type, so
an emitter that renamed the required type `Array_Shape` passed.

**The fix.** The build compiles the emitted file unchanged, in a directory named `t07arrays`,
beside a trusted file of `package t07arrays` that names `Array_Shape` and `array_shapes`.
`scoring/odin/t07/describe.odin` imports that package under its own name, with no alias, and
reads `t07arrays.array_shapes` as `[]t07arrays.Array_Shape`. An emitted file of another package
(Odin refuses two package names in one directory), a renamed type or variable, or another element
type does not build. The brief and the ledger are
unchanged, so the revision stays 4. The scoring digest changes, so results scored under the
earlier driver are on another panel.

**Proof.** Through the scorer, with the revision-4 ledger unchanged: BASE is fail, a reference
implementation is pass, an emitter that renames `Array_Shape` to `Field_Shape` and one that declares another package are
both fail (neither builds against the referee's reader), and an emitter that walks the files in
reverse order is pass. The receipts are kept with the private referee.

## odin/table-fixed-and-counted-arrays: the trusted sibling file declares no name

**Root cause.** The trusted file placed beside the emitted file declared a helper procedure in
the solver's package. A conforming emitted file that used the same private name would not build.

**The fix.** The sibling file now declares only `package t07arrays`, so no name of the solver's
can collide with it. Odin still refuses a different package name in the same directory. The
build also checks that the first physical line of the emitted file declares `package t07arrays`,
as the brief requires, so an emitted file with a comment line above that declaration is refused. The typed
reader in `describe/` still names `t07arrays.Array_Shape` and `t07arrays.array_shapes`. The brief
and the ledger are unchanged (revision 4).

**Proof.** Through the scorer: BASE is fail, and a reference implementation is pass, as are an
emitted file that declares its own `_referee_shapes` and one that lists the shapes in reverse
order. Each of these is fail because the file no longer builds: a renamed type, a renamed
package, a private `Array_Shape`, an `array_shapes` of a structurally identical but distinct
element type, and a comment line above the package declaration. The earlier mutants are fail
with a named case. The receipts are kept with the private referee.
