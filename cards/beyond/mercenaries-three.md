---
tier: beyond
time_limit: none
---

# Mercenaries three

This is an open world coop game. For each player, on a per-object basis, objects hibernate if they are further than some distance from that player, with some hysteresis.

The world is 2D, 100km by 100km. The activation distance is 100m, with some hysteresis. Across this entire 100km square, cubes are dropped such that there is an average density for one player of around 1000 physics objects per activation circle at a time.

The game has four players. It is peer-to-peer. No player is the server. Each player can move freely around the world, activating objects near them. Players can be near other players, and all four can overlap.

Network all rigid bodies in this world such that each player can move, push, pick up, stack and throw these cubes with no latency, and they hit other cubes in the world with no latency. Players must be able to stack these cubes 20 cubes high, and they must stably come to rest.

Each player is a sphere and must be able to run into and push cubes and stand on them with no latency. Two players must not be able to pick up the same cube at the same time. All actions the players take must have no input delay on their own machine.

Players can late join, and must see the synchronized state of the world as it happened before they joined. Players can quit the game, and their changes made prior to quitting must be synchronized to all other players. If all players quit, a new player can start a game, and it starts from the initial condition again (all physics cubes at rest in the 100km square world).

Cubes must be in the same place on all machines, considering latency of [0,100]ms RTT between players, 5% packet loss and 25ms jitter.

You must network this game with UDP. Each client may send a maximum of 256 kilobits per second. Clients must run at 60HZ.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
