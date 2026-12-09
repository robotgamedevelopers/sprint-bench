# Changes to cards, the scorer and the panel

A card is never changed in place without a trace. Every change to a brief or a case ledger
raises the card's `revision` (front matter; a card without the field is revision 1), is
recorded here with the past results it voids, and changes the panel digest in `panel.json`
(`python3 scoring/panel.py check`). A fixed revision replaces the broken one: the old revision
is not kept as an alternative, and results on it are not results on the new one.

A revision that is replaced for a defect is void for every outcome, from every model and every
harness: its passes, its fails, its holds and its timeouts. A fail on a defective revision is
void even when the solution's own error was real, and a pass on it is not a pass on the fixed
card.

Results are identified by panel digest, card, revision and brief SHA-256 (the card file's bytes
after the front matter). `VOID.tsv` is the same void list in machine-readable form.

## Original ten Frontier cards restored and locked

All seven cards listed below returned to the active Frontier roster with their revision-2 packages and grades. The placement trials are retained as historical evidence.

## Seven Frontier cards placed in Pro extras

Seven revision 2 Frontier cards move to Pro extras: Lobster Binary Subsequence Rotation, Shifts, Stripe 2, Buy Low Sell High, Holes and Wi-Fi, and Moo Phoenix and Odometers. On each exact pin, DeepSeek v4.0 Pro solved its cold first attempt and DeepSeek v4.1 Flash solved too, both passing the public and hidden tests on both native routes, and Inky failed. Six Inky attempts reached the 600-second card deadline, which counts as a failure for tier placement. On Stripe 2, Inky finished in 377 seconds, but its program exited with status 1 on held-out cases h001, h028 and h054 to h060 on both native routes. The grader recorded a hold, and the benchmark coordinator ruled it an Inky failure. Under the tier targets, these results place the cards in Pro.

The packages, revisions and exact pins are unchanged. Pro extras are outside the active roster, which stays at 200 Pro cards. Active Frontier now has three cards: Isolation, Optimal Encoding and Connected Users. The 30 Frontier grades last published on these pins (Opus 5.5, Fable 5.2, Astra 6.2, Sol 6.2 and Muse Wonder) move with their rulings and attributions to [the extras grade history](docs/history/extra-grades.csv) and [its attributions](docs/history/extra-attributions.csv). That history also records the 21 placement results with their grade receipts and the Stripe 2 ruling. Revision 1 grades remain in the by-revision archive.

## Two Pro runtime requirements

Forbidden Value (Rust), revision 2, states and enforces an 8 MiB main-thread stack in both the public and private runners. Clock Ledger Gaps (Lobster), revision 2, documents the default 100,000-byte limit on one ASCII print and adds public cases on both sides of that limit. Both editions retain their private inputs and expected answers. Prior results belong to revision 1.

## Runtime behavior on three contest ports

Revision 2 of Moo Phoenix and Odometers documents the fixed-point range and call stack.
Revision 2 of Lobster Adilbek and the Watering System documents sorting behavior with repeated keys.
Revision 2 of Lobster Paired Payment explains how to emit a complete long answer.
All previous results on these three cards belong to revision 1.

## Six Flash competition and function-card corrections

The C, C#, Odin and Zig editions of Second-Price Auction now use the same two-line input layout in public and private cases. All bid values, answers and ordered cases are preserved. The C, C# and Odin editions advance to revision 2, and Zig advances to revision 3.

The Scala edition of MBPP 118 specifies that splitting on an ASCII space preserves empty fields, including trailing ones. The Kotlin edition of MBPP 616 specifies floor-division remainders for signed operands. Both move to revision 2 and include a public example that distinguishes the intended behavior.

## Lower-tier input, fixture and comparator repairs

Revision 2 corrects 53 Flash, 31 Pro and 13 Heavy editions. It repairs starter input in 75 editions, including two whose private inputs also needed repair. Other changes align the written operations and input layouts with the task, enforce the declared domain and result type in function cards, and disclose and align Raging Thunder's public and private run budgets. The three HumanEval 115 editions keep the same solver-facing bytes and may replay attributable prior submissions.

In an imported corpus brief, the introductory `tier` field records the source packet's authoring label. The catalog directory supplies the active tier in the runnable panel and determines the model roster. The native scorer checks the pinned interface, fixtures and budgets independently of the authoring label.

Earlier grades belong to the superseded exact pins. Revised tier placement awaits qualification on the revised package. In particular, every revised Heavy card must again record a DeepSeek v4.1 Flash miss and a DeepSeek v4.0 Pro solve. The revised package preserves the earlier tier route while those results are outstanding.

