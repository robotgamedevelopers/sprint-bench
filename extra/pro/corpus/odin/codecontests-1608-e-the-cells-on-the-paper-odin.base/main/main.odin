// canary: sprint-corpus-91a90e97-962a-42e0-9b0d-8ae6cd910e0f
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
