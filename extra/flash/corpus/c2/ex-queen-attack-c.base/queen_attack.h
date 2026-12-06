// canary: sprint-corpus-cfcf421c-f295-4c50-91e7-0ced9fe3c938
// Queen Attack: the interface. Do not edit; implement it in queen_attack.c.
#ifndef QUEEN_ATTACK_H
#define QUEEN_ATTACK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// validates a queen's position on the 8x8 board (rows and columns numbered 0 to 7): true when row and column are both in 0..7, an error otherwise
bool create(int64_t row, int64_t column, bool *out);

// white and black are two valid queens on different squares, each given as [row, column]; true when they share a row, a column or a diagonal
bool can_attack(ex_list_int white, ex_list_int black);

#endif // QUEEN_ATTACK_H
