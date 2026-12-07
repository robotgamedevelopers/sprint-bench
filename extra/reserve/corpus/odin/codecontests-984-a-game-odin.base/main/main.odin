// canary: sprint-corpus-b90dc7b0-ecb6-48ad-91b1-0f6b820ebf92
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
