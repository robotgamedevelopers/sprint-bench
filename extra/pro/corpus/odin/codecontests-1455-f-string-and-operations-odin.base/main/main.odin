// canary: sprint-corpus-1b6956f0-a5a1-47c7-99f9-98dcdf2f90bb
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
