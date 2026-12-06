// canary: sprint-corpus-9af38d5a-5211-4812-977e-5c5d2f88dd0f
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
