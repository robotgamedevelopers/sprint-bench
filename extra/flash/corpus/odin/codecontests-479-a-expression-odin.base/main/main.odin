// canary: sprint-corpus-d121e34d-ccaf-4b83-9b53-25f241b5334e
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
