// canary: sprint-corpus-3aa72e9d-e1f5-43a7-9ce0-c069f8310460
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
