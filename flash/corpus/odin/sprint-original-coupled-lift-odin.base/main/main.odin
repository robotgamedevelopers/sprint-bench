// canary: sprint-corpus-f9144533-8bb1-438d-9fa1-c0d9ebcd92a2
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
