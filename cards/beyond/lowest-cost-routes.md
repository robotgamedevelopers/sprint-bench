---
tier: beyond
time_limit: none
---

# Lowest cost routes

You have a fleet of n machines. Each machine pings each other continuously at some rate (say 10 packets per-second) and every 10 seconds captures the rtt, jitter and packet loss of that route, and report these values to a backend. This backend builds a triangular matrix where each entry i/j is the maximum of RTT in the direction machine(i) -> machine(j) and machine(j) -> machine(i) ping RTT most recent values. Any jitter > 5ms excludes that route from consideration, and any packet loss also excludes that route from consideration. This is represented by setting RTT to a value of 10000.0, higher than any possible RTT.

Now, implement an algorithm so that I can look up the lowest cost route from any machine(x) to any other machine(y) in constant time. It must be constant time lookup. Assume that m, the number of lookups for routes across the machines, is many millions of times larger than n. n=10000. m=100,000,000. Updating must take less than 10ms to complete for n=10000.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
