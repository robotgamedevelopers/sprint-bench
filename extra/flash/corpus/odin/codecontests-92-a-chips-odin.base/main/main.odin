// canary: sprint-corpus-d7a83b78-bd6e-4037-9b82-a9c83b08ebea
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
