// canary: sprint-corpus-7ef4ebb2-e5b8-475b-9e64-3d888c827029
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
