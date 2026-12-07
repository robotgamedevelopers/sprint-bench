# ![sprint bench](docs/sprint-bench.png)

**How many coding tasks can your AI solve per hour?** Give it a batch of cards to work on in parallel. Each card is a self-contained task with tests that check the solution. 

Originally built to help optimize [inky](https://github.com/robotgamedevelopers/inky) and [nova-sprint](https://github.com/mas-bandwidth/nova-sprint). Sharing so everyone benefits.

| Browse cards | Difficulty target |
| --- | --- |
| [Flash](https://github.com/robotgamedevelopers/sprint-bench/tree/stella/flash-pro-1000/flash/) | Fast, easy tasks that `inky --flash`, DeepSeek v4.1 Flash, Haiku, Luna and Hydrogen all solve. |
| [Pro](https://github.com/robotgamedevelopers/sprint-bench/tree/stella/flash-pro-1000/pro/) | Tasks that `inky --flash` fails, but Sonnet, Terra, Hydrogen all solve. |
| [Heavy](https://github.com/robotgamedevelopers/sprint-bench/tree/stella/flash-pro-1000/heavy/) | Tasks that DeepSeek v4.1 Flash fails and most of the other models solve. |
| [Frontier](https://github.com/robotgamedevelopers/sprint-bench/tree/stella/flash-pro-1000/frontier/) | Tasks that Fable, Astra and Carbon all solve. |

Rules: First attempt only. Medium effort unless otherwise specified.

We are working hard to verify all cards. Here are [results so far](docs/RESULTS.md).

If you find this useful, please [support our work](https://patreon.com/masbandwidth).
