// canary: sprint-corpus-af222b01-7dfe-405d-9214-d8daaee0c2e3
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
