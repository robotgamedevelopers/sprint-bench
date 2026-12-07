// canary: sprint-corpus-3503ef4f-900d-43a5-9cb4-3f4848e0d697
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
