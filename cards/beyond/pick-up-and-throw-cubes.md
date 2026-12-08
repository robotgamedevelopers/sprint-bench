---
tier: beyond
time_limit: none
---

# Pick up and throw cubes

You are doing a game where players pick up and throw rigid bodies (uniform 1m cubes). The cubes must have friction and tumble. They must be rigid bodies with rotation, proper collision response etc. They must have natural friction (not too much, not too little). They must have some amount of restitution (bounce).

When you pick up and throw an object on your machine, everything you do happens from your point of view with no latency. Two players cannot pick up the same object at the same time. Players pick up objects from their point of view with no latency. When observing another player a player must see all actions the other player does (picking up, throwing, hitting other objects with no delays), on their machine.

The game is real-time and the simulation must run real-time at 60HZ. The delay between players is RTT 250. Bandwidth is precious. You may only send a maximum of 256kilobits up and down per-machine.

Make this all work and when objects are thrown, hit each other, they must all end up in the same resting positions on all machines, and the cubes smoothly and stably come to rest. Players must be able to stack cubes 20 high and they must be stable. Use box3d.

You have 1000 cubes in the level. Go.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
