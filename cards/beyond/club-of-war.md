---
tier: beyond
time_limit: none
---

# Club of war

Create a multiplayer fighting game with 4 players. 

Each player can swing and hit each other with a giant club. When the client hits, it impacts for 50ms in hit pause on the other player, pausing both the attarker and the person being hit for the duration, before launching the hit player across the room.

Network this game client/server so that each player can hit each other across the room with the club, while fairly resolving conflicts when two players hit each other at roughly the same time.

Players may block and parry hits. Successful parries leave the attacking player stunned and open to counter attack. 

Players must be able to swing, block and parry with no input delay on their own machines. The view of the hits, blocks, parries and knockbacks must appear consistent and smooth on all player's machines. 

Players should by able to block and parry without feeling that they blocking or parrying before the attack hit them from their own point of view but were hit anyway. Blocks that are too early or late may be punished.

A player being launched by a club hit into the air, must start moving at the same time as the club resuming its swing after hit pause on all machines. There may be no delayed hit reactions on any machine.

You may not trust the client. Clients may not send their positions, directly damage other players, or take control of other players.

There is [0,100ms] RTT between each player and the server, with 5% packet loss and 25ms jitter. Make each player's block, parry and hit timing feel exactly the same in this time range.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
