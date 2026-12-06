// canary: sprint-corpus-9d4b2ba3-23ce-4a5d-9395-ddaf13b5183f
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
