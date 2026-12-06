# sprint-bench

Proven trial cards and scoring for testing coding work.

sprint-bench measures a model or a serving stack on **wide work**:
many coding agents at once, each implementing one feature of a spec in
one of 17 languages from a stand-alone card, with every result checked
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

**The launch target is 256 READY cards.** Each of the 18 languages has 14 places. Four
languages can take one additional place each. Each admission requires machine proof,
held-back mutation checks, three independent blind reads, a first-attempt blind Flash pass
and native replay. An upstream source may supply at most 40% of distinct READY problems.
Count a problem once across languages when measuring that share.

`cards/` contains the headline benchmark. Qualified overflow goes into `extra/`.
Candidates awaiting proof or correction go into `incoming/`. Run `./bench` for the headline
score, `./bench --extra` for overflow, or `./bench --incoming` for candidates.
The owner's routing file selects each placement. Apply it with
`python3 scoring/route.py ROUTING.tsv`. The previous launch panel is reproducible at
[the PR 47 merge](https://github.com/mas-bandwidth/sprint-bench/commit/2eea71a57c19a1aaba9d8885ee966af18b4bb10f).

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
./run.sh corpus/python2/humaneval-108 /path/to/solution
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
