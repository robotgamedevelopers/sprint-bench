// canary: sprint-corpus-7dfa308f-db69-4ab6-9f05-89614fa4edfb
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
