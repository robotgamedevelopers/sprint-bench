// canary: sprint-corpus-06b03406-e3c6-48af-9204-dfe8ab1a61d8
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
