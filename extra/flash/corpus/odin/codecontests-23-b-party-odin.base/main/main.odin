// canary: sprint-corpus-0388a83d-d13c-4e81-9a8a-e8290171c23b
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
