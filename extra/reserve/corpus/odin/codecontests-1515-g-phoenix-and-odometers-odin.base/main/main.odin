// canary: sprint-corpus-c27d8c1b-7031-4f30-9de7-5bd2dd437650
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
