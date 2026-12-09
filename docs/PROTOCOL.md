# Attempt protocol

These rules apply to every attempt in every lane, whatever the harness. Where an older
note, brief or lane script disagrees with this page, this page wins. The checks in
`scoring/protocol.py` (run by `scoring/check_results.py`) refuse to publish a result
that breaks them, and `tools/launch/` refuses to start an attempt that would.

## 1. Environment

- **Cold.** Each solver session starts new and works on one card, with nothing carried over
  from another card. Workers do not share context, queues or memory across cards.
- **Exact pin.** The packet is the current package of the card (`exact_pin`), unmodified.
- **Full public packet.** The solver sees the brief, the starter, `tests/` and the checker
  (`tests/check.py` and its data). Nothing is stripped.
- **Working toolchain.** The card's compiler or interpreter runs *inside the solver's sandbox*.
  The launcher proves this before the attempt by running it inside the wall.
- **SDK docs.** Any language docs the lane provides for the card's language are present.
- **Checks allowed.** The solver may run its code, the tests and the checker as often as it likes.
- **Nothing else visible.** No other card's solutions, transcripts or grades are reachable.

## 2. Attribution

The harness, model and effort are set explicitly at launch and written to the receipt,
with the harness version and each toolchain's version. A launch with an explicit model
and effort is the attribution; a harness that does not echo the model back does not undo it.

## 3. Sealing

The solver's files are sealed as raw bytes. The sealed bytes must hash-equal the files the
solver left (SHA-256 per file). The receipt records both sets of hashes; they must match.

## 4. Verdicts

| Verdict | When |
|---|---|
| **pass** | Every case passes, on every grading route. |
| **fail** | The solver ended on its own and its code is red: a wrong answer, a compile error, or a crash on any case on any route. A crash is a fail, never a hold. |
| **timed out** | Reported by that name with the limit (for example "timed out at 2 h"). Never called a fail, with one scoped exception: for tier placement, inky's 10 min Flash limit and the 2 h Frontier limit count as fails. |
| **hold** | Only for something plainly ours, with the cause named: `missing-toolchain`, `our-kill`, `sandbox-denial` (of something this page allows), `missing-referee`. |

Every hold names its cause and detail, and ends in a rerun or a written resolution. A hold
is never allowed when the native grade of model-written code shows a crash or a red case:
that is a fail.

## 5. Interruption

A usage-limit cut-off or a driver restart is an **interruption**, not a verdict. The original
is kept as it is, and a fresh cold rerun takes the cell.

## 6. One attempt per cell

The first attempt that ends in pass or fail is the cell's result. A rerun replaces it only when
the original broke this protocol, and the ruling cites the section it broke
(for example `breach:1 tests/ stripped from the packet`).

## Records

`scoring/attempts.csv` holds one row per attempt launched under this protocol, copied from the
launcher's receipt:

| Column | Meaning |
|---|---|
| `tier`, `card`, `model`, `exact_pin` | The cell and the package it ran on. |
| `attempt_id` | Unique ID from the launcher. |
| `harness`, `requested_model`, `effort` | Pinned at launch. |
| `toolchains` | JSON object, tool to version, measured inside the wall. |
| `preflight` | `pass` when every launcher check passed. |
| `source_sha256`, `sealed_sha256` | JSON objects, file to SHA-256: the solver's files and the sealed bytes. |
| `verdict` | `pass`, `fail`, `timeout`, `hold` or `interrupted`. |
| `limit` | The time limit, for `timeout`. |
| `native` | The native grade: `green`, `red`, `crash` or `none`. |
| `code_origin` | `model`, `starter` or `none`: whose code the native grade judged. |
| `cause` | For `hold`: one of the four causes, then `:` and the detail. For `interrupted`: `usage-limit` or `driver-restart`, then the detail. |
| `resolution` | For `hold` and `interrupted`: `rerun:<attempt_id>`, `rerun-queued` or `resolved:<text>`. |
| `replaces`, `breach` | For a rerun of a pass or fail: the attempt it replaces and the section it broke. |
| `receipt_sha256` | SHA-256 of the launcher's receipt in sprint-bench-solutions. |
| `lane` | Empty for a launcher attempt; else the admitted in-flight lane. |
| `sealed_utc` | When the solver's files were sealed (ISO 8601, UTC). |

`scoring/protocol-grandfathered.csv` lists the cells and withdrawals already published when this
protocol was adopted, with that commit. Nothing is added to it; a grandfathered cell whose grade
or pin changes has to come back through `attempts.csv`.

## In-flight lanes

Lanes launched before the launcher (34833423) cannot have launcher receipts.
`scoring/inflight-lanes.csv` names each admitted lane by its manifest SHA-256, its host, the host's
toolchain versions (recorded once for the lane), its models and effort, any seal cut-off, the
coordinator's ruling and the commit that admitted it; `scoring/inflight-cells.csv` lists its
unpublished cells. The list is closed (`ADMITTED_LANES` in `scoring/protocol.py`) and only shrinks,
except on Glenn's own order: `rowan-grok-frontier-20261209` (Grok on the nine Frontier cards, his
live ask of 2026-12-09) was admitted after the launcher because the launcher had no stage/finish
mode and so could not drive a Nexus AI solver. It is the last exception: once stage/finish lands,
every further lane goes through the launcher.
A cell of a listed lane publishes with `preflight` = `inflight`, no per-run toolchains, a passed seal
check, the launch model and effort in the receipt, and a model-code grade (green for a pass, red or a
crash for a fail). Every other rule applies.

## Launching

Every lane starts attempts through `tools/launch/launch.py`. It runs the pre-flight checks,
refuses the cell if any fails, runs the harness, seals the result and writes the receipt.
Harness differences live in adapters under `tools/launch/adapters/`; the checks are shared.
