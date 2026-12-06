// canary: sprint-corpus-909255f6-2ea8-4614-9fa7-d25dafbcb26a
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
