---
language: go2
feature: constants enums and flags
slot: p01-const-enum-flags
base: 62c698bc9e6abc31ea0cc1cc9caa978d88577beb
schema: https://github.com/mas-bandwidth/schema
revision: 3
cases_sha256: 5369e8beae9ae98963ee670a9d1b0aadfb4b3182ff3c08b61192cde86a9ac68f
canary: sprint-cards-3f84e11e-71cd-4350-8b9c-71ccb2cf5dc6
proven: A card counts as proven when its public gate (DONE-WHEN) and the referee both fail on the unmodified BASE tree, and a genuine implementation written from this brief alone makes both pass. The bodies of proven cards are published unchanged.
---
tier: pro
BASE: 62c698bc9e6abc31ea0cc1cc9caa978d88577beb
PATHS: internal/codegen/go2/slot_p01-const-enum-flags.go, internal/codegen/go2/runtime/slot_p01-const-enum-flags.go.tmpl, internal/codegen/go2/slot_p01-const-enum-flags_test.go, compiler/carries_go2_p01-const-enum-flags.go, internal/codegen/go2/runtime/slot_p01-const-enum-flags.go
NEEDS: none
TEST: go test -tags schema_leg_go2 -v -count=1 -run "^TestSlot_Go2_P01ConstEnumFlags(|NegativeControl)$" ./internal/codegen/go2/
DONE-WHEN: go test -tags schema_leg_go2 -v -count=1 -run "^TestSlot_Go2_P01ConstEnumFlags(|NegativeControl)$" ./internal/codegen/go2/
TAGS: lang=go2 slot=p01-const-enum-flags surface=packet wave=secondary base_sha=62c698bc9e6abc31ea0cc1cc9caa978d88577beb

# p01-const-enum-flags

## THE REPOSITORY

`mas-bandwidth/schema` at exact commit 62c698bc9e6abc31ea0cc1cc9caa978d88577beb. The `go2` target is declared in `compiler/target_go2.go` behind `//go:build schema_leg_go2`, and its emitter lives in package `internal/codegen/go2`. This slot is one of the 36 pre-wired slots in `docs/PORT-GO2.md` "THE SLOTS". What each file in PATHS is at this base:

- `internal/codegen/go2/slot_p01-const-enum-flags.go` calls `registerSlot("p01-const-enum-flags", unimplemented("p01-const-enum-flags"))`. A `slotHook` is a `func(*ir.Unit) error`, and nothing in `Generate` consults the registry, so the hook cannot emit code. `Generate` in `internal/codegen/go2/go2.go` (outside PATHS) refuses a unit that has a const, an enum, a flags type, or a const/reserved/branch item, so it cannot emit this packet. Do not edit `go2.go`. Make the hook return nil (`registerSlot("p01-const-enum-flags", func(*ir.Unit) error { return nil })`, which needs `import "github.com/mas-bandwidth/schema/v3/ir"`; the stub has no imports).
- `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go.tmpl` holds two comment lines and `package {{.Package}}`. `go2run` renders every `runtime/*.go.tmpl` into one module, so a name here is compiled with the shared runtime and with every other slot template. Do not define `run`. Prefix every package-level name with `p01`.
- `internal/codegen/go2/slot_p01-const-enum-flags_test.go` holds `TestSlot_Go2_P01ConstEnumFlags` and `TestSlot_Go2_P01ConstEnumFlagsNegativeControl`, both `t.Parallel()` then `t.Fatalf` at base.
- `compiler/carries_go2_p01-const-enum-flags.go` holds only `//go:build schema_leg_go2`, `package compiler` and a comment. Leave it without a registration. A carry would claim a generated construct this card does not emit.
- `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go` does not exist at base. Create it (trial contract below). It is `package main`, so nothing in the repository imports it, and `go test ./internal/codegen/go2/` does not compile `runtime/`.

