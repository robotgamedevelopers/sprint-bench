---
language: gdscript
feature: table blobs
slot: t05-table-blobs
base: 9c9067e00273ecbff7c62822594b9cd88437d872
schema: https://github.com/mas-bandwidth/schema
canary: sprint-cards-14a7c069-7409-4dc9-943b-7e18bb94a12e
proven: A card counts as proven when the unmodified BASE tree fails the public gate (DONE-WHEN) and the referee records a failure or a missing-output hold, and a genuine implementation written from this brief alone makes both pass. The bodies of proven cards are published unchanged.
revision: 8
cases_sha256: ac6f795e39db12996b7e1c975af2b7e95bd3c6295fd785cf1f4244a45115a4dd
---
tier: pro
BASE: 9c9067e00273ecbff7c62822594b9cd88437d872
PATHS: internal/codegen/gdscript/slot_t05-table-blobs.go, internal/codegen/gdscript/runtime/slot_t05-table-blobs.gd, internal/codegen/gdscript/slot_t05-table-blobs_test.go
NEEDS: none
TEST: env GODOT=$GODOT go test -tags schema_leg_gdscript -v -count=1 -run "^TestSlot_GDScript_T05TableBlobs(|NegativeControl)$" ./internal/codegen/gdscript/
DONE-WHEN: env GODOT=$GODOT go test -tags schema_leg_gdscript -v -count=1 -run "^TestSlot_GDScript_T05TableBlobs(|NegativeControl)$" ./internal/codegen/gdscript/
TAGS: lang=gdscript slot=t05-table-blobs surface=table wave=1 base_sha=9c9067e00273ecbff7c62822594b9cd88437d872

THE REPOSITORY. mas-bandwidth/schema at exact commit 9c9067e00273ecbff7c62822594b9cd88437d872 (trial-clean/gdscript). Read `docs/PORT-GDSCRIPT.md` and `docs/PORTING.md` first. Foundation is landed at base. Edit ONLY the pre-wired slot files in PATHS; touch NO shared files.

THE STANDARD. Never skip when the toolchain is present, weaken an assertion, clamp out-of-range values, or widen PATHS. Follow `docs/SPEC-CONFORMANCE.md` and `docs/SPEC-TESTS.md`: corrupt/truncated wire returns `Refused`; out-of-contract caller value returns `InvalidValue`; zero panics, zero network, `t.TempDir()` + `t.Parallel()`.

THE TASK (t05-table-blobs: table blobs).
- Spec: docs/SPEC-TABLES.md §3 blobs.
- Blob = counted byte content under the table blob encoding (not the packet BYTES primitive).
- Parse lengths within the input before reading their payload.
- Hooks to fill in:
  1. `internal/codegen/gdscript/slot_t05-table-blobs.go`: `slotT05TableBlobs() (*Carrier, error)` — implement the Carrier codegen hook for this slot.
  2. `internal/codegen/gdscript/runtime/slot_t05-table-blobs.gd`: `status()`, `vector_ops()`, and the runtime codec over `internal/codegen/gdscript/runtime` (pre-wired in `runtime/schema_slots.gd`).
- Shared corpus vectors to execute via `gdscriptrun (headless Godot 4.7.2)` in `slot_t05-table-blobs_test.go`:
  - Use tables/blobs/Assets.schema for the Catalog trial. The runtime observation must support the public Catalog and Asset fields even with the sibling string and pointer slots unimplemented. Keep this support local to the slot; grade the generated Carrier separately on small declarations containing blob fields and optional foundation uint32 fields. Generate through the real compiler. For each generated table, saving a fresh value must elide its null blobs; loading and resaving a Form-1 input with null blobs must preserve a populated uint32. The Carrier may choose its member and descriptor representation. The generated reader must also load a table with a populated uint32 and a blob field, including explicit pointer index zero, a present-empty record, and a nonempty record. Preserve its contents. Native String and PackedByteArray members are read directly; for any other storage supply surface("blob_content", [kind, member]), returning plain text for *string and base64 for *bytes. Null is observable as null. Also support saving a newly populated or edited generated value for a declaration consisting of a uint32 followed by one final blob field. Its value may come from another loaded table of the same declaration. Serialize the current uint32 and current blob, including present-empty and null, using BASE Form 1. The slot can emit the node directory for its final non-null blob before the foundation writes the root terminator. Full multi-node graph encoding is exercised on the Catalog surface.
  - Use the blob_small, blob_empty, blob_equal_bytes and blob_shared instance rows in testdata/conformance/tables/MANIFEST.txt as public wire witnesses, including the wire-refused expectation for blob_shared. Exercise null, present-empty, equal-content distinct blob records and a repeated reference to one blob record. Serialize by reference identity. Use a single reachable blob referenced by two fields for the ownership refusal. Changing a reference in a two-record file can also leave an orphan. Compare the verdict with docs/SPEC-TABLES.md §2.5.
  - Run both named Go tests through headless Godot. For the NegativeControl mutate a temporary copy and require the intended refusal.


