// canary: sprint-corpus-7963d725-cab6-4e2b-99b4-db0f1c4bf49b
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
