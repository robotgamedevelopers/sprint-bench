# perfect-100 solve sweep (2026-12-04), WIP

Fresh model attempts on all 174 cards, through this repository's own `bench.py` with `--keep-candidates`, to give
each card (a) a reference tree green through the current scorer, (b) a model solve from the card text alone, and
(c) finished fails for discrimination. Final numbers are written here when the arms finish.

## Arms

| arm | harness | model (as the endpoint names it) | hosts, width |
|---|---|---|---|
| `agent-dsflash` | p100-harness v1: opencode 1.18.20 (`opencode run --model deepseek/deepseek-flash`) in nova-sandbox, `tools/harness.sh` | `deepseek-flash` (DeepSeek-V4.1-Flash) | bench A 8 (12 languages), bench B 3 (5 languages) |
| `stock-dsflash` | bench-harness v1 (bench.py's stock harness: one completion, no tools) | `deepseek-flash` (DeepSeek-V4.1-Flash) | bench A 8, bench B 3 |
| `agent-dsv4pro` | p100-harness v1, `opencode run --model deepseek/deepseek-v4-pro` | `deepseek-v4-pro` (DeepSeek-V4-Pro) | cards `agent-dsflash` did not pass, budget allowing |

- Scorer: sprint-bench main `c805ee4` (branch `rowan/perfect-100` changes nothing under `scoring/` or `cards/`),
  panel `sprint-bench-panel-2`, digest `7cba4fe3902fe6b96e10e8d86c9af9f3a93d17122718b8a6639348e3cd5b5c0b`
  (`python3 scoring/panel.py check` green on both benches).
- Every arm runs `--card-timeout 0`: **no time limit on any model attempt**, and none in the harness.
- Benches: bench A runs c2 cpp2 csharp2 go2 goose2 java2 js2 lobster2 lua2 moo2 python2 rust2; bench B runs gdscript
  kotlin odin scala zig (Scala's pinned coursier cache fetched with `scoring/toolchains.py scala fetch` into the
  sweep's own cache). Before any model call, `./run.sh <card> <empty dir>` gave a clean BASE red (verdict fail, named
  gate failures) for one card of every language on its bench.

## The key and the spend ceiling

`tools/keyproxy.py` (adapted from the flash trial's) runs on the coordinating machine under `nova-secrets exec`, holds the provider
key in memory only, and listens on 127.0.0.1:47641; the benches reach it through `ssh -R` and hold only the sweep's
random token. It forwards only `deepseek-flash` and `deepseek-v4-pro`, meters every call from the provider's usage
record at the registry's prices (flash $0.30 / $1.20 / $0.006 cached per million tokens; v4-pro $1.32 / $3.96 /
$0.044), and refuses new calls (HTTP 402) when the spend at registry prices (cached input at the cached price, as
the provider's usage record reports it) plus a reserve per call in flight ($0.50 flash, $1.60 v4-pro) would pass
$42, three dollars under the **$45 ceiling** for all arms together. A call cut off by the cap is an infrastructure hold.

## Verdict rules (locked)

pass / fail / hold / timeout are reported separately, always. A **fail** is only an attempt that finished on its own
and was red with a named cause. A **timeout** or a **hold** is never a fail and never evidence against a card or a
model. No time limit on model attempts. An infrastructure break (proxy down, forward dropped, a 402 from the cap) makes
a hold; those cards are re-run, and the re-run is recorded as such. A re-run after a fail is a second attempt, recorded
beside the first, never replacing it.

## Follow-ups (how the tables were filled)

- **Re-runs after an infrastructure hold.** A hold whose cause is the key proxy or its forward (connection reset,
  remote disconnected, the harness's proxy-unreachable wall test, a cap refusal) is run again in a new run of the same
  arm (`<arm>-rerunN`), at most three times; the table marks it `re-run after hold` with `re_run_of` the held attempt.
- **Re-scores.** An attempt whose kept tree did not finish in the scorer (a referee case at the scorer's own time
  limit, a gate with no terminal result) is scored again from its kept tree with the bench's sweep scorer: the same
  attempt, kind `re-score`, with the `scoring_sha256` of the scorer that made it. The 10 csharp2 agent attempts the
  F4 scorer defect made red (`void-by-scorer-defect`) were re-scored once with the fixed scorer (commit `c43dc12`,
  scoring digest `c39f8040…2ae9`), with `DOTNET_ROOT` exported as the fix requires; no new model attempt was paid.
- **Second attempts.** Every card `agent-dsflash` finished red (a real, scored fail) gets one `agent-dsv4pro` attempt
  and then a second `agent-dsflash` attempt (`agent-dsflash-a2-N`), recorded beside the first, never replacing it.
- **A second run on bench B.** Bench B runs the arm's cards in name order at width 3; the scored cards of odin, scala
  and zig were handed to a second run of the same arm (`agent-dsflash-b2`) so their references come sooner. A handed
  card is never attempted by the first run (the harness exits 90 before any model call) and is not a row.
- **Stock-harness format failures.** The stock harness asks for one JSON file map. Most of its non-JSON replies are
  about a hundred tokens long and are a tool call written out as text (the model asks to run `ls` first): the one-shot
  harness gives it no tools. Those rows have `reached_scorer=no` and are counted under **format**, apart from fails
  that reached the gate or referee; they say nothing about the card.

- **Single-card runs on revised cards** (`agent-dsflash-single.tsv`). A card revised after the sweep gets one
  blind `agent-dsflash` attempt on its exact revision, as its own run of the arm (`agent-dsflash-<card>-r<N>`):
  the same `tools/harness.sh` (p100-harness v1, opencode 1.18.20 in nova-sandbox, the sweep's key proxy),
  bench.py with `--card-timeout 0`, one card at width 1. The model gets the card file and its BASE only. Each is
  scored by the scorer its revision was qualified on, with the private ledger installed outside every wall:
  `port/fixed/zig/atan2` r3 by `72b41552` plus the card's r3 files (scoring `8dc33ad5`), ledger `6142e5e8`
  (3,221 rows); `goose2/packet-structs-and-unions` r4 by its card branch at `1d2ccaa6` (scoring `5ac9db94`),
  ledger `db835ad9` (74 rows); `starlark-nexus-client-window-prompt` r2 by `76aebf9` plus the r2 export
  (scoring `14dead6e`), ledger `9453c281` (1,020 rows, 646 of them not in the public vectors). These rows are
  written with `tools/tabulate.py` against that scorer tree; `kept_tree_sha256` is taken from the directory
  bench.py kept (`<language>_<slot>`, the language from the card's front matter), which `tabulate.py` now
  names for port and policy card ids too (before, it took the card id's first part and wrote `absent`).
  `lobster2/table-scalars` r7 (2026-12-05) is scored by `b319fc18` plus the r7 source change (tree `960fe715`,
  scoring `b457ffcd`), scored ledger `9d821a1f` (305 rows; panel `b446168a`); the same kept tree was also scored
  against the calibration ledger `afc81bc8` (87 rows) on a separate copy, reported apart and not a row. The attempt
  finished on its own with the public gate green and the referee red at build: the generated module does
  `import wire`, which the public test helper supplies beside it and the referee's standalone build does not.
  `lobster2/table-scalars` r8 (2026-12-05, source `e220c12f`, tree `585a9071`) builds the public gate's slot
  standalone, as the referee does, and changes nothing else (same scorer `b457ffcd`, same ledgers). Its attempt is a
  new run of the arm on the new revision, recorded beside the r7 fail, which stands. The model was given the served
  r8 brief (`895965ad`: the public body `8c8c530b` with `$LOBSTER` written as the bench's interpreter path) piped into
  the unchanged `tools/harness.sh`. Scored ledger `9d821a1f` (305 rows; panel `2b9fa86b`); calibration `afc81bc8`
  (87 rows; panel `6478fd54`) on a separate copy, reported apart and not a row: green on both.
  `gdscript/table-blobs` r8 (2026-12-05, card `c62f306d`) is scored by the mapped parent `4add5f00` plus the r8
  source-only change (`scoring/tools/gd_t05.py`; scoring `c536a40d`), private ledger `ac6f795e` (247 rows, all held
  back; panel `2d1df74b`). The model was given the served r8 brief (`19396745`: the public body with `$GODOT` written
  as the bench's Godot path) piped into the unchanged `tools/harness.sh`. It finished on its own with the public gate
  green and the referee red (mismatch from case-0047; 236 of 247 cases matched).
  `lobster2/table-strings-and-bytes` r9 (2026-12-05, source `7de7d832`) is scored by the integrated route: `72b41552`
  plus the public conformance change, the r9 card and its driver (scoring `f0cebff6`), private ledger `0783c6a1`
  (290 rows; panel `cb9ebf0e`). The model was given the served r9 brief (`34a97c01`, `$LOBSTER` written as the bench's
  interpreter path). Pass: the gate green, the referee green on all 290 ledger cases, the 7 public conformance checks
  (counted apart from the ledger) and the registration hook.
  `odin/ranged-integers` r3 (2026-12-05) is scored by the integrated scorer at `3ac30150` unchanged (scoring
  `bfc259a8`) with its private ledger `e3dbcbf1` installed (68 rows plus the registration hook; panel `fde531ca`).
  bench.py served the whole card file (`72b2e13e`) to the unchanged `tools/harness.sh`. Pass: the gate green, the
  referee green on all 68 ledger cases and the hook.

<!-- results:begin -->

## Results (2026-12-05 20:45Z)

Spend: $64.95 at registry prices of the $45 ceiling for all arms together (11731 calls; proxy refusals at the cap: 0).

Counts are standing attempts per card (see `tools/summarize.py`): a hold that was re-run is replaced by its
re-run and counted under "re-run holds"; a re-score replaces the verdict of the attempt it scored again.
**fail** reached the scorer and was red with a named cause; **format** is the one-shot stock harness's
reply that was not a file map (never scored: it shows nothing about the card); **void** is a red caused
by a scorer defect (F4, csharp2 in the wall), never a fail; a referee case killed at the scorer's own case
time limit is a **timeout**, never a fail. Per-attempt rows: `<arm>.tsv`.
### agent-dsflash-single

| language | attempt | pass | fail | format | void | hold | timeout | re-run holds |
|---|---|---|---|---|---|---|---|---|
| goose2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| lobster2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| port | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| starlark-nexus-client-window-prompt | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | 1 | **4** | **1** | **0** | **0** | **0** | **0** | **0** |

### agent-dsflash, spend $16.96

| language | attempt | pass | fail | format | void | hold | timeout | re-run holds |
|---|---|---|---|---|---|---|---|---|
| c2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| cpp2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| csharp2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| gdscript | 1 | 3 | 4 | 0 | 0 | 0 | 4 | 0 |
| go2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| goose2 | 1 | 9 | 1 | 0 | 0 | 0 | 0 | 0 |
| goose2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| java2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| js2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| kotlin | 1 | 7 | 3 | 0 | 0 | 1 | 1 | 0 |
| lobster2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| lua2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| moo2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| odin | 1 | 8 | 1 | 0 | 0 | 1 | 0 | 0 |
| python2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| rust2 | 1 | 10 | 0 | 0 | 0 | 0 | 0 | 1 |
| scala | 1 | 10 | 1 | 0 | 0 | 0 | 0 | 0 |
| zig | 1 | 4 | 5 | 0 | 0 | 1 | 0 | 0 |
| zig | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| **all** | 1 | **151** | **15** | **0** | **0** | **3** | **5** | **1** |
| **all** | 2 | **1** | **1** | **0** | **0** | **0** | **0** | **0** |

### agent-dsv4pro, spend $14.44

| language | attempt | pass | fail | format | void | hold | timeout | re-run holds |
|---|---|---|---|---|---|---|---|---|
| gdscript | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| goose2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| kotlin | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| odin | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| zig | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| **all** | 1 | **3** | **6** | **0** | **0** | **0** | **0** | **0** |

### stock-dsflash, spend $10.01

| language | attempt | pass | fail | format | void | hold | timeout | re-run holds |
|---|---|---|---|---|---|---|---|---|
| c2 | 1 | 2 | 4 | 4 | 0 | 0 | 0 | 0 |
| cpp2 | 1 | 3 | 1 | 6 | 0 | 0 | 0 | 3 |
| csharp2 | 1 | 0 | 0 | 9 | 0 | 1 | 0 | 6 |
| gdscript | 1 | 0 | 2 | 8 | 0 | 1 | 0 | 0 |
| go2 | 1 | 2 | 2 | 5 | 0 | 1 | 0 | 10 |
| goose2 | 1 | 0 | 1 | 6 | 0 | 3 | 0 | 10 |
| java2 | 1 | 4 | 2 | 4 | 0 | 0 | 0 | 10 |
| js2 | 1 | 1 | 1 | 8 | 0 | 0 | 0 | 11 |
| kotlin | 1 | 0 | 2 | 9 | 0 | 1 | 0 | 0 |
| lobster2 | 1 | 0 | 5 | 5 | 0 | 0 | 0 | 10 |
| lua2 | 1 | 2 | 2 | 6 | 0 | 0 | 0 | 5 |
| moo2 | 1 | 1 | 4 | 5 | 0 | 0 | 0 | 4 |
| odin | 1 | 0 | 1 | 4 | 0 | 5 | 0 | 0 |
| python2 | 1 | 0 | 2 | 8 | 0 | 0 | 0 | 0 |
| rust2 | 1 | 0 | 0 | 8 | 0 | 2 | 0 | 0 |
| scala | 1 | 0 | 1 | 9 | 0 | 1 | 0 | 0 |
| zig | 1 | 0 | 2 | 4 | 0 | 4 | 0 | 0 |
| **all** | 1 | **15** | **32** | **108** | **0** | **19** | **0** | **69** |

<!-- results:end -->
