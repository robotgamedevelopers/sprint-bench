// canary: sprint-corpus-5b2a240a-7b30-483f-9a09-eeb557b56cac
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
