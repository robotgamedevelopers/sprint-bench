// canary: sprint-corpus-c2eebf91-bb72-46e3-9a33-bd8aabb5c1c8
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
