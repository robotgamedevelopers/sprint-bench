# ![sprint bench](docs/sprint-bench.png)

**How many coding tasks can your AI solve per hour?** Give it a batch of cards to work on in parallel. Each card is a self-contained task with tests that check the solution. 

Originally built to help optimize [inky](https://github.com/robotgamedevelopers/inky) and [nova-sprint](https://github.com/mas-bandwidth/nova-sprint). Sharing so everyone benefits.

| Browse cards | Difficulty target |
| --- | --- |
| [Flash](cards/flash/) | Fast, easy tasks that inky solves. |
| [Pro](cards/pro/) | Tasks that inky fails, but DeepSeek v4.1 Flash solves. |
| [Heavy](cards/heavy/) | Tasks that DeepSeek v4.1 Flash fails, but DeepSeek v4 Pro solves. |
| [Frontier](cards/frontier/) | Tasks that DeepSeek v4.0 Pro fails. |
| [Beyond](cards/beyond/) | Good luck :) |

Rules: First attempt only. Medium effort unless otherwise specified. Every attempt follows the [attempt protocol](docs/PROTOCOL.md).

We are working hard to verify all cards. Here are the [results so far](docs/RESULTS.md).

If you find this useful, please [support our work](https://patreon.com/masbandwidth).
