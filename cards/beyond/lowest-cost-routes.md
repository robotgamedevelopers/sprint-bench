---
tier: beyond
time_limit: none
---

# Lowest cost routes

You have a fleet of n machines. Each machine pings each other continuously at some rate (say 10 packets per-second) and every 10 seconds captures the rtt, jitter and packet loss of that route, and report these values to a backend. This backend builds a triangular matrix where each entry i/j is the maximum of the cost in the direction machine(i) -> machine(j) and machine(j) -> machine(i), from the most recent values. The cost of a route is a*rtt + b*jitter + c*packetloss, where a, b and c are weights. Suggested weights are a = 1, b = 1, c = 10000.

Now, implement an algorithm so that I can look up the lowest cost route from any machine(x) to any other machine(y) in constant time. It must be constant time lookup. Assume that m, the number of lookups for routes across the machines, is many millions of times larger than n. n=10000. m=100,000,000. Updating must take less than 10ms to complete for n=10000.

Machines join and leave the fleet at any time, so n changes. Lookups never stop: they run on every thread, at full rate, while updates happen. Every lookup must return a valid route, never one built from a mix of old and new values.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
