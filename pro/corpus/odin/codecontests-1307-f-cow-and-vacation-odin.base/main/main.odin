// canary: sprint-corpus-aff44e44-50e0-4715-9f6a-b1fac70f6ffd
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
