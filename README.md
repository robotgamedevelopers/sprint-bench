# sprint-bench

Proven trial cards and scoring for testing coding work.

sprint-bench measures a model or a serving stack on **wide work**:
many coding agents at once, each implementing one feature of a spec in
one of 18 languages from a stand-alone card, with every result checked
before it counts. The score is cards passed, and passing cards per hour
at full width — not single-request speed. It is the benchmark for the
kind of work [nova-sprint](https://github.com/mas-bandwidth/nova-sprint)
does, and it was built to push
[inky](https://github.com/robotgamedevelopers/inky), a local inference
engine for exactly that load.

Terms, in one line each: a **card** is one stand-alone task (a brief, a
pinned BASE, a gate, a referee). **Width** is how many cards are being
attempted at once. The **gate** is the card's public test command
(`DONE-WHEN`); the **referee** is the strict scorer that checks a
solution against the card's fixed cases. **Report the harness, the
model and the width with every score** — scores without all three are
not comparable.

Cards come from the evaluation split of
[sprint-corpus](https://github.com/mas-bandwidth/sprint-corpus) and from
original tasks written for Sprint Bench. Reviewers check each task and
its test cases. Admission requires a saved solution that passes the
public examples and the held-back tests.

## Difficulty panels

Sprint Bench is assembling two candidate panels across 18 languages. The target is 1,000 each in `flash/` and `pro/`, with 55 or 56 per language in each. The original 500 cards are in the Flash candidate pool. The other three tiers have no selected cards. A card’s directory identifies the pool where it will be calibrated.

**Flash** means fast and easy. Inky, DeepSeek v4.1, Haiku, Luna and Hydrogen must each independently solve every card promptly. Record elapsed time and attempt count for each solve. Review promptness under the fixed run conditions. A DeepSeek pass alone establishes one of the five results.

**Pro** requires a genuine Inky miss and independent passes from at least four of six peers under comparable fixed conditions. The peers are DeepSeek v4.1, Haiku, Luna, Hydrogen, Terra and Sonnet. An untested model, flaky grader or infrastructure failure leaves that model’s result unknown.

For **Heavy**, DeepSeek must struggle and miss some cards on a blind run. **Frontier** uses Opus 5.5 or Sol for that test. **Beyond** uses Fable 5.2 or Astra 6.2. Check solvability independently of the calibration model and count genuine model misses across a fixed panel.

Select a panel with `--tier`. Flash is the default. The previous five-tier roster covered 114 distinct problems. DeepSeek Flash solved all 100 formerly labeled Beyond on its first attempts across six distinct problems.

**Reproduce a historical run.** `./bench --legacy-100` selects the original v0.1.0 card revisions. `./bench --legacy-500` selects the exact 500 revisions in the [five-tier manifest](panels/five-tier-500.json). Both selectors use the current scorer. The v0.1.0 tag and [frozen five-tier commit](https://github.com/mas-bandwidth/sprint-bench/tree/155898741a49ab94192d851b5a62dc52602c29c2) preserve the original scoring implementations and tier assignments.

Qualified surplus lives in `extra/`. Candidates await qualification in `incoming/`.

## Run a difficulty panel

Scoring requires Linux with bubblewrap and the card’s toolchain. See the
[scoring setup](docs/README.md) for offline dependencies and tool locations.

```sh
./bench --width 8 --api openai --base-url https://your-endpoint --model your-model
```

This runs every card in the selected tier at the chosen width against any OpenAI-style
(`/v1/chat/completions`) or Anthropic-style (`/v1/messages`) endpoint,
one agent attempt per card, scores each attempt with the card's gate and
referee, and prints the per-language table and passing cards per hour.
`--lang` and `--limit` run a subset; `--cards lang/feature,...` names specific cards. A run takes a while and a real
endpoint; `./bench --width 2 --lang python2 --limit 2 ...` proves the
loop in minutes.

## Score one card

```sh
./run.sh corpus/python2/humaneval-126 /path/to/solution
./run.sh incoming/python2/ranged-integers /path/to/solution   # a candidate
```

A solution is a directory of files at schema-repository-relative paths.
The last line of output is a JSON verdict.

## Standard benchmarks

[`benchmarks/`](benchmarks/README.md) packages MMLU-Pro, GPQA Diamond,
AIME (2024 & 2025), IFEval and LiveCodeBench as download-only cards
(pinned URL + SHA-256, never copied into this repository):

```sh
python3 benchmarks/run.py gpqa-diamond --api openai --base-url https://your-endpoint --model your-model
```

You need `git`, Python 3.11 or newer and Go 1.26 or newer, plus the
toolchain for each card's language (the docs list them all). The first
run downloads each language's pinned schema commit (a depth-1 tag
fetch, a few MB per language) into `~/.cache/sprint-bench`.

AGPL-3.0, as [mas-bandwidth/schema](https://github.com/mas-bandwidth/schema).
See `LICENSE`.

Full guide: [docs/README.md](docs/README.md).
