// canary: sprint-corpus-524e333d-ead7-4cfa-983d-36458f6f6ca9
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
