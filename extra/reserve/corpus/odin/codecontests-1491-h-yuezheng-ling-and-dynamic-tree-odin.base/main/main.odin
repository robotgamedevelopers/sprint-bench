// canary: sprint-corpus-15bb642b-b0b5-499c-9f7b-f6f6f2df91fc
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
