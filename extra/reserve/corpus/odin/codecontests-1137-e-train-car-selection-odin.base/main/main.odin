// canary: sprint-corpus-810fca4d-33f4-41bc-9c50-b22e79a5a9b2
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
