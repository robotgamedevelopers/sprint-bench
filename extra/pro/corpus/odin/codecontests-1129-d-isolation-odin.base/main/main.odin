// canary: sprint-corpus-bf1d0601-1436-4d14-937e-7d8f7e3fe7f4
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
