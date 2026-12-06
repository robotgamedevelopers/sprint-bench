// canary: sprint-corpus-dc07bea9-ad8b-47d8-906d-e803228b9b8f
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
