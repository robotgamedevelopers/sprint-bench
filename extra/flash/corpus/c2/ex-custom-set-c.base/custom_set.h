// canary: sprint-corpus-df427ddc-a5fb-4dfa-952f-4a14c49945b3
// Custom Set: the interface. Do not edit; implement it in custom_set.c.
#ifndef CUSTOM_SET_H
#define CUSTOM_SET_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// whether the set has no elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_empty(ex_list_int set);

// whether element is in the set; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool contains(ex_list_int set, int64_t element);

// whether every element of set1 is in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_subset(ex_list_int set1, ex_list_int set2);

// whether set1 and set2 share no element; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_disjoint(ex_list_int set1, ex_list_int set2);

// whether set1 and set2 have the same elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_equal(ex_list_int set1, ex_list_int set2);

// the set with element added; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int add_element(ex_list_int set, int64_t element);

// the elements in both set1 and set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int intersection(ex_list_int set1, ex_list_int set2);

// the elements of set1 that are not in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int difference(ex_list_int set1, ex_list_int set2);

// the elements in set1 or set2 or both; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int union_of(ex_list_int set1, ex_list_int set2);

#endif // CUSTOM_SET_H
