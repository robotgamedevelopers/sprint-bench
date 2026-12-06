// canary: sprint-corpus-b1eef3dd-bd18-44b9-9b74-d86abfe50080
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
