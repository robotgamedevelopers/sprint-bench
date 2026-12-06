// canary: sprint-corpus-bd31ef58-5e09-4aee-9fd9-5016088b4784
// Binary Search Tree: the interface. Do not edit; implement it in binary_search_tree.c.
#ifndef BINARY_SEARCH_TREE_H
#define BINARY_SEARCH_TREE_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// the binary search tree made by inserting tree_data (a non-empty list) in order into an empty tree: the first value is the root; each later value goes into the left subtree of a node when it is less than or equal to the node's value, else into the right subtree. Return the tree as a string: a node with no children is its value in decimal (e.g. "4"); any other node is value(left,right) where an empty child is written as nothing, e.g. "4(2,)" (left child 2 only), "4(,5)", "4(2(1,3),6(5,7))"
char *tree_shape(ex_list_int tree_data);

// the values of the same tree (built as tree_shape builds it from a non-empty tree_data) read in order, i.e. tree_data sorted ascending, duplicates kept
ex_list_int sorted_data(ex_list_int tree_data);

#endif // BINARY_SEARCH_TREE_H
