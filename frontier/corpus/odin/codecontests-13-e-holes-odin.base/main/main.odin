// canary: sprint-corpus-a119cd33-8ff3-48dd-9bda-8d210cd8da9e
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
