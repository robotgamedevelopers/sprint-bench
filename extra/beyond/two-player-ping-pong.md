---
tier: beyond
time_limit: none
---

# Two player ping pong

Implement a two player ping pong game, where two players can play against each other with RTT of 0-200ms between each other and not notice any timing differences. The ball must be physically simulated with topspin and magnus effect for spin, the net must be physically simulated, and the paddle vs. ball collision must be done physically and timed to hit and impart topspin. Implement a system where two players can play vs. each other over this latency with 5% packet loss and 25ms jitter, and have exactly the same timing feel when they swing and hit the ball from [0,200]ms of RTT between them. Demonstrate this by the two players being able to have a rally of 100 hits of nice topspin loops to each other at medium pace, at 10ms, 100ms and 200ms RTT.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