Historical evidence for 11 GDScript outcomes identifies where the starter merged input lines and records a separate diagnostic on the Hydrogen arithmetic error. Each original outcome is preserved in the by-revision results archive. [Historical GDScript annotations](docs/history/gdscript-starter-v1.csv). [Public evidence index for all 1,057 prior cells](docs/history/lower-tier-r1-evidence.csv).

## Connected Users, Sorted Pages, revision 2

The 10-million-user workload now stays within its promised population. The brief gives the heartbeat and burst limits, defines freshness at response completion, and specifies a 10 ms nearest-rank p95 and a 30 ms maximum on the named hardware. Public examples cover return after expiry and a tie spanning a page boundary. Revision 1 results remain historical under their original package pin.


## Frontier Lobster input, revision 2

All eight Frontier Lobster cards now include a reader for complete input rows.
The earlier starter treated each 999-byte runtime read as a row and could stop
early at a fragment boundary. Holes also corrects power values outside the
specified range in its private cases. All revision 1 outcomes on these eight
cards belong to the superseded revision.

The Go Pro edition of Holes also moves to revision 2 with the corrected
private cases. Its public brief and starter remain byte-identical.

## Panel 2 — 2026-12-04

`sprint-bench-panel-2` replaces `sprint-bench-panel-1`
(digest `4019810fa4715c1e359e7b9f8565a28ea07da677f184bc45dbd1477287e184b5`: the tree at
8ec645f, by the same digest rule). The new digest is in `panel.json`.

### Linux isolation for submitted code

The public gate, referee build and each case now run in a fresh bubblewrap
namespace. The referee compares the captured responses in its own process
after rechecking the scoring digest. Setup failures hold the attempt. This
change updates the scorer digest and leaves the card revisions intact.

### Scorer: the Scala gate needed the network, and infrastructure trouble scored as red

