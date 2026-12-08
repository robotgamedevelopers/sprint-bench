// canary: sprint-corpus-8e2d8ee2-6b22-4af9-9fc1-db191d62b155
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
