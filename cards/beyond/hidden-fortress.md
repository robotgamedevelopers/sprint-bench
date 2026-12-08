---
tier: beyond
time_limit: none
---

# Hidden Fortress

There is a machine A and machine B, and n additional machines. n = 1000. Packets between A and B must go through the n additional machines. Design a system such that B's IP address is never exposed to A, yet each additional machine is able to reject unauthorized traffic. Each additional machine must keep rejecting unauthorized traffic during a flood of millions of packets per-second. You may not build your own private network.

Hostile machines exist outside the n machines, and may pretend to be one of them. The n machines must be secure, and A must know that its traffic only goes over the real n machines.

There are many A's and many B's. A B may change its address mid-session. A's can also send traffic to other A's, not just to B's. An A may not learn the address of the other A.

All n additional machines have public addresses. A has a public address, B does not and can only be reached via the n machines. Routes must be able to be taken from A -> B across any number of the n machines, up to 5 machine hops (excluding A and B).

Bandwidth is extremely tight. You must be able to send packets up to size 1450 bytes, on a 1500 MTU.

You must use UDP, and packet loss is 10%.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
