// canary: sprint-corpus-7c820d5f-fd64-44f2-969a-60dbc15bb9ee

// Package binarysearchtree solves Binary Search Tree.
package binarysearchtree

// TreeShape: the binary search tree made by inserting tree_data (a non-empty list) in order into an empty tree: the first value is the root; each later value goes into the left subtree of a node when it is less than or equal to the node's value, else into the right subtree. Return the tree as a string: a node with no children is its value in decimal (e.g. "4"); any other node is value(left,right) where an empty child is written as nothing, e.g. "4(2,)" (left child 2 only), "4(,5)", "4(2(1,3),6(5,7))"
func TreeShape(treeData []int) string {
	panic("not implemented")
}

// SortedData: the values of the same tree (built as tree_shape builds it from a non-empty tree_data) read in order, i.e. tree_data sorted ascending, duplicates kept
func SortedData(treeData []int) []int {
	panic("not implemented")
}
