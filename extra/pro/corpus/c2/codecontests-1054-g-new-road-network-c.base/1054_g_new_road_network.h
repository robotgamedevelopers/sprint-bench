// canary: sprint-corpus-7c730c0b-ee6f-4786-995d-af6437fe0098
// New Road Network: the interface. Do not edit; implement it in 1054_g_new_road_network.c.
#ifndef CARDGEN_1054_G_NEW_ROAD_NETWORK_H
#define CARDGEN_1054_G_NEW_ROAD_NETWORK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { char **items; size_t len; } ex_list_string;
typedef struct { int64_t *items; size_t len; } ex_list_int;

ex_list_int road_network(ex_list_string communities);

#endif // CARDGEN_1054_G_NEW_ROAD_NETWORK_H
