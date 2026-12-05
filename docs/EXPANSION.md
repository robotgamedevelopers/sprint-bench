# Toward 1,000 proven cards

sprint-bench is growing from 174 proven cards to 1,000. The new cards come from the
[sprint-corpus](https://github.com/mas-bandwidth/sprint-corpus) candidate pool, which turns open
programming-problem sets into "implement X in language Y" cards: one language-neutral problem
record, one adapter per language.

## What a card needs to join

1. **Machine proof.** The gate and the referee are red at the stub and green with the reference;
   every standard wrong implementation (mutants, and the source's own rejected submissions where
   it has them) is caught by held-back cases; judging happens outside the code under test; the
   build and check run offline.
2. **One independent review** of brief, reference and check together.
3. **One blind first-attempt solve by a Flash-class model.** A failure sends the card back for a
   defect check; it never makes the card a "hard" card.
4. A random 10% sample gets three independent reviews.

## What the 1,000 will look like

- **Flash/pro work:** ordinary sprint tasks that capable models complete. Separating strong
  models from weak ones is not the goal.
- **Every card language, balanced:** at least 30 and at most 100 cards per language.
- **Mixed domains:** algorithms and contest problems are capped at 40%; parsing, serialization,
  wire formats, state machines, protocols and systems-style work make up at least 15%, largely from
  ports of our own libraries.
- **Mixed sources:** no source family above 25% and no single upstream set above 10%.
- **Held-out problems only:** candidates come from the corpus's evaluation split, never from the
  part used for training.
- **Licences:** every card keeps its source's licence and attribution.
