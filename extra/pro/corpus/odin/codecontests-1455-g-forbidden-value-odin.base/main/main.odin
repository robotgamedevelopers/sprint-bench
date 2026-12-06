// canary: sprint-corpus-37153a62-d53b-4b15-9e0a-20dbb50188e2
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
