// canary: sprint-corpus-d2237832-17f5-48e7-9cfb-2f5f003c5441
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
