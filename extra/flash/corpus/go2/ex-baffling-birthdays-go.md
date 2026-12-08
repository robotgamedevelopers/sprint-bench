---
family: corpus
slot: ex-baffling-birthdays-go
language: go2
corpus_language: go
revision: 2
base: 9e9f429f34b78b438205b4ce3d7a216c50274bb0
base_files_sha256: 2b818eb3a0913e88b001ea07ddd7e90079fa070f09fadc54702ee0eeac281e79
cases_sha256: 7b86680fa6ad05c0c9c171f49de03e64443643fdde0f88d349679f80d054c87d
owned: bafflingbirthdays.go
licence: MIT
notice: extra/flash/corpus/go2/ex-baffling-birthdays-go.base/NOTICE.md
---
tier: flash
PATHS: bafflingbirthdays.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/baffling-birthdays kind=spec-impl

# Baffling Birthdays (Go)

## The task

### Introduction

Fresh out of college, you're throwing a huge party to celebrate with friends and family.
Over 70 people have shown up, including your mildly eccentric Uncle Ted.

In one of his usual antics, he bets you £100 that at least two people in the room share the same birthday.
That sounds ridiculous — there are many more possible birthdays than there are guests, so you confidently accept.

To your astonishment, after collecting the birthdays of just 32 guests, you've already found two guests that share the same birthday.
Accepting your loss, you hand Uncle Ted his £100, but something feels off.

The next day, curiosity gets the better of you.
A quick web search leads you to the [birthday paradox][birthday-problem], which reveals that with just 23 people, the probability of a shared birthday exceeds 50%.

Ah. So _that's_ why Uncle Ted was so confident.

Determined to turn the tables, you start looking up other paradoxes; next time, _you'll_ be the one making the bets.

~~~~exercism/note
The birthday paradox is a [veridical paradox][veridical-paradox]: even though it feels wrong, it is actually true.

[veridical-paradox]: https://en.wikipedia.org/wiki/Paradox#Quine's_classification
~~~~

[birthday-problem]: https://en.wikipedia.org/wiki/Birthday_problem

### Instructions

Your task is to estimate the birthday paradox's probabilities.

To do this, you need to:

- Generate random birthdates.
- Check if a collection of randomly generated birthdates contains at least two with the same birthday.
- Estimate the probability that at least two people in a group share the same birthday for different group sizes.

~~~~exercism/note
A birthdate includes the full date of birth (year, month, and day), whereas a birthday refers only to the month and day, which repeat each year.
Two birthdates with the same month and day correspond to the same birthday.
~~~~

~~~~exercism/caution
The birthday paradox assumes that:

- There are 365 possible birthdays (no leap years).
- Each birthday is equally likely (uniform distribution).

Your implementation must follow these assumptions.
~~~~

## Interface

Implement these functions in `bafflingbirthdays.go`, package `bafflingbirthdays` (Go 1.26 or newer, standard library only):

```go
// SharedBirthday: whether at least two of the birthdates (each "YYYY-MM-DD", a valid date, never February 29) fall on the same birthday, i.e. the same month and day in any year
func SharedBirthday(birthdates []string) bool

// EstimatedProbabilityOfSharedBirthday: the probability, in percent (0 to 100), that at least two of group_size people (group_size >= 1) share a birthday, with 365 equally likely birthdays and no leap days: compute it exactly, 100 * (1 - (365/365) * (364/365) * ... * ((365 - group_size + 1)/365)), not by random simulation; compared to within 0.001
func EstimatedProbabilityOfSharedBirthday(groupSize int) float64
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/baffling-birthdays` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
