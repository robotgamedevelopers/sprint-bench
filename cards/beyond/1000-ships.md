---
tier: beyond
time_limit: none
---

# 1000 ships

Implement delta encoding.

1000 players, and 1000 space ships. Every player flies their own ship. The ships stay within a 20 x 20 x 20 km cube centered at the origin.

The server must run at 60HZ ticks. The clients must simulate at 120HZ.

The client may only send its own inputs (stick x/y, throttle [0,1], fire laser [true/false]) to the server, and no state of its own or of any other ship (position, rotation, linear velocity, angular velocity). This restriction does not apply to other packet data.

Must be server authoritative. Clients cannot be trusted with the positions, rotations or health of each ship. Damage can be applied to ships only on the server.

The client must see its own movement and shooting without any delay (RTT) between its input, and the action on their own screen.

You must see accurate positions and rotations and laser fire for all other ships, at all times. The client must see all other ships and lasers smoothly moving with no pops or jitter, and they must all be in the same place as they are on the server, considering latency.

The laser is a Star Wars type laser with travel time. Lasers fire at a rate of 10 shots every second, out of the front of the space ship, inheriting the velocity of the ship.

Ships must be able to shoot other ships with lasers from their own point of view. If they see a hit, they are credited with a hit.

You must see other ships firing, and this fire must be convincing. You should see small hits when lasers hit other ships, and explosions when other ships die.

Ships can collide with each other. When they do, they both die instantly.

Ships: 4 m wide, 4 m high, 10 m long, 100 health. Speed follows the throttle, up to 200 m/s, easing over 2.5 seconds. The stick steers, x for yaw and y for pitch, up to 1.25 radians a second, easing in over 0.5 seconds and out over 1 second. A ship at zero health is destroyed and comes back 1 second later.

Shots: 2000 m/s on top of the ship's velocity, 0.75 seconds of flight, 50 m long, 20 m in radius, 15 damage.

You must network with UDP. The RTT between clients and server is in [0,100] ms. Packets may be received out of order now and then. Up to 5% of datagrams are lost. A datagram carries at most 1400 bytes.

No more than 2.5gbps bandwidth from server to all clients in total.

You must support late join.

Limits apply on a machine with an AMD EPYC 9124 16-core processor (32 threads), 128 GB of memory, running Ubuntu 26.04 (Linux 7.0).

There is no time limit.