TRIAL DRIVER CONTRACT (TRUSTED GODOT RUNTIME SURFACE).
- In `internal/codegen/gdscript/runtime/slot_t05-table-blobs.gd`, implement `static func surface(name: String, args: Array) -> Variant` alongside the standard slot hooks (`status()`, `vector_ops()`, `load_field`, `save_field`).
- When `name == "trial_observe"`, `args[0]` is the parsed request `Dictionary` (`{"v":1,"slot":"t05-table-blobs","op":"decode"|"encode","params":...,"input":...}`). Return the response `Dictionary` directly (`JSON.stringify` is called by the outer SceneTree harness; use GDScript `int` for `bits` so it serializes without `.0`).
- Contract for `t05-table-blobs`: `params` identifies `{"unit":"blobdemo","root":"Catalog"}` from `tables/blobs/Assets.schema`. `decode` takes `input.bytes` (Form-1 wire hex) and returns `{"ok":true,"value":<SPEC-TABLES §16 canonical Dictionary>}` (no `bits` on decode; base64 for `bytes`; decimal strings for `int64`/`uint64`/`int128`/`uint128` per §16; Catalog has one head and each Asset has one next; materialize declared defaults on read). `encode` takes that canonical Dictionary in `input` and returns `{"ok":true,"value":{"bytes":"<lowercase hex>","bits":8 * byteLength}}` (eliding fields matching their §22.2 default/empty condition). The Catalog graph validates single-owner blobs and §3.1 node-directory framing. A non-null blob record must be reachable, its type must agree with the pointer, and its payload must fit exactly within the declared record and directory bounds. Reject a node count that disagrees with the actual records and an ill-formed or NUL-containing *string; *bytes accepts every octet. All such structural faults refuse wire_damaged. The ID dictionary used by this card is canonical; global dictionary validation including first-use order is covered by T16. Unknown scalar fields may occur before a known field, including uint64, signed 128-bit integer and text kinds. Skip a well-framed undeclared scalar in Form 1. Structural damage, including a truncated unknown scalar or malformed unknown text, refuses wire_damaged. For Asset.kind (uint32), accept a stored uint8 or uint16 and preserve its unsigned value (§4). A known field stored with a valid incompatible wire kind, including a signed integer for Asset.kind, refuses kind_mismatch. A stored uint64 for Asset.kind is a narrowing even when its value fits; it refuses kind_mismatch. A held or unassigned kind number, including 31, 33, 34 and the fixed-layout-only 35, refuses wire_damaged in Form 1. Kind 36 is the defined timestamp kind. Check unknown fixed-width scalar fields in both root and Asset bodies. Within a body, refuse repeated fields and trailing bytes after the terminator. The single nonempty node directory is the last root field. Catalog chains can contain multiple Assets with their own data and caption. Number nodes in declaration-order depth-first pre-order as §22.1 specifies. The root is index 1, and cannot satisfy an Asset or blob pointer. A pointer to a wrong node type or an invalid node index refuses wire_damaged; two slots sharing one blob refuse blob_shared. For encode, use finite acyclic Catalog trees whose name fields fit string(32). A bytes input must be canonical base64; malformed base64 and an out-of-range Asset.kind refuse invalid_value. A cycle in a wire Asset chain refuses wire_damaged. Return refusals as `{"ok":false,"reason":<class>}`.

PUBLIC TEXT. Describe the technical change only; never name people, hosts, or internal tools. Open no PR; never rebase or force-push.

REPORT. Red line at base, full `DONE-WHEN` output + exit code at head, and `git diff --stat`.