The shared runtime `internal/codegen/go2/runtime.go.tmpl` (outside PATHS, rendered as `runtime.go`) already provides `NewBitWriter` / `PutBits` (panics when n is outside [1,32]) / `PutValue` (masks, it does not check that the value fits) / `Finish`, `NewBitReader` / `GetBits` / `GetValue` / `Finish` (read-side END), and `*Refused` / `*InvalidValue`. It also declares unexported `bytesEqual`, `appendU16`, `appendU32`, `appendU64`, `u16le`, `u32le`, `u64le`, `kindWidth`, `skipField` and `idsDistinct`. Do not redefine any of those.

## THE STANDARD

Work from `docs/PORT-GO2.md`, `docs/SPEC.md` §4.2–§4.3 and `docs/PACKET-WIRE-ALGORITHM.md` §1.1, §2.2 and §3.1 (the constant and reserved rows), §2.4 and §3.3 (the enum and flags rows) and §3 (END). Packet-end rules are `docs/SPEC-CONFORMANCE.md` under "Packet end and the logical bit count". The trial layout is this 13-bit packet, fields in declaration order, LSB-first, no padding between fields:

```text
package flagtrial

enum State { Idle, Scan, Land, Wait }
flags Mask | max = 5 { Visible, Active }

type Sample
{
    const(5, 3)
    reserved(2)
    state State
    mask Mask
}
```

| field | width | wire rule |
|---|---|---|
| constant | 3 bits | always the value 5 |
| reserved | 2 bits | always zero; a set bit refuses |
| `state` | 3 bits | ordinal 0 is None, then the four named variants at 1..4; an ordinal past 4 is spare and refuses |
| `mask` | 5 bits | every pattern 0..31 is legal, including unnamed bits |

A whole packet ends per §3: length is exactly `ceil(13 / 8)` = 2 bytes, and bits 13..15 of the final byte are zero. `PutBits` panics outside [1,32] and `PutValue` does not check fit, so the slot checks the domain itself. A zero-width call is never emitted.

## THE TASK

1. Template: in `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go.tmpl`, add `p01`-prefixed helpers over `*BitWriter` / `*BitReader` that encode and decode `Sample`, with exactly these signatures:
   - `func p01EncodeSample(w *BitWriter, state, mask int) error` writes the 13-bit body (constant, reserved, `state`, `mask`) at the writer's position;
   - `func p01DecodeSample(r *BitReader) (state, mask int, err error)` reads the 13-bit body at the reader's position.
   Writes that fail the domain (a `state` outside 0..4 or a `mask` outside 0..31, negative arguments included) return `*InvalidValue`. Reads that fail the packet (too short for a field, a wrong constant, a set reserved bit, a spare ordinal) return `*Refused` and decode nothing further. A read helper reads only the body; the packet-end checks belong to the shared `(*BitReader).Finish`, which the caller runs after it. You may add further `p01` helpers (for example a whole-packet wrapper), but these two must exist with these signatures.
2. Standalone: create `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go` with `func run` below. It cannot import the template or the shared runtime, so it carries its own bit cursor. Repeat the same rules. Every package-level name other than `run` starts with `p01`.
3. Tests: replace both stubs in `internal/codegen/go2/slot_p01-const-enum-flags_test.go`. Use `go2run(t, pkg, generated, testSrc)` from `foundation_test.go` (`module go2test`, `go 1.26`, rendered `runtime.go`, every rendered slot template, 60-second `go test -count=1 ./...`). Pass `nil` for `generated` and drive the template helpers from `testSrc` (`package <pkg>`). Also copy the standalone file plus a `package main` `_test.go` into a module in `t.TempDir()` (`go.mod`: `module trial`, `go 1.26`) and run `go test -count=1 ./...` there (`exec.CommandContext`, timeout, inherited environment, `cmd.Dir` set). Keep `t.Parallel()`. No network. Both tests fail at base and pass only through this slot's codec. Assert every field, the bit count and the bytes in both directions.

## PUBLIC VECTORS

- `encode Sample 0 0` returns `ok 13 0500`. `decode Sample 0500` returns `ok 13 0 0`.
- State 4 and mask 31: `encode` returns `ok 13 851f`, and `decode` of `851f` returns `ok 13 4 31`.
- Check all five ordinals 0..4 and all 32 mask values against an independent bit packing, including unnamed flags.

## REFUSALS AND NEGATIVE CONTROL

`TestSlot_Go2_P01ConstEnumFlags` also proves these, all through the same codec:

