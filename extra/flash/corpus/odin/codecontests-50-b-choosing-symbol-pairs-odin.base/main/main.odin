// canary: sprint-corpus-765f0f77-a0f2-4859-9100-4c3af94edcb9
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
