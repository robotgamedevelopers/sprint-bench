// canary: sprint-corpus-562d84e0-57fe-48e9-91f4-ea7cdb9763bf
// Bottleneck Shipment: the interface. Do not edit; implement it in bottleneck_shipment.c.
#ifndef BOTTLENECK_SHIPMENT_H
#define BOTTLENECK_SHIPMENT_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// Return an integral shipment and a strict cut certificate as specified.
ex_list_int dispatch(ex_list_int data);

#endif // BOTTLENECK_SHIPMENT_H
