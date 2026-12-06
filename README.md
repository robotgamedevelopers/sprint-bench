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

Sprint Bench contains **500 verified language-specific cards** across 18 languages.
They cover 114 distinct problems. Each tier has five or six cards per language,
giving every language 27 or 28 cards overall.

| Tier | Cards | Distinct problems |
|---|---:|---:|
| Flash | 100 | 52 |
| Pro | 100 | 29 |
| Heavy | 100 | 13 |
| Frontier | 100 | 14 |
| Beyond | 100 | 6 |

A saved blind DeepSeek Flash solution passed the public examples and held-back tests
for every selected card. We replayed all 500 saved solutions through both the
single-card and batch scoring commands. The tiers are reviewers’ difficulty estimates.
DeepSeek Flash solved all 100 Beyond cards on its first attempts across six distinct problems.

Select a panel with the `--tier` option, for example `--tier frontier`.
The default is Flash. Reviewers assign difficulty based on the reasoning
the problem requires. Beyond tasks need a result the grader can check,
such as a construction with a certificate or an explicit counterexample.
`extra/` holds verified cards outside the headline panels and `incoming/`
holds unqualified candidates.

**Reproduce the original 100.** `./bench --legacy-100` selects the exact 100 task revisions in [the v0.1.0 manifest](panels/v0.1.0.json) using the current scorer. The `v0.1.0` Git tag preserves the original scorer and panel digest for historical comparisons. All 100 original tasks passed a blind DeepSeek Flash attempt.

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