Root cause. The scala cards' gate (`go test` → `runSlotNative` → `scala-cli test`) resolves
Scala 3.10.1 and MUnit 1.2.1 through coursier. The runner gave the gate no dependency cache, and
the BASE test helper gives scala-cli a fresh home per test, so every gate run of every scala
card downloaded the toolchain from Maven Central. At width, Maven Central answered HTTP 429 and
the gate exited 1 on a correct solution. The referee builds the same solution offline from
`$COURSIER_CACHE`, so it was green: gate red, referee green, on one tree. On a machine with the
network but no cache the disagreement reverses (gate green, referee red with "missing pinned
Scala dependency"). Either way the old runner called it a fail.

Fix.
- `scoring/toolchains/scala-coursier.lock` pins the 40 Scala artifacts by Maven path and
  SHA-256; `python3 scoring/toolchains.py scala fetch` fills a cache from Maven Central by
  exactly those URLs and digests, and `scala verify` checks one.
- The runner gives the agent harness, the gate and the referee the same `COURSIER_CACHE` with
  `COURSIER_MODE=offline`. No scala card touches the network while it is attempted or scored.
- Verdicts are now `pass`, `fail`, `hold` or `timeout` (`scoring/run_card.py`: `judge_gate`,
  `judge_referee`, `combine`). A verdict needs a complete run: both of the card's tests by exact
  name, each with exactly one terminal result. `fail` needs a witnessed, named failure: a
  `--- FAIL:` for one of the two tests with the other also reported (a test failure), no test
  run at all because the candidate does not compile (a build error, named apart), or a referee
  case that is wrong. Everything short of that is a `hold`, and hold beats red: a missing tool
  or pinned dependency, a download error, a gate that was killed or ended on a signal, a test
  with no result, a `--- SKIP:` (never a pass, and not a failure), two results for one name,
  results that contradict the exit status, or any nonzero exit without a named failure. A
  timeout is its own category and never a failure. A card whose toolchain is absent is held
  before any attempt is made.
- The referee's word counts only when it finished saying it: exactly one `REFEREE_VERDICT`
  line and a matching exit status (green 0, red 1, hold 2, timeout 3). A green line followed by
  a kill, two different lines, or a green line with exit 2 is a hold.
- Inside `scoring/score.py`, red is only the judge's own finished word: it exits 1 cleanly and a
  failing build or case can be shown for it. A judge that was killed or ended on a signal, that
  could not be started, that failed inside its phase, or that exited 0 without the pass line for
  this run's nonce is a hold, even when every case output on disk is the expected one.
- An agent harness command must exit 0 when it has made its attempt. Any other exit (a command
  that is not found, a crash, a kill) is a hold and nothing is scored: the untouched BASE is
  never graded as the model's work.
- Each bench result keeps three states apart: `submission` (made, or none and why, with the
  harness's exit status), `gate` and `referee`.
- `scoring/tools/install_scala_cache.py` installs the pinned cache on a host in one idempotent
  step for a fleet play: fetch by the lock, verify every SHA-256, swap in, read-only, then one
  real offline `scala-cli test` against it.
- `panel.json` is verified field by field and row by row against a fresh build before anything
  is scored (`./run.sh`, `./bench`, `scoring/score.py`) and by `scoring/panel.py check`; an
  edited row is caught even when the stored digest was left alone.
- `score.py --diagnose` now reads each reply with the judge's own reader. It used to print
  `ok` for a reply the judge refused (a second newline), so a red verdict could show no
  failing case.
- `bench.py`: `--card-timeout 0` means no limit; results carry `verdict`, `cause`, the card
  `revision` and the panel digest.

Card revisions: none (the scala briefs are unchanged; the defect was the scorer's).

Void under panel 1: exactly these four results (scored by this repository's runner at 8ec645f):

| card (r1) | model | run | recorded | on re-score with the fixed runner |
|---|---|---|---|---|
| scala/fixed-form-core | MiniMax-M4 | amd1-m4-nolimit | gate 1, referee green | pass (gate pass, referee green) |
| scala/fixed-form-core | deepseek-v4-pro | amd1-dsv4pro-nolimit | gate 1, referee green | pass |
| scala/floats-and-compressed-floats | MiniMax-M4 | amd1-m4-nolimit | gate 1, referee green | pass |
| scala/floats-and-compressed-floats | deepseek-v4-pro | amd1-dsv4pro-nolimit | gate 1, referee green | pass |

These four are the whole void set for this defect. The evidence supports no more: each was
replayed, and each re-scores as pass with the pinned offline cache. The runner did not keep
the gate's own output in those runs; the Maven failure (`Error downloading …`, `HTTP 429`) is
in the agent's own gate runs in the same session's log for three of the four, and the fourth
(deepseek-v4-pro, floats-and-compressed-floats) shows the same gate-red, referee-green split
without a 429 line in its log. No other scala result is voided: a scala fail, pass or timeout
on panel 1 stands as recorded unless its own evidence shows this failure.

Not affected: results scored by a harness that already handed the gate a pinned offline
coursier cache.

### zig/fixed-form-core: revision 2

Root cause. The referee builds its driver in a directory that holds only
`internal/codegen/zig/runtime/*.zig` and its own `main.zig`; nothing the card's Go hook
generates exists there, so the runtime file must carry the `Cfg` layout itself. The r1 brief
said only that the referee "compiles `main.zig`". A solution that emitted the layout from the
generator and imported it from the runtime (the design the brief's first hook invites) passed
its gate and failed the referee's build with `unable to load "fixed_form_core.zig"`. The r1
brief also said "one JSON response line" where the referee enforces exactly one line ending in
exactly one newline; a solution printing a second newline on refusals was red while
`--diagnose` reported every case `ok`.

Fix. r2 adds two sentences to the trial driver contract: what the referee's build directory
holds (and so what the runtime file may import and must carry), and the stdout framing as the
referee reads it (one JSON value, then a single newline as the last byte; a second newline
anywhere fails the case).
Nothing else in the brief, the BASE, the gate or the ledger changed.

Proof of r2. BASE stub: gate fail, referee red. A reference written from the r2 brief and the
BASE tree alone (a separate solver that saw no cases and no other solution): gate pass, referee
green at first scoring; after the stdout sentence was reworded in review to match the judge's
reader, a second such reference from the final text (brief SHA-256
`ea346fd108b04ac3d15e35821dc63f3505b4b195fa13805ce97d9954a2e262b3`): gate pass, referee green
again. The recorded r1 solution that passed still passes; the two r1 reds re-score as
fail with the cause named, and both causes are now stated in the brief.

Still open on this card (found by the reference solve; none touches a scored case, so r2
stands, and they are the work list for a revision 3): the brief tells the test to run
`internal/fixedvector` vectors, but that package does not build at BASE (it imports
`internal/slowtest`, absent from the tree) and its vector files are build output that is not
committed; "SPEC-TABLES §18" is cited for decode invariants that live in §3.4 and §6.5 and in
FIXED-FORM-ALGORITHM §4–§5; the contract names three refusal classes without saying which of
the spec's other classes map to `wire_damaged`, or what an encode refusal is called; and
`runtime/root.zig` carries a BASE test that expects every slot to stay unimplemented.

Void: revision 1 (brief SHA-256 `512ee1d8d7c8e1f0782da403a758769ed728843d588d6045019237e2c7a660d4`)
for every outcome, from every model. The results recorded on it in the runs examined:

| model | run | recorded | note |
|---|---|---|---|
| deepseek-v4-pro | amd1-dsv4pro-nolimit | gate green, referee red | the defect itself: the runtime imports a generated file |
| deepseek-flash | amd1-dsflash-900s | gate green, referee red | the defect itself: all four replies correct, refusals end in two newlines |
| deepseek-flash | amd1-dsflash-diag | pass | void with the revision; it is not a revision 2 pass |
| MiniMax-M4, deepseek-flash, deepseek-v4-pro | four timed-out or stopped runs | timeout | void with the revision |

### PATHS named files that do not exist at BASE: 17 cards, revision 2

Root cause. The `PATHS` line of these cards named the slot's runtime file with another
language's extension (`.py` or `.java` for a `.cs`, `.java` or `.mjs` file). The body of each
brief names the real file. An agent that reads the tree is unaffected; the stock harness
(`bench-harness v1`) writes exactly the files `PATHS` names, so it wrote the solution to a
file nothing compiles. Found by `scoring/lint_cards.py`, which now checks every card.

Fix. The one path in each `PATHS` line, nothing else:
csharp2 128-bit-integers-and-fixed-point, constants-enums-and-flags, packet-arrays,
packet-structs-and-unions, table-scalars, table-strings-and-bytes; java2
128-bit-integers-and-fixed-point, packet-arrays, packet-structs-and-unions, table-scalars,
table-strings-and-bytes; js2 128-bit-integers-and-fixed-point, constants-enums-and-flags,
packet-arrays, packet-structs-and-unions, table-scalars, table-strings-and-bytes.

Void: revision 1 of each of these 17 cards for every outcome, from every model and every
harness. A stock-harness attempt wrote its solution to a file nothing compiles; an agent that
reads the tree was not misled, but the revision it ran is defective and is replaced, so its
results do not carry over. `VOID.tsv` lists the 19 results recorded on them in the runs
examined (16 passes, 2 timeouts, 1 fail), among them all results on js2, csharp2 and java2
128-bit integers and on csharp2 and js2 constants, enums and flags.

### The 128-bit integer reds: real solution errors

The 128-bit integer card was suspected because it went gate green, referee red and then passed
on a re-run. Each red was replayed and is a real error against an explicit line of the brief;
the gate is the solver's own test, so it cannot catch a solver's misreading of the contract.
No brief or ledger change came out of this.

| card | model | run | what the solution got wrong | standing |
|---|---|---|---|---|
| rust2/128-bit-integers-and-fixed-point r1 | deepseek-v4-pro | amd1-dsv4pro-900s | declares `Reason::NonZeroPadding`; the brief gives `NonzeroPadding` and says the driver matches the five variants exactly | the red stands |
| lobster2/128-bit-integers-and-fixed-point r1 | deepseek-v4-pro | amd1-dsv4pro-900s | accepts a `uint128` write of a negative value and of a value above `2^128 - 1`; the brief says both refuse as `invalid_value` | the red stands |
| js2/128-bit-integers-and-fixed-point r1 | deepseek-flash | amd1-dsflash-900s | reads the token line as `LAYOUT OP ...`; the brief gives `encode uint128 VALUE` | **void**: revision 1 of this card is void for every outcome (its `PATHS` line, above). The error was real; the result does not count |

### Leads examined, not card defects (left unchanged)

| card (r1) | model | run | finding |
|---|---|---|---|
| scala/integer-bits | deepseek-v4-pro | amd1-dsv4pro-900s | Every case exits 1: the solution's hand-written JSON reader has no array case and the request's `params` holds one. The brief promises "one UTF-8 JSON request line" and shows `"params":...`; a reader of JSON must read JSON. Two other models pass from the same brief. The red stands. A later revision could show the `params` shape. |
| gdscript/strings-and-bytes | deepseek-v4-pro | amd1-dsv4pro-900s | 16 of 19 cases wrong, starting with the decode of `hello`; the brief states the request and reply shapes these cases use, and two other models pass from it. No brief or gate fault was found. The red stands. |
| lua2/ranged-integers | — | — | Proven in the ledger, two recorded passes, no gap on record for the current text. Unchanged. |
