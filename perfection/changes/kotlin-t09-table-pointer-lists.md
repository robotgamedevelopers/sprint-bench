## kotlin/table-pointer-lists — revision 2

**Root cause.** The brief asks for a generator (list-of-pointer traversal emitted from the checked
`ir.Unit`, compiler-computed ids and layout kept from the IR), but the trial built one unit,
`tables/lists/Shared.schema`, and all six shared cases were `listdemo`/`Album` values. A codec with
`Album` and `Photo` written in by hand, behind a hook that only claims the tables, passed every
case. The six cases also never reached what the brief names:

- no null list slot, no null or absent `cover`, no empty `photos`, no field at its default, so
  elision on write and default materialisation on read were unscored;
- every value had exactly one shared node, always the first record, so a codec that used the
  node-table record number as the `&node` label passed;
- both refusals (an index past the node table and a truncated trailer) were met by any decoder
  that turns an exception into `wire_damaged`; none of the frame, id-table, LEB128, node-table or
  pointer-graph validation the brief asks for was scored, and nothing checked that a valid
  unknown field is skipped;
- the brief named one refusal class, so a reader's out-of-range refusal and a writer's
  out-of-domain refusal could not be told apart.

The third shared input, `fuzz-vectors/pointer_index_past_table.bin`, is a `graphdemo` Scene wire,
and the brief did not say so.

**The fix.**

- Driver: the Kotlin trial for this slot also generates and compiles a second unit the referee
  supplies, `scoring/jvm/t09/Gallery.schema` (package `gallery`, root `Board`): a pointer field
  declared before the lists, two `[]*T` fields in one table, a node that points onward, and
  integer fields with declared defaults and a declared range (`scoring/tools/trial_jvm.py`,
  `recipe`, plus the build loop accepting a unit given as text). Nothing else under `scoring/`
  changes.
- Brief: the trial contract says that each unit is compiled into its own jar, that `params.unit`
  and `params.root` select the unit and root, and what the second unit may hold (without its
  names); that a valid unknown field is skipped on decode; and which class each refusal takes:
  `out_of_range` for a decoded integer outside its declared range (SPEC-TABLES §4),
  `wire_damaged` for damage (§3, §3.1, §4, §6.5), `invalid_value` for an encode value outside
  its declared range (§22.2). The shared-input line says what the fuzz vector is. The completion sentence names what BASE has: there is no `ir.Table` type; `ir.File.Tables` holds `*ir.Struct` pointers, and the Kotlin `Generate` checks `feature.Output.Complete` (a `[]ir.Decl`) by that same pointer.
- Ledger: the card has its own, `scoring/cases/kotlin/t09-table-pointer-lists.jsonl`, 46 cases:
  the six shared cases unchanged, then 21 on `listdemo` and 19 on `gallery`. Decode and encode of
  values with two shared nodes whose labels differ from their record numbers, a null slot, a null
  cover, an empty list, an all-default shared node, an empty root, zero-valued and
  default-valued fields, a node reached through a list whose onward pointer is numbered before
  the next slot, and an encode whose labels are not 1..n; decodes of a record that omits fields
  and of root and record unknown fields; twelve `wire_damaged` decodes (a byte before the id
  table, a non-minimal index, an unreachable record, the node-table field not last, a repeated
  field, an id table out of first-use order, a node count the records do not match, index 1 under
  a non-root target, a cycle, a record of the wrong declared type, an index past the table in the
  second list, plus the shared two); two `out_of_range` decodes and two `invalid_value` encodes on
  the ranged field. The shared ledger is unchanged.

**What it voids.** Every result for kotlin/table-pointer-lists on revision 1: the brief, the trial
units and the cases all changed.

**Proof.** Every expected value was derived twice and the two agree on all 46 cases: by a codec
written for this card from SPEC-TABLES at BASE (§3, §3.1, §4, §6.5, §16.7, §16.14, §22), and by
a reference implementation of the card run on the same requests. Through the scorer: BASE is
fail (gate fail, referee red); a reference implementation is pass; the hard-coded codec described
above (Album and Photo written in, the IR used only to claim tables) passes the gate and the six
shared cases and is fail on the added `gallery` cases. Receipts:
`perfection/receipts/kotlin/table-pointer-lists/`.

## kotlin/table-pointer-lists — revision 3

**Root cause.** Revision 2's cases left four parts of what the brief and SPEC-TABLES ask unscored:

- the kind identity of a pointer slot: every declared `*T` arrived as kind `17` and every declared
  `[]*T` with element kind `17`, so a decoder that ignored the field kind or the element kind and
  read indices regardless passed; and the brief's refusal list did not name `kind_mismatch`, the
  class §3, §3.1 and §4 give a retyped pointer field or pointer-list element;
- unknown fields other than fixed-width integers: no unknown `*T`, `[]*T`, string or table field,
  none between declared fields, none in the second unit, so a decoder that refused them, or skipped
  them without holding their indices to the node table and the pointer graph (§6.5), passed;
- three id-table and node-table rules: an entry no reference uses, one id carried twice, and a
  node-table field with a node count of `0`;
- a node record of a type the unit does not declare (it keeps its index; a pointer to it reads
  null, §3.1).

The brief also said the encode input was a "canonical" §16 object while one case left keys out, and
did not say that `&node` labels are arbitrary positive integers.

**The fix.**

- Brief: the decode refusal list names `kind_mismatch` (a declared field under another kind that
  is not a §4 widening, or a declared `[]*T` whose element kind is another kind on §3's closed list)
  and spells out the id-table and node-table damage, including an element kind off the closed list;
  the unknown-field sentence says every kind is skipped but held to the wire rules (first-use order,
  the closed element kinds, kind-`17` indices as graph edges) and that an undeclared record type
  keeps its index and reads null; the encode sentence says an absent key reads as its declared
  default and `&node` labels are any positive integers.
- Ledger: 65 cases (46 kept, 19 added) over both units: five `kind_mismatch` decodes (a `[]*T` with
  element kind 8 and with element kind 13, a `*T` as kind 8 and as kind 13, a `*T` as kind 8 inside a
  record); element kinds off the closed list in a declared and an unknown field; unknown `*T`,
  `[]*T`, string and table fields in the middle of root and record bodies (a record reached only
  through an unknown pointer or list loads, an unknown index past the node table and two unknown
  cycles refuse); an unused id-table entry, a repeated id, and a node count of `0`; an undeclared
  record type read as null with the next record keeping its index.

**What it voids.** Every result for kotlin/table-pointer-lists on revision 2: the brief and the
cases changed.

**Proof.** Every new expected value was derived twice and the two agree: by a codec written from
SPEC-TABLES at BASE and by a reference implementation run on the same requests. Through the scorer:
BASE is fail; a reference is pass on all 65 cases; a mutant for each gap above is fail with a named
case on the added rows. Receipts: `perfection/receipts/kotlin/table-pointer-lists/`.