- wrong constant: `decode Sample 0400` refuses;
- a set reserved bit: `decode Sample 0d00` refuses;
- a spare ordinal: `decode Sample a500` (state 5) refuses;
- a wrong length: `decode Sample 05` and `decode Sample 050000` refuse;
- nonzero terminal padding: `decode Sample 0520` refuses;
- an out-of-domain write: state 5, mask 32, or a negative argument refuses.

`TestSlot_Go2_P01ConstEnumFlagsNegativeControl`: take the valid packet `0500` in memory, set one reserved bit (the packet `0d00`), and require that read to refuse while the unmodified packet decodes. Separately flip one constant bit, preserve the other fields and the length, and require refusal. Never modify a checked-in fixture. Removing the constant check must make the negative control fail.

## REFUSAL NAMES

The trial surface's tokens are `wire` for a malformed packet (wrong constant, set reserved bit, spare ordinal, wrong length, nonzero terminal padding) and `invalid_value` for an out-of-domain writer argument. Return exactly `refuse wire` or `refuse invalid_value`. These are the trial surface's tokens, not a claim that `docs/SPEC.md` spells `wire`. `docs/SPEC.md` §5.1 row 10's read-side `out_of_range` is not accepted on this slot.

## TRIAL DRIVER CONTRACT (PUBLIC NATIVE CALL SURFACE).

- The referee copies only `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go` next to its own `driver.go` (`package main`; it declares `main` and helpers whose names start with `trial`), writes `go.mod` (`module trial`, `go 1.26`), and builds with `CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off go build -o driver driver.go slot_p01-const-enum-flags.go`. The file is `package main`, with no `func main`, no build constraint and standard-library imports only. A missing `run` fails the build. It defines `func run(tokens []string) string`.
- The tokens arrive as the program arguments and as the same space-separated line plus one newline on stdin. `run` returns the reply text without a newline. An empty byte string is the token `-`. Numbers are canonical decimal (no leading zero, no `+`). Hex is lowercase, two digits per byte.
- `encode Sample STATE MASK` returns `ok 13 HEX`. `decode Sample HEX` returns `ok 13 STATE MASK`. STATE is the ordinal 0..4 and MASK is 0..31.
- A malformed packet returns `refuse wire`. An out-of-domain writer argument returns `refuse invalid_value`.
- Return exactly those strings and do not panic. A panic, a missing function, a newline inside the reply, or any other shape fails the case.

## RENDERED TEMPLATE CALL SURFACE

The referee also calls the template helpers of THE TASK step 1, built apart from the standalone file (the two may repeat `p01` names). It renders `internal/codegen/go2/runtime.go.tmpl` and `internal/codegen/go2/runtime/slot_p01-const-enum-flags.go.tmpl` with the package name `main`, exactly as `go2run` substitutes it, and builds them with its own `driver.go` (helpers named `trial...`) in one package, with CGO disabled and module downloads off. A missing helper or a signature other than the two above fails the build, and so every case on this surface. It sends the same requests with a last token `template` (`encode Sample STATE MASK template`, `decode Sample HEX template`; STATE and MASK are canonical signed decimal and may be negative or out of the domain) and expects the replies of the trial driver contract:

- `encode`: one fresh `*BitWriter`, one call of `p01EncodeSample(w, STATE, MASK)`; on `nil` it answers `ok BITS HEX` from `BitsWritten()` and the bytes of `Finish()`. An error must be an `*InvalidValue` (answered `refuse invalid_value`).
- `decode`: `NewBitReader` over the packet, one call of `p01DecodeSample(r)`; on `nil` it runs `Finish()` (a false result is `refuse wire`) and answers `ok BITS STATE MASK` from `BitsRead()` and both fields. An error must be a `*Refused` (answered `refuse wire`); its `Reason` text is not graded.
- Any other error type is a failed case.

## PUBLIC TEXT

Describe the technical change only; never name people, hosts or internal tools. Open no PR; never rebase or force-push.

## REPORT

Give the red line at base, the full `DONE-WHEN` output and exit code at head, and `git diff --stat`. The files changed are exactly those in PATHS.
