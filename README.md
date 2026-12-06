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

**Where the cards come from.** sprint-bench is our proven and vetted
set. Its cards are promoted from
[sprint-corpus](https://github.com/mas-bandwidth/sprint-corpus), the
source of candidate cards: a large pool with mechanical checks that is
not itself vetted. A corpus card joins sprint-bench only after it has
been re-proved, run against real models, and had any defects fixed.

**v0.1.0 contains 100 READY cards across 18 languages.** C++, GDScript, Go,
Java, JavaScript, Lua, Moo, Odin, Rust and Starlark have six cards each.
C, C#, Goose, Kotlin, Lobster, Python, Scala and Zig have five each.

The release retains 68 previously installed cards and adds 32 language ports
of existing problems. Each port names its parent card and revision in its
identity file. The 32 ports passed native reference and mutation checks.
A fresh blind DeepSeek Flash attempt passed both the public gate and the
held-back referee on each of the 100 release cards.

`cards/` contains the headline benchmark. `extra/` holds qualified overflow
and `incoming/` holds candidates. Use `./bench`, `./bench --extra`, or
`./bench --incoming` to select the corresponding catalog. To place new
qualified cards in the remaining language slots and send qualified overflow
to `extra/`, use `python3 scoring/route.py ROUTING.tsv --balance-qualified`
with the complete approved routing table.

## Run the whole benchmark

Scoring requires Linux with bubblewrap and the card’s toolchain. See the
[scoring setup](docs/README.md) for offline dependencies and tool locations.

```sh
./bench --width 8 --api openai --base-url https://your-endpoint --model your-model
```

This fans every READY card out at the chosen width against any OpenAI-style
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
